"""Pure typed execution of validated action-economy plans."""

from __future__ import annotations

import random
from collections.abc import Iterable, Sequence
from typing import Protocol

from pydantic import BaseModel, ConfigDict

from app.models.action_economy import NPCProfile, ParticipantEconomyState, ResolvedActor
from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.reference.action_economy import (
    ActionEconomyDefinition,
    ActionEconomyIndex,
    CompoundEffect,
    load_action_economy,
)
from app.schemas.action_economy import (
    ActionEconomyPlan,
    BonusStep,
    CastStep,
    CheckStep,
    PlanStep,
    ResourceStep,
    SaveStep,
)
from app.services.action_economy.action_economy_effects import (
    apply_execution_effects,
    has_action_id,
    is_cast_step,
    is_move_step,
    is_resource_step,
)
from app.services.action_economy.action_economy_resolutions import (
    dispatch_step_resolution,
    resolve_participant_actor,
)
from app.services.action_economy.action_economy_transitions import (
    ActionEconomyError,
    get_actor_economy,
    require_active_actor,
    require_off_turn_reaction,
    spend_finite,
)

_ACTIVE_STEP_KINDS = frozenset(
    {"move", "action", "bonus", "check", "save", "cast", "resource", "end-turn"}
)
_CUSTOM_CATEGORY_KINDS = frozenset({"move", "check", "save", "cast", "resource"})


class PlanRng(Protocol):
    """The random-number collaborator used by dice resolution."""

    def randint(self, low: int, high: int) -> int: ...


