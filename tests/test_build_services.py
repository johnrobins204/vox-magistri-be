"""SPEC-0049 WP-3 workflow service wiring regressions (T-3.1)."""

import asyncio

from app.deps import get_turn_draft_service, set_services
from app.services.build_services import build_services
from app.services.repos import make_default_repos
from app.services.turn_draft_service import TurnDraftService


def test_workflow_draft_dependency_uses_declared_constructor_attribute_only():
    services = build_services(make_default_repos(), enable_tool_discovery=False)
    set_services(services)
    try:
        workflow = services["turn"]
        assert isinstance(workflow.draft_service, TurnDraftService)
        assert get_turn_draft_service() is workflow.draft_service
        assert not hasattr(workflow, "draft")
        assert not hasattr(workflow, "turn_draft")
    finally:
        asyncio.run(services["inference"].shutdown())
