import ast
import inspect
import re
from pathlib import Path

from app.config import OllamaSettings
from app.intelligence.workflows import registry
from app.services.inference_service import MAX_QUEUE_SIZE, OllamaInferenceService
from app.type_defs import InferenceRole, InferenceService

MIGRATED_CALL_RESPONSE_PATHS = {
    "app/intelligence/tools/monster.py",
    "app/intelligence/tools/narrate.py",
    "app/intelligence/tools/rules.py",
    "app/services/adjudication_pipeline.py",
    "app/services/turn/turn_plan_guide.py",
}
DATED_EXCLUSIONS: dict[str, tuple[str, str]] = {}
ROLE_LABELED_SUBMISSION_PATHS = {
    "app/api/v1/campaign.py": InferenceRole.NARRATION,
    "app/api/v1/turn.py": InferenceRole.NARRATION,
    "app/intelligence/tools/monster.py": InferenceRole.NARRATION,
    "app/intelligence/tools/rules.py": InferenceRole.ADJUDICATION,
    "app/services/turn/turn_plan_guide.py": InferenceRole.ADJUDICATION,
}


def _source(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def _function(tree: ast.AST, name: str) -> ast.FunctionDef | ast.AsyncFunctionDef:
    matches = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and node.name == name
    ]
    assert len(matches) == 1, f"expected one {name} definition"
    return matches[0]


def _calls(node: ast.AST, name: str) -> list[ast.Call]:
    return [
        call
        for call in ast.walk(node)
        if isinstance(call, ast.Call)
        and (
            isinstance(call.func, ast.Attribute)
            and call.func.attr == name
            or isinstance(call.func, ast.Name)
            and call.func.id == name
        )
    ]


def test_llm_provider_is_service_owned_without_legacy_settings_aliases():
    service_source = _source("app/services/inference_service.py")
    client_source = "\n".join(
        p.read_text(encoding="utf-8") for p in sorted(Path("app/intelligence/client").rglob("*.py"))
    )

    assert service_source.count("OllamaClient(") == 1
    assert "OllamaClient(" not in client_source
    assert "active_model" in OllamaSettings.model_fields
    assert "verifier_model" in OllamaSettings.model_fields
    assert "model" not in OllamaSettings.model_fields
    assert "default_options" not in OllamaSettings.model_fields
    service_tree = ast.parse(service_source)
    assert not any(
        isinstance(call, ast.Call)
        and isinstance(call.func, ast.Attribute)
        and call.func.attr in {"chat", "chat_stream", "generate", "embed"}
        and any(
            keyword.arg == "model"
            and not (isinstance(keyword.value, ast.Attribute) and keyword.value.attr == "model")
            for keyword in call.keywords
        )
        for call in ast.walk(service_tree)
    )


def test_public_inference_protocol_carries_closed_role_and_profile_resolver():
    assert set(InferenceRole) == {
        InferenceRole.ADJUDICATION,
        InferenceRole.NARRATION,
    }
    for method in ("generate", "submit_workflow", "generate_tokens"):
        parameters = inspect.signature(getattr(InferenceService, method)).parameters
        assert parameters["role"].annotation in {"InferenceRole", InferenceRole}
        assert "model" not in parameters

    service_tree = ast.parse(_source("app/services/inference_service.py"))
    for method in ("_submit_resolved_workflow", "_stream_chat"):
        assert any(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "resolve_profile"
            for node in ast.walk(_function(service_tree, method))
        )


