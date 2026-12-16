import pytest
from pydantic import ValidationError

from app.models.base import DomainInvariantError
from app.models.character.spellcasting import KnownSpell, SpellcastingProfile, SpellSlotPool
from app.rules.spellcasting import spell_attack_bonus, spell_save_dc


def test_spell_slot_pool_expenditure_and_restoration() -> None:
    pool = SpellSlotPool(slot_level=3, max_slots=2)

    pool.expend()
    assert pool.remaining == 1

    pool.restore_all()
    assert pool.remaining == 2


def test_spell_slot_pool_rejects_impossible_used_count() -> None:
    with pytest.raises(ValidationError):
        SpellSlotPool(slot_level=1, max_slots=1, used_slots=2)


def test_spellcasting_profile_exposes_known_spell_state() -> None:
    profile = SpellcastingProfile(
        slots={1: SpellSlotPool(slot_level=1, max_slots=2)},
        spells=[KnownSpell(spell_slug="magic-missile", prepared=True)],
    )

    profile.cast_with_slot(1)

    assert profile.slots[1].remaining == 1
    assert profile.spells[0].prepared is True


def test_spellcasting_profile_rejects_duplicate_spells() -> None:
    with pytest.raises(ValidationError):
        SpellcastingProfile(
            spells=[
                KnownSpell(spell_slug="magic-missile"),
                KnownSpell(spell_slug="magic-missile"),
            ]
        )


def test_spellcasting_profile_rejects_mismatched_slot_key() -> None:
    with pytest.raises(ValidationError):
        SpellcastingProfile(slots={2: SpellSlotPool(slot_level=1, max_slots=1)})


def test_set_slot_max_rejects_reducing_below_used_slots() -> None:
    profile = SpellcastingProfile(slots={1: SpellSlotPool(slot_level=1, max_slots=2, used_slots=2)})

    with pytest.raises(DomainInvariantError, match="below already-used slots"):
        profile.set_slot_max(1, 1)


def test_spellcasting_rules_are_pure_calculations() -> None:
    assert spell_save_dc(4, 3, 1) == 16
    assert spell_attack_bonus(4, 3, 1) == 8
