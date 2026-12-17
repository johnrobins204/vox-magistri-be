from copy import deepcopy

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState


def _merge(base, overrides):
    merged = deepcopy(base)
    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge(merged[key], value)
        else:
            merged[key] = deepcopy(value)
    return merged


def identity_document(name="Hero", **overrides):
    return _merge(
        {
            "species_slug": "",
            "subspecies_slug": "",
            "background_slug": "",
            "alignment": None,
            "pronouns": "",
            "name": name,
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
        overrides,
    )


def abilities_document(**overrides):
    return _merge(
        {
            "strength": 10,
            "dexterity": 10,
            "constitution": 10,
            "intelligence": 10,
            "wisdom": 10,
            "charisma": 10,
        },
        overrides,
    )


def progression_document(**overrides):
    return _merge(
        {
            "classes": [],
            "xp": 0,
            "milestone_leveling": True,
            "feats": [],
        },
        overrides,
    )


def proficiencies_document(**overrides):
    return _merge(
        {
            "saving_throws": [],
            "half_skills": [],
            "skills": [],
            "expertise": [],
            "armor": [],
            "weapons": [],
            "tools": [],
            "languages": ["Common"],
        },
        overrides,
    )


def skills_document(**overrides):
    return _merge(
        {
            "misc_skill_bonuses": {},
            "misc_save_bonuses": {},
            "passive_bonuses": {},
        },
        overrides,
    )


def spellcasting_document(**overrides):
    return _merge(
        {
            "spellcasting_ability": None,
            "slots": {},
            "pact_slots": None,
            "spells": [],
            "dc_bonus": 0,
            "attack_bonus": 0,
        },
        overrides,
    )


def combat_stats_document(**overrides):
    return _merge(
        {
            "speed_walk": 30,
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
        overrides,
    )


def resources_document(**overrides):
    return _merge(
        {
            "features": {},
            "inventory_charges": {},
        },
        overrides,
    )


def character_document(
    *,
    character_id="hero-1",
    name="Hero",
    current_hp=10,
    maximum_hp=10,
    **overrides,
):
    return _merge(
        {
            "id": character_id,
            "identity": identity_document(name),
            "hit_points": {
                "current": current_hp,
                "maximum": maximum_hp,
                "temporary": 0,
                "hit_dice_current": {},
                "hit_dice_max": {},
                "death_successes": 0,
                "death_failures": 0,
            },
            "abilities": abilities_document(),
            "proficiencies": proficiencies_document(),
            "progression": progression_document(),
            "skills": skills_document(),
            "spellcasting": spellcasting_document(),
            "economy_profile": {
                "combat_stats": combat_stats_document(),
                "resources": resources_document(),
            },
        },
        overrides,
    )


def npc_profile_document(**overrides):
    return _merge(
        {
            "abilities": abilities_document(),
            "progression": progression_document(),
            "proficiencies": proficiencies_document(),
            "skills": skills_document(),
            "spellcasting": spellcasting_document(),
            "combat_stats": combat_stats_document(),
            "resources": resources_document(),
        },
        overrides,
    )


def participant_document(
    *,
    participant_id,
    name,
    side,
    initiative,
    hp_current,
    hp_max,
    character_link=False,
    npc_profile=None,
    **overrides,
):
    return _merge(
        {
            "id": participant_id,
            "name": name,
            "side": side,
            "initiative": initiative,
            "hp_current": hp_current,
            "hp_max": hp_max,
            "character_link": character_link,
            "npc_profile": npc_profile,
        },
        overrides,
    )


def encounter_document(
    *,
    participants,
    encounter_id="encounter-1",
    round_number=1,
    active_participant_id=None,
    **overrides,
):
    first = participants[0] if participants else None
    return _merge(
        {
            "id": encounter_id,
            "round": round_number,
            "participants": participants,
            "active_participant_id": active_participant_id
            or (first.get("id") if isinstance(first, dict) else getattr(first, "id", None)),
        },
        overrides,
    )


def make_character(**overrides):
    return Character.model_validate(character_document(**overrides))


def make_participant(**overrides):
    return CombatParticipant.model_validate(participant_document(**overrides))


def make_encounter(*, participants, **overrides):
    return EncounterState.model_validate(
        encounter_document(participants=participants, **overrides)
    )
