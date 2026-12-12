import pytest

from app.schemas.turn import TurnDraftCommitReq
from app.services.turn_draft_service import TurnDraftService
from app.services.turn_workflow_service import TurnWorkflowError, TurnWorkflowService


class DraftStore:
    def __init__(self):
        self.draft = {
            "draft_id": "d-1",
            "session_id": "s-1",
            "revision": 1,
            "lifecycle": "active",
            "prompt": "I move",
            "plan": {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [{"kind": "move", "distance_feet": 5}],
            },
            "validation": {"valid": True, "errors": [], "guidance": []},
        }
        self.commits = []
        self.messages = []
        self.committed_turn = None
        self.display = None

    def get_turn_draft(self, session_id, draft_id=None):
        if session_id != "s-1":
            return None
        if draft_id is not None and draft_id != self.draft["draft_id"]:
            raise KeyError(draft_id)
        return dict(self.draft)

    def commit_turn(self, session_id, **kwargs):
        self.commits.append((session_id, kwargs))
        self.draft["lifecycle"] = "committed"
        self.committed_turn = {
            "id": "committed-1",
            "session_id": session_id,
            "draft_id": kwargs["draft_id"],
            "revision": kwargs["revision"],
            "identity": kwargs["identity"],
            "turn": kwargs["prepared_turn"],
            "committed_at": "2026-01-01T00:00:00Z",
            "receipt": {
                "identity": kwargs["receipt"]["identity"],
                "turn_identity": kwargs["identity"],
                "message_id": "turn-receipt-1",
                "final_intent_message_id": "turn-final-1",
                "evidence": kwargs["receipt"]["evidence"],
            },
        }
        return self.committed_turn

    def create_message(self, session_id, message_id, payload, status="queued"):
        record = {"id": message_id, "session_id": session_id, "status": status, **payload}
        self.messages.append(record)
        return record

    def list_messages(self, session_id):
        return [message for message in self.messages if message["session_id"] == session_id]

    def get_message(self, session_id, message_id):
        return next(
            (
                message
                for message in self.messages
                if message["session_id"] == session_id and message["id"] == message_id
            ),
            None,
        )

    def get_committed_turn(self, session_id, turn_identity):
        if self.committed_turn is None:
            return None
        if self.committed_turn["session_id"] != session_id:
            return None
        if turn_identity not in {
            self.committed_turn["id"],
            self.committed_turn["draft_id"],
            self.committed_turn["identity"],
        }:
            return None
        return self.committed_turn

    def get_encounter(self, session_id):
        return None

    def save_committed_turn_display(
        self,
        session_id,
        turn_identity,
        *,
        status,
        narration=None,
        display_error=None,
        retryable=False,
        declaration_message_id=None,
        reply_message_id=None,
    ):
        self.display = {
            "session_id": session_id,
            "turn_identity": turn_identity,
            "status": status,
            "narration": narration,
            "display_error": display_error,
            "retryable": retryable,
            "declaration_message_id": declaration_message_id,
            "reply_message_id": reply_message_id,
        }
        return self.display

    def get_committed_turn_display(self, session_id, turn_identity):
        if (
            self.display is not None
            and self.display["session_id"] == session_id
            and self.display["turn_identity"] == turn_identity
        ):
            return self.display
        return None


class Economy:
    @staticmethod
    def encounter_document():
        return {
            "id": "e-1",
            "active": True,
            "round": 1,
            "active_participant_id": "hero",
            "participants": [
                {
                    "id": "hero",
                    "name": "Hero",
                    "side": "player",
                    "initiative": 10,
                    "hp_current": 10,
                    "hp_max": 10,
                    "conditions": [],
                    "character_link": True,
                    "order": 0,
                    "npc_profile": None,
                }
            ],
            "ruleset": "5.5e",
            "actor_economies": {
                "hero": {
                    "participant_id": "hero",
                    "ruleset": "5.5e",
                    "movement": {
                        "walk_remaining": 30,
                        "fly_remaining": 0,
                        "swim_remaining": 0,
                        "climb_remaining": 0,
                        "burrow_remaining": 0,
                    },
                    "finite": {
                        "action_remaining": 1,
                        "bonus_remaining": 1,
                        "reaction_remaining": 1,
                    },
                    "plan": {
                        "total_steps": 0,
                        "completed_steps": 0,
                    },
                }
            },
        }

    def prepare_plan(self, session_id, plan, **kwargs):
        class Prepared:
            pass

        prepared = Prepared()
        prepared.encounter = self.encounter_document()
        prepared.character = None
        prepared.npc_profile = None
        prepared.resolved_steps = ()
        prepared.plan = plan.model_dump(mode="json")
        return prepared

    def preview(self, plan, encounter, **kwargs):
        return self.prepare_plan("s-1", plan, **kwargs)

    def prepare_commit(self, plan, encounter, **kwargs):
        return self.prepare_plan("s-1", plan, **kwargs)

    def commit_step(self, session_id, plan, **kwargs):
        return {"encounter": self.encounter_document(), "audit": {"id": "audit-1"}}


