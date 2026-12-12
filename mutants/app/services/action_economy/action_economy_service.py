"""Session orchestration around pure action-economy plan execution."""

from __future__ import annotations

from collections.abc import Iterable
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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁActionEconomyServiceǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class ActionEconomyService:
    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁ__init____mutmut)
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
    def xǁActionEconomyServiceǁ__init____mutmut_orig(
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
    def xǁActionEconomyServiceǁ__init____mutmut_1(
        self,
        index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
        *,
        store: SessionStore | None = None,
    ) -> None:
        if isinstance(index, ActionEconomyIndex):
            self.index = None
        elif index is None:
            self.index = ActionEconomyIndex(load_action_economy())
        else:
            self.index = ActionEconomyIndex(list(index))
        self.store = store
    def xǁActionEconomyServiceǁ__init____mutmut_2(
        self,
        index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
        *,
        store: SessionStore | None = None,
    ) -> None:
        if isinstance(index, ActionEconomyIndex):
            self.index = index
        elif index is not None:
            self.index = ActionEconomyIndex(load_action_economy())
        else:
            self.index = ActionEconomyIndex(list(index))
        self.store = store
    def xǁActionEconomyServiceǁ__init____mutmut_3(
        self,
        index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
        *,
        store: SessionStore | None = None,
    ) -> None:
        if isinstance(index, ActionEconomyIndex):
            self.index = index
        elif index is None:
            self.index = None
        else:
            self.index = ActionEconomyIndex(list(index))
        self.store = store
    def xǁActionEconomyServiceǁ__init____mutmut_4(
        self,
        index: ActionEconomyIndex | Iterable[ActionEconomyDefinition] | None = None,
        *,
        store: SessionStore | None = None,
    ) -> None:
        if isinstance(index, ActionEconomyIndex):
            self.index = index
        elif index is None:
            self.index = ActionEconomyIndex(None)
        else:
            self.index = ActionEconomyIndex(list(index))
        self.store = store
    def xǁActionEconomyServiceǁ__init____mutmut_5(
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
            self.index = None
        self.store = store
    def xǁActionEconomyServiceǁ__init____mutmut_6(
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
            self.index = ActionEconomyIndex(None)
        self.store = store
    def xǁActionEconomyServiceǁ__init____mutmut_7(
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
            self.index = ActionEconomyIndex(list(None))
        self.store = store
    def xǁActionEconomyServiceǁ__init____mutmut_8(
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
        self.store = None

    @overload
    def prepare_plan(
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

    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁprepare_plan__mutmut)
    def prepare_plan(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_orig(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_1(
        self,
        session_id_or_plan: str | ActionEconomyPlan,
        plan_or_encounter: ActionEconomyPlan | EncounterState | None = None,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng | None = None,
        advantage: bool = True,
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_2(
        self,
        session_id_or_plan: str | ActionEconomyPlan,
        plan_or_encounter: ActionEconomyPlan | EncounterState | None = None,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng | None = None,
        advantage: bool = False,
        disadvantage: bool = True,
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_3(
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
            if isinstance(plan_or_encounter, ActionEconomyPlan):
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_4(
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
                raise ActionEconomyError(None)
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_5(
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
                raise ActionEconomyError("XXplan must be a validated action-economy planXX")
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_6(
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
                raise ActionEconomyError("PLAN MUST BE A VALIDATED ACTION-ECONOMY PLAN")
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_7(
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
                None,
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_8(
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
                None,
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_9(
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
                rng=None,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        if isinstance(session_id_or_plan, ActionEconomyPlan):
            if not isinstance(plan_or_encounter, EncounterState):
                raise ActionEconomyError("encounter must be a typed encounter state")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_10(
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
                advantage=None,
                disadvantage=disadvantage,
            )
        if isinstance(session_id_or_plan, ActionEconomyPlan):
            if not isinstance(plan_or_encounter, EncounterState):
                raise ActionEconomyError("encounter must be a typed encounter state")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_11(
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
                disadvantage=None,
            )
        if isinstance(session_id_or_plan, ActionEconomyPlan):
            if not isinstance(plan_or_encounter, EncounterState):
                raise ActionEconomyError("encounter must be a typed encounter state")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_12(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_13(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_14(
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
                advantage=advantage,
                disadvantage=disadvantage,
            )
        if isinstance(session_id_or_plan, ActionEconomyPlan):
            if not isinstance(plan_or_encounter, EncounterState):
                raise ActionEconomyError("encounter must be a typed encounter state")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_15(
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
                disadvantage=disadvantage,
            )
        if isinstance(session_id_or_plan, ActionEconomyPlan):
            if not isinstance(plan_or_encounter, EncounterState):
                raise ActionEconomyError("encounter must be a typed encounter state")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_16(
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
                )
        if isinstance(session_id_or_plan, ActionEconomyPlan):
            if not isinstance(plan_or_encounter, EncounterState):
                raise ActionEconomyError("encounter must be a typed encounter state")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_17(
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
            if isinstance(plan_or_encounter, EncounterState):
                raise ActionEconomyError("encounter must be a typed encounter state")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_18(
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
                raise ActionEconomyError(None)
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_19(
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
                raise ActionEconomyError("XXencounter must be a typed encounter stateXX")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_20(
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
                raise ActionEconomyError("ENCOUNTER MUST BE A TYPED ENCOUNTER STATE")
            return self._prepare_memory_plan(
                session_id_or_plan,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_21(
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
                None,
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_22(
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
                None,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_23(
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
                character=None,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_24(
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
                character=character,
                npc_profile=None,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_25(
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
                character=character,
                npc_profile=npc_profile,
                rng=None,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_26(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=None,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_27(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=None,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_28(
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
                plan_or_encounter,
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_29(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_30(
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
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_31(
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
                character=character,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_32(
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
                character=character,
                npc_profile=npc_profile,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_33(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_34(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                )
        raise ActionEconomyError("plan must be a validated action-economy plan")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_35(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError(None)

    def xǁActionEconomyServiceǁprepare_plan__mutmut_36(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("XXplan must be a validated action-economy planXX")

    def xǁActionEconomyServiceǁprepare_plan__mutmut_37(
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
                character=character,
                npc_profile=npc_profile,
                rng=rng,
                advantage=advantage,
                disadvantage=disadvantage,
            )
        raise ActionEconomyError("PLAN MUST BE A VALIDATED ACTION-ECONOMY PLAN")

    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut)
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_orig(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_1(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        if self.store is not None:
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_2(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        if self.store is None:
            raise ActionEconomyError(None)
        if self.store.get_session(session_id) is None:
            raise ActionEconomyError("Session not found")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_3(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        if self.store is None:
            raise ActionEconomyError("XXaction-economy mutation store is requiredXX")
        if self.store.get_session(session_id) is None:
            raise ActionEconomyError("Session not found")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_4(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        if self.store is None:
            raise ActionEconomyError("ACTION-ECONOMY MUTATION STORE IS REQUIRED")
        if self.store.get_session(session_id) is None:
            raise ActionEconomyError("Session not found")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_5(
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
        if self.store.get_session(None) is None:
            raise ActionEconomyError("Session not found")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_6(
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
        if self.store.get_session(session_id) is not None:
            raise ActionEconomyError("Session not found")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_7(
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
            raise ActionEconomyError(None)
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_8(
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
            raise ActionEconomyError("XXSession not foundXX")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_9(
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
            raise ActionEconomyError("session not found")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_10(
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
            raise ActionEconomyError("SESSION NOT FOUND")
        raw_encounter = self.store.get_encounter(session_id)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_11(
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
        raw_encounter = None
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_12(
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
        raw_encounter = self.store.get_encounter(None)
        if raw_encounter is None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_13(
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
        if raw_encounter is not None:
            raise ActionEconomyError("Encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_14(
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
            raise ActionEconomyError(None)
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_15(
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
            raise ActionEconomyError("XXEncounter not foundXX")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_16(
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
            raise ActionEconomyError("encounter not found")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_17(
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
            raise ActionEconomyError("ENCOUNTER NOT FOUND")
        encounter = EncounterState.model_validate(raw_encounter)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_18(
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
        encounter = None
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_19(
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
        encounter = EncounterState.model_validate(None)
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_20(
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
        raw_character = None
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_21(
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
        raw_character = self.store.get_character(None)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_22(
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
        character = None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_23(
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
        character = Character.model_validate(raw_character) if (raw_character is not None) and False else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_24(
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
        character = Character.model_validate(raw_character) if (raw_character is not None) or True else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_25(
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
        character = Character.model_validate(None) if raw_character is not None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_26(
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
        character = Character.model_validate(raw_character) if raw_character is None else None
        actor = resolve_participant_actor(encounter, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_27(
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
        actor = None
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_28(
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
        actor = resolve_participant_actor(None, plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_29(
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
        actor = resolve_participant_actor(encounter, None, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_30(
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
        actor = resolve_participant_actor(encounter, plan.actor_id, None)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_31(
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
        actor = resolve_participant_actor(plan.actor_id, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_32(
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
        actor = resolve_participant_actor(encounter, character)
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_33(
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
        actor = resolve_participant_actor(encounter, plan.actor_id, )
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_34(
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
        prepared_encounter = None
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_35(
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
        prepared_encounter = self._initialize_walk_budget(
            None,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_36(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            None,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_37(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            None,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_38(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            None,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_39(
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
        prepared_encounter = self._initialize_walk_budget(
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_40(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_41(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_42(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_43(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = None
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_44(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            None,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_45(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            None,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_46(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=None,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_47(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=None,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_48(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=None,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_49(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=None,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_50(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=None,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_51(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=None,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_52(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_53(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_54(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_55(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_56(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_57(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_58(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_59(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_60(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=True,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_61(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update=None,
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_62(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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
            deep=None,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_63(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_64(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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
            )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_65(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "XXencounterXX": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_66(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "ENCOUNTER": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_67(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "XXcharacterXX": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_68(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "CHARACTER": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_69(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if (character is not None) and False else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_70(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if (character is not None) or True else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_71(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=None) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_72(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=False) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_73(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_74(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "XXnpc_profileXX": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_75(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "NPC_PROFILE": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_76(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if (actor.npc_profile is not None) and False
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_77(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if (actor.npc_profile is not None) or True
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_78(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=None)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_79(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=False)
                    if actor.npc_profile is not None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_80(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character.model_copy(deep=True) if character is not None else None,
                "npc_profile": (
                    actor.npc_profile.model_copy(deep=True)
                    if actor.npc_profile is None
                    else None
                ),
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_81(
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
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            actor.character,
            actor.npc_profile,
        )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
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
            deep=False,
        )

    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut)
    def _prepare_memory_plan(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_orig(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_1(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = None
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_2(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            None,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_3(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            None,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_4(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            None,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_5(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            None,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_6(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_7(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_8(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_9(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_10(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = None
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_11(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(None, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_12(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, None, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_13(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, None)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_14(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_15(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_16(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, )
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_17(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = None
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_18(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            None,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_19(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            None,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_20(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=None,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_21(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=None,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_22(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=None,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_23(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=None,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_24(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=None,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_25(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=None,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_26(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_27(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_28(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_29(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_30(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_31(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_32(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_33(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_34(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=True,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_35(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update=None,
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_36(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=None,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_37(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_38(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_39(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "XXencounterXX": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_40(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "ENCOUNTER": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_41(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "XXcharacterXX": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_42(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "CHARACTER": character,
                "npc_profile": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_43(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "XXnpc_profileXX": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_44(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "NPC_PROFILE": actor.npc_profile,
            },
            deep=True,
        )

    def xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_45(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None,
        npc_profile: NPCProfile | None,
        rng: PlanRng | None,
        advantage: bool,
        disadvantage: bool,
    ) -> ActionEconomyPreview:
        prepared_encounter = self._initialize_walk_budget(
            plan,
            encounter,
            character,
            npc_profile,
        )
        actor = resolve_participant_actor(prepared_encounter, plan.actor_id, character)
        validated = self.preview(
            plan,
            prepared_encounter,
            character=actor.character,
            npc_profile=actor.npc_profile,
            resolve=False,
            rng=rng,
            advantage=advantage,
            disadvantage=disadvantage,
        )
        return validated.model_copy(
            update={
                "encounter": prepared_encounter,
                "character": character,
                "npc_profile": actor.npc_profile,
            },
            deep=False,
        )

    @staticmethod
    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut)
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

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_orig(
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

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_1(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = None
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_2(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=None)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_3(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=False)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_4(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = None
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_5(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(None)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_6(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None and state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_7(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is not None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_8(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining == 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_9(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 1:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_10(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = None
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_11(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(None, plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_12(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, None, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_13(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, None)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_14(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(plan.actor_id, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_15(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, character)
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_16(
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        character: Character | None,
        npc_profile: NPCProfile | None,
    ) -> EncounterState:
        encounter_copy = encounter.model_copy(deep=True)
        state = encounter_copy.actor_economies.get(plan.actor_id)
        if state is None or state.movement.walk_remaining != 0:
            return encounter_copy
        actor = resolve_participant_actor(encounter_copy, plan.actor_id, )
        state.movement.walk_remaining = resolve_actor_walk_speed(
            actor.character,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_17(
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
        state.movement.walk_remaining = None
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_18(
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
            None,
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_19(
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
            None,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_20(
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
            actor.npc_profile,
        )
        return encounter_copy

    @staticmethod
    def xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_21(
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
            )
        return encounter_copy

    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁpreview__mutmut)
    def preview(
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

    def xǁActionEconomyServiceǁpreview__mutmut_orig(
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

    def xǁActionEconomyServiceǁpreview__mutmut_1(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng | None = None,
        resolve: bool = False,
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

    def xǁActionEconomyServiceǁpreview__mutmut_2(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng | None = None,
        resolve: bool = True,
        advantage: bool = True,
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

    def xǁActionEconomyServiceǁpreview__mutmut_3(
        self,
        plan: ActionEconomyPlan,
        encounter: EncounterState,
        *,
        character: Character | None = None,
        npc_profile: NPCProfile | None = None,
        rng: PlanRng | None = None,
        resolve: bool = True,
        advantage: bool = False,
        disadvantage: bool = True,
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

    def xǁActionEconomyServiceǁpreview__mutmut_4(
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
            None,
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

    def xǁActionEconomyServiceǁpreview__mutmut_5(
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
            None,
            index=self.index,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_6(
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
            index=None,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_7(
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
            character=None,
            npc_profile=npc_profile,
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_8(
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
            npc_profile=None,
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_9(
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
            rng=None,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_10(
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
            resolve=None,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_11(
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
            advantage=None,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_12(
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
            disadvantage=None,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_13(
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
            finalize_end_turn=None,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_14(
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

    def xǁActionEconomyServiceǁpreview__mutmut_15(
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
            index=self.index,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_16(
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
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_17(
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
            npc_profile=npc_profile,
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_18(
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
            rng=rng,
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_19(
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
            resolve=resolve,
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_20(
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
            advantage=advantage,
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_21(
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
            disadvantage=disadvantage,
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_22(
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
            finalize_end_turn=False,
        )

    def xǁActionEconomyServiceǁpreview__mutmut_23(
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
            )

    def xǁActionEconomyServiceǁpreview__mutmut_24(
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
            finalize_end_turn=True,
        )

    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁprepare_commit__mutmut)
    def prepare_commit(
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

    def xǁActionEconomyServiceǁprepare_commit__mutmut_orig(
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

    def xǁActionEconomyServiceǁprepare_commit__mutmut_1(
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
            None,
            encounter,
            index=self.index,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_2(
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
            None,
            index=self.index,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_3(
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
            index=None,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_4(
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
            character=None,
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_5(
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
            npc_profile=None,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_6(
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
            rng=None,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_7(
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
            pending_effects=None,
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_8(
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
            finalize_end_turn=None,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_9(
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
            encounter,
            index=self.index,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_10(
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
            index=self.index,
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_11(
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
            character=character,
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_12(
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
            npc_profile=npc_profile,
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_13(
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
            rng=rng,
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_14(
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
            pending_effects=pending_effects or [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_15(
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
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_16(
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
            )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_17(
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
            pending_effects=pending_effects and [],
            finalize_end_turn=True,
        )

    def xǁActionEconomyServiceǁprepare_commit__mutmut_18(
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
            finalize_end_turn=False,
        )

    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁcommit_step__mutmut)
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_orig(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_1(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        source: str = "XXrestXX",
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_2(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        source: str = "REST",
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_3(
        self,
        session_id: str,
        plan: ActionEconomyPlan,
        *,
        source: str = "rest",
        rng: Any = None,
        pending_effect: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Prepare, resolve and atomically persist one audited economy plan."""
        if source in _ALLOWED_COMMIT_SOURCES:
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_4(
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
            raise ActionEconomyError(None)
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_5(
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
            raise ActionEconomyError("XXAudit source is unregisteredXX")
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_6(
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
            raise ActionEconomyError("audit source is unregistered")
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_7(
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
            raise ActionEconomyError("AUDIT SOURCE IS UNREGISTERED")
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_8(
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
        prepared = None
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_9(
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
        prepared = self.prepare_plan(None, plan)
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_10(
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
        prepared = self.prepare_plan(session_id, None)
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_11(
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
        prepared = self.prepare_plan(plan)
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_12(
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
        prepared = self.prepare_plan(session_id, )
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_13(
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
        if prepared.encounter.active:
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_14(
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
            raise ActionEconomyError(None)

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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_15(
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
            raise ActionEconomyError("XXEncounter is not activeXX")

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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_16(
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
            raise ActionEconomyError("encounter is not active")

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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_17(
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
            raise ActionEconomyError("ENCOUNTER IS NOT ACTIVE")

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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_18(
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

        pending_effects = None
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_19(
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

        pending_effects = [pending_effect] if (pending_effect is not None) and False else []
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_20(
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

        pending_effects = [pending_effect] if (pending_effect is not None) or True else []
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_21(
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

        pending_effects = [pending_effect] if pending_effect is None else []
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_22(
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
        changed = None
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_23(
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
            None,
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_24(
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
            None,
            character=prepared.character,
            npc_profile=prepared.npc_profile,
            rng=rng,
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_25(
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
            character=None,
            npc_profile=prepared.npc_profile,
            rng=rng,
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_26(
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
            npc_profile=None,
            rng=rng,
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_27(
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
            rng=None,
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_28(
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
            pending_effects=None,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_29(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_30(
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
            character=prepared.character,
            npc_profile=prepared.npc_profile,
            rng=rng,
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_31(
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
            npc_profile=prepared.npc_profile,
            rng=rng,
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_32(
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
            rng=rng,
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_33(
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
            pending_effects=pending_effects,
        )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_34(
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
            )
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_35(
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
        audit = None
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_36(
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
        audit = self._commit_audit(None, plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_37(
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
        audit = self._commit_audit(source, None, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_38(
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
        audit = self._commit_audit(source, plan.actor_id, None, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_39(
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
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, None)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_40(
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
        audit = self._commit_audit(plan.actor_id, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_41(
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
        audit = self._commit_audit(source, changed.encounter, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_42(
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
        audit = self._commit_audit(source, plan.actor_id, pending_effect)
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_43(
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
        audit = self._commit_audit(source, plan.actor_id, changed.encounter, )
        original_character = prepared.character
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_44(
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
        original_character = None
        changed_character = changed.character
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_45(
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
        changed_character = None
        character_to_commit = changed_character
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_46(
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
        character_to_commit = None
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_47(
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
        if original_character is not None or changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_48(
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
        if original_character is None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_49(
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
        if original_character is not None and changed_character is None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_50(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode=None) == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_51(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="XXjsonXX") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_52(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="JSON") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_53(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") != changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_54(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode=None
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_55(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="XXjsonXX"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_56(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="JSON"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_57(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = ""
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_58(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            None,
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_59(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            None,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_60(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            None,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_61(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            None,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_62(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            changed.encounter,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_63(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            character_to_commit,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_64(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            audit,
        )

    def xǁActionEconomyServiceǁcommit_step__mutmut_65(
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
        if original_character is not None and changed_character is not None:
            if original_character.model_dump(mode="json") == changed_character.model_dump(
                mode="json"
            ):
                character_to_commit = None
        return self._persist_commit(
            session_id,
            changed.encounter,
            character_to_commit,
            )

    @staticmethod
    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut)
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_orig(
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_1(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is not None:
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_2(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "XXsourceXX": source,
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_3(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "SOURCE": source,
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_4(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "XXcommandXX": "action-economy",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_5(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "COMMAND": "action-economy",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_6(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "command": "XXaction-economyXX",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_7(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "command": "ACTION-ECONOMY",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_8(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "command": "action-economy",
                "XXtarget_typeXX": "encounter",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_9(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "command": "action-economy",
                "TARGET_TYPE": "encounter",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_10(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "command": "action-economy",
                "target_type": "XXencounterXX",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_11(
        source: str,
        actor_id: str,
        encounter: EncounterState,
        pending_effect: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if pending_effect is None:
            return {
                "source": source,
                "command": "action-economy",
                "target_type": "ENCOUNTER",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_12(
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
                "XXtarget_idXX": encounter.id,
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_13(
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
                "TARGET_ID": encounter.id,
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_14(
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
                "XXoutcomeXX": "success",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_15(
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
                "OUTCOME": "success",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_16(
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
                "outcome": "XXsuccessXX",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_17(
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
                "outcome": "SUCCESS",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_18(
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
                "XXreasonXX": f"action-economy step plan for actor {actor_id}",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_19(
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
                "REASON": f"action-economy step plan for actor {actor_id}",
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

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_20(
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
        command = None
        return {
            "source": source,
            "command": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_21(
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
        command = validate_pending_damage(None, encounter)
        return {
            "source": source,
            "command": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_22(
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
        command = validate_pending_damage(pending_effect, None)
        return {
            "source": source,
            "command": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_23(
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
        command = validate_pending_damage(encounter)
        return {
            "source": source,
            "command": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_24(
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
        command = validate_pending_damage(pending_effect, )
        return {
            "source": source,
            "command": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_25(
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
            "XXsourceXX": source,
            "command": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_26(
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
            "SOURCE": source,
            "command": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_27(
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
            "XXcommandXX": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_28(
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
            "COMMAND": "combat.damage",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_29(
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
            "command": "XXcombat.damageXX",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_30(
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
            "command": "COMBAT.DAMAGE",
            "target_type": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_31(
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
            "XXtarget_typeXX": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_32(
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
            "TARGET_TYPE": "encounter",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_33(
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
            "target_type": "XXencounterXX",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_34(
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
            "target_type": "ENCOUNTER",
            "target_id": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_35(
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
            "XXtarget_idXX": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_36(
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
            "TARGET_ID": encounter.id,
            "outcome": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_37(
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
            "XXoutcomeXX": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_38(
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
            "OUTCOME": "success",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_39(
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
            "outcome": "XXsuccessXX",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_40(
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
            "outcome": "SUCCESS",
            "reason": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_41(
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
            "XXreasonXX": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @staticmethod
    def xǁActionEconomyServiceǁ_commit_audit__mutmut_42(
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
            "REASON": (f"deferred combat damage applied to participant {command.participant_id}"),
        }

    @_mutmut_mutated(mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut)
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_orig(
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_1(
        self,
        session_id: str,
        encounter: EncounterState,
        character: Character | None,
        audit: dict[str, Any],
    ) -> dict[str, Any]:
        if self.store is not None:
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_2(
        self,
        session_id: str,
        encounter: EncounterState,
        character: Character | None,
        audit: dict[str, Any],
    ) -> dict[str, Any]:
        if self.store is None:
            raise ActionEconomyError(None)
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_3(
        self,
        session_id: str,
        encounter: EncounterState,
        character: Character | None,
        audit: dict[str, Any],
    ) -> dict[str, Any]:
        if self.store is None:
            raise ActionEconomyError("XXaction-economy mutation store is requiredXX")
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_4(
        self,
        session_id: str,
        encounter: EncounterState,
        character: Character | None,
        audit: dict[str, Any],
    ) -> dict[str, Any]:
        if self.store is None:
            raise ActionEconomyError("ACTION-ECONOMY MUTATION STORE IS REQUIRED")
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_5(
        self,
        session_id: str,
        encounter: EncounterState,
        character: Character | None,
        audit: dict[str, Any],
    ) -> dict[str, Any]:
        if self.store is None:
            raise ActionEconomyError("action-economy mutation store is required")
        try:
            if character is not None:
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_6(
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
                    None,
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_7(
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
                    encounter=None,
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_8(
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
                    audit=None,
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_9(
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_10(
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_11(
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_12(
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
                    encounter=encounter.model_dump(mode=None),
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_13(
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
                    encounter=encounter.model_dump(mode="XXjsonXX"),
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_14(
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
                    encounter=encounter.model_dump(mode="JSON"),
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

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_15(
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
                None,
                character=character.model_dump(mode="json"),
                encounter=encounter.model_dump(mode="json"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_16(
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
                character=None,
                encounter=encounter.model_dump(mode="json"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_17(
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
                encounter=None,
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_18(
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
                audit=None,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_19(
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
                character=character.model_dump(mode="json"),
                encounter=encounter.model_dump(mode="json"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_20(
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
                encounter=encounter.model_dump(mode="json"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_21(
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
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_22(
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
                )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_23(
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
                character=character.model_dump(mode=None),
                encounter=encounter.model_dump(mode="json"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_24(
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
                character=character.model_dump(mode="XXjsonXX"),
                encounter=encounter.model_dump(mode="json"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_25(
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
                character=character.model_dump(mode="JSON"),
                encounter=encounter.model_dump(mode="json"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_26(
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
                encounter=encounter.model_dump(mode=None),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_27(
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
                encounter=encounter.model_dump(mode="XXjsonXX"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_28(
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
                encounter=encounter.model_dump(mode="JSON"),
                audit=audit,
            )
        except (KeyError, ValueError) as exc:
            raise ActionEconomyError(str(exc)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_29(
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
            raise ActionEconomyError(None) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_30(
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
            raise ActionEconomyError(str(None)) from exc
        except Exception as exc:
            raise ActionEconomyError("Mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_31(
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
            raise ActionEconomyError(None) from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_32(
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
            raise ActionEconomyError("XXMutation could not be committedXX") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_33(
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
            raise ActionEconomyError("mutation could not be committed") from exc

    def xǁActionEconomyServiceǁ_persist_commit__mutmut_34(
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
            raise ActionEconomyError("MUTATION COULD NOT BE COMMITTED") from exc

mutants_xǁActionEconomyServiceǁ__init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ__init____mutmut['xǁActionEconomyServiceǁ__init____mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ__init____mutmut['xǁActionEconomyServiceǁ__init____mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ__init____mutmut['xǁActionEconomyServiceǁ__init____mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ__init____mutmut['xǁActionEconomyServiceǁ__init____mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ__init____mutmut['xǁActionEconomyServiceǁ__init____mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ__init____mutmut['xǁActionEconomyServiceǁ__init____mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ__init____mutmut['xǁActionEconomyServiceǁ__init____mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ__init____mutmut['xǁActionEconomyServiceǁ__init____mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ__init____mutmut_8') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_18') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_19'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_19') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_20'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_20') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_21'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_21') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_22'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_22') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_23'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_23') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_24'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_24') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_25'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_25') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_26'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_26') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_27'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_27') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_28'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_28') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_29'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_29') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_30'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_30') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_31'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_31') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_32'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_32') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_33'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_33') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_34'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_34') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_35'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_35') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_36'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_36') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_plan__mutmut['xǁActionEconomyServiceǁprepare_plan__mutmut_37'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_plan__mutmut_37') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_18') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_19'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_19') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_20'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_20') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_21'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_21') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_22'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_22') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_23'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_23') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_24'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_24') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_25'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_25') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_26'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_26') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_27'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_27') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_28'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_28') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_29'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_29') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_30'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_30') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_31'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_31') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_32'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_32') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_33'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_33') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_34'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_34') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_35'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_35') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_36'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_36') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_37'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_37') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_38'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_38') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_39'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_39') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_40'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_40') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_41'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_41') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_42'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_42') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_43'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_43') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_44'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_44') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_45'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_45') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_46'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_46') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_47'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_47') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_48'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_48') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_49'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_49') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_50'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_50') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_51'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_51') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_52'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_52') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_53'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_53') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_54'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_54') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_55'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_55') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_56'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_56') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_57'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_57') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_58'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_58') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_59'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_59') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_60'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_60') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_61'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_61') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_62'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_62') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_63'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_63') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_64'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_64') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_65'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_65') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_66'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_66') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_67'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_67') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_68'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_68') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_69'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_69') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_70'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_70') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_71'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_71') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_72'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_72') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_73'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_73') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_74'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_74') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_75'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_75') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_76'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_76') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_77'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_77') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_78'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_78') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_79'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_79') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_80'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_80') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_session_plan__mutmut['xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_81'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_session_plan__mutmut_81') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_18') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_19'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_19') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_20'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_20') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_21'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_21') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_22'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_22') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_23'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_23') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_24'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_24') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_25'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_25') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_26'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_26') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_27'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_27') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_28'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_28') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_29'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_29') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_30'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_30') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_31'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_31') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_32'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_32') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_33'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_33') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_34'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_34') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_35'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_35') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_36'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_36') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_37'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_37') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_38'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_38') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_39'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_39') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_40'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_40') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_41'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_41') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_42'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_42') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_43'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_43') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_44'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_44') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut['xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_45'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_prepare_memory_plan__mutmut_45') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_18') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_19'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_19') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_20'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_20') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut['xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_21'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_initialize_walk_budget__mutmut_21') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁpreview__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_18') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_19'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_19') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_20'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_20') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_21'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_21') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_22'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_22') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_23'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_23') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁpreview__mutmut['xǁActionEconomyServiceǁpreview__mutmut_24'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁpreview__mutmut_24') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁprepare_commit__mutmut['xǁActionEconomyServiceǁprepare_commit__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁprepare_commit__mutmut_18') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁcommit_step__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_18') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_19'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_19') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_20'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_20') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_21'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_21') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_22'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_22') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_23'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_23') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_24'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_24') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_25'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_25') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_26'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_26') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_27'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_27') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_28'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_28') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_29'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_29') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_30'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_30') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_31'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_31') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_32'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_32') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_33'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_33') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_34'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_34') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_35'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_35') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_36'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_36') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_37'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_37') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_38'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_38') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_39'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_39') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_40'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_40') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_41'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_41') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_42'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_42') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_43'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_43') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_44'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_44') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_45'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_45') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_46'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_46') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_47'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_47') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_48'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_48') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_49'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_49') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_50'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_50') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_51'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_51') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_52'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_52') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_53'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_53') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_54'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_54') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_55'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_55') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_56'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_56') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_57'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_57') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_58'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_58') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_59'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_59') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_60'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_60') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_61'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_61') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_62'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_62') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_63'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_63') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_64'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_64') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁcommit_step__mutmut['xǁActionEconomyServiceǁcommit_step__mutmut_65'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁcommit_step__mutmut_65') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_18') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_19'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_19') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_20'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_20') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_21'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_21') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_22'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_22') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_23'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_23') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_24'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_24') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_25'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_25') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_26'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_26') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_27'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_27') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_28'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_28') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_29'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_29') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_30'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_30') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_31'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_31') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_32'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_32') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_33'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_33') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_34'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_34') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_35'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_35') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_36'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_36') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_37'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_37') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_38'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_38') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_39'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_39') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_40'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_40') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_41'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_41') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_commit_audit__mutmut['xǁActionEconomyServiceǁ_commit_audit__mutmut_42'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_commit_audit__mutmut_42') # type: ignore # mutmut generated

mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_1'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_1') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_2'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_2') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_3'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_3') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_4'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_4') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_5'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_5') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_6'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_6') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_7'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_7') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_8'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_8') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_9'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_9') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_10'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_10') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_11'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_11') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_12'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_12') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_13'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_13') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_14'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_14') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_15'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_15') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_16'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_16') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_17'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_17') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_18'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_18') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_19'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_19') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_20'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_20') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_21'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_21') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_22'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_22') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_23'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_23') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_24'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_24') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_25'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_25') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_26'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_26') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_27'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_27') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_28'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_28') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_29'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_29') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_30'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_30') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_31'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_31') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_32'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_32') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_33'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_33') # type: ignore # mutmut generated
mutants_xǁActionEconomyServiceǁ_persist_commit__mutmut['xǁActionEconomyServiceǁ_persist_commit__mutmut_34'] = _mutmut_get_class_attribute(ActionEconomyService, 'xǁActionEconomyServiceǁ_persist_commit__mutmut_34') # type: ignore # mutmut generated


__all__ = [
    "ActionEconomyPreview",
    "ActionEconomyService",
    "ResolvedEconomyStep",
]
