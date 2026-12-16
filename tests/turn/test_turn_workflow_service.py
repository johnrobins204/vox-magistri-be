from app.services.turn.turn_workflow_service import TurnWorkflowService


class StubToolService:
    def preflight(self, name, args="", context=None):
        raise AssertionError("preflight is configured by the commit test")

    def invoke(self, name, args="", context=None):
        raise AssertionError("invoke is configured by the commit test")


class StubStore:
    def get_turn_draft(self, session_id, draft_id=None):
        raise AssertionError("draft load is configured by the commit test")

    def get_committed_turn(self, session_id, identity):
        return None

    def commit_turn(self, session_id, **payload):
        raise AssertionError("commit is configured by the commit test")


def test_workflow_service_exposes_only_commit_entry_point():
    methods = {
        name
        for name, value in vars(TurnWorkflowService).items()
        if callable(value) and not name.startswith("_")
    }
    assert methods == {"commit_draft"}


def test_workflow_service_has_only_atomic_commit_collaborators():
    service = TurnWorkflowService(StubToolService(), StubStore())

    assert service.tool_service is not None
    assert service.store is not None
    assert service.action_economy is None
    assert service.rng is None
    assert not hasattr(service, "draft_service")
    assert not hasattr(service, "encounter_service")
    assert not hasattr(service, "pipeline")
    assert not hasattr(service, "plan_guide")
