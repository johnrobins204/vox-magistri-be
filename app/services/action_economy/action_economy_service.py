"""Session orchestration around pure action-economy plan execution."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any, overload

from app.models.action_economy import NPCProfile
from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.reference.action_economy import (
    ActionEconomyDefinition,
    ActionEconomyIndex,
    load_action_economy,
)
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_effects import (
    resolve_actor_walk_speed,
    validate_pending_damage,
)
from app.services.action_economy.action_economy_executor import (
    ActionEconomyPreview,
    PlanRng,
    ResolvedEconomyStep,
    execute_plan,
)
from app.services.action_economy.action_economy_resolutions import resolve_participant_actor
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.type_defs import SessionStore

_ALLOWED_COMMIT_SOURCES = frozenset({"rest", "ToolService:/attack", "server"})


@dataclass(frozen=True)
class _PlanPrepRequest:
    character: Character | None = None
    npc_profile: NPCProfile | None = None
    rng: PlanRng | None = None
    advantage: bool = False
    disadvantage: bool = False


class ActionEconomyService:
    def __init__(
        self,
        index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
        *,
        store: SessionStore | None = None,
    ) -> None:
        if isinstance(index, ActionEconomyIndex):
            self.index = index
        elif index is None:
            self.index = ActionEconomyIndex(load_action_economy())
        else:
            self.index = ActionEconomyIndex(list(index))
        self.store = store

    @overload
    def prepare_plan(  # noqa: PLR0913
        self,
        session_id_or_plan: str,
        plan_or_encounter: ActionEconomyPlan,
        *,
        rng: PlanRng | None = None,
        advantage: bool = False,
        disadvantage: bool = False,
    ) -> ActionEconomyPreview: ...

    @overload
    def prepare_plan(
        self,
        session_id_or_plan: ActionEconomyPlan,
        plan_or_encounter: EncounterState,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng | None = None,
        advantage: bool = False,
        disadvantage: bool = False,
    ) -> ActionEconomyPreview: ...

    def prepare_plan(  # noqa: PLR0913
        self,
        session_id_or_plan: str | ActionEconomyPlan,
        plan_or_encounter: ActionEconomyPlan | EncounterState | None = None,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng | None = None,
        advantage: bool = False,
        disadvantage: bool = False,
    ) -> ActionEconomyPreview:
        """Prepare copied session or in-memory state without resolving dice or writing."""
        if isinstance(session_id_or_plan, str):
            if not isinstance(plan_or_encounter, ActionEconomyPlan):
                raise ActionEconomyError("plan must be a validated action-economy plan")
            return self._prepare_session_plan(
                session_id_or_plan,
                plan_or_encounter,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        if isinstance(session_id_or_plan, ActionEconomyPlan):
            if not isinstance(plan_or_encounter, EncounterState):
                raise ActionEconomyError("encounter must be a typed encounter state")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                _PlanPrepRequest(
                    character=character,
                    npc_profile=npc_profile,
                    rng=rng,
                    advantage=advantage,
                    disadvantage=disadvantage,
                ),
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def _prepare_session_plan(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        if self.store is None:
            raise ActionEconomyError("action-economy mutation store is required")
        if self.store.get_session(session_id) is None:
            raise ActionEconomyError("Session not found")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prep = _PlanPrepRequest(
            character=actor.character,
            npc_profile=actor.npc_profile,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        prepared_encounter, validated = self._preview_prepared_plan(plan, encounter, prep)
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def _prepare_memory_plan(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        prep: _PlanPrepRequest,
    ) -> ActionEconomyPreview:
        prepared_encounter, validated = self._preview_prepared_plan(plan, encounter, prep)
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, prep.character)
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": prep.character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def _preview_prepared_plan(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        prep: _PlanPrepRequest,
    ) -> tuple[EncounterState, ActionEconomyPreview]:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            prep.character,
            prep.npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, prep.character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=prep.rng,
            advantage=prep.advantage,
            disadvantage=prep.disadvantage,
        )
        return prepared_encounter, validated

    @staticmethod
    def _initialize_walk_budget(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    def preview(  # noqa: PLR0913
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng | None = None,
        resolve: bool = True,
        advantage: bool = False,
        disadvantage: bool = False,
    ) -> ActionEconomyPreview:
        """Execute a plan using explicit typed actor inputs."""
        return execute_plan(
            plan,
            encounter,
            index=self.index,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def prepare_commit(  # noqa: PLR0913
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng,
        pending_effects: list[dict[str, Any]] | None = None,
    ) -> ActionEconomyPreview:
        """Resolve a complete plan on copied state without store access."""
        return execute_plan(
            plan,
            encounter,
            index=self.index,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def commit_step(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        source: str = "rest",
        rng: Any = None,
        pending_effect: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Prepare, resolve and atomically persist one audited economy plan."""
        if source not in _ALLOWED_COMMIT_SOURCES:
            raise ActionEconomyError("Audit source is unregistered")
        prepared = self.prepare_plan(session_id, plan)
        if not prepared.encounter.active:
            raise ActionEconomyError("Encounter is not active")

        pending_effects = [pending_effect] if pending_effect is not None else []
        changed = self.prepare_commit(
            plan,
            prepared.encounter,
            character=prepared.character,
            npc_profile=prepared.npc_profile,
            rng=rng,
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if (
            original_character is not None
            and changed_character is not None
            and original_character.model_dump(mode="json")
            == changed_character.model_dump(mode="json")
        ):
            character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    @staticmethod
    def _commit_audit(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "command": "action-economy",
                "target_type": "encounter",
                "target_id": encounter.id,
                "outcome": "success",
                "reason": f"action-economy step plan for actor {actor_id}",
            }
        command = validate_pending_damage(pending_effect, encounter)
        return {
            "source": source,
            "command": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    def _persist_commit(
        self,
        session_id: str,
        encounter: EncounterState,
        character: Character | None,
        audit: dict[str, Any],
    ) -> dict[str, Any]:
        if self.store is None:
            raise ActionEconomyError("action-economy mutation store is required")
        try:
            if character is None:
                return self.store.commit_mutation(
                    session_id,
                    encounter=encounter.model_dump(mode="json"),
                    audit=audit,
                )
            return self.store.commit_mutation(
                session_id,
                character=character.model_dump(mode="json"),
                encounter=encounter.model_dump(mode="json"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc


__all__ = [
    "ActionEconomyPreview",
    "ActionEconomyService",
    "ResolvedEconomyStep",
]
