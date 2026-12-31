from app.models.character import Character
from app.type_defs import InferenceRole

AUTH = {"Authorization": "Bearer dev"}

OPENING_CHARACTER = Character.model_validate(
    {
        "id": "hero-opening",
        "identity": {"name": "Aria", "species_slug": "elf"},
        "progression": {"classes": [{"class_slug": "fighter", "level": 1}]},
        "hit_points": {"current": 10, "maximum": 10, "temporary": 0},
    }
).model_dump(mode="json")


def test_opening_is_grounded_persisted_and_idempotent(client, app, monkeypatch):
    real_inference = app.state.services["inference"]
    roles = []

    def generate(prompt, *, role):
        roles.append(role)
        return "Grounded opening"

    monkeypatch.setattr(real_inference, "generate", generate)

    created = client.post(
        "/api/v1/sessions",
        json={
            "character": {
                "identity": {"name": "Aria", "species_slug": "elf"},
                "progression": {"classes": [{"class_slug": "fighter", "level": 1}]},
                "hit_points": {
                    "current": 10,
                    "maximum": 10,
                    "temporary": 0,
                },
                "ac": 12,
                "abilities": {
                    "strength": 10,
                    "dexterity": 12,
                    "constitution": 10,
                    "intelligence": 12,
                    "wisdom": 12,
                    "charisma": 12,
                },
            }
        },
        headers=AUTH,
    )
    assert created.status_code == 201
    session_id = created.json()["session_id"]

    first = client.post(f"/api/v1/sessions/{session_id}/opening", headers=AUTH)
    assert first.status_code == 200
    assert first.json()["content"] == "Grounded opening"

    second = client.post(f"/api/v1/sessions/{session_id}/opening", headers=AUTH)
    assert second.status_code == 200
    assert second.json() == first.json()

    messages = client.get(f"/api/v1/sessions/{session_id}/messages", headers=AUTH).json()[
        "messages"
    ]
    assistants = [message for message in messages if message["role"] == "assistant"]
    assert len(assistants) == 1
    assert assistants[0]["meta"]["kind"] == "narrative"
    assert "reply_to" not in assistants[0]["meta"]
    assert roles == [InferenceRole.NARRATION]


def test_opening_uses_exact_fresh_setup_entities_in_order(client, app, monkeypatch):
    world = app.state.services["world"]
    first = world.create_entity(name="Old First", notes="old first notes")
    second = world.create_entity(name="Second", notes="second notes")
    unrelated = world.create_entity(name="Unrelated", notes="must not appear")

    created = client.post(
        "/api/v1/sessions",
        json={
            "campaign_setup": {
                "prompt": "A storm reaches the old coast",
                "selected_entity_ids": [second["id"], first["id"]],
            },
            "character": OPENING_CHARACTER,
        },
        headers=AUTH,
    )
    assert created.status_code == 201
    session_id = created.json()["session_id"]

    world.update_entity(first["id"], {"name": "Fresh First", "notes": "fresh first notes"})
    seen = {}

    def generate(prompt, *, role):
        assert role == InferenceRole.NARRATION
        seen["prompt"] = prompt
        return "Campaign opening"

    monkeypatch.setattr(app.state.services["inference"], "generate", generate)
    response = client.post(f"/api/v1/sessions/{session_id}/opening", headers=AUTH)
    assert response.status_code == 200
    prompt = seen["prompt"]
    assert "A storm reaches the old coast" in prompt
    assert "Fresh First" in prompt
    assert "fresh first notes" in prompt
    assert "Second" in prompt
    assert unrelated["name"] not in prompt
    assert prompt.index("Second") < prompt.index("Fresh First")

    world.delete_entity(second["id"])
    retry_session = client.post(
        "/api/v1/sessions",
        json={
            "campaign_setup": {
                "prompt": "Retry prompt",
                "selected_entity_ids": [first["id"]],
            },
            "character": OPENING_CHARACTER,
        },
        headers=AUTH,
    )
    assert retry_session.status_code == 201
    retry_id = retry_session.json()["session_id"]
    retry_response = client.post(f"/api/v1/sessions/{retry_id}/opening", headers=AUTH)
    assert retry_response.status_code == 200
    assert "Fresh First" in seen["prompt"]


