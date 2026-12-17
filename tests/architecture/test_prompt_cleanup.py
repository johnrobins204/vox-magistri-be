"""Cleanup of app/intelligence after SPEC-0006 (T-31..T-34; WP-11 extends this file).

T-33 is split in two: the writer-reference half (WP-4) and the dead-builder half (WP-3).
"""

import ast
import importlib
import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
APP_DIR = REPO_ROOT / "app"
VOICE_CONFIGS_DIR = APP_DIR / "intelligence" / "voice_configs"
DEAD_BUILDERS = (
    "build_game_chat_prompt",
    "build_game_state_payload",
    "build_turn_summary",
    "build_adjudicator_prompt",
    "build_last_turn_narrator_prompt",
)
KEPT_BUILDERS = (
    "build_narrator_prompt",
    "build_adjudication_prompt",
    "build_adjudication_narrator_prompt",
    "build_system_prompt",
    "build_chat_messages",
)
RETIRED_PROMPT_MODULES = (
    "app.intelligence.prompt_builders",
    "app.intelligence.prompting",
    "app.intelligence.world_guide",
    "app.intelligence.intent_prompt_builder",
)


def test_t31_prompts_package_replaces_compatibility_module():
    prompts = importlib.import_module("app.intelligence.prompts")

    assert prompts.__path__
    assert not (APP_DIR / "intelligence" / "prompts.py").exists()


def test_t32_writer_module_is_gone():
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module("app.intelligence.writer")
    assert not (APP_DIR / "intelligence" / "writer.py").exists()

    intelligence = importlib.import_module("app.intelligence")
    assert "writer" not in intelligence.__all__
    assert intelligence.__all__ == [
        "client",
        "prompts",
        "tools",
        "tool_handler",
    ]


def test_t33_writer_references_gone_from_app_source():
    offenders = [
        str(p.relative_to(REPO_ROOT))
        for p in APP_DIR.rglob("*.py")
        if "intelligence.writer" in p.read_text(encoding="utf-8")
        or "from .writer" in p.read_text(encoding="utf-8")
    ]
    assert not offenders, f"writer still referenced in: {offenders}"


def test_t33_dead_builders_gone_and_kept_builders_present():
    prompts = importlib.import_module("app.intelligence.prompts")

    for name in DEAD_BUILDERS:
        assert not hasattr(prompts, name), name
    for name in KEPT_BUILDERS:
        assert hasattr(prompts, name), name


def test_t33_dead_builder_names_absent_from_app_source():
    forbidden = (*DEAD_BUILDERS, "intelligence.writer")
    offenders = [
        f"{p.relative_to(REPO_ROOT)}: {name}"
        for p in APP_DIR.rglob("*.py")
        for name in forbidden
        if name in p.read_text(encoding="utf-8")
    ]
    assert not offenders, f"dead names still referenced in: {offenders}"


def test_t34_voice_file_renamed():
    renamed = VOICE_CONFIGS_DIR / "voice_configs.json"
    assert renamed.exists()
    data = json.loads(renamed.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    assert set(data) == {"dm_voice", "dm_analysis", "player_voice", "player_journal"}

    assert not (VOICE_CONFIGS_DIR / "voice_congfigs.json").exists()
    offenders = [
        str(p.relative_to(REPO_ROOT))
        for p in APP_DIR.rglob("*.py")
        if "voice_congfigs" in p.read_text(encoding="utf-8")
    ]
    assert not offenders, f"voice_congfigs still referenced in: {offenders}"


def test_prompt_migration_retires_every_legacy_module():
    for module in RETIRED_PROMPT_MODULES:
        with pytest.raises(ModuleNotFoundError):
            importlib.import_module(module)
        assert not (REPO_ROOT / (module.replace(".", "/") + ".py")).exists()


def test_prompt_migration_uses_only_the_canonical_facade():
    offenders: list[str] = []
    for path in APP_DIR.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        relative = path.relative_to(REPO_ROOT).as_posix()
        for node in ast.walk(tree):
            if not isinstance(node, ast.ImportFrom):
                continue
            module = node.module or ""
            if module in {
                "app.intelligence.prompt_builders",
                "app.intelligence.prompting",
                "app.intelligence.world_guide",
                "app.intelligence.intent_prompt_builder",
            }:
                offenders.append(f"{relative}:{node.lineno}: {module}")
            if module.startswith("app.intelligence.prompts.") and relative.startswith("app/"):
                allowed_internal_composition = (
                    relative == "app/intelligence/prompts/chat.py"
                    and module
                    in {
                        "app.intelligence.prompts.chat_recap",
                        "app.intelligence.prompts.chat_world",
                    }
                )

                if not allowed_internal_composition:
                    offenders.append(f"{relative}:{node.lineno}: {module}")

    assert offenders == []
