"""Pattern linter: mechanical checks for accepted patterns in docs/patterns/.

Each test names the pattern it enforces, so agents get a one-line failure instead of
re-reading the pattern docs. Add a check here when a new pattern has a checkable rule,
then mark the pattern "enforced" in docs/patterns/INDEX.md.
"""

import ast
import re
from pathlib import Path

import pytest

from app.services.messages import RESERVED_META_KEYS

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "app"
TESTS = ROOT / "tests"
TOOLS = APP / "intelligence" / "tools"
OLLAMA_CLIENT_DIR = APP / "intelligence" / "client"
OLLAMA_CLIENT_FILES = frozenset(OLLAMA_CLIENT_DIR.rglob("*.py"))
INFERENCE_SERVICE = APP / "services" / "inference_service.py"

LOGGER = APP / "services" / "logger.py"
REPOS = APP / "repos" / "__init__.py"
LEGACY_REPOS = APP / "services" / "repos.py"
SQLITE_DB = APP / "repos" / "db.py"
REPO_HELPERS = APP / "repos" / "repo_helpers.py"
PRINT_ALLOWED: set[Path] = set()
CURRENT_DOCS = (
    ROOT / ".github" / "copilot-instructions.md",
    ROOT / "README.md",
    ROOT / "docs" / "api" / "openapi.json",
    ROOT / "docs" / "api" / "websocket.md",
    ROOT / "docs" / "patterns" / "INDEX.md",
    ROOT / "docs" / "patterns" / "architecture" / "PAT-ARCH-015-unified-ollama-streaming.md",
    ROOT / "docs" / "vox-magistri-enterprise-architecture-overview.md",
)


def _parse(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def _imports(path: Path) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(_parse(path)):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            names.add(module)
            names.update(f"{module}.{alias.name}" for alias in node.names)
    return names


def _importers(files, banned: tuple[str, ...]) -> list[str]:
    hits = []
    for path in files:
        bad = sorted(
            name
            for name in _imports(path)
            if any(name == b or name.startswith(b + ".") for b in banned)
        )
        if bad:
            hits.append(f"{path.relative_to(ROOT)} imports {bad}")
    return hits


def _py(directory: Path):
    return sorted(directory.rglob("*.py"))


def test_req_0094_websocket_only_active_inventory_has_no_retired_transport_markers():
    forbidden = (
        "text/" + "event-stream",
        "StreamingResponse",
        "_frame(",
        "Server-Sent",
        '"/sessions/{session_id}/messages/{message_id}/stream"',
    )
    standalone_sse = re.compile(r"\bS" + r"S" + r"E\b")
    active_files = [*_py(APP), *(_path for _path in _py(TESTS) if _path.name != "test_patterns.py")]
    active_files.extend(CURRENT_DOCS)
    offenders = [
        f"{path.relative_to(ROOT)}: {marker}"
        for path in active_files
        if path.exists()
        for marker in forbidden
        if marker in path.read_text(encoding="utf-8")
    ]
    offenders.extend(
        f"{path.relative_to(ROOT)}: standalone SSE term"
        for path in active_files
        if path.exists() and standalone_sse.search(path.read_text(encoding="utf-8"))
    )
    assert offenders == []


def test_req_0094_websocket_only_historical_links_remain_resolvable():
    references = (
        (
            ROOT
            / "docs"
            / "patterns"
            / "architecture"
            / "PAT-ARCH-003-prompt-pipeline-in-worker.md",
            "ADR-0024",
            ROOT / "docs" / "adr",
        ),
        (
            ROOT / "docs" / "patterns" / "architecture" / "PAT-ARCH-004-slash-tools-in-worker.md",
            "ADR-0024",
            ROOT / "docs" / "adr",
        ),
        (
            TESTS / "api" / "test_ws_session.py",
            "SPEC-0052",
            ROOT / "docs" / "specs",
        ),
        (
            ROOT / "docs" / "adr" / "0057-registered-ephemeral-inference-workflows.md",
            "SPEC-0075",
            ROOT / "docs" / "specs",
        ),
        (
            CURRENT_DOCS[5],
            "ADR-0064",
            ROOT / "docs" / "adr",
        ),
    )
    for source, target, directory in references:
        assert source.exists()
        assert target in source.read_text(encoding="utf-8")
        filename_prefix = target if target.startswith("SPEC-") else target.removeprefix("ADR-")
        assert any(directory.glob(f"{filename_prefix}-*.md"))


@pytest.mark.regression
def test_pat_code_001_no_stdlib_logging_or_print_in_app():
    offenders = []
    for path in _py(APP):
        if path == LOGGER:
            continue
        for node in ast.walk(_parse(path)):
            where = f"{path.relative_to(ROOT)}:{getattr(node, 'lineno', 0)}"
            if isinstance(node, ast.Call):
                func = node.func
                if isinstance(func, ast.Attribute) and func.attr == "getLogger":
                    offenders.append(f"{where}: getLogger() (use get_logger)")
                if isinstance(func, ast.Name) and func.id == "print" and path not in PRINT_ALLOWED:
                    offenders.append(f"{where}: print()")
            elif isinstance(node, ast.ImportFrom) and node.module == "logging":
                if any(alias.name == "getLogger" for alias in node.names):
                    offenders.append(f"{where}: from logging import getLogger")
    assert not offenders, offenders


@pytest.mark.regression
def test_pat_arch_002_sqlite3_only_in_the_database_owner():
    connection_owners = {
        path.relative_to(ROOT).as_posix()
        for path in _py(APP)
        for node in ast.walk(_parse(path))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "sqlite3"
        and node.func.attr == "connect"
    }
    assert connection_owners == {"app/repos/db.py"}


@pytest.mark.regression
def test_pat_arch_001_routers_never_touch_the_store_implementation():
    assert not _importers(
        _py(APP / "api"), ("sqlite3", "app.services.repos", "app.services.build_services")
    )


@pytest.mark.regression
def test_pat_arch_003_prompt_package_is_pure():
    banned = (
        "sqlite3",
        "httpx",
        "requests",
        "app.services.repos",
        "app.services.inference_service",
        "app.intelligence.client",
        "app.deps",
    )
    assert not _importers([*APP.joinpath("intelligence", "prompts").rglob("*.py")], banned)


def test_pat_arch_028_prompt_builder_inventory_is_bounded():
    """REQ-0071 migration ratchet: no prompt owner may survive outside the package."""
    canonical_package = APP / "intelligence" / "prompts"
    actual_builders: set[str] = set()
    actual_builder_functions: dict[str, set[str]] = {}
    actual_orchestration: dict[str, set[str]] = {}
    inline_builders: set[str] = set()

    for path in _py(APP):
        if canonical_package in path.parents:
            continue
        tree = _parse(path)
        relative = path.relative_to(ROOT).as_posix()
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
                if "prompt" in node.name.casefold():
                    if (relative, node.name) in {
                        ("app/api/v1/campaign.py", "suggest_campaign_prompt"),
                        (
                            "app/services/opening_narration.py",
                            "build_opening_narration_prompt",
                        ),
                    }:
                        actual_orchestration.setdefault(relative, set()).add(node.name)
                    else:
                        actual_builders.add(relative)
                        actual_builder_functions.setdefault(relative, set()).add(node.name)
                has_generate = any(
                    isinstance(child, ast.Call)
                    and (
                        isinstance(child.func, ast.Name)
                        and child.func.id == "generate"
                        or isinstance(child.func, ast.Attribute)
                        and child.func.attr == "generate"
                    )
                    for child in ast.walk(node)
                )
                if has_generate and any(
                    isinstance(child, ast.Assign)
                    and any(
                        isinstance(target, ast.Name) and target.id == "prompt"
                        for target in child.targets
                    )
                    and isinstance(child.value, ast.Constant | ast.JoinedStr)
                    for child in ast.walk(node)
                ):
                    inline_builders.add(relative)

    assert actual_builders == set()
    assert actual_builder_functions == {}
    assert actual_orchestration == {
        "app/api/v1/campaign.py": {"suggest_campaign_prompt"},
        "app/services/opening_narration.py": {"build_opening_narration_prompt"},
    }
    assert inline_builders == set()


def test_pat_arch_028_prompt_assembly_ratchet_covers_all_production_python():
    canonical_package = APP / "intelligence" / "prompts"
    orchestration_exceptions = {
        (
            "app/api/v1/campaign.py",
            "suggest_campaign_prompt",
            "HTTP orchestration delegates literal bytes to the canonical facade",
        ),
        (
            "app/services/opening_narration.py",
            "build_opening_narration_prompt",
            "service orchestration delegates literal bytes to the canonical facade",
        ),
    }
    exceptions_by_surface = {
        (relative, function): justification
        for relative, function, justification in orchestration_exceptions
    }
    actual_exceptions: dict[tuple[str, str], str] = {}
    offenders: list[str] = []

    for path in _py(APP):
        if canonical_package in path.parents:
            continue
        relative = path.relative_to(ROOT).as_posix()
        tree = _parse(path)
        for node in ast.walk(tree):
            where = f"{relative}:{getattr(node, 'lineno', 0)}"
            if (
                isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
                and "prompt" in node.name.casefold()
            ):
                surface = (relative, node.name)
                if surface in exceptions_by_surface:
                    actual_exceptions[surface] = exceptions_by_surface[surface]
                else:
                    offenders.append(f"{where}: prompt owner outside canonical package")
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
                names = {
                    getattr(child, "id", getattr(child, "attr", "")).casefold()
                    for child in ast.walk(node)
                    if isinstance(child, ast.Name | ast.Attribute)
                }
                if names & {
                    "prompt",
                    "system",
                    "system_prompt",
                    "content",
                    "message",
                    "messages",
                }:
                    offenders.append(f"{where}: prompt concatenation")
            if isinstance(node, ast.AnnAssign | ast.Assign | ast.AugAssign):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                if (
                    isinstance(node, ast.AugAssign)
                    and any(
                        isinstance(target, ast.Name)
                        and target.id.casefold() in {"prompt", "messages"}
                        for target in targets
                    )
                    or any(_is_prompt_message_target(target) for target in targets)
                ):
                    offenders.append(f"{where}: prompt/message mutation")
            if isinstance(node, ast.Call) and _is_inference_call(node):
                argument = node.args[0] if node.args else None
                if argument is not None and (
                    isinstance(argument, ast.Constant | ast.JoinedStr)
                    or _contains_literal_prompt_assembly(argument)
                ):
                    offenders.append(f"{where}: inline prompt passed to inference")
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr in {"append", "extend", "insert", "update"}
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id.casefold() in {"prompt", "message", "messages"}
            ):
                offenders.append(f"{where}: prompt/message mutation")

    assert actual_exceptions.keys() == exceptions_by_surface.keys()
    assert offenders == []


