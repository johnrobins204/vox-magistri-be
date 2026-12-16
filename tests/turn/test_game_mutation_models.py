import pytest
from pydantic import TypeAdapter, ValidationError

from app.schemas.mutations import CharacterMutation


@pytest.mark.parametrize(
    "payload",
    [
        {"kind": "damage", "amount": 1},
        {"kind": "heal", "amount": 1},
        {"kind": "temp_hp", "amount": 1},
        {"kind": "condition_add", "condition": "Blessed"},
        {"kind": "condition_remove", "condition": "Blessed"},
        {"kind": "level_up", "class_slug": "fighter", "subclass_slug": "champion"},
    ],
)
def test_known_mutation_variants_are_closed(payload):
    command = TypeAdapter(CharacterMutation).validate_python(payload)
    assert command.model_fields_set == set(payload)


@pytest.mark.parametrize(
    "payload",
    [
        {"kind": "unknown", "amount": 1},
        {"kind": "damage", "amount": 0},
        {"kind": "damage", "amount": -1},
        {"kind": "damage", "amount": 1, "extra": True},
        {"kind": "heal", "amount": None},
        {"kind": "temp_hp", "amount": 1000},
        {"kind": "condition_add", "condition": ""},
        {"kind": "condition_add", "condition": "x" * 41},
        {"kind": "level_up", "class_slug": "Bad Slug"},
        {"kind": "level_up", "class_slug": "fighter", "subclass_slug": None},
    ],
)
def test_broad_or_malformed_mutations_are_rejected(payload):
    with pytest.raises(ValidationError):
        TypeAdapter(CharacterMutation).validate_python(payload)
