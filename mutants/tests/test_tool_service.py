import importlib
import pkgutil
import re

import pytest

import app.intelligence.tools as tools_pkg
from app.services.tool_service import ToolService, UnknownToolError


def _discover_tool_modules():
    modules = []
    for info in sorted(pkgutil.iter_modules(tools_pkg.__path__), key=lambda m: m.name):
        if info.ispkg or info.name.startswith("_"):
            continue
        mod = importlib.import_module(f"{tools_pkg.__name__}.{info.name}")
        if hasattr(mod, "NAME") and hasattr(mod, "run"):
            modules.append(mod)
    return modules


TOOL_MODULES = _discover_tool_modules()
TOOL_IDS = [getattr(m, "NAME", m.__name__) for m in TOOL_MODULES]


class _FixedRng:
    def __init__(self, value: int) -> None:
        self._value = value

    def randint(self, low: int, high: int) -> int:
        return max(low, min(high, self._value))


def test_discovers_core_tools():
    names = {tool.NAME for tool in TOOL_MODULES}
    assert {"roll", "attack", "monster", "rules"}.issubset(names)


@pytest.mark.parametrize("tool", TOOL_MODULES, ids=TOOL_IDS)
def test_tool_module_contract(tool):
    assert isinstance(tool.NAME, str)
    assert re.fullmatch(r"[a-z0-9_-]+", tool.NAME)
    assert callable(tool.run)

    assert hasattr(tool, "USAGE"), f"{tool.NAME} must define USAGE"
    assert isinstance(tool.USAGE, str)
    assert tool.USAGE.startswith(f"Usage: /{tool.NAME}")
    assert tool.USAGE.count("Usage:") == 1
    assert "  —" not in tool.USAGE


@pytest.mark.parametrize("tool", TOOL_MODULES, ids=TOOL_IDS)
def test_tool_help_pattern(tool):
    if not hasattr(tool, "HELP"):
        pytest.skip(f"{tool.NAME} defines no HELP constant")

    assert isinstance(tool.HELP, str)
    assert tool.HELP.strip()
    assert tool.HELP.count("Usage:") <= 1
    assert "  —" not in tool.HELP


@pytest.mark.parametrize("tool", TOOL_MODULES, ids=TOOL_IDS)
def test_tool_invalid_pattern(tool):
    if not hasattr(tool, "INVALID"):
        pytest.skip(f"{tool.NAME} defines no INVALID constant")

    assert isinstance(tool.INVALID, str)
    assert tool.INVALID.strip()
    assert tool.INVALID.count("Usage:") <= 1


def test_build_tool_guide_includes_all_tools():
    service = ToolService(discover_on_init=True, default_context={})
    guide = service.build_tool_guide()

    assert isinstance(guide, str)
    assert guide.strip()
    for tool in TOOL_MODULES:
        assert f"/{tool.NAME}" in guide


def test_narrate_last_turn_no_turn_is_typed_tool_error():
    class NoTurnStore:
        def list_committed_turns(self, session_id):
            return []

    class NoModel:
        def __init__(self):
            self.calls = []

        def generate(self, prompt):
            self.calls.append(prompt)
            return "should not run"

    inference = NoModel()
    service = ToolService(
        discover_on_init=True,
        default_context={
            "store": NoTurnStore(),
            "session_id": "s-1",
            "inference": inference,
        },
    )

    with pytest.raises(tools_pkg.ToolError, match="No committed turn is available"):
        service.invoke("narrate", "last-turn")

    assert inference.calls == []


def test_invoke_unknown_tool_raises_unknown_tool_error():
    service = ToolService(discover_on_init=True, default_context={})
    with pytest.raises(UnknownToolError):
        service.invoke("nonexistent_tool_xyz", "", {})


def test_invoke_returns_standard_payload_and_uses_default_context():
    service = ToolService(
        discover_on_init=True,
        default_context={"rng": _FixedRng(4)},
    )
    result = service.invoke("roll", "1d6", {})

    assert isinstance(result, dict)
    assert isinstance(result.get("text"), str)
    assert result["text"].strip()
    assert isinstance(result.get("meta"), dict)
    assert result["meta"]["tool"] == "roll"