def test_opening_model_failure_is_502_and_retry_creates_one(client, app, monkeypatch):
    created = client.post(
        "/api/v1/sessions",
        json={
            "campaign_setup": {"prompt": "Begin here", "selected_entity_ids": []},
            "character": OPENING_CHARACTER,
        },
        headers=AUTH,
    )
    assert created.status_code == 201
    session_id = created.json()["session_id"]
    inference = app.state.services["inference"]

    def fail(prompt, *, role):
        assert role == InferenceRole.NARRATION
        raise RuntimeError("model unavailable")

    monkeypatch.setattr(inference, "generate", fail)
    failed = client.post(f"/api/v1/sessions/{session_id}/opening", headers=AUTH)
    assert failed.status_code == 502
    assert failed.json() == {"detail": "Inference request failed"}

    messages = client.get(f"/api/v1/sessions/{session_id}/messages", headers=AUTH).json()[
        "messages"
    ]
    assert not [message for message in messages if message["role"] == "assistant"]

    monkeypatch.setattr(
        inference,
        "generate",
        lambda prompt, *, role: "Recovered opening" if role == InferenceRole.NARRATION else None,
    )
    first = client.post(f"/api/v1/sessions/{session_id}/opening", headers=AUTH)
    second = client.post(f"/api/v1/sessions/{session_id}/opening", headers=AUTH)
    assert first.status_code == 200
    assert second.status_code == 200
    assert second.json() == first.json()

    messages = client.get(f"/api/v1/sessions/{session_id}/messages", headers=AUTH).json()[
        "messages"
    ]
    openings = [
        message
        for message in messages
        if message["role"] == "assistant" and (message.get("meta") or {}).get("kind") == "narrative"
    ]
    assert len(openings) == 1


def test_opening_locks_are_removed_after_success_failure_and_404(client, app, monkeypatch):
    from app.api.v1.turn import _opening_locks

    session_ids = [
        client.post("/api/v1/sessions", json={"character": OPENING_CHARACTER}, headers=AUTH).json()[
            "session_id"
        ]
        for _ in range(12)
    ]
    calls = 0

    def generate(prompt, *, role):
        assert role == InferenceRole.NARRATION
        nonlocal calls
        calls += 1
        if calls % 2:
            raise RuntimeError("model unavailable")
        return "Opening"

    monkeypatch.setattr(app.state.services["inference"], "generate", generate)
    responses = [
        client.post(f"/api/v1/sessions/{session_id}/opening", headers=AUTH)
        for session_id in session_ids
    ]
    missing = client.post("/api/v1/sessions/missing/opening", headers=AUTH)

    assert [response.status_code for response in responses] == [502, 200] * 6
    assert missing.status_code == 404
    assert _opening_locks == {}


def test_concurrent_opening_calls_persist_one_narrative(client, app, monkeypatch):
    import concurrent.futures
    import time

    created = client.post(
        "/api/v1/sessions",
        json={"character": OPENING_CHARACTER},
        headers=AUTH,
    )
    assert created.status_code == 201
    session_id = created.json()["session_id"]
    inference = app.state.services["inference"]
    calls = {"count": 0}

    def generate(prompt, *, role):
        assert role == InferenceRole.NARRATION
        calls["count"] += 1
        time.sleep(0.05)
        return "One persisted opening"

    monkeypatch.setattr(inference, "generate", generate)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        responses = list(
            pool.map(
                lambda _: client.post(
                    f"/api/v1/sessions/{session_id}/opening",
                    headers=AUTH,
                ),
                range(2),
            )
        )

    assert [response.status_code for response in responses] == [200, 200]
    assert calls["count"] == 1
    messages = client.get(f"/api/v1/sessions/{session_id}/messages", headers=AUTH).json()[
        "messages"
    ]
    openings = [
        message
        for message in messages
        if message["role"] == "assistant" and (message.get("meta") or {}).get("kind") == "narrative"
    ]
    assert len(openings) == 1
    from app.api.v1.turn import _opening_locks

    assert _opening_locks == {}