def _is_prompt_message_target(node: ast.expr) -> bool:
    return isinstance(node, ast.Subscript) and (
        isinstance(node.value, ast.Name)
        and node.value.id.casefold() in {"prompt", "message", "messages"}
        or isinstance(node.value, ast.Attribute)
        and node.value.attr.casefold() in {"prompt", "message", "messages"}
    )


def _is_inference_call(node: ast.Call) -> bool:
    if isinstance(node.func, ast.Attribute):
        return node.func.attr == "generate"
    return isinstance(node.func, ast.Name) and node.func.id == "generate"


def _contains_literal_prompt_assembly(node: ast.AST) -> bool:
    return isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add)


def test_pat_arch_028_prompt_facade_owns_final_chat_assembly():
    facade = APP / "intelligence" / "prompts" / "__init__.py"
    facade_tree = _parse(facade)
    private_exports = {
        name.value
        for node in ast.walk(facade_tree)
        if isinstance(node, ast.Constant)
        and isinstance((name := node), ast.Constant)
        and isinstance(name.value, str)
        and name.value.startswith("_")
    }
    production = [path for path in _py(APP) if APP / "intelligence" / "prompts" not in path.parents]
    offenders = []
    for path in production:
        tree = _parse(path)
        relative = path.relative_to(ROOT).as_posix()
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.ImportFrom)
                and node.module
                and node.module.startswith("app.intelligence.prompts.")
            ):
                offenders.append(f"{relative}:{node.lineno}: implementation import")
            if (
                relative == "app/services/inference_service.py"
                and isinstance(node, ast.BinOp)
                and isinstance(node.op, ast.Add)
                and any(
                    isinstance(child, ast.Name | ast.Attribute)
                    and getattr(child, "id", getattr(child, "attr", ""))
                    in {
                        "system",
                        "content",
                    }
                    for child in ast.walk(node)
                )
            ):
                offenders.append(f"{relative}:{node.lineno}: local prompt concatenation")
            if relative == "app/services/inference_service.py" and isinstance(
                node, ast.Assign | ast.AnnAssign
            ):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                if any(
                    isinstance(target, ast.Subscript)
                    and isinstance(target.value, ast.Name)
                    and target.value.id in {"messages", "message"}
                    for target in targets
                ):
                    offenders.append(f"{relative}:{node.lineno}: message content mutation")
    assert private_exports == set()
    assert offenders == []


