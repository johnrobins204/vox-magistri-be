from __future__ import annotations

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel, new_domain_id
from app.models.inventory.base import InventoryItemBase
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class CraftingMaterial(InventoryItemBase):
    """Raw reagent, ore, herb, or monster component used in crafting."""

    material_tags: list[str] = Field(default_factory=list)
mutants_xǁCraftingProjectǁlog_progress__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class CraftingProject(MutableDomainModel):
    """Tracks downtime crafting progress in gold pieces and work hours."""

    id: str = Field(default_factory=lambda: new_domain_id("craft"))
    recipe_slug: str = ""
    output_name: str = Field(min_length=1)
    required_tool: str = ""
    check_dc: int = Field(default=10, ge=1, le=40)
    gp_cost_total: float = Field(default=0.0, ge=0.0)
    gp_spent: float = Field(default=0.0, ge=0.0)
    hours_required: float = Field(default=8.0, gt=0.0)
    hours_logged: float = Field(default=0.0, ge=0.0)
    completed: bool = False

    @property
    def progress_ratio(self) -> float:
        return min(1.0, round(self.hours_logged / self.hours_required, 3))

    @_mutmut_mutated(mutants_xǁCraftingProjectǁlog_progress__mutmut)
    def log_progress(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_orig(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_1(self, *, hours: float, gp_invested: float = 1.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_2(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(None)
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_3(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 and gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_4(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours <= 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_5(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 1 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_6(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested <= 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_7(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 1:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_8(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError(None)
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_9(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("XXHours and gold invested must be non-negativeXX")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_10(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_11(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("HOURS AND GOLD INVESTED MUST BE NON-NEGATIVE")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_12(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged = hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_13(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged -= hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_14(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent = gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_15(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent -= gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_16(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required or self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_17(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged > self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_18(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent > self.gp_cost_total:
            self.completed = True
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_19(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = None
        return self.completed

    def xǁCraftingProjectǁlog_progress__mutmut_20(self, *, hours: float, gp_invested: float = 0.0) -> bool:
        if self.completed:
            raise DomainInvariantError(f"Crafting project '{self.output_name}' is already complete")
        if hours < 0 or gp_invested < 0:
            raise DomainInvariantError("Hours and gold invested must be non-negative")
        self.hours_logged += hours
        self.gp_spent += gp_invested
        if self.hours_logged >= self.hours_required and self.gp_spent >= self.gp_cost_total:
            self.completed = False
        return self.completed

mutants_xǁCraftingProjectǁlog_progress__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_1'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_2'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_3'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_4'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_5'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_6'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_7'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_8'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_9'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_10'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_11'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_12'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_13'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_14'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_15'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_16'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_17'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_18'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_19'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCraftingProjectǁlog_progress__mutmut['xǁCraftingProjectǁlog_progress__mutmut_20'] = _mutmut_get_class_attribute(CraftingProject, 'xǁCraftingProjectǁlog_progress__mutmut_20') # type: ignore # mutmut generated
