"""Tests for bounded conversational turn-interview prompts."""

import pytest

from app.intelligence.prompts.turn_interview import (
    build_turn_interview_messages,
    build_turn_state_section,
)
from app.intelligence.voice_configs.voice_config import VoiceService
from app.intelligence.voice_configs.voice_types import VoicePreset


def _voice():
    return VoiceService().get(VoicePreset.TURN_INTERVIEWER)


def _draft():
    return {
        "prompt": "I want to approach the goblin.",
        "plan": {
            "actor_id": "hero",
            "steps": [
                {"kind": "move", "distance_feet": 20},
            ],
        },
        "validation": {
            "valid": True,
            "errors": [],
        },
    }


def test_interview_uses_approved_voice():
    messages = build_turn_interview_messages(
        voice=_voice(),
        question="How far can I move?",
        draft=_draft(),
    )

    assert messages[0]["role"] == "system"
    assert "dungeon master speaking directly" in messages[0]["content"]
    assert messages[-1] == {
        "role": "user",
        "content": "How far can I move?",
    }


def test_interview_does_not_require_json():
    messages = build_turn_interview_messages(
        voice=_voice(),
        question="Can I attack?",
        draft=_draft(),
    )

    system = messages[0]["content"]

    assert "Never require JSON" in system
    assert "The player controls the ordered plan" in system
    assert "Do not commit or advance the turn" in system


def test_turn_state_includes_plan_and_budgets():
    section = build_turn_state_section(
        _draft(),
        {
            "walk_remaining": 30,
            "action_remaining": 1,
            "bonus_remaining": 1,
            "reaction_remaining": 1,
        },
    )

    assert "distance_feet" in section
    assert "walk_remaining" in section
    assert "action_remaining" in section


def test_history_is_bounded():
    history = [
        {"role": "user", "content": f"Question {index}"}
        for index in range(20)
    ]

    messages = build_turn_interview_messages(
        voice=_voice(),
        question="What next?",
        draft=_draft(),
        history=history,
    )

    assert len(messages) <= 8
    assert messages[-1]["content"] == "What next?"


def test_empty_question_is_rejected():
    with pytest.raises(ValueError, match="must not be empty"):
        build_turn_interview_messages(
            voice=_voice(),
            question=" ",
            draft=_draft(),
        )


def test_builder_is_repeatable():
    kwargs = {
        "voice": _voice(),
        "question": "Can I move?",
        "draft": _draft(),
    }

    first = build_turn_interview_messages(**kwargs)
    second = build_turn_interview_messages(**kwargs)

    assert first == second
