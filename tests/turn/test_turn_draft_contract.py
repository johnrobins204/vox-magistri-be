from pathlib import Path

import pytest
from pydantic import ValidationError

from app.schemas.action_economy import (
    ActionEconomyPlan,
    ActionStep,
    BonusStep,
    CastStep,
    CheckStep,
    EndTurnStep,
    MoveStep,
    ReactionStep,
    ResourceStep,
    SaveStep,
)
from app.schemas.turn import (
    TurnDraftPlan,
    TurnDraftStartReq,
    TurnDraftUpdateReq,
)

STEP_CASES = [
    ({"kind": "move", "distance_feet": 5}, MoveStep),
    ({"kind": "action", "action_id": "attack"}, ActionStep),
    ({"kind": "bonus", "action_id": "offhand-attack"}, BonusStep),
    ({"kind": "reaction", "action_id": "opportunity-attack"}, ReactionStep),
    ({"kind": "check", "ability": "dexterity", "dc": 12}, CheckStep),
    ({"kind": "save", "ability": "wisdom", "dc": 14}, SaveStep),
    ({"kind": "cast", "spell_id": "guidance", "target_ids": ["hero"]}, CastStep),
    ({"kind": "resource", "resource_id": "focus"}, ResourceStep),
    ({"kind": "end-turn"}, EndTurnStep),
]


@pytest.mark.parametrize(("raw_step", "step_type"), STEP_CASES)
def test_draft_and_action_economy_use_the_same_closed_step_types(raw_step, step_type):
    draft = TurnDraftPlan(steps=[raw_step])
    economy = ActionEconomyPlan(actor_id="player", steps=[raw_step])

    assert type(draft.steps[0]) is step_type
    assert type(economy.steps[0]) is step_type


def test_draft_and_action_economy_keep_distinct_empty_and_plan_rules():
    assert TurnDraftPlan().steps == []
    with pytest.raises(ValidationError):
        ActionEconomyPlan(actor_id="player", steps=[])

    for plan_type in (TurnDraftPlan, ActionEconomyPlan):
        kwargs = {}
        if plan_type is ActionEconomyPlan:
            kwargs["actor_id"] = "player"
        with pytest.raises(ValidationError):
            plan_type(**kwargs, steps=[{"kind": "end-turn"}, {"kind": "end-turn"}])

    with pytest.raises(ValidationError):
        TurnDraftPlan(ruleset="5.5e", steps=[{"kind": "move", "ruleset": "5e", "distance_feet": 5}])
    with pytest.raises(ValidationError):
        ActionEconomyPlan(
            actor_id="player",
            ruleset="5.5e",
            steps=[{"kind": "move", "ruleset": "5e", "distance_feet": 5}],
        )


def test_shared_steps_keep_workflow_metadata_but_economy_serialization_is_mechanics_only():
    raw = {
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
            {
                "kind": "save",
                "ability": "wisdom",
                "dc": 14,
            },
            {
                "kind": "cast",
                "spell_id": "guidance",
                "target_ids": ["hero"],
            },
            {
                "kind": "resource",
                "resource_id": "focus",
            },
            {
                "kind": "end-turn",
                "tool": "roll",
                "args": "ignored",
            },
        ],
    }
    draft = TurnDraftPlan.model_validate(raw)
    plan = ActionEconomyPlan.model_validate(raw)

    assert draft.steps[0].tool == "attack"
    assert plan.steps[0].tool == "attack"
    assert plan.steps[0].args == "sword vs 12"
    assert plan.steps[0].target_id == "foe"
    assert plan.steps[0].target_ids == ["foe"]
    draft_data = draft.model_dump(mode="json")
    assert draft_data["steps"][0]["tool"] == "attack"
    assert draft_data["steps"][0]["args"] == "sword vs 12"
    assert draft_data["steps"][0]["target_id"] == "foe"
    assert draft_data["steps"][0]["target_ids"] == ["foe"]

    dumped = plan.model_dump(mode="json")
    assert all(
        field not in step for step in dumped["steps"] for field in ("tool", "args", "target_id")
    )
    assert "target_ids" not in dumped["steps"][0]
    assert dumped["steps"][3]["target_ids"] == ["hero"]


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
        TurnDraftPlan(steps=[{"kind": "move", "distance_feet": 301}])
    with pytest.raises(ValidationError):
        TurnDraftPlan(steps=[{"kind": "check", "ability": "wisdom", "dc": 31}])
    with pytest.raises(ValidationError):
        TurnDraftPlan(steps=[{"kind": "end-turn"}, {"kind": "end-turn"}])
    with pytest.raises(ValidationError):
        TurnDraftPlan(steps=[{"kind": "move", "distance_feet": 5}] * 21)


def test_draft_request_models_preserve_prompt_whitespace():
    prompt = "  /narrate the door opens  "

    assert TurnDraftStartReq(session_id="s1", prompt=prompt).prompt == prompt
    assert TurnDraftUpdateReq(draft_id="d1", revision=1, prompt=prompt).prompt == prompt


def test_named_turn_surfaces_have_no_duplicate_draft_steps_or_adapter():
    root = Path(__file__).parents[1]
    named_files = [
        root / "app/schemas/action_economy.py",
        root / "app/schemas/turn.py",
        root / "app/intelligence/turn_plan.py",
        root / "app/services/turn/turn_draft_service.py",
        root / "app/services/turn/turn_workflow_commit.py",
    ]
    source = "\n".join(path.read_text() for path in named_files)

    assert "adapt_draft_plan" not in source
    assert "DraftPlanStep" not in source
    assert "class Draft" not in source
    assert all("ActionEconomyPlan.model_validate" in path.read_text() for path in named_files[3:])
