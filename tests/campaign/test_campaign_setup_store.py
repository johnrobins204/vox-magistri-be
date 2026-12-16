"""Campaign setup persistence and linked entity visibility (SPEC-0039 WP-1)."""

import pytest

from app.repos import SqliteSessionStore


@pytest.fixture
def store():
    value = SqliteSessionStore(":memory:")
    yield value
    value.close()


def test_setup_roundtrip_deduplicates_ids(store):
    first = store.create_entity(name="Mira")
    second = store.create_entity(name="Aldric")

    store.create_session(
        "new",
        campaign_setup={
            "prompt": "Storm over Greyhaven",
            "selected_entity_ids": [first["id"], second["id"], first["id"]],
        },
    )

    assert store.get_campaign_setup("new") == {
        "prompt": "Storm over Greyhaven",
        "selected_entity_ids": [first["id"], second["id"]],
    }
    assert store.get_session("new") == []


def test_unknown_entity_rolls_back_session_and_links(store):
    first = store.create_entity(name="Mira")

    with pytest.raises(KeyError):
        store.create_session(
            "rolled-back",
            campaign_setup={
                "prompt": "No lore leak",
                "selected_entity_ids": [first["id"], "missing"],
            },
        )

    assert store.get_session("rolled-back") is None
    assert (
        store._db.conn.execute("SELECT COUNT(*) FROM session_campaign_entities").fetchone()[0] == 0
    )


def test_linked_old_session_entity_is_visible_without_cloning(store):
    store.create_session("old")
    old_entity = store.create_entity(name="Mira", session_id="old")
    store.create_session(
        "new",
        campaign_setup={"prompt": "Begin", "selected_entity_ids": [old_entity["id"]]},
    )

    listed = store.list_entities("new")
    assert [row["id"] for row in listed].count(old_entity["id"]) == 1
    assert store.get_entity(old_entity["id"])["session_id"] == "old"


def test_linked_read_is_fresh_and_delete_cascades_only_link(store):
    store.create_session("old")
    old_entity = store.create_entity(name="Mira", session_id="old")
    store.create_session(
        "new",
        campaign_setup={"prompt": "Begin", "selected_entity_ids": [old_entity["id"]]},
    )

    store.update_entity(old_entity["id"], {"name": "Mira Updated"})
    assert (
        next(row for row in store.list_entities("new") if row["id"] == old_entity["id"])["name"]
        == "Mira Updated"
    )

    store.delete_entity(old_entity["id"])
    assert store.get_session("old") == []
    assert store.get_session("new") == []
    assert old_entity["id"] not in {row["id"] for row in store.list_entities("new")}
    assert store.get_campaign_setup("new") == {
        "prompt": "Begin",
        "selected_entity_ids": [],
    }


def test_unknown_session_campaign_setup_raises(store):
    with pytest.raises(KeyError):
        store.get_campaign_setup("missing")
    with pytest.raises(KeyError):
        store.list_entities("missing")
