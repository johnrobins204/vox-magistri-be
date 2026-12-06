import pytest

from app.schemas.turn import TurnDraft, TurnDraftCommitReq
from app.services.turn_workflow_service import TurnWorkflowError, TurnWorkflowService


class DraftStore:
    def __init__(self):
        self.draft = {
            "draft_id": "d-1",
            "session_id": "s-1",
            "revision": 1,
            "lifecycle": "active",
            "prompt": "I move",
            "plan": {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [{"kind": "move", "distance_feet": 5}],
            },
            "validation": {"valid": True, "errors": [], "guidance": []},
        }
        self.commits = []
        self.messages = []
        self.committed_turn = None
        self.display = None

    def get_turn_draft(self, session_id, draft_id=None):
        if session_id != "s-1":
            return None
        if draft_id is not None and draft_id != self.draft["draft_id"]:
            raise KeyError(draft_id)
        return dict(self.draft)

    def commit_turn(self, session_id, **kwargs):
        self.commits.append((session_id, kwargs))
        self.draft["lifecycle"] = "committed"
        self.committed_turn = {
            "id": "committed-1",
            "session_id": session_id,
            "draft_id": kwargs["draft_id"],
            "revision": kwargs["revision"],
            "identity": kwargs["identity"],
            "turn": kwargs["prepared_turn"],
            "committed_at": "2026-01-01T00:00:00Z",
        }
        return self.committed_turn

    def create_message(self, session_id, message_id, payload, status="queued"):
        record = {"id": message_id, "session_id": session_id, "status": status, **payload}
        self.messages.append(record)
        return record

    def list_messages(self, session_id):
        return [message for message in self.messages if message["session_id"] == session_id]

    def get_message(self, session_id, message_id):
        return next(
            (
                message
                for message in self.messages
                if message["session_id"] == session_id and message["id"] == message_id
            ),
            None,
        )

    def get_committed_turn(self, session_id, turn_identity):
        if self.committed_turn is None:
            return None
        if self.committed_turn["session_id"] != session_id:
            return None
        if turn_identity not in {
            self.committed_turn["id"],
            self.committed_turn["draft_id"],
            self.committed_turn["identity"],
        }:
            return None
        return self.committed_turn

    def save_committed_turn_display(
        self,
        session_id,
        turn_identity,
        *,
        status,
        narration=None,
        display_error=None,
        retryable=False,
        declaration_message_id=None,
        reply_message_id=None,
    ):
        self.display = {
            "session_id": session_id,
            "turn_identity": turn_identity,
            "status": status,
            "narration": narration,
            "display_error": display_error,
            "retryable": retryable,
            "declaration_message_id": declaration_message_id,
            "reply_message_id": reply_message_id,
        }
        return self.display

    def get_committed_turn_display(self, session_id, turn_identity):
        if (
            self.display is not None
            and self.display["session_id"] == session_id
            and self.display["turn_identity"] == turn_identity
        ):
            return self.display
        return None


class Economy:
    def prepare_plan(self, plan, encounter=None, **kwargs):
        class Prepared:
            pass

        prepared = Prepared()
        prepared.encounter = {"id": "e-1"}
        prepared.character = None
        prepared.resolved_steps = ()
        prepared.plan = plan.model_dump(mode="json")
        return prepared


class Tools:
    def __init__(self, narration_error=None):
        self.calls = []
        self.narration_error = narration_error

    def invoke(self, name, args="", context=None):
        self.calls.append((name, args, context))
        if name == "narrate" and self.narration_error is not None:
            raise self.narration_error
        return {"text": "Committed narration", "meta": {"tool": name}}


def test_commit_draft_prepares_then_submits_one_store_commit(monkeypatch):
    store = DraftStore()
    tools = Tools()
    economy = Economy()
    service = TurnWorkflowService(tools, store, object(), action_economy=economy)

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert len(store.commits) == 1
    assert result["status"] == "success"
    assert [call[0] for call in tools.calls] == ["narrate"]


def test_stale_draft_writes_nothing(monkeypatch):
    store = DraftStore()
    tools = Tools()
    economy = Economy()
    service = TurnWorkflowService(tools, store, object(), action_economy=economy)

    with pytest.raises(TurnWorkflowError, match="stale_revision"):
        service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=99))

    assert store.commits == []
    assert store.messages == []
    assert tools.calls == []


def test_narration_failure_after_commit_is_display_only():
    store = DraftStore()
    tools = Tools(
        narration_error=__import__("app.intelligence.tools", fromlist=["ToolError"]).ToolError(
            "display failed"
        )
    )
    service = TurnWorkflowService(tools, store, object(), action_economy=Economy())

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert len(store.commits) == 1
    assert result["status"] == "display_failed"
    assert store.draft["lifecycle"] == "committed"
    assert result["retryable"] is True
    assert result["action_evidence"] == result["outcomes"]


def test_display_state_failure_is_surfaced_as_retryable_display_failure():
    class FailingDisplayStore(DraftStore):
        def save_committed_turn_display(self, *args, **kwargs):
            raise RuntimeError("display database unavailable")

    store = FailingDisplayStore()
    service = TurnWorkflowService(Tools(), store, object(), action_economy=Economy())

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert result["status"] == "display_failed"
    assert result["retryable"] is True
    assert "display database unavailable" in result["display_error"]
    assert result["reply_message_id"] is not None
    assert len(store.commits) == 1


