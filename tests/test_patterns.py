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

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app"
TOOLS = APP / "intelligence" / "tools"
OLLAMA_CLIENT = APP / "intelligence" / "client.py"
INFERENCE_SERVICE = APP / "services" / "inference_service.py"

LOGGER = APP / "services" / "logger.py"
REPOS = APP / "services" / "repos.py"
PRINT_ALLOWED = {APP / "tst.py"}  # manual smoke script, not application code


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


def test_pat_arch_002_sqlite3_only_in_the_session_store():
    files = [p for p in _py(APP) if p != REPOS]
    assert not _importers(files, ("sqlite3",))


def test_pat_arch_001_routers_never_touch_the_store_implementation():
    assert not _importers(
        _py(APP / "api"), ("sqlite3", "app.services.repos", "app.services.build_services")
    )


def test_pat_arch_003_prompt_builders_are_pure():
    banned = (
        "sqlite3",
        "httpx",
        "requests",
        "app.services.repos",
        "app.services.inference_service",
        "app.intelligence.client",
        "app.deps",
    )
    assert not _importers([APP / "intelligence" / "prompt_builders.py"], banned)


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


def test_pat_arch_013_kind_is_a_reserved_server_meta_key():
    # T-6 (SPEC-0021): clients cannot set meta.kind; the server computes it at save time.
    assert "kind" in RESERVED_META_KEYS


SLASH_TEXT_SNIFF = re.compile(r"startsWith\(['\"]/['\"]\)")


def test_pat_arch_013_no_slash_text_sniffing():
    # T-21 (SPEC-0021): the frontend classifies messages by meta.kind, never by a leading '/'.
    # lib/slash.ts is the one exception: it parses the composer draft, not a message.
    frontend_src = ROOT / "frontend" / "src"
    allowed = frontend_src / "lib" / "slash.ts"
    offenders = [
        path.relative_to(ROOT).as_posix()
        for pattern in ("*.ts", "*.tsx")
        for path in sorted(frontend_src.rglob(pattern))
        if path != allowed and SLASH_TEXT_SNIFF.search(path.read_text(encoding="utf-8"))
    ]
    assert not offenders, f"files sniff slash text (use meta.kind / replyIndex): {offenders}"


def _tool_modules():
    return [p for p in sorted(TOOLS.glob("*.py")) if not p.name.startswith("_")]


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
                if "app.intelligence.client" in names or "app.services.inference_service" in names:
                    offenders.append(f"{path.relative_to(ROOT)}: transport/service import")
            if isinstance(node, ast.Attribute) and node.attr in {"client", "_client"}:
                offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}: raw client access")
    assert not offenders, offenders


def test_pat_arch_003_004_model_transport_is_service_owned():
    allowed = {OLLAMA_CLIENT, INFERENCE_SERVICE}
    offenders = []
    for path in _py(APP):
        if path in allowed:
            continue
        for node in ast.walk(_parse(path)):
            where = f"{path.relative_to(ROOT)}:{getattr(node, 'lineno', 0)}"
            if isinstance(node, ast.Import):
                if any(alias.name == "httpx" for alias in node.names):
                    offenders.append(f"{where}: direct httpx access")
            elif isinstance(node, ast.ImportFrom) and node.module == "app.intelligence.client":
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


def test_pat_arch_008_migration_ladder_is_contiguous_and_additive():
    ladder = None
    for node in _parse(REPOS).body:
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
TURN_WORKFLOW_SERVICE = APP / "services" / "turn_workflow_service.py"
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
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if node.target.id == "__all__":
                return set(ast.literal_eval(node.value))
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "__all__" for target in node.targets
        ):
            return set(ast.literal_eval(node.value))
    return set()


def test_cleanup_parser_alias_and_state_alias_inventory():
    parser_aliases = {
        "parse_adjudicator_json",
        "parse_narrator_json",
        "parse_adjudication_output",
        "parse_contract_json",
        "parse_fenced_json",
    }
    state_aliases = {"assemble_explicit_last_turn_state"}

    names = _assigned_names(ADJUDICATION)
    assert parser_aliases <= names
    assert state_aliases <= names
    assert {name for name in names if "parse_" in name or "fenced" in name} == parser_aliases
    top_level = _top_level_names(ADJUDICATION)
    assert "parse_adjudicator_output" in top_level
    assert "parse_narrator_output" in top_level
    assert "assemble_adjudication_state" in top_level
    assert "assemble_last_turn_adjudication_state" in top_level

    exports = _export_names(ADJUDICATION)
    assert parser_aliases | state_aliases <= exports
    assert exports.isdisjoint(
        {"parse_contract_alias", "parse_output_alias", "assemble_last_turn_alias"}
    )


