from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from pydantic import ValidationError

from app.models.base import DomainInvariantError
from app.models.character.character import Character
from app.models.character.progression import CharacterProgression
from app.models.encounter import EncounterState
from app.schemas.mutations import (
    AddConditionCommand,
    CharacterMutation,
    DamageCommand,
    HealCommand,
    LevelUpCommand,
    RemoveConditionCommand,
    TempHpCommand,
)
from app.services.character_mutations import (
    apply_add_condition,
    apply_damage,
    apply_heal,
    apply_level_up,
    apply_remove_condition,
    apply_temp_hp,
)
from app.services.encounter_transitions import apply_combat_outcome
from app.services.logger import get_logger
from app.type_defs import SessionStore

logger = get_logger(__name__)

HTTP_BAD_REQUEST = 400
HTTP_NOT_FOUND = 404
HTTP_CONFLICT = 409
HTTP_INTERNAL_SERVER_ERROR = 500

DEFAULT_AUDIT_LIMIT = 100
ALLOWED_AUDIT_SOURCES = frozenset({"rest", "ToolService:/attack"})


@dataclass(frozen=True)
class _LinkedParticipantMutationSpec:
    encounter: EncounterState
    participant: Any
    command: CharacterMutation
    source: str


class MutationError(ValueError):
    def __init__(self, status_code: int, detail: str):
        super().__init__(detail)
        self.status_code = status_code
        self.detail = detail


TypedMutator = (
    Callable[[Character, DamageCommand], Character]
    | Callable[[Character, HealCommand], Character]
    | Callable[[Character, TempHpCommand], Character]
    | Callable[[Character, AddConditionCommand], Character]
    | Callable[[Character, RemoveConditionCommand], Character]
    | Callable[
        [Character, CharacterProgression, LevelUpCommand], tuple[Character, CharacterProgression]
    ]
)

TYPE_REGISTRY: dict[type[CharacterMutation], TypedMutator] = {
    DamageCommand: apply_damage,
    HealCommand: apply_heal,
    TempHpCommand: apply_temp_hp,
    AddConditionCommand: apply_add_condition,
    RemoveConditionCommand: apply_remove_condition,
    LevelUpCommand: apply_level_up,
}

COMBAT_OUTCOME_COMMANDS = (
    DamageCommand,
    HealCommand,
    AddConditionCommand,
    RemoveConditionCommand,
)


def _sync_linked_participant(
    encounter: EncounterState,
    participant: Any,
    changed_character: Character,
) -> EncounterState:
    changed_participant = participant.model_copy(
        deep=True,
        update={
            "hp_current": changed_character.hit_points.current,
            "hp_max": changed_character.hit_points.maximum,
            "conditions": changed_character.conditions,
        },
    )
    updated_participants = [
        changed_participant if item.id == participant.id else item.model_copy(deep=True)
        for item in encounter.participants
    ]
    return EncounterState.model_validate(
        encounter.model_copy(deep=True, update={"participants": updated_participants}).model_dump(
            mode="json"
        )
    )


def _prepare_linked_participant_mutation(
    store: SessionStore,
    session_id: str,
    spec: _LinkedParticipantMutationSpec,
) -> dict[str, Any]:
    raw_character = store.get_character(session_id)
    if raw_character is None:
        raise MutationError(HTTP_CONFLICT, "Linked participant character is missing")
    character = Character.model_validate(raw_character)
    if (
        spec.participant.hp_current != character.hit_points.current
        or spec.participant.hp_max != character.hit_points.maximum
        or spec.participant.conditions != character.conditions
    ):
        raise MutationError(HTTP_CONFLICT, "Participant and linked character state are stale")
    if not isinstance(spec.command, COMBAT_OUTCOME_COMMANDS):
        raise MutationError(HTTP_CONFLICT, "Combat outcome is unsupported")
    handler = TYPE_REGISTRY.get(type(spec.command))
    if handler is None:
        raise MutationError(HTTP_CONFLICT, "Mutation target is unregistered")
    changed_character = handler(character, spec.command)
    changed_encounter = _sync_linked_participant(
        spec.encounter, spec.participant, changed_character
    )
    return {
        "character": changed_character.model_dump(mode="json"),
        "encounter": changed_encounter.model_dump(mode="json"),
        "audit": {
            "source": spec.source,
            "command": spec.command.kind,
            "target_type": "character",
            "target_id": character.id,
            "outcome": "success",
            "reason": f"{spec.command.kind} combat outcome applied to participant",
        },
    }

def _prepare_participant_mutation(
    store: SessionStore,
    session_id: str,
    participant_id: str,
    command: CharacterMutation,
    source: str,
) -> dict[str, Any]:
    raw_encounter = store.get_encounter(session_id)
    if raw_encounter is None:
        raise MutationError(HTTP_NOT_FOUND, "Encounter not found")
    encounter = EncounterState.model_validate(raw_encounter)
    if not encounter.active:
        raise MutationError(HTTP_BAD_REQUEST, "Encounter is not active")

    participant = next(
        (item for item in encounter.participants if item.id == participant_id),
        None,
    )
    if participant is None:
        raise MutationError(HTTP_NOT_FOUND, "Participant not found")

    if participant.character_link:
        return _prepare_linked_participant_mutation(
            store,
            session_id,
            _LinkedParticipantMutationSpec(encounter, participant, command, source),
        )

    if not isinstance(command, COMBAT_OUTCOME_COMMANDS):
        raise MutationError(HTTP_CONFLICT, "Combat outcome is unsupported")

    changed_encounter = apply_combat_outcome(encounter, participant_id, command)
    return {
        "character": None,
        "encounter": changed_encounter.model_dump(mode="json"),
        "audit": {
            "source": source,
            "command": command.kind,
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": f"{command.kind} combat outcome applied to participant",
        },
    }