WORLD_MENTIONS = APP / "intelligence" / "world_mentions.py"
ADJUDICATION = APP / "intelligence" / "adjudication.py"


def test_pat_arch_012_world_mention_detector_is_pure():
    # Vacuous until REQ-0028 creates the module (ADR-0013 fixes this path).
    banned = (
        "sqlite3",
        "httpx",
        "requests",
        "app.services",
        "app.intelligence.client",
        "app.deps",
    )
    files = [WORLD_MENTIONS] if WORLD_MENTIONS.exists() else []
    assert not _importers(files, banned)


def test_pat_arch_023_adjudication_assembly_is_pure():
    # Vacuous until REQ-0053 creates the module (ADR-0035 fixes this path).
    banned = (
        "sqlite3",
        "httpx",
        "requests",
        "app.services",
        "app.intelligence.client",
        "app.deps",
    )
    files = [ADJUDICATION] if ADJUDICATION.exists() else []
    assert not _importers(files, banned)


def test_action_economy_executor_is_pure_typed_domain_code():
    executor = APP / "services" / "action_economy" / "action_economy_executor.py"
    assert executor.exists()
    banned = (
        "app.type_defs",
        "app.deps",
        "app.services.repos",
        "app.services.action_economy.action_economy_service",
        "app.api",
    )
    assert not _importers([executor], banned)
    source = executor.read_text(encoding="utf-8")
    assert "SessionStore" not in source
    assert "Any" not in source


def test_action_economy_package_owns_one_copy_of_each_surface():
    package = APP / "models" / "action_economy"
    assert not (APP / "models" / "action_economy.py").exists()
    assert {path.name for path in package.glob("*.py")} == {
        "__init__.py",
        "state.py",
        "resources.py",
        "actors.py",
    }

    expected_classes = {
        "state.py": {
            "MovementState",
            "FiniteActionEconomy",
            "PlanProgress",
            "ParticipantEconomyState",
        },
        "resources.py": {"PersistentResource", "PersistentResourceState"},
        "actors.py": {
            "EconomyCombatStats",
            "PersistentEconomyProfile",
            "NPCProfile",
            "ResolvedActor",
        },
    }
    for filename, expected in expected_classes.items():
        classes = {
            node.name for node in _parse(package / filename).body if isinstance(node, ast.ClassDef)
        }
        assert classes == expected

    definitions = {}
    for path in package.glob("*.py"):
        for node in _parse(path).body:
            if isinstance(node, ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
                definitions.setdefault(node.name, []).append(path.name)
    assert not {
        name: files
        for name, files in definitions.items()
        if len(files) > 1
        and name
        in {
            "validate_economy_profile_document",
            "project_legacy_economy_profile",
            "decode_persistent_resource",
            "decode_persistent_resource_state",
            "_spellcasting_legacy_document",
            "_proficiencies_legacy_document",
        }
    }

    resource = package / "resources.py"
    resource_tree = _parse(resource)
    resource_model = next(
        node
        for node in resource_tree.body
        if isinstance(node, ast.ClassDef) and node.name == "PersistentResource"
    )
    resource_methods = {
        node.name
        for node in resource_model.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    assert not {"__getitem__", "_accept_legacy_spellings"} & resource_methods


def test_pat_arch_013_kind_is_a_reserved_server_meta_key():
    # T-6 (SPEC-0021): clients cannot set meta.kind; the server computes it at save time.
    assert "kind" in RESERVED_META_KEYS


SLASH_TEXT_SNIFF = re.compile(r"startsWith\(['\"]/['\"]\)")


def test_pat_arch_013_no_slash_text_sniffing():
    # T-21 (SPEC-0021): the frontend classifies messages by meta.kind, never by a leading '/'.
    # lib/slash.ts is the one exception: it parses the composer draft, not a message.
    frontend_src = ROOT / "frontend" / "src"
    allowed = frontend_src / "features" / "session" / "slash.ts"
    offenders = [
        path.relative_to(ROOT).as_posix()
        for pattern in ("*.ts", "*.tsx")
        for path in sorted(frontend_src.rglob(pattern))
        if path != allowed and SLASH_TEXT_SNIFF.search(path.read_text(encoding="utf-8"))
    ]
    assert not offenders, f"files sniff slash text (use meta.kind / replyIndex): {offenders}"


def _tool_modules():
    return [
        p
        for p in sorted(TOOLS.glob("*.py"))
        if not p.name.startswith("_")
        and p.name not in {"sdk.py", "tool_handler.py", "tool_schema.py"}
    ]


def _top_level_names(path: Path) -> set[str]:
    names: set[str] = set()
    for node in _parse(path).body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
            names.add(node.name)
        elif isinstance(node, ast.Assign):
            names.update(t.id for t in node.targets if isinstance(t, ast.Name))
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            names.add(node.target.id)
    return names


@pytest.mark.parametrize("path", _tool_modules(), ids=lambda p: p.name)
def test_pat_arch_004_tool_modules_follow_the_contract(path):
    assert {"NAME", "DESCRIPTION", "run"} <= _top_level_names(
        path
    ), "tool needs NAME, DESCRIPTION and run()"


def test_pat_arch_004_tools_use_the_inference_service_boundary():
    offenders = []
    for path in _tool_modules():
        for node in ast.walk(_parse(path)):
            if isinstance(node, ast.Import | ast.ImportFrom):
                if isinstance(node, ast.Import):
                    names = {alias.name for alias in node.names}
                else:
                    names = {node.module} if node.module else set()
                if any(
                    n == "app.intelligence.client"
                    or n.startswith("app.intelligence.client.")
                    or n == "app.services.inference_service"
                    for n in names
                ):
                    offenders.append(f"{path.relative_to(ROOT)}: transport/service import")
            if isinstance(node, ast.Attribute) and node.attr in {"client", "_client"}:
                offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}: raw client access")
    assert not offenders, offenders


@pytest.mark.regression
def test_pat_arch_003_004_model_transport_is_service_owned():
    allowed = {*OLLAMA_CLIENT_FILES, INFERENCE_SERVICE}
    offenders = []
    for path in _py(APP):
        if path in allowed:
            continue
        for node in ast.walk(_parse(path)):
            where = f"{path.relative_to(ROOT)}:{getattr(node, 'lineno', 0)}"
            if isinstance(node, ast.Import):
                if any(alias.name == "httpx" for alias in node.names):
                    offenders.append(f"{where}: direct httpx access")
            elif (
                isinstance(node, ast.ImportFrom)
                and node.module
                and (
                    node.module == "app.intelligence.client"
                    or node.module.startswith("app.intelligence.client.")
                )
            ):
                if any(alias.name == "OllamaClient" for alias in node.names):
                    offenders.append(f"{where}: OllamaClient import")
            elif isinstance(node, ast.Attribute) and node.attr in {"client", "_client"}:
                offenders.append(f"{where}: raw model client access")
            elif isinstance(node, ast.Name) and node.id == "OllamaClient":
                offenders.append(f"{where}: OllamaClient use")
    assert not offenders, offenders
    bad_imports = _importers([path], ("sqlite3", "app.services.repos", "app.deps"))
    assert not bad_imports, "tools never touch the store directly"
    source = path.read_text(encoding="utf-8")
    assert "dnd_data" not in source, "tools read context['reference'], never dnd_data/"
    assert "app/reference" not in source, "tools read context['reference'], never the JSON files"


def test_ollama_transport_has_one_async_pool():
    client_trees = [_parse(path) for path in sorted(OLLAMA_CLIENT_FILES)]
    direct_calls = {
        "get",
        "post",
        "request",
        "stream",
        "Client",
    }
    offenders = []
    pools = []
    pool_requests = []
    for node in (n for client_tree in client_trees for n in ast.walk(client_tree)):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if (
            isinstance(func, ast.Attribute)
            and isinstance(func.value, ast.Name)
            and func.value.id == "httpx"
        ):
            if func.attr == "AsyncClient":
                pools.append(node)
            elif func.attr in direct_calls:
                offenders.append(f"{node.lineno}: httpx.{func.attr}")
        if (
            isinstance(func, ast.Attribute)
            and func.attr in {"get", "post", "stream"}
            and ast.unparse(func.value) == "self._http"
        ):
            pool_requests.append((node.lineno, ast.unparse(func.value)))

    assert len(pools) == 1, "OllamaClient must construct exactly one httpx.AsyncClient"
    assert not offenders, offenders
    assert pool_requests
    assert {receiver for _, receiver in pool_requests} == {
        "self._http"
    }, "all Ollama calls must reuse self._http"

    for path in _py(APP):
        if path in OLLAMA_CLIENT_FILES:
            continue
        for node in ast.walk(_parse(path)):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "httpx"
            ):
                offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}: raw httpx call")
    assert not offenders, offenders


