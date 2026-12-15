"""Characterization tests for repository helper behavior and ownership."""

import importlib
import json
from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from app.repos.repo_helpers import (
    audit_from_row,
    build_entity_list_query,
    build_session_state_update,
    build_update,
    committed_turn_display_from_row,
    committed_turn_from_row,
    deepcopy_json,
    entity_from_row,
    merge_message_meta,
    message_from_row,
    note_from_row,
    parse_ts,
    prepare_character,
    prepare_commit_message_bundle,
    prepare_economy,
    prepare_encounter,
    prepare_entity_updates,
    prepare_message_revision,
    prepare_note_updates,
    prepare_turn_commit_identity,
    prepare_turn_draft_update,
    sqlite_path,
    validate_audit,
    validate_audit_target,
    validate_committed_turn_display,
    validated_turn_draft,
)
from app.schemas.turn import TurnDraft, TurnDraftValidation


@pytest.mark.parametrize("module_name", ["db", "sessions", "messages", "turns", "world"])
def test_repository_modules_import_from_owned_helper_package(module_name: str):
    module = importlib.import_module(f"app.repos.{module_name}")

    assert module.__name__ == f"app.repos.{module_name}"


def test_deepcopy_json_returns_fresh_nested_values():
    original = {"nested": {"items": [{"value": 1}]}}

    copied = deepcopy_json(original)
    repeated = deepcopy_json(original)
    copied["nested"]["items"][0]["value"] = 2

    assert repeated == {"nested": {"items": [{"value": 1}]}}
    assert original == {"nested": {"items": [{"value": 1}]}}
    assert deepcopy_json(None) is None


@pytest.mark.parametrize(("stored_canon", "expected"), [(None, True), (0, False), (1, True)])
def test_message_projection_preserves_shape_and_is_fresh(stored_canon: int | None, expected: bool):
    row = {
        "id": "message-1",
        "client_message_id": "client-1",
        "role": "user",
        "content": "hello",
        "status": "completed",
        "meta": '{"nested":{"values":[1]}}',
        "created_at": "2026-12-01T12:00:00+00:00",
        "updated_at": "2026-12-01T12:00:00",
        "canon": stored_canon,
    }

    first = message_from_row(row)
    second = message_from_row(row)
    first["meta"]["nested"]["values"].append(2)

    assert second == {
        "id": "message-1",
        "client_message_id": "client-1",
        "role": "user",
        "content": "hello",
        "status": "completed",
        "meta": {"nested": {"values": [1]}},
        "created_at": datetime(2026, 12, 1, 12, tzinfo=UTC),
        "updated_at": datetime(2026, 12, 1, 12, tzinfo=UTC),
        "canon": expected,
    }


@pytest.mark.parametrize(
    ("stored_evidence", "expected"),
    [(None, None), ('{"source":{"id":1}}', {"source": {"id": 1}})],
)
def test_entity_projection_preserves_evidence_and_is_fresh(
    stored_evidence: str | None, expected: dict | None
):
    row = {
        "id": "entity-1",
        "session_id": "session-1",
        "kind": "npc",
        "name": "Ada",
        "aliases": '["A"]',
        "notes": "",
        "status": "canon",
        "evidence": stored_evidence,
        "created_at": "2026-12-01T12:00:00+00:00",
        "updated_at": "2026-12-01T12:00:01+00:00",
    }

    first = entity_from_row(row)
    second = entity_from_row(row)
    first["aliases"].append("changed")
    if first["evidence"] is not None:
        first["evidence"]["source"]["id"] = 2

    assert second == {
        "id": "entity-1",
        "session_id": "session-1",
        "kind": "npc",
        "name": "Ada",
        "aliases": ["A"],
        "notes": "",
        "status": "canon",
        "evidence": expected,
        "created_at": datetime(2026, 12, 1, 12, tzinfo=UTC),
        "updated_at": datetime(2026, 12, 1, 12, 0, 1, tzinfo=UTC),
    }


