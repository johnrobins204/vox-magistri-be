import pytest

from app.repos import SqliteSessionStore
from app.schemas.action_economy import ActionEconomyPlan
from app.services.turn.turn_draft_service import (
    TurnDraftConflictError,
    TurnDraftService,
    TurnDraftServiceError,
)
from app.type_defs import TurnDraftLifecycleProtocol
from tests.fixtures.turn_helpers import attack_both_plan


def service_for_unit(preview_collaborator=None):
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    return TurnDraftService(store=store, preview_collaborator=preview_collaborator)


def test_concrete_draft_service_satisfies_lifecycle_protocol():
    assert isinstance(service_for_unit(), TurnDraftLifecycleProtocol)


def test_start_and_resume_return_one_active_draft():
    service = service_for_unit()
    first = service.start_turn("s1", "I listen")
    resumed = service.start_turn("s1", "I listen")

    assert first.draft_id == resumed.draft_id
    assert first.revision == resumed.revision == 1
    assert first.lifecycle == "active"
    assert service.resume_turn("s1").draft_id == first.draft_id


def test_update_changes_editable_data_and_stale_revision_is_deterministic():
    service = service_for_unit()
    draft = service.start_turn("s1", "First")

    updated = service.update_draft(
        "s1",
        draft.draft_id,
        draft.revision,
        prompt="Second",
        plan={
            "actor_id": "hero-1",
            "steps": [
                {"kind": "action", "action_id": "attack", "args": "sword", "target_id": "goblin-1"},
                {"kind": "move", "distance_feet": 10},
            ],
        },
    )
    assert updated.revision == 2
    assert updated.prompt == "Second"
    assert [step.kind for step in updated.plan.steps] == ["action", "move"]
    assert updated.plan.steps[0].target_id == "goblin-1"

    with pytest.raises(TurnDraftConflictError) as exc:
        service.update_draft("s1", draft.draft_id, draft.revision, prompt="Stale")
    assert exc.value.code == "stale_revision"
    assert exc.value.current_revision == 2


def test_start_creates_editable_plan_without_invoking_planner():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    class Guide:
        def __init__(self):
            self.calls = 0

        def plan(self, prompt):
            self.calls += 1
            raise AssertionError("Automatic planning is disabled")

    guide = Guide()
    service = TurnDraftService(store=store, plan_guide=guide)

    first = service.start_turn("s1", "I move to cover")

    assert guide.calls == 0
    assert first.plan.steps == []

    edited = service.update_draft(
        "s1",
        first.draft_id,
        first.revision,
        plan={
            "actor_id": "hero",
            "steps": [{"kind": "action", "action_id": "dash"}],
        },
    )

    assert guide.calls == 0
    assert edited.plan.steps[0].kind == "action"
    assert edited.revision == first.revision + 1


def test_missing_optional_plan_guide_is_explicit():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    draft = TurnDraftService(store=store, plan_guide=None).start_turn("s1", "I listen")
    assert draft.plan.steps == []


def test_model_plan_that_overspends_is_saved_invalid_and_commit_rejects():
    from app.services.action_economy.action_economy_transitions import ActionEconomyError

    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    class RejectingPreview:
        def prepare_plan(self, session_id, plan):
            assert session_id == "s1"
            assert plan.steps[0].distance_feet == 40
            raise ActionEconomyError("movement budget exceeded")

    draft = TurnDraftService(store=store, preview_collaborator=RejectingPreview()).start_turn(
        "s1",
        "Move to cover",
        plan={
            "actor_id": "hero",
            "steps": [{"kind": "move", "distance_feet": 40}],
        },
    )

    assert draft.validation.valid is False
    assert "movement budget exceeded" in draft.validation.errors
    with pytest.raises(TurnDraftServiceError, match="Draft validation failed"):
        TurnDraftService(store=store).lock_commit("s1", draft.draft_id, draft.revision)


