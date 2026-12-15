import copy

import pytest
from pydantic import ValidationError

from app.intelligence.adjudication import (
    AdjudicationContractError,
    assemble_adjudication_state,
    parse_adjudicator_output,
    parse_narrator_output,
)
from app.schemas.adjudication import (
    AdjudicationConsequence,
    AdjudicationOutcome,
    AdjudicationState,
    NarratorOutcome,
)


def test_valid_adjudicator_and_narrator_fenced_json():
    adjudicator = parse_adjudicator_output(
        """```json
{"outcome":"success","reason":"The strike lands.","targets":["goblin-1"],"consequences":[{"type":"damage","target":"goblin-1","value":6,"detail":"6 slashing damage"}],"notes":"verified"}
```"""
    )
    narrator = parse_narrator_output(
        """```json
{"narration":"Your blade bites true."}
```"""
    )

    assert adjudicator.outcome == "success"
    assert isinstance(adjudicator.consequences[0], AdjudicationConsequence)
    assert isinstance(narrator, NarratorOutcome)
    assert narrator.model_dump(mode="json")["narration"] == "Your blade bites true."
    assert adjudicator.model_config["frozen"] is True
    assert narrator.model_config["frozen"] is True


@pytest.mark.parametrize(
    "text",
    [
        'prose\n```json\n{"outcome":"success"}\n```',
        '```json\n{"outcome":"success"}\n``````json\n{"narration":"two"}\n```',
        '```text\n{"narration":"wrong language"}\n```',
        '```json\n{"narration":"ok","unknown":true}\n```',
    ],
)
def test_invalid_fenced_contract_input_raises_typed_error(text):
    with pytest.raises(AdjudicationContractError):
        parse_narrator_output(text)
    with pytest.raises(AdjudicationContractError):
        parse_adjudicator_output(text)


def test_strict_types_and_extra_fields_are_rejected():
    with pytest.raises(ValidationError):
        AdjudicationOutcome(
            outcome="success",
            reason="ok",
            targets=[],
            consequences=[],
            notes=None,
            extra="no",
        )

    with pytest.raises(AdjudicationContractError):
        parse_adjudicator_output(
            '```json\n{"outcome":"success","reason":true,"targets":[],"consequences":[],"notes":null}\n```'
        )


def test_state_assembly_is_complete_copied_and_deterministic():
    prompt = "Defend the bridge"
    committed = {"id": "turn-1", "plan": {"steps": [{"kind": "action"}]}}
    evidence = [{"type": "roll", "value": 18}]
    encounter = {"id": "enc-1", "participants": [{"id": "hero"}]}
    character = {"id": "hero", "hp": 12}
    originals = copy.deepcopy((prompt, committed, evidence, encounter, character))

    first = assemble_adjudication_state(prompt, committed, evidence, encounter, character)
    second = assemble_adjudication_state(prompt, committed, evidence, encounter, character)

    assert isinstance(first, AdjudicationState)
    assert first == second
    assert first.prompt == prompt
    assert first.committed_turn == committed
    assert first.action_evidence == evidence
    assert first.encounter == encounter
    assert first.character == character
    assert first.model_dump(mode="json")
    assert first.committed_turn is not committed
    assert first.action_evidence is not evidence
    assert first.encounter is not encounter
    assert first.character is not character
    assert (prompt, committed, evidence, encounter, character) == originals


def test_missing_optional_character_and_encounter_are_explicit_empty_values():
    state = assemble_adjudication_state(
        "Wait",
        {"id": "turn-2"},
        [],
        encounter=None,
        character=None,
    )
    assert state.encounter == {}
    assert state.character == {}


@pytest.mark.parametrize(
    "bad_value",
    [
        {"bad": object()},
        {"bad": (1, 2)},
        {"bad": float("inf")},
    ],
)
def test_state_rejects_non_json_values(bad_value):
    with pytest.raises(ValueError, match=".+"):
        assemble_adjudication_state(
            "Check",
            bad_value,
            [],
            {},
            {},
        )


def test_state_assembly_does_not_apply_consequences():
    state = assemble_adjudication_state(
        "I drink a potion",
        {"id": "turn-3"},
        [],
        {},
        {"id": "hero-1", "hp": 5},
    )
    assert isinstance(state, AdjudicationState)
    assert state.character == {"id": "hero-1", "hp": 5}
