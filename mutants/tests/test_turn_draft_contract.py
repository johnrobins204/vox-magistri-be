import pytest
from pydantic import ValidationError

from app.schemas.action_economy import adapt_draft_plan
from app.schemas.turn import (
    TurnDraftPlan,
    TurnDraftStartReq,
    TurnDraftUpdateReq,
)


def test_persisted_draft_steps_adapt_kind_specific_fields_without_serialization_leaks():
    plan = adapt_draft_plan(
        {
            "actor_id": "hero",
            "ruleset": "5.5e",
            "steps": [
                {
                    "kind": "action",
                    "action_id": "attack",
                    "tool": "attack",
                    "args": "sword vs 12",
                    "target_id": "foe",
                    "target_ids": ["foe"],
                },
                {
                    "kind": "check",
                    "ability": "dexterity",
                    "skill": "stealth",
                    "dc": 12,
                    "tool": "roll",
                    "args": "1d20+dex",
                },
                {"kind": "save", "ability": "wisdom", "dc": 14},
                {"kind": "cast", "spell_id": "guidance", "target_ids": ["hero"]},
                {"kind": "resource", "resource_id": "focus"},
                {"kind": "end-turn", "tool": "attack", "args": "ignored"},
            ],
        }
    )

    dumped = [step.model_dump(mode="json") for step in plan.steps]
    assert [step["kind"] for step in dumped] == [
        "action",
        "check",
        "save",
        "cast",
        "resource",
        "end-turn",
    ]
    assert all("tool" not in step and "args" not in step for step in dumped)
    assert dumped[0] == {
        "ruleset": "5.5e",
        "kind": "action",
        "action_id": "attack",
    }


def test_closed_start_and_update_reject_extra_and_server_owned_fields():
    with pytest.raises(ValidationError):
        TurnDraftStartReq(session_id="s1", prompt="Hello", revision=9)
    with pytest.raises(ValidationError):
        TurnDraftStartReq(session_id="s1", prompt="Hello", lifecycle="active")
    with pytest.raises(ValidationError):
        TurnDraftUpdateReq(
            draft_id="d1",
            revision=1,
            plan={"steps": [{"kind": "move", "distance_feet": 5, "cost": 1}]},
        )


def test_editable_prompt_plan_fields_validate_bounds_and_closed_steps():
    req = TurnDraftStartReq(
        session_id="s1",
        prompt="I move quietly",
        plan={
            "actor_id": "hero-1",
            "ruleset": "5.5e",
            "steps": [
                {
                    "kind": "move",
                    "distance_feet": 30,
                    "tool": "move",
                    "args": "quietly",
                    "target_id": "door-1",
                },
                {"kind": "cast", "spell_id": "magic-missile", "target_ids": ["goblin-1"]},
            ],
        },
    )
    assert req.prompt == "I move quietly"
    assert req.plan is not None
    assert len(req.plan.steps) == 2

    with pytest.raises(ValidationError):
        TurnDraftPlan(
            steps=[
                {"kind": "move", "distance_feet": 301},
            ]
        )
    with pytest.raises(ValidationError):
        TurnDraftPlan(
            steps=[
                {"kind": "check", "ability": "wisdom", "dc": 31},
            ]
        )
    with pytest.raises(ValidationError):
        TurnDraftPlan(
            steps=[
                {"kind": "end-turn"},
                {"kind": "end-turn"},
            ]
        )


def test_draft_request_models_preserve_prompt_whitespace():
    prompt = "  /narrate the door opens  "

    assert TurnDraftStartReq(session_id="s1", prompt=prompt).prompt == prompt
    assert TurnDraftUpdateReq(draft_id="d1", revision=1, prompt=prompt).prompt == prompt
