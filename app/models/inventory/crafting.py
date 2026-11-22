from __future__ import annotations

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel, new_domain_id
from app.models.inventory.base import InventoryItemBase


class CraftingMaterial(InventoryItemBase):
    """Raw reagent, ore, herb, or monster component used in crafting."""

    material_tags: list[str] = Field(default_factory=list)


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