class Tools:
    def __init__(self, narration_error=None):
        self.calls = []
        self.narration_error = narration_error

    def list_tools(self):
        return {"narrate": "app.intelligence.tools.narrate"}

    def preflight(self, name, args="", context=None):
        return {"text": "valid", "meta": {"tool": name, "preflight": True}}

    def invoke(self, name, args="", context=None):
        self.calls.append((name, args, context))
        if name == "narrate" and self.narration_error is not None:
            raise self.narration_error
        return {"text": "Committed narration", "meta": {"tool": name}}


class PreviewDraftService(TurnDraftService):
    def _record_interview(self, *args, **kwargs):
        return None


def test_commit_draft_prepares_then_submits_one_store_commit(monkeypatch):
    store = DraftStore()
    tools = Tools()
    economy = Economy()
    service = TurnWorkflowService(tools, store, object(), action_economy=economy)

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))
    assert len(store.commits) == 1
    assert result["status"] == "success"
    assert result["narration"] is None
    assert tools.calls == []
    commit = store.commits[0][1]
    assert commit["final_intent"]["content"] == "I move"
    assert commit["receipt"]["turn_identity"] == "d-1:1"
    assert commit["receipt"]["identity"].startswith("receipt:")
    evidence = commit["receipt"]["evidence"]
    assert evidence["identity"] == "d-1:1"
    assert evidence["draft_id"] == "d-1"
    assert evidence["revision"] == 1


def test_commit_programmer_error_is_not_treated_as_missing_capability():
    class BrokenEconomy(Economy):
        def prepare_plan(self, *args, **kwargs):
            raise AttributeError("broken economy preparation")

        def preview(self, *args, **kwargs):
            raise AssertionError("must not fall back to preview")

    service = TurnWorkflowService(
        Tools(),
        DraftStore(),
        object(),
        action_economy=BrokenEconomy(),
    )

    with pytest.raises(TurnWorkflowError, match="broken economy preparation"):
        service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))


def test_repeated_commit_replays_the_same_receipt_without_mutation():
    store = DraftStore()
    tools = Tools()
    service = TurnWorkflowService(tools, store, object(), action_economy=Economy())
    request = TurnDraftCommitReq(draft_id="d-1", revision=1)

    first = service.commit_draft("s-1", request)
    replay = service.commit_draft("s-1", request)

    assert len(store.commits) == 1
    assert tools.calls == []
    assert replay["receipt"] == first["receipt"]
    assert replay["committed_turn"] == first["committed_turn"]
    assert replay["status"] == "success"
    assert replay["committed"] is True


def test_stale_draft_writes_nothing(monkeypatch):
    store = DraftStore()
    tools = Tools()
    economy = Economy()
    service = TurnWorkflowService(tools, store, object(), action_economy=economy)

    with pytest.raises(TurnWorkflowError, match="stale_revision"):
        service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=99))

    assert store.commits == []
    assert store.messages == []
    assert tools.calls == []


def test_narration_failure_after_commit_is_display_only():
    store = DraftStore()
    tools = Tools(
        narration_error=__import__("app.intelligence.tools", fromlist=["ToolError"]).ToolError(
            "display failed"
        )
    )
    service = TurnWorkflowService(tools, store, object(), action_economy=Economy())

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert len(store.commits) == 1
    assert result["status"] == "success"
    assert result["narration"] is None
    assert store.draft["lifecycle"] == "committed"
    assert result["retryable"] is False
    assert result["action_evidence"] == result["outcomes"]
    assert tools.calls == []


def test_display_state_failure_is_surfaced_as_retryable_display_failure():
    class FailingDisplayStore(DraftStore):
        def save_committed_turn_display(self, *args, **kwargs):
            raise RuntimeError("display database unavailable")

    store = FailingDisplayStore()
    service = TurnWorkflowService(Tools(), store, object(), action_economy=Economy())

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert result["status"] == "success"
    assert result["retryable"] is False
    assert result["narration"] is None
    assert len(store.commits) == 1


