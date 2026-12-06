from __future__ import annotations

from collections.abc import Callable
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

MUTATOR_REGISTRY: dict[str, TypedMutator] = {
    "damage": apply_damage,
    "heal": apply_heal,
    "temp_hp": apply_temp_hp,
    "condition_add": apply_add_condition,
    "condition_remove": apply_remove_condition,
    "level_up": apply_level_up,
}

TYPE_REGISTRY: dict[type[CharacterMutation], TypedMutator] = {
    DamageCommand: apply_damage,
    HealCommand: apply_heal,
    TempHpCommand: apply_temp_hp,
    AddConditionCommand: apply_add_condition,
    RemoveConditionCommand: apply_remove_condition,
    LevelUpCommand: apply_level_up,
}

TYPED_MUTATOR_REGISTRY = TYPE_REGISTRY
CHARACTER_MUTATOR_REGISTRY = TYPE_REGISTRY
REGISTRY = MUTATOR_REGISTRY


class GameMutationService:
    def __init__(
        self, store: SessionStore | None = None, *, session_store: SessionStore | None = None
    ):
        self.store = store if store is not None else session_store
        if self.store is None:
            raise ValueError("Mutation store is required")

    def mutate(
        self,
        session_id: str,
        command: CharacterMutation,
        *,
        source: str = "rest",
    ) -> dict[str, Any]:
        prepared = self.prepare(session_id, command, source=source)
        try:
            character_value = prepared.get("character")
            encounter_value = prepared.get("encounter")
            audit_value = prepared["audit"]
            kwargs: dict[str, Any] = {"audit": audit_value}
            if character_value is not None:
                kwargs["character"] = character_value
            if encounter_value is not None:
                kwargs["encounter"] = encounter_value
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
            raise MutationError(404, "Session not found") from exc
        except (DomainInvariantError, ValidationError, ValueError) as exc:
            raise MutationError(409, "Mutation could not be applied") from exc
        except Exception as exc:
            logger.exception("mutation.commit.failed")
            raise MutationError(500, "Mutation could not be committed") from exc

    def prepare(
        self,
        session_id: str,
        command: CharacterMutation,
        *,
        source: str = "rest",
    ) -> dict[str, Any]:
        """Revalidate and copy one typed mutation outcome without writing."""
        try:
            if source not in {"rest", "ToolService:/attack"}:
                raise MutationError(409, "Audit source is unregistered")
            if self.store.get_session(session_id) is None:
                raise MutationError(404, "Session not found")

            participant_id = next(
                (
                    getattr(command, field)
                    for field in ("participant_id", "target_id", "target_participant_id")
                    if getattr(command, field, None) is not None
                ),
                None,
            )
            if participant_id is not None:
                raw_encounter = self.store.get_encounter(session_id)
                if raw_encounter is None:
                    raise MutationError(404, "Encounter not found")
                encounter = EncounterState.model_validate(raw_encounter)
                if not encounter.active:
                    raise MutationError(400, "Encounter is not active")
                participant = next(
                    (item for item in encounter.participants if item.id == participant_id),
                    None,
                )
                if participant is None:
                    raise MutationError(404, "Participant not found")

                if participant.character_link:
                    raw_character = self.store.get_character(session_id)
                    if raw_character is None:
                        raise MutationError(409, "Linked participant character is missing")
                    character = Character.model_validate(raw_character)
                    if (
                        participant.hp_current != character.hp_current
                        or participant.hp_max != character.hp_max
                        or participant.conditions != character.conditions
                    ):
                        raise MutationError(
                            409,
                            "Participant and linked character state are stale",
                        )

                    if isinstance(
                        command,
                        DamageCommand | HealCommand | AddConditionCommand | RemoveConditionCommand,
                    ):
                        handler = TYPE_REGISTRY.get(type(command))
                        if handler is None:
                            raise MutationError(409, "Mutation target is unregistered")
                        changed_character = handler(character, command)
                    else:
                        raise MutationError(409, "Combat outcome is unsupported")

                    changed_character = Character.model_validate(
                        changed_character.model_dump(mode="json")
                    )
                    changed_encounter = encounter.model_copy(deep=True)
                    changed_participant = participant.model_copy(
                        deep=True,
                        update={
                            "hp_current": changed_character.hp_current,
                            "hp_max": changed_character.hp_max,
                            "conditions": changed_character.conditions,
                        },
                    )
                    changed_encounter = EncounterState.model_validate(
                        changed_encounter.model_copy(
                            update={
                                "participants": [
                                    (
                                        changed_participant
                                        if item.id == participant_id
                                        else item.model_copy(deep=True)
                                    )
                                    for item in encounter.participants
                                ]
                            }
                        ).model_dump(mode="json")
                    )
                    audit = {
                        "source": source,
                        "command": command.kind,
                        "target_type": "character",
                        "target_id": character.id,
                        "outcome": "success",
                        "reason": f"{command.kind} combat outcome applied to participant",
                    }
                    return {
                        "character": changed_character.model_dump(mode="json"),
                        "encounter": changed_encounter.model_dump(mode="json"),
                        "audit": audit,
                    }

                if isinstance(
                    command,
                    DamageCommand | HealCommand | AddConditionCommand | RemoveConditionCommand,
                ):
                    changed_encounter = apply_combat_outcome(
                        encounter,
                        participant_id,
                        command,
                    )
                else:
                    raise MutationError(409, "Combat outcome is unsupported")
                audit = {
                    "source": source,
                    "command": command.kind,
                    "target_type": "encounter",
                    "target_id": encounter.id,
                    "outcome": "success",
                    "reason": f"{command.kind} combat outcome applied to participant",
                }
                return {
                    "character": None,
                    "encounter": changed_encounter.model_dump(mode="json"),
                    "audit": audit,
                }

            raw_character = self.store.get_character(session_id)
            if raw_character is None:
                raise MutationError(404, "Character not found")

            character = Character.model_validate(raw_character)
            target_id = character.id
            if not target_id:
                raise MutationError(409, "Character target is invalid")

            typed_handler = TYPE_REGISTRY.get(type(command))
            handler = MUTATOR_REGISTRY.get(command.kind)
            if typed_handler is None or handler is None:
                raise MutationError(409, "Mutation target is unregistered")

            if isinstance(command, LevelUpCommand):
                progression = CharacterProgression.model_validate(
                    {
                        "classes": (
                            [
                                {
                                    "class_slug": character.char_class,
                                    "level": character.level,
                                }
                            ]
                            if character.char_class
                            else []
                        )
                    }
                )
                changed_character, _changed_progression = handler(character, progression, command)
            else:
                changed_character = handler(character, command)

            changed_character = Character.model_validate(changed_character.model_dump(mode="json"))
            if changed_character.id != target_id:
                raise MutationError(409, "Character target does not belong to this session")

            audit = {
                "source": source,
                "command": command.kind,
                "target_type": "character",
                "target_id": target_id,
                "outcome": "success",
                "reason": f"{command.kind} mutation applied",
            }
            return {
                "character": changed_character.model_dump(mode="json"),
                "encounter": None,
                "audit": audit,
            }
        except MutationError:
            raise
        except KeyError as exc:
            raise MutationError(404, "Session not found") from exc
        except (DomainInvariantError, ValidationError, ValueError) as exc:
            raise MutationError(409, "Mutation could not be applied") from exc
        except Exception as exc:
            logger.exception("mutation.commit.failed")
            raise MutationError(500, "Mutation could not be committed") from exc

    def apply(self, session_id: str, command: CharacterMutation) -> dict[str, Any]:
        return self.mutate(session_id, command)

    execute = mutate
    apply_mutation = mutate
    execute_mutation = mutate
    mutate_character = mutate

    def list_audit(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        try:
            if self.store.get_session(session_id) is None:
                raise MutationError(404, "Session not found")
            return self.store.list_mutation_audit(session_id, limit)
        except MutationError:
            raise
        except KeyError as exc:
            raise MutationError(404, "Session not found") from exc
        except ValueError as exc:
            raise MutationError(409, "Invalid mutation audit request") from exc
        except Exception as exc:
            logger.exception("mutation.audit.failed")
            raise MutationError(500, "Mutation audit could not be read") from exc

    list_mutation_audit = list_audit


__all__ = [
    "GameMutationService",
    "MutationError",
    "MUTATOR_REGISTRY",
    "TYPE_REGISTRY",
    "TYPED_MUTATOR_REGISTRY",
    "CHARACTER_MUTATOR_REGISTRY",
    "REGISTRY",
]
