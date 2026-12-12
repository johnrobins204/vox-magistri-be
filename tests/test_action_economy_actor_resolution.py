import pytest

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_service import ActionEconomyService
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.services.repos import SqliteSessionStore


class ScriptedRng:
    def __init__(self, values):
        self.values = list(values)
        self.calls = []

    def randint(self, low, high):
        self.calls.append((low, high))
        return self.values.pop(0)


def without_timestamps(value):
    if isinstance(value, dict):
        return {key: without_timestamps(item) for key, item in value.items() if key != "updated_at"}
    if isinstance(value, list):
        return [without_timestamps(item) for item in value]
    return value


def npc_profile():
    return {
        "combat_stats": {
            "speed_walk": 40,
            "speed_fly": 0,
            "speed_swim": 0,
            "speed_climb": 0,
            "speed_burrow": 0,
            "armor_class": 10,
            "initiative_bonus": 0,
            "passive_perception": 10,
            "passive_investigation": 10,
            "passive_insight": 10,
        },
        "abilities": {
            "strength": 16,
            "dexterity": 14,
            "constitution": 10,
            "intelligence": 10,
            "wisdom": 10,
            "charisma": 10,
        },
        "progression": {
            "classes": [],
            "xp": 0,
            "milestone_leveling": True,
            "feats": [],
        },
        "proficiencies": {
            "saving_throws": [],
            "half_skills": [],
            "skills": [],
            "expertise": [],
            "armor": [],
            "weapons": [],
            "tools": [],
            "languages": ["Common"],
        },
        "skills": {
            "misc_skill_bonuses": {},
            "misc_save_bonuses": {"dexterity": 4, "strength": 4},
            "passive_bonuses": {},
        },
        "spellcasting": {
            "spellcasting_ability": None,
            "slots": {
                1: {"slot_level": 1, "max_slots": 1, "used_slots": 0},
            },
            "pact_slots": None,
            "spells": [
                {
                    "spell_slug": "magic-missile",
                    "prepared": True,
                    "always_prepared": False,
                }
            ],
            "dc_bonus": 0,
            "attack_bonus": 0,
        },
        "resources": {
            "features": {},
            "inventory_charges": {
                "ki-point": {
                    "remaining": 1,
                    "maximum": 1,
                    "recharge_on": "none",
                },
            },
        },
    }


def encounter(*, active_id="wolf"):
    hero = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=10,
        hp_max=10,
        character_link=True,
    )
    wolf = CombatParticipant(
        id="wolf",
        name="Wolf",
        side="hostile",
        initiative=10,
        hp_current=8,
        hp_max=8,
        npc_profile=npc_profile(),
    )
    return EncounterState(
        participants=[hero, wolf],
        active_participant_id=active_id,
    )


def session_character():
    return Character.model_validate(
        {
            "identity": {
                "species_slug": "",
                "subspecies_slug": "",
                "background_slug": "",
                "alignment": None,
                "pronouns": "",
                "name": "Hero",
                "age": "",
                "height": "",
                "weight": "",
                "eyes": "",
                "skin": "",
                "hair": "",
                "appearance": "",
                "personality_traits": [],
                "ideals": [],
                "bonds": [],
                "flaws": [],
                "backstory": "",
            },
            "abilities": {
                "strength": 10,
                "dexterity": 18,
                "constitution": 10,
                "intelligence": 10,
                "wisdom": 10,
                "charisma": 10,
            },
            "economy_profile": {
                "combat_stats": {
                    "speed_walk": 90,
                    "speed_fly": 0,
                    "speed_swim": 0,
                    "speed_climb": 0,
                    "speed_burrow": 0,
                    "armor_class": 10,
                    "initiative_bonus": 0,
                    "passive_perception": 10,
                    "passive_investigation": 10,
                    "passive_insight": 10,
                },
                "resources": {
                    "features": {},
                    "inventory_charges": {
                        "ki-point": {
                            "remaining": 9,
                            "maximum": 9,
                            "recharge_on": "none",
                        },
                    },
                },
            },
            "progression": {
                "classes": [],
                "xp": 0,
                "milestone_leveling": True,
                "feats": [],
            },
            "proficiencies": {
                "saving_throws": [],
                "half_skills": [],
                "skills": [],
                "expertise": [],
                "armor": [],
                "weapons": [],
                "tools": [],
                "languages": ["Common"],
            },
            "skills": {
                "misc_skill_bonuses": {},
                "misc_save_bonuses": {"dexterity": 20, "strength": 20},
                "passive_bonuses": {},
            },
            "spellcasting": {
                "spellcasting_ability": None,
                "slots": {
                    1: {"slot_level": 1, "max_slots": 9, "used_slots": 0},
                },
                "pact_slots": None,
                "spells": [
                    {
                        "spell_slug": "magic-missile",
                        "prepared": True,
                        "always_prepared": False,
                    }
                ],
                "dc_bonus": 0,
                "attack_bonus": 0,
            },
        }
    )


