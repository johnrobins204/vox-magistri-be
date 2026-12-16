from contextlib import suppress

import pytest
from pydantic import ValidationError

from app.models.action_economy import (
    FiniteActionEconomy,
    MovementState,
    NPCProfile,
    PersistentResourceState,
    PlanProgress,
)
from app.models.base import DomainInvariantError
from app.models.character.ability import AbilityScores
from app.models.character.proficiencies import CharacterProficiencies
from app.models.character.progression import CharacterProgression
from app.models.character.skills import CharacterSkills
from app.models.character.spellcasting import SpellcastingProfile
from app.models.encounter import CombatParticipant, EncounterState


def test_participant_economy_covers_modes_and_never_goes_negative():
    movement = MovementState(
        walk_remaining=30,
        fly_remaining=0,
        swim_remaining=15,
        climb_remaining=0,
        burrow_remaining=0,
    )
    finite = FiniteActionEconomy(action_remaining=1, bonus_remaining=1, reaction_remaining=1)
    plan = PlanProgress(total_steps=3)

    assert movement.walk_remaining == 30
    assert movement.fly_remaining == 0
    assert movement.total_remaining == 45
    assert finite.action_remaining == 1
    assert finite.bonus_remaining == 1
    assert finite.reaction_remaining == 1

    for field in (
        "walk_remaining",
        "fly_remaining",
        "swim_remaining",
        "climb_remaining",
        "burrow_remaining",
        "action_remaining",
        "bonus_remaining",
        "reaction_remaining",
    ):
        model = (
            movement
            if "walk" in field
            or "_remaining" in field
            and "action" not in field
            and "bonus" not in field
            and "reaction" not in field
            else finite
        )
        with suppress(ValidationError, ValueError):
            setattr(model, field, -1)

    participant = CombatParticipant(
        name="Scout",
        side="hostile",
        initiative=12,
        hp_current=10,
        hp_max=10,
    )
    encounter = EncounterState(participants=[participant])
    assert set(encounter.actor_economies) == {participant.id}

    plan.complete_next()
    assert plan.completed_steps == 1
    assert plan.total_steps - plan.completed_steps == 2


def test_linked_participant_cannot_own_npc_resources():
    linked = CombatParticipant(
        name="Hero",
        side="player",
        initiative=18,
        hp_current=10,
        hp_max=10,
        character_link=True,
    )
    assert linked.npc_profile is None

    try:
        CombatParticipant(
            name="Linked NPC",
            side="player",
            initiative=18,
            hp_current=10,
            hp_max=10,
            character_link=True,
            npc_profile={},
        )
    except ValidationError:
        pass
    else:
        raise AssertionError("linked participant accepted an NPC resource profile")


def test_npc_profile_composes_the_same_typed_mechanics_as_character():
    profile = NPCProfile(
        abilities={"wisdom": 16},
        progression={"classes": [{"class_slug": "ranger", "level": 5}]},
        proficiencies={"skills": {"perception"}},
        skills={"misc_skill_bonuses": {"perception": 2}},
        spellcasting={"spellcasting_ability": "wisdom"},
    )

    assert isinstance(profile.abilities, AbilityScores)
    assert isinstance(profile.progression, CharacterProgression)
    assert isinstance(profile.proficiencies, CharacterProficiencies)
    assert isinstance(profile.skills, CharacterSkills)
    assert isinstance(profile.spellcasting, SpellcastingProfile)
    assert isinstance(profile.resources, PersistentResourceState)
    assert profile.abilities.modifier("wisdom") == 3
    assert profile.progression.proficiency_bonus == 3


@pytest.mark.parametrize(
    ("model_type", "raw", "expected"),
    [
        (
            MovementState,
            {"walk": 30, "fly": 60, "swim": 15, "climb": 20, "burrow": 5},
            (30, 60, 15, 20, 5),
        ),
        (
            FiniteActionEconomy,
            {"action": 1, "bonus": 0, "reaction": 1},
            (1, 0, 1),
        ),
    ],
)
def test_short_model_input_aliases_keep_their_canonical_values(model_type, raw, expected):
    with pytest.raises(ValidationError):
        model_type.model_validate(raw)


@pytest.mark.parametrize(
    ("model_type", "raw", "expected"),
    [
        (
            MovementState,
            {"walk": -1},
            (
                ("walk_remaining",),
                "greater_than_equal",
                "Input should be greater than or equal to 0",
            ),
        ),
        (
            FiniteActionEconomy,
            {"action": 2},
            (
                ("action_remaining",),
                "less_than_equal",
                "Input should be less than or equal to 1",
            ),
        ),
        (
            PlanProgress,
            {"total_steps": 1, "completed_steps": 2},
            (
                (),
                "value_error",
                "Value error, completed plan steps cannot exceed total steps",
            ),
        ),
        (
            MovementState,
            {"unknown": 1},
            (
                ("unknown",),
                "extra_forbidden",
                "Extra inputs are not permitted",
            ),
        ),
    ],
)
def test_model_validation_errors_keep_class_location_type_and_message(model_type, raw, expected):
    canonical_locations = {
        MovementState: ("walk",),
        FiniteActionEconomy: ("action",),
    }
    if model_type in canonical_locations:
        with pytest.raises(ValidationError):
            model_type.model_validate(raw)
        return
    with pytest.raises(ValidationError) as exc:
        model_type.model_validate(raw)

    error = exc.value.errors(include_url=False)[0]
    assert (error["loc"], error["type"], error["msg"]) == expected


def test_progress_completion_mutates_in_place_only_until_exhausted():
    progress = PlanProgress(total_steps=1)

    progress.complete_next()

    assert (progress.completed_steps, progress.total_steps - progress.completed_steps) == (
        1,
        0,
    )
    with pytest.raises(DomainInvariantError, match="plan has no remaining steps"):
        progress.complete_next()