def test_committed_turn_projection_is_fresh_and_preserves_timestamp():
    row = {
        "id": "turn-1",
        "session_id": "session-1",
        "draft_id": "draft-1",
        "revision": 2,
        "identity": "commit-1",
        "turn": '{"plan":{"steps":[{"action":"roll"}]}}',
        "committed_at": "2026-12-01T12:00:00+00:00",
    }

    first = committed_turn_from_row(row)
    second = committed_turn_from_row(row)
    first["turn"]["plan"]["steps"][0]["action"] = "changed"

    assert second == {
        "id": "turn-1",
        "session_id": "session-1",
        "draft_id": "draft-1",
        "revision": 2,
        "identity": "commit-1",
        "turn": {"plan": {"steps": [{"action": "roll"}]}},
        "committed_at": datetime(2026, 12, 1, 12, tzinfo=UTC),
    }


def test_naive_and_aware_timestamps_share_utc_semantics():
    naive = parse_ts("2026-12-01T12:00:00")
    aware = parse_ts("2026-12-01T12:00:00Z")

    assert naive.tzinfo is UTC
    assert aware.tzinfo is UTC
    assert naive.isoformat() == "2026-12-01T12:00:00+00:00"


def test_note_audit_and_committed_display_projections_are_bounded_shapes():
    note = note_from_row(
        {
            "id": "n1",
            "session_id": "s1",
            "title": "Clue",
            "content": "The door is red",
            "created_at": "2026-12-01T12:00:00",
            "updated_at": "2026-12-01T12:00:01Z",
        }
    )
    audit = audit_from_row(
        {
            "id": "a1",
            "timestamp": "2026-12-01T12:00:02",
            "source": "rest",
            "command": "damage",
            "session_id": "s1",
            "target_type": "character",
            "target_id": "c1",
            "outcome": "success",
            "reason": "applied",
        }
    )
    display = committed_turn_display_from_row(
        {
            "session_id": "s1",
            "turn_identity": "commit-1",
            "status": "display_failed",
            "narration": None,
            "display_error": "timeout",
            "retryable": 1,
            "declaration_message_id": "final-1",
            "reply_message_id": None,
        }
    )

    assert note == {
        "id": "n1",
        "session_id": "s1",
        "title": "Clue",
        "content": "The door is red",
        "created_at": datetime(2026, 12, 1, 12, tzinfo=UTC),
        "updated_at": datetime(2026, 12, 1, 12, 0, 1, tzinfo=UTC),
    }
    assert audit == {
        "id": "a1",
        "timestamp": datetime(2026, 12, 1, 12, 0, 2, tzinfo=UTC),
        "source": "rest",
        "command": "damage",
        "session_id": "s1",
        "target_type": "character",
        "target_id": "c1",
        "outcome": "success",
        "reason": "applied",
    }
    assert display == {
        "session_id": "s1",
        "turn_identity": "commit-1",
        "status": "display_failed",
        "narration": None,
        "display_error": "timeout",
        "retryable": True,
        "declaration_message_id": "final-1",
        "reply_message_id": None,
    }


def test_validated_draft_identity_and_draft_update_boundaries():
    original = TurnDraft(
        draft_id="d1",
        session_id="s1",
        revision=3,
        prompt="Move",
        plan={"actor_id": "hero", "steps": []},
    )

    validated = validated_turn_draft(original)
    assert validated.model_dump(mode="json") == original.model_dump(mode="json")
    assert validated is not original
    validated.validation.errors.append("changed")
    assert original.validation.errors == []

    updated = prepare_turn_draft_update(
        original,
        prompt=None,
        plan=None,
        validation={"valid": False, "errors": ["too risky"], "guidance": []},
    )
    assert updated.prompt == "Move"
    assert updated.plan == original.plan
    assert updated.validation.errors == ["too risky"]
    assert updated.revision == 4
    assert original.revision == 3

    explicit = prepare_turn_draft_update(
        original,
        prompt="Attack",
        plan={"actor_id": "hero", "steps": [{"kind": "action", "action_id": "attack"}]},
        validation=TurnDraftValidation(valid=True),
    )
    assert explicit.prompt == "Attack"
    assert explicit.plan.steps[0].action_id == "attack"
    assert explicit.revision == 4

    with pytest.raises(ValueError, match=".+"):
        validated_turn_draft([])
    with pytest.raises(ValidationError):
        prepare_turn_draft_update(original, prompt=None, plan=None, validation={"bad": True})


