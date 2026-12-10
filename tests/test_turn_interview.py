from app.schemas.turn_plan import TurnPlanProposal
from app.services.repos import SqliteSessionStore
from app.services.turn_draft_service import TurnDraftService
from app.type_defs import MessageKind


def test_start_records_one_ordered_admin_interview_without_mechanics():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    service = TurnDraftService(store=store)

    draft = service.start_turn("s1", "I inspect the room")
    rows = store.list_messages("s1")

    assert len(rows) == 2
    assert rows[0]["role"] == "user"
    assert rows[1]["role"] == "assistant"
    assert rows[0]["content"] == "I inspect the room"
    assert rows[0]["meta"]["kind"] == MessageKind.ADMIN.value
    assert rows[1]["meta"]["kind"] == MessageKind.ADMIN.value
    assert rows[0]["meta"]["draft_id"] == draft.draft_id
    assert rows[1]["meta"]["reply_to"] == rows[0]["id"]
    assert rows[1]["meta"]["authoritative"] is False


def test_preview_records_disposable_guidance_and_samples_without_mutation():
    calls = {"mutation": 0, "rng": 0, "inference": 0, "economy": 0}

    class ForbiddenPreview:
        def guidance(self, draft):
            calls["economy"] += 1
            return ["Do not resolve mechanics yet"]

        def sample_roll(self):
            calls["rng"] += 1
            return {"value": 20}

        def mutate(self):
            calls["mutation"] += 1

    store = SqliteSessionStore(":memory:")
    store.create_session("s1")
    service = TurnDraftService(store=store, preview_collaborator=ForbiddenPreview())
    draft = service.start_turn("s1", "I attack")

    first = service.preview("s1", draft.draft_id, draft.revision)
    second = service.preview("s1", draft.draft_id, draft.revision)
    rows = store.list_messages("s1")

    assert first.draft.model_dump() == second.draft.model_dump()
    assert calls == {"mutation": 0, "rng": 0, "inference": 0, "economy": 0}
    interview = [row for row in rows if row["meta"].get("draft_id") == draft.draft_id]
    guidance = [row for row in interview if row["meta"].get("turn_interview") == "guidance"]
    assert len(guidance) == 1
    assert all(row["meta"]["kind"] == MessageKind.ADMIN.value for row in interview)
    assert all(row["meta"].get("authoritative") is not True for row in interview)


def test_planner_fallback_is_admin_and_does_not_create_a_second_draft():
    store = SqliteSessionStore(":memory:")
    store.create_session("s1")

    class RetryableGuide:
        def plan(self, prompt):
            return TurnPlanProposal(
                explanation="Planner unavailable; retry the intent.",
                plan=None,
                retryable=True,
            )

    service = TurnDraftService(store=store, plan_guide=RetryableGuide())
    draft = service.start_turn("s1", "I try something")
    repeated = service.start_turn("s1", "I try something")

    assert repeated.draft_id == draft.draft_id
    rows = store.list_messages("s1")
    guidance = [row for row in rows if row["meta"].get("turn_interview") == "guidance"]
    assert len(guidance) == 1
    assert "Retry" in guidance[0]["content"] or "retry" in guidance[0]["content"]