def state_without_owned_source(*, linked):
    participant = CombatParticipant(
        id="actor",
        name="Actor",
        side="hostile",
        initiative=10,
        hp_current=8,
        hp_max=8,
        character_link=linked,
    )
    if not linked:
        participant = participant.model_copy(update={"npc_profile": None})
    state = EncounterState(
        participants=[participant],
        active_participant_id="actor",
    )
    state.actor_economies["actor"].movement.walk_remaining = 30
    return state


def test_omitted_unlinked_profile_is_not_silently_defaulted():
    participant = CombatParticipant(
        name="Wolf",
        side="hostile",
        initiative=10,
        hp_current=8,
        hp_max=8,
    )

    assert participant.npc_profile is None


@pytest.mark.parametrize("linked", [True, False])
@pytest.mark.parametrize("operation", ["prepare", "preview_static", "preview_resolved"])
def test_missing_participant_owned_actor_fails_before_rng(linked, operation):
    state = state_without_owned_source(linked=linked)
    plan = ActionEconomyPlan(
        actor_id="actor",
        steps=[{"kind": "check", "ability": "wisdom", "dc": 10}],
    )
    rng = ScriptedRng([10])
    service = ActionEconomyService()

    with pytest.raises(ActionEconomyError):
        if operation == "prepare":
            service.prepare_plan(plan, state, rng=rng)
        elif operation == "preview_static":
            service.preview(plan, state, resolve=False, rng=rng)
        else:
            service.preview(plan, state, resolve=True, rng=rng)

    assert rng.calls == []


def test_unlinked_participant_uses_its_profile_for_session_preparation():
    store = SqliteSessionStore(":memory:")
    character = session_character()
    state = encounter()
    try:
        store.create_session("s-1", character.model_dump(mode="json"))
        store.save_encounter("s-1", state.model_dump(mode="json"))

        prepared = ActionEconomyService(store=store).prepare_plan(
            "s-1",
            ActionEconomyPlan(
                actor_id="wolf",
                steps=[{"kind": "move", "distance_feet": 10}],
            ),
        )

        assert prepared.encounter.actor_economies["wolf"].movement.walk_remaining == 40
        assert prepared.character == character
        assert prepared.npc_profile is not None
        assert prepared.npc_profile.combat_stats.speed_walk == 40
        assert store.get_character("s-1") == character.model_dump(mode="json")
    finally:
        store.close()


@pytest.mark.parametrize(
    ("step", "expected_modifier"),
    [
        ({"kind": "check", "ability": "dexterity", "dc": 5}, 6),
        ({"kind": "save", "ability": "strength", "dc": 5}, 7),
    ],
)
def test_unlinked_checks_and_saves_never_use_session_character(step, expected_modifier):
    rng = ScriptedRng([10])
    result = ActionEconomyService().preview(
        ActionEconomyPlan(actor_id="wolf", steps=[step]),
        encounter(),
        character=session_character(),
        rng=rng,
    )

    assert result.resolved_steps[0].resolution["modifier"] == expected_modifier
    assert rng.calls == [(1, 20)]


@pytest.mark.parametrize("kind", ["cast", "resource"])
def test_unlinked_persistent_mutations_only_copy_participant_profile(kind):
    character = session_character()
    state = encounter()
    step = (
        {"kind": "cast", "spell_id": "magic-missile"}
        if kind == "cast"
        else {"kind": "resource", "resource_id": "ki-point"}
    )

    result = ActionEconomyService().preview(
        ActionEconomyPlan(actor_id="wolf", steps=[step]),
        state,
        character=character,
    )

    assert result.character == character
    assert result.npc_profile is not None
    if kind == "cast":
        assert result.npc_profile.spellcasting.slots[1].remaining == 0
        assert result.character.spellcasting.slots[1].remaining == 9
    else:
        assert result.npc_profile.resources.remaining("ki-point") == 0
        assert result.character.economy_profile.resources.remaining("ki-point") == 9


