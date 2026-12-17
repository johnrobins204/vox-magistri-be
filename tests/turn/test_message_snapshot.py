import pytest

from app.repos import SqliteSessionStore
from app.schemas.turn import TurnDraft

pytestmark = pytest.mark.regression


def test_commit_receipt_and_final_intent_share_one_message_snapshot():
    store = SqliteSessionStore(":memory:")
    store.create_session("s-1")
    draft = TurnDraft(
        draft_id="d-1",
        session_id="s-1",
        revision=1,
        lifecycle="active",
        prompt="I open the door",
        plan={"actor_id": "hero", "steps": []},
    )
    store.start_turn_draft("s-1", draft)
    store.commit_turn(
        "s-1",
        draft_id="d-1",
        revision=1,
        identity="commit-1",
        turn={"prompt": "I open the door", "outcomes": []},
        final_intent={"content": "I open the door", "meta": {"turn_identity": "commit-1"}},
        receipt={"identity": "receipt-1", "turn_identity": "commit-1", "evidence": {"count": 0}},
    )

    messages = store.list_messages("s-1")
    final = [row for row in messages if row["meta"].get("final_intent")]
    receipts = [row for row in messages if row["meta"].get("receipt")]
    assert len(final) == 1
    assert len(receipts) == 1
    assert final[0]["meta"]["kind"] == "narrative"
    assert receipts[0]["meta"]["kind"] == "admin"
    resolution = receipts[0]["meta"]["evidence"]["resolution"]
    assert resolution["turn_identity"] == "commit-1"
    assert resolution["receipt_identity"] == "receipt-1"