@pytest.mark.regression
def test_pat_arch_008_migration_ladder_is_contiguous_and_additive():
    ladder = None
    for node in _parse(SQLITE_DB).body:
        target = node.target if isinstance(node, ast.AnnAssign) else None
        if isinstance(target, ast.Name) and target.id == "_MIGRATIONS":
            ladder = ast.literal_eval(node.value)
    assert ladder, "_MIGRATIONS ladder not found"
    assert [step[0] for step in ladder] == list(range(2, 2 + len(ladder)))
    for _, table, column, ddl in ladder:
        if column is None:
            assert ddl.startswith(f"CREATE TABLE IF NOT EXISTS {table} (")
        else:
            assert ddl.upper().startswith(f"ALTER TABLE {table} ADD COLUMN {column}".upper())
    assert ladder[1][:3] == (3, "world_entities", None)


# SPEC-0047 cleanup inventories (PAT-SPEC-001).
ADJUDICATION = APP / "intelligence" / "adjudication.py"
ADJUDICATION_PIPELINE = APP / "services" / "adjudication_pipeline.py"
NARRATE = APP / "intelligence" / "tools" / "narrate.py"
GAME_MUTATION_SERVICE = APP / "services" / "game_mutation_service.py"
TURN_WORKFLOW_SERVICE = APP / "services" / "turn" / "turn_workflow_service.py"
TURN_WORKFLOW_DISPLAY = APP / "services" / "turn" / "turn_workflow_display.py"
TURN_WORKFLOW_PROJECTION = APP / "services" / "turn" / "turn_workflow_projection.py"
TOOL_INTENT_RESOLVER = APP / "services" / "tool_intent_resolver.py"
CONFIG = APP / "config.py"
TST_SCRIPT = APP / "tst.py"


def _assigned_names(path: Path) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(_parse(path)):
        if isinstance(node, ast.Assign):
            names.update(target.id for target in node.targets if isinstance(target, ast.Name))
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            names.add(node.target.id)
    return names


def _export_names(path: Path) -> set[str]:
    tree = _parse(path)
    for node in tree.body:
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == "__all__"
        ):
            return set(ast.literal_eval(node.value))
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "__all__" for target in node.targets
        ):
            return set(ast.literal_eval(node.value))
    return set()


def test_cleanup_parser_alias_and_state_alias_inventory():
    removed_names = {
        "parse_adjudicator_json",
        "parse_narrator_json",
        "parse_adjudication_output",
        "parse_contract_json",
        "parse_fenced_json",
        "assemble_explicit_last_turn_state",
    }

    names = _assigned_names(ADJUDICATION)
    assert names.isdisjoint(removed_names)
    top_level = _top_level_names(ADJUDICATION)
    assert "parse_adjudicator_output" in top_level
    assert "parse_narrator_output" in top_level
    assert "assemble_adjudication_state" in top_level
    assert "assemble_last_turn_adjudication_state" in top_level
    assert "_parse_fenced_json" in top_level

    exports = _export_names(ADJUDICATION)
    assert exports.isdisjoint(removed_names)
    assert exports.isdisjoint(
        {"parse_contract_alias", "parse_output_alias", "assemble_last_turn_alias"}
    )

    text = ADJUDICATION.read_text(encoding="utf-8")
    assert not any(name + " =" in text for name in removed_names)


