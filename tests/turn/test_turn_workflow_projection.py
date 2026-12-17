import copy
from datetime import date, datetime

from pydantic import BaseModel

from app.services.turn.turn_workflow_projection import (
    committed_display_result,
    json_snapshot,
    replay_committed_result,
)


class SnapshotModel(BaseModel):
    values: list[int]


def test_json_snapshot_handles_pydantic_and_json_shapes_as_independent_values():
    raw = {
        "day": date(2026, 1, 2),
        "at": datetime(2026, 1, 2, 3, 4, 5),
        "model": SnapshotModel(values=[1, 2]),
        "items": ({"nested": [3]},),
    }

    snapshot = json_snapshot(raw)
    snapshot["model"]["values"].append(4)
    snapshot["items"][0]["nested"].append(5)

    assert snapshot["day"] == "2026-01-02"
    assert snapshot["at"] == "2026-01-02T03:04:05"
    assert raw["model"].values == [1, 2]
    assert raw["items"][0]["nested"] == [3]


def test_committed_display_handles_missing_turn():
    result = committed_display_result(
        {},
        status="display_failed",
    )

    assert result["outcomes"] == []
    assert result["completed_ids"] == []
    assert result["advanced"] is False
    assert result["retryable"] is True


def test_committed_display_defaults_and_copies_malformed_json_shapes():
    committed = {
        "turn": {
            "plan": ["not-a-dictionary"],
            "outcomes": [{"step_id": "step-1", "status": "completed", "result": {"text": "done"}}],
        }
    }
    original = copy.deepcopy(committed)

    result = committed_display_result(committed, status="display_failed")
    result["committed_turn"]["turn"]["outcomes"].append({"step_id": "changed"})
    result["outcomes"][0]["status"] = "changed"

    assert committed == original
    assert result["completed_ids"] == ["step-1"]
    assert result["advanced"] is False
    assert result["retryable"] is True


def test_replay_committed_result_preserves_defaults_and_independent_copies():
    committed = {
        "draft_id": "draft-1",
        "revision": 2,
        "identity": "draft-1:2",
        "turn": {
            "outcomes": [{"step_id": "step-1", "status": "completed"}],
            "encounter": {"id": "enc-1", "participants": []},
        },
    }

    result = replay_committed_result(
        committed,
        identity="draft-1:2",
        draft_id="draft-1",
        revision=2,
    )
    result["committed_turn"]["turn"]["encounter"]["participants"].append("changed")
    result["outcomes"].clear()

    assert committed["turn"]["encounter"]["participants"] == []
    assert committed["turn"]["outcomes"] == [{"step_id": "step-1", "status": "completed"}]
    assert result["receipt"]["turn_identity"] == "draft-1:2"
    assert result["receipt"]["identity"] == "receipt:draft-1:2"
