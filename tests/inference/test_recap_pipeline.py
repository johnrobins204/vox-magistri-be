import asyncio
import copy
from types import SimpleNamespace

import pytest

from app.config import AppSettings
from app.services.messages import correct_message, find_reply, regenerate_reply
from app.services.tool_service import ToolService
from tests.fixtures.session_helpers import make_stub_service, wait_idle


@pytest.fixture
def recap_env(session_store):
    tool_service = ToolService(discover_on_init=False)
    svc = make_stub_service(
        tool_service=tool_service,
        app=AppSettings(max_turns=0, recap_budget_chars=1500),
    )
    tool_service.default_context["inference"] = svc
    calls = []
    reply_text = {"value": "generated reply"}

    def chat(messages, **kwargs):
        calls.append(copy.deepcopy(messages))
        return reply_text["value"]

    svc._client.chat = chat
    svc._client.chat_stream = lambda messages, **kw: iter([svc._client.chat(messages, **kw)])
    session_store.create_session("s1")
    yield SimpleNamespace(
        svc=svc,
        store=session_store,
        calls=calls,
        reply_text=reply_text,
    )
    asyncio.run(svc.shutdown())


def _seed_narrative_pair(store, suffix="old"):
    source_id = f"u-{suffix}"
    reply_id = f"a-{suffix}"
    store.create_message(
        "s1",
        source_id,
        {
            "role": "user",
            "content": f"/narrate original player {suffix}",
            "meta": {"kind": "narrative", "tool": "narrate"},
        },
    )
    store.update_message_status("s1", source_id, "completed")
    store.create_message(
        "s1",
        reply_id,
        {
            "role": "assistant",
            "content": f"original story {suffix}",
            "meta": {
                "kind": "narrative",
                "tool": "narrate",
                "reply_to": source_id,
            },
        },
    )
    store.update_message_status("s1", reply_id, "completed")
    return source_id, reply_id


def _run_narrate(env, message_id="current"):
    env.store.create_message(
        "s1",
        message_id,
        {
            "role": "user",
            "content": f"/narrate {message_id}",
            "meta": {"kind": "narrative", "tool": "narrate"},
        },
    )
    env.svc.enqueue(
        session_id="s1",
        message_id=message_id,
        prompt=f"/narrate {message_id}",
        store=env.store,
    )
    wait_idle(env.svc)
    return env.calls[-1][0]["content"]


def test_edited_reply_is_used_in_next_recap(recap_env):
    _source_id, reply_id = _seed_narrative_pair(recap_env.store)
    correct_message(
        store=recap_env.store,
        session_id="s1",
        message_id=reply_id,
        content="edited story fact",
    )

    system = _run_narrate(recap_env)

    assert "edited story fact" in system
    assert "original story old" not in system


def test_regenerated_reply_is_used_in_next_recap(recap_env):
    source_id, reply_id = _seed_narrative_pair(recap_env.store)
    recap_env.reply_text["value"] = "regenerated story fact"

    _source, queued = regenerate_reply(
        store=recap_env.store,
        inference=recap_env.svc,
        session_id="s1",
        reply_id=reply_id,
    )
    assert queued
    wait_idle(recap_env.svc)
    assert find_reply(recap_env.store, "s1", source_id)["content"] == "regenerated story fact"

    system = _run_narrate(recap_env)

    assert "regenerated story fact" in system
    assert "original story old" not in system


@pytest.mark.parametrize("target", ["source", "reply"])
def test_non_canon_source_or_reply_removes_pair_from_recap(recap_env, target):
    source_id, reply_id = _seed_narrative_pair(recap_env.store)
    message_id = source_id if target == "source" else reply_id
    correct_message(
        store=recap_env.store,
        session_id="s1",
        message_id=message_id,
        canon=False,
    )

    system = _run_narrate(recap_env)

    assert "original player old" not in system
    assert "original story old" not in system
