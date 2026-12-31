from app.intelligence.tools.tool_handler import NARRATIVE_TOOLS, detect_tool, message_kind
from app.type_defs import MessageKind


def test_plain_chat_and_mechanical_commands_are_admin():
    assert frozenset({"narrate"}) == NARRATIVE_TOOLS
    for content in ("hello", "/roll 1d20", "/attack goblin", "/rules grapple", "/monster goblin"):
        name, _args = detect_tool(content)
        assert message_kind(name) == MessageKind.ADMIN


def test_only_explicit_narrate_is_narrative():
    assert message_kind(detect_tool("/narrate the storm")[0]) == MessageKind.NARRATIVE
