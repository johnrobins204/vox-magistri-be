"""Strict canonical character contract on POST /api/v1/sessions (SPEC-0060 WP-4)."""

import copy
import json

import pytest

from app.deps import get_session_store
from app.models.character.character import Character
from tests.fixtures.session_helpers import AUTH


def _character(**changes):
    value = {
        "id": "hero-1",
        "identity": {"name": "Aria", "species_slug": "elf"},
        "hit_points": {"current": 24, "maximum": 28},
        "ac": 14,
        "abilities": {
            "strength": 12,
            "dexterity": 16,
            "constitution": 13,
            "intelligence": 11,
            "wisdom": 15,
            "charisma": 10,
        },
        "conditions": ["Blessed"],
        "spellcasting": {
            "spellcasting_ability": "wisdom",
            "slots": {
                "1": {
                    "slot_level": 1,
                    "max_slots": 2,
                    "used_slots": 1,
                }
            },
            "spells": [{"spell_slug": "cure-wounds", "prepared": True}],
        },
        "economy_profile": {
            "resources": {
                "features": {
                    "second-wind": {
                        "remaining": 1,
                        "maximum": 1,
                        "recharge_on": "short_rest",
                    }
                }
            }
        },
    }
    value.update(changes)
    return value


def _post(client, body):
    return client.post("/api/v1/sessions", json=body, headers=AUTH)


def _session_count():
    return get_session_store()._conn.execute("SELECT COUNT(*) FROM sessions").fetchone()[0]


def _without_updated_at(value):
    if isinstance(value, dict):
        return {
            key: _without_updated_at(item) for key, item in value.items() if key != "updated_at"
        }
    if isinstance(value, list):
        return [_without_updated_at(item) for item in value]
    return value


def test_no_body_or_null_character_creates_bare_session(client):
    for body in (None, {}, {"character": None}):
        response = (
            client.post("/api/v1/sessions", headers=AUTH) if body is None else _post(client, body)
        )
        assert response.status_code == 201
        assert get_session_store().get_character(response.json()["session_id"]) is None
        with get_session_store()._db.read() as conn:
            assert conn.execute("SELECT COUNT(*) FROM session_characters").fetchone()[0] == 0
            assert conn.execute("SELECT COUNT(*) FROM characters").fetchone()[0] == 0


def test_canonical_character_is_validated_defaulted_and_stored_without_echo(client):
    response = _post(client, {"character": _character()})
    assert response.status_code == 201
    assert set(response.json()) == {"session_id", "capabilities"}

    expected = Character.model_validate(_character()).model_dump(mode="json")
    stored = get_session_store().get_character(response.json()["session_id"])
    assert stored["identity"]["name"] == expected["identity"]["name"]
    assert _without_updated_at(stored) == _without_updated_at(expected)
    with get_session_store()._db.read() as conn:
        session = conn.execute(
            "SELECT character FROM sessions WHERE id = ?",
            (response.json()["session_id"],),
        ).fetchone()
        canonical = conn.execute("SELECT data FROM characters WHERE id = 'hero-1'").fetchone()
        link = conn.execute(
            "SELECT character_id FROM session_characters WHERE session_id = ?",
            (response.json()["session_id"],),
        ).fetchone()
    assert session["character"] is None
    assert json.loads(canonical["data"]) == stored
    assert link["character_id"] == "hero-1"


@pytest.mark.parametrize(
    "old_field",
    [
        {"name": "Aria"},
        {"lineage": "elf"},
        {"species_id": "elf"},
        {"char_class": "ranger"},
        {"level": 3},
        {"hp_current": 24},
        {"hp_max": 28},
        {"checks_and_saves": {}},
        {"actor_economy": {}},
    ],
)
def test_old_character_fields_are_rejected_without_creating_session(client, old_field):
    before = _session_count()
    response = _post(client, {"character": {**_character(), **old_field}})
    assert response.status_code == 422
    assert _session_count() == before
    with get_session_store()._db.read() as conn:
        assert conn.execute("SELECT COUNT(*) FROM characters").fetchone()[0] == 0
        assert conn.execute("SELECT COUNT(*) FROM session_characters").fetchone()[0] == 0


@pytest.mark.parametrize(
    "replacement",
    [
        {
            "abilities": {
                "STR": 12,
                "DEX": 16,
                "CON": 13,
                "INT": 11,
                "WIS": 15,
                "CHA": 10,
            }
        },
        {"spellcasting": {"slots_current": {"level_1": 1}}},
        {"spellcasting": {"known_spells": ["cure-wounds"]}},
        {"spellcasting": {"prepared_spells": ["cure-wounds"]}},
        {"economy_profile": {"inventory_charges": {"wand": 2}}},
        {"economy_profile": {"resources": {"features": {"rage": {"remaining": 1, "max": 1}}}}},
    ],
)
def test_removed_nested_shapes_are_rejected(client, replacement):
    character = copy.deepcopy(_character())
    character.update(replacement)
    assert _post(client, {"character": character}).status_code == 422


def test_unknown_body_key_is_rejected(client):
    assert _post(client, {"character": _character(), "extra": True}).status_code == 422


def test_invalid_character_never_partially_creates_session(client):
    before = _session_count()
    invalid = _character()
    invalid["hit_points"]["current"] = -1

    assert _post(client, {"character": invalid}).status_code == 422
    assert _session_count() == before