def test_opening_lock_waiters_share_lock_until_last_release():
    import asyncio

    from app.api.v1.turn import _opening_lock, _opening_locks

    async def exercise():
        active = 0
        max_active = 0
        first_entered = asyncio.Event()
        second_entered = asyncio.Event()
        third_entered = asyncio.Event()
        release_first = asyncio.Event()
        release_following = asyncio.Event()

        async def hold(session_id, entered, release):
            nonlocal active, max_active
            async with _opening_lock(session_id):
                active += 1
                max_active = max(max_active, active)
                entered.set()
                try:
                    await release.wait()
                finally:
                    active -= 1

        first = asyncio.create_task(hold("shared", first_entered, release_first))
        await first_entered.wait()
        second = asyncio.create_task(hold("shared", second_entered, release_following))
        await asyncio.sleep(0)
        release_first.set()
        await first
        third = asyncio.create_task(hold("shared", third_entered, release_following))
        await second_entered.wait()
        await asyncio.sleep(0)

        assert "shared" in _opening_locks
        assert not third_entered.is_set()
        release_following.set()
        await asyncio.gather(second, third)
        assert max_active == 1
        assert _opening_locks == {}

    asyncio.run(exercise())


def test_distinct_session_openings_are_not_serialized(client, app, monkeypatch):
    import concurrent.futures
    import threading

    from app.api.v1.turn import _opening_locks

    session_ids = [
        client.post("/api/v1/sessions", json={"character": OPENING_CHARACTER}, headers=AUTH).json()[
            "session_id"
        ]
        for _ in range(2)
    ]
    both_started = threading.Barrier(2)

    def generate(prompt, *, role):
        assert role == InferenceRole.NARRATION
        both_started.wait(timeout=2)
        return "Independent opening"

    monkeypatch.setattr(app.state.services["inference"], "generate", generate)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        responses = list(
            pool.map(
                lambda session_id: client.post(
                    f"/api/v1/sessions/{session_id}/opening",
                    headers=AUTH,
                ),
                session_ids,
            )
        )

    assert [response.status_code for response in responses] == [200, 200]
    assert _opening_locks == {}


def test_opening_unknown_session_404(client):
    response = client.post("/api/v1/sessions/missing/opening", headers=AUTH)
    assert response.status_code == 404
    assert response.json() == {"detail": "Session not found"}


def test_opening_lock_map_has_single_race_aware_owner():
    import ast
    from pathlib import Path

    source = Path("app/api/v1/turn.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    module_lock_maps = [
        node
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id.endswith("_locks")
    ]
    assert [node.target.id for node in module_lock_maps] == ["_opening_locks"]

    helper = next(
        node
        for node in tree.body
        if isinstance(node, ast.AsyncFunctionDef) and node.name == "_opening_lock"
    )
    helper_owners = [
        node
        for node in tree.body
        if any(
            isinstance(child, ast.Name)
            and child.id == "_opening_locks"
            and isinstance(child.ctx, ast.Load)
            for child in ast.walk(node)
        )
    ]
    assert helper_owners == [helper]
    assert any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "pop"
        for node in ast.walk(helper)
    )


def test_turn_workflow_dispatches_closed_lifecycle_actions(client, app, monkeypatch):
    monkeypatch.setattr(app.state.services["turn_draft"], "plan_guide", None)
    created = client.post("/api/v1/sessions", json={}, headers=AUTH)
    assert created.status_code == 201
    session_id = created.json()["session_id"]
    base = f"/api/v1/sessions/{session_id}/turn-workflow"

    started = client.post(
        base,
        json={"action": "start_turn", "prompt": "I listen"},
        headers=AUTH,
    )
    assert started.status_code == 200
    draft = started.json()["draft"]
    assert draft["session_id"] == session_id
    draft_id = draft["draft_id"]

    preview = client.post(
        base,
        json={"action": "preview_draft", "draft_id": draft_id, "revision": draft["revision"]},
        headers=AUTH,
    )
    assert preview.status_code == 200
    assert preview.json()["draft"]["draft_id"] == draft_id

    canceled = client.post(
        base,
        json={"action": "cancel_turn", "draft_id": draft_id, "revision": draft["revision"]},
        headers=AUTH,
    )
    assert canceled.status_code == 200
    assert canceled.json()["draft"]["lifecycle"] == "canceled"


