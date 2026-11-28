"""Side-chat system prompt builder in app/intelligence/prompt_builders.py (SPEC-0023 WP-2; S-1..S-4).

TOOL_GUIDE names every discovered tool, and build_sidechat_system_prompt joins the side-chat
role, the optional dm_analysis text and the guide. No test opens a network connection.
"""

from app.intelligence.prompt_builders import (
    SIDECHAT_ROLE_PROMPT,
    build_sidechat_system_prompt,
)
from app.services.tool_service import ToolService


def test_s1_tool_guide_names_every_discovered_tool():
    ts = ToolService(discover_on_init=True)
    guide = ts.build_tool_guide()
    assert isinstance(guide, str) and guide
    tools = ts.list_tools()
    assert tools
    for name in tools:
        assert f"/{name}" in guide


def test_s2_tool_guide_content_and_no_req_ids():
    guide = ToolService(discover_on_init=True).build_tool_guide()
    assert "/rules" in guide
    assert "REQ-" not in guide


def test_s3_sidechat_prompt_order_and_content():
    guide = ToolService(discover_on_init=True).build_tool_guide()
    result = build_sidechat_system_prompt({"dm_analysis": "X-ANALYSIS"}, tool_guide=guide)
    assert result == "\n\n".join([SIDECHAT_ROLE_PROMPT, "X-ANALYSIS", guide])


def test_s4_sidechat_prompt_without_usable_analysis():
    guide = ToolService(discover_on_init=True).build_tool_guide()
    expected = "\n\n".join([SIDECHAT_ROLE_PROMPT, guide])
    assert build_sidechat_system_prompt({}, tool_guide=guide) == expected
    assert build_sidechat_system_prompt({"dm_analysis": ""}, tool_guide=guide) == expected