@pytest.mark.parametrize("linked", [True, False])
@pytest.mark.parametrize("kind", ["move", "check", "save", "cast", "resource"])
def test_every_mechanics_path_resolves_the_participant_owner(linked, kind):
    actor_id = "hero" if linked else "wolf"
    state = encounter(active_id=actor_id)
    character = session_character()
    service = ActionEconomyService()
    steps = {
        "move": {"kind": "move", "distance_feet": 5},
        "check": {"kind": "check", "ability": "dexterity", "dc": 5},
        "save": {"kind": "save", "ability": "strength", "dc": 5},
        "cast": {"kind": "cast", "spell_id": "magic-missile"},
        "resource": {"kind": "resource", "resource_id": "ki-point"},
    }

    if kind == "move":
        result = service.prepare_plan(
            ActionEconomyPlan(actor_id=actor_id, steps=[steps[kind]]),
            state,
            character=character,
        )
        expected_speed = 90 if linked else 40
        assert result.encounter.actor_economies[actor_id].movement.walk_remaining == expected_speed
    else:
        result = service.preview(
            ActionEconomyPlan(actor_id=actor_id, steps=[steps[kind]]),
            state,
            character=character,
            rng=ScriptedRng([10]),
        )
        resolution = result.resolved_steps[0].resolution
        if kind in {"check", "save"}:
            expected = (
                24 if linked and kind == "check" else 20 if linked else 7 if kind == "save" else 6
            )
            assert resolution["modifier"] == expected
        elif kind == "cast":
            if linked:
                slots = result.character.spellcasting.slots[1].remaining
            else:
                slots = result.npc_profile.spellcasting.slots[1].remaining
            assert slots == (8 if linked else 0)
        else:
            if linked:
                remaining = result.character.economy_profile.resources.remaining("ki-point")
            else:
                remaining = result.npc_profile.resources.remaining("ki-point")
            assert remaining == (8 if linked else 0)


def test_known_non_active_actor_keeps_active_and_off_turn_reaction_rules():
    service = ActionEconomyService()
    state = encounter(active_id="hero")

    with pytest.raises(ActionEconomyError, match="active participant"):
        service.preview(
            ActionEconomyPlan(actor_id="wolf", steps=[{"kind": "action", "action_id": "dash"}]),
            state,
            character=session_character(),
        )

    reaction = service.preview(
        ActionEconomyPlan(
            actor_id="wolf",
            steps=[{"kind": "reaction", "action_id": "opportunity-attack"}],
        ),
        state,
        character=session_character(),
    )
    assert reaction.encounter.actor_economies["wolf"].finite.reaction_remaining == 0


@pytest.mark.parametrize(
    "step",
    [
        {"kind": "move", "distance_feet": 5},
        {"kind": "check", "ability": "dexterity", "dc": 5},
        {"kind": "save", "ability": "strength", "dc": 5},
        {"kind": "cast", "spell_id": "magic-missile"},
        {"kind": "resource", "resource_id": "ki-point"},
        {"kind": "end-turn"},
    ],
)
def test_unlinked_npc_commit_changes_only_exact_participant_profile(monkeypatch, step):
    store = SqliteSessionStore(":memory:")
    character = session_character()
    state = encounter()
    store.create_session("npc-commit", character.model_dump(mode="json"))
    store.save_encounter("npc-commit", state.model_dump(mode="json"))
    before_character = store.get_character("npc-commit")
    before_encounter = store.get_encounter("npc-commit")
    before_hero = before_encounter["participants"][0]
    before_wolf_profile = before_encounter["participants"][1]["npc_profile"]
    original_commit = store.commit_mutation
    commits = []

    def record_commit(*args, **kwargs):
        commits.append((args, kwargs))
        return original_commit(*args, **kwargs)

    monkeypatch.setattr(store, "commit_mutation", record_commit)
    try:
        result = ActionEconomyService(store=store).commit_step(
            "npc-commit",
            ActionEconomyPlan(actor_id="wolf", steps=[step]),
            source="server",
            rng=ScriptedRng([10]),
        )

        assert len(commits) == 1
        assert "character" not in commits[0][1]
        assert store.get_character("npc-commit") == before_character
        assert result["encounter"]["participants"][0] == before_hero
        assert len(store.list_mutation_audit("npc-commit")) == 1
        wolf = result["encounter"]["participants"][1]
        if step["kind"] == "cast":
            assert wolf["npc_profile"]["spellcasting"]["slots"]["1"]["used_slots"] == 1
        elif step["kind"] == "resource":
            assert (
                wolf["npc_profile"]["resources"]["inventory_charges"]["ki-point"]["remaining"] == 0
            )
        else:
            assert without_timestamps(wolf["npc_profile"]) == without_timestamps(
                before_wolf_profile
            )
    finally:
        store.close()