def test_turn_workflow_uses_direct_draft_and_commit_service_owners(client, app, monkeypatch):
    services = app.state.services
    draft = services["turn_draft"]
    monkeypatch.setattr(draft, "plan_guide", None)
    workflow = services["turn"]
    calls = []
    originals = {
        name: getattr(draft, name)
        for name in ("start_turn", "update_draft", "preview", "cancel_turn", "restart_turn")
    }
    original_commit = workflow.commit_draft

    def draft_call(name):
        def call(*args, **kwargs):
            calls.append(name)
            return originals[name](*args, **kwargs)

        return call

    for name in originals:
        monkeypatch.setattr(draft, name, draft_call(name))

    def commit_draft(*args, **kwargs):
        calls.append("commit_draft")
        return original_commit(*args, **kwargs)

    monkeypatch.setattr(workflow, "commit_draft", commit_draft)
    session_id = client.post("/api/v1/sessions", json={}, headers=AUTH).json()["session_id"]
    base = f"/api/v1/sessions/{session_id}/turn-workflow"
    started = client.post(
        base,
        json={"action": "start_turn", "prompt": "Listen"},
        headers=AUTH,
    ).json()["draft"]
    updated = client.post(
        base,
        json={
            "action": "update_draft",
            "draft_id": started["draft_id"],
            "revision": started["revision"],
            "prompt": "Listen carefully",
        },
        headers=AUTH,
    ).json()["draft"]
    client.post(
        base,
        json={
            "action": "preview_draft",
            "draft_id": updated["draft_id"],
            "revision": updated["revision"],
        },
        headers=AUTH,
    )
    canceled = client.post(
        base,
        json={
            "action": "cancel_turn",
            "draft_id": updated["draft_id"],
            "revision": updated["revision"],
        },
        headers=AUTH,
    ).json()["draft"]
    restarted = client.post(
        base,
        json={
            "action": "restart_turn",
            "draft_id": canceled["draft_id"],
            "revision": canceled["revision"],
        },
        headers=AUTH,
    ).json()["draft"]
    client.post(
        base,
        json={
            "action": "commit_turn",
            "draft_id": restarted["draft_id"],
            "revision": restarted["revision"],
        },
        headers=AUTH,
    )

    assert calls == [
        "start_turn",
        "update_draft",
        "preview",
        "cancel_turn",
        "restart_turn",
        "start_turn",
        "commit_draft",
    ]


def test_missing_client_plan_starts_without_model_inference(client, app, monkeypatch):
    inference = app.state.services["inference"]
    calls = []

    def forbidden_submit(*args, **kwargs):
        calls.append((args, kwargs))
        raise AssertionError("Start Turn must not invoke inference")

    monkeypatch.setattr(inference, "submit_workflow", forbidden_submit)

    created = client.post("/api/v1/sessions", json={}, headers=AUTH)

    assert created.status_code == 201

    session_id = created.json()["session_id"]
    base = f"/api/v1/sessions/{session_id}/turn-workflow"

    first = client.post(
        base,
        json={"action": "start_turn", "prompt": "I move to cover"},
        headers=AUTH,
    )

    repeated = client.post(
        base,
        json={"action": "start_turn", "prompt": "I move to cover"},
        headers=AUTH,
    )

    assert first.status_code == 200
    assert repeated.status_code == 200

    draft = first.json()["draft"]

    assert draft["draft_id"] == repeated.json()["draft"]["draft_id"]
    assert draft["lifecycle"] == "active"
    assert draft["plan"]["steps"] == []
    assert calls == []


def test_turn_workflow_records_admin_interview_and_reload_is_server_owned(client):
    created = client.post("/api/v1/sessions", json={}, headers=AUTH)
    session_id = created.json()["session_id"]
    base = f"/api/v1/sessions/{session_id}/turn-workflow"

    started = client.post(
        base,
        json={"action": "start_turn", "prompt": "I cross the bridge"},
        headers=AUTH,
    )
    assert started.status_code == 200
    draft = started.json()["draft"]

    repeated = client.post(
        base,
        json={"action": "start_turn", "prompt": "I cross the bridge"},
        headers=AUTH,
    )
    assert repeated.status_code == 200
    assert repeated.json()["draft"]["draft_id"] == draft["draft_id"]

    messages = client.get(f"/api/v1/sessions/{session_id}/messages", headers=AUTH).json()[
        "messages"
    ]
    interview = [
        message for message in messages if message["meta"].get("draft_id") == draft["draft_id"]
    ]
    assert (
        len(
            [
                message
                for message in interview
                if message["meta"].get("turn_interview") == "declaration"
            ]
        )
        == 1
    )
    assert all(message["meta"]["kind"] == "admin" for message in interview)


