from __future__ import annotations

from pydantic import Field

from app.models.inventory.base import InventoryItemBase
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁQuestItemǁrecord_clue__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class QuestItem(InventoryItemBase):
    """Plot-critical or key narrative item tracked across the campaign."""

    quest_slug: str = ""
    origin_location: str = ""
    is_key_item: bool = True
    revealed_lore: list[str] = Field(default_factory=list)
    handed_over_to: str = ""

    @_mutmut_mutated(mutants_xǁQuestItemǁrecord_clue__mutmut)
    def record_clue(self, clue: str) -> None:
        cleaned = clue.strip()
        if cleaned and cleaned not in self.revealed_lore:
            self.revealed_lore.append(cleaned)

    def xǁQuestItemǁrecord_clue__mutmut_orig(self, clue: str) -> None:
        cleaned = clue.strip()
        if cleaned and cleaned not in self.revealed_lore:
            self.revealed_lore.append(cleaned)

    def xǁQuestItemǁrecord_clue__mutmut_1(self, clue: str) -> None:
        cleaned = None
        if cleaned and cleaned not in self.revealed_lore:
            self.revealed_lore.append(cleaned)

    def xǁQuestItemǁrecord_clue__mutmut_2(self, clue: str) -> None:
        cleaned = clue.strip()
        if cleaned or cleaned not in self.revealed_lore:
            self.revealed_lore.append(cleaned)

    def xǁQuestItemǁrecord_clue__mutmut_3(self, clue: str) -> None:
        cleaned = clue.strip()
        if cleaned and cleaned in self.revealed_lore:
            self.revealed_lore.append(cleaned)

    def xǁQuestItemǁrecord_clue__mutmut_4(self, clue: str) -> None:
        cleaned = clue.strip()
        if cleaned and cleaned not in self.revealed_lore:
            self.revealed_lore.append(None)

mutants_xǁQuestItemǁrecord_clue__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(QuestItem, 'xǁQuestItemǁrecord_clue__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁQuestItemǁrecord_clue__mutmut['xǁQuestItemǁrecord_clue__mutmut_1'] = _mutmut_get_class_attribute(QuestItem, 'xǁQuestItemǁrecord_clue__mutmut_1') # type: ignore # mutmut generated
mutants_xǁQuestItemǁrecord_clue__mutmut['xǁQuestItemǁrecord_clue__mutmut_2'] = _mutmut_get_class_attribute(QuestItem, 'xǁQuestItemǁrecord_clue__mutmut_2') # type: ignore # mutmut generated
mutants_xǁQuestItemǁrecord_clue__mutmut['xǁQuestItemǁrecord_clue__mutmut_3'] = _mutmut_get_class_attribute(QuestItem, 'xǁQuestItemǁrecord_clue__mutmut_3') # type: ignore # mutmut generated
mutants_xǁQuestItemǁrecord_clue__mutmut['xǁQuestItemǁrecord_clue__mutmut_4'] = _mutmut_get_class_attribute(QuestItem, 'xǁQuestItemǁrecord_clue__mutmut_4') # type: ignore # mutmut generated
