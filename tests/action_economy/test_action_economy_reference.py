import json
from pathlib import Path

import pytest

from app.reference.action_economy import (
    ACTION_ECONOMY_PATH,
    ActionEconomyIndex,
    load_action_economy,
)


def test_checked_in_catalog_loads_without_dropped_entries(caplog):
    entries = load_action_economy()
    raw = json.loads(ACTION_ECONOMY_PATH.read_text(encoding="utf-8"))
    assert len(entries) == len(raw)
    assert len({entry.id for entry in entries}) == len(entries)
    index = ActionEconomyIndex(entries)
    assert index.lookup("attack").id == "attack"


def test_missing_catalog_returns_empty(tmp_path, caplog):
    assert load_action_economy(tmp_path / "missing.json") == []


def test_lookup_unknown_and_unavailable_fail_closed(monkeypatch):
    entries = load_action_economy()
    index = ActionEconomyIndex(entries)

    with pytest.raises(KeyError):
        index.lookup("not-a-real-definition")

    unavailable = list(entries)
    unavailable[0] = unavailable[0].model_copy(update={"available": False})
    unavailable_index = ActionEconomyIndex(unavailable)
    with pytest.raises(KeyError):
        unavailable_index.lookup(unavailable[0].id)

    def forbidden(*args, **kwargs):
        raise AssertionError("lookup must not open JSON")

    monkeypatch.setattr(Path, "read_text", forbidden)
    with pytest.raises(KeyError):
        index.lookup("not-a-real-definition")