def test_commit_identity_fallback_precedence():
    assert prepare_turn_commit_identity(
        {"draft_id": "prepared-d", "revision": 2, "identity": "prepared-i"},
        None,
        None,
        None,
        "commit-i",
    ) == (
        "prepared-d",
        2,
        "prepared-i",
        {
            "draft_id": "prepared-d",
            "revision": 2,
            "identity": "prepared-i",
        },
    )
    assert (
        prepare_turn_commit_identity(
            {"draft_id": "d", "revision": 1, "commit_identity": "fallback-i"},
            None,
            None,
            None,
            "commit-i",
        )[2]
        == "fallback-i"
    )
    assert prepare_turn_commit_identity(None, None, None, None, "commit-i")[2] == "commit-i"
    explicit = prepare_turn_commit_identity(
        {"identity": "prepared-i"}, "d", 1, {"turn": 1}, "commit-i"
    )
    assert explicit[2] == {"turn": 1}


def test_character_encounter_and_economy_preparation_and_rejections():
    character, character_text = prepare_character({"id": "c1", "identity": {"name": "Aria"}})
    assert character["id"] == "c1"
    assert json.loads(character_text)["id"] == "c1"

    encounter, encounter_text = prepare_encounter({"id": "e1", "active": False, "participants": []})
    assert encounter["id"] == "e1"
    assert json.loads(encounter_text)["participants"] == []
    assert prepare_encounter(None) == (None, None)

    economy = {"currency": {"gold": 12}, "items": ["rope"]}
    prepared = prepare_economy(economy)
    prepared["currency"]["gold"] = 99
    assert economy["currency"]["gold"] == 12
    assert prepare_economy(None) is None

    for bad in (None, [], "character"):
        with pytest.raises(ValueError, match=".+"):
            prepare_character(bad)
    for bad in ([], "encounter", 3):
        with pytest.raises(ValueError, match=".+"):
            prepare_encounter(bad)
    for bad in ([], "economy", 3):
        with pytest.raises(ValueError, match=".+"):
            prepare_economy(bad)
    with pytest.raises(ValueError, match="too large"):
        prepare_economy({"blob": "x" * 65537})


def test_audit_validation_accepts_bounded_data_and_rejects_malformed_or_unknown_data():
    audit = {
        "source": "rest",
        "command": "damage",
        "target_type": "character",
        "target_id": "c1",
        "outcome": "success",
        "reason": "applied",
    }
    validate_audit(audit)
    validate_audit(None)
    with pytest.raises(ValueError, match="required"):
        validate_audit(None, required=True)
    with pytest.raises(ValueError, match="dictionary"):
        validate_audit([])

    with pytest.raises(ValueError, match="unknown"):
        validate_audit({**audit, "extra": "x"})
    with pytest.raises(ValueError, match="incomplete"):
        validate_audit({"source": "rest"})
    with pytest.raises(ValueError, match="target_id"):
        validate_audit({**audit, "target_id": "x" * 65})
    with pytest.raises(ValueError, match="source"):
        validate_audit({**audit, "source": ""})


@pytest.mark.parametrize(
    ("target_type", "target_id", "kwargs", "error"),
    [
        ("character", "foreign", {"existing_character": {"id": "c1"}}, "character target"),
        ("encounter", "foreign", {"existing_encounter": {"id": "e1"}}, "character target"),
        ("economy", "e1", {"economy_supplied": False, "economy_data": None}, "economy target"),
        ("world", "w1", {}, "unsupported"),
        ("character", "c1", {"existing_character": None}, "character target"),
    ],
)
def test_audit_target_validation_rejects_absent_foreign_and_unsupported_targets(
    target_type: str, target_id: str, kwargs: dict, error: str
):
    audit = {
        "source": "rest",
        "command": "mutate",
        "target_type": target_type,
        "target_id": target_id,
        "outcome": "success",
        "reason": "test",
    }
    defaults = {
        "existing_character": None,
        "existing_encounter": None,
        "character_supplied": False,
        "character_data": None,
        "encounter_supplied": False,
        "encounter_data": None,
        "economy_supplied": False,
        "economy_data": None,
    }
    defaults.update(kwargs)
    with pytest.raises(ValueError, match=error):
        validate_audit_target(audit, **defaults)


