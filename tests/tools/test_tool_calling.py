import importlib.util
import json
import logging
import threading
import uuid
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config import PromptSettings, Settings, get_settings
from app.factory import create_app
from app.intelligence import tools as tools_pkg
from app.intelligence.client import IntelligenceError
from app.intelligence.tools import ToolError
from app.intelligence.tools import narrate as narrate_tool
from app.intelligence.tools.tool_handler import get_registry
from app.models.character import Character
from app.models.encounter import EncounterState
from app.reference.rules import Rule
from app.repos import make_default_repos
from app.services import narration_service as narration_service_module
from app.services.build_services import build_services
from app.services.tool_sdk_adapters import build_tool_services
from app.services.tool_service import ToolService, UnknownToolError
from tests.fixtures.creature_fixtures import make_creature
from tests.fixtures.session_helpers import AUTH
from tests.fixtures.workflow_helpers import WorkflowInference


def test_discovery_registers_narrate():
    tools = ToolService(discover_on_init=True).list_tools()
    assert tools.get("narrate") == "app.intelligence.tools.narrate"


def test_discovery_registers_roll_and_narrate():
    tools = ToolService(discover_on_init=True).list_tools()
    assert tools.get("roll") == "app.intelligence.tools.roll"
    assert tools.get("narrate") == "app.intelligence.tools.narrate"