def test_public_submission_boundary_and_closed_registry_are_structural():
    registry_source = _source("app/intelligence/workflows/registry.py")
    service_tree = ast.parse(_source("app/services/inference_service.py"))
    public_model_calls = [
        node.attr
        for node in ast.walk(service_tree)
        if isinstance(node, ast.Attribute)
        and node.attr in {"chat", "chat_stream", "generate"}
        and isinstance(node.value, ast.Attribute)
        and node.value.attr == "_client"
    ]

    assert set(public_model_calls) <= {"chat", "chat_stream", "generate", "embed"}
    assert "register(" not in registry_source
    assert "MappingProxyType" in registry_source
    assert inspect.signature(registry.resolve_workflow).parameters["source"].annotation == (
        "WorkflowSubmission"
    )
    assert "STEP_REGISTRY.get(source.name)" not in registry_source
    resolve_source = ast.get_source_segment(
        registry_source,
        _function(ast.parse(registry_source), "resolve_workflow"),
    )
    assert resolve_source is not None
    assert "StepDeclaration" not in resolve_source
    assert "isinstance(source, StepDeclaration)" not in registry_source
    assert inspect.isclass(OllamaInferenceService)
    assert hasattr(OllamaInferenceService, "enqueue")
    assert hasattr(OllamaInferenceService, "cancel")
    assert "submit_workflow" not in _source("app/api/v1/session.py")
    assert "WorkflowExecutor(" not in "\n".join(
        _source(path)
        for path in ("app/services/messages.py", "app/api/v1/session.py", "app/api/v1/ws.py")
    )
    helper_source = _source("app/services/messages.py")
    route_source = "\n".join(
        _source(path) for path in ("app/api/v1/session.py", "app/api/v1/ws.py")
    )
    transport_source = helper_source + route_source
    assert "._client" not in transport_source
    assert ".chat_stream(" not in transport_source
    assert ".generate(" not in transport_source
    assert helper_source.count(".create_message(") == 1
    assert helper_source.count("inference.enqueue(") == 2
    assert ".create_message(" not in route_source
    assert "inference.enqueue(" not in route_source


def test_queue_bounds_and_closed_registry_are_structural():
    all_source = "\n".join(
        Path(path).read_text(encoding="utf-8")
        for path in Path("app/intelligence/workflows").glob("*.py")
    )

    assert MAX_QUEUE_SIZE == 3
    assert "commit(workflow_output)" in all_source
    assert registry.STEP_REGISTRY.keys() == {
        "adjudication.adjudicate",
        "adjudication.narrate",
        "plain_chat.generate",
        "rules.query_expansion",
        "rules.training_fallback",
    }


def test_workflow_provider_contract_requires_declared_closed_roles():
    contracts = ast.parse(_source("app/intelligence/workflows/contracts.py"))
    registry_tree = ast.parse(_source("app/intelligence/workflows/registry.py"))
    service_tree = ast.parse(_source("app/services/inference_service.py"))
    step_declaration = next(
        node
        for node in contracts.body
        if isinstance(node, ast.ClassDef) and node.name == "StepDeclaration"
    )
    assert any(
        isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "role"
        and node.value is None
        for node in step_declaration.body
    )

    declared_roles = {
        declaration.role
        for declarations in registry.WORKFLOW_REGISTRY.values()
        for declaration in declarations
    }
    assert declared_roles == {
        InferenceRole.ADJUDICATION,
        InferenceRole.NARRATION,
    }

    provider_protocols = [
        node
        for node in ast.walk(registry_tree)
        if isinstance(node, ast.ClassDef) and node.name == "WorkflowProvider"
    ]
    service_provider = next(
        node
        for node in ast.walk(service_tree)
        if isinstance(node, ast.ClassDef) and node.name == "_ServiceWorkflowProvider"
    )
    for owner in (*provider_protocols, service_provider):
        chat = next(
            node for node in owner.body if isinstance(node, ast.FunctionDef) and node.name == "chat"
        )
        assert "role" in [argument.arg for argument in chat.args.kwonlyargs]

    provider_call = _function(service_tree, "_submit_resolved_workflow")
    assert any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "resolve_profile"
        and any(isinstance(argument, ast.Name) and argument.id == "role" for argument in node.args)
        for node in ast.walk(provider_call)
    )


