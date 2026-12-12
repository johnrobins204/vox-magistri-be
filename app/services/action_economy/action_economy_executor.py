"""Pure typed execution of validated action-economy plans."""

from __future__ import annotations

import random
from collections.abc import Iterable, Sequence
from typing import Protocol

from pydantic import BaseModel, ConfigDict

from app.models.action_economy import NPCProfile, ParticipantEconomyState
from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.reference.action_economy import (
    ActionEconomyDefinition,
    ActionEconomyIndex,
    CompoundEffect,
    load_action_economy,
)
from app.schemas.action_economy import ActionEconomyPlan, BonusStep, CastStep, PlanStep
from app.services.action_economy.action_economy_effects import (
    apply_pending_effects,
    finalize_end_of_turn,
    has_action_id,
    is_cast_step,
    is_move_step,
    is_resource_step,
    replace_participant_profile,
    validate_pending_damage,
)
from app.services.action_economy.action_economy_resolutions import (
    resolve_check,
    resolve_participant_actor,
    resolve_resource,
    resolve_save,
    resolve_spell,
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
        try:
            actor = resolve_participant_actor(encounter, plan.actor_id, character)
        except ActionEconomyError as exc:
            kinds = {step.kind for step in plan.steps}
            if "linked participant character is missing" in str(exc):
                if "check" in kinds:
                    raise ActionEconomyError("missing check source") from exc
                if "save" in kinds:
                    raise ActionEconomyError("missing save source") from exc
            raise
        actor_is_character = actor.character is not None
        actor_npc = actor.npc_profile
        mechanic_character = character.model_copy(deep=True) if actor_is_character else None
        mechanic_npc = actor_npc.model_copy(deep=True) if actor_npc is not None else None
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
        output_character = character.model_copy(deep=True) if character is not None else None
        output_npc = actor_npc.model_copy(deep=True) if actor_npc is not None else None
        if simulate_resources:
            output_character = mechanic_character if actor_is_character else output_character
            output_npc = mechanic_npc if actor_npc is not None else output_npc
        if output_npc is not None:
            encounter = replace_participant_profile(encounter, plan.actor_id, output_npc)
        if finalize_end_turn and end_turn_indexes:
            encounter, output_character = finalize_end_of_turn(
                encounter,
                output_character,
                output_npc,
            )
            if output_npc is not None:
                participant = next(
                    (item for item in encounter.participants if item.id == plan.actor_id),
                    None,
                )
                if participant is not None:
                    output_npc = participant.npc_profile
        if pending_effects:
            for effect in pending_effects:
                validate_pending_damage(effect, encounter)
            encounter, output_character = apply_pending_effects(
                encounter,
                output_character,
                pending_effects,
            )
        return ActionEconomyPreview.model_construct(
            encounter=encounter,
            resolved_steps=tuple(resolved),
            plan=plan.model_dump(mode="json"),
            character=output_character,
            npc_profile=output_npc,
        )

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
        definition_id = self._definition_id(step, kind)
        try:
            definition = self.index.lookup(definition_id)
        except KeyError as exc:
            raise ActionEconomyError(f"unknown action-economy definition: {definition_id}") from exc
        if definition.edition != plan.ruleset:
            raise ActionEconomyError("definition ruleset does not match plan")
        if definition.category != kind and kind not in _CUSTOM_CATEGORY_KINDS:
            raise ActionEconomyError("step kind does not match server definition")

        state = get_actor_economy(encounter, plan.actor_id)
        if kind == "reaction":
            require_off_turn_reaction(encounter, plan.actor_id)
            spend_finite(state, "reaction")
        elif kind in _ACTIVE_STEP_KINDS:
            require_active_actor(encounter, plan.actor_id)
            self._spend_active_step(state, step, kind)

        targets = tuple(getattr(step, "target_ids", ()) or ())
        unknown_targets = sorted(set(targets) - participant_ids)
        if unknown_targets:
            raise ActionEconomyError(f"unknown target participant: {unknown_targets[0]}")

        resolution: dict[str, object] | None = None
        next_character = character
        next_npc = npc_profile
        if is_cast_step(step):
            spell_result = resolve_spell(step.spell_id, character, npc_profile)
            if simulate_resources:
                next_character = spell_result["character"] or character
                next_npc = spell_result["npc_profile"] or npc_profile
            if resolve:
                resolution = spell_result
        elif is_resource_step(step):
            resource_result = resolve_resource(
                step.resource_id,
                character,
                npc_profile,
                definition.resource_cost.amount,
            )
            if simulate_resources:
                next_character = resource_result["character"] or character
                next_npc = resource_result["npc_profile"] or npc_profile
            if resolve:
                resolution = resource_result
        elif resolve and kind == "check":
            if rng is None:
                raise ActionEconomyError("RNG is required for resolved dice steps")
            resolution = resolve_check(
                step,
                character,
                npc_profile,
                rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        elif resolve and kind == "save":
            if rng is None:
                raise ActionEconomyError("RNG is required for resolved dice steps")
            resolution = resolve_save(
                step,
                character,
                npc_profile,
                rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        elif not resolve and kind in {"check", "save"}:
            if advantage and disadvantage:
                raise ActionEconomyError("advantage and disadvantage cannot both apply")
            if character is None and npc_profile is None:
                label = "check" if kind == "check" else "save"
                raise ActionEconomyError(f"missing {label} source")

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
