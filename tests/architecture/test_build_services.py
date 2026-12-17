"""SPEC-0065 WP-1 production service wiring regressions."""

import asyncio

import pytest
from fastapi import Request

from app.deps import get_turn_draft_service
from app.factory import create_app
from app.repos import make_default_repos
from app.services.build_services import build_services
from app.services.turn.turn_draft_service import TurnDraftService

pytestmark = pytest.mark.regression


def test_build_services_exposes_direct_turn_and_draft_providers():
    repos = make_default_repos()
    services = build_services(repos, enable_tool_discovery=False)
    app = create_app(services=services)
    try:
        workflow = services["turn"]
        draft = services["turn_draft"]
        assert isinstance(draft, TurnDraftService)
        assert services["session"] is repos["session"]
        assert services["world"] is repos["world"]
        assert services["session"] is services["world"]
        request = Request({"type": "http", "app": app})
        assert get_turn_draft_service(request) is draft
        assert not hasattr(workflow, "draft_service")
    finally:
        asyncio.run(services["inference"].shutdown())