def test_reply_insert_or_revision_and_source_completion_share_one_transaction():
    repo_tree = ast.parse(_source("app/repos/messages.py"))
    commit = _function(repo_tree, "commit_inference_reply")
    transaction_blocks = [
        node
        for node in ast.walk(commit)
        if isinstance(node, ast.With)
        and any(
            isinstance(item.context_expr, ast.Call)
            and isinstance(item.context_expr.func, ast.Attribute)
            and item.context_expr.func.attr == "transaction"
            for item in node.items
        )
    ]
    assert len(transaction_blocks) == 1
    transaction_source = " ".join(
        " ".join(node.value.split())
        for node in ast.walk(transaction_blocks[0])
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    ).lower()
    assert "insert into messages" in transaction_source
    assert " 'assistant'" in transaction_source
    assert "update messages set content" in transaction_source
    assert "update messages set status = 'completed'" in transaction_source

    service_tree = ast.parse(_source("app/services/inference_service.py"))
    append_reply = _function(service_tree, "_append_reply")
    assert len(_calls(append_reply, "commit_inference_reply")) == 1
    assert not _calls(append_reply, "update_message_status")


def test_websocket_is_the_only_live_trace_subscriber():
    service_tree = ast.parse(_source("app/services/inference_service.py"))
    record_trace = _function(service_tree, "_record_workflow_trace")
    assert any(
        isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == "InferenceEventKind"
        and node.attr == "TRACE"
        for node in ast.walk(record_trace)
    )
    assert any(
        isinstance(node, ast.keyword)
        and node.arg == "trace"
        and isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Attribute)
        and node.value.func.attr == "model_dump"
        for call in _calls(record_trace, "_publish")
        for node in ast.walk(call)
    )
    subscribe = _function(service_tree, "subscribe")
    assert any(
        isinstance(node, ast.BoolOp)
        and any(
            isinstance(value, ast.Name) and value.id == "include_traces" for value in ast.walk(node)
        )
        for node in ast.walk(subscribe)
    )
    assert any(
        isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == "subscription"
        and node.attr == "include_traces"
        for node in ast.walk(_function(service_tree, "_publish"))
    )

    live_subscribers = []
    for path in Path("app/api").rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for function in (
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
        ):
            if _calls(function, "subscribe"):
                live_subscribers.append((path.as_posix(), function.name))
    assert live_subscribers == [("app/api/v1/ws.py", "_subscribe_events")]

    ws_tree = ast.parse(_source("app/api/v1/ws.py"))
    transport = _function(ws_tree, "_subscribe_events")
    subscriptions = _calls(transport, "subscribe")
    assert any(
        keyword.arg == "include_traces"
        and isinstance(keyword.value, ast.Constant)
        and keyword.value.value is True
        for call in subscriptions
        for keyword in call.keywords
    )
    ws_reply = _function(ws_tree, "_dispatch_reply_event")
    assert any(
        isinstance(node, ast.Subscript)
        and isinstance(node.slice, ast.Constant)
        and node.slice.value == "traces"
        for node in ast.walk(ws_reply)
    )


def test_app_has_no_inference_workflow_checkpoint_resume_or_persistence_surfaces():
    forbidden = re.compile(
        r"((checkpoint|resume|persist|save|load).*workflow|"
        r"workflow.*(checkpoint|resume|persist|save|load|state)|"
        r"workflowstore|storeworkflow|workflowstate)",
        re.IGNORECASE,
    )
    violations = []
    for path in sorted(Path("app").rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(
                node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef
            ) and forbidden.search(node.name):
                violations.append(f"{path}:{node.name}")
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                if forbidden.search(node.value):
                    violations.append(f"{path}:{node.value}")
                if path.is_relative_to(Path("app/api")) and re.search(
                    r"(checkpoint|resume)", node.value, re.IGNORECASE
                ):
                    violations.append(f"{path}:{node.value}")
    assert violations == []


def test_model_and_workflow_ownership_is_exclusive_across_production_modules():
    production_paths = sorted(path for path in Path("app").rglob("*.py"))
    client_owners = []
    direct_client_calls = []
    workflow_executors = []
    for path in production_paths:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "OllamaClient":
                client_owners.append(path.as_posix())
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Attribute)
                and node.value.attr == "_client"
                and node.attr in {"chat", "chat_stream", "generate", "embed"}
            ):
                direct_client_calls.append((path.as_posix(), node.attr))
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "WorkflowExecutor":
                workflow_executors.append(path.as_posix())

    assert client_owners == ["app/services/inference_service.py"]
    assert {path for path, _method in direct_client_calls} == {"app/services/inference_service.py"}
    assert workflow_executors == ["app/services/inference_service.py"]
    for method in ("chat", "chat_stream"):
        assert method in {found for _path, found in direct_client_calls}