def test_preview_receives_shared_step_metadata_and_targets():
    class Preview:
        def __init__(self):
            self.plan = None

        def prepare_plan(self, session_id, plan):
            assert session_id == "s1"
            self.plan = plan

    preview = Preview()
    draft = service_for_unit(preview).start_turn(
        "s1",
        "Attack both goblins",
        plan=attack_both_plan(),
    )

    assert draft.validation.valid is True
    assert isinstance(preview.plan, ActionEconomyPlan)
    step = preview.plan.steps[0]
    assert step.tool == "attack"
    assert step.args == "sword vs 12"
    assert step.target_id == "goblin-1"
    assert step.target_ids == ["goblin-1", "goblin-2"]


def test_preview_preflight_receives_shared_step_metadata_and_targets():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    class Tools:
        def __init__(self):
            self.calls = []

        def preflight(self, name, args, context):
            self.calls.append((name, args, context))
            return {"text": "valid", "meta": {"tool": name}}

    tools = Tools()
    service = TurnDraftService(store=store, tool_service=tools)
    draft = service.start_turn(
        "s1",
        "Attack both goblins",
        plan=attack_both_plan(),
    )

    response = service.preview("s1", draft.draft_id, draft.revision)

    assert response.validation.valid is True
    name, args, context = tools.calls[0]
    assert name == "attack"
    assert args == "sword vs 12"
    assert context["target_id"] == "goblin-1"
    assert context["target_ids"] == ["goblin-1", "goblin-2"]
    assert context["actor_id"] == "hero"


def test_unavailable_planner_does_not_block_conversational_draft():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    class NoPlanGuide:
        def plan(self, prompt):
            raise AssertionError("Planner must not run")

    service = TurnDraftService(store=store, plan_guide=NoPlanGuide())

    draft = service.start_turn("s1", "Attack the ogre")

    assert draft.lifecycle == "active"
    assert draft.plan.steps == []

    with pytest.raises(TurnDraftServiceError, match="Draft plan is empty"):
        service.lock_commit("s1", draft.draft_id, draft.revision)

    persisted = store.get_turn_draft("s1", draft.draft_id)
    assert persisted["lifecycle"] == "active"


def test_preview_is_copied_disposable_and_never_mutates(monkeypatch):
    calls = {"tool": 0, "rng": 0, "mutation": 0, "narration": 0}

    class ReadOnlyPreview:
        def prepare_plan(self, session_id, plan):
            return None

        def guidance(self, draft):
            return ["Keep the plan within 20 steps"]

        def sample_roll(self):
            calls["rng"] += 1
            return {"die": "d20", "value": 17, "authoritative": False}

        def mutate(self):
            calls["mutation"] += 1

    service = service_for_unit(ReadOnlyPreview())
    draft = service.start_turn("s1", "Attack")
    preview = service.preview("s1", draft.draft_id, draft.revision)

    assert preview.draft.model_dump() == draft.model_dump()
    assert preview.draft is not draft
    assert preview.guidance
    assert preview.samples == []
    assert calls == {"tool": 0, "rng": 0, "mutation": 0, "narration": 0}
    assert service.resume_turn("s1").revision == 1


def test_cancel_and_restart_tombstone_and_fresh_draft():
    service = service_for_unit()
    first = service.start_turn("s1", "Ready")
    canceled = service.cancel_turn("s1", first.draft_id, first.revision)
    assert canceled.lifecycle == "canceled"

    with pytest.raises(TurnDraftConflictError) as stale:
        service.update_draft("s1", first.draft_id, first.revision, prompt="Too late")
    assert stale.value.code == "draft_not_active"

    restarted = service.restart_turn("s1", first.draft_id, first.revision)
    assert restarted.draft_id != first.draft_id
    assert restarted.revision == 1
    assert restarted.lifecycle == "active"


