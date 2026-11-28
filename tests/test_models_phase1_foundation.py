from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.models import (
    AbilityScores,
    Character,
    Currency,
    CurrencyPurse,
    DomainInvariantError,
    Party,
    Treasure,
    ValuablesCategory,
    ValuablesEntry,
    ability_modifier,
)


def test_ability_modifier_math():
    assert ability_modifier(10) == 0
    assert ability_modifier(11) == 0
    assert ability_modifier(8) == -1
    assert ability_modifier(1) == -5
    assert ability_modifier(18) == 4
    scores = AbilityScores(STR=16, DEX=8)
    assert scores.modifier("STR") == 3
    assert scores.modifier("DEX") == -1


def test_mutable_assignment_validation_enforced():
    char = Character(name="Kaelen", level=3, hp_current=24, hp_max=28, ac=14)
    char.ac = 16
    assert char.ac == 16

    with pytest.raises(ValidationError):
        char.level = 25

    with pytest.raises(ValidationError):
        char.abilities.STR = 0

    with pytest.raises(ValidationError):
        char.unknown_field = "boom"  # type: ignore[attr-defined]


def test_character_damage_heal_and_temp_hp():
    char = Character(name="Kaelen", hp_current=24, hp_max=28)
    assert char.grant_temp_hp(5) == 5
    assert char.grant_temp_hp(3) == 5
    assert char.temp_hp == 5

    actual_loss = char.take_damage(8)
    assert char.temp_hp == 0
    assert actual_loss == 3
    assert char.hp_current == 21

    healed = char.heal(10)
    assert healed == 7
    assert char.hp_current == 28


def test_currency_purse_conversion_and_spending():
    purse = CurrencyPurse(gp=2)
    assert purse.total_cp == 200
    assert purse.total_gp == Decimal("2")

    purse.spend_cp(25)
    assert (purse.gp, purse.sp, purse.cp) == (1, 7, 5)
    assert purse.total_cp == 175

    with pytest.raises(DomainInvariantError):
        purse.spend_cp(500)


def test_treasure_totals_and_weight():
    stash = Treasure(
        purse=CurrencyPurse(gp=50, pp=5),
        valuables=[
            ValuablesEntry(
                name="Star Ruby",
                category=ValuablesCategory.GEM,
                unit_value_gp=Decimal("100"),
                quantity=2,
                unit_weight_lb=Decimal("0.05"),
            )
        ],
    )
    assert stash.total_coin_count == 55
    assert stash.coin_weight_lb == Decimal("1.1")
    assert stash.coins_in_gp == Decimal("100")
    assert stash.valuables_in_gp == Decimal("200")
    assert stash.total_value_gp == Decimal("300")
    assert stash.total_weight_lb == Decimal("1.2")


def test_character_and_party_storage_roundtrip():
    char = Character(
        name="Lyra",
        lineage="High Elf",
        species_id="elf",
        char_class="Wizard",
        level=5,
        hp_current=22,
        hp_max=26,
        ac=13,
        abilities=AbilityScores(INT=18, DEX=14),
        conditions=["Mage Armor"],
    )
    char.treasure.purse.add(gp=15)

    payload = char.to_session_payload()
    restored = Character.from_session_payload(payload)
    assert restored.id == char.id
    assert restored.abilities.INT == 18
    assert restored.treasure.purse.gp == 15

    doc = char.to_portable_document()
    from_doc = Character.from_portable_document(doc)
    assert from_doc.name == "Lyra"
    assert from_doc.treasure.purse.gp == 15

    party = Party(name="The Silver Standard")
    party.add_member(char.id)
    party.treasure.add_coins(Currency.PP, 10)
    party_restored = Party.model_validate(party.model_dump(mode="json"))
    assert party_restored.member_ids == [char.id]
    assert party_restored.treasure.purse.pp == 10
