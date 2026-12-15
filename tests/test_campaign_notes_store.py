import pytest

from app.repos import SqliteSessionStore


def test_campaign_note_crud_reopen_and_scope():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    store.create_session("s2")

    note = store.create_note(session_id="s1", title="Camp", content="First")
    assert store.get_note(note["id"])["title"] == "Camp"
    assert [n["id"] for n in store.list_notes("s1")] == [note["id"]]
    assert store.list_notes("s2") == []

    patched = store.update_note(note["id"], {"title": "Renamed", "content": "Changed"})
    assert patched["id"] == note["id"]
    assert patched["session_id"] == "s1"
    assert patched["created_at"] == note["created_at"]
    assert patched["updated_at"] >= note["updated_at"]

    store.delete_note(note["id"])
    with pytest.raises(KeyError):
        store.get_note(note["id"])

    store.close()


def test_campaign_note_validation_and_unknown_parents():
    store = SqliteSessionStore(":memory:")
    with pytest.raises(KeyError):
        store.create_note(session_id="missing", title="No", content="")
    with pytest.raises(KeyError):
        store.list_notes("missing")
    with pytest.raises(KeyError):
        store.update_note("missing", {"title": "No"})
    with pytest.raises(KeyError):
        store.delete_note("missing")

    store.create_session("s1")
    note = store.create_note(session_id="s1", title="A", content="")
    with pytest.raises(ValueError, match=".+"):
        store.update_note(note["id"], {"session_id": "s1"})
