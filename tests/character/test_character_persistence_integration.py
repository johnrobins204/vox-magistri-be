"""End-to-end canonical character persistence regression coverage (SPEC-0069 WP-4)."""

import ast
import json
import re
from pathlib import Path

from fastapi.testclient import TestClient

from app.factory import create_app
from app.intelligence.character_mods import require_character
from app.models.character.character import Character
from app.repos import SqliteSessionStore
from app.schemas.action_economy import ActionEconomyPlan
from app.schemas.mutations import DamageCommand
from app.services.action_economy.action_economy_service import ActionEconomyService
from app.services.build_services import build_services
from app.services.encounter_service import EncounterService
from app.services.game_mutation_service import GameMutationService
from app.services.opening_narration import build_opening_narration_prompt
from tests.fixtures.session_helpers import AUTH

ROOT = Path(__file__).resolve().parents[2]


def _character() -> dict:
    return Character.model_validate(
        {
            "id": "hero-aria",
            "identity": {"name": "Aria"},
            "hit_points": {
                "current": 10,
                "maximum": 20,
                "temporary": 0,
            },
            "conditions": ["Blessed"],
        }
    ).model_dump(mode="json")


def _app(store: SqliteSessionStore):
    return create_app(
        services=build_services(
            {"session": store, "world": None},
            enable_tool_discovery=False,
        )
    )


def test_canonical_character_survives_api_mutation_and_file_reopen(tmp_path):
    path = str(tmp_path / "characters.db")
    store = SqliteSessionStore(path)
    with TestClient(_app(store)) as client:
        created = client.post(
            "/api/v1/sessions",
            json={"character": _character()},
            headers=AUTH,
        )
        assert created.status_code == 201
        session_id = created.json()["session_id"]

        mutated = client.post(
            f"/api/v1/sessions/{session_id}/mutations",
            json={"kind": "damage", "amount": 3},
            headers=AUTH,
        )
        assert mutated.status_code == 200
        assert mutated.json()["character"]["hit_points"]["current"] == 7
    store.close()

    reopened = SqliteSessionStore(path)
    try:
        with reopened._db.transaction() as conn:
            conn.execute(
                "UPDATE sessions SET character = ? WHERE id = ?",
                (json.dumps({"id": "hero-aria", "identity": {"name": "Legacy"}}), session_id),
            )

        with TestClient(_app(reopened)) as client:
            item = client.get("/api/v1/characters/hero-aria", headers=AUTH)
            listing = client.get("/api/v1/characters", headers=AUTH)

        assert item.status_code == 200
        assert item.json()["identity"]["name"] == "Aria"
        assert item.json()["hit_points"]["current"] == 7
        assert listing.status_code == 200
        assert [value["id"] for value in listing.json()["characters"]] == ["hero-aria"]
    finally:
        reopened.close()

    consumer = SqliteSessionStore(path)
    try:
        assert consumer.get_character(session_id)["hit_points"]["current"] == 7
        assert "Aria" in build_opening_narration_prompt(
            consumer.get_character(session_id) or {},
            [],
        )
        assert (
            require_character({"store": consumer, "session_id": session_id}).hit_points.current == 7
        )

        encounter_service = EncounterService(consumer)
        encounter = encounter_service.start(
            session_id,
            [
                {
                    "id": "aria",
                    "name": "Aria",
                    "side": "player",
                    "initiative": 15,
                    "hp_current": 1,
                    "hp_max": 1,
                    "character_link": True,
                }
            ],
        )
        assert encounter["participants"][0]["hp_current"] == 7

        prepared_mutation = GameMutationService(consumer).prepare(
            session_id,
            DamageCommand(amount=1),
        )
        assert prepared_mutation["character"]["hit_points"]["current"] == 6

        economy = ActionEconomyService(store=consumer).prepare_plan(
            session_id,
            ActionEconomyPlan(
                actor_id="aria",
                ruleset="5.5e",
                steps=[{"kind": "move", "distance_feet": 5}],
            ),
        )
        assert economy.character is not None
        assert economy.character.hit_points.current == 7
    finally:
        consumer.close()


def test_portable_document_round_trips_without_persisting_its_envelope():
    original = Character.model_validate(_character())
    portable = original.to_portable_document(
        revision=3,
        created_at="2026-12-12T12:00:00+00:00",
        modified_at="2026-12-12T13:00:00+00:00",
    )
    restored = Character.from_portable_document(portable)
    assert restored.model_dump(mode="json") == original.model_dump(mode="json")

    store = SqliteSessionStore(":memory:")
    try:
        store.create_session("portable", restored.model_dump(mode="json"))
        with store._db.read() as conn:
            stored = json.loads(
                conn.execute(
                    "SELECT data FROM characters WHERE id = ?",
                    (original.id,),
                ).fetchone()["data"]
            )
        assert stored == original.model_dump(mode="json")
        assert not {"format", "formatVersion", "revision"} & stored.keys()
    finally:
        store.close()


def test_runtime_sql_never_uses_legacy_session_character_as_authority():
    violations: list[str] = []
    for path in sorted((ROOT / "app").rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        backfill_lines = {
            child.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
            and node.name == "_backfill_session_characters"
            for child in ast.walk(node)
            if isinstance(child, ast.Constant) and isinstance(child.value, str)
        }
        for node in ast.walk(tree):
            if not isinstance(node, ast.Constant) or not isinstance(node.value, str):
                continue
            if node.lineno in backfill_lines:
                continue
            sql = " ".join(node.value.split()).lower()
            accesses_session_character = (
                re.search(r"\bselect\b.*\bcharacter\b.*\bfrom\s+sessions\b", sql)
                or re.search(r"\bupdate\s+sessions\s+set\b.*\bcharacter\b", sql)
                or re.search(r"\binsert\s+into\s+sessions\b.*\bcharacter\b", sql)
            )
            if accesses_session_character:
                violations.append(f"{path.relative_to(ROOT)}:{node.lineno}")

    assert violations == []
