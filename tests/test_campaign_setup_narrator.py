"""Narrator-only campaign setup continuity (SPEC-0039 WP-5)."""

import asyncio
import copy
import logging

import pytest

from app.intelligence.prompt_builders import build_campaign_system_section
from app.services.repos import SqliteSessionStore
from app.services.tool_service import ToolService
from tests.session_helpers import make_stub_service, wait_idle


def _recording_chat(svc, monkeypatch):
    calls = []

    def _chat(messages, **kwargs):
        calls.append(copy.deepcopy(messages))
        return "The harbor gate closes beneath a silver moon."

    monkeypatch.setattr(svc._client, "chat", _chat)
    return calls


@pytest.fixture
def make_svc():
    services = []

    def _make(**settings_kwargs):
        svc = make_stub_service(**settings_kwargs)
        services.append(svc)
        return svc

    yield _make
    for svc in services:
        asyncio.run(svc.shutdown())


def test_narrate_uses_persisted_campaign_in_prompt_and_world_query(make_svc, monkeypatch):
    store = SqliteSessionStore(":memory:")
    tool_service = ToolService(discover_on_init=False)
    svc = make_svc(tool_service=tool_service, world_store=store)
    tool_service.default_context["inference"] = svc
    calls = _recording_chat(svc, monkeypatch)

    try:
        store.create_session("old")
        linked = store.create_entity(
            name="Greyhaven",
            kind="place",
            notes="A fortified harbor called Greyhaven",
            status="canon",
            session_id="old",
        )
        store.create_session(
            "new",
            campaign_setup={
                "prompt": "The heirs of Greyhaven seek the lost harbor charter.",
                "selected_entity_ids": [linked["id"]],
            },
        )
        store.create_message(
            "new",
            "u1",
            {
                "role": "user",
                "content": "/narrate continue",
                "meta": {"kind": "narrative", "tool": "narrate"},
            },
        )

        svc.enqueue(
            session_id="new",
            message_id="u1",
            prompt="/narrate continue",
            store=store,
        )
        wait_idle(svc)

        system = calls[0][0]["content"]
        assert "The heirs of Greyhaven seek the lost harbor charter." in system
        assert "Greyhaven" in system
    finally:
        store.close()


def test_plain_side_chat_does_not_get_campaign_setup(make_svc, monkeypatch):
    store = SqliteSessionStore(":memory:")
    svc = make_svc(world_store=store)
    calls = _recording_chat(svc, monkeypatch)

    try:
        store.create_session(
            "s1",
            campaign_setup={
                "prompt": "SECRET-CAMPAIGN-SENTINEL",
                "selected_entity_ids": [],
            },
        )
        store.create_message("s1", "u1", {"role": "user", "content": "What should I do?"})

        svc.enqueue(
            session_id="s1",
            message_id="u1",
            prompt="What should I do?",
            store=store,
        )
        wait_idle(svc)

        assert "SECRET-CAMPAIGN-SENTINEL" not in calls[0][0]["content"]
        assert calls[0][-1] == {"role": "user", "content": "What should I do?"}
    finally:
        store.close()


def test_linked_entity_remains_one_uncloned_canon_candidate(make_svc, monkeypatch):
    store = SqliteSessionStore(":memory:")
    tool_service = ToolService(discover_on_init=False)
    svc = make_svc(tool_service=tool_service, world_store=store)
    tool_service.default_context["inference"] = svc
    calls = _recording_chat(svc, monkeypatch)

    try:
        store.create_session("old")
        linked = store.create_entity(
            name="Freshly Linked",
            kind="place",
            notes="fresh value from the prior session",
            status="canon",
            session_id="old",
        )
        before = list(store.list_entities(None))
        store.create_session(
            "new",
            campaign_setup={
                "prompt": "Explore Freshly Linked",
                "selected_entity_ids": [linked["id"]],
            },
        )
        store.create_message(
            "new",
            "u1",
            {
                "role": "user",
                "content": "/narrate enter the place",
                "meta": {"kind": "narrative", "tool": "narrate"},
            },
        )

        svc.enqueue(
            session_id="new",
            message_id="u1",
            prompt="/narrate enter the place",
            store=store,
        )
        wait_idle(svc)

        available = store.list_entities("new")
        assert any(e["id"] == linked["id"] for e in available)
        assert len(store.list_entities(None)) == len(before)
        assert "fresh value from the prior session" in calls[0][0]["content"]
    finally:
        store.close()


def test_narrative_reply_is_normal_and_prompt_absent_from_logs(make_svc, monkeypatch, caplog):
    store = SqliteSessionStore(":memory:")
    tool_service = ToolService(discover_on_init=False)
    svc = make_svc(tool_service=tool_service, world_store=store)
    tool_service.default_context["inference"] = svc
    calls = _recording_chat(svc, monkeypatch)

    try:
        store.create_session(
            "s1",
            campaign_setup={
                "prompt": "LOG-SENTINEL campaign premise",
                "selected_entity_ids": [],
            },
        )
        store.create_message(
            "s1",
            "u1",
            {
                "role": "user",
                "content": "/narrate begin",
                "meta": {"kind": "narrative", "tool": "narrate"},
            },
        )

        with caplog.at_level(logging.INFO):
            svc.enqueue(
                session_id="s1",
                message_id="u1",
                prompt="/narrate begin",
                store=store,
            )
            wait_idle(svc)

        replies = [m for m in store.list_messages("s1") if m["role"] == "assistant"]
        assert len(replies) == 1
        assert replies[0]["content"] == "The harbor gate closes beneath a silver moon."
        assert replies[0]["meta"]["kind"] == "narrative"
        assert "LOG-SENTINEL" not in caplog.text
        assert "LOG-SENTINEL" not in calls[0][-1]["content"]
    finally:
        store.close()


def test_campaign_system_section_is_pure_and_bounded():
    prompt = "A" * 200
    section = build_campaign_system_section(prompt, budget_chars=40)

    assert len(section) > len("CAMPAIGN SETUP")
    assert "A" * 41 not in section
    assert build_campaign_system_section(None) == ""
