from copy import deepcopy

import pytest

from app.intelligence import adjudication
from app.intelligence.adjudication import (
    assemble_adjudication_state,
    assemble_last_turn_adjudication_state,
    parse_adjudicator_output,
    parse_narrator_output,
)
from app.intelligence.prompt_builders import (
    NarratorVoiceParams,
    build_adjudication_narrator_prompt,
    build_adjudication_prompt,
)
from app.schemas.adjudication import AdjudicationOutcome
from app.services.adjudication_pipeline import AdjudicationPipeline


class FakeInference:
    def __init__(self, replies):
        self.replies = list(replies)
        self.prompts = []

    def generate(self, prompt):
        self.prompts.append(prompt)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply


def strict_state():
    return assemble_adjudication_state(
        "Defend the bridge",
        {"id": "turn-1"},
        [{"type": "roll", "value": 18, "dc": 15}],
        {"id": "enc-1"},
        {"id": "hero-1", "hp": 12},
    )


def test_successful_two_stage_pipeline():
    inference = FakeInference(
        [
            '{"outcome":"success","reason":"The guard yields.","targets":["guard-1"],"consequences":[],"notes":"verified"}',
            '```json\n{"narration":"You hold the bridge while the guard steps aside."}\n```',
        ]
    )
    pipeline = AdjudicationPipeline(inference, enable_adjudication=True)

    result = pipeline.run(
        strict_state(),
        NarratorVoiceParams("tense", "classic_dm", "short", "balanced", "moderate"),
    )

    assert len(inference.prompts) == 2
    assert "```json" in inference.prompts[0]
    assert "```json" in inference.prompts[1]
    assert result.adjudication.outcome == "success"
    assert result.narrator.narration.startswith("You hold")
    assert result.fallbacks == []


@pytest.mark.parametrize("reply", [RuntimeError("transport"), "not fenced"])
def test_adjudicator_failure_falls_back_and_still_narrates(reply):
    inference = FakeInference(
        [
            reply,
            '```json\n{"narration":"The turn resolves without a mechanic."}\n```',
        ]
    )
    result = AdjudicationPipeline(inference).run(
        strict_state(),
        NarratorVoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
    )

    assert isinstance(result.adjudication, AdjudicationOutcome)
    assert result.fallbacks == ["adjudicator"]
    assert len(inference.prompts) == 2
    assert result.narrator.narration


@pytest.mark.parametrize("reply", [RuntimeError("transport"), "not fenced"])
def test_narrator_failure_returns_deterministic_text(reply):
    inference = FakeInference(
        [
            '{"outcome":"partial","reason":"A cost remains.","targets":["guard-1"],"consequences":[],"notes":null}',
            reply,
        ]
    )
    result = AdjudicationPipeline(inference).run(strict_state())

    assert result.fallbacks == ["narrator"]
    assert "Partial" in result.narrator.narration
    assert len(inference.prompts) == 2
    assert result.metadata["fallbacks"] == ["narrator"]
    assert result.metadata["adjudication"]["outcome"] == "partial"


def test_disabled_adjudication_skips_adjudicator_but_calls_narrator():
    inference = FakeInference(['```json\n{"narration":"The fallback resolves."}\n```'])
    result = AdjudicationPipeline(inference, enable_adjudication=False).run(strict_state())

    assert result.fallbacks == ["adjudicator"]
    assert len(inference.prompts) == 1


def test_prompts_metadata_and_proposal_copy():
    state = strict_state()
    state_before = deepcopy(state.model_dump(mode="json"))
    outcome = AdjudicationOutcome(
        outcome="success",
        reason="Verified",
        targets=["guard-1"],
        consequences=[
            {
                "type": "damage",
                "target": "guard-1",
                "value": 4,
                "detail": "The strike deals four damage.",
            }
        ],
        notes="verified",
    )

    adjudicator_prompt = build_adjudication_prompt(state)
    narrator_prompt = build_adjudication_narrator_prompt(
        outcome,
        state,
        NarratorVoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
    )

    assert "```json" in adjudicator_prompt
    assert '"value":number|null' in adjudicator_prompt
    assert "```json" in narrator_prompt
    assert state.model_dump(mode="json") == state_before
    assert "object at" not in adjudicator_prompt
    assert "object at" not in narrator_prompt


def test_canonical_adjudication_names_only():
    assert parse_adjudicator_output(
        '{"outcome":"success","reason":"ok","targets":[],"consequences":[],"notes":null}'
    )
    assert parse_narrator_output('```json\n{"narration":"ok"}\n```')
    assert assemble_last_turn_adjudication_state({"turn": {"outcomes": []}}).committed_turn

    for name in (
        "parse_adjudicator_json",
        "parse_narrator_json",
        "parse_adjudication_output",
        "parse_contract_json",
        "parse_fenced_json",
        "assemble_explicit_last_turn_state",
    ):
        assert not hasattr(adjudication, name)