def test_cleanup_mutation_registry_alias_inventory():
    names = _assigned_names(GAME_MUTATION_SERVICE)
    assert {name for name in names if name.endswith("REGISTRY")} == {"TYPE_REGISTRY"}

    removed_method_aliases = {
        "apply",
        "execute",
        "apply_mutation",
        "execute_mutation",
        "mutate_character",
        "list_mutation_audit",
    }
    tree = _parse(GAME_MUTATION_SERVICE)
    method_names = {
        node.name
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    assert method_names.isdisjoint(removed_method_aliases)
    assert {"mutate", "prepare", "list_audit"} <= method_names

    exports = _export_names(GAME_MUTATION_SERVICE)
    assert {name for name in exports if name.endswith("REGISTRY")} == {"TYPE_REGISTRY"}


def test_cleanup_flexible_annotations_are_named_only():
    pipeline = _parse(ADJUDICATION_PIPELINE)
    constructor = next(
        (
            node
            for cls in pipeline.body
            if isinstance(cls, ast.ClassDef)
            if cls.name == "AdjudicationPipeline"
            for node in cls.body
            if isinstance(node, ast.FunctionDef) and node.name == "__init__"
        ),
        None,
    )
    assert constructor is not None
    positional = {arg.arg: arg for arg in constructor.args.args}
    keyword_only = {arg.arg: arg for arg in constructor.args.kwonlyargs}
    annotations = {
        name: ast.unparse(arg.annotation) if arg.annotation is not None else None
        for name, arg in (positional | keyword_only).items()
    }
    assert annotations == {
        "self": None,
        "inference": "InferenceService",
        "enable_adjudication": "bool",
        "voice": "VoiceParams | None",
        "prompts": "PromptSettings | None",
        "narrator_voice": "VoiceParams | None",
    }

    narrate = _parse(NARRATE)
    run = next(
        (node for node in narrate.body if isinstance(node, ast.FunctionDef) and node.name == "run"),
        None,
    )
    assert run is not None
    assert [arg.arg for arg in run.args.args] == ["args", "context"]
    anns = [ast.unparse(arg.annotation) for arg in run.args.args]
    assert anns[0] == "str" and anns[1] in {
        "NarrateToolContext",
        "ToolContext | NarrateToolContext",
    }
    assert ast.unparse(run.returns) == "NarrateToolResult"


def test_cleanup_collaborator_contract_is_explicit():
    workflow = _parse(TURN_WORKFLOW_SERVICE)
    constructor = next(
        node
        for cls in workflow.body
        if isinstance(cls, ast.ClassDef) and cls.name == "TurnWorkflowService"
        for node in cls.body
        if isinstance(node, ast.FunctionDef) and node.name == "__init__"
    )
    positional = {arg.arg: arg for arg in constructor.args.args}
    keyword_only = {arg.arg: arg for arg in constructor.args.kwonlyargs}
    annotations = {
        name: ast.unparse(arg.annotation) if arg.annotation is not None else None
        for name, arg in (positional | keyword_only).items()
    }
    assert annotations["tool_service"] == "ToolServiceProtocol"
    assert annotations["store"] == "SessionStore"
    assert annotations["action_economy"] == "ActionEconomyProtocol | None"
    assert annotations["rng"] == "DiceRngProtocol | None"
    assert set(annotations) == {
        "self",
        "tool_service",
        "store",
        "action_economy",
        "rng",
    }
    assert "Any" not in annotations["action_economy"]
    assert "object" not in " ".join(value for value in annotations.values() if value is not None)

    type_defs = _parse(APP / "type_defs.py")
    protocols = {
        node.name: node
        for node in type_defs.body
        if isinstance(node, ast.ClassDef)
        and "Protocol" in {ast.unparse(base) for base in node.bases}
    }
    economy_protocol = protocols["ActionEconomyProtocol"]
    assert {node.name for node in economy_protocol.body if isinstance(node, ast.FunctionDef)} == {
        "prepare_plan",
        "preview",
        "prepare_commit",
        "commit_step",
    }

    economy = _parse(APP / "services" / "action_economy" / "action_economy_service.py")
    constructor = next(
        node
        for cls in economy.body
        if isinstance(cls, ast.ClassDef) and cls.name == "ActionEconomyService"
        for node in cls.body
        if isinstance(node, ast.FunctionDef) and node.name == "__init__"
    )
    constructor_args = [*constructor.args.args, *constructor.args.kwonlyargs]
    assert {arg.arg for arg in constructor_args} == {"self", "index", "store"}
    assert ast.unparse(next(arg.annotation for arg in constructor_args if arg.arg == "store")) == (
        "SessionStore | None"
    )
    callable_store_probes = [
        node
        for node in ast.walk(economy)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "getattr"
        and len(node.args) >= 2
        and isinstance(node.args[0], ast.Attribute)
        and ast.unparse(node.args[0]) == "self.store"
    ]
    assert len(callable_store_probes) == 0


def test_cleanup_draft_service_is_not_a_workflow_dependency():
    workflow = _parse(TURN_WORKFLOW_SERVICE)
    constructor = next(
        node
        for cls in workflow.body
        if isinstance(cls, ast.ClassDef) and cls.name == "TurnWorkflowService"
        for node in cls.body
        if isinstance(node, ast.FunctionDef) and node.name == "__init__"
    )
    constructor_args = [*constructor.args.args, *constructor.args.kwonlyargs]
    assert all(arg.arg != "draft_service" for arg in constructor_args)

    type_defs = _parse(APP / "type_defs.py")
    protocol = next(
        node
        for node in type_defs.body
        if isinstance(node, ast.ClassDef) and node.name == "TurnDraftLifecycleProtocol"
    )
    assert {node.name for node in protocol.body if isinstance(node, ast.FunctionDef)} == {
        "start_turn",
        "update_draft",
        "preview",
        "record_interview_error",
        "cancel_turn",
        "restart_turn",
        "lock_commit",
    }

    workflow_calls = {
        node.attr
        for node in ast.walk(workflow)
        if isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Attribute)
        and isinstance(node.value.value, ast.Name)
        and node.value.value.id == "self"
        and node.value.attr == "action_economy"
    }
    assert workflow_calls == {"prepare_plan", "prepare_commit"}
    action_economy_probes = 0
    for node in ast.walk(workflow):
        if (
            (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "getattr"
            )
            and len(node.args) > 1
            and ast.literal_eval(node.args[1])
            in {
                "prepare_plan",
                "prepare_commit",
            }
        ):
            action_economy_probes += 1
    assert action_economy_probes == 0


def test_cleanup_plan_guide_contract_has_one_protocol_and_no_probes_or_aliases():
    type_defs = _parse(APP / "type_defs.py")
    protocol = next(
        node
        for node in type_defs.body
        if isinstance(node, ast.ClassDef) and node.name == "TurnPlanGuideProtocol"
    )
    methods = [node for node in protocol.body if isinstance(node, ast.FunctionDef)]
    assert [node.name for node in methods] == ["plan"]
    assert ast.unparse(methods[0].returns) == "'TurnPlanProposal'"

    draft = _parse(APP / "services" / "turn" / "turn_draft_service.py")
    constructor = next(
        node
        for cls in draft.body
        if isinstance(cls, ast.ClassDef) and cls.name == "TurnDraftService"
        for node in cls.body
        if isinstance(node, ast.FunctionDef) and node.name == "__init__"
    )
    plan_guide = next(arg for arg in constructor.args.args if arg.arg == "plan_guide")
    assert ast.unparse(plan_guide.annotation) == "TurnPlanGuideProtocol | None"

    guide = _parse(APP / "services" / "turn" / "turn_plan_guide.py")
    for node in ast.walk(guide):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "getattr"
        if isinstance(node, ast.Assign):
            assert {
                target.id for target in node.targets if isinstance(target, ast.Name)
            }.isdisjoint({"guide", "resolve", "generate", "IntentToPlanGuide", "TurnPlanService"})


