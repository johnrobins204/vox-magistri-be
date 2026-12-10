import pytest

from app.schemas.turn import TurnDraftPlan
from app.schemas.turn_plan import TurnPlanProposal
from app.services.repos import SqliteSessionStore
from app.services.turn_draft_service import TurnDraftConflictError, TurnDraftService
from app.type_defs import TurnDraftLifecycleProtocol, TurnPlanGuideProtocol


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


def test_start_uses_one_planner_proposal_and_edited_plan_is_not_replanned():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    class Guide:
        def __init__(self):
            self.calls = 0

        def plan(self, prompt):
            self.calls += 1
            return TurnPlanProposal(
                explanation="Move to cover.",
                plan=TurnDraftPlan.model_validate(
                    {
                        "actor_id": "hero",
                        "steps": [{"kind": "move", "distance_feet": 15}],
                    }
                ),
            )

    guide = Guide()
    assert isinstance(guide, TurnPlanGuideProtocol)
    service = TurnDraftService(store=store, plan_guide=guide)
    first = service.start_turn("s1", "I move to cover")

    assert guide.calls == 1
    assert first.plan.steps[0].kind == "move"

    edited = service.update_draft(
        "s1",
        first.draft_id,
        first.revision,
        plan={
            "actor_id": "hero",
            "steps": [{"kind": "action", "action_id": "dash"}],
        },
    )
    assert guide.calls == 1
    assert edited.plan.steps[0].kind == "action"


def test_missing_optional_plan_guide_is_explicit_and_invalid_collaborator_is_rejected():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    draft = TurnDraftService(store=store, plan_guide=None).start_turn("s1", "I listen")
    assert draft.plan.steps == []

    with pytest.raises(TypeError, match="plan_guide"):
        TurnDraftService(store=store, plan_guide=object())


def test_preview_is_copied_disposable_and_never_mutates(monkeypatch):
    calls = {"tool": 0, "rng": 0, "mutation": 0, "narration": 0}

    class ReadOnlyPreview:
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
    draft = service.start_turn("s1", "Commit me")
    authorized = service.lock_commit("s1", draft.draft_id, draft.revision)
    assert authorized.lifecycle == "active"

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
