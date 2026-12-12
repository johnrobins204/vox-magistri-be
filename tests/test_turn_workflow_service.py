import pytest

from app.intelligence.tools import ToolError
from app.schemas.turn import TurnDeclarationReq
from app.services.encounter_service import EncounterError


class StubToolService:
    def __init__(self, action=None, narration=None, error=None):
        self.action = action
        self.narration = narration or {"text": "The scene unfolds.", "meta": {"tool": "narrate"}}
        self.error = error
        self.calls = []

    def invoke(self, name, args="", context=None):
        self.calls.append((name, args, context))
        if self.error is not None:
            raise self.error
        if name == "narrate":
            return self.narration
        return self.action


class StubStore:
    def __init__(self):
        self.messages = []

    def create_message(self, session_id, message_id, payload, status="queued"):
        record = {
            "session_id": session_id,
            "id": message_id,
            "status": status,
            **payload,
        }
        self.messages.append(record)
        return record

    def get_encounter(self, session_id):
        return None


class StubEncounterService:
    def __init__(self, result=None, error=None):
        self.result = result
        self.error = error
        self.calls = []

    def advance(self, session_id):
        self.calls.append(session_id)
        if self.error is not None:
            raise self.error
        return self.result


class StubDraftLifecycleService:
    def start_turn(self, session_id, prompt="", plan=None):
        raise AssertionError("not called")

    def update_draft(self, session_id, draft_id, revision, *, prompt=None, plan=None):
        raise AssertionError("not called")

    def preview(self, session_id, draft_id, revision):
        raise AssertionError("not called")

    def record_interview_error(self, session_id, draft_id, revision, message, code):
        raise AssertionError("not called")

    def cancel_turn(self, session_id, draft_id, revision):
        raise AssertionError("not called")

    def restart_turn(self, session_id, draft_id, revision):
        raise AssertionError("not called")

    def lock_commit(self, session_id, draft_id, revision):
        raise AssertionError("not called")


def test_declared_draft_service_is_the_only_workflow_draft_attribute():
    from app.services.turn_workflow_service import TurnWorkflowService

    draft_service = StubDraftLifecycleService()
    service = TurnWorkflowService(
        StubToolService(),
        StubStore(),
        StubEncounterService(),
        draft_service=draft_service,
    )

    assert service.draft_service is draft_service
    assert not hasattr(service, "draft")
    assert not hasattr(service, "turn_draft")


def test_test_double_satisfies_draft_lifecycle_protocol():
    from app.type_defs import TurnDraftLifecycleProtocol

    assert isinstance(StubDraftLifecycleService(), TurnDraftLifecycleProtocol)


def declaration(payload):
    return TurnDeclarationReq.model_validate(payload)


def test_action_dispatches_roll_then_narrate():
    from app.services.turn_workflow_service import TurnWorkflowService

    tools = StubToolService(action={"text": "Rolled 9", "meta": {"tool": "roll"}})
    result = TurnWorkflowService(tools, StubStore(), StubEncounterService()).execute(
        "s-1",
        declaration({"kind": "action", "action": {"tool": "roll", "args": "2d6"}}),
    )

    assert tools.calls[0][:2] == ("roll", "2d6")
    assert tools.calls[0][2] == {"session_id": "s-1", "target_id": None}
    assert tools.calls[1][0:2] == ("narrate", "Rolled 9")
    assert "Rolled 9" in tools.calls[1][1]
    assert result["action_result"]["text"] == "Rolled 9"


def test_combination_dispatches_attack_and_combines_dialogue():
    from app.services.turn_workflow_service import TurnWorkflowService

    tools = StubToolService(action={"text": "Hit for 7", "meta": {"tool": "attack"}})
    result = TurnWorkflowService(tools, StubStore(), StubEncounterService()).execute(
        "s-1",
        declaration(
            {
                "kind": "combination",
                "dialogue_text": "I attack!",
                "action": {"tool": "attack", "args": "goblin", "target_id": "goblin"},
            }
        ),
    )

    assert [call[0] for call in tools.calls] == ["attack", "narrate"]
    assert "I attack!" in tools.calls[1][1]
    assert "Hit for 7" in tools.calls[1][1]
    assert result["action_result"]["text"] == "Hit for 7"
    assert result["narration"]["text"] == "The scene unfolds."


def test_dialogue_only_narrates_without_action():
    from app.services.turn_workflow_service import TurnWorkflowService

    tools = StubToolService()
    TurnWorkflowService(tools, StubStore(), StubEncounterService()).execute(
        "s-1",
        declaration({"kind": "dialogue", "dialogue_text": "I answer the guard."}),
    )

    assert [call[0] for call in tools.calls] == ["narrate"]
    assert tools.calls[0][1] == "I answer the guard."


def test_advance_runs_after_narration():
    from app.services.turn_workflow_service import TurnWorkflowService

    tools = StubToolService()
    encounters = StubEncounterService(result={"active": True, "round": 2})
    result = TurnWorkflowService(tools, StubStore(), encounters).execute(
        "s-1",
        declaration({"kind": "dialogue", "dialogue_text": "Onward"}),
        advance=True,
    )

    assert encounters.calls == ["s-1"]
    assert result["advanced"] is True
    assert result["encounter"] == {"active": True, "round": 2}


def test_missing_encounter_is_not_raised():
    from app.services.turn_workflow_service import TurnWorkflowService

    encounters = StubEncounterService(error=EncounterError(400, "No active encounter"))
    result = TurnWorkflowService(StubToolService(), StubStore(), encounters).execute(
        "s-1",
        declaration({"kind": "dialogue", "dialogue_text": "Wait"}),
        advance=True,
    )

    assert encounters.calls == ["s-1"]
    assert result["advanced"] is False
    assert result["encounter"] is None


def test_persists_declaration_then_narration():
    from app.services.turn_workflow_service import TurnWorkflowService

    store = StubStore()
    result = TurnWorkflowService(StubToolService(), store, StubEncounterService()).execute(
        "s-1",
        declaration({"kind": "dialogue", "dialogue_text": "Hello"}),
    )

    assert len(store.messages) == 2
    declaration_message, reply = store.messages
    assert declaration_message["role"] == "user"
    assert declaration_message["meta"]["kind"] == "narrative"
    assert reply["role"] == "assistant"
    assert reply["meta"]["kind"] == "narrative"
    assert reply["meta"]["reply_to"] == declaration_message["id"]
    assert result["declaration_message_id"] == declaration_message["id"]
    assert result["reply_message_id"] == reply["id"]


def test_tool_error_prevents_narration_and_writes():
    from app.services.turn_workflow_service import TurnWorkflowError, TurnWorkflowService

    store = StubStore()
    encounters = StubEncounterService()
    tools = StubToolService(error=ToolError("Bad roll"))
    with pytest.raises(TurnWorkflowError, match="Bad roll"):
        TurnWorkflowService(tools, store, encounters).execute(
            "s-1",
            declaration({"kind": "action", "action": {"tool": "roll", "args": "2d6"}}),
            advance=True,
        )

    assert tools.calls == [("roll", "2d6", {"session_id": "s-1", "target_id": None})]
    assert store.messages == []
    assert encounters.calls == []


def test_narration_mines_reply_fail_soft(monkeypatch):
    from app.services import turn_workflow_service

    world_store = object()
    calls = []

    def fake_mine_reply(world_store_arg, **kwargs):
        calls.append((world_store_arg, kwargs))

    monkeypatch.setattr(turn_workflow_service, "mine_reply", fake_mine_reply)

    store = StubStore()
    result = turn_workflow_service.TurnWorkflowService(
        StubToolService(), store, StubEncounterService(), world_store=world_store
    ).execute(
        "s-1",
        declaration({"kind": "dialogue", "dialogue_text": "A goblin watches"}),
    )

    assert len(calls) == 1
    assert calls[0][0] is world_store
    assert calls[0][1]["session_id"] == "s-1"
    assert calls[0][1]["reply_id"] == result["reply_message_id"]
    assert calls[0][1]["text"] == "The scene unfolds."


class StubEconomy:
    def __init__(self, *, fail_index=None):
        self.calls = []
        self.fail_index = fail_index
        self.preview_calls = []

    def preview(self, plan, encounter, **kwargs):
        self.preview_calls.append((plan, encounter))
        return {"encounter": encounter}

    def commit_step(self, session_id, plan, **kwargs):
        index = len(self.calls)
        self.calls.append((session_id, plan, kwargs))
        if self.fail_index == index:
            from app.services.action_economy.action_economy_transitions import ActionEconomyError

            raise ActionEconomyError("step rejected")
        return {
            "encounter": {
                "active": True,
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
            },
            "audit": {"id": f"a-{index}"},
        }

    def prepare_plan(self, session_id, plan, **kwargs):
        return self.preview(plan, {"id": "e-1"})

    def prepare_commit(self, plan, encounter, **kwargs):
        return type(
            "Prepared",
            (),
            {
                "encounter": encounter,
                "character": None,
                "npc_profile": None,
                "resolved_steps": (),
            },
        )()


def test_concrete_and_test_economy_satisfy_workflow_protocol():
    from app.services.action_economy.action_economy_service import ActionEconomyService
    from app.type_defs import ActionEconomyProtocol

    assert isinstance(ActionEconomyService(), ActionEconomyProtocol)
    assert isinstance(StubEconomy(), ActionEconomyProtocol)


def test_structured_plan_requires_draft_commit_boundary():
    from app.services.turn_workflow_service import TurnWorkflowError, TurnWorkflowService

    economy = StubEconomy()
    tools = StubToolService()
    store = StubStore()
    encounter = StubEncounterService(result={"active": True, "round": 1})
    encounter_store = encounter
    with pytest.raises(TurnWorkflowError, match="draft commit boundary"):
        TurnWorkflowService(
            tools,
            store,
            encounter_store,
            action_economy=economy,
        ).execute(
            "s-1",
            declaration(
                {
                    "kind": "action",
                    "action": {
                        "plan": {
                            "actor_id": "hero",
                            "ruleset": "5.5e",
                            "steps": [
                                {"kind": "move", "distance_feet": 10},
                                {"kind": "action", "action_id": "attack"},
                            ],
                        }
                    },
                }
            ),
        )

    assert economy.preview_calls == []
    assert economy.calls == []
    assert tools.calls == []
    assert store.messages == []


def test_committed_result_projection_returns_copies():
    from app.services.turn_workflow_projection import (
        committed_display_result,
        committed_display_text,
        json_snapshot,
    )

    turn = {
        "prompt": "Move",
        "plan": {"steps": [{"kind": "end-turn"}]},
        "tool_results": [{"result": {"text": "Hit"}}],
        "outcomes": [
            {
                "step_id": "step-1",
                "status": "completed",
                "result": {"text": "Hit"},
            }
        ],
    }
    committed = {"identity": "d-1:1", "turn": turn}

    text = committed_display_text(turn)
    projection = committed_display_result(
        committed,
        status="success",
        declaration_message_id="declaration",
        reply_message_id="reply",
    )
    snapshot = json_snapshot({"nested": turn})

    assert text == "Move\nHit"
    assert projection["advanced"] is True
    assert projection["completed_ids"] == ["step-1"]
    assert projection["committed_turn"] == committed
    assert projection["committed_turn"] is not committed
    assert projection["committed_turn"]["turn"] is not turn
    assert projection["outcomes"] is not turn["outcomes"]
    assert snapshot["nested"]["prompt"] == "Move"


def test_dynamic_structured_plan_cannot_bypass_draft_boundary():
    from app.services.turn_workflow_service import TurnWorkflowError, TurnWorkflowService

    economy = StubEconomy(fail_index=1)
    tools = StubToolService()
    store = StubStore()
    with pytest.raises(TurnWorkflowError, match="draft commit boundary"):
        TurnWorkflowService(
            tools,
            store,
            StubEncounterService(),
            action_economy=economy,
        ).execute(
            "s-1",
            declaration(
                {
                    "kind": "action",
                    "action": {
                        "plan": {
                            "actor_id": "hero",
                            "ruleset": "5.5e",
                            "steps": [
                                {"kind": "move", "distance_feet": 5},
                                {"kind": "action", "action_id": "attack"},
                                {"kind": "bonus", "action_id": "second-wind"},
                            ],
                        }
                    },
                }
            ),
        )

    assert economy.calls == []
    assert tools.calls == []
    assert store.messages == []
