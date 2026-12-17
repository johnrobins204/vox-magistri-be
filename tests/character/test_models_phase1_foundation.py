import ast
from decimal import Decimal
from pathlib import Path
from typing import Any

import pytest
from pydantic import BaseModel, ValidationError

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
from app.models.action_economy.actors import NPCProfile
from app.models.character.proficiencies import CharacterProficiencies
from app.models.character.progression import CharacterProgression
from app.models.character.skills import CharacterSkills
from app.models.character.spellcasting import SpellcastingProfile


def test_ability_modifier_math():
    assert ability_modifier(10) == 0
    assert ability_modifier(11) == 0
    assert ability_modifier(8) == -1
    assert ability_modifier(1) == -5
    assert ability_modifier(18) == 4
    scores = AbilityScores(strength=16, dexterity=8)
    assert scores.modifier("strength") == 3
    assert scores.modifier("dexterity") == -1


def test_currency_purse_add_preserves_unspecified_denominations():
    purse = CurrencyPurse()

    purse.add(gp=15)

    assert purse.cp == 0
    assert purse.sp == 0
    assert purse.ep == 0
    assert purse.gp == 15
    assert purse.pp == 0


def test_currency_purse_add_zero_defaults_do_not_change_balances():
    purse = CurrencyPurse()

    before = (
        purse.cp,
        purse.sp,
        purse.ep,
        purse.gp,
        purse.pp,
    )

    purse.add()

    after = (
        purse.cp,
        purse.sp,
        purse.ep,
        purse.gp,
        purse.pp,
    )

    assert after == before


def test_canonical_character_model_ownership_surfaces_are_structurally_stable():
    concrete_submodels = {
        "identity",
        "proficiencies",
        "hit_points",
        "abilities",
        "treasure",
        "inventory",
        "economy_profile",
        "spellcasting",
        "progression",
        "skills",
    }
    annotations = {name: Character.model_fields[name].annotation for name in concrete_submodels}
    assert all(annotation is not Any for annotation in annotations.values())
    assert all(
        isinstance(annotation, type) and issubclass(annotation, BaseModel)
        for annotation in annotations.values()
    )
    assert annotations["abilities"] is AbilityScores
    assert NPCProfile.model_fields["abilities"].annotation is AbilityScores
    assert annotations["spellcasting"] is SpellcastingProfile
    assert annotations["progression"] is CharacterProgression
    assert annotations["proficiencies"] is CharacterProficiencies
    assert annotations["skills"] is CharacterSkills
    assert AbilityScores.__module__ == "app.models.character.ability"

    root = Path(__file__).parents[2]
    consumers = (
        root / "app/models/character/character.py",
        root / "app/models/action_economy/actors.py",
        root / "app/intelligence/character_mods.py",
    )
    for path in consumers:
        tree = ast.parse(path.read_text())
        assert not any(
            isinstance(node, ast.ClassDef) and node.name == "AbilityScores"
            for node in ast.walk(tree)
        )
        assert not any(
            isinstance(node, ast.ImportFrom) and node.module == "app.reference.creatures"
            for node in ast.walk(tree)
        )
        assert not any(
            isinstance(node, ast.ImportFrom)
            and any(alias.name == "AbilityScores" and alias.asname for alias in node.names)
            for node in ast.walk(tree)
        )


def test_mutable_assignment_validation_enforced():
    char = Character(
        identity={"name": "Kaelen"},
        progression={"classes": [{"class_slug": "fighter", "level": 3}]},
        hit_points={"current": 24, "maximum": 28},
        ac=14,
    )
    char.ac = 16
    assert char.ac == 16

    with pytest.raises(ValidationError):
        char.progression.classes[0].level = 25

    with pytest.raises(ValidationError):
        char.abilities.strength = -1

    with pytest.raises(ValidationError):
        char.unknown_field = "boom"  # type: ignore[attr-defined]


def test_character_damage_heal_and_temp_hp():
    char = Character(
        identity={"name": "Kaelen"},
        hit_points={"current": 24, "maximum": 28},
    )
    assert char.grant_temp_hp(5) == 5
    assert char.grant_temp_hp(3) == 5
    assert char.hit_points.temporary == 5

    actual_loss = char.take_damage(8)
    assert char.hit_points.temporary == 0
    assert actual_loss == 3
    assert char.hit_points.current == 21

    healed = char.heal(10)
    assert healed == 7
    assert char.hit_points.current == 28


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
        identity={"name": "Lyra", "species_slug": "elf", "appearance": "High Elf"},
        progression={"classes": [{"class_slug": "wizard", "level": 5}]},
        hit_points={"current": 22, "maximum": 26},
        ac=13,
        abilities=AbilityScores(intelligence=18, dexterity=14),
        conditions=["Mage Armor"],
    )
    char.treasure.purse.add(gp=15)

    payload = char.to_session_payload()
    restored = Character.from_session_payload(payload)
    assert restored.id == char.id
    assert restored.abilities.intelligence == 18
    assert restored.treasure.purse.gp == 15

    doc = char.to_portable_document()
    assert doc["character"]["identity"]["species_slug"] == "elf"
    assert doc["character"]["hitPoints"]["current"] == 22
    assert doc["character"]["progression"]["classes"][0]["level"] == 5

    from_doc = Character.from_portable_document(doc)
    assert from_doc.identity.name == "Lyra"
    assert from_doc.hit_points.current == 22
    assert from_doc.progression.total_level == 5
    assert from_doc.treasure.purse.gp == 15

    party = Party(name="The Silver Standard")
    party.add_member(char.id)
    party.treasure.add_coins(Currency.PP, 10)
    party_restored = Party.model_validate(party.model_dump(mode="json"))
    assert party_restored.member_ids == [char.id]
    assert party_restored.treasure.purse.pp == 10