class ResolvedEconomyStep(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    kind: str
    definition_id: str
    activation: dict[str, str]
    resource_cost: dict[str, object]
    resolver: str
    compound_effects: tuple[CompoundEffect, ...]
    target_ids: tuple[str, ...] = ()
    resolution: dict[str, object] | None = None


class ActionEconomyPreview(BaseModel):
    model_config = ConfigDict(extra="forbid", revalidate_instances="never")

    encounter: EncounterState
    resolved_steps: tuple[ResolvedEconomyStep, ...]
    plan: dict[str, object]
    character: Character | None = None
    npc_profile: NPCProfile | None = None


class ActionEconomyExecutor:
    """Execute a plan against copied typed domain state."""

    def __init__(
        self,
        index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
    ) -> None:
        if isinstance(index, ActionEconomyIndex):
            self.index = index
        elif index is None:
            self.index = ActionEconomyIndex(load_action_economy())
        else:
            self.index = ActionEconomyIndex(list(index))

    def execute(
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
        pending_effects: Sequence[dict[str, object]] | None = None,
        finalize_end_turn: bool = True,
        require_actor: bool = True,
    ) -> ActionEconomyPreview:
        """Copy and execute a plan, validating every static failure before RNG use."""
        if require_actor is not True:
            raise ActionEconomyError("actor resolution cannot be disabled")
        if not isinstance(plan, ActionEconomyPlan):
            raise ActionEconomyError("plan must be a validated action-economy plan")
        if not isinstance(encounter, EncounterState):
            raise ActionEconomyError("encounter must be a typed encounter state")
        if character is not None and not isinstance(character, Character):
            raise ActionEconomyError("character must be a typed character")
        if npc_profile is not None and not isinstance(npc_profile, NPCProfile):
            raise ActionEconomyError("npc profile must be a typed NPC profile")

        pending = [dict(effect) for effect in pending_effects or ()]
        copied_rng = rng
        if resolve and copied_rng is None:
            copied_rng = random.Random()

        # This pass performs every order, budget, definition, actor, resource,
        # end-turn and pending-effect check without consuming the real RNG.
        self._execute_once(
            plan=plan,
            encounter=encounter.model_copy(deep=True),
            character=character.model_copy(deep=True) if character is not None else None,
            npc_profile=npc_profile.model_copy(deep=True) if npc_profile is not None else None,
            rng=None,
            resolve=False,
            simulate_resources=True,
            advantage=advantage,
            disadvantage=disadvantage,
            pending_effects=pending,
            finalize_end_turn=finalize_end_turn,
        )
        return self._execute_once(
            plan=plan,
            encounter=encounter.model_copy(deep=True),
            character=character.model_copy(deep=True) if character is not None else None,
            npc_profile=npc_profile.model_copy(deep=True) if npc_profile is not None else None,
            rng=copied_rng,
            resolve=resolve,
            simulate_resources=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            pending_effects=pending,
            finalize_end_turn=finalize_end_turn,
        )

    def _execute_once(
        self,
        *,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        resolve: bool,
        simulate_resources: bool,
        advantage: bool,
        disadvantage: bool,
        pending_effects: list[dict[str, object]],
        finalize_end_turn: bool,
    ) -> ActionEconomyPreview:
        participant_ids, end_turn_indexes = self._validate_execution_context(plan, encounter)
        state = get_actor_economy(encounter, plan.actor_id)
        actor = self._resolve_execution_actor(plan, encounter, character)
        actor_is_character = actor.character is not None
        mechanic_character = character.model_copy(deep=True) if actor_is_character else None
        mechanic_npc = (
            actor.npc_profile.model_copy(deep=True) if actor.npc_profile is not None else None
        )
        resolved: list[ResolvedEconomyStep] = []
        for step in plan.steps:
            resolved_step, mechanic_character, mechanic_npc = self._execute_step(
                step=step,
                plan=plan,
                encounter=encounter,
                participant_ids=participant_ids,
                character=mechanic_character,
                npc_profile=mechanic_npc,
                rng=rng,
                resolve=resolve,
                simulate_resources=simulate_resources,
                advantage=advantage,
                disadvantage=disadvantage,
            )
            resolved.append(resolved_step)

        state.plan.total_steps = len(plan.steps)
        state.plan.completed_steps = len(plan.steps)
        output_character, output_npc = self._execution_outputs(
            character,
            actor.npc_profile,
            mechanic_character,
            mechanic_npc,
            actor_is_character=actor_is_character,
            simulate_resources=simulate_resources,
        )
        encounter, output_character, output_npc = apply_execution_effects(
            encounter,
            output_character,
            output_npc,
            actor_id=plan.actor_id,
            pending_effects=pending_effects,
            finalize=finalize_end_turn,
            end_turn_requested=bool(end_turn_indexes),
        )
        return ActionEconomyPreview.model_construct(
            encounter=encounter,
            resolved_steps=tuple(resolved),
            plan=plan.model_dump(mode="json"),
            character=output_character,
            npc_profile=output_npc,
        )

    @staticmethod
    def _validate_execution_context(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
    ) -> tuple[set[str], list[int]]:
        if encounter.ruleset != plan.ruleset:
            raise ActionEconomyError("plan ruleset does not match encounter ruleset")
        participant_ids = {participant.id for participant in encounter.participants}
        if plan.actor_id not in participant_ids:
            raise ActionEconomyError("unknown plan actor")
        end_turn_indexes = [
            index for index, step in enumerate(plan.steps) if step.kind == "end-turn"
        ]
        if end_turn_indexes and end_turn_indexes[0] != len(plan.steps) - 1:
            raise ActionEconomyError("end-turn must be the last step")

        state = get_actor_economy(encounter, plan.actor_id)
        if state.ruleset != plan.ruleset:
            raise ActionEconomyError("plan ruleset does not match actor ruleset")
        return participant_ids, end_turn_indexes

    @staticmethod
    def _resolve_execution_actor(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
    ) -> ResolvedActor:
        try:
            return resolve_participant_actor(encounter, plan.actor_id, character)
        except ActionEconomyError as exc:
            kinds = {step.kind for step in plan.steps}
            if "linked participant character is missing" in str(exc):
                if "check" in kinds:
                    raise ActionEconomyError("missing check source") from exc
                if "save" in kinds:
                    raise ActionEconomyError("missing save source") from exc
            raise

    @staticmethod
    def _execution_outputs(
        character: Character | None,
        actor_npc: NPCProfile | None,
        mechanic_character: Character | None,
        mechanic_npc: NPCProfile | None,
        *,
        actor_is_character: bool,
        simulate_resources: bool,
    ) -> tuple[Character | None, NPCProfile | None]:
        output_character = character.model_copy(deep=True) if character is not None else None
        output_npc = actor_npc.model_copy(deep=True) if actor_npc is not None else None
        if simulate_resources:
            output_character = mechanic_character if actor_is_character else output_character
            output_npc = mechanic_npc if actor_npc is not None else output_npc
        return output_character, output_npc

    def _execute_step(
        self,
        *,
        step: PlanStep,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        participant_ids: set[str],
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        resolve: bool,
        simulate_resources: bool,
        advantage: bool,
        disadvantage: bool,
    ) -> tuple[ResolvedEconomyStep, Character | None, NPCProfile | None]:
        kind = step.kind
        definition = self._validated_definition(step, plan)
        state = get_actor_economy(encounter, plan.actor_id)
        self._spend_for_step(encounter, plan.actor_id, state, step, kind)
        targets = self._validated_targets(step, participant_ids)

        resolution: dict[str, object] | None = None
        next_character = character
        next_npc = npc_profile
        if isinstance(step, CheckStep | SaveStep | CastStep | ResourceStep):
            resolution, next_character, next_npc = dispatch_step_resolution(
                step,
                character,
                npc_profile,
                rng=rng,
                resolve=resolve,
                simulate_resources=simulate_resources,
                advantage=advantage,
                disadvantage=disadvantage,
                resource_amount=definition.resource_cost.amount,
            )

        effects = tuple(
            sorted(
                (effect.model_copy(deep=True) for effect in definition.compound_effects),
                key=lambda effect: effect.order,
            )
        )
        return (
            ResolvedEconomyStep(
                kind=kind,
                definition_id=definition.id,
                activation={
                    "kind": definition.activation.kind,
                    "name": definition.activation.name,
                },
                resource_cost={
                    "kind": definition.resource_cost.kind,
                    "amount": definition.resource_cost.amount,
                },
                resolver=definition.resolver,
                compound_effects=effects,
                target_ids=targets,
                resolution=resolution,
            ),
            next_character,
            next_npc,
        )

    def _validated_definition(
        self,
        step: PlanStep,
        plan: ActionEconomyPlan,
    ) -> ActionEconomyDefinition:
        kind = step.kind
        definition_id = self._definition_id(step, kind)
        try:
            definition = self.index.lookup(definition_id)
        except KeyError as exc:
            raise ActionEconomyError(f"unknown action-economy definition: {definition_id}") from exc
        if definition.edition != plan.ruleset:
            raise ActionEconomyError("definition ruleset does not match plan")
        if definition.category != kind and kind not in _CUSTOM_CATEGORY_KINDS:
            raise ActionEconomyError("step kind does not match server definition")
        return definition

    @classmethod
    def _spend_for_step(
        cls,
        encounter: EncounterState,
        actor_id: str,
        state: ParticipantEconomyState,
        step: PlanStep,
        kind: str,
    ) -> None:
        if kind == "reaction":
            require_off_turn_reaction(encounter, actor_id)
            spend_finite(state, "reaction")
        elif kind in _ACTIVE_STEP_KINDS:
            require_active_actor(encounter, actor_id)
            cls._spend_active_step(state, step, kind)

    @staticmethod
    def _validated_targets(
        step: PlanStep,
        participant_ids: set[str],
    ) -> tuple[str, ...]:
        targets = tuple(getattr(step, "target_ids", ()) or ())
        unknown_targets = sorted(set(targets) - participant_ids)
        if unknown_targets:
            raise ActionEconomyError(f"unknown target participant: {unknown_targets[0]}")
        return targets

    @staticmethod
    def _definition_id(step: PlanStep, kind: str) -> str:
        if has_action_id(step):
            return step.action_id
        if is_cast_step(step):
            return step.spell_id
        if is_resource_step(step):
            return step.resource_id
        return kind

    @staticmethod
    def _spend_active_step(state: ParticipantEconomyState, step: PlanStep, kind: str) -> None:
        if kind == "move" and is_move_step(step):
            if state.movement.walk_remaining < step.distance_feet:
                raise ActionEconomyError("movement budget exceeded")
            state.movement.walk_remaining -= step.distance_feet
        elif kind == "action":
            if isinstance(step, BonusStep):
                raise ActionEconomyError("invalid action step")
            spend_finite(state, "action")
        elif kind == "bonus":
            spend_finite(state, "bonus")
        elif kind == "cast" and not isinstance(step, CastStep):
            raise ActionEconomyError("invalid cast step")


def execute_plan(
    plan: ActionEconomyPlan,
    encounter: EncounterState,
    *,
    index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
    character: Character | None = None,
    npc_profile: NPCProfile | None = None,
    rng: PlanRng | None = None,
    resolve: bool = True,
    advantage: bool = False,
    disadvantage: bool = False,
    pending_effects: Sequence[dict[str, object]] | None = None,
    finalize_end_turn: bool = True,
    require_actor: bool = True,
) -> ActionEconomyPreview:
    """Execute a typed plan directly without constructing a service or store."""
    return ActionEconomyExecutor(index).execute(
        plan,
        encounter,
        character=character,
        npc_profile=npc_profile,
        rng=rng,
        resolve=resolve,
        advantage=advantage,
        disadvantage=disadvantage,
        pending_effects=pending_effects,
        finalize_end_turn=finalize_end_turn,
        require_actor=require_actor,
    )


__all__ = [
    "ActionEconomyExecutor",
    "ActionEconomyPreview",
    "PlanRng",
    "ResolvedEconomyStep",
    "execute_plan",
]