def test_audit_target_validation_accepts_owned_character_encounter_and_economy():
    base = {
        "source": "rest",
        "command": "mutate",
        "outcome": "success",
        "reason": "test",
    }
    defaults = {
        "existing_character": None,
        "existing_encounter": None,
        "character_supplied": False,
        "character_data": None,
        "encounter_supplied": False,
        "encounter_data": None,
        "economy_supplied": False,
        "economy_data": None,
    }
    validate_audit_target(
        {**base, "target_type": "character", "target_id": "c1"},
        **{**defaults, "character_supplied": True, "character_data": {"id": "c1"}},
    )
    validate_audit_target(
        {**base, "target_type": "encounter", "target_id": "e1"},
        **{**defaults, "encounter_supplied": True, "encounter_data": {"id": "e1"}},
    )
    validate_audit_target(
        {**base, "target_type": "economy", "target_id": "ignored"},
        **{**defaults, "economy_supplied": True, "economy_data": {"gold": 1}},
    )


def test_update_preparation_merges_metadata_and_preserves_supplied_fields():
    entity = prepare_entity_updates(
        {"aliases": ["Ada", "A"], "kind": "npc", "status": "pending", "evidence": None},
        "2026-12-01T12:00:00Z",
    )
    assert entity == {
        "aliases": '["Ada", "A"]',
        "kind": "npc",
        "status": "pending",
        "evidence": None,
        "updated_at": "2026-12-01T12:00:00Z",
    }
    assert prepare_note_updates({"title": "Clue"}, "now") == {"title": "Clue", "updated_at": "now"}

    merged, text = merge_message_meta(
        '{"existing":1,"nested":{"old":true}}',
        {"new": 2, "nested": {"new": True}},
    )
    assert merged["existing"] == 1
    assert merged["nested"] == {"new": True}
    assert json.loads(text) == merged

    content, canon, meta_text = prepare_message_revision(
        "old",
        None,
        '{"existing":1}',
        content="new",
        canon=True,
        meta={"tag": "x"},
        reason="correction",
        now="2026-12-01T12:00:00Z",
    )
    meta = json.loads(meta_text)
    assert content == "new"
    assert canon == 1
    assert meta["existing"] == 1
    assert meta["tag"] == "x"
    assert meta["revisions"] == [
        {"content": "old", "replaced_at": "2026-12-01T12:00:00Z", "reason": "correction"}
    ]

    unchanged = prepare_message_revision(
        "same",
        0,
        "{}",
        content="same",
        canon=None,
        meta=None,
        reason="unused",
        now="now",
    )
    assert unchanged == ("same", 0, "{}")


def test_sql_query_construction_matches_optional_filters_and_parameter_order():
    assert build_update({"name": "Ada", "status": "canon"}, "world_entities", "id") == (
        "UPDATE world_entities SET name = ?, status = ? WHERE id = ?",
        ["Ada", "canon"],
    )

    sql, params = build_entity_list_query("s1", "canon", "npc")
    assert "world_entities.session_id IS NULL" in sql
    assert "session_campaign_entities.session_id = ?" in sql
    assert "status = ?" in sql
    assert "kind = ?" in sql
    assert params == ["s1", "s1", "canon", "npc"]

    assert build_entity_list_query(None, None, None)[1] == []
    assert " WHERE " not in build_entity_list_query(None, None, None)[0]

    encountered, encounter_params = build_session_state_update(
        "s1", '{"revision":1}', encounter_supplied=True, encounter_text='{"id":"e1"}'
    )
    assert encountered == "UPDATE sessions SET encounter = ?, turn_draft = ? WHERE id = ?"
    assert encounter_params == ('{"id":"e1"}', '{"revision":1}', "s1")
    without_encounter, no_encounter_params = build_session_state_update(
        "s1", '{"revision":1}', encounter_supplied=False, encounter_text='{"id":"ignored"}'
    )
    assert without_encounter == "UPDATE sessions SET turn_draft = ? WHERE id = ?"
    assert no_encounter_params == ('{"revision":1}', "s1")