def _prepare_character_mutation(
    store: SessionStore,
    session_id: str,
    command: CharacterMutation,
    source: str,
) -> dict[str, Any]:
    raw_character = store.get_character(session_id)
    if raw_character is None:
        raise MutationError(HTTP_NOT_FOUND, "Character not found")

    character = Character.model_validate(raw_character)
    target_id = character.id
    if not target_id:
        raise MutationError(HTTP_CONFLICT, "Character target is invalid")

    handler = TYPE_REGISTRY.get(type(command))
    if handler is None:
        raise MutationError(HTTP_CONFLICT, "Mutation target is unregistered")

    if isinstance(command, LevelUpCommand):
        changed_character, _changed_progression = handler(character, character.progression, command)
    else:
        changed_character = handler(character, command)

    if changed_character.id != target_id:
        raise MutationError(HTTP_CONFLICT, "Character target does not belong to this session")

    return {
        "character": changed_character.model_dump(mode="json"),
        "encounter": None,
        "audit": {
            "source": source,
            "command": command.kind,
            "target_type": "character",
            "target_id": target_id,
            "outcome": "success",
            "reason": f"{command.kind} mutation applied",
        },
    }


class GameMutationService:
    def __init__(self, store: SessionStore):
        self.store = store

    def mutate(
        self,
        session_id: str,
        command: CharacterMutation,
        *,
        source: str = "rest",
    ) -> dict[str, Any]:
        prepared = self.prepare(session_id, command, source=source)
        try:
            kwargs: dict[str, Any] = {"audit": prepared["audit"]}
            if prepared.get("character") is not None:
                kwargs["character"] = prepared["character"]
            if prepared.get("encounter") is not None:
                kwargs["encounter"] = prepared["encounter"]
            committed = self.store.commit_mutation(session_id, **kwargs)
            result: dict[str, Any] = {"audit_id": committed["audit"]["id"]}
            if committed["character"] is not None:
                result["character"] = committed["character"]
            if committed["encounter"] is not None:
                result["encounter"] = committed["encounter"]
            return result
        except MutationError:
            raise
        except KeyError as exc:
            raise MutationError(HTTP_NOT_FOUND, "Session not found") from exc
        except (DomainInvariantError, ValidationError, ValueError) as exc:
            raise MutationError(HTTP_CONFLICT, "Mutation could not be applied") from exc
        except OSError as exc:
            logger.exception("mutation.commit.failed")
            raise MutationError(HTTP_INTERNAL_SERVER_ERROR, "Mutation could not be committed") from exc

    def prepare(
        self,
        session_id: str,
        command: CharacterMutation,
        *,
        source: str = "rest",
    ) -> dict[str, Any]:
        """Revalidate and copy one typed mutation outcome without writing."""
        try:
            if source not in ALLOWED_AUDIT_SOURCES:
                raise MutationError(HTTP_CONFLICT, "Audit source is unregistered")
            if self.store.get_session(session_id) is None:
                raise MutationError(HTTP_NOT_FOUND, "Session not found")

            participant_id = (
                command.participant_id or command.target_id or command.target_participant_id
            )
            if participant_id is not None:
                return _prepare_participant_mutation(
                    self.store, session_id, participant_id, command, source
                )
            return _prepare_character_mutation(self.store, session_id, command, source)
        except MutationError:
            raise
        except KeyError as exc:
            raise MutationError(HTTP_NOT_FOUND, "Session not found") from exc
        except (DomainInvariantError, ValidationError, ValueError) as exc:
            raise MutationError(HTTP_CONFLICT, "Mutation could not be applied") from exc
        except OSError as exc:
            logger.exception("mutation.commit.failed")
            raise MutationError(HTTP_INTERNAL_SERVER_ERROR, "Mutation could not be committed") from exc

    def list_audit(
        self,
        session_id: str,
        limit: int = DEFAULT_AUDIT_LIMIT,
    ) -> list[dict[str, Any]]:
        try:
            if self.store.get_session(session_id) is None:
                raise MutationError(HTTP_NOT_FOUND, "Session not found")
            return self.store.list_mutation_audit(session_id, limit)
        except MutationError:
            raise
        except KeyError as exc:
            raise MutationError(HTTP_NOT_FOUND, "Session not found") from exc
        except ValueError as exc:
            raise MutationError(HTTP_CONFLICT, "Invalid mutation audit request") from exc
        except OSError as exc:
            logger.exception("mutation.audit.failed")
            raise MutationError(HTTP_INTERNAL_SERVER_ERROR, "Mutation audit could not be read") from exc


__all__ = [
    "GameMutationService",
    "MutationError",
    "TYPE_REGISTRY",
]
