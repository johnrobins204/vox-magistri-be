"""Pure server-owned action-economy plan preflight and preview."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from pydantic import BaseModel, ConfigDict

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
)
from app.services.action_economy_resolutions import (
    resolve_check,
    resolve_resource,
    resolve_save,
    resolve_spell,
)
from app.services.action_economy_transitions import (
    ActionEconomyError,
    _copy_model_or_value,
    get_actor_economy,
    require_active_actor,
    require_off_turn_reaction,
    spend_finite,
)


class ResolvedEconomyStep(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    kind: str
    definition_id: str
    activation: dict[str, str]
    resource_cost: dict[str, Any]
    resolver: str
    compound_effects: tuple[CompoundEffect, ...]
    target_ids: tuple[str, ...] = ()
    resolution: dict[str, Any] | None = None


class ActionEconomyPreview(BaseModel):
    model_config = ConfigDict(extra="forbid")

    encounter: Any
    resolved_steps: tuple[ResolvedEconomyStep, ...]
    plan: dict[str, Any]
    character: Any = None
    npc_profile: Any = None


class ActionEconomyService:
    def __init__(
        self,
        index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
        definitions: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
        *,
        store: Any = None,
        session_store: Any = None,
    ) -> None:
        if index is None:
            index = definitions
        if isinstance(index, ActionEconomyIndex):
            self.index = index
        elif index is None:
            self.index = ActionEconomyIndex(load_action_economy())
        else:
            self.index = ActionEconomyIndex(list(index))
        self.store = store if store is not None else session_store

    def prepare_plan(
        self,
        session_id_or_plan: str | ActionEconomyPlan,
        plan_or_encounter: ActionEconomyPlan | Any | None = None,
        **kwargs: Any,
    ) -> ActionEconomyPreview:
        """Copy and preflight a whole plan without RNG, tools, or writes.

        The two supported call shapes are ``prepare_plan(plan, encounter)`` for
        pure callers and ``prepare_plan(session_id, plan)`` for commit
        preparation.
        """
        if isinstance(session_id_or_plan, ActionEconomyPlan):
            plan = session_id_or_plan
            encounter = plan_or_encounter
            character = kwargs.get("character")
            npc_profile = kwargs.get("npc_profile")
        elif isinstance(plan_or_encounter, ActionEconomyPlan):
            session_id = session_id_or_plan
            plan = plan_or_encounter
            if self.store is None:
                raise ActionEconomyError("action-economy mutation store is required")
            raw_encounter = self.store.get_encounter(session_id)
            if raw_encounter is None:
                raise ActionEconomyError("Encounter not found")
            from app.models.encounter import EncounterState

            encounter = EncounterState.model_validate(raw_encounter)
            raw_character = (
                self.store.get_character(session_id)
                if callable(getattr(self.store, "get_character", None))
                else None
            )
            from app.models.character.character import Character

            character = (
                Character.model_validate(raw_character) if raw_character is not None else None
            )
            npc_profile = kwargs.get("npc_profile")
        else:
            raise ActionEconomyError("plan must be a validated action-economy plan")

        from app.models.encounter import EncounterState

        if isinstance(encounter, EncounterState):
            encounter_copy = encounter.model_copy(deep=True)
            state = encounter_copy.actor_economies.get(plan.actor_id)
            if state is not None and state.movement.walk_remaining == 0:
                speed = 30
                if character is not None:
                    economy_profile = getattr(character, "economy_profile", None)
                    combat_stats = getattr(economy_profile, "combat_stats", None)
                    if combat_stats is not None:
                        speed = combat_stats.speed_walk
                elif npc_profile is not None:
                    combat_stats = getattr(npc_profile, "combat_stats", None)
                    if combat_stats is not None:
                        speed = getattr(combat_stats, "speed_walk", 30)
                state.movement.walk_remaining = speed
            encounter = encounter_copy

        return self.preview(
            plan,
            encounter,
            character=character,
            npc_profile=npc_profile,
            resolve=False,
            rng=kwargs.get("rng"),
            advantage=kwargs.get("advantage", False),
            disadvantage=kwargs.get("disadvantage", False),
        )

    prepare_whole_plan = prepare_plan

    def prepare_commit(
        self,
        plan: ActionEconomyPlan,
        encounter: Any,
        *,
        character: Any = None,
        npc_profile: Any = None,
        rng: Any,
        pending_effects: list[dict[str, Any]] | None = None,
    ) -> ActionEconomyPreview:
        """Resolve a whole plan on copied state without writing it."""
        prepared = self.preview(
            plan,
            encounter,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            resolve=True,
        )
        changed_encounter = prepared.encounter
        changed_character = prepared.character
        changed_npc = prepared.npc_profile

        if any(step.kind == "end-turn" for step in plan.steps):
            from app.services.action_economy_resolutions import recharge_resources
            from app.services.encounter_transitions import advance_turn

            changed_encounter = advance_turn(
                changed_encounter,
                character=changed_character,
                npc_profile=changed_npc,
            )
            next_actor = next(
                (
                    participant
                    for participant in changed_encounter.participants
                    if participant.id == changed_encounter.active_participant_id
                ),
                None,
            )
            if (
                changed_character is not None
                and next_actor is not None
                and next_actor.character_link
            ):
                recharged = recharge_resources(changed_character, None, "turn")
                if recharged["character"] is not None:
                    from app.models.character.character import Character

                    changed_character = Character.model_validate(recharged["character"])

        changed_encounter, changed_character = self._apply_pending_effects(
            changed_encounter,
            changed_character,
            pending_effects or [],
        )
        if changed_npc is not None:
            changed_encounter = self._replace_participant_profile(
                changed_encounter, plan.actor_id, changed_npc
            )
        return ActionEconomyPreview(
            encounter=changed_encounter,
            resolved_steps=prepared.resolved_steps,
            plan=prepared.plan,
            character=changed_character,
            npc_profile=changed_npc,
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
        """Prepare and atomically commit one revalidated economy step."""
        if self.store is None:
            raise ActionEconomyError("action-economy mutation store is required")
        if source not in {"rest", "ToolService:/attack", "server"}:
            raise ActionEconomyError("Audit source is unregistered")

        raw_session = self.store.get_session(session_id)
        if raw_session is None:
            raise ActionEconomyError("Session not found")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        from app.models.character.character import Character
        from app.models.encounter import EncounterState

        encounter = EncounterState.model_validate(raw_encounter)
        if not encounter.active:
            raise ActionEconomyError("Encounter is not active")

        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        npc_profile = None
        if getattr(encounter, "participants", None):
            active = next(
                (
                    participant
                    for participant in encounter.participants
                    if participant.id == encounter.active_participant_id
                ),
                None,
            )
            if active is not None and not active.character_link:
                npc_profile = active.npc_profile

        if plan.actor_id in encounter.actor_economies:
            state = encounter.actor_economies[plan.actor_id]
            if state.movement.walk_remaining == 0 and state.plan_progress.completed_steps == 0:
                if character is not None:
                    economy_profile = getattr(character, "economy_profile", None)
                    combat_stats = getattr(economy_profile, "combat_stats", None)
                    state.movement.walk_remaining = (
                        combat_stats.speed_walk if combat_stats is not None else 30
                    )
                elif npc_profile is not None:
                    combat_stats = getattr(npc_profile, "combat_stats", None)
                    state.movement.walk_remaining = (
                        getattr(combat_stats, "speed_walk", 30) if combat_stats is not None else 30
                    )
                else:
                    state.movement.walk_remaining = 30

        preview = self.preview(
            plan,
            encounter,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
        )
        changed_encounter = preview.encounter
        changed_character = preview.character
        changed_npc = preview.npc_profile

        if any(getattr(step, "kind", None) == "end-turn" for step in plan.steps):
            from app.services.action_economy_resolutions import recharge_resources
            from app.services.encounter_transitions import advance_turn

            changed_encounter = advance_turn(
                changed_encounter,
                character=changed_character,
                npc_profile=changed_npc,
            )
            next_actor = next(
                (
                    participant
                    for participant in changed_encounter.participants
                    if participant.id == changed_encounter.active_participant_id
                ),
                None,
            )
            if (
                changed_character is not None
                and next_actor is not None
                and next_actor.character_link
            ):
                recharged = recharge_resources(changed_character, None, "turn")
                if recharged["character"] is not None:
                    changed_character = Character.model_validate(recharged["character"])

        if changed_npc is not None:
            participant = next(
                (item for item in changed_encounter.participants if item.id == plan.actor_id),
                None,
            )
            if participant is not None:
                changed_participant = participant.model_copy(
                    deep=True,
                    update={"npc_profile": changed_npc},
                )
                changed_encounter = EncounterState.model_validate(
                    changed_encounter.model_copy(
                        update={
                            "participants": [
                                (
                                    changed_participant
                                    if item.id == plan.actor_id
                                    else item.model_copy(deep=True)
                                )
                                for item in changed_encounter.participants
                            ]
                        }
                    ).model_dump(mode="json")
                )

        audit = {
            "source": source,
            "command": "action-economy",
            "target_type": "encounter",
            "target_id": changed_encounter.id,
            "outcome": "success",
            "reason": f"action-economy step plan for actor {plan.actor_id}",
        }
        if pending_effect is not None:
            if set(pending_effect) != {"kind", "amount", "target_id"}:
                raise ActionEconomyError("invalid pending attack effect")
            if pending_effect["kind"] != "combat.damage":
                raise ActionEconomyError("unsupported pending effect")
            amount = pending_effect["amount"]
            target_id = pending_effect["target_id"]
            if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
                raise ActionEconomyError("Damage must be a positive integer.")
            if not isinstance(target_id, str) or not target_id:
                raise ActionEconomyError("Target not found")

            target = next(
                (
                    participant
                    for participant in changed_encounter.participants
                    if participant.id == target_id
                ),
                None,
            )
            if target is None:
                raise ActionEconomyError("Target not found")

            from app.schemas.mutations import DamageCommand
            from app.services.game_mutation_service import (
                GameMutationService,
                MutationError,
            )

            mutation = GameMutationService(self.store)
            try:
                prepared = mutation.prepare(
                    session_id,
                    DamageCommand(amount=amount, participant_id=target_id),
                    source=source,
                )
            except MutationError as exc:
                raise ActionEconomyError(str(exc.detail)) from exc
            if prepared["character"] is not None:
                changed_character = Character.model_validate(prepared["character"])
            if prepared["encounter"] is not None:
                mutation_encounter = EncounterState.model_validate(prepared["encounter"])
                changed_encounter = EncounterState.model_validate(
                    mutation_encounter.model_copy(
                        update={
                            "actor_economies": changed_encounter.actor_economies,
                            "active_participant_id": changed_encounter.active_participant_id,
                            "round": changed_encounter.round,
                        }
                    ).model_dump(mode="json")
                )
            prepared_audit = prepared["audit"]
            audit = {
                "source": source,
                "command": "combat.damage",
                "target_type": prepared_audit["target_type"],
                "target_id": prepared_audit["target_id"],
                "outcome": "success",
                "reason": f"deferred combat damage applied to participant {target_id}",
            }
        character_value = (
            changed_character.model_dump(mode="json") if changed_character is not None else ...
        )
        try:
            if character_value is ...:
                committed = self.store.commit_mutation(
                    session_id,
                    encounter=changed_encounter.model_dump(mode="json"),
                    audit=audit,
                )
            else:
                committed = self.store.commit_mutation(
                    session_id,
                    character=character_value,
                    encounter=changed_encounter.model_dump(mode="json"),
                    audit=audit,
                )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc
        return committed

    def preview(
        self,
        plan: ActionEconomyPlan,
        encounter: Any,
        character: Any = None,
        npc_profile: Any = None,
        **kwargs: Any,
    ) -> ActionEconomyPreview:
        if not isinstance(plan, ActionEconomyPlan):
            raise ActionEconomyError("plan must be a validated action-economy plan")

        if "character_profile" in kwargs:
            character = kwargs["character_profile"]
        if "npc" in kwargs:
            npc_profile = kwargs["npc"]
        rng = kwargs.get("rng")
        resolve = kwargs.get("resolve", True)
        if resolve and rng is None:
            import random

            rng = random.Random()
        advantage = bool(kwargs.get("advantage", False))
        disadvantage = bool(kwargs.get("disadvantage", False))

        encounter_copy = _copy_model_or_value(encounter)
        character_copy = _copy_model_or_value(character) if character is not None else None
        npc_copy = _copy_model_or_value(npc_profile) if npc_profile is not None else None

        if getattr(encounter_copy, "ruleset", None) != plan.ruleset:
            raise ActionEconomyError("plan ruleset does not match encounter ruleset")

        participant_ids = {
            participant.id for participant in getattr(encounter_copy, "participants", [])
        }
        if plan.actor_id not in participant_ids:
            raise ActionEconomyError("unknown plan actor")

        end_turn_indexes = [
            index
            for index, step in enumerate(plan.steps)
            if getattr(step, "kind", None) == "end-turn"
        ]
        if end_turn_indexes and end_turn_indexes[0] != len(plan.steps) - 1:
            raise ActionEconomyError("end-turn must be the last step")

        state = get_actor_economy(encounter_copy, plan.actor_id)
        if state.ruleset != plan.ruleset:
            raise ActionEconomyError("plan ruleset does not match actor ruleset")

        resolved: list[ResolvedEconomyStep] = []
        for step in plan.steps:
            kind = step.kind
            definition_id = self._definition_id(step, kind)
            try:
                definition = self.index.lookup(definition_id)
            except KeyError as exc:
                raise ActionEconomyError(
                    f"unknown action-economy definition: {definition_id}"
                ) from exc

            if definition.edition != plan.ruleset:
                raise ActionEconomyError("definition ruleset does not match plan")
            if definition.category != kind and kind not in (
                "move",
                "check",
                "save",
                "cast",
                "resource",
            ):
                raise ActionEconomyError("step kind does not match server definition")

            if kind == "reaction":
                require_off_turn_reaction(encounter_copy, plan.actor_id)
                spend_finite(state, "reaction")
            elif kind in (
                "move",
                "action",
                "bonus",
                "check",
                "save",
                "cast",
                "resource",
                "end-turn",
            ):
                require_active_actor(encounter_copy, plan.actor_id)
                self._spend_active_step(
                    encounter_copy,
                    state,
                    step,
                    kind,
                    definition,
                    character_copy,
                    npc_copy,
                )

            resolved_effects = tuple(
                sorted(
                    (effect.model_copy(deep=True) for effect in definition.compound_effects),
                    key=lambda effect: effect.order,
                )
            )
            targets = tuple(getattr(step, "target_ids", ()) or ())
            unknown_targets = sorted(set(targets) - participant_ids)
            if unknown_targets:
                raise ActionEconomyError(f"unknown target participant: {unknown_targets[0]}")
            resolution = None
            if resolve and kind == "check":
                resolution = resolve_check(
                    step,
                    character_copy,
                    npc_copy,
                    rng,
                    advantage=advantage,
                    disadvantage=disadvantage,
                )
            elif resolve and kind == "save":
                resolution = resolve_save(
                    step,
                    character_copy,
                    npc_copy,
                    rng,
                    advantage=advantage,
                    disadvantage=disadvantage,
                )
            elif resolve and kind == "cast":
                spell_result = resolve_spell(
                    step.spell_id,
                    character_copy,
                    npc_copy,
                )
                resolution = spell_result
                if spell_result["character"] is not None:
                    character_copy = spell_result["character"]
                if spell_result["npc_profile"] is not None:
                    npc_copy = spell_result["npc_profile"]
            elif resolve and kind == "resource":
                resource_result = resolve_resource(
                    step.resource_id,
                    character_copy,
                    npc_copy,
                    definition.resource_cost.amount,
                )
                resolution = resource_result
                if resource_result["character"] is not None:
                    character_copy = resource_result["character"]
                if resource_result["npc_profile"] is not None:
                    npc_copy = resource_result["npc_profile"]
            elif not resolve and kind == "cast":
                resolve_spell(step.spell_id, character_copy, npc_copy)
            elif not resolve and kind == "resource":
                resolve_resource(
                    step.resource_id,
                    character_copy,
                    npc_copy,
                    definition.resource_cost.amount,
                )
            resolved.append(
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
                    compound_effects=resolved_effects,
                    target_ids=targets,
                    resolution=resolution,
                )
            )

        state.plan.total_steps = len(plan.steps)
        state.plan.completed_steps = len(plan.steps)

        plan_copy = plan.model_dump(mode="json")
        return ActionEconomyPreview(
            encounter=encounter_copy,
            resolved_steps=tuple(resolved),
            plan=plan_copy,
            character=character_copy,
            npc_profile=npc_copy,
        )

    @staticmethod
    def _definition_id(step: Any, kind: str) -> str:
        if kind == "action":
            return step.action_id
        if kind == "bonus":
            return step.action_id
        if kind == "reaction":
            return step.action_id
        if kind == "cast":
            return step.spell_id
        if kind == "resource":
            return step.resource_id
        return kind

    @staticmethod
    def _replace_participant_profile(encounter: Any, actor_id: str, profile: Any):
        from app.models.encounter import EncounterState

        participant = next((item for item in encounter.participants if item.id == actor_id), None)
        if participant is None:
            return encounter
        updated = participant.model_copy(update={"npc_profile": profile}, deep=True)
        return EncounterState.model_validate(
            encounter.model_copy(
                update={
                    "participants": [
                        updated if item.id == actor_id else item.model_copy(deep=True)
                        for item in encounter.participants
                    ]
                },
                deep=True,
            ).model_dump(mode="json")
        )

    @staticmethod
    def _apply_pending_effects(
        encounter: Any,
        character: Any,
        effects: list[dict[str, Any]],
    ):
        from app.models.character.character import Character
        from app.models.encounter import EncounterState
        from app.schemas.mutations import DamageCommand
        from app.services.character_mutations import apply_damage

        copied = encounter.model_copy(deep=True)
        changed_character = character.model_copy(deep=True) if character is not None else None
        for effect in effects:
            if (
                set(effect) != {"kind", "amount", "target_id"}
                or effect.get("kind") != "combat.damage"
            ):
                raise ActionEconomyError("invalid pending attack effect")
            amount = effect.get("amount")
            target_id = effect.get("target_id")
            if isinstance(amount, bool) or not isinstance(amount, int) or not 1 <= amount <= 999:
                raise ActionEconomyError("Damage must be a positive integer.")
            participant = next(
                (item for item in copied.participants if item.id == target_id),
                None,
            )
            if participant is None:
                raise ActionEconomyError("Target not found")
            if participant.character_link:
                if changed_character is None:
                    raise ActionEconomyError("Linked participant character is missing")
                changed_character = Character.model_validate(
                    apply_damage(
                        changed_character,
                        DamageCommand(amount=amount, participant_id=target_id),
                    ).model_dump(mode="json")
                )
                participant_updates = {
                    "hp_current": changed_character.hp_current,
                    "hp_max": changed_character.hp_max,
                    "conditions": changed_character.conditions,
                }
            else:
                participant_updates = {
                    "hp_current": max(0, participant.hp_current - amount),
                }
            updated = participant.model_copy(update=participant_updates, deep=True)
            copied = EncounterState.model_validate(
                copied.model_copy(
                    update={
                        "participants": [
                            updated if item.id == target_id else item.model_copy(deep=True)
                            for item in copied.participants
                        ]
                    },
                    deep=True,
                ).model_dump(mode="json")
            )
        return copied, changed_character

    def _spend_active_step(
        self,
        encounter: Any,
        state: Any,
        step: Any,
        kind: str,
        definition: ActionEconomyDefinition,
        character: Any,
        npc_profile: Any,
    ) -> None:
        if kind == "move":
            distance = step.distance_feet
            if state.movement.walk_remaining < distance:
                raise ActionEconomyError("movement budget exceeded")
            state.movement.walk_remaining -= distance
        elif kind == "action":
            if isinstance(step, BonusStep):
                raise ActionEconomyError("invalid action step")
            spend_finite(state, "action")
        elif kind == "bonus":
            spend_finite(state, "bonus")
        elif kind == "cast":
            if not isinstance(step, CastStep):
                raise ActionEconomyError("invalid cast step")
        elif kind == "resource":
            pass

    @staticmethod
    def _movement_speed(character: Any, npc_profile: Any) -> int:
        for source in (character, npc_profile):
            if source is None:
                continue
            economy_profile = getattr(source, "economy_profile", None)
            if economy_profile is not None:
                stats = getattr(economy_profile, "combat_stats", None)
                if stats is not None:
                    return stats.speed_walk
            stats = getattr(source, "combat_stats", None)
            if stats is not None:
                return getattr(stats, "speed_walk", 30)
        return 30

    @staticmethod
    def _spend_resource(character: Any, npc_profile: Any, resource_id: str, amount: int) -> None:
        for source in (character, npc_profile):
            if source is None:
                continue
            if resource_id == "spell-slot":
                spellcasting = getattr(source, "spellcasting", None)
                if isinstance(spellcasting, dict):
                    slots = spellcasting.get("slots_current")
                    if isinstance(slots, dict):
                        for level in range(1, 10):
                            key = f"level_{level}"
                            if slots.get(key, 0) >= amount:
                                slots[key] -= amount
                                return
                elif spellcasting is not None:
                    slots = getattr(spellcasting, "slots_current", None)
                    if slots is not None:
                        for level in range(1, 10):
                            key = f"level_{level}"
                            if getattr(slots, key, 0) >= amount:
                                setattr(slots, key, getattr(slots, key) - amount)
                                return
            charges = getattr(source, "inventory_charges", None)
            if isinstance(charges, dict) and resource_id in charges:
                if charges[resource_id] < amount:
                    raise ActionEconomyError("persistent resource exhausted")
                charges[resource_id] -= amount
                return
            economy_profile = getattr(source, "economy_profile", None)
            charges = getattr(economy_profile, "inventory_charges", None)
            if isinstance(charges, dict) and resource_id in charges:
                if charges[resource_id] < amount:
                    raise ActionEconomyError("persistent resource exhausted")
                charges[resource_id] -= amount
                return
        if resource_id == "spell-slot":
            return
        raise ActionEconomyError("missing persistent resource definition")


def preview(
    plan: ActionEconomyPlan,
    encounter: Any,
    index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
    character: Any = None,
    npc_profile: Any = None,
) -> ActionEconomyPreview:
    return ActionEconomyService(index).preview(
        plan,
        encounter,
        character=character,
        npc_profile=npc_profile,
    )