def test_turn_workflow_stale_revision_is_409_and_extra_field_is_422(client):
    created = client.post("/api/v1/sessions", json={}, headers=AUTH)
    session_id = created.json()["session_id"]
    base = f"/api/v1/sessions/{session_id}/turn-workflow"
    started = client.post(
        base,
        json={"action": "start_turn", "prompt": "First"},
        headers=AUTH,
    )
    draft = started.json()["draft"]

    stale = client.post(
        base,
        json={
            "action": "update_draft",
            "draft_id": draft["draft_id"],
            "revision": draft["revision"] + 1,
            "prompt": "Second",
        },
        headers=AUTH,
    )
    assert stale.status_code == 409
    assert "stale_revision" in stale.json()["detail"]

    missing = client.post(
        base,
        json={
            "action": "preview_draft",
            "draft_id": "missing-draft",
            "revision": 1,
        },
        headers=AUTH,
    )
    assert missing.status_code == 404
    assert "draft_not_found" in missing.json()["detail"]

    unknown = client.post(
        base,
        json={"action": "start_turn", "prompt": "No", "unknown": True},
        headers=AUTH,
    )
    assert unknown.status_code == 422


def test_turn_workflow_autosave_preserves_slash_command_separator(client):
    created = client.post("/api/v1/sessions", json={}, headers=AUTH)
    session_id = created.json()["session_id"]
    base = f"/api/v1/sessions/{session_id}/turn-workflow"
    started = client.post(
        base,
        json={"action": "start_turn", "prompt": "/narrate"},
        headers=AUTH,
    ).json()["draft"]

    prompt = "/narrate "
    updated = client.post(
        base,
        json={
            "action": "update_draft",
            "draft_id": started["draft_id"],
            "revision": started["revision"],
            "prompt": prompt,
        },
        headers=AUTH,
    )

    assert updated.status_code == 200
    assert updated.json()["draft"]["prompt"] == prompt


def test_immediate_turn_route_is_retired(client):
    created = client.post("/api/v1/sessions", json={}, headers=AUTH)
    session_id = created.json()["session_id"]
    response = client.post(
        f"/api/v1/sessions/{session_id}/turn",
        json={"kind": "dialogue", "dialogue_text": "Legacy"},
        headers=AUTH,
    )
    assert response.status_code == 404


def test_turn_workflow_never_exposes_or_mutates_foreign_session_draft(client):
    first = client.post("/api/v1/sessions", json={}, headers=AUTH).json()["session_id"]
    second = client.post("/api/v1/sessions", json={}, headers=AUTH).json()["session_id"]
    owned = client.post(
        f"/api/v1/sessions/{first}/turn-workflow",
        json={"action": "start_turn", "prompt": "Owned"},
        headers=AUTH,
    ).json()["draft"]

    actions = [
        {
            "action": "update_draft",
            "draft_id": owned["draft_id"],
            "revision": owned["revision"],
            "prompt": "Foreign",
        },
        {
            "action": "preview_draft",
            "draft_id": owned["draft_id"],
            "revision": owned["revision"],
        },
        {
            "action": "cancel_turn",
            "draft_id": owned["draft_id"],
            "revision": owned["revision"],
        },
        {
            "action": "restart_turn",
            "draft_id": owned["draft_id"],
            "revision": owned["revision"],
        },
        {
            "action": "commit_turn",
            "draft_id": owned["draft_id"],
            "revision": owned["revision"],
        },
    ]
    for action in actions:
        response = client.post(
            f"/api/v1/sessions/{second}/turn-workflow",
            json=action,
            headers=AUTH,
        )
        assert response.status_code in {404, 409}

    loaded = client.post(
        f"/api/v1/sessions/{first}/turn-workflow",
        json={
            "action": "preview_draft",
            "draft_id": owned["draft_id"],
            "revision": owned["revision"],
        },
        headers=AUTH,
    )
    assert loaded.status_code == 200
    assert loaded.json()["draft"]["prompt"] == "Owned"


