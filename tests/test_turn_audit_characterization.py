"""SPEC-0067 WP-3 turn-path characterization and complexity regressions."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from app.intelligence.tools import ToolError
from app.repos import SqliteSessionStore
from app.schemas.turn import TurnDraftCommitReq
from app.services.turn.turn_draft_service import TurnDraftService
from app.services.turn.turn_workflow_service import TurnWorkflowError, TurnWorkflowService

ROOT = Path(__file__).resolve().parents[1]
PLAN = {
    "actor_id": "hero",
    "ruleset": "5.5e",
    "steps": [
        {
            "kind": "action",
            "action_id": "attack",
            "tool": "attack",
            "args": "sword vs 12",
            "target_id": "foe",
        }
    ],
}


class CharacterizingEconomy:
    encounter = {
        "id": "encounter-1",
        "active": True,
        "round": 1,
        "active_participant_id": "hero",
        "participants": [
            {
                "id": "hero",
                "name": "Hero",
                "side": "player",
                "initiative": 10,
                "hp_current": 10,
                "hp_max": 10,
                "conditions": [],
                "character_link": True,
                "order": 0,
                "npc_profile": None,
            }
        ],
        "ruleset": "5.5e",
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
                "plan": {"total_steps": 0, "completed_steps": 0},
            }
        },
    }

    def prepare_plan(self, session_id: str, plan: Any, **_: Any) -> SimpleNamespace:
        return SimpleNamespace(
            encounter=self.encounter,
            character=None,
            npc_profile=None,
            resolved_steps=(),
            plan=plan.model_dump(mode="json"),
        )

    def prepare_commit(self, plan: Any, encounter: Any, **kwargs: Any) -> SimpleNamespace:
        return self.prepare_plan("s-1", plan, **kwargs)


class CharacterizingTools:
    def preflight(self, name: str, args: str = "", context: Any = None) -> dict[str, Any]:
        assert name == "attack"
        return {"text": "valid", "meta": {"tool": name}}

    def invoke(self, name: str, args: str = "", context: Any = None) -> dict[str, Any]:
        assert name == "attack"
        return {
            "text": "hit",
            "meta": {
                "tool": name,
                "pending_effect": {
                    "kind": "combat.damage",
                    "amount": 4,
                    "target_id": "foe",
                },
            },
        }


def _store_with_draft() -> tuple[SqliteSessionStore, TurnDraftService, Any]:
    store = SqliteSessionStore(":memory:")
    store.create_session("s-1")
    draft_service = TurnDraftService(
        store=store,
        preview_collaborator=CharacterizingEconomy(),
        tool_service=CharacterizingTools(),
    )
    draft = draft_service.start_turn("s-1", "I attack the foe", plan=PLAN)
    return store, draft_service, draft


def test_turn_draft_start_record_preview_commit_replay_and_persistence_are_stable() -> None:
    store, draft_service, draft = _store_with_draft()
    preview = draft_service.preview("s-1", draft.draft_id, draft.revision)
    assert preview.draft.model_dump(mode="json") == draft.model_dump(mode="json")
    assert preview.validation == draft.validation
    assert preview.samples == [
        {
            "label": "Disposable preview sample",
            "authoritative": False,
            "disposable": True,
        }
    ]

    request = TurnDraftCommitReq(draft_id=draft.draft_id, revision=draft.revision)
    workflow = TurnWorkflowService(
        CharacterizingTools(),
        store,
        action_economy=CharacterizingEconomy(),
    )
    result = workflow.commit_draft("s-1", request)
    persisted = store.get_committed_turn("s-1", f"{draft.draft_id}:{draft.revision}")
    replay = workflow.commit_draft("s-1", request)

    assert result == {
        **result,
        "action_result": {"text": "step-1"},
        "status": "success",
        "committed": True,
        "completed_ids": ["step-1"],
        "rejected_ids": [],
    }
    assert result["receipt"]["identity"] == f"receipt:{draft.draft_id}:{draft.revision}"
    assert result["outcomes"] == result["action_evidence"]
    assert result["outcomes"][0]["result"]["meta"] == {
        "tool": "attack",
        "pending_effect": None,
        "committed": True,
        "committed_effect": {
            "kind": "combat.damage",
            "amount": 4,
            "target_id": "foe",
        },
    }
    assert persisted is not None
    assert persisted["turn"]["pending_effects"] == [
        {
            "kind": "combat.damage",
            "amount": 4,
            "target_id": "foe",
        }
    ]
    assert persisted["receipt"]["evidence"]["outcomes"] == result["outcomes"]
    assert replay["receipt"] == result["receipt"]
    assert replay["outcomes"] == result["outcomes"]


def test_turn_commit_failure_rolls_back_before_persistence() -> None:
    store, draft_service, draft = _store_with_draft()

    class FailingTools(CharacterizingTools):
        def invoke(self, name: str, args: str = "", context: Any = None) -> dict[str, Any]:
            raise ToolError("later failure")

    workflow = TurnWorkflowService(
        FailingTools(),
        store,
        action_economy=CharacterizingEconomy(),
    )
    request = TurnDraftCommitReq(draft_id=draft.draft_id, revision=draft.revision)

    with pytest.raises(TurnWorkflowError, match="later failure"):
        workflow.commit_draft("s-1", request)

    assert store.get_committed_turn("s-1", f"{draft.draft_id}:{draft.revision}") is None
    assert store.get_turn_draft("s-1", draft.draft_id)["lifecycle"] == "active"
    assert draft_service.resume_turn("s-1").model_dump(mode="json") == draft.model_dump(mode="json")


def test_turn_extraction_keeps_one_public_execution_path_and_cohesive_phases() -> None:
    from app.services.turn import turn_workflow_commit

    assert {
        name
        for name, value in vars(TurnWorkflowService).items()
        if callable(value) and not name.startswith("_")
    } == {"commit_draft"}
    assert {
        "load_commit_draft",
        "preflight_steps",
        "execute_steps",
        "prepare_commit_state",
    }.issubset(vars(turn_workflow_commit))


def test_confirmed_turn_hotspots_are_below_the_ruff_complexity_ceiling() -> None:
    ruff = Path(sys.executable).with_name("ruff")
    completed = subprocess.run(
        [
            str(ruff),
            "check",
            "app/services/turn/turn_workflow_service.py",
            "app/services/turn/turn_workflow_commit.py",
            "--select",
            "C901",
            "--output-format",
            "concise",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr
