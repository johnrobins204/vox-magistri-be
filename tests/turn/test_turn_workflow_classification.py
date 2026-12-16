import pytest
from pydantic import ValidationError

from app.schemas.turn import TurnDeclarationReq
from app.services.messages import MAX_INPUT_CHARS


def test_action_declaration_carries_only_action():
    declaration = TurnDeclarationReq.model_validate(
        {
            "kind": "action",
            "action": {"tool": "roll", "args": "2d6", "target_id": " goblin "},
        }
    )

    assert declaration.dialogue_text is None
    assert declaration.action is not None
    assert declaration.action.tool == "roll"
    assert declaration.action.args == "2d6"
    assert declaration.action.target_id == "goblin"


def test_dialogue_declaration_carries_only_dialogue():
    declaration = TurnDeclarationReq.model_validate(
        {"kind": "dialogue", "dialogue_text": "  I answer the guard.  "}
    )

    assert declaration.dialogue_text == "I answer the guard."
    assert declaration.action is None


def test_combination_declaration_carries_both():
    declaration = TurnDeclarationReq.model_validate(
        {
            "kind": "combination",
            "dialogue_text": "  I attack!  ",
            "action": {"tool": "attack", "args": "goblin", "target_id": "goblin"},
        }
    )

    assert declaration.dialogue_text == "I attack!"
    assert declaration.action is not None
    assert declaration.action.tool == "attack"


@pytest.mark.parametrize(
    ("payload", "mismatched_field"),
    [
        ({"kind": "action", "dialogue_text": "not allowed"}, "dialogue_text"),
        (
            {
                "kind": "action",
                "dialogue_text": "not allowed",
                "action": {"tool": "roll", "args": "2d6"},
            },
            "dialogue_text",
        ),
        (
            {
                "kind": "dialogue",
                "dialogue_text": "I speak",
                "action": {"tool": "roll", "args": ""},
            },
            "action",
        ),
    ],
)
def test_mismatched_fields_are_rejected(payload, mismatched_field):
    with pytest.raises(ValidationError, match=mismatched_field):
        TurnDeclarationReq.model_validate(payload)


@pytest.mark.parametrize(
    "payload",
    [
        {"kind": "action"},
        {"kind": "dialogue"},
        {"kind": "combination", "dialogue_text": "I act"},
        {"kind": "combination", "action": {"tool": "roll", "args": ""}},
        {"kind": "combination"},
    ],
)
def test_required_declaration_fields_are_enforced(payload):
    with pytest.raises(ValidationError):
        TurnDeclarationReq.model_validate(payload)


@pytest.mark.parametrize(
    "payload",
    [
        {"kind": "action", "action": {"tool": "cast", "args": "fireball"}},
        {"kind": "dialogue", "dialogue_text": "x" * (MAX_INPUT_CHARS + 1)},
        {"kind": "action", "action": {"tool": "roll", "args": "x" * 201}},
    ],
)
def test_field_limits_and_tool_vocab_are_rejected(payload):
    with pytest.raises(ValidationError):
        TurnDeclarationReq.model_validate(payload)


def test_closed_action_plan_is_accepted():
    declaration = TurnDeclarationReq.model_validate(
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
    )

    assert declaration.action is not None
    assert declaration.action.plan is not None
    assert [step.kind for step in declaration.action.plan.steps] == ["move", "action"]


@pytest.mark.parametrize(
    "action",
    [
        {
            "tool": "roll",
            "args": "2d6",
            "plan": {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [{"kind": "move", "distance_feet": 5}],
            },
        },
        {
            "plan": {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [{"kind": "move", "distance_feet": 5}],
                "extra": True,
            }
        },
        {
            "plan": {
                "actor_id": "hero",
                "ruleset": "5.5e",
                "steps": [{"kind": "unknown", "distance_feet": 5}],
            }
        },
    ],
)
def test_action_plan_variants_reject_mixed_or_unknown_fields(action):
    with pytest.raises(ValidationError):
        TurnDeclarationReq.model_validate({"kind": "action", "action": action})