def test_cleanup_dead_and_inert_candidate_inventory_is_explicit():
    assert not TOOL_INTENT_RESOLVER.exists()
    config = _parse(CONFIG)
    config_fields = {
        target.id
        for node in ast.walk(config)
        if isinstance(node, ast.AnnAssign)
        for target in [node.target]
        if isinstance(target, ast.Name)
    }
    assert "enable_auth" not in config_fields
    assert not TST_SCRIPT.exists()

    proposal_refs = set()
    for path in _py(APP):
        tree = _parse(path)
        if any(
            (
                isinstance(node, ast.Name)
                and node.id == "proposed_character_mutations"
                or isinstance(node, ast.FunctionDef)
                and node.name == "proposed_character_mutations"
            )
            for node in ast.walk(tree)
        ):
            proposal_refs.add(path.relative_to(ROOT).as_posix())
    assert proposal_refs == set()


def test_cleanup_requires_one_adjudication_pipeline_path():
    duplicate_prompt_refs = {
        path.relative_to(ROOT).as_posix()
        for path in _py(APP)
        if "build_adjudicator_prompt" in path.read_text(encoding="utf-8")
        or "parse_adjudication_json" in path.read_text(encoding="utf-8")
        or "parse_adjudicator_output" in path.read_text(encoding="utf-8")
    }
    assert duplicate_prompt_refs <= {
        "app/intelligence/adjudication.py",
        "app/services/adjudication_pipeline.py",
        "app/schemas/adjudication.py",
    }

    narrate_text = NARRATE.read_text(encoding="utf-8")
    pipeline_text = (ROOT / "app/services/adjudication_pipeline.py").read_text(encoding="utf-8")
    assert "AdjudicationPipeline" in pipeline_text
    assert "build_adjudicator_prompt" not in narrate_text
    assert "parse_adjudication_json" not in narrate_text


def test_cleanup_private_display_boundary_is_retired_from_workflow():
    tree = _parse(TURN_WORKFLOW_SERVICE)
    assert not any(
        isinstance(node, ast.FunctionDef) and node.name == "_display_narration"
        for node in ast.walk(tree)
    )
    assert {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)}.isdisjoint(
        {"_modules", "_registry"}
    )


def test_cleanup_hotspot_line_ceiling_is_ratchet_only():
    assert REPOS.stat().st_size > 0
    assert len(REPOS.read_text(encoding="utf-8").splitlines()) <= 1400
    if REPO_HELPERS.exists():
        assert len(REPO_HELPERS.read_text(encoding="utf-8").splitlines()) <= 500
    assert len(TURN_WORKFLOW_SERVICE.read_text(encoding="utf-8").splitlines()) <= 800
    if TURN_WORKFLOW_DISPLAY.exists():
        assert len(TURN_WORKFLOW_DISPLAY.read_text(encoding="utf-8").splitlines()) <= 350
    if TURN_WORKFLOW_PROJECTION.exists():
        assert len(TURN_WORKFLOW_PROJECTION.read_text(encoding="utf-8").splitlines()) <= 250


def test_cleanup_workflow_extracted_helpers_have_no_hidden_collaborators():
    forbidden = {"_registry", "_modules", "_internal_state", "_private_store", "_provider"}
    for path in (TURN_WORKFLOW_DISPLAY, TURN_WORKFLOW_PROJECTION):
        if not path.exists():
            continue
        tree = _parse(path)
        offenders = [
            f"{path.relative_to(ROOT)}:{node.lineno}:{node.attr}"
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and node.attr.startswith("_")
            and node.attr in forbidden
        ]
        assert offenders == []


def test_cleanup_display_helpers_have_no_runtime_collaborators():
    display = _parse(TURN_WORKFLOW_DISPLAY)
    functions = {node.name for node in display.body if isinstance(node, ast.FunctionDef)}
    assert functions == {
        "build_commit_payload",
        "mark_committed_effects",
        "committed_success_result",
    }
    assert (
        sum(
            1
            for node in ast.walk(display)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in {"getattr", "hasattr", "callable"}
        )
        == 0
    )

    type_defs = _parse(APP / "type_defs.py")
    protocol = next(
        node
        for node in type_defs.body
        if isinstance(node, ast.ClassDef) and node.name == "TurnWorkflowDisplayStoreProtocol"
    )
    assert {node.name for node in protocol.body if isinstance(node, ast.FunctionDef)} == {
        "get_character",
        "get_encounter",
        "save_committed_turn_display",
    }


def test_repo_helpers_have_no_store_or_transaction_ownership():
    assert REPO_HELPERS.is_file(), "repo_helpers.py must exist"
    assert not _importers([REPO_HELPERS], ("sqlite3", "threading", "app.services.repos"))
    tree = _parse(REPO_HELPERS)
    forbidden_calls = {"execute", "commit", "rollback", "close", "connect"}
    offenders = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Attribute) and node.func.attr in forbidden_calls:
                offenders.append(f"{node.lineno}:{node.func.attr}")
            if isinstance(node.func, ast.Name) and node.func.id == "SqliteSessionStore":
                offenders.append(f"{node.lineno}:SqliteSessionStore")
    assert not offenders, offenders
    assert not any(isinstance(node, ast.ClassDef) for node in ast.walk(tree))


