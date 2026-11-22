from __future__ import annotations

from pydantic import Field

from app.models.inventory.base import InventoryItemBase


class QuestItem(InventoryItemBase):
    """Plot-critical or key narrative item tracked across the campaign."""

    quest_slug: str = ""
    origin_location: str = ""
    is_key_item: bool = True
    revealed_lore: list[str] = Field(default_factory=list)
    handed_over_to: str = ""

    def record_clue(self, clue: str) -> None:
        cleaned = clue.strip()
        if cleaned and cleaned not in self.revealed_lore:
            self.revealed_lore.append(cleaned)
