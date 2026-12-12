"""SPEC-0065 WP-1 production service wiring regressions."""

import asyncio

from app.deps import get_turn_draft_service, set_services
from app.repos import make_default_repos
from app.services.build_services import build_services
from app.services.turn.turn_draft_service import TurnDraftService


def test_build_services_exposes_direct_turn_and_draft_providers():
    repos = make_default_repos()
    services = build_services(repos, enable_tool_discovery=False)
    set_services(services)
    try:
        workflow = services["turn"]
        draft = services["turn_draft"]
        assert isinstance(draft, TurnDraftService)
        assert services["session"] is repos["session"]
        assert services["world"] is repos["world"]
        assert services["session"] is services["world"]
        assert get_turn_draft_service() is draft
        assert not hasattr(workflow, "draft_service")
    finally:
        asyncio.run(services["inference"].shutdown())