def test_committed_turn_bundle_defaults_explicit_values_and_isolated_effects():
    prepared = {
        "prompt": "I strike",
        "plan": {"actor_id": "hero", "steps": [{"kind": "action", "action_id": "attack"}]},
        "outcomes": [{"kind": "hit"}],
        "tool_results": [
            {
                "result": {
                    "meta": {
                        "committed_effect": {"target": "orc", "damage": 5},
                    }
                }
            },
            {"result": {"meta": {"committed_effect": {"target": "orc", "damage": 5}}}},
        ],
    }
    audit = {
        "source": "turn",
        "command": "commit",
        "target_type": "character",
        "target_id": "c1",
        "outcome": "success",
        "reason": "committed",
        "timestamp": datetime(2026, 12, 1, 12, tzinfo=UTC),
    }

    bundle = prepare_commit_message_bundle(
        "s1",
        "identity-1",
        None,
        None,
        prepared,
        turn_id="turn-1",
        draft_id="d1",
        revision=2,
        prompt="fallback",
        plan={"steps": []},
        character={"id": "c1"},
        encounter=None,
        economy={"gold": 3},
        audit=audit,
    )
    assert bundle["content"] == "I strike"
    assert bundle["final_id"] == "turn-final-8d9ecaa7f8a03dbc5f14679c"
    assert bundle["receipt_id"] == "turn-receipt-8d9ecaa7f8a03dbc5f14679c"
    assert bundle["receipt_content"] == "Committed turn identity-1: mechanical receipt"
    assert bundle["receipt_identity"] == "receipt:identity-1"
    assert bundle["final_meta"] == {
        "kind": "narrative",
        "turn_identity": "identity-1",
        "final_intent": True,
    }
    resolution = bundle["evidence"]["resolution"]
    assert resolution == {
        "turn_id": "turn-1",
        "draft_id": "d1",
        "revision": 2,
        "turn_identity": "identity-1",
        "receipt_id": "turn-receipt-8d9ecaa7f8a03dbc5f14679c",
        "receipt_identity": "receipt:identity-1",
        "prompt": "I strike",
        "plan": prepared["plan"],
        "normalized_plan": prepared["plan"],
        "outcomes": prepared["outcomes"],
        "tool_results": prepared["tool_results"],
        "committed_effects": [{"target": "orc", "damage": 5}],
        "character": {"id": "c1"},
        "encounter": None,
        "economy": {"gold": 3},
        "audit": {**audit, "timestamp": "2026-12-01T12:00:00+00:00"},
    }
    assert bundle["receipt_meta"] == {
        "kind": "admin",
        "turn_identity": "identity-1",
        "receipt": True,
        "receipt_identity": "receipt:identity-1",
        "evidence": bundle["evidence"],
    }
    resolution["plan"]["steps"].clear()
    assert prepared["plan"]["steps"]
    assert resolution["normalized_plan"]["steps"]
    assert bundle["receipt_meta"]["evidence"]["resolution"]["plan"]["steps"]

    explicit = prepare_commit_message_bundle(
        "s1",
        "identity-2",
        {"content": "Declared", "meta": {"ignored": True}},
        {
            "identity": "receipt-explicit",
            "evidence": {"roll": 20},
            "content": "Receipt",
        },
        prepared,
        turn_id="turn-2",
        draft_id="d2",
        revision=3,
        prompt="fallback",
        plan={},
        character=None,
        encounter={"id": "e1"},
        economy=None,
        audit=None,
    )
    assert explicit["content"] == "Declared"
    assert explicit["receipt_content"] == "Receipt"
    assert explicit["receipt_identity"] == "receipt-explicit"
    assert explicit["evidence"]["roll"] == 20
    assert explicit["evidence"]["resolution"]["encounter"] == {"id": "e1"}


