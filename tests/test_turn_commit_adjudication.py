from copy import deepcopy
from types import SimpleNamespace

from app.schemas.adjudication import (
    AdjudicationOutcome,
    NarratorOutcome,
)
from app.schemas.turn import TurnDraftCommitReq
from app.services.adjudication_pipeline import PipelineResult
from app.services.turn_workflow_service import TurnWorkflowService
from tests.test_turn_commit_workflow import DraftStore, Economy, Tools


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
        mutations = (
            [{"kind": "damage", "amount": 2, "participant_id": "foe"}] if self.proposal else []
        )
        return PipelineResult(
            adjudication=outcome,
            narrator=NarratorOutcome(narration="The move succeeds."),
            fallbacks=["narrator"],
            proposed_character_consequences=[],
            proposed_character_mutations=mutations,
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
        object(),
        action_economy=Economy(),
        pipeline=pipeline,
    )

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert len(store.commits) == 1
    assert len(pipeline.calls) == 1
    snapshot = pipeline.calls[0]
    assert snapshot["prompt"] == "I move toward the foe"
    assert snapshot["committed_turn"]["identity"] == "d-1:1"
    assert snapshot["action_evidence"] == result["outcomes"]
    assert snapshot["encounter"]["id"] == "e-1"
    assert snapshot["character"] == {"id": "hero", "hp": 12}
    assert [call[0] for call in Tools().calls] == []


def test_pipeline_result_exposes_metadata_and_preserves_reply_linkage():
    store = DraftStore()
    pipeline = FakePipeline()
    service = TurnWorkflowService(
        Tools(),
        store,
        object(),
        action_economy=Economy(),
        pipeline=pipeline,
    )

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert result["status"] == "success"
    assert result["narration"]["text"] == "The move succeeds."
    meta = result["narration"]["meta"]
    assert meta["kind"] == "narrative"
    assert meta["reply_to"] == result["declaration_message_id"]
    assert meta["turn_identity"] == result["committed_turn"]["identity"]
    assert meta["fallbacks"] == ["narrator"]
    assert meta["adjudication"]["outcome"] == "success"
    assert meta["proposed_character_mutations"] == [
        {"kind": "damage", "amount": 2, "participant_id": "foe"}
    ]


def test_proposed_character_consequence_is_metadata_only():
    store = DraftStore()
    original_character = {"id": "hero", "hp": 12, "gold": 4}
    store.get_character = lambda session_id: deepcopy(original_character)
    pipeline = FakePipeline()
    service = TurnWorkflowService(
        Tools(),
        store,
        object(),
        action_economy=Economy(),
        pipeline=pipeline,
    )

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert store.get_character("s-1") == original_character
    assert len(store.commits) == 1
    assert result["action_evidence"] == result["outcomes"]
    assert result["narration"]["meta"]["proposed_character_mutations"]


def test_pipeline_exception_after_commit_is_retryable_display_only():
    store = DraftStore()
    pipeline = FakePipeline(error=RuntimeError("model display failed"))
    service = TurnWorkflowService(
        Tools(),
        store,
        object(),
        action_economy=Economy(),
        pipeline=pipeline,
    )

    result = service.commit_draft("s-1", TurnDraftCommitReq(draft_id="d-1", revision=1))

    assert result["status"] == "display_failed"
    assert result["retryable"] is True
    assert len(store.commits) == 1
    assert result["action_evidence"] == result["outcomes"]


def test_build_services_builds_one_pipeline_and_injects_turn(monkeypatch):
    from app.services import build_services as build_module

    built = {}
    prompts = object()
    settings = SimpleNamespace(prompts=prompts)

    class FakeInference:
        def __init__(self, *args, **kwargs):
            built["inference"] = self

    class FakePipeline:
        def __init__(self, public_inference, *args, prompts=None, **kwargs):
            assert public_inference is built["inference"]
            assert prompts is settings.prompts
            built["pipeline"] = self

    monkeypatch.setattr(build_module, "get_settings", lambda: settings)
    monkeypatch.setattr(build_module, "OllamaInferenceService", FakeInference)
    monkeypatch.setattr(build_module, "AdjudicationPipeline", FakePipeline)
    monkeypatch.setattr(build_module, "load_entries", lambda *args, **kwargs: [])
    monkeypatch.setattr(build_module, "load_species", lambda: [])
    monkeypatch.setattr(build_module, "catalog_stoplist", lambda reference: ())

    repos = {"session": object(), "world": object()}
    services = build_module.build_services(repos, enable_tool_discovery=False)

    assert built["pipeline"] is services["turn"].pipeline
    assert services["inference"] is built["inference"]
    assert not hasattr(services["turn"].tool_service, "ollama")


def test_direct_execute_narrate_remains_the_existing_tool_path():
    store = DraftStore()
    tools = Tools()
    pipeline = FakePipeline()
    service = TurnWorkflowService(
        tools,
        store,
        object(),
        action_economy=Economy(),
        pipeline=pipeline,
    )

    result = service.execute(
        "s-1",
        {"kind": "dialogue", "dialogue_text": "Hello"},
    )

    assert result["status"] == "success"
    assert [call[0] for call in tools.calls] == ["narrate"]
    assert pipeline.calls == []
