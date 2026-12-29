from copy import deepcopy
from types import MappingProxyType

import pytest

from app.intelligence import adjudication
from app.intelligence.adjudication import (
    assemble_adjudication_state,
    assemble_last_turn_adjudication_state,
    parse_adjudicator_output,
    parse_narrator_output,
)
from app.intelligence.prompts import (
    build_adjudication_narrator_prompt,
    build_adjudication_prompt,
)
from app.intelligence.voice_configs.voice_types import VoiceParams
from app.intelligence.workflows import WorkflowExecutor, resolve_workflow
from app.schemas.adjudication import AdjudicationOutcome
from app.services.adjudication_pipeline import AdjudicationPipeline
from app.type_defs import InferenceRole


class FakeInference:
    def __init__(self, replies):
        self.replies = list(replies)
        self.prompts = []
        self.roles = []

    def chat(self, messages, emit_token, *, role):
        self.prompts.append(messages[0]["content"])
        self.roles.append(role)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        emit_token(reply)
        return reply

    def submit_workflow(self, submission, *, message_id=None, role=None, request_options=None):
        assert submission.workflow == "adjudication_narration"
        committed = []
        result = WorkflowExecutor(self).execute(
            resolve_workflow(submission),
            submission,
            commit=committed.append,
        )
        assert committed == [result]
        return committed[0]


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
        VoiceParams("tense", "classic_dm", "short", "balanced", "moderate"),
    )

    assert len(inference.prompts) == 2
    assert inference.roles == [
        InferenceRole.ADJUDICATION,
        InferenceRole.NARRATION,
    ]
    assert "```json" in inference.prompts[0]
    assert "```json" in inference.prompts[1]
    assert result.adjudication.outcome == "success"
    assert result.narrator.narration.startswith("You hold")
    assert result.fallbacks == []
    assert inference.prompts == [
        build_adjudication_prompt(strict_state()),
        build_adjudication_narrator_prompt(
            AdjudicationOutcome(
                outcome="success",
                reason="The guard yields.",
                targets=["guard-1"],
                consequences=[],
                notes="verified",
            ),
            strict_state(),
            VoiceParams("tense", "classic_dm", "short", "balanced", "moderate"),
        ),
    ]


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
        VoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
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
            reply,
        ]
    )
    result = AdjudicationPipeline(inference).run(strict_state())

    assert result.fallbacks == ["narrator"]
    assert "Partial" in result.narrator.narration
    assert len(inference.prompts) == 3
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
        VoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
    )

    assert "```json" in adjudicator_prompt
    assert '"value":number|null' in adjudicator_prompt
    assert "```json" in narrator_prompt
    assert state.model_dump(mode="json") == state_before
    assert "object at" not in adjudicator_prompt
    assert "object at" not in narrator_prompt


def test_pipeline_prompt_builders_handle_generic_mappings_consistently():
    state = strict_state()
    state_mapping = MappingProxyType(state.model_dump(mode="json"))
    outcome_mapping = MappingProxyType(
        {
            "outcome": "success",
            "reason": "Verified",
            "targets": [],
            "consequences": [],
            "notes": None,
        }
    )

    assert build_adjudication_prompt(state_mapping) == build_adjudication_prompt(state)
    assert build_adjudication_narrator_prompt(
        outcome_mapping,
        state_mapping,
        VoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
    ) == build_adjudication_narrator_prompt(
        dict(outcome_mapping),
        state,
        VoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
    )


def test_adjudication_prompt_caps_both_state_views_and_never_serializes_non_finite():
    state = {
        "prompt": "Act",
        "values": [*range(25)],
        "mapping": {f"key-{index:02d}": index for index in range(25)},
        "risk": [float("nan"), float("inf"), -float("inf")],
    }
    state_before = deepcopy(state)

    prompt = build_adjudication_prompt(state)

    for label in ("GAME_STATE:", "ADJUDICATION_STATE:"):
        serialized = prompt.split(label, 1)[1].split("\n\n", 1)[0]
        assert "24" not in serialized or '"24"' not in serialized
        assert '"values":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]' in serialized
        assert '"key-19":19' in serialized
        assert '"key-20":20' not in serialized
        assert '"risk":[null,null,null]' in serialized
        assert "NaN" not in serialized
        assert "Infinity" not in serialized
    assert state == state_before


def test_narrator_compatibility_sections_share_safe_serialization():
    cycle: list[object] = []
    cycle.append(cycle)
    state = MappingProxyType(
        {
            "prompt": "Narrate it",
            "committed_turn": {"id": "turn-1", "cycle": cycle},
            "player_intent": MappingProxyType(
                {
                    "narration_contract": "last-turn",
                    "canonical_narrative": [
                        {"role": "user", "content": "Act", "score": float("inf")}
                    ],
                }
            ),
        }
    )
    outcome = MappingProxyType(
        {
            "outcome": "success",
            "reason": "Verified",
            "targets": [],
            "consequences": [],
            "notes": None,
            "extra": float("nan"),
        }
    )

    prompt = build_adjudication_narrator_prompt(
        outcome,
        state,
        VoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
    )

    assert '"cycle":[null]' in prompt
    assert '"score":null' in prompt
    assert '"extra":null' in prompt
    assert "NaN" not in prompt
    assert "Infinity" not in prompt
    assert cycle[0] is cycle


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