def test_only_sqlite_database_owns_connection_lock_and_lifecycle():
    database_classes = [
        node
        for path in _py(APP)
        for node in _parse(path).body
        if isinstance(node, ast.ClassDef) and node.name == "SqliteDatabase"
    ]
    assert len(database_classes) == 1
    database = database_classes[0]
    database_source = ast.get_source_segment(SQLITE_DB.read_text(encoding="utf-8"), database) or ""
    assert "sqlite3.connect" in database_source
    assert "threading.Lock" in database_source
    assert "with self._conn:" in database_source
    assert "self._lock" in database_source

    transaction_owners = {
        path.relative_to(ROOT).as_posix()
        for path in _py(APP)
        for node in ast.walk(_parse(path))
        if isinstance(node, ast.ClassDef)
        and any(
            isinstance(call, ast.Attribute)
            and isinstance(call.value, ast.Name)
            and call.value.id == "sqlite3"
            and call.attr == "connect"
            for call in ast.walk(node)
        )
    }
    assert transaction_owners == {"app/repos/db.py"}
    lock_owners = {
        path.relative_to(ROOT).as_posix()
        for path in _py(APP / "repos")
        for node in ast.walk(_parse(path))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "threading"
        and node.func.attr == "Lock"
    }
    assert lock_owners == {"app/repos/db.py"}
    lifecycle_owners = {
        path.relative_to(ROOT).as_posix()
        for path in _py(APP)
        for node in ast.walk(_parse(path))
        if isinstance(node, ast.FunctionDef)
        and node.name in {"_init_base_tables", "_migrate", "_recover_interrupted"}
    }
    assert lifecycle_owners == {"app/repos/db.py"}

    facade_source = REPOS.read_text(encoding="utf-8")
    facade_tree = _parse(REPOS)
    assert "SqliteDatabase" in facade_source
    assert not _importers([REPOS], ("sqlite3", "threading"))
    facade = next(
        node
        for node in facade_tree.body
        if isinstance(node, ast.ClassDef) and node.name == "SqliteSessionStore"
    )
    lifecycle_methods = {
        "_migrate",
        "_recover_interrupted",
        "_init_base_tables",
    }
    assert not lifecycle_methods & {
        node.name for node in facade.body if isinstance(node, ast.FunctionDef)
    }
    close = next(
        node for node in facade.body if isinstance(node, ast.FunctionDef) and node.name == "close"
    )
    close_source = ast.get_source_segment(facade_source, close) or ""
    assert "self._db.close()" in close_source
    assert "self._conn.close()" not in close_source


def test_repository_facade_cutover_has_no_legacy_import_or_module():
    assert not LEGACY_REPOS.exists()
    assert not _importers(
        [*_py(APP), *_py(TESTS)],
        ("app.services.repos",),
    )


def test_pat_spec_001_action_economy_cutover_uses_exact_named_surfaces():
    exact_surfaces = {
        "app/models/action_economy/resources.py": {
            "PersistentResource.__eq__",
            "PersistentResourceState.__eq__",
            "PersistentResourceState._project_legacy_shape",
        },
        "app/models/action_economy/actors.py": {
            "PersistentEconomyProfile._project_resources",
            "PersistentEconomyProfile._project_external_shape",
            "PersistentEconomyProfile.persistent_resources",
            "NPCProfile._project_legacy_document",
            "NPCProfile._project_external_shape",
            "NPCProfile.persistent_resources",
        },
        "app/models/action_economy/state.py": {
            "MovementState._accept_mode_names",
            "MovementState.walk",
            "FiniteActionEconomy._accept_counts",
            "FiniteActionEconomy.action",
            "PlanProgress.completed",
            "PlanProgress.remaining",
            "ParticipantEconomyState.action_economy",
        },
        "app/models/character/character.py": {
            "Character.model_post_init",
            "Character.persistent_resources",
        },
        "app/models/encounter.py": {
            "CombatParticipant._accept_legacy_economy_profile",
            "EncounterState._accept_actor_state_aliases",
            "EncounterState.transient_states",
            "EncounterState.transient_actor_state",
        },
    }
    assert not (ROOT / "app/models/action_economy/legacy.py").exists()

    for relative, expected_symbols in exact_surfaces.items():
        tree = _parse(ROOT / relative)
        actual_symbols = {
            name
            for node in tree.body
            for name in (
                {node.name}
                if isinstance(node, ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef)
                else set()
            )
        }
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                actual_symbols.update(
                    f"{node.name}.{member.name}"
                    for member in node.body
                    if isinstance(member, ast.FunctionDef | ast.AsyncFunctionDef)
                )
        assert not expected_symbols & actual_symbols, relative

    service_tree = _parse(APP / "services" / "action_economy" / "action_economy_service.py")
    service = next(
        node
        for node in service_tree.body
        if isinstance(node, ast.ClassDef) and node.name == "ActionEconomyService"
    )
    preview = next(
        node
        for node in service.body
        if isinstance(node, ast.FunctionDef) and node.name == "preview"
    )
    preview_source = ast.get_source_segment(
        (APP / "services" / "action_economy" / "action_economy_service.py").read_text(),
        preview,
    )
    assert preview_source is not None
    assert "character_profile" not in preview_source
    assert "npc=" not in preview_source

    production_scope = "\n".join(
        [(ROOT / relative).read_text(encoding="utf-8") for relative in exact_surfaces]
        + [
            (APP / "services" / "action_economy" / "action_economy_service.py").read_text(
                encoding="utf-8"
            ),
            (APP / "services" / "action_economy" / "action_economy_executor.py").read_text(
                encoding="utf-8"
            ),
            (APP / "services" / "action_economy" / "action_economy_transitions.py").read_text(
                encoding="utf-8"
            ),
            (APP / "services" / "encounter_transitions.py").read_text(encoding="utf-8"),
        ]
    )
    for removed in (
        "project_legacy_economy_profile",
        "decode_persistent_resource",
        "_accept_legacy",
        "_project_legacy",
        "_project_external_shape",
        "model_serializer",
    ):
        assert removed not in production_scope

    service_init = next(
        node
        for node in service.body
        if isinstance(node, ast.FunctionDef) and node.name == "__init__"
    )
    assert "session_store" not in [argument.arg for argument in service_init.args.args]