@pytest.mark.parametrize(
    ("prepared", "expected"),
    [
        ({"prompt": "Prompt", "narration": "Narration"}, "Prompt"),
        ({"prompt": "", "narration": "Narration"}, "Narration"),
        ({}, "Committed turn declaration"),
    ],
)
def test_committed_turn_bundle_content_fallback(prepared: dict, expected: str):
    bundle = prepare_commit_message_bundle(
        "s1",
        "identity",
        None,
        None,
        prepared,
        turn_id="t1",
        draft_id="d1",
        revision=1,
        prompt="fallback prompt",
        plan={"steps": []},
        character=None,
        encounter=None,
        economy=None,
        audit=None,
    )
    assert bundle["content"] == expected


@pytest.mark.parametrize(
    ("kwargs", "match"),
    [
        ({"final_intent": []}, "final intent"),
        ({"receipt": []}, "receipt must"),
        ({"receipt": {"identity": "", "evidence": {}}}, "receipt identity"),
        ({"receipt": {"identity": "ok", "evidence": None}}, "evidence"),
        ({"final_intent": {"content": ""}}, "final intent"),
    ],
)
def test_committed_turn_bundle_rejects_invalid_payloads(kwargs: dict, match: str):
    defaults = {
        "session_id": "s1",
        "identity_text": "i1",
        "final_intent": None,
        "receipt": None,
        "prepared": {"prompt": "ok", "plan": {}},
        "turn_id": "t1",
        "draft_id": "d1",
        "revision": 1,
        "prompt": "ok",
        "plan": {},
        "character": None,
        "encounter": None,
        "economy": None,
        "audit": None,
    }
    defaults.update(kwargs)
    with pytest.raises(ValueError, match=match):
        prepare_commit_message_bundle(**defaults)


def test_committed_turn_bundle_rejects_oversized_payloads():
    base = {
        "session_id": "s1",
        "identity_text": "i1",
        "final_intent": None,
        "receipt": None,
        "prepared": {"prompt": "ok", "plan": {}},
        "turn_id": "t1",
        "draft_id": "d1",
        "revision": 1,
        "prompt": "ok",
        "plan": {},
        "character": None,
        "encounter": None,
        "economy": None,
        "audit": None,
    }
    with pytest.raises(ValueError, match="invalid committed turn final intent"):
        prepare_commit_message_bundle(**{**base, "final_intent": {"content": "x" * 65537}})
    with pytest.raises(ValueError, match="too large"):
        prepare_commit_message_bundle(
            **{
                **base,
                "receipt": {
                    "identity": "r1",
                    "evidence": {"blob": "x" * 65537},
                },
            }
        )


def test_sqlite_urls_and_display_validation_accept_supported_boundaries_only():
    assert sqlite_path("sqlite:///./dnd.db") == "./dnd.db"
    assert sqlite_path("sqlite:///:memory:") == ":memory:"
    for url in ("", "postgresql:///dnd", "sqlite://host/dnd", "sqlite:///"):
        with pytest.raises(ValueError, match="Unsupported"):
            sqlite_path(url)

    validate_committed_turn_display("success", "x" * 65536, None)
    validate_committed_turn_display("display_failed", None, "e" * 2000)
    validate_committed_turn_display("success", None, None)

    for status in ("pending", "", None):
        with pytest.raises(ValueError, match="status"):
            validate_committed_turn_display(status, None, None)
    with pytest.raises(ValueError, match="narration"):
        validate_committed_turn_display("success", 42, None)
    with pytest.raises(ValueError, match="narration"):
        validate_committed_turn_display("success", "x" * 65537, None)
    with pytest.raises(ValueError, match="display error"):
        validate_committed_turn_display("display_failed", None, "e" * 2001)
