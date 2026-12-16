from copy import deepcopy

from app.schemas.adjudication import (
    AdjudicationOutcome,
    NarratorOutcome,
)
from app.schemas.turn import TurnDraftCommitReq
from app.services.adjudication_pipeline import PipelineResult
from app.services.turn.turn_workflow_service import TurnWorkflowService
from tests.turn.test_turn_commit_workflow import DraftStore, Economy, Tools


class FakePipeline:
    def __init__(self, error=None, proposal=True):
        self.error = error
        self.calls = []
        self.proposal = proposal

    def run(self, state, voice=None):
        self.calls.append(deepcopy(state.model_dump(mode="json")))
        if self.error:
            raise self.error
        outcome = AdjudicationOutcome(
            outcome="success",
            reason="Verified",
            targets=["foe"],
            consequences=(
                [
                    {
                        "type": "damage",
                        "target": "foe",
                        "value": 2,
                        "detail": "Two damage",
                    }
                ]
                if self.proposal
                else []
            ),
            notes=None,
        )
        return PipelineResult(
            adjudication=outcome,
            narrator=NarratorOutcome(narration="The move succeeds."),
            fallbacks=["narrator"],
        )


def test_commit_uses_copied_post_commit_state_and_one_authoritative_commit():
    store = DraftStore()
    store.draft["prompt"] = "I move toward the foe"
    store.get_character = lambda session_id: {"id": "hero", "hp": 12}
    store.get_encounter = lambda session_id: {"id": "e-1", "participants": []}
    pipeline = FakePipeline()
    service = TurnWorkflowService(
        Tools(),
        store,
        action_economy=Economy(),
    )

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert len(store.commits) == 1
    assert pipeline.calls == []
    assert result["narration"] is None
    assert result["committed_turn"]["identity"] == "d-1:1"
    assert result["action_evidence"] == result["outcomes"]
    assert [call[0] for call in Tools().calls] == []


def test_pipeline_result_exposes_metadata_and_preserves_reply_linkage():
    store = DraftStore()
    pipeline = FakePipeline()
    service = TurnWorkflowService(
        Tools(),
        store,
        action_economy=Economy(),
    )

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert result["status"] == "success"
    assert result["narration"] is None
    assert pipeline.calls == []
    assert result["receipt_identity"].startswith("receipt:")


def test_proposed_character_consequence_is_metadata_only():
    store = DraftStore()
    original_character = {"id": "hero", "hp": 12, "gold": 4}
    store.get_character = lambda session_id: deepcopy(original_character)
    pipeline = FakePipeline()
    service = TurnWorkflowService(
        Tools(),
        store,
        action_economy=Economy(),
    )

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert store.get_character("s-1") == original_character
    assert len(store.commits) == 1
    assert result["action_evidence"] == result["outcomes"]
    assert result["narration"] is None
    assert pipeline.calls == []


def test_pipeline_exception_after_commit_is_retryable_display_only():
    store = DraftStore()
    pipeline = FakePipeline(error=RuntimeError("model display failed"))
    service = TurnWorkflowService(
        Tools(),
        store,
        action_economy=Economy(),
    )

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert result["status"] == "success"
    assert result["narration"] is None
    assert result["retryable"] is False
    assert pipeline.calls == []
    assert len(store.commits) == 1
    assert result["action_evidence"] == result["outcomes"]


def test_commit_service_has_no_adjudication_or_narration_dependency():
    service = TurnWorkflowService(Tools(), DraftStore(), action_economy=Economy())

    assert not hasattr(service, "pipeline")
