import pytest

from app.schemas.action_economy import ActionEconomyPlan
from app.schemas.turn import TurnDraftCommitReq
from app.services.turn.turn_workflow_service import TurnWorkflowError, TurnWorkflowService
from tests.fixtures.turn_helpers import turn_encounter_document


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
        return turn_encounter_document(encounter_id="e-1")

    def prepare_plan(self, session_id, plan, **kwargs):
        self.prepared_plan = plan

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
        self.preflight_calls = []
        self.narration_error = narration_error

    def list_tools(self):
        return {"narrate": "app.intelligence.tools.narrate"}

    def preflight(self, name, args="", context=None):
        self.preflight_calls.append((name, args, context))
        return {"text": "valid", "meta": {"tool": name, "preflight": True}}

    def invoke(self, name, args="", context=None):
        self.calls.append((name, args, context))
        if name == "narrate" and self.narration_error is not None:
            raise self.narration_error
        return {"text": "Committed narration", "meta": {"tool": name}}


def test_commit_draft_prepares_then_submits_one_store_commit(monkeypatch):
    store = DraftStore()
    tools = Tools()
    economy = Economy()
    service = TurnWorkflowService(tools, store, action_economy=economy)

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


def test_commit_preserves_shared_step_metadata_for_preflight_and_execution():
    store = DraftStore()
    store.draft["plan"]["steps"] = [
        {
            "kind": "action",
            "action_id": "attack",
            "tool": "attack",
            "args": "sword vs 12",
            "target_id": "goblin-1",
            "target_ids": ["goblin-1", "goblin-2"],
        }
    ]
    economy = Economy()
    tools = Tools()
    service = TurnWorkflowService(tools, store, action_economy=economy)

    service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert isinstance(economy.prepared_plan, ActionEconomyPlan)
    step = economy.prepared_plan.steps[0]
    assert step.tool == "attack"
    assert step.args == "sword vs 12"
    assert step.target_id == "goblin-1"
    assert step.target_ids == ["goblin-1", "goblin-2"]
    assert tools.preflight_calls[0][2]["target_ids"] == ["goblin-1", "goblin-2"]
    assert tools.calls[0][2]["target_ids"] == ["goblin-1", "goblin-2"]


def test_commit_programmer_error_is_not_treated_as_missing_capability():
    class BrokenEconomy(Economy):
        def prepare_plan(self, *args, **kwargs):
            raise AttributeError("broken economy preparation")

        def preview(self, *args, **kwargs):
            raise AssertionError("must not fall back to preview")

    service = TurnWorkflowService(
        Tools(),
        DraftStore(),
        action_economy=BrokenEconomy(),
    )

    with pytest.raises(TurnWorkflowError, match="broken economy preparation"):
        service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))


def test_repeated_commit_replays_the_same_receipt_without_mutation():
    store = DraftStore()
    tools = Tools()
    service = TurnWorkflowService(tools, store, action_economy=Economy())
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
    service = TurnWorkflowService(tools, store, action_economy=economy)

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
    service = TurnWorkflowService(tools, store, action_economy=Economy())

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
    service = TurnWorkflowService(Tools(), store, action_economy=Economy())

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert result["status"] == "success"
    assert result["retryable"] is False
    assert result["narration"] is None
    assert len(store.commits) == 1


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
        action_economy=Economy(),
    )

    with pytest.raises(TurnWorkflowError, match="later failure"):
        service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert store.commits == []
    assert store.messages == []
    assert store.draft["lifecycle"] == "active"


def test_commit_marks_copied_pending_effects_before_persisting_payload():
    class AttackStore(DraftStore):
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
                        "args": "sword vs foe",
                        "target_id": "foe",
                    }
                ],
            }

    original_effect = {
        "kind": "combat.damage",
        "amount": 4,
        "target_id": "foe",
    }

    class AttackTools(Tools):
        def invoke(self, name, args="", context=None):
            self.calls.append((name, args, context))
            return {"text": "hit", "meta": {"pending_effect": original_effect}}

    store = AttackStore()
    service = TurnWorkflowService(
        AttackTools(),
        store,
        action_economy=Economy(),
    )
    request = TurnDraftCommitReq(draft_id="d-1", revision=1)

    result = service.commit_draft("s-1", request)
    persisted = store.commits[0][1]
    prepared = persisted["prepared_turn"]
    prepared_tool_meta = prepared["tool_results"][0]["result"]["meta"]
    prepared_outcome_meta = prepared["outcomes"][0]["result"]["meta"]
    evidence_meta = persisted["receipt"]["evidence"]["outcomes"][0]["result"]["meta"]
    returned_meta = result["outcomes"][0]["result"]["meta"]
    action_meta = result["action_evidence"][0]["result"]["meta"]
    replay_meta = service.commit_draft("s-1", request)["outcomes"][0]["result"]["meta"]

    for meta in (
        prepared_tool_meta,
        prepared_outcome_meta,
        evidence_meta,
        returned_meta,
        action_meta,
        replay_meta,
    ):
        assert meta["committed"] is True
        assert meta["committed_effect"] == original_effect
        assert meta["pending_effect"] is None

    assert prepared_tool_meta is not prepared_outcome_meta
    assert prepared_tool_meta["committed_effect"] is not original_effect
    assert prepared_tool_meta["committed_effect"] is not prepared_outcome_meta["committed_effect"]
    assert returned_meta["committed_effect"] is not action_meta["committed_effect"]


def test_commit_rejects_empty_conversational_plan_before_execution():
    from unittest.mock import MagicMock

    from app.schemas.turn import TurnDraftCommitReq
    from app.services.turn.turn_workflow_commit import TurnWorkflowError
    from app.services.turn.turn_workflow_service import TurnWorkflowService

    store = MagicMock()

    store.get_turn_draft.return_value = {
        "draft_id": "d-1",
        "session_id": "s-1",
        "revision": 1,
        "lifecycle": "active",
        "prompt": "I want to discuss my options.",
        "plan": {
            "actor_id": "player",
            "ruleset": "5.5e",
            "steps": [],
        },
        "validation": {
            "valid": True,
            "errors": [],
            "guidance": [],
        },
    }

    store.get_committed_turn.return_value = None

    tools = MagicMock()
    economy = MagicMock()

    service = TurnWorkflowService(
        tools,
        store,
        action_economy=economy,
    )

    with pytest.raises(TurnWorkflowError, match="Draft plan is empty"):
        service.commit_draft(
            "s-1",
            TurnDraftCommitReq(draft_id="d-1", revision=1),
        )

    economy.prepare_plan.assert_not_called()
    economy.prepare_commit.assert_not_called()
    tools.invoke.assert_not_called()
    store.commit_turn.assert_not_called()
