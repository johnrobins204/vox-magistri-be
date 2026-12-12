"""Pure copy-first checks, saves, spell and resource resolution."""

from __future__ import annotations

from typing import Any

from app.intelligence.character_mods import (
    server_ability_modifier,
    server_save_bonus,
    server_skill_bonus,
)
from app.intelligence.tools.roll import evaluate
from app.models.action_economy import NPCProfile, ResolvedActor
from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x__copy__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__copy__mutmut)
def _copy(value: Character | NPCProfile) -> Character | NPCProfile:
    return value.model_copy(deep=True)


def x__copy__mutmut_orig(value: Character | NPCProfile) -> Character | NPCProfile:
    return value.model_copy(deep=True)


def x__copy__mutmut_1(value: Character | NPCProfile) -> Character | NPCProfile:
    return value.model_copy(deep=None)


def x__copy__mutmut_2(value: Character | NPCProfile) -> Character | NPCProfile:
    return value.model_copy(deep=False)

mutants_x__copy__mutmut['_mutmut_orig'] = x__copy__mutmut_orig # type: ignore # mutmut generated
mutants_x__copy__mutmut['x__copy__mutmut_1'] = x__copy__mutmut_1 # type: ignore # mutmut generated
mutants_x__copy__mutmut['x__copy__mutmut_2'] = x__copy__mutmut_2 # type: ignore # mutmut generated
mutants_x__source__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__source__mutmut)
def _source(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if character is not None else npc_profile
    return source


def x__source__mutmut_orig(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if character is not None else npc_profile
    return source


def x__source__mutmut_1(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None or npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if character is not None else npc_profile
    return source


def x__source__mutmut_2(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is None and npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if character is not None else npc_profile
    return source


def x__source__mutmut_3(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if character is not None else npc_profile
    return source


def x__source__mutmut_4(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError(None)
    source = character if character is not None else npc_profile
    return source


def x__source__mutmut_5(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("XXactor resolution must select exactly one sourceXX")
    source = character if character is not None else npc_profile
    return source


def x__source__mutmut_6(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("ACTOR RESOLUTION MUST SELECT EXACTLY ONE SOURCE")
    source = character if character is not None else npc_profile
    return source


def x__source__mutmut_7(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = None
    return source


def x__source__mutmut_8(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if (character is not None) and False else npc_profile
    return source


def x__source__mutmut_9(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if (character is not None) or True else npc_profile
    return source


def x__source__mutmut_10(
    character: Character | None,
    npc_profile: NPCProfile | None,
) -> Character | NPCProfile:
    if character is not None and npc_profile is not None:
        raise ActionEconomyError("actor resolution must select exactly one source")
    source = character if character is None else npc_profile
    return source

mutants_x__source__mutmut['_mutmut_orig'] = x__source__mutmut_orig # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_1'] = x__source__mutmut_1 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_2'] = x__source__mutmut_2 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_3'] = x__source__mutmut_3 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_4'] = x__source__mutmut_4 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_5'] = x__source__mutmut_5 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_6'] = x__source__mutmut_6 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_7'] = x__source__mutmut_7 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_8'] = x__source__mutmut_8 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_9'] = x__source__mutmut_9 # type: ignore # mutmut generated
mutants_x__source__mutmut['x__source__mutmut_10'] = x__source__mutmut_10 # type: ignore # mutmut generated


def _resources(source: Character | NPCProfile):
    if isinstance(source, Character):
        return source.economy_profile.resources
    return source.resources
mutants_x_resolve_participant_actor__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_resolve_participant_actor__mutmut)
def resolve_participant_actor(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_orig(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_1(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = None
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_2(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        None,
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_3(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_4(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_5(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id != actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_6(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is not None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_7(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError(None)
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_8(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("XXunknown plan actorXX")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_9(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("UNKNOWN PLAN ACTOR")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_10(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is not None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_11(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError(None)
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_12(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("XXlinked participant character is missingXX")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_13(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("LINKED PARTICIPANT CHARACTER IS MISSING")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_14(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(None, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_15(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, None, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_16(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, None)
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_17(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_18(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_19(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, )
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_20(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "XXcharacterXX")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_21(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "CHARACTER")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_22(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is not None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_23(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError(None)
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_24(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("XXparticipant NPC profile is missingXX")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_25(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant npc profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_26(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("PARTICIPANT NPC PROFILE IS MISSING")
    return ResolvedActor(actor_id, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_27(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(None, participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_28(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, None, "npc_profile")


def x_resolve_participant_actor__mutmut_29(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, None)


def x_resolve_participant_actor__mutmut_30(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(participant.npc_profile, "npc_profile")


def x_resolve_participant_actor__mutmut_31(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, "npc_profile")


def x_resolve_participant_actor__mutmut_32(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, )


def x_resolve_participant_actor__mutmut_33(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "XXnpc_profileXX")


def x_resolve_participant_actor__mutmut_34(
    encounter: EncounterState,
    actor_id: str,
    character: Character | None,
) -> ResolvedActor:
    participant = next(
        (item for item in encounter.participants if item.id == actor_id),
        None,
    )
    if participant is None:
        raise ActionEconomyError("unknown plan actor")
    if participant.character_link:
        if character is None:
            raise ActionEconomyError("linked participant character is missing")
        return ResolvedActor(actor_id, character, "character")
    if participant.npc_profile is None:
        raise ActionEconomyError("participant NPC profile is missing")
    return ResolvedActor(actor_id, participant.npc_profile, "NPC_PROFILE")

mutants_x_resolve_participant_actor__mutmut['_mutmut_orig'] = x_resolve_participant_actor__mutmut_orig # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_1'] = x_resolve_participant_actor__mutmut_1 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_2'] = x_resolve_participant_actor__mutmut_2 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_3'] = x_resolve_participant_actor__mutmut_3 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_4'] = x_resolve_participant_actor__mutmut_4 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_5'] = x_resolve_participant_actor__mutmut_5 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_6'] = x_resolve_participant_actor__mutmut_6 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_7'] = x_resolve_participant_actor__mutmut_7 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_8'] = x_resolve_participant_actor__mutmut_8 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_9'] = x_resolve_participant_actor__mutmut_9 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_10'] = x_resolve_participant_actor__mutmut_10 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_11'] = x_resolve_participant_actor__mutmut_11 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_12'] = x_resolve_participant_actor__mutmut_12 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_13'] = x_resolve_participant_actor__mutmut_13 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_14'] = x_resolve_participant_actor__mutmut_14 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_15'] = x_resolve_participant_actor__mutmut_15 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_16'] = x_resolve_participant_actor__mutmut_16 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_17'] = x_resolve_participant_actor__mutmut_17 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_18'] = x_resolve_participant_actor__mutmut_18 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_19'] = x_resolve_participant_actor__mutmut_19 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_20'] = x_resolve_participant_actor__mutmut_20 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_21'] = x_resolve_participant_actor__mutmut_21 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_22'] = x_resolve_participant_actor__mutmut_22 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_23'] = x_resolve_participant_actor__mutmut_23 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_24'] = x_resolve_participant_actor__mutmut_24 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_25'] = x_resolve_participant_actor__mutmut_25 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_26'] = x_resolve_participant_actor__mutmut_26 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_27'] = x_resolve_participant_actor__mutmut_27 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_28'] = x_resolve_participant_actor__mutmut_28 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_29'] = x_resolve_participant_actor__mutmut_29 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_30'] = x_resolve_participant_actor__mutmut_30 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_31'] = x_resolve_participant_actor__mutmut_31 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_32'] = x_resolve_participant_actor__mutmut_32 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_33'] = x_resolve_participant_actor__mutmut_33 # type: ignore # mutmut generated
mutants_x_resolve_participant_actor__mutmut['x_resolve_participant_actor__mutmut_34'] = x_resolve_participant_actor__mutmut_34 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__ability_name__mutmut)
def _ability_name(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_orig(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_1(value: str) -> str:
    name = None
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_2(value: str) -> str:
    name = value.strip().upper()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_3(value: str) -> str:
    name = value.strip().lower()
    aliases = None
    return aliases.get(name, name)


def x__ability_name__mutmut_4(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "XXstrXX": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_5(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "STR": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_6(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "XXstrengthXX",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_7(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "STRENGTH",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_8(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "XXdexXX": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_9(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "DEX": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_10(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "XXdexterityXX",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_11(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "DEXTERITY",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_12(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "XXconXX": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_13(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "CON": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_14(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "XXconstitutionXX",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_15(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "CONSTITUTION",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_16(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "XXintXX": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_17(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "INT": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_18(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "XXintelligenceXX",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_19(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "INTELLIGENCE",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_20(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "XXwisXX": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_21(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "WIS": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_22(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "XXwisdomXX",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_23(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "WISDOM",
        "cha": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_24(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "XXchaXX": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_25(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "CHA": "charisma",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_26(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "XXcharismaXX",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_27(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "CHARISMA",
    }
    return aliases.get(name, name)


def x__ability_name__mutmut_28(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(None, name)


def x__ability_name__mutmut_29(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, None)


def x__ability_name__mutmut_30(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name)


def x__ability_name__mutmut_31(value: str) -> str:
    name = value.strip().lower()
    aliases = {
        "str": "strength",
        "dex": "dexterity",
        "con": "constitution",
        "int": "intelligence",
        "wis": "wisdom",
        "cha": "charisma",
    }
    return aliases.get(name, )

mutants_x__ability_name__mutmut['_mutmut_orig'] = x__ability_name__mutmut_orig # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_1'] = x__ability_name__mutmut_1 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_2'] = x__ability_name__mutmut_2 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_3'] = x__ability_name__mutmut_3 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_4'] = x__ability_name__mutmut_4 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_5'] = x__ability_name__mutmut_5 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_6'] = x__ability_name__mutmut_6 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_7'] = x__ability_name__mutmut_7 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_8'] = x__ability_name__mutmut_8 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_9'] = x__ability_name__mutmut_9 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_10'] = x__ability_name__mutmut_10 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_11'] = x__ability_name__mutmut_11 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_12'] = x__ability_name__mutmut_12 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_13'] = x__ability_name__mutmut_13 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_14'] = x__ability_name__mutmut_14 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_15'] = x__ability_name__mutmut_15 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_16'] = x__ability_name__mutmut_16 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_17'] = x__ability_name__mutmut_17 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_18'] = x__ability_name__mutmut_18 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_19'] = x__ability_name__mutmut_19 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_20'] = x__ability_name__mutmut_20 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_21'] = x__ability_name__mutmut_21 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_22'] = x__ability_name__mutmut_22 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_23'] = x__ability_name__mutmut_23 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_24'] = x__ability_name__mutmut_24 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_25'] = x__ability_name__mutmut_25 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_26'] = x__ability_name__mutmut_26 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_27'] = x__ability_name__mutmut_27 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_28'] = x__ability_name__mutmut_28 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_29'] = x__ability_name__mutmut_29 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_30'] = x__ability_name__mutmut_30 # type: ignore # mutmut generated
mutants_x__ability_name__mutmut['x__ability_name__mutmut_31'] = x__ability_name__mutmut_31 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_resolve_check__mutmut)
def resolve_check(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_orig(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_1(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = True,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_2(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = True,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_3(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = None
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_4(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if (hasattr(step, "model_dump")) and False else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_5(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if (hasattr(step, "model_dump")) or True else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_6(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode=None) if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_7(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="XXjsonXX") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_8(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="JSON") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_9(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(None, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_10(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, None) else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_11(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr("model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_12(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, ) else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_13(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "XXmodel_dumpXX") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_14(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "MODEL_DUMP") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_15(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(None)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_16(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = None
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_17(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get(None)
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_18(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("XXdcXX")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_19(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("DC")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_20(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) and not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_21(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) and isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_22(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_23(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_24(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 2 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_25(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 < dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_26(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc < 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_27(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 31:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_28(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError(None)
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_29(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("XXinvalid check DCXX")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_30(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check dc")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_31(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("INVALID CHECK DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_32(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage or disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_33(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError(None)

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_34(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("XXadvantage and disadvantage cannot both applyXX")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_35(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("ADVANTAGE AND DISADVANTAGE CANNOT BOTH APPLY")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_36(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = None
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_37(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(None, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_38(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, None)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_39(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_40(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, )
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_41(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = None
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_42(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get(None)
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_43(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("XXskillXX")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_44(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("SKILL")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_45(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = None
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_46(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(None)
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_47(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["XXabilityXX"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_48(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ABILITY"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_49(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = None
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_50(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(None, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_51(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, None)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_52(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_53(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, )
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_54(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = None
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_55(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(None, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_56(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, None)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_57(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_58(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, )
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_59(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier = source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_60(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier -= source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_61(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(None)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_62(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = None
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_63(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if (advantage) and False else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_64(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if (advantage) or True else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_65(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "XXadvantageXX" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_66(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "ADVANTAGE" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_67(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if (disadvantage) and False else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_68(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if (disadvantage) or True else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_69(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "XXdisadvantageXX" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_70(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "DISADVANTAGE" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_71(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "XXnormalXX"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_72(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "NORMAL"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_73(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = None
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_74(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if (advantage) and False else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_75(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if (advantage) or True else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_76(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "XXadvXX" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_77(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "ADV" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_78(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if (disadvantage) and False else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_79(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if (disadvantage) or True else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_80(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "XXdisXX" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_81(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "DIS" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_82(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "XX1d20XX"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_83(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1D20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_84(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = None
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_85(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if (modifier >= 0) and False else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_86(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if (modifier >= 0) or True else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_87(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier > 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_88(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 1 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_89(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = None
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_90(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(None, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_91(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, None)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_92(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_93(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, )
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_94(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = None
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_95(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["XXmetaXX"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_96(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["META"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_97(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["XXtotalXX"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_98(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["TOTAL"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_99(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "XXkindXX": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_100(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "KIND": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_101(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "XXcheckXX",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_102(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "CHECK",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_103(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "XXabilityXX": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_104(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ABILITY": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_105(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "XXskillXX": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_106(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "SKILL": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_107(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "XXdcXX": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_108(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "DC": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_109(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "XXmodifierXX": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_110(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "MODIFIER": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_111(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "XXmodeXX": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_112(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "MODE": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_113(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "XXrollXX": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_114(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "ROLL": roll,
        "success": total >= dc,
    }


def x_resolve_check__mutmut_115(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "XXsuccessXX": total >= dc,
    }


def x_resolve_check__mutmut_116(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "SUCCESS": total >= dc,
    }


def x_resolve_check__mutmut_117(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid check DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")

    source = _source(character, npc_profile)
    skill = data.get("skill")
    ability = _ability_name(data["ability"])
    if skill:
        modifier = server_skill_bonus(source, skill)
    else:
        modifier = server_ability_modifier(source, ability)
        modifier += source.skills.miscellaneous_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "check",
        "ability": ability,
        "skill": skill,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total > dc,
    }

mutants_x_resolve_check__mutmut['_mutmut_orig'] = x_resolve_check__mutmut_orig # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_1'] = x_resolve_check__mutmut_1 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_2'] = x_resolve_check__mutmut_2 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_3'] = x_resolve_check__mutmut_3 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_4'] = x_resolve_check__mutmut_4 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_5'] = x_resolve_check__mutmut_5 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_6'] = x_resolve_check__mutmut_6 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_7'] = x_resolve_check__mutmut_7 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_8'] = x_resolve_check__mutmut_8 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_9'] = x_resolve_check__mutmut_9 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_10'] = x_resolve_check__mutmut_10 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_11'] = x_resolve_check__mutmut_11 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_12'] = x_resolve_check__mutmut_12 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_13'] = x_resolve_check__mutmut_13 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_14'] = x_resolve_check__mutmut_14 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_15'] = x_resolve_check__mutmut_15 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_16'] = x_resolve_check__mutmut_16 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_17'] = x_resolve_check__mutmut_17 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_18'] = x_resolve_check__mutmut_18 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_19'] = x_resolve_check__mutmut_19 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_20'] = x_resolve_check__mutmut_20 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_21'] = x_resolve_check__mutmut_21 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_22'] = x_resolve_check__mutmut_22 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_23'] = x_resolve_check__mutmut_23 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_24'] = x_resolve_check__mutmut_24 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_25'] = x_resolve_check__mutmut_25 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_26'] = x_resolve_check__mutmut_26 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_27'] = x_resolve_check__mutmut_27 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_28'] = x_resolve_check__mutmut_28 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_29'] = x_resolve_check__mutmut_29 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_30'] = x_resolve_check__mutmut_30 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_31'] = x_resolve_check__mutmut_31 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_32'] = x_resolve_check__mutmut_32 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_33'] = x_resolve_check__mutmut_33 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_34'] = x_resolve_check__mutmut_34 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_35'] = x_resolve_check__mutmut_35 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_36'] = x_resolve_check__mutmut_36 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_37'] = x_resolve_check__mutmut_37 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_38'] = x_resolve_check__mutmut_38 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_39'] = x_resolve_check__mutmut_39 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_40'] = x_resolve_check__mutmut_40 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_41'] = x_resolve_check__mutmut_41 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_42'] = x_resolve_check__mutmut_42 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_43'] = x_resolve_check__mutmut_43 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_44'] = x_resolve_check__mutmut_44 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_45'] = x_resolve_check__mutmut_45 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_46'] = x_resolve_check__mutmut_46 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_47'] = x_resolve_check__mutmut_47 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_48'] = x_resolve_check__mutmut_48 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_49'] = x_resolve_check__mutmut_49 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_50'] = x_resolve_check__mutmut_50 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_51'] = x_resolve_check__mutmut_51 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_52'] = x_resolve_check__mutmut_52 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_53'] = x_resolve_check__mutmut_53 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_54'] = x_resolve_check__mutmut_54 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_55'] = x_resolve_check__mutmut_55 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_56'] = x_resolve_check__mutmut_56 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_57'] = x_resolve_check__mutmut_57 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_58'] = x_resolve_check__mutmut_58 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_59'] = x_resolve_check__mutmut_59 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_60'] = x_resolve_check__mutmut_60 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_61'] = x_resolve_check__mutmut_61 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_62'] = x_resolve_check__mutmut_62 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_63'] = x_resolve_check__mutmut_63 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_64'] = x_resolve_check__mutmut_64 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_65'] = x_resolve_check__mutmut_65 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_66'] = x_resolve_check__mutmut_66 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_67'] = x_resolve_check__mutmut_67 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_68'] = x_resolve_check__mutmut_68 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_69'] = x_resolve_check__mutmut_69 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_70'] = x_resolve_check__mutmut_70 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_71'] = x_resolve_check__mutmut_71 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_72'] = x_resolve_check__mutmut_72 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_73'] = x_resolve_check__mutmut_73 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_74'] = x_resolve_check__mutmut_74 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_75'] = x_resolve_check__mutmut_75 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_76'] = x_resolve_check__mutmut_76 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_77'] = x_resolve_check__mutmut_77 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_78'] = x_resolve_check__mutmut_78 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_79'] = x_resolve_check__mutmut_79 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_80'] = x_resolve_check__mutmut_80 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_81'] = x_resolve_check__mutmut_81 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_82'] = x_resolve_check__mutmut_82 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_83'] = x_resolve_check__mutmut_83 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_84'] = x_resolve_check__mutmut_84 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_85'] = x_resolve_check__mutmut_85 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_86'] = x_resolve_check__mutmut_86 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_87'] = x_resolve_check__mutmut_87 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_88'] = x_resolve_check__mutmut_88 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_89'] = x_resolve_check__mutmut_89 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_90'] = x_resolve_check__mutmut_90 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_91'] = x_resolve_check__mutmut_91 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_92'] = x_resolve_check__mutmut_92 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_93'] = x_resolve_check__mutmut_93 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_94'] = x_resolve_check__mutmut_94 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_95'] = x_resolve_check__mutmut_95 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_96'] = x_resolve_check__mutmut_96 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_97'] = x_resolve_check__mutmut_97 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_98'] = x_resolve_check__mutmut_98 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_99'] = x_resolve_check__mutmut_99 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_100'] = x_resolve_check__mutmut_100 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_101'] = x_resolve_check__mutmut_101 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_102'] = x_resolve_check__mutmut_102 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_103'] = x_resolve_check__mutmut_103 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_104'] = x_resolve_check__mutmut_104 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_105'] = x_resolve_check__mutmut_105 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_106'] = x_resolve_check__mutmut_106 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_107'] = x_resolve_check__mutmut_107 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_108'] = x_resolve_check__mutmut_108 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_109'] = x_resolve_check__mutmut_109 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_110'] = x_resolve_check__mutmut_110 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_111'] = x_resolve_check__mutmut_111 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_112'] = x_resolve_check__mutmut_112 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_113'] = x_resolve_check__mutmut_113 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_114'] = x_resolve_check__mutmut_114 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_115'] = x_resolve_check__mutmut_115 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_116'] = x_resolve_check__mutmut_116 # type: ignore # mutmut generated
mutants_x_resolve_check__mutmut['x_resolve_check__mutmut_117'] = x_resolve_check__mutmut_117 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_resolve_save__mutmut)
def resolve_save(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_orig(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_1(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = True,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_2(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = True,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_3(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = None
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_4(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if (hasattr(step, "model_dump")) and False else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_5(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if (hasattr(step, "model_dump")) or True else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_6(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode=None) if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_7(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="XXjsonXX") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_8(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="JSON") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_9(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(None, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_10(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, None) else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_11(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr("model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_12(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, ) else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_13(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "XXmodel_dumpXX") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_14(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "MODEL_DUMP") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_15(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(None)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_16(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = None
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_17(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get(None)
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_18(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("XXdcXX")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_19(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("DC")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_20(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) and not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_21(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) and isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_22(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_23(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_24(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 2 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_25(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 < dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_26(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc < 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_27(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 31:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_28(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError(None)
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_29(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("XXinvalid save DCXX")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_30(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save dc")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_31(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("INVALID SAVE DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_32(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage or disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_33(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError(None)
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_34(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("XXadvantage and disadvantage cannot both applyXX")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_35(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("ADVANTAGE AND DISADVANTAGE CANNOT BOTH APPLY")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_36(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = None
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_37(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(None, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_38(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, None)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_39(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_40(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, )
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_41(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = None
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_42(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(None)
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_43(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["XXabilityXX"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_44(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ABILITY"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_45(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = None
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_46(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(None, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_47(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, None)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_48(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_49(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, )
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_50(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = None
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_51(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if (advantage) and False else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_52(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if (advantage) or True else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_53(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "XXadvantageXX" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_54(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "ADVANTAGE" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_55(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if (disadvantage) and False else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_56(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if (disadvantage) or True else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_57(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "XXdisadvantageXX" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_58(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "DISADVANTAGE" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_59(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "XXnormalXX"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_60(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "NORMAL"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_61(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = None
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_62(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if (advantage) and False else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_63(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if (advantage) or True else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_64(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "XXadvXX" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_65(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "ADV" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_66(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if (disadvantage) and False else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_67(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if (disadvantage) or True else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_68(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "XXdisXX" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_69(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "DIS" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_70(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "XX1d20XX"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_71(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1D20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_72(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = None
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_73(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if (modifier >= 0) and False else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_74(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if (modifier >= 0) or True else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_75(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier > 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_76(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 1 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_77(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = None
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_78(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(None, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_79(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, None)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_80(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_81(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, )
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_82(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = None
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_83(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["XXmetaXX"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_84(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["META"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_85(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["XXtotalXX"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_86(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["TOTAL"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_87(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "XXkindXX": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_88(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "KIND": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_89(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "XXsaveXX",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_90(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "SAVE",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_91(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "XXabilityXX": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_92(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ABILITY": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_93(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "XXdcXX": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_94(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "DC": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_95(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "XXmodifierXX": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_96(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "MODIFIER": modifier,
        "mode": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_97(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "XXmodeXX": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_98(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "MODE": mode,
        "roll": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_99(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "XXrollXX": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_100(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "ROLL": roll,
        "success": total >= dc,
    }


def x_resolve_save__mutmut_101(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "XXsuccessXX": total >= dc,
    }


def x_resolve_save__mutmut_102(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "SUCCESS": total >= dc,
    }


def x_resolve_save__mutmut_103(
    step: dict[str, Any] | Any,
    character: Character | None,
    npc_profile: NPCProfile | None,
    rng: Any,
    advantage: bool = False,
    disadvantage: bool = False,
) -> dict[str, Any]:
    data = step.model_dump(mode="json") if hasattr(step, "model_dump") else dict(step)
    dc = data.get("dc")
    if not isinstance(dc, int) or isinstance(dc, bool) or not 1 <= dc <= 30:
        raise ActionEconomyError("invalid save DC")
    if advantage and disadvantage:
        raise ActionEconomyError("advantage and disadvantage cannot both apply")
    source = _source(character, npc_profile)
    ability = _ability_name(data["ability"])
    modifier = server_save_bonus(source, ability)
    mode = "advantage" if advantage else "disadvantage" if disadvantage else "normal"
    expr = "adv" if advantage else "dis" if disadvantage else "1d20"
    expr = f"{expr}+{modifier}" if modifier >= 0 else f"{expr}{modifier}"
    roll = evaluate(expr, rng)
    total = roll["meta"]["total"]
    return {
        "kind": "save",
        "ability": ability,
        "dc": dc,
        "modifier": modifier,
        "mode": mode,
        "roll": roll,
        "success": total > dc,
    }

mutants_x_resolve_save__mutmut['_mutmut_orig'] = x_resolve_save__mutmut_orig # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_1'] = x_resolve_save__mutmut_1 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_2'] = x_resolve_save__mutmut_2 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_3'] = x_resolve_save__mutmut_3 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_4'] = x_resolve_save__mutmut_4 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_5'] = x_resolve_save__mutmut_5 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_6'] = x_resolve_save__mutmut_6 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_7'] = x_resolve_save__mutmut_7 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_8'] = x_resolve_save__mutmut_8 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_9'] = x_resolve_save__mutmut_9 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_10'] = x_resolve_save__mutmut_10 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_11'] = x_resolve_save__mutmut_11 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_12'] = x_resolve_save__mutmut_12 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_13'] = x_resolve_save__mutmut_13 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_14'] = x_resolve_save__mutmut_14 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_15'] = x_resolve_save__mutmut_15 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_16'] = x_resolve_save__mutmut_16 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_17'] = x_resolve_save__mutmut_17 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_18'] = x_resolve_save__mutmut_18 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_19'] = x_resolve_save__mutmut_19 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_20'] = x_resolve_save__mutmut_20 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_21'] = x_resolve_save__mutmut_21 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_22'] = x_resolve_save__mutmut_22 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_23'] = x_resolve_save__mutmut_23 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_24'] = x_resolve_save__mutmut_24 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_25'] = x_resolve_save__mutmut_25 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_26'] = x_resolve_save__mutmut_26 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_27'] = x_resolve_save__mutmut_27 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_28'] = x_resolve_save__mutmut_28 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_29'] = x_resolve_save__mutmut_29 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_30'] = x_resolve_save__mutmut_30 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_31'] = x_resolve_save__mutmut_31 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_32'] = x_resolve_save__mutmut_32 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_33'] = x_resolve_save__mutmut_33 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_34'] = x_resolve_save__mutmut_34 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_35'] = x_resolve_save__mutmut_35 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_36'] = x_resolve_save__mutmut_36 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_37'] = x_resolve_save__mutmut_37 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_38'] = x_resolve_save__mutmut_38 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_39'] = x_resolve_save__mutmut_39 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_40'] = x_resolve_save__mutmut_40 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_41'] = x_resolve_save__mutmut_41 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_42'] = x_resolve_save__mutmut_42 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_43'] = x_resolve_save__mutmut_43 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_44'] = x_resolve_save__mutmut_44 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_45'] = x_resolve_save__mutmut_45 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_46'] = x_resolve_save__mutmut_46 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_47'] = x_resolve_save__mutmut_47 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_48'] = x_resolve_save__mutmut_48 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_49'] = x_resolve_save__mutmut_49 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_50'] = x_resolve_save__mutmut_50 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_51'] = x_resolve_save__mutmut_51 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_52'] = x_resolve_save__mutmut_52 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_53'] = x_resolve_save__mutmut_53 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_54'] = x_resolve_save__mutmut_54 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_55'] = x_resolve_save__mutmut_55 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_56'] = x_resolve_save__mutmut_56 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_57'] = x_resolve_save__mutmut_57 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_58'] = x_resolve_save__mutmut_58 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_59'] = x_resolve_save__mutmut_59 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_60'] = x_resolve_save__mutmut_60 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_61'] = x_resolve_save__mutmut_61 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_62'] = x_resolve_save__mutmut_62 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_63'] = x_resolve_save__mutmut_63 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_64'] = x_resolve_save__mutmut_64 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_65'] = x_resolve_save__mutmut_65 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_66'] = x_resolve_save__mutmut_66 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_67'] = x_resolve_save__mutmut_67 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_68'] = x_resolve_save__mutmut_68 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_69'] = x_resolve_save__mutmut_69 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_70'] = x_resolve_save__mutmut_70 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_71'] = x_resolve_save__mutmut_71 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_72'] = x_resolve_save__mutmut_72 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_73'] = x_resolve_save__mutmut_73 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_74'] = x_resolve_save__mutmut_74 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_75'] = x_resolve_save__mutmut_75 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_76'] = x_resolve_save__mutmut_76 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_77'] = x_resolve_save__mutmut_77 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_78'] = x_resolve_save__mutmut_78 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_79'] = x_resolve_save__mutmut_79 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_80'] = x_resolve_save__mutmut_80 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_81'] = x_resolve_save__mutmut_81 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_82'] = x_resolve_save__mutmut_82 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_83'] = x_resolve_save__mutmut_83 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_84'] = x_resolve_save__mutmut_84 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_85'] = x_resolve_save__mutmut_85 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_86'] = x_resolve_save__mutmut_86 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_87'] = x_resolve_save__mutmut_87 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_88'] = x_resolve_save__mutmut_88 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_89'] = x_resolve_save__mutmut_89 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_90'] = x_resolve_save__mutmut_90 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_91'] = x_resolve_save__mutmut_91 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_92'] = x_resolve_save__mutmut_92 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_93'] = x_resolve_save__mutmut_93 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_94'] = x_resolve_save__mutmut_94 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_95'] = x_resolve_save__mutmut_95 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_96'] = x_resolve_save__mutmut_96 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_97'] = x_resolve_save__mutmut_97 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_98'] = x_resolve_save__mutmut_98 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_99'] = x_resolve_save__mutmut_99 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_100'] = x_resolve_save__mutmut_100 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_101'] = x_resolve_save__mutmut_101 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_102'] = x_resolve_save__mutmut_102 # type: ignore # mutmut generated
mutants_x_resolve_save__mutmut['x_resolve_save__mutmut_103'] = x_resolve_save__mutmut_103 # type: ignore # mutmut generated
mutants_x__spell_known__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__spell_known__mutmut)
def _spell_known(spellcasting: Any, spell_id: str) -> bool:
    return any(spell.spell_slug == spell_id for spell in spellcasting.spells)


def x__spell_known__mutmut_orig(spellcasting: Any, spell_id: str) -> bool:
    return any(spell.spell_slug == spell_id for spell in spellcasting.spells)


def x__spell_known__mutmut_1(spellcasting: Any, spell_id: str) -> bool:
    return any(None)


def x__spell_known__mutmut_2(spellcasting: Any, spell_id: str) -> bool:
    return any(spell.spell_slug != spell_id for spell in spellcasting.spells)

mutants_x__spell_known__mutmut['_mutmut_orig'] = x__spell_known__mutmut_orig # type: ignore # mutmut generated
mutants_x__spell_known__mutmut['x__spell_known__mutmut_1'] = x__spell_known__mutmut_1 # type: ignore # mutmut generated
mutants_x__spell_known__mutmut['x__spell_known__mutmut_2'] = x__spell_known__mutmut_2 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_resolve_spell__mutmut)
def resolve_spell(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_orig(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_1(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = None
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_2(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(None, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_3(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, None)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_4(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_5(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, )
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_6(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = None
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_7(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(None)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_8(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = None
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_9(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_10(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(None, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_11(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, None):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_12(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_13(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, ):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_14(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError(None)
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_15(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("XXspell is not known or preparedXX")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_16(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("SPELL IS NOT KNOWN OR PREPARED")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_17(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = None
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_18(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if (level is None) and False else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_19(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if (level is None) or True else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_20(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 2 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_21(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is not None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_22(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 and resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_23(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level <= 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_24(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 1 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_25(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level >= 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_26(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 10:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_27(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError(None)
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_28(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("XXinvalid spell levelXX")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_29(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("INVALID SPELL LEVEL")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_30(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level != 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_31(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 1:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_32(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "XXkindXX": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_33(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "KIND": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_34(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "XXspellXX",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_35(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "SPELL",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_36(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "XXspell_idXX": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_37(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "SPELL_ID": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_38(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "XXslot_levelXX": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_39(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "SLOT_LEVEL": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_40(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 1,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_41(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "XXsuccessXX": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_42(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "SUCCESS": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_43(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": False,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_44(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "XXcharacterXX": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_45(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "CHARACTER": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_46(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if (character is not None) and False else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_47(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if (character is not None) or True else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_48(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(None) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_49(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_50(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "XXnpc_profileXX": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_51(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "NPC_PROFILE": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_52(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if (npc_profile is not None) and False else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_53(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if (npc_profile is not None) or True else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_54(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(None) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_55(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_56(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = None
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_57(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(None)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_58(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is not None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_59(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError(None)
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_60(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("XXmissing spell slotsXX")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_61(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("MISSING SPELL SLOTS")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_62(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining <= 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_63(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 2:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_64(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError(None)
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_65(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("XXinsufficient spell slotsXX")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_66(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("INSUFFICIENT SPELL SLOTS")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_67(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "XXkindXX": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_68(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "KIND": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_69(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "XXspellXX",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_70(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "SPELL",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_71(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "XXspell_idXX": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_72(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "SPELL_ID": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_73(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "XXslot_levelXX": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_74(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "SLOT_LEVEL": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_75(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "XXsuccessXX": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_76(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "SUCCESS": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_77(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": False,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_78(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "XXcharacterXX": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_79(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "CHARACTER": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_80(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if (character is not None) and False else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_81(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if (character is not None) or True else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_82(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_83(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "XXnpc_profileXX": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_84(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "NPC_PROFILE": source_copy if npc_profile is not None else None,
    }


def x_resolve_spell__mutmut_85(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if (npc_profile is not None) and False else None,
    }


def x_resolve_spell__mutmut_86(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if (npc_profile is not None) or True else None,
    }


def x_resolve_spell__mutmut_87(
    spell_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    level: int | None = None,
    rng: Any = None,
) -> dict[str, Any]:
    source = _source(character, npc_profile)
    source_copy = _copy(source)
    spellcasting = source_copy.spellcasting
    if not _spell_known(spellcasting, spell_id):
        raise ActionEconomyError("spell is not known or prepared")
    resolved_level = 1 if level is None else level
    if resolved_level < 0 or resolved_level > 9:
        raise ActionEconomyError("invalid spell level")
    if resolved_level == 0:
        return {
            "kind": "spell",
            "spell_id": spell_id,
            "slot_level": 0,
            "success": True,
            "character": _copy(character) if character is not None else None,
            "npc_profile": _copy(npc_profile) if npc_profile is not None else None,
        }

    pool = spellcasting.slots.get(resolved_level)
    if pool is None:
        raise ActionEconomyError("missing spell slots")
    if pool.remaining < 1:
        raise ActionEconomyError("insufficient spell slots")
    pool.expend()
    return {
        "kind": "spell",
        "spell_id": spell_id,
        "slot_level": resolved_level,
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is None else None,
    }

mutants_x_resolve_spell__mutmut['_mutmut_orig'] = x_resolve_spell__mutmut_orig # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_1'] = x_resolve_spell__mutmut_1 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_2'] = x_resolve_spell__mutmut_2 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_3'] = x_resolve_spell__mutmut_3 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_4'] = x_resolve_spell__mutmut_4 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_5'] = x_resolve_spell__mutmut_5 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_6'] = x_resolve_spell__mutmut_6 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_7'] = x_resolve_spell__mutmut_7 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_8'] = x_resolve_spell__mutmut_8 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_9'] = x_resolve_spell__mutmut_9 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_10'] = x_resolve_spell__mutmut_10 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_11'] = x_resolve_spell__mutmut_11 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_12'] = x_resolve_spell__mutmut_12 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_13'] = x_resolve_spell__mutmut_13 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_14'] = x_resolve_spell__mutmut_14 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_15'] = x_resolve_spell__mutmut_15 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_16'] = x_resolve_spell__mutmut_16 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_17'] = x_resolve_spell__mutmut_17 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_18'] = x_resolve_spell__mutmut_18 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_19'] = x_resolve_spell__mutmut_19 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_20'] = x_resolve_spell__mutmut_20 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_21'] = x_resolve_spell__mutmut_21 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_22'] = x_resolve_spell__mutmut_22 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_23'] = x_resolve_spell__mutmut_23 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_24'] = x_resolve_spell__mutmut_24 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_25'] = x_resolve_spell__mutmut_25 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_26'] = x_resolve_spell__mutmut_26 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_27'] = x_resolve_spell__mutmut_27 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_28'] = x_resolve_spell__mutmut_28 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_29'] = x_resolve_spell__mutmut_29 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_30'] = x_resolve_spell__mutmut_30 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_31'] = x_resolve_spell__mutmut_31 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_32'] = x_resolve_spell__mutmut_32 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_33'] = x_resolve_spell__mutmut_33 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_34'] = x_resolve_spell__mutmut_34 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_35'] = x_resolve_spell__mutmut_35 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_36'] = x_resolve_spell__mutmut_36 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_37'] = x_resolve_spell__mutmut_37 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_38'] = x_resolve_spell__mutmut_38 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_39'] = x_resolve_spell__mutmut_39 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_40'] = x_resolve_spell__mutmut_40 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_41'] = x_resolve_spell__mutmut_41 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_42'] = x_resolve_spell__mutmut_42 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_43'] = x_resolve_spell__mutmut_43 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_44'] = x_resolve_spell__mutmut_44 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_45'] = x_resolve_spell__mutmut_45 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_46'] = x_resolve_spell__mutmut_46 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_47'] = x_resolve_spell__mutmut_47 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_48'] = x_resolve_spell__mutmut_48 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_49'] = x_resolve_spell__mutmut_49 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_50'] = x_resolve_spell__mutmut_50 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_51'] = x_resolve_spell__mutmut_51 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_52'] = x_resolve_spell__mutmut_52 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_53'] = x_resolve_spell__mutmut_53 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_54'] = x_resolve_spell__mutmut_54 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_55'] = x_resolve_spell__mutmut_55 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_56'] = x_resolve_spell__mutmut_56 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_57'] = x_resolve_spell__mutmut_57 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_58'] = x_resolve_spell__mutmut_58 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_59'] = x_resolve_spell__mutmut_59 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_60'] = x_resolve_spell__mutmut_60 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_61'] = x_resolve_spell__mutmut_61 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_62'] = x_resolve_spell__mutmut_62 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_63'] = x_resolve_spell__mutmut_63 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_64'] = x_resolve_spell__mutmut_64 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_65'] = x_resolve_spell__mutmut_65 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_66'] = x_resolve_spell__mutmut_66 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_67'] = x_resolve_spell__mutmut_67 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_68'] = x_resolve_spell__mutmut_68 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_69'] = x_resolve_spell__mutmut_69 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_70'] = x_resolve_spell__mutmut_70 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_71'] = x_resolve_spell__mutmut_71 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_72'] = x_resolve_spell__mutmut_72 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_73'] = x_resolve_spell__mutmut_73 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_74'] = x_resolve_spell__mutmut_74 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_75'] = x_resolve_spell__mutmut_75 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_76'] = x_resolve_spell__mutmut_76 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_77'] = x_resolve_spell__mutmut_77 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_78'] = x_resolve_spell__mutmut_78 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_79'] = x_resolve_spell__mutmut_79 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_80'] = x_resolve_spell__mutmut_80 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_81'] = x_resolve_spell__mutmut_81 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_82'] = x_resolve_spell__mutmut_82 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_83'] = x_resolve_spell__mutmut_83 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_84'] = x_resolve_spell__mutmut_84 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_85'] = x_resolve_spell__mutmut_85 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_86'] = x_resolve_spell__mutmut_86 # type: ignore # mutmut generated
mutants_x_resolve_spell__mutmut['x_resolve_spell__mutmut_87'] = x_resolve_spell__mutmut_87 # type: ignore # mutmut generated
mutants_x__normalize_trigger__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__normalize_trigger__mutmut)
def _normalize_trigger(trigger: str) -> str:
    return trigger.strip().lower().replace("-", "_")


def x__normalize_trigger__mutmut_orig(trigger: str) -> str:
    return trigger.strip().lower().replace("-", "_")


def x__normalize_trigger__mutmut_1(trigger: str) -> str:
    return trigger.strip().lower().replace(None, "_")


def x__normalize_trigger__mutmut_2(trigger: str) -> str:
    return trigger.strip().lower().replace("-", None)


def x__normalize_trigger__mutmut_3(trigger: str) -> str:
    return trigger.strip().lower().replace("_")


def x__normalize_trigger__mutmut_4(trigger: str) -> str:
    return trigger.strip().lower().replace("-", )


def x__normalize_trigger__mutmut_5(trigger: str) -> str:
    return trigger.strip().upper().replace("-", "_")


def x__normalize_trigger__mutmut_6(trigger: str) -> str:
    return trigger.strip().lower().replace("XX-XX", "_")


def x__normalize_trigger__mutmut_7(trigger: str) -> str:
    return trigger.strip().lower().replace("-", "XX_XX")

mutants_x__normalize_trigger__mutmut['_mutmut_orig'] = x__normalize_trigger__mutmut_orig # type: ignore # mutmut generated
mutants_x__normalize_trigger__mutmut['x__normalize_trigger__mutmut_1'] = x__normalize_trigger__mutmut_1 # type: ignore # mutmut generated
mutants_x__normalize_trigger__mutmut['x__normalize_trigger__mutmut_2'] = x__normalize_trigger__mutmut_2 # type: ignore # mutmut generated
mutants_x__normalize_trigger__mutmut['x__normalize_trigger__mutmut_3'] = x__normalize_trigger__mutmut_3 # type: ignore # mutmut generated
mutants_x__normalize_trigger__mutmut['x__normalize_trigger__mutmut_4'] = x__normalize_trigger__mutmut_4 # type: ignore # mutmut generated
mutants_x__normalize_trigger__mutmut['x__normalize_trigger__mutmut_5'] = x__normalize_trigger__mutmut_5 # type: ignore # mutmut generated
mutants_x__normalize_trigger__mutmut['x__normalize_trigger__mutmut_6'] = x__normalize_trigger__mutmut_6 # type: ignore # mutmut generated
mutants_x__normalize_trigger__mutmut['x__normalize_trigger__mutmut_7'] = x__normalize_trigger__mutmut_7 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_resolve_resource__mutmut)
def resolve_resource(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_orig(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_1(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 2,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_2(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) and amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_3(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_4(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount <= 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_5(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 2:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_6(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError(None)
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_7(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("XXinvalid resource amountXX")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_8(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("INVALID RESOURCE AMOUNT")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_9(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = None
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_10(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(None, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_11(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, None)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_12(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_13(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, )
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_14(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = None

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_15(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(None)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_16(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id != "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_17(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "XXspell-slotXX":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_18(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "SPELL-SLOT":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_19(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            None, key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_20(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=None
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_21(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_22(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_23(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: None
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_24(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "XXkindXX": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_25(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "KIND": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_26(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "XXresourceXX",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_27(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "RESOURCE",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_28(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "XXresource_idXX": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_29(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "RESOURCE_ID": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_30(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "XXremainingXX": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_31(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "REMAINING": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_32(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "XXsuccessXX": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_33(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "SUCCESS": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_34(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": False,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_35(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "XXcharacterXX": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_36(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "CHARACTER": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_37(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if (character is not None) and False else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_38(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if (character is not None) or True else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_39(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_40(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "XXnpc_profileXX": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_41(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "NPC_PROFILE": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_42(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if (npc_profile is not None) and False else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_43(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if (npc_profile is not None) or True else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_44(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_45(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError(None)

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_46(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("XXinsufficient spell slotsXX")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_47(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("INSUFFICIENT SPELL SLOTS")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_48(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = None
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_49(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(None)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_50(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = None
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_51(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(None, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_52(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, None)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_53(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_54(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, )
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_55(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(None) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_56(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(None)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_57(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = None
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_58(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = None
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_59(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "XXkindXX": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_60(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "KIND": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_61(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "XXresourceXX",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_62(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "RESOURCE",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_63(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "XXresource_idXX": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_64(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "RESOURCE_ID": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_65(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "XXremainingXX": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_66(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "REMAINING": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_67(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(None),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_68(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "XXsuccessXX": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_69(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "SUCCESS": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_70(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": False,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_71(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "XXcharacterXX": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_72(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "CHARACTER": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_73(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if (character is not None) and False else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_74(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if (character is not None) or True else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_75(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is None else None,
        "npc_profile": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_76(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "XXnpc_profileXX": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_77(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "NPC_PROFILE": source_copy if npc_profile is not None else None,
    }


def x_resolve_resource__mutmut_78(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if (npc_profile is not None) and False else None,
    }


def x_resolve_resource__mutmut_79(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if (npc_profile is not None) or True else None,
    }


def x_resolve_resource__mutmut_80(
    resource_id: str,
    character: Character | None,
    npc_profile: NPCProfile | None,
    amount: int = 1,
) -> dict[str, Any]:
    if not isinstance(amount, int) or amount < 1:
        raise ActionEconomyError("invalid resource amount")
    source = _source(character, npc_profile)
    source_copy = _copy(source)

    if resource_id == "spell-slot":
        for pool in sorted(
            source_copy.spellcasting.slots.values(), key=lambda item: item.slot_level
        ):
            if pool.remaining:
                pool.expend()
                return {
                    "kind": "resource",
                    "resource_id": resource_id,
                    "remaining": pool.remaining,
                    "success": True,
                    "character": source_copy if character is not None else None,
                    "npc_profile": source_copy if npc_profile is not None else None,
                }
        raise ActionEconomyError("insufficient spell slots")

    current_resources = _resources(source_copy)
    try:
        resources = current_resources.spend(resource_id, amount)
    except ValueError as exc:
        raise ActionEconomyError(str(exc)) from exc
    if isinstance(source_copy, Character):
        source_copy.economy_profile.resources = resources
    else:
        source_copy.resources = resources
    return {
        "kind": "resource",
        "resource_id": resource_id,
        "remaining": resources.remaining(resource_id),
        "success": True,
        "character": source_copy if character is not None else None,
        "npc_profile": source_copy if npc_profile is None else None,
    }

mutants_x_resolve_resource__mutmut['_mutmut_orig'] = x_resolve_resource__mutmut_orig # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_1'] = x_resolve_resource__mutmut_1 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_2'] = x_resolve_resource__mutmut_2 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_3'] = x_resolve_resource__mutmut_3 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_4'] = x_resolve_resource__mutmut_4 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_5'] = x_resolve_resource__mutmut_5 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_6'] = x_resolve_resource__mutmut_6 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_7'] = x_resolve_resource__mutmut_7 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_8'] = x_resolve_resource__mutmut_8 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_9'] = x_resolve_resource__mutmut_9 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_10'] = x_resolve_resource__mutmut_10 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_11'] = x_resolve_resource__mutmut_11 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_12'] = x_resolve_resource__mutmut_12 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_13'] = x_resolve_resource__mutmut_13 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_14'] = x_resolve_resource__mutmut_14 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_15'] = x_resolve_resource__mutmut_15 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_16'] = x_resolve_resource__mutmut_16 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_17'] = x_resolve_resource__mutmut_17 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_18'] = x_resolve_resource__mutmut_18 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_19'] = x_resolve_resource__mutmut_19 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_20'] = x_resolve_resource__mutmut_20 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_21'] = x_resolve_resource__mutmut_21 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_22'] = x_resolve_resource__mutmut_22 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_23'] = x_resolve_resource__mutmut_23 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_24'] = x_resolve_resource__mutmut_24 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_25'] = x_resolve_resource__mutmut_25 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_26'] = x_resolve_resource__mutmut_26 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_27'] = x_resolve_resource__mutmut_27 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_28'] = x_resolve_resource__mutmut_28 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_29'] = x_resolve_resource__mutmut_29 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_30'] = x_resolve_resource__mutmut_30 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_31'] = x_resolve_resource__mutmut_31 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_32'] = x_resolve_resource__mutmut_32 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_33'] = x_resolve_resource__mutmut_33 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_34'] = x_resolve_resource__mutmut_34 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_35'] = x_resolve_resource__mutmut_35 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_36'] = x_resolve_resource__mutmut_36 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_37'] = x_resolve_resource__mutmut_37 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_38'] = x_resolve_resource__mutmut_38 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_39'] = x_resolve_resource__mutmut_39 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_40'] = x_resolve_resource__mutmut_40 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_41'] = x_resolve_resource__mutmut_41 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_42'] = x_resolve_resource__mutmut_42 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_43'] = x_resolve_resource__mutmut_43 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_44'] = x_resolve_resource__mutmut_44 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_45'] = x_resolve_resource__mutmut_45 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_46'] = x_resolve_resource__mutmut_46 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_47'] = x_resolve_resource__mutmut_47 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_48'] = x_resolve_resource__mutmut_48 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_49'] = x_resolve_resource__mutmut_49 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_50'] = x_resolve_resource__mutmut_50 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_51'] = x_resolve_resource__mutmut_51 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_52'] = x_resolve_resource__mutmut_52 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_53'] = x_resolve_resource__mutmut_53 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_54'] = x_resolve_resource__mutmut_54 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_55'] = x_resolve_resource__mutmut_55 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_56'] = x_resolve_resource__mutmut_56 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_57'] = x_resolve_resource__mutmut_57 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_58'] = x_resolve_resource__mutmut_58 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_59'] = x_resolve_resource__mutmut_59 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_60'] = x_resolve_resource__mutmut_60 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_61'] = x_resolve_resource__mutmut_61 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_62'] = x_resolve_resource__mutmut_62 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_63'] = x_resolve_resource__mutmut_63 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_64'] = x_resolve_resource__mutmut_64 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_65'] = x_resolve_resource__mutmut_65 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_66'] = x_resolve_resource__mutmut_66 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_67'] = x_resolve_resource__mutmut_67 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_68'] = x_resolve_resource__mutmut_68 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_69'] = x_resolve_resource__mutmut_69 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_70'] = x_resolve_resource__mutmut_70 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_71'] = x_resolve_resource__mutmut_71 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_72'] = x_resolve_resource__mutmut_72 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_73'] = x_resolve_resource__mutmut_73 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_74'] = x_resolve_resource__mutmut_74 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_75'] = x_resolve_resource__mutmut_75 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_76'] = x_resolve_resource__mutmut_76 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_77'] = x_resolve_resource__mutmut_77 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_78'] = x_resolve_resource__mutmut_78 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_79'] = x_resolve_resource__mutmut_79 # type: ignore # mutmut generated
mutants_x_resolve_resource__mutmut['x_resolve_resource__mutmut_80'] = x_resolve_resource__mutmut_80 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_recharge_resources__mutmut)
def recharge_resources(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_orig(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_1(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = None
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_2(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(None)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_3(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = None
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_4(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"XXturnXX", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_5(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"TURN", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_6(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "XXdawnXX", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_7(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "DAWN", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_8(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "XXshort_restXX", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_9(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "SHORT_REST", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_10(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "XXlong_restXX"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_11(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "LONG_REST"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_12(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_13(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError(None)

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_14(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("XXinvalid recharge triggerXX")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_15(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("INVALID RECHARGE TRIGGER")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_16(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = None
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_17(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(None, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_18(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, None)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_19(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_20(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, )
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_21(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = None
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_22(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if (character is not None) and False else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_23(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if (character is not None) or True else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_24(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "XXcharacterXX" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_25(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "CHARACTER" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_26(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_27(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "XXnpc_profileXX"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_28(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "NPC_PROFILE"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_29(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = None
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_30(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(None)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_31(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = None
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_32(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(None)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_33(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(None).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_34(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = None
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_35(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = None

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_36(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "XXkindXX": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_37(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "KIND": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_38(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "XXrechargeXX",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_39(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "RECHARGE",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_40(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "XXtriggerXX": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_41(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "TRIGGER": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_42(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "XXcharacterXX": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_43(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "CHARACTER": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_44(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if (source_name == "character") and False else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_45(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if (source_name == "character") or True else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_46(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name != "character" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_47(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "XXcharacterXX" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_48(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "CHARACTER" else None,
        "npc_profile": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_49(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "XXnpc_profileXX": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_50(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "NPC_PROFILE": copied if source_name == "npc_profile" else None,
    }


def x_recharge_resources__mutmut_51(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if (source_name == "npc_profile") and False else None,
    }


def x_recharge_resources__mutmut_52(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if (source_name == "npc_profile") or True else None,
    }


def x_recharge_resources__mutmut_53(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name != "npc_profile" else None,
    }


def x_recharge_resources__mutmut_54(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "XXnpc_profileXX" else None,
    }


def x_recharge_resources__mutmut_55(
    character: Character | None,
    npc_profile: NPCProfile | None,
    trigger: str,
) -> dict[str, Any]:
    trigger = _normalize_trigger(trigger)
    allowed = {"turn", "dawn", "short_rest", "long_rest"}
    if trigger not in allowed:
        raise ActionEconomyError("invalid recharge trigger")

    source = _source(character, npc_profile)
    source_name = "character" if character is not None else "npc_profile"
    copied = _copy(source)
    resources = _resources(copied).recharge(trigger)
    if isinstance(copied, Character):
        copied.economy_profile.resources = resources
    else:
        copied.resources = resources

    return {
        "kind": "recharge",
        "trigger": trigger,
        "character": copied if source_name == "character" else None,
        "npc_profile": copied if source_name == "NPC_PROFILE" else None,
    }

mutants_x_recharge_resources__mutmut['_mutmut_orig'] = x_recharge_resources__mutmut_orig # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_1'] = x_recharge_resources__mutmut_1 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_2'] = x_recharge_resources__mutmut_2 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_3'] = x_recharge_resources__mutmut_3 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_4'] = x_recharge_resources__mutmut_4 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_5'] = x_recharge_resources__mutmut_5 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_6'] = x_recharge_resources__mutmut_6 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_7'] = x_recharge_resources__mutmut_7 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_8'] = x_recharge_resources__mutmut_8 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_9'] = x_recharge_resources__mutmut_9 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_10'] = x_recharge_resources__mutmut_10 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_11'] = x_recharge_resources__mutmut_11 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_12'] = x_recharge_resources__mutmut_12 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_13'] = x_recharge_resources__mutmut_13 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_14'] = x_recharge_resources__mutmut_14 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_15'] = x_recharge_resources__mutmut_15 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_16'] = x_recharge_resources__mutmut_16 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_17'] = x_recharge_resources__mutmut_17 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_18'] = x_recharge_resources__mutmut_18 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_19'] = x_recharge_resources__mutmut_19 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_20'] = x_recharge_resources__mutmut_20 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_21'] = x_recharge_resources__mutmut_21 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_22'] = x_recharge_resources__mutmut_22 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_23'] = x_recharge_resources__mutmut_23 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_24'] = x_recharge_resources__mutmut_24 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_25'] = x_recharge_resources__mutmut_25 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_26'] = x_recharge_resources__mutmut_26 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_27'] = x_recharge_resources__mutmut_27 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_28'] = x_recharge_resources__mutmut_28 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_29'] = x_recharge_resources__mutmut_29 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_30'] = x_recharge_resources__mutmut_30 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_31'] = x_recharge_resources__mutmut_31 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_32'] = x_recharge_resources__mutmut_32 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_33'] = x_recharge_resources__mutmut_33 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_34'] = x_recharge_resources__mutmut_34 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_35'] = x_recharge_resources__mutmut_35 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_36'] = x_recharge_resources__mutmut_36 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_37'] = x_recharge_resources__mutmut_37 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_38'] = x_recharge_resources__mutmut_38 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_39'] = x_recharge_resources__mutmut_39 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_40'] = x_recharge_resources__mutmut_40 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_41'] = x_recharge_resources__mutmut_41 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_42'] = x_recharge_resources__mutmut_42 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_43'] = x_recharge_resources__mutmut_43 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_44'] = x_recharge_resources__mutmut_44 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_45'] = x_recharge_resources__mutmut_45 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_46'] = x_recharge_resources__mutmut_46 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_47'] = x_recharge_resources__mutmut_47 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_48'] = x_recharge_resources__mutmut_48 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_49'] = x_recharge_resources__mutmut_49 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_50'] = x_recharge_resources__mutmut_50 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_51'] = x_recharge_resources__mutmut_51 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_52'] = x_recharge_resources__mutmut_52 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_53'] = x_recharge_resources__mutmut_53 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_54'] = x_recharge_resources__mutmut_54 # type: ignore # mutmut generated
mutants_x_recharge_resources__mutmut['x_recharge_resources__mutmut_55'] = x_recharge_resources__mutmut_55 # type: ignore # mutmut generated


__all__ = [
    "resolve_check",
    "resolve_save",
    "resolve_spell",
    "resolve_resource",
    "resolve_participant_actor",
    "recharge_resources",
]
