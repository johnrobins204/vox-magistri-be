"""SPEC-0067 WP-4 action-economy characterization and complexity regressions."""

from __future__ import annotations

import inspect
import subprocess
import sys
from pathlib import Path

import pytest

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.repos import SqliteSessionStore
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_executor import (
    ActionEconomyExecutor,
    execute_plan,
)
from app.services.action_economy.action_economy_service import ActionEconomyService
from app.services.action_economy.action_economy_transitions import ActionEconomyError

ROOT = Path(__file__).resolve().parents[1]


class ScriptedRng:
    def __init__(self, values: list[int]) -> None:
        self.values = list(values)
        self.calls: list[tuple[int, int]] = []

    def randint(self, low: int, high: int) -> int:
        self.calls.append((low, high))
        return self.values.pop(0)


def character() -> Character:
    return Character.model_validate(
        {
            "identity": {"name": "Hero"},
            "abilities": {"dexterity": 16, "constitution": 10},
            "spellcasting": {
                "slots": {1: {"slot_level": 1, "max_slots": 1, "used_slots": 0}},
                "spells": [{"spell_slug": "magic-missile", "prepared": True}],
            },
            "economy_profile": {
                "resources": {
                    "inventory_charges": {
                        "ki-point": {"remaining": 1, "maximum": 1},
                    }
                }
            },
        }
    )


def encounter() -> EncounterState:
    return EncounterState(
        participants=[
            CombatParticipant(
                id="hero",
                name="Hero",
                side="player",
                initiative=10,
                hp_current=10,
                hp_max=10,
                character_link=True,
            )
        ],
        active_participant_id="hero",
    )


def test_action_economy_complexity_characterization() -> None:
    state = encounter()
    actor = character()
    state.actor_economies["hero"].movement.walk_remaining = 30
    state_before = state.model_dump(mode="json")
    actor_before = actor.model_dump(mode="json")
    plan = ActionEconomyPlan(
        actor_id="hero",
        steps=[
            {"kind": "check", "ability": "dexterity", "dc": 10},
            {"kind": "save", "ability": "constitution", "dc": 10},
            {"kind": "cast", "spell_id": "magic-missile", "target_ids": ["hero"]},
            {"kind": "resource", "resource_id": "ki-point"},
        ],
    )

    result = execute_plan(
        plan,
        state,
        character=actor,
        rng=ScriptedRng([12, 3]),
        finalize_end_turn=False,
    )

    assert [step.kind for step in result.resolved_steps] == [
        "check",
        "save",
        "cast",
        "resource",
    ]
    assert [step.resolution["success"] for step in result.resolved_steps] == [
        True,
        False,
        True,
        True,
    ]
    assert result.resolved_steps[0].resolution["modifier"] == 3
    assert result.resolved_steps[1].resolution["modifier"] == 0
    assert result.resolved_steps[2].target_ids == ("hero",)
    assert result.resolved_steps[2].resolver == "cast"
    assert result.character is not None
    assert result.character.spellcasting.slots[1].remaining == 0
    assert result.character.economy_profile.resources.remaining("ki-point") == 0
    assert state.model_dump(mode="json") == state_before
    assert actor.model_dump(mode="json") == actor_before

    attack = execute_plan(
        ActionEconomyPlan(
            actor_id="hero",
            steps=[{"kind": "action", "action_id": "attack"}],
        ),
        state,
        character=actor,
        finalize_end_turn=False,
    )
    assert [effect.order for effect in attack.resolved_steps[0].compound_effects] == [1, 2]

    store = SqliteSessionStore(":memory:")
    store.create_session("s-1", actor.model_dump(mode="json"))
    store.save_encounter("s-1", state.model_dump(mode="json"))
    service = ActionEconomyService(store=store)
    try:
        committed = service.commit_step(
            "s-1",
            ActionEconomyPlan(
                actor_id="hero",
                steps=[
                    {"kind": "cast", "spell_id": "magic-missile"},
                    {"kind": "resource", "resource_id": "ki-point"},
                ],
            ),
        )
        persisted = Character.model_validate(store.get_character("s-1"))

        assert committed["character"]["spellcasting"]["slots"]["1"]["used_slots"] == 1
        assert persisted.spellcasting.slots[1].remaining == 0
        assert persisted.economy_profile.resources.remaining("ki-point") == 0
        assert len(store.list_mutation_audit("s-1")) == 1
    finally:
        store.close()


@pytest.mark.parametrize(
    ("steps", "message"),
    [
        (
            [{"kind": "cast", "spell_id": "magic-missile"}],
            "spell is not known or prepared",
        ),
        (
            [{"kind": "resource", "resource_id": "ki-point"}],
            "persistent resource exhausted",
        ),
    ],
)
def test_action_economy_resolution_failures_preserve_all_inputs(
    steps: list[dict[str, object]], message: str
) -> None:
    state = encounter()
    actor = character()
    if steps[0]["kind"] == "cast":
        actor.spellcasting.spells = []
    elif steps[0]["kind"] == "resource":
        actor.economy_profile.resources.inventory_charges["ki-point"].remaining = 0
    state_before = state.model_dump(mode="json")
    actor_before = actor.model_dump(mode="json")
    rng = ScriptedRng([10])

    with pytest.raises(ActionEconomyError, match=message):
        execute_plan(
            ActionEconomyPlan(actor_id="hero", steps=steps),
            state,
            character=actor,
            rng=rng,
            finalize_end_turn=False,
        )

    assert rng.calls == []
    assert state.model_dump(mode="json") == state_before
    assert actor.model_dump(mode="json") == actor_before


def test_action_economy_extraction_boundaries() -> None:
    executor_source = inspect.getsource(ActionEconomyExecutor)
    from app.services.action_economy import action_economy_effects, action_economy_resolutions

    assert "def resolve_check(" not in executor_source
    assert "def resolve_save(" not in executor_source
    assert "def resolve_spell(" not in executor_source
    assert "def resolve_resource(" not in executor_source
    assert "dispatch_step_resolution" in vars(action_economy_resolutions)
    assert "apply_execution_effects" in vars(action_economy_effects)
    assert "Any" not in executor_source


def test_action_economy_complexity_regression() -> None:
    ruff = Path(sys.executable).with_name("ruff")
    completed = subprocess.run(
        [
            str(ruff),
            "check",
            "app/services/action_economy/action_economy_executor.py",
            "app/services/action_economy/action_economy_resolutions.py",
            "app/services/action_economy/action_economy_effects.py",
            "--select",
            "C901",
            "--output-format",
            "concise",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr
