import json

import pytest
from pydantic import ValidationError

from app.intelligence.prompts import build_turn_plan_prompt
from app.intelligence.turn_plan import PlanningError, parse_turn_plan_output
from app.intelligence.workflows import PlainChatOutput
from app.schemas.turn import TurnDraftPlan
from app.schemas.turn_plan import TurnPlanProposal
from app.services.turn.turn_plan_guide import TurnPlanGuide
from app.type_defs import InferenceRole, TurnPlanGuideProtocol


class FakeInference:
    def __init__(self, replies):
        self.replies = list(replies)
        self.prompts = []
        self.roles = []

    def submit_workflow(self, submission, *, message_id=None, role):
        self.prompts.append(submission.input["messages"][0]["content"])
        self.roles.append(role)
        if not self.replies:
            raise RuntimeError("model unavailable")
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return PlainChatOutput(text=reply)


def test_valid_fenced_output_returns_one_strict_normalized_proposal():
    inference = FakeInference(
        [
            """```json
{"explanation":"Attack and then end the turn.","plan":{"actor_id":"hero","ruleset":"5.5e","steps":[{"kind":"action","action_id":"attack"},{"kind":"end-turn","ruleset":"5.5e"}]}}
```"""
        ]
    )
    guide = TurnPlanGuide(inference=inference)

    proposal = guide.plan("I attack the goblin")

    assert isinstance(proposal, TurnPlanProposal)
    assert isinstance(proposal.plan, TurnDraftPlan)
    assert [step.kind for step in proposal.plan.steps] == ["action", "end-turn"]
    assert proposal.plan.actor_id == "hero"
    assert len(inference.prompts) == 1
    assert inference.roles == [InferenceRole.ADJUDICATION]
    assert inference.prompts[0] == (
        "Create a bounded child turn plan. Do not compute costs, rolls, resource balances, "
        "or effects. Use only the accepted step kinds and 5.5e ruleset. Rules lookup text is "
        "read-only context.\n"
        '{"intent":"I attack the goblin","ruleset":"5.5e","task":"Return exactly one fenced JSON '
        'object for TurnPlanProposal.","plan_shape":{"actor_id":"player","ruleset":"5.5e",'
        '"steps":["move|action|bonus|reaction|check|save|cast|resource|end-turn"]}}'
    )
    assert isinstance(guide, TurnPlanGuideProtocol)


@pytest.mark.parametrize(
    "text",
    [
        "plain prose",
        "```json\n{}\n```\n```json\n{}\n```",
        '```json\n{"explanation":"x","plan":{},"cost":1}\n```',
        '```json\n{"explanation":"x","plan":{"steps":[{"kind":"unknown"}]}}\n```',
        '```json\n{"explanation":"x","plan":{"ruleset":"5e","steps":[{"kind":"move","ruleset":"5.5e","distance_feet":5}]}}\n```',
    ],
)
def test_invalid_output_is_typed_and_leaks_no_partial_plan(text):
    with pytest.raises(PlanningError):
        parse_turn_plan_output(text)


def test_missing_failed_model_and_oversized_intent_are_retryable_fallbacks():
    missing = TurnPlanGuide(inference=None).plan("I attack")
    assert missing.plan is None
    assert missing.retryable is True
    assert "retry" in missing.explanation.lower()

    failed = TurnPlanGuide(inference=FakeInference([RuntimeError("down")])).plan("I attack")
    assert failed.plan is None
    assert failed.retryable is True

    oversized = TurnPlanGuide(inference=FakeInference(["bad"])).plan("x" * 5001)
    assert oversized.plan is None
    assert oversized.retryable is True


def test_malformed_model_output_is_one_retryable_fallback():
    inference = FakeInference(["```json\n{}\n```"])

    proposal = TurnPlanGuide(inference=inference).plan("I attack")

    assert isinstance(proposal, TurnPlanProposal)
    assert proposal.plan is None
    assert proposal.retryable is True
    assert "retry" in proposal.explanation.lower()


def test_approved_rules_lookup_is_bounded_and_is_input_to_one_planner_call():
    inference = FakeInference(
        [
            """```json
{"explanation":"Move carefully with the lookup in mind.","plan":{"actor_id":"hero","ruleset":"5.5e","steps":[{"kind":"move","distance_feet":20}]}}
```"""
        ]
    )

    calls = []

    class Lookup:
        def invoke(self, name, args, context=None, *, client_context=None):
            calls.append((name, args))
            return {
                "text": "Opportunity attacks happen after leaving reach.",
                "meta": {"rule_ids": ["opportunity-attacks"]},
            }

    guide = TurnPlanGuide(inference=inference, rules_lookup=Lookup())
    proposal = guide.plan("/rules opportunity attack, then move 20 feet")

    assert calls == [("rules", "opportunity attack")]
    assert len(inference.prompts) == 1
    assert proposal.lookup is not None
    assert proposal.lookup.tool == "rules"
    assert proposal.lookup.rule_ids == ["opportunity-attacks"]
    assert "rules" in inference.prompts[0].lower()


def test_rules_lookup_failure_is_one_retryable_fallback_without_model_call():
    inference = FakeInference(["not reached"])

    class FailingLookup:
        def invoke(self, name, args, context=None, *, client_context=None):
            raise RuntimeError("lookup unavailable")

    proposal = TurnPlanGuide(inference=inference, rules_lookup=FailingLookup()).plan(
        "/rules opportunity attack"
    )

    assert isinstance(proposal, TurnPlanProposal)
    assert proposal.plan is None
    assert proposal.retryable is True
    assert "retry" in proposal.explanation.lower()
    assert inference.prompts == []


def test_closed_models_reject_extra_fields():
    with pytest.raises(ValidationError):
        TurnPlanProposal(explanation="x", plan=None, retryable=True, cost=1)


def test_turn_plan_prompt_builder_pins_bytes_and_bounded_lookup():
    assert build_turn_plan_prompt("I attack", "") == (
        "Create a bounded child turn plan. Do not compute costs, rolls, resource balances, "
        "or effects. Use only the accepted step kinds and 5.5e ruleset. Rules lookup text is "
        "read-only context.\n"
        '{"intent":"I attack","ruleset":"5.5e","task":"Return exactly one fenced JSON '
        'object for TurnPlanProposal.","plan_shape":{"actor_id":"player","ruleset":"5.5e",'
        '"steps":["move|action|bonus|reaction|check|save|cast|resource|end-turn"]}}'
    )
    prompt = build_turn_plan_prompt(
        "x" * 4100,
        "lookup-" + ("y" * 2100),
        max_intent_chars=4000,
        max_lookup_chars=2000,
    )
    payload = json.loads(prompt.split("\n", 1)[1])
    assert len(payload["intent"]) == 4000
    assert len(payload["rules_lookup"]) == 2000