def test_retry_display_reconstructs_only_display_and_reuses_declaration():
    class NoReplayEconomy(Economy):
        def prepare_plan(self, *args, **kwargs):
            raise AssertionError("retry must not prepare mechanics")

    class NoRng:
        def __getattribute__(self, name):
            raise AssertionError(f"retry must not use RNG: {name}")

    store = DraftStore()
    tools = Tools(
        narration_error=__import__("app.intelligence.tools", fromlist=["ToolError"]).ToolError(
            "display failed"
        )
    )
    service = TurnWorkflowService(
        tools,
        store,
        object(),
        action_economy=Economy(),
        rng=NoRng(),
    )
    failed = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))
    declaration_id = failed["declaration_message_id"]
    commit_count = len(store.commits)

    service.action_economy = NoReplayEconomy()
    tools.narration_error = None
    tools.calls.clear()
    result = service.retry_committed_display("s-1", failed["committed_turn"]["identity"])

    assert result["status"] == "success"
    assert result["retryable"] is False
    assert result["declaration_message_id"] == declaration_id
    assert result["reply_message_id"] is not None
    assert len(store.commits) == commit_count
    assert [call[0] for call in tools.calls] == ["narrate"]
    assert "I move" in tools.calls[0][1]
    assert len([message for message in store.messages if message["role"] == "user"]) == 1
    assert store.display["status"] == "success"


def test_retry_display_is_idempotent_after_prior_success():
    store = DraftStore()
    tools = Tools()
    service = TurnWorkflowService(tools, store, object(), action_economy=Economy())
    committed = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))
    tools.calls.clear()
    commits = list(store.commits)
    messages = list(store.messages)

    replayed = service.retry_committed_display("s-1", committed["committed_turn"]["identity"])

    assert replayed["status"] == "success"
    assert replayed["reply_message_id"] == committed["reply_message_id"]
    assert tools.calls == []
    assert store.commits == commits
    assert store.messages == messages


def test_retry_display_rejects_turn_from_foreign_session():
    store = DraftStore()
    service = TurnWorkflowService(Tools(), store, object(), action_economy=Economy())
    committed = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))
    tools_calls = list(service.tool_service.calls)

    with pytest.raises(TurnWorkflowError, match="committed_turn_not_found"):
        service.retry_committed_display("s-foreign", committed["committed_turn"]["identity"])

    assert service.tool_service.calls == tools_calls
    assert len(store.commits) == 1


def test_preview_runs_plan_and_tool_preflight_without_writes_or_rng():
    class PreviewStore(DraftStore):
        def __init__(self):
            super().__init__()
            self.draft["plan"] = {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [
                    {
                        "kind": "action",
                        "action_id": "attack",
                        "tool": "attack",
                        "args": "sword vs 12",
                        "target_id": "foe",
                    }
                ],
            }

    class PreviewEconomy(Economy):
        def __init__(self):
            self.calls = []

        def prepare_plan(self, session_id_or_plan, plan_or_encounter=None, **kwargs):
            self.calls.append((session_id_or_plan, plan_or_encounter))
            return super().prepare_plan(plan_or_encounter, session_id_or_plan, **kwargs)

    class PreviewTools(Tools):
        def preflight(self, name, args="", context=None):
            self.calls.append(("preflight", name, args, context))
            return {"text": "valid", "meta": {"preflight": True}}

    store = PreviewStore()
    tools = PreviewTools()
    economy = PreviewEconomy()
    service = TurnWorkflowService(tools, store, object(), action_economy=economy)
    service.draft_service = type(
        "Drafts",
        (),
        {
            "lock_commit": lambda self, session_id, draft_id, revision: TurnDraft.model_validate(
                store.draft
            )
        },
    )()

    result = service.preview_draft("s-1", "d-1", 1)

    assert result.validation.valid is True
    assert store.commits == []
    assert store.messages == []
    assert [call[0] for call in tools.calls] == ["preflight"]
    assert len(economy.calls) == 1


def test_later_tool_failure_leaves_attack_and_economy_uncommitted():
    class FailingStore(DraftStore):
        def __init__(self):
            super().__init__()
            self.draft["plan"] = {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [
                    {
                        "kind": "action",
                        "action_id": "attack",
                        "tool": "attack",
                        "args": "sword vs 12",
                        "target_id": "foe",
                    },
                    {"kind": "action", "action_id": "dash", "tool": "roll", "args": "1d20"},
                ],
            }

    class FailingTools(Tools):
        def preflight(self, name, args="", context=None):
            return {"text": "valid", "meta": {}}

        def invoke(self, name, args="", context=None):
            self.calls.append((name, args, context))
            if name == "attack":
                return {
                    "text": "hit",
                    "meta": {
                        "pending_effect": {
                            "kind": "combat.damage",
                            "amount": 4,
                            "target_id": "foe",
                        }
                    },
                }
            raise __import__("app.intelligence.tools", fromlist=["ToolError"]).ToolError(
                "later failure"
            )

    store = FailingStore()
    service = TurnWorkflowService(
        FailingTools(),
        store,
        object(),
        action_economy=Economy(),
    )

    with pytest.raises(TurnWorkflowError, match="later failure"):
        service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert store.commits == []
    assert store.messages == []
    assert store.draft["lifecycle"] == "active"