def test_discovery_skips_non_contract_modules(tmp_path, monkeypatch):
    pkg_name = f"vm_fixture_tools_{uuid.uuid4().hex}"
    pkg_dir = tmp_path / pkg_name
    pkg_dir.mkdir()
    (pkg_dir / "__init__.py").write_text("")
    (pkg_dir / "good.py").write_text('NAME = "good"\n\ndef run(args, context):\n    return "ok"\n')
    (pkg_dir / "bad.py").write_text("def run(args, context):\n    return 'no NAME'\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setattr(tools_pkg, "TOOLS_PACKAGE", pkg_name)

    tools = ToolService(discover_on_init=True).list_tools()

    assert set(tools) == {"good"}


def test_single_discovery_path():
    registry_names = set(get_registry(refresh=True))
    service_names = set(ToolService().list_tools())
    assert registry_names == service_names
    assert "narrate" in registry_names


# SPEC-0017 T-4.1
def test_discovery_registers_attack_and_registry_matches_service():
    tools = ToolService(discover_on_init=True).list_tools()

    assert tools["attack"] == "app.intelligence.tools.attack"
    registry_names = set(get_registry(refresh=True))
    assert registry_names == set(ToolService(discover_on_init=True).list_tools())
    assert "attack" in registry_names


def test_invoke_passes_string_args_and_merged_context():
    sentinel = object()
    seen = {}

    def echo(args, ctx):
        seen.update(args=args, ctx=ctx)
        return "ok"

    svc = ToolService(default_context={"repos": sentinel}, discover_on_init=False)
    svc.register_tool("echo", echo)

    result = svc.invoke("echo", "hello", {"extra": 1})

    assert seen["args"] == "hello"
    assert seen["ctx"]["repos"] is sentinel
    assert seen["ctx"]["extra"] == 1
    assert result == {"text": "ok", "meta": {}}


def test_invoke_unknown_tool_raises():
    svc = ToolService(discover_on_init=False)

    with pytest.raises(UnknownToolError) as exc_info:
        svc.invoke("nope")

    assert str(exc_info.value) == "Unknown tool: nope"


def test_invoke_exception_propagates():
    def boom(args, ctx):
        raise ValueError("boom")

    def bad_input(args, ctx):
        raise ToolError("bad input")

    svc = ToolService(discover_on_init=False)
    svc.register_tool("boom", boom)
    svc.register_tool("bad_input", bad_input)

    with pytest.raises(ValueError, match=".+") as value_exc:
        svc.invoke("boom")
    assert str(value_exc.value) == "boom"

    with pytest.raises(ToolError) as tool_exc:
        svc.invoke("bad_input")
    assert str(tool_exc.value) == "bad input"


def test_invoke_normalizes_results():
    svc = ToolService(discover_on_init=False)
    svc.register_tool("plain", lambda args, ctx: "plain")
    svc.register_tool("full", lambda args, ctx: {"text": "t", "meta": {"a": 1}})
    svc.register_tool("bare", lambda args, ctx: {"text": "t"})
    svc.register_tool("number", lambda args, ctx: 42)

    assert svc.invoke("plain") == {"text": "plain", "meta": {}}
    assert svc.invoke("full") == {"text": "t", "meta": {"a": 1}}
    assert svc.invoke("bare") == {"text": "t", "meta": {}}
    with pytest.raises(TypeError):
        svc.invoke("number")


class _Evil:
    def __repr__(self) -> str:
        return "EVIL-VALUE"


def test_client_context_cannot_override_server_keys(caplog):
    real = object()
    real_repos = object()
    evil = _Evil()
    seen = {}

    def echo(args, ctx):
        seen.update(ctx)
        return "ok"

    svc = ToolService(
        default_context={"inference": real, "repos": real_repos}, discover_on_init=False
    )
    svc.register_tool("echo", echo)

    with caplog.at_level(logging.WARNING, logger="app.services.tool_service"):
        svc.invoke(
            "echo",
            "",
            {"session_id": "s1"},
            client_context={
                "inference": evil,
                "repos": evil,
                "store": evil,
                "session_id": "evil",
                "message_id": "evil",
                "logger": evil,
                "rng": evil,
                "extra": 1,
            },
        )

    assert seen["inference"] is real
    assert seen["repos"] is real_repos
    assert seen["session_id"] == "s1"
    assert seen["extra"] == 1
    for key in ("store", "message_id", "rng"):
        assert key not in seen
    assert seen["logger"] is not evil

    warnings = [
        r
        for r in caplog.records
        if r.name == "app.services.tool_service" and r.levelno == logging.WARNING
    ]
    assert len(warnings) == 1
    message = warnings[0].getMessage()
    for key in ("inference", "repos", "store", "message_id", "logger", "rng", "session_id"):
        assert key in message
    assert "EVIL-VALUE" not in message


def test_client_context_cannot_override_default_context_keys(caplog):
    seen = {}

    def echo(args, ctx):
        seen.update(ctx)
        return "ok"

    svc = ToolService(default_context={"custom": "server"}, discover_on_init=False)
    svc.register_tool("echo", echo)

    with caplog.at_level(logging.WARNING, logger="app.services.tool_service"):
        svc.invoke("echo", "", client_context={"custom": "client", "fresh": 2})

    assert seen["custom"] == "server"
    assert seen["fresh"] == 2
    warnings = [
        r
        for r in caplog.records
        if r.name == "app.services.tool_service" and r.levelno == logging.WARNING
    ]
    assert len(warnings) == 1
    assert "custom" in warnings[0].getMessage()


def test_tool_runs_outside_the_registry_lock():
    release = threading.Event()
    started = threading.Event()

    def slow(args, ctx):
        started.set()
        release.wait(timeout=10)
        return "slow"

    svc = ToolService(discover_on_init=False)
    svc.register_tool("slow", slow)
    svc.register_tool("fast", lambda args, ctx: "fast")
    slow_result = {}
    slow_thread = threading.Thread(target=lambda: slow_result.update(svc.invoke("slow")))
    slow_thread.start()
    try:
        assert started.wait(timeout=2)
        outcome = {}

        def fast_and_list():
            outcome["fast"] = svc.invoke("fast")
            outcome["list"] = svc.list_tools()

        worker = threading.Thread(target=fast_and_list, daemon=True)
        worker.start()
        worker.join(timeout=2)
        assert not worker.is_alive(), "invoke/list_tools blocked behind a running tool"
        assert outcome["fast"] == {"text": "fast", "meta": {}}
        assert "slow" in outcome["list"]
    finally:
        release.set()
        slow_thread.join(timeout=5)
    assert slow_result == {"text": "slow", "meta": {}}


def test_discovery_failure_is_logged_not_silent(monkeypatch, caplog):
    monkeypatch.setattr(tools_pkg, "TOOLS_PACKAGE", "app.no_such_tools")

    with caplog.at_level(logging.ERROR):
        svc = ToolService(discover_on_init=True)

    assert svc.list_tools() == {}
    assert any(r.levelno == logging.ERROR for r in caplog.records)


def test_api_lists_and_invokes_registered_tool():
    services = build_services(make_default_repos(), enable_tool_discovery=True)
    app = create_app(services=services)
    client = TestClient(app)
    services["tool"].register_tool("echo", lambda a, c: f"echo:{a}")

    listing = client.get("/api/v1/intel/tools", headers=AUTH)
    assert listing.status_code == 200
    assert "narrate" in [t["name"] for t in listing.json()["tools"]]

    invoke = client.post("/api/v1/intel/tools/echo/invoke", json={"args": "hi"}, headers=AUTH)
    assert invoke.status_code == 200
    assert invoke.json()["text"] == "echo:hi"


def test_build_services_injects_inference_into_tool_context():
    repos = make_default_repos()
    services = build_services(repos, enable_tool_discovery=False)

    assert services["tool"].default_context["inference"] is services["inference"]
    assert services["tool"].default_context["repos"] is repos


# T-19
def test_build_services_wires_tool_service_into_inference():
    repos = make_default_repos()
    services = build_services(repos, enable_tool_discovery=False)

    # SPEC-0011 T-21 amendment: ADR-0006 adds the reference catalog to the services shape.
    assert set(services) == {
        "session",
        "encounter",
        "tool",
        "inference",
        "reference",
        "reference_narratives",
        "world",
        "mutation",
        "turn",
        "turn_draft",
    }
    assert services["inference"]._tool_service is services["tool"]
    assert services["tool"].default_context["inference"] is services["inference"]
    assert services["tool"].default_context["repos"] is repos


def _endpoint_client():
    services = build_services(make_default_repos(), enable_tool_discovery=True)
    app = create_app(services=services)
    return services, TestClient(app)


def test_invoke_endpoint_success_passes_meta():
    services, client = _endpoint_client()
    services["tool"].register_tool("hi", lambda a, c: {"text": "hi", "meta": {"k": 1}})

    resp = client.post("/api/v1/intel/tools/hi/invoke", json={"args": ""}, headers=AUTH)

    assert resp.status_code == 200
    assert resp.json() == {"text": "hi", "meta": {"k": 1}, "error": None}


def test_invoke_endpoint_unknown_tool_is_404():
    _services, client = _endpoint_client()

    resp = client.post("/api/v1/intel/tools/nope/invoke", json={"args": ""}, headers=AUTH)

    assert resp.status_code == 404
    body = resp.json()
    assert body["error"] == "Unknown tool: nope"
    assert body["detail"] == "Unknown tool: nope"
    assert body["text"] is None
    assert body["meta"] is None


def test_invoke_endpoint_tool_error_is_400():
    services, client = _endpoint_client()

    def bad(args, ctx):
        raise ToolError("bad dice")

    services["tool"].register_tool("bad", bad)

    resp = client.post("/api/v1/intel/tools/bad/invoke", json={"args": ""}, headers=AUTH)

    assert resp.status_code == 400
    assert resp.json()["error"] == "bad dice"
    assert resp.json()["text"] is None


def test_invoke_endpoint_intelligence_error_is_502():
    services, client = _endpoint_client()

    def down(args, ctx):
        raise IntelligenceError("ollama down")

    services["tool"].register_tool("down", down)

    resp = client.post("/api/v1/intel/tools/down/invoke", json={"args": ""}, headers=AUTH)

    assert resp.status_code == 502
    assert resp.json()["error"] == "ollama down"


def test_invoke_endpoint_other_exception_is_500(caplog):
    services, client = _endpoint_client()

    def broken(args, ctx):
        raise RuntimeError("boom")

    services["tool"].register_tool("broken", broken)

    with caplog.at_level(logging.ERROR):
        resp = client.post("/api/v1/intel/tools/broken/invoke", json={"args": ""}, headers=AUTH)

    assert resp.status_code == 500
    assert resp.json() == {
        "text": None,
        "meta": None,
        "error": "Internal server error",
    }
    assert "boom" not in resp.text
    assert any(r.levelno == logging.ERROR and r.exc_info for r in caplog.records)


@pytest.mark.parametrize(
    "context",
    [
        {},
        {"extra": 1},
        {"session_id": "s-client", "actor_id": "outsider"},
        {"inference": "evil", "repos": "evil"},
    ],
)
def test_invoke_endpoint_rejects_client_context_before_dispatch(context):
    repos = make_default_repos()
    services = build_services(repos, enable_tool_discovery=True)
    app = create_app(services=services)
    client = TestClient(app)
    calls = []

    def record(args, ctx):
        calls.append((args, ctx))
        return "ok"

    services["tool"].register_tool("record", record)

    resp = client.post(
        "/api/v1/intel/tools/record/invoke",
        json={"args": "", "context": context},
        headers=AUTH,
    )

    assert resp.status_code == 422
    assert calls == []


def test_invoke_endpoint_passes_only_args_and_trusted_default_context():
    services, client = _endpoint_client()
    seen = {}

    def record(args, ctx):
        seen.update(args=args, ctx=ctx)
        return "ok"

    services["tool"].register_tool("record", record)

    resp = client.post(
        "/api/v1/intel/tools/record/invoke",
        json={"args": "typed"},
        headers=AUTH,
    )

    assert resp.status_code == 200
    assert seen["args"] == "typed"
    assert seen["ctx"]["inference"] is services["inference"]
    assert seen["ctx"]["repos"] is services["tool"].default_context["repos"]
    assert set(seen["ctx"]) >= {"inference", "repos", "logger"}
    assert not {"session_id", "message_id", "actor_id", "context"} & seen["ctx"].keys()


def test_invoke_openapi_exposes_closed_args_only_contract(client):
    spec = client.get("/openapi.json").json()
    schema = spec["components"]["schemas"]["ToolInvokeReq"]
    operation = spec["paths"]["/api/v1/intel/tools/{tool_name}/invoke"]["post"]
    session_messages = spec["paths"]["/api/v1/sessions/{session_id}/messages"]["post"]

    assert set(schema["properties"]) == {"args"}
    assert schema["additionalProperties"] is False
    assert any(
        p["in"] == "header" and p["name"] == "authorization" for p in operation["parameters"]
    )
    assert any(
        p["in"] == "header" and p["name"] == "authorization" for p in session_messages["parameters"]
    )


class FakeInference(WorkflowInference):
    """Stand-in for the injected inference service: records prompts, never touches Ollama."""

    def __init__(self, reply='```json\n{"narration":"The tavern hums."}\n```'):
        self.prompts = []
        self._reply = reply

    def submit_workflow(self, submission, *, message_id=None, role=None, request_options=None):
        if submission.workflow == "plain_chat":
            prompt = submission.input["messages"][0]["content"]
            self.prompts.append(prompt)
            from app.intelligence.workflows.contracts import PlainChatOutput

            return PlainChatOutput(text=self._reply)
        return super().submit_workflow(submission, message_id=message_id, role=role)

    def chat(self, messages, emit_token, *, role=None):
        self.prompts.append(messages[0]["content"])
        emit_token(self._reply)
        return self._reply

    def generate(self, prompt):
        self.prompts.append(prompt)
        return self._reply


def test_narrate_empty_args_raises_tool_error():
    fake = FakeInference()

    for blank in ("", "   "):
        with pytest.raises(ToolError) as exc_info:
            narrate_tool.run(blank, {"inference": fake})
        assert str(exc_info.value) == "Usage: /narrate <what happens>"

    assert fake.prompts == []


def test_narrate_builds_current_prompt_and_uses_inference():
    fake = FakeInference()

    ctx = {"inference": fake}
    result = narrate_tool.run(
        "  describe the tavern  ", {**ctx, "services": build_tool_services(ctx)}
    )

    assert len(fake.prompts) == 1
    assert "BOUNDED_STATE" in fake.prompts[0]
    assert "describe the tavern" in fake.prompts[0]
    assert result == {"text": "The tavern hums.", "meta": {"tool": "narrate"}}
    assert "prompt" not in result["meta"]


def test_narrate_via_tool_service_uses_injected_inference():
    fake = FakeInference()
    svc = ToolService(default_context={"inference": fake}, discover_on_init=True)

    result = svc.invoke("narrate", "a storm")

    assert result["text"] == "The tavern hums."
    assert len(fake.prompts) == 1
    assert result["meta"] == {"tool": "narrate"}


def test_narrate_adjudicates_with_compact_session_state(monkeypatch):
    class StateStore:
        def get_character(self, session_id):
            return Character.model_validate(
                {
                    "id": "hero",
                    "identity": {"name": "Aria"},
                    "hit_points": {"current": 12, "maximum": 12, "temporary": 0},
                    "conditions": ["blinded"],
                }
            ).model_dump(mode="json")

        def get_encounter(self, session_id):
            return EncounterState.model_validate(
                {
                    "id": "enc",
                    "participants": [
                        {
                            "id": "goblin",
                            "name": "Goblin",
                            "initiative": 10,
                            "hp_current": 7,
                            "hp_max": 7,
                        }
                    ],
                }
            ).model_dump(mode="json")

        def list_messages(self, session_id):
            return [
                {
                    "role": "user",
                    "content": "/narrate I strike",
                    "status": "completed",
                    "canon": True,
                }
            ]

    class AdjudicatingInference(WorkflowInference):
        def __init__(self):
            self.prompts = []

        def chat(self, messages, emit_token, *, role=None):
            self.prompts.append(messages[0]["content"])
            if len(self.prompts) == 1:
                reply = json.dumps(
                    {
                        "outcome": "success",
                        "reason": "The strike lands.",
                        "targets": ["goblin"],
                        "consequences": [
                            {
                                "type": "damage",
                                "target": "goblin",
                                "value": 4,
                                "detail": "Four damage.",
                            }
                        ],
                        "notes": None,
                    }
                )
            else:
                reply = '```json\n{"narration":"The goblin reels."}\n```'
            emit_token(reply)
            return reply

    prompts = get_settings().prompts.model_copy(update={"enable_adjudication": True})
    monkeypatch.setattr(
        narration_service_module,
        "get_settings",
        lambda: Settings(prompts=prompts),
    )
    fake = AdjudicatingInference()

    ctx = {"inference": fake, "store": StateStore(), "session_id": "session-1"}
    result = narrate_tool.run(
        "I strike the goblin",
        {**ctx, "services": build_tool_services(ctx)},
    )

    assert len(fake.prompts) == 2
    assert "ADJUDICATION_STATE" in fake.prompts[0]
    assert "I strike the goblin" in fake.prompts[1]
    assert result["meta"]["adjudication"]["outcome"] == "success"


def test_narrate_invalid_adjudication_falls_back_without_state_mutation(monkeypatch):
    class Store:
        def get_character(self, session_id):
            return Character.model_validate(
                {
                    "id": "hero",
                    "identity": {"name": "Aria"},
                    "hit_points": {"current": 12, "maximum": 12, "temporary": 0},
                }
            ).model_dump(mode="json")

        def get_encounter(self, session_id):
            return EncounterState.model_validate(
                {"id": "enc", "active": False, "participants": []}
            ).model_dump(mode="json")

        def list_messages(self, session_id):
            return []

    class InvalidInference(WorkflowInference):
        def __init__(self):
            self.prompts = []

        def chat(self, messages, emit_token, *, role=None):
            self.prompts.append(messages[0]["content"])
            reply = "not json" if len(self.prompts) == 1 else "The moment passes."
            emit_token(reply)
            return reply

    monkeypatch.setattr(
        narration_service_module,
        "get_settings",
        lambda: Settings(
            prompts=PromptSettings(enable_adjudication=True),
        ),
    )
    fake = InvalidInference()
    store = Store()

    ctx = {"inference": fake, "store": store, "session_id": "session-1"}
    result = narrate_tool.run(
        "I wait",
        {**ctx, "services": build_tool_services(ctx)},
    )

    assert len(fake.prompts) == 2
    assert "BOUNDED_STATE" in fake.prompts[1]
    assert "adjudication" not in result["meta"]


def test_clear_module_file_is_deleted():
    clear_path = Path(tools_pkg.__file__).parent / "clear.py"

    assert not clear_path.exists()
    assert importlib.util.find_spec("app.intelligence.tools.clear") is None


def test_clear_is_not_registered():
    assert "clear" not in ToolService(discover_on_init=True).list_tools()
    assert "clear" not in tools_pkg.discover_tool_modules()
    assert "clear" not in tools_pkg.discover_tools()
    assert "roll" in ToolService(discover_on_init=True).list_tools()
    assert "narrate" in ToolService(discover_on_init=True).list_tools()


def test_invoke_endpoint_clear_is_unknown_tool_404():
    _services, client = _endpoint_client()

    resp = client.post("/api/v1/intel/tools/clear/invoke", json={"args": ""}, headers=AUTH)

    assert resp.status_code == 404
    body = resp.json()
    assert body["error"] == "Unknown tool: clear"
    assert body["detail"] == "Unknown tool: clear"
    assert body["text"] is None
    assert body["meta"] is None


def _opportunity_rule() -> Rule:
    return Rule(
        id="opportunity-attacks",
        name="Opportunity Attacks",
        edition="5.5e",
        source="5e 2024 Rules",
        publisher="Wizards of the Coast",
        third_party=False,
        source_key="srd-2024_combat_opportunity-attacks",
        description=(
            "When a hostile creature you can see leaves your reach, you can use your "
            "reaction to make one melee attack against that creature."
        ),
    )


# SPEC-0014 T-39
def test_discovery_registers_rules_and_registry_matches_service():
    tools = ToolService(discover_on_init=True).list_tools()

    assert tools["rules"] == "app.intelligence.tools.rules"
    registry_names = set(get_registry(refresh=True))
    assert registry_names == set(ToolService().list_tools())
    assert {"roll", "narrate", "rules"} <= registry_names


# SPEC-0014 T-40
def test_invoke_drops_client_reference_and_uses_server_catalog():
    rule = _opportunity_rule()
    fake = FakeInference(reply="Provoked.")
    svc = ToolService(
        default_context={"inference": fake, "reference": {"rules": [rule]}},
        discover_on_init=True,
    )

    # The untrusted client context is the `client_context` keyword; the third positional
    # argument is server context and would override the catalog.
    result = svc.invoke("rules", "opportunity attacks", client_context={"reference": {"rules": []}})

    assert result["meta"] == {"tool": "rules", "source": "rules", "rule_ids": [rule.id]}
    assert result["text"] == "Provoked."
    assert len(fake.prompts) == 1
    assert rule.description in fake.prompts[0]


# SPEC-0018 T-27
def test_discovery_registers_monster_and_registry_matches_service():
    tools = ToolService(discover_on_init=True).list_tools()

    assert tools["monster"] == "app.intelligence.tools.monster"
    registry_names = set(get_registry(refresh=True))
    assert registry_names == set(ToolService().list_tools())
    assert {"roll", "narrate", "rules", "monster"} <= registry_names


# SPEC-0018 T-28
def test_invoke_monster_drops_client_reference_and_uses_server_catalog():
    goblin = make_creature("Goblin", "5.5e", id="goblin")
    fake = FakeInference()
    svc = ToolService(
        default_context={"inference": fake, "reference": {"creatures": [goblin]}},
        discover_on_init=True,
    )

    # The client's empty catalog is untrusted; the server catalog must answer the lookup.
    result = svc.invoke("monster", "goblin", client_context={"reference": {"creatures": []}})

    assert result["meta"]["creature_ids"] == ["goblin"]
    assert fake.prompts == []
