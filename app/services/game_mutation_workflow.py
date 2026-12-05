from __future__ import annotations

from typing import Any

from app.intelligence.tools import ToolError
from app.schemas.mutations import DamageCommand
from app.services.game_mutation_service import GameMutationService, MutationError
from app.services.logger import get_logger
from app.type_defs import SessionStore

logger = get_logger(__name__)

ATTACK_DAMAGE_WORKFLOW = "attack-damage-commit"
ATTACK_DAMAGE_COMPENSATION = None
CALLER_SOURCE = "ToolService:/attack"


class GameMutationWorkflow:
    """Closed workflow adapter for approved virtual-DM mutation commands."""

    workflow_name = ATTACK_DAMAGE_WORKFLOW
    compensation = ATTACK_DAMAGE_COMPENSATION

    def __init__(
        self,
        mutation: GameMutationService,
        store: SessionStore | None = None,
        *,
        session_store: SessionStore | None = None,
    ):
        self.mutation = mutation
        self.store = store if store is not None else session_store
        if self.store is None:
            raise ValueError("Workflow store is required")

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

    execute_workflow = execute

    def execute_attack(
        self,
        session_id: str,
        damage: int,
        target_id: str | None,
    ) -> dict[str, Any]:
        if isinstance(damage, bool) or not isinstance(damage, int) or not 1 <= damage <= 999:
            raise ToolError("Damage must be a positive integer.")
        if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
            raise ToolError("Session not found.")
        if not isinstance(target_id, str) or not target_id or len(target_id) > 64:
            raise ToolError("Target not found.")

        try:
            if self.store.get_session(session_id) is None:
                raise ToolError("Session not found.")

            encounter = self.store.get_encounter(session_id)
            if encounter is None:
                raise ToolError("Target not found.")
            if encounter.get("active") is not True:
                raise ToolError("Encounter is not active.")

            participants = encounter.get("participants") or []
            target = next(
                (participant for participant in participants if participant.get("id") == target_id),
                None,
            )
            if target is None:
                character = self.store.get_character(session_id)
                character_id = character.get("id") if isinstance(character, dict) else None
                if character_id == target_id:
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

            participant_id = target["id"]
            result = self.mutation.mutate(
                session_id,
                DamageCommand(amount=damage, participant_id=participant_id),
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
            if exc.status_code == 404:
                detail = str(exc.detail).lower()
                if "session" in detail:
                    raise ToolError("Session not found.") from None
                raise ToolError("Target not found.") from None
            if exc.status_code == 400:
                raise ToolError("Encounter is not active.") from None
            if exc.status_code == 409:
                raise ToolError("Mutation could not be applied.") from None
            raise ToolError("Mutation could not be committed.") from None
        except Exception:
            logger.exception("mutation.workflow.commit.failed")
            raise ToolError("Mutation could not be committed.") from None
