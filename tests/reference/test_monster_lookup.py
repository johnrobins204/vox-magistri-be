"""SPEC-0018 WP-6: /monster name matching (T-17 to T-20) and real-catalog checks."""

import json

import pytest

from app.reference.creature_lookup import CreatureLookupError, find_creature
from app.reference.creatures import CREATURES_PATH, Creature
from tests.fixtures.creature_fixtures import make_creature


@pytest.fixture(scope="module")
def shipped():
    with CREATURES_PATH.open(encoding="utf-8") as stream:
        return [
            Creature.model_validate(json.loads(line))
            for line in stream
            if line.strip()
        ]


# SPEC-0018 T-17: exact, then substring.
def test_t17_exact_then_substring():
    catalog = [make_creature("Goblin", "5e"), make_creature("Goblin Boss")]
    assert find_creature("goblin", catalog).name == "Goblin"
    assert find_creature("  GOBLIN-boss! ", catalog).name == "Goblin Boss"
    assert find_creature("boss", catalog).name == "Goblin Boss"


# SPEC-0018 T-18: several distinct names raise, listing the first 5 sorted names.
def test_t18_several_distinct_names_raise_with_five_sorted():
    colours = ["Red", "Blue", "Green", "Black", "White", "Gold", "Silver"]
    catalog = [make_creature(f"{colour} Dragon") for colour in colours]
    with pytest.raises(CreatureLookupError, match="matches several monsters") as info:
        find_creature("dragon", catalog)
    assert str(info.value).endswith(
        "Black Dragon, Blue Dragon, Gold Dragon, Green Dragon, Red Dragon. Use a more exact name."
    )


# SPEC-0018 T-19: edition tie-break and the 2014/2024 token.
def test_t19_editions_prefer_5_5e_and_honour_year_token():
    catalog = [make_creature("Goblin", "5e"), make_creature("Goblin", "5.5e")]
    assert find_creature("goblin", catalog).edition == "5.5e"
    assert find_creature("goblin 2014", catalog).edition == "5e"
    assert find_creature("goblin 2024", catalog).edition == "5.5e"
    assert find_creature("goblin 2014", [make_creature("Goblin", "5.5e")]) is None


def test_t19_tie_break_then_non_third_party_then_lowest_id():
    catalog = [
        make_creature("Ogre", "5.5e", id="ogre-b"),
        make_creature("Ogre", "5.5e", id="ogre-a", third_party=True),
        make_creature("Ogre", "5.5e", id="ogre-c"),
    ]
    assert find_creature("ogre", catalog).id == "ogre-b"


# SPEC-0018 T-20: near-typo suggestions (at most 3) and true misses.
def test_t20_near_typo_suggests_at_most_three_names():
    catalog = [
        make_creature("Goblin"),
        make_creature("Goblins"),
        make_creature("Goblim"),
        make_creature("Goblan"),
    ]
    with pytest.raises(CreatureLookupError) as info:
        find_creature("gobln", catalog)
    message = str(info.value)
    assert message.startswith('No SRD monster named "gobln". Did you mean: Goblin')
    suggested = message.split("Did you mean: ", 1)[1].rstrip("?").split(", ")
    assert 1 <= len(suggested) <= 3


def test_t20_true_miss_and_empty_inputs_return_none():
    catalog = [make_creature("Goblin")]
    assert find_creature("Zorbax the Unknowable", catalog) is None
    assert find_creature("goblin", []) is None
    assert find_creature("gobln", []) is None
    assert find_creature("   ", catalog) is None


# Real shipped catalog: validate lookup semantics, not generated IDs.

def test_real_exact_name_and_edition_duplicates(shipped):
    creature = find_creature("aboleth", shipped)
    assert creature.name == "Aboleth"
    assert creature.edition == "5.5e"
    assert creature.document_key == "srd-2024"

    creature_2014 = find_creature("aboleth 2014", shipped)
    assert creature_2014.name == "Aboleth"
    assert creature_2014.edition == "5e"
    assert creature_2014.document_key == "srd-2014"

    creature_2024 = find_creature("aboleth 2024", shipped)
    assert creature_2024.name == "Aboleth"
    assert creature_2024.edition == "5.5e"
    assert creature_2024.document_key == "srd-2024"

    dragon = find_creature("ancient red dragon", shipped)
    assert dragon.name == "Ancient Red Dragon"
    assert dragon.edition == "5.5e"
    assert dragon.document_key == "srd-2024"

    dragon_2014 = find_creature("ancient red dragon 2014", shipped)
    assert dragon_2014.name == "Ancient Red Dragon"
    assert dragon_2014.edition == "5e"
    assert dragon_2014.document_key == "srd-2014"


def test_real_goblin_only_exists_as_5e(shipped):
    creature = find_creature("goblin", shipped)
    assert creature.name == "Goblin"
    assert creature.edition == "5e"
    assert creature.document_key == "srd-2014"

    creature_2014 = find_creature("goblin 2014", shipped)
    assert creature_2014.name == "Goblin"
    assert creature_2014.edition == "5e"
    assert creature_2014.document_key == "srd-2014"

    with pytest.raises(CreatureLookupError, match="matches several monsters") as info:
        find_creature("goblin 2024", shipped)

    assert str(info.value).startswith(
        '"goblin 2024" matches several monsters: Goblin Boss, Goblin Minion, Goblin Warrior, '
        "Hobgoblin Captain, Hobgoblin Warrior."
    )


def test_real_near_typo_and_miss(shipped):
    with pytest.raises(CreatureLookupError) as info:
        find_creature("abolth", shipped)

    assert str(info.value) == (
        'No SRD monster named "abolth". Did you mean: Aboleth?'
    )

    assert find_creature("zorblaxian", shipped) is None


def test_real_parentheses_and_commas_normalize(shipped):
    drow = find_creature("elf, drow", shipped)
    assert drow.name == "Elf, Drow"

    normalized = find_creature("Elf Drow", shipped)
    assert normalized.name == drow.name

    diseased_rat = find_creature("giant rat (diseased)", shipped)
    assert diseased_rat.name == "Giant Rat (Diseased)"

    giant_rat = find_creature("giant rat", shipped)
    assert giant_rat.name == "Giant Rat"
    assert giant_rat.edition == "5.5e"
    assert giant_rat.document_key == "srd-2024"

    giant_rat_2014 = find_creature("giant rat 2014", shipped)
    assert giant_rat_2014.name == "Giant Rat"
    assert giant_rat_2014.edition == "5e"
    assert giant_rat_2014.document_key == "srd-2014"


def test_real_same_creature_under_two_spellings_is_ambiguous(shipped):
    with pytest.raises(CreatureLookupError, match="matches several monsters") as info:
        find_creature("svirfneblin", shipped)

    assert (
        "Deep Gnome (Svirfneblin), Gnome, Deep (Svirfneblin)"
        in str(info.value)
    )