def test_wp4_uses_domain_owned_strict_boundary_models():
    schemas = _parse(APP / "schemas" / "v1.py")
    classes = {node.name: node for node in schemas.body if isinstance(node, ast.ClassDef)}
    assert ast.unparse(classes["CharacterIn"].bases[0]) == "Character"
    assert ast.unparse(classes["EncounterParticipantIn"].bases[0]) == "CombatParticipant"
    assert ast.unparse(classes["EncounterResp"].bases[0]) == "EncounterState"

    character = _parse(APP / "models" / "character" / "character.py")
    methods = {
        node.name
        for cls in character.body
        if isinstance(cls, ast.ClassDef) and cls.name == "Character"
        for node in cls.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    assert "_migrate_session_shape" not in methods
    assert "from_session_payload" in methods
    assert "from_portable_document" in methods


# SPEC-0082 WP-3: CSS governance and handoff regression checks.
CSS_DEVELOPER_AGENT = ROOT / ".github" / "agents" / "css-developer.agent.md"
COWORKING_AGENT = ROOT / ".github" / "agents" / "coworking.agent.md"
SESSION_CLEANUP_AGENT = ROOT / ".github" / "agents" / "session-cleanup.agent.md"
SPEC_WRITER_AGENT = ROOT / ".github" / "agents" / "spec-writer.agent.md"
REPOSITORY_INSTRUCTIONS = ROOT / ".github" / "copilot-instructions.md"
CSS_ADR = ROOT / "docs" / "adr" / "0063-css-layer-dependency-architecture.md"
CSS_PATTERN = ROOT / "docs" / "patterns" / "architecture" / "PAT-ARCH-031-layered-css-ownership.md"
CSS_PATTERN_INDEX = ROOT / "docs" / "patterns" / "INDEX.md"


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _front_matter_value(path: Path, key: str) -> str:
    match = re.search(r"^---\n(?P<front>.*?)\n---\n", _text(path), re.MULTILINE | re.DOTALL)
    assert match is not None, f"{path.relative_to(ROOT)} has no front matter"
    value = re.search(rf"^{re.escape(key)}:\s*(\S+)\s*$", match.group("front"), re.MULTILINE)
    assert value is not None, f"{path.relative_to(ROOT)} has no {key} front matter"
    return value.group(1)


def test_gov_01_css_implementation_and_handoffs_require_accepted_four_layer_policy():
    policy_surfaces = (
        REPOSITORY_INSTRUCTIONS,
        CSS_DEVELOPER_AGENT,
        COWORKING_AGENT,
        SESSION_CLEANUP_AGENT,
    )
    for path in policy_surfaces:
        source = _text(path)
        for layer in ("primitives", "semantics", "components", "modules"):
            assert layer in source.casefold(), f"{path.relative_to(ROOT)} omits CSS layer {layer}"
        assert re.search(
            r"(human|explicit).{0,40}accept|accept.{0,40}(before|first)",
            source,
            re.IGNORECASE | re.DOTALL,
        ), f"{path.relative_to(ROOT)} lacks human acceptance-before-implementation guidance"

    css_source = _text(CSS_DEVELOPER_AGENT)
    assert not re.search(
        r"do not require.{0,120}(formal spec|ADR|accept)",
        css_source,
        re.IGNORECASE | re.DOTALL,
    ), "CSS implementation cannot proceed without acceptance of proposed governance"


def test_gov_02_css_skill_has_one_leftward_four_layer_dependency_contract():
    source = _text(CSS_DEVELOPER_AGENT)
    for obsolete_path in (
        "tokens.css",
        "primitives.css",
        "motion.css",
        "responsive.css",
    ):
        assert obsolete_path not in source, f"CSS guidance names obsolete path {obsolete_path}"
    assert not re.search(
        r"seven[- ]layer|tokens,\s*base,\s*primitives",
        source,
        re.IGNORECASE,
    ), "CSS guidance retains obsolete seven-layer ownership"
    assert re.search(
        r"primitives\s*->\s*semantics\s*->\s*components\s*->\s*modules",
        source,
        re.IGNORECASE,
    ), "CSS guidance does not name the four layers in dependency order"
    assert re.search(
        r"dependenc(?:y|ies).{0,40}left(?:ward)?",
        source,
        re.IGNORECASE | re.DOTALL,
    ), "CSS guidance does not state that dependencies point left only"


def test_gov_03_accepted_css_artifacts_keep_status_and_links_consistent():
    assert _front_matter_value(CSS_ADR, "id") == "ADR-0063"
    assert _front_matter_value(CSS_PATTERN, "id") == "PAT-ARCH-031"
    assert _front_matter_value(CSS_ADR, "status") == "accepted"
    assert _front_matter_value(CSS_PATTERN, "status") == "accepted"
    assert _front_matter_value(CSS_ADR, "requirement") == "REQ-0092"

    adr_source = _text(CSS_ADR)
    pattern_source = _text(CSS_PATTERN)
    index_source = _text(CSS_PATTERN_INDEX)
    assert "PAT-ARCH-031" in adr_source, "ADR-0063 must link the CSS pattern"
    assert "ADR-0063" in pattern_source, "PAT-ARCH-031 must link the governing ADR"
    assert re.search(
        r"^\|\s*PAT-ARCH-031\s*\|.*ADR-0063\s*/\s*REQ-0092",
        index_source,
        re.MULTILINE,
    ), "pattern index must link PAT-ARCH-031 to ADR-0063 and REQ-0092"


def test_gov_04_workflow_keeps_css_tooling_and_docs_packages_separate():
    route_sources = "\n".join(
        _text(path)
        for path in (
            REPOSITORY_INSTRUCTIONS,
            COWORKING_AGENT,
            SPEC_WRITER_AGENT,
        )
    )
    assert re.search(
        r"CSS.{0,160}(lint|tooling).{0,160}workflow\s*/\s*(?:docs|documentation)"
        r"|workflow\s*/\s*(?:docs|documentation).{0,160}(lint|tooling).{0,160}CSS",
        route_sources,
        re.IGNORECASE | re.DOTALL,
    ), "workflow guidance must name separate CSS, lint/tooling, and workflow/docs routes"
    assert re.search(
        r"workflow\s*/\s*(?:docs|documentation).{0,160}"
        r"(must not|never|cannot).{0,80}(implement|own).{0,80}(CSS|product)",
        route_sources,
        re.IGNORECASE | re.DOTALL,
    ), "workflow/docs work cannot own CSS or product implementation"
    assert not re.search(
        r"workflow\s*/\s*(?:docs|documentation).{0,160}"
        r"(implements?|owns?).{0,80}(CSS|frontend|product)",
        route_sources,
        re.IGNORECASE | re.DOTALL,
    ), "workflow documentation must not be assigned product implementation"


# Doc budgets: keep agent-read documents small. Older files are grandfathered.
SPEC_BUDGET_BYTES = 20_000
ADR_BUDGET_BYTES = 10_000
SPEC_FIRST_BUDGETED = 15
ADR_FIRST_BUDGETED = 10


def _numbered(directory: Path, prefix: str, first: int):
    for path in sorted(directory.glob(f"{prefix}*.md")):
        number = path.name.removeprefix(prefix).split("-")[0]
        if number.isdigit() and int(number) >= first:
            yield path


def test_new_specs_stay_within_budget():
    big = {
        p.name: p.stat().st_size
        for p in _numbered(ROOT / "docs" / "specs", "SPEC-", SPEC_FIRST_BUDGETED)
        if p.stat().st_size > SPEC_BUDGET_BYTES
    }
    assert not big, f"specs over {SPEC_BUDGET_BYTES} bytes (split or trim): {big}"


def test_new_adrs_stay_within_budget():
    big = {
        p.name: p.stat().st_size
        for p in _numbered(ROOT / "docs" / "adr", "", ADR_FIRST_BUDGETED)
        if p.stat().st_size > ADR_BUDGET_BYTES
    }
    assert not big, f"ADRs over {ADR_BUDGET_BYTES} bytes (use the lite template): {big}"