def test_preview_runs_plan_and_tool_preflight_without_writes_or_rng():
    class PreviewStore(DraftStore):
        def __init__(self):
            super().__init__()
            self.draft["plan"] = {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [
                    {
                        "kind": "action",
                        "action_id": "attack",
                        "tool": "attack",
                        "args": "sword vs 12",
                        "target_id": "foe",
                    }
                ],
            }

    class PreviewEconomy(Economy):
        def __init__(self):
            self.calls = []

        def prepare_plan(self, session_id, plan):
            self.calls.append((session_id, plan))
            return super().prepare_plan(session_id, plan)

    class PreviewTools(Tools):
        def preflight(self, name, args="", context=None):
            self.calls.append(("preflight", name, args, context))
            return {"text": "valid", "meta": {"preflight": True}}

    store = PreviewStore()
    tools = PreviewTools()
    economy = PreviewEconomy()
    draft_service = PreviewDraftService(
        store=store,
        preview_collaborator=economy,
        tool_service=tools,
    )
    service = TurnWorkflowService(
        tools,
        store,
        object(),
        action_economy=economy,
        draft_service=draft_service,
    )

    result = service.preview_draft("s-1", "d-1", 1)

    assert result.validation.valid is True
    assert store.commits == []
    assert store.messages == []
    assert [call[0] for call in tools.calls] == ["preflight"]
    assert len(economy.calls) == 1


def test_preview_invalid_tool_step_is_admin_error_and_non_authoritative():
    class InvalidStore(DraftStore):
        def __init__(self):
            super().__init__()
            self.draft["plan"]["steps"] = [
                {
                    "kind": "action",
                    "action_id": "attack",
                    "tool": "unknown",
                    "args": "bad",
                    "target_id": "foe",
                }
            ]

    class InvalidTools(Tools):
        def preflight(self, name, args="", context=None):
            raise __import__("app.intelligence.tools", fromlist=["ToolError"]).ToolError(
                "step 1: unknown tool; choose roll or attack"
            )

    store = InvalidStore()
    draft_service = PreviewDraftService(
        store=store,
        preview_collaborator=Economy(),
        tool_service=InvalidTools(),
    )
    invalid_tools = draft_service.tool_service
    service = TurnWorkflowService(
        invalid_tools,
        store,
        object(),
        action_economy=Economy(),
        draft_service=draft_service,
    )

    result = service.preview_draft("s-1", "d-1", 1)

    assert result.validation.valid is False
    assert "step 1" in result.validation.errors[0]
    assert result.samples == []


def test_missing_draft_setup_fails_closed_without_capability_probe():
    service = TurnWorkflowService(Tools(), DraftStore(), object(), action_economy=Economy())

    with pytest.raises(TurnWorkflowError, match="Draft lifecycle service unavailable"):
        service.preview_draft("s-1", "d-1", 1)


def test_later_tool_failure_leaves_attack_and_economy_uncommitted():
    class FailingStore(DraftStore):
        def __init__(self):
            super().__init__()
            self.draft["plan"] = {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [
                    {
                        "kind": "action",
                        "action_id": "attack",
                        "tool": "attack",
                        "args": "sword vs 12",
                        "target_id": "foe",
                    },
                    {"kind": "action", "action_id": "dash", "tool": "roll", "args": "1d20"},
                ],
            }

    class FailingTools(Tools):
        def preflight(self, name, args="", context=None):
            return {"text": "valid", "meta": {}}

        def invoke(self, name, args="", context=None):
            self.calls.append((name, args, context))
            if name == "attack":
                return {
                    "text": "hit",
                    "meta": {
                        "pending_effect": {
                            "kind": "combat.damage",
                            "amount": 4,
                            "target_id": "foe",
                        }
                    },
                }
            raise __import__("app.intelligence.tools", fromlist=["ToolError"]).ToolError(
                "later failure"
            )

    store = FailingStore()
    service = TurnWorkflowService(
        FailingTools(),
        store,
        object(),
        action_economy=Economy(),
    )

    with pytest.raises(TurnWorkflowError, match="later failure"):
        service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert store.commits == []
    assert store.messages == []
    assert store.draft["lifecycle"] == "active"