def test_trace_bounds_cancellation_and_queue_race_contracts_are_structural():
    contracts = _source("app/intelligence/workflows/contracts.py")
    service = _source("app/services/inference_service.py")
    registry_source = _source("app/intelligence/workflows/registry.py")

    for field in (
        "workflow",
        "step",
        "generation",
        "attempt",
        "state",
        "started_at",
        "finished_at",
        "duration_ms",
        "error",
    ):
        assert f" {field}:" in contracts
    assert "ge=1, le=3" in contracts
    assert "ge=0, le=3" in contracts
    assert "duplicate workflow step" in registry_source

    cancellation = service.index("    def _cancel_job(")
    cancellation_status = service.index('"cancelled",', cancellation)
    cancellation_terminal = service.index("InferenceEventKind.CANCELLED", cancellation)
    cancellation_cleanup = service.index("self._tracked_messages.discard", cancellation)
    assert cancellation_status < cancellation_terminal < cancellation_cleanup

    enqueue = service.index("    def enqueue(")
    worker = service.index("    def _worker_loop(")
    queue_insertion = service.index("self._queue.put_nowait(job)", enqueue, worker)
    queue_rollback = service.index("self._remove_queued_job(job)", enqueue, worker)
    assert queue_insertion < queue_rollback


def test_remaining_call_response_paths_use_one_registered_boundary():
    for path in sorted(MIGRATED_CALL_RESPONSE_PATHS):
        tree = ast.parse(_source(path))
        assert not any(
            isinstance(node, ast.Attribute) and node.attr == "generate" for node in ast.walk(tree)
        ), path
        assert not any(
            isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and node.name == "generate"
            for node in ast.walk(tree)
        ), path
        source = _source(path)
        if path.endswith("narrate.py"):
            assert "AdjudicationPipeline" in source or "services.narration.narrate" in source, path
        elif path.endswith("monster.py"):
            assert "services.inference.generate_text" in source, path
        else:
            assert "submit_workflow" in source, path
        assert "message_id" in source or path.endswith("narrate.py"), path
        assert "OllamaClient" not in _source(path)


def test_final_production_inventory_has_no_direct_generation_exclusions():
    assert DATED_EXCLUSIONS == {}

    found_calls = 0
    for path_string, expected_role in ROLE_LABELED_SUBMISSION_PATHS.items():
        tree = ast.parse(_source(path_string))
        submission_calls = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and (
                isinstance(node.func, ast.Attribute)
                and node.func.attr in {"generate", "submit_workflow", "generate_text"}
                or isinstance(node.func, ast.Attribute)
                and node.func.attr == "to_thread"
                and node.args
                and isinstance(node.args[0], ast.Attribute)
                and node.args[0].attr == "generate"
            )
        ]
        assert submission_calls, path_string
        found_calls += len(submission_calls)
        for call in submission_calls:
            keywords = {keyword.arg: keyword.value for keyword in call.keywords}
            role = keywords.get("role")
            assert isinstance(role, ast.Attribute), path_string
            assert isinstance(role.value, ast.Name), path_string
            assert role.value.id == "InferenceRole", path_string
            assert role.attr == expected_role.name, path_string
            assert "model" not in keywords, path_string
            assert "request_options" not in keywords, path_string

    assert found_calls == 5