def test_commit_rejects_empty_conversational_plan_without_calling_narrator(
    client, app, monkeypatch
):
    session_id = client.post("/api/v1/sessions", json={}, headers=AUTH).json()["session_id"]
    tool_service = app.state.services["tool"]
    original_invoke = tool_service.invoke

    def guarded_invoke(name, args="", context=None):
        assert name != "narrate"
        assert name != "adjudicate"
        return original_invoke(name, args, context=context)

    monkeypatch.setattr(tool_service, "invoke", guarded_invoke)
    base = f"/api/v1/sessions/{session_id}/turn-workflow"
    started = client.post(
        base,
        json={"action": "start_turn", "prompt": "Listen"},
        headers=AUTH,
    ).json()["draft"]

    response = client.post(
        base,
        json={
            "action": "commit_turn",
            "draft_id": started["draft_id"],
            "revision": started["revision"],
        },
        headers=AUTH,
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Draft plan is empty; add at least one step before committing."
    )

    messages = client.get(f"/api/v1/sessions/{session_id}/messages", headers=AUTH).json()[
        "messages"
    ]
    finals = [row for row in messages if row["meta"].get("final_intent")]
    receipts = [row for row in messages if row["meta"].get("receipt")]
    assert finals == []
    assert receipts == []


def _start_interview_test_draft(client, app, monkeypatch):
    """Create an active draft without invoking the one-shot JSON planner."""
    monkeypatch.setattr(app.state.services["turn_draft"], "plan_guide", None)

    created = client.post(
        "/api/v1/sessions",
        json={},
        headers=AUTH,
    )
    assert created.status_code == 201

    session_id = created.json()["session_id"]
    base = f"/api/v1/sessions/{session_id}/turn-workflow"

    started = client.post(
        base,
        json={"action": "start_turn", "prompt": "I consider my options."},
        headers=AUTH,
    )
    assert started.status_code == 200

    return session_id, started.json()["draft"]


def _interview_payload(draft, request_id="question-1", message="Can I move?"):
    return {
        "draft_id": draft["draft_id"],
        "revision": draft["revision"],
        "request_id": request_id,
        "message": message,
    }


def test_turn_interview_http_success_and_history(client, app, monkeypatch):
    from app.intelligence.workflows import PlainChatOutput

    session_id, draft = _start_interview_test_draft(client, app, monkeypatch)
    interview = app.state.services["turn_interview"]

    calls = []

    def fake_submit(submission, **kwargs):
        calls.append((submission, kwargs))
        return PlainChatOutput(text="You may move within your remaining speed.")

    monkeypatch.setattr(interview.inference, "submit_workflow", fake_submit)

    url = f"/api/v1/sessions/{session_id}/turn-workflow/interview"
    payload = _interview_payload(draft)

    response = client.post(url, json=payload, headers=AUTH)

    assert response.status_code == 200, response.text

    result = response.json()

    assert result["draft_id"] == draft["draft_id"]
    assert result["revision"] == draft["revision"]
    assert result["reply"] == "You may move within your remaining speed."
    assert result["authoritative"] is False
    assert result["message_id"]
    assert result["reply_id"]

    assert len(calls) == 1
    assert calls[0][0].workflow == "plain_chat"
    assert calls[0][1]["role"] == InferenceRole.NARRATION

    history = client.get(
        url,
        params={
            "draft_id": draft["draft_id"],
            "revision": draft["revision"],
        },
        headers=AUTH,
    )

    assert history.status_code == 200, history.text
    messages = history.json()["messages"]

    assert messages == [
        {"role": "user", "content": "Can I move?"},
        {
            "role": "assistant",
            "content": "You may move within your remaining speed.",
        },
    ]


def test_turn_interview_http_completed_replay(client, app, monkeypatch):
    from app.intelligence.workflows import PlainChatOutput

    session_id, draft = _start_interview_test_draft(client, app, monkeypatch)
    interview = app.state.services["turn_interview"]

    calls = []

    def fake_submit(submission, **kwargs):
        calls.append(submission)
        return PlainChatOutput(text="You can attempt that.")

    monkeypatch.setattr(interview.inference, "submit_workflow", fake_submit)

    url = f"/api/v1/sessions/{session_id}/turn-workflow/interview"
    payload = _interview_payload(draft)

    first = client.post(url, json=payload, headers=AUTH)
    second = client.post(url, json=payload, headers=AUTH)

    assert first.status_code == 200
    assert second.status_code == 200
    assert second.json() == first.json()
    assert len(calls) == 1


