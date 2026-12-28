"""Structural checks for the strict SPEC-0060 WP-4 boundary."""

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

FIXTURE_FILES = (
    "tests/action_economy/test_action_economy_surfaces.py",
    "tests/action_economy/test_action_economy_package.py",
    "tests/action_economy/test_action_economy_executor.py",
    "tests/action_economy/test_action_economy_store.py",
    "tests/action_economy/test_action_economy_attack.py",
    "tests/action_economy/test_action_economy_reset.py",
    "tests/action_economy/test_action_economy_actor_resolution.py",
    "tests/turn/test_turn_workflow_service.py",
    "tests/turn/test_turn_commit_workflow.py",
)

IDENTITY_FIELDS = {
    "species_slug",
    "subspecies_slug",
    "background_slug",
    "alignment",
    "pronouns",
    "name",
    "age",
    "height",
    "weight",
    "eyes",
    "skin",
    "hair",
    "appearance",
    "personality_traits",
    "ideals",
    "bonds",
    "flaws",
    "backstory",
}
ABILITY_FIELDS = {
    "strength",
    "dexterity",
    "constitution",
    "intelligence",
    "wisdom",
    "charisma",
}
PROGRESSION_FIELDS = {"classes", "xp", "milestone_leveling", "feats"}
PROFICIENCY_FIELDS = {
    "saving_throws",
    "half_skills",
    "skills",
    "expertise",
    "armor",
    "weapons",
    "tools",
    "languages",
}
SKILL_FIELDS = {"misc_skill_bonuses", "misc_save_bonuses", "passive_bonuses"}
HIT_POINT_FIELDS = {
    "current",
    "maximum",
    "temporary",
    "hit_dice_current",
    "hit_dice_max",
    "death_successes",
    "death_failures",
}
SPELLCASTING_FIELDS = {
    "spellcasting_ability",
    "slots",
    "pact_slots",
    "spells",
    "dc_bonus",
    "attack_bonus",
}
NPC_PROFILE_FIELDS = {
    "abilities",
    "progression",
    "proficiencies",
    "skills",
    "spellcasting",
    "combat_stats",
    "resources",
}


def _source(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


def _class_methods(relative, class_name):
    tree = ast.parse(_source(relative))
    owner = next(
        node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == class_name
    )
    return {
        node.name for node in owner.body if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }


def test_character_has_no_session_or_portable_migration_owner():
    methods = _class_methods("app/models/character/character.py", "Character")
    assert "_migrate_session_shape" not in methods
    assert "model_post_init" not in methods


def test_store_prepares_before_persisting_canonical_documents():
    for symbol in ("prepare_character", "prepare_encounter"):
        assert symbol in _source("app/repos/repo_helpers.py")
        assert symbol in _source("app/repos/sessions.py")
    assert "Character.from_session_payload" not in _source("app/repos/repo_helpers.py")


def test_no_compatibility_decoder_or_portable_aliases_remain_on_wp4_surfaces():
    scoped = "\n".join(
        _source(path)
        for path in (
            "app/schemas/v1.py",
            "app/api/v1/session.py",
            "app/services/encounter_service.py",
            "app/repos/repo_helpers.py",
            "app/repos/sessions.py",
            "app/models/character/character.py",
        )
    )
    for removed in (
        "_migrate_session_shape",
        "from_legacy",
        "legacy_abilities",
        'raw.get("hpCurrent"',
        'raw.get("hitpoints"',
        'character.get("hp_current")',
    ):
        assert removed not in scoped


def test_canonical_schema_owns_character_and_encounter_domain_shapes():
    schemas = _source("app/schemas/v1.py")
    assert "class CharacterIn(Character)" in schemas
    assert "class EncounterParticipantIn(CombatParticipant)" in schemas
    assert "class EncounterResp(EncounterState)" in schemas


def test_wp5_fixtures_use_explicit_canonical_nested_json():
    nested_shapes = {
        "identity": IDENTITY_FIELDS,
        "hit_points": HIT_POINT_FIELDS,
        "abilities": ABILITY_FIELDS,
        "progression": PROGRESSION_FIELDS,
        "proficiencies": PROFICIENCY_FIELDS,
        "skills": SKILL_FIELDS,
        "spellcasting": SPELLCASTING_FIELDS,
        "npc_profile": NPC_PROFILE_FIELDS,
    }

    for relative in FIXTURE_FILES:
        tree = ast.parse(_source(relative))
        for node in ast.walk(tree):
            if isinstance(node, ast.Dict):
                keys = {
                    key.value
                    for key in node.keys
                    if isinstance(key, ast.Constant) and isinstance(key.value, str)
                }
                if "remaining" in keys:
                    assert {"remaining", "maximum", "recharge_on"} <= keys, relative
                if keys & {"features", "inventory_charges"}:
                    assert {"features", "inventory_charges"} <= keys, relative
                if "combat_stats" in keys:
                    assert {"combat_stats", "resources"} <= keys, relative
                for key, value in zip(node.keys, node.values, strict=True):
                    if (
                        isinstance(key, ast.Constant)
                        and key.value in nested_shapes
                        and isinstance(value, ast.Dict)
                        and not any(item is None for item in value.keys)
                    ):
                        value_keys = {
                            item.value
                            for item in value.keys
                            if isinstance(item, ast.Constant) and isinstance(item.value, str)
                        }
                        assert nested_shapes[key.value] <= value_keys, (relative, key.value)
            if not isinstance(node, ast.Call):
                continue
            for keyword in node.keywords:
                shape = nested_shapes.get(keyword.arg)
                if (
                    shape is None
                    or not isinstance(keyword.value, ast.Dict)
                    or any(key is None for key in keyword.value.keys)
                ):
                    continue
                keys = {
                    key.value
                    for key in keyword.value.keys
                    if isinstance(key, ast.Constant) and isinstance(key.value, str)
                }
                assert shape <= keys, (relative, keyword.arg)


def test_adr_0050_records_accepted_human_signoff():
    adr = _source("docs/adr/0050-action-economy-compatibility-removal.md")

    assert "status: accepted" in adr
    assert "Human signoff: accepted for execution" in adr