def test_cleanup_mutation_registry_alias_inventory():
    names = _assigned_names(GAME_MUTATION_SERVICE)
    registry_names = {
        "MUTATOR_REGISTRY",
        "TYPE_REGISTRY",
        "TYPED_MUTATOR_REGISTRY",
        "CHARACTER_MUTATOR_REGISTRY",
        "REGISTRY",
    }
    assert {name for name in names if name.endswith("REGISTRY")} == registry_names

    method_aliases = {
        "apply",
        "execute",
        "apply_mutation",
        "execute_mutation",
        "mutate_character",
    }
    tree = _parse(GAME_MUTATION_SERVICE)
    assigned_aliases = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            if isinstance(node.value, ast.Name) and node.value.id == "mutate":
                assigned_aliases.update(
                    target.id for target in node.targets if isinstance(target, ast.Name)
                )
    method_names = {
        node.name
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    assert assigned_aliases == method_aliases - {"apply"}
    assert "apply" in method_names

    exports = _export_names(GAME_MUTATION_SERVICE)
    assert {name for name in exports if name.endswith("REGISTRY")} == registry_names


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
        "inference": None,
        "enable_adjudication": "bool | object",
        "voice": "NarratorVoiceParams | dict[str, str] | None",
        "prompts": None,
        "settings": None,
        "narrator_voice": None,
    }

    narrate = _parse(NARRATE)
    run = next(
        (node for node in narrate.body if isinstance(node, ast.FunctionDef) and node.name == "run"),
        None,
    )
    assert run is not None
    assert [arg.arg for arg in run.args.args] == ["args", "context"]
    assert [ast.unparse(arg.annotation) for arg in run.args.args] == ["str", "dict"]
    assert ast.unparse(run.returns) == "dict[str, Any]"


def test_cleanup_dead_and_inert_candidate_inventory_is_explicit():
    resolver = _parse(TOOL_INTENT_RESOLVER)
    assert {node.name for node in resolver.body if isinstance(node, ast.ClassDef)} == {
        "ToolIntentResolver"
    }

    config = _parse(CONFIG)
    config_fields = {
        target.id
        for node in ast.walk(config)
        if isinstance(node, ast.AnnAssign)
        for target in [node.target]
        if isinstance(target, ast.Name)
    }
    assert "enable_auth" in config_fields
    assert TST_SCRIPT.is_file()

    proposal_refs = {
        path.relative_to(ROOT).as_posix()
        for path in _py(APP)
        if "proposed_character_mutations" in path.read_text(encoding="utf-8")
    }
    assert proposal_refs == {
        "app/intelligence/adjudication.py",
        "app/intelligence/tools/narrate.py",
        "app/services/adjudication_pipeline.py",
    }


def test_cleanup_private_access_is_limited_to_named_display_boundary():
    tree = _parse(TURN_WORKFLOW_SERVICE)
    display_method = None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "_display_narration":
            display_method = node
            break
    assert display_method is not None

    in_display = {
        node.attr
        for node in ast.walk(display_method)
        if isinstance(node, ast.Attribute) and node.attr.startswith("_")
    }
    in_display.update(
        arg.value
        for node in ast.walk(display_method)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "getattr"
        and len(node.args) >= 2
        for arg in (node.args[1],)
        if isinstance(arg, ast.Constant)
        and isinstance(arg.value, str)
        and arg.value.startswith("_")
    )
    assert in_display.isdisjoint({"_internal_state", "_private_store", "_provider"})
    assert {"_modules", "_registry"} <= in_display

    display_lines = {node.lineno for node in ast.walk(display_method) if hasattr(node, "lineno")}
    other_private: list[str] = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Attribute)
            and node.attr in {"_modules", "_registry"}
            and node.lineno not in display_lines
        ):
            other_private.append(f"{node.lineno}:{node.attr}")
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "getattr"
            and len(node.args) >= 2
            and isinstance(node.args[1], ast.Constant)
            and node.args[1].value in {"_modules", "_registry"}
            and node.lineno not in display_lines
        ):
            other_private.append(f"{node.lineno}:{node.args[1].value}")
    assert other_private == []


def test_cleanup_hotspot_line_ceiling_is_ratchet_only():
    assert REPOS.stat().st_size > 0
    assert len(REPOS.read_text(encoding="utf-8").splitlines()) <= 1850
    assert len(TURN_WORKFLOW_SERVICE.read_text(encoding="utf-8").splitlines()) <= 1150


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