def test_commit_authorization_revalidates_without_terminalizing_draft():
    service = service_for_unit()

    draft = service.start_turn(
        "s1",
        "Commit me",
        plan={
            "actor_id": "hero",
            "steps": [{"kind": "move", "distance_feet": 15}],
        },
    )

    authorized = service.lock_commit("s1", draft.draft_id, draft.revision)

    assert authorized.lifecycle == "active"
    assert authorized.plan.steps[0].kind == "move"

    with pytest.raises(TurnDraftConflictError) as stale:
        service.lock_commit("s1", draft.draft_id, draft.revision + 1)

    assert stale.value.code == "stale_revision"


def test_store_authority_resumes_durable_draft_after_service_restart(tmp_path):
    path = str(tmp_path / "draft-restart.db")
    first_store = SqliteSessionStore(path)
    first_store.create_session("s1")
    first = TurnDraftService(store=first_store).start_turn("s1", "Durable")
    first_store.close()

    reopened = SqliteSessionStore(path)
    try:
        resumed = TurnDraftService(store=reopened).resume_turn("s1")
        assert resumed.draft_id == first.draft_id
        assert resumed.revision == first.revision
        assert resumed.prompt == "Durable"
    finally:
        reopened.close()


def test_foreign_session_cannot_read_or_mutate_durable_draft(tmp_path):
    store = SqliteSessionStore(str(tmp_path / "draft-scope.db"))
    store.create_session("s1")
    store.create_session("s2")
    service = TurnDraftService(store=store)
    draft = service.start_turn("s1", "Private")
    try:
        with pytest.raises(TurnDraftConflictError, match="draft_not_found"):
            service.update_draft("s2", draft.draft_id, draft.revision, prompt="Leaked")
        with pytest.raises(TurnDraftConflictError, match="draft_not_found"):
            service.preview("s2", draft.draft_id, draft.revision)
        assert store.get_turn_draft("s1")["prompt"] == "Private"
    finally:
        store.close()


def test_start_turn_is_conversational_first_even_with_planner_configured():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    class ForbiddenGuide:
        def plan(self, prompt):
            raise AssertionError(
                "Starting a turn must not invoke the JSON planner"
            )

    service = TurnDraftService(
        store=store,
        plan_guide=ForbiddenGuide(),
    )

    draft = service.start_turn(
        "s1",
        "I want to understand my options before acting.",
    )

    assert draft.lifecycle == "active"
    assert draft.revision == 1
    assert draft.prompt == "I want to understand my options before acting."
    assert draft.plan.steps == []
    assert draft.plan.actor_id == "player"

    resumed = service.start_turn("s1", "Another question")

    assert resumed.draft_id == draft.draft_id
    assert resumed.revision == draft.revision


def test_start_turn_preserves_explicit_player_plan():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    class ForbiddenGuide:
        def plan(self, prompt):
            raise AssertionError("Explicit plans must not invoke the planner")

    service = TurnDraftService(
        store=store,
        plan_guide=ForbiddenGuide(),
    )

    draft = service.start_turn(
        "s1",
        "I move toward cover.",
        plan={
            "actor_id": "hero",
            "steps": [
                {
                    "kind": "move",
                    "distance_feet": 15,
                }
            ],
        },
    )

    assert draft.plan.actor_id == "hero"
    assert len(draft.plan.steps) == 1
    assert draft.plan.steps[0].kind == "move"
    assert draft.plan.steps[0].distance_feet == 15


def test_conversational_draft_cannot_commit_without_mechanical_steps():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    service = TurnDraftService(store=store)

    draft = service.start_turn(
        "s1",
        "I want to discuss my options.",
    )

    assert draft.lifecycle == "active"
    assert draft.plan.steps == []

    with pytest.raises(
        TurnDraftServiceError,
        match="Draft plan is empty",
    ):
        service.lock_commit(
            "s1",
            draft.draft_id,
            draft.revision,
        )

    persisted = store.get_turn_draft("s1", draft.draft_id)

    assert persisted["lifecycle"] == "active"
    assert persisted["revision"] == 1