def test_turn_interview_http_request_identity_conflict(client, app, monkeypatch):
    from app.intelligence.workflows import PlainChatOutput

    session_id, draft = _start_interview_test_draft(client, app, monkeypatch)
    interview = app.state.services["turn_interview"]

    monkeypatch.setattr(
        interview.inference,
        "submit_workflow",
        lambda *args, **kwargs: PlainChatOutput(text="Possibly."),
    )

    url = f"/api/v1/sessions/{session_id}/turn-workflow/interview"

    first = client.post(
        url,
        json=_interview_payload(draft),
        headers=AUTH,
    )
    assert first.status_code == 200

    conflicting = client.post(
        url,
        json=_interview_payload(
            draft,
            request_id="question-1",
            message="Can I attack instead?",
        ),
        headers=AUTH,
    )

    assert conflicting.status_code == 409


def test_turn_interview_http_stale_revision(client, app, monkeypatch):
    session_id, draft = _start_interview_test_draft(client, app, monkeypatch)

    url = f"/api/v1/sessions/{session_id}/turn-workflow/interview"
    payload = _interview_payload(draft)
    payload["revision"] += 1

    response = client.post(url, json=payload, headers=AUTH)

    assert response.status_code == 409
    assert response.json()["detail"] == "stale_revision"


def test_turn_interview_http_missing_draft(client, app, monkeypatch):
    session_id, draft = _start_interview_test_draft(client, app, monkeypatch)

    url = f"/api/v1/sessions/{session_id}/turn-workflow/interview"
    payload = _interview_payload(draft)
    payload["draft_id"] = "missing-draft"

    response = client.post(url, json=payload, headers=AUTH)

    assert response.status_code == 404
    assert response.json()["detail"] == "draft_not_found"


def test_turn_interview_http_inference_failure(client, app, monkeypatch):
    session_id, draft = _start_interview_test_draft(client, app, monkeypatch)
    interview = app.state.services["turn_interview"]

    def failing_submit(*args, **kwargs):
        raise RuntimeError("private model failure details")

    monkeypatch.setattr(
        interview.inference,
        "submit_workflow",
        failing_submit,
    )

    url = f"/api/v1/sessions/{session_id}/turn-workflow/interview"

    response = client.post(
        url,
        json=_interview_payload(draft),
        headers=AUTH,
    )

    assert response.status_code == 503
    assert response.json()["detail"] == "Turn interviewer unavailable"
    assert "private model failure details" not in response.text


def test_turn_interview_http_requires_authentication(client, app, monkeypatch):
    session_id, draft = _start_interview_test_draft(client, app, monkeypatch)

    url = f"/api/v1/sessions/{session_id}/turn-workflow/interview"

    post_response = client.post(
        url,
        json=_interview_payload(draft),
    )

    get_response = client.get(
        url,
        params={
            "draft_id": draft["draft_id"],
            "revision": draft["revision"],
        },
    )

    assert post_response.status_code == 401
    assert get_response.status_code == 401


def test_turn_interview_http_does_not_mutate_game_state(client, app, monkeypatch):
    from app.intelligence.workflows import PlainChatOutput

    session_id, draft = _start_interview_test_draft(client, app, monkeypatch)

    store = app.state.services["session"]
    interview = app.state.services["turn_interview"]

    monkeypatch.setattr(
        interview.inference,
        "submit_workflow",
        lambda *args, **kwargs: PlainChatOutput(text="Let's consider that."),
    )

    before_character = store.get_character(session_id)
    before_encounter = store.get_encounter(session_id)
    before_audit = store.list_mutation_audit(session_id)

    response = client.post(
        f"/api/v1/sessions/{session_id}/turn-workflow/interview",
        json=_interview_payload(draft),
        headers=AUTH,
    )

    assert response.status_code == 200
    assert store.get_character(session_id) == before_character
    assert store.get_encounter(session_id) == before_encounter
    assert store.list_mutation_audit(session_id) == before_audit
