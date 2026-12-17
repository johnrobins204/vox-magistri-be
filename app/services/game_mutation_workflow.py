from __future__ import annotations

from typing import Any

from app.intelligence.tools import ToolError
from app.models.character.character import Character
from app.schemas.mutations import DamageCommand
from app.services.game_mutation_service import GameMutationService, MutationError
from app.services.logger import get_logger
from app.type_defs import SessionStore

logger = get_logger(__name__)

ATTACK_DAMAGE_WORKFLOW = "attack-damage-commit"
ATTACK_DAMAGE_COMPENSATION = None
CALLER_SOURCE = "ToolService:/attack"

MAX_DAMAGE = 999
MAX_ID_LENGTH = 64

HTTP_BAD_REQUEST = 400
HTTP_NOT_FOUND = 404
HTTP_CONFLICT = 409


def _validate_attack_inputs(
    session_id: str,
    damage: int,
    target_id: str | None,
) -> str:
    if isinstance(damage, bool) or not isinstance(damage, int) or not 1 <= damage <= MAX_DAMAGE:
        raise ToolError("Damage must be a positive integer.")
    if not isinstance(session_id, str) or not session_id or len(session_id) > MAX_ID_LENGTH:
        raise ToolError("Session not found.")
    if not isinstance(target_id, str) or not target_id or len(target_id) > MAX_ID_LENGTH:
        raise ToolError("Target not found.")
    return target_id


def _find_participant(
    store: SessionStore,
    session_id: str,
    participants: list[dict[str, Any]],
    target_id: str,
) -> dict[str, Any]:
    target = next(
        (participant for participant in participants if participant.get("id") == target_id),
        None,
    )
    if target is not None:
        return target

    raw_character = store.get_character(session_id)
    character = Character.model_validate(raw_character) if raw_character is not None else None
    if character is not None and character.id == target_id:
        target = next(
            (
                participant
                for participant in participants
                if participant.get("character_link") is True
            ),
            None,
        )
    if target is None:
        raise ToolError("Target not found.")
    return target


def _translate_mutation_error(exc: MutationError) -> ToolError:
    if exc.status_code == HTTP_NOT_FOUND:
        detail = str(exc.detail).lower()
        return ToolError("Session not found." if "session" in detail else "Target not found.")
    if exc.status_code == HTTP_BAD_REQUEST:
        return ToolError("Encounter is not active.")
    if exc.status_code == HTTP_CONFLICT:
        return ToolError("Mutation could not be applied.")
    return ToolError("Mutation could not be committed.")


class GameMutationWorkflow:
    """Closed workflow adapter for approved virtual-DM mutation commands."""

    workflow_name = ATTACK_DAMAGE_WORKFLOW
    compensation = ATTACK_DAMAGE_COMPENSATION

    def __init__(
        self,
        mutation: GameMutationService,
        store: SessionStore,
    ):
        self.mutation = mutation
        self.store = store

    def execute(
        self,
        workflow_name: str,
        session_id: str,
        command: str,
        *,
        target_id: str | None = None,
        amount: int | None = None,
    ) -> dict[str, Any]:
        if workflow_name != ATTACK_DAMAGE_WORKFLOW:
            raise ToolError("Workflow is not approved.")
        if command != "combat.damage":
            raise ToolError("Mutation command is not approved.")
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ToolError("Damage must be a positive integer.")
        return self.execute_attack(session_id, amount, target_id)

    def execute_attack(
        self,
        session_id: str,
        damage: int,
        target_id: str | None,
    ) -> dict[str, Any]:
        validated_target_id = _validate_attack_inputs(session_id, damage, target_id)

        try:
            if self.store.get_session(session_id) is None:
                raise ToolError("Session not found.")

            encounter = self.store.get_encounter(session_id)
            if encounter is None:
                raise ToolError("Target not found.")
            if encounter.get("active") is not True:
                raise ToolError("Encounter is not active.")

            participants = encounter.get("participants") or []
            target = _find_participant(self.store, session_id, participants, validated_target_id)
            result = self.mutation.mutate(
                session_id,
                DamageCommand(amount=damage, participant_id=target["id"]),
                source=CALLER_SOURCE,
            )
            return {
                "character": result.get("character"),
                "encounter": result.get("encounter"),
                "audit_id": result["audit_id"],
            }
        except ToolError:
            raise
        except MutationError as exc:
            raise _translate_mutation_error(exc) from None
        except Exception:
            logger.exception("mutation.workflow.commit.failed")
            raise ToolError("Mutation could not be committed.") from None
