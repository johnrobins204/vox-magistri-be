import pytest

import app.services.tool_sdk_adapters as tool_sdk_adapters
from app.config import OllamaSettings, PromptSettings, Settings
from app.intelligence.tools import rules as rules_tool
from app.intelligence.tools.rules import select_rules
from app.reference.rules import Rule
from app.services.tool_sdk_adapters import build_tool_services


def _rule(rule_id, name, vector=None, edition="5.5e", description="A grappling rule."):
    return Rule(
        id=rule_id,
        name=name,
        edition=edition,
        source="SRD",
        publisher="Wizards",
        third_party=False,
        source_key=rule_id,
        description=description,
        vector=vector or [],
    )


def test_hybrid_semantic_changes_tied_lexical_ranking():
    weaker = _rule("a-weaker", "Grapple A", [1.0, 0.0])
    stronger = _rule("z-stronger", "Grapple B", [0.0, 1.0])

    lexical = select_rules("grapple", [weaker, stronger], 6000)
    semantic = select_rules("grapple", [weaker, stronger], 6000, [0.0, 1.0])

    assert [r.id for r in lexical] == ["a-weaker", "z-stronger"]
    assert [r.id for r in semantic] == ["z-stronger", "a-weaker"]


def test_no_vector_preserves_edition_dedupe_and_budget():
    old = _rule("a-old", "Grapple", edition="5e")
    new = _rule("z-new", "Grapple", edition="5.5e")
    result = select_rules("grapple", [old, new], 6000)
    assert [r.id for r in result] == ["z-new"]


def test_mismatched_and_nonfinite_vectors_contribute_no_semantics():
    mismatch = _rule("mismatch", "Grapple Mismatch", [1.0])
    infinite = _rule("infinite", "Grapple Infinite", [float("inf"), 0.0])
    normal = _rule("normal", "Grapple Normal", [1.0, 0.0])

    result = select_rules("grapple", [mismatch, infinite, normal], 6000, [1.0, 0.0])
    assert [r.id for r in result] == ["normal", "infinite", "mismatch"]


def test_rules_run_embeds_once_and_only_first_selection(monkeypatch):
    rule = _rule("cover", "Cover", [1.0, 0.0], description="Cover grants bonuses.")
    calls = []

    class FakeInference:
        def __init__(self):
            self.embed_calls = []

        def embed(self, text, *, model=None):
            self.embed_calls.append((text, model))
            return [1.0, 0.0]

        def submit_workflow(self, submission, *, message_id=None, role=None, request_options=None):
            return {"text": "answer"}

    fake = FakeInference()
    def settings_stub():
        return Settings(
            ollama=OllamaSettings(
                embedding_model="embed-model",
                embedding_dimensions=2,
            ),
            prompts=PromptSettings(rules_budget_chars=6000),
        )
    monkeypatch.setattr(rules_tool, "get_settings", settings_stub)
    monkeypatch.setattr(tool_sdk_adapters, "get_settings", settings_stub)

    original = rules_tool.select_rules

    def recording_select(question, rules, budget, query_vector=None):
        calls.append((question, query_vector))
        return original(question, rules, budget, query_vector)

    monkeypatch.setattr(rules_tool, "select_rules", recording_select)
    result = rules_tool.run("cover", (lambda c: {**c, "services": build_tool_services(c)})({"inference": fake, "reference": {"rules": [rule]}}))

    assert fake.embed_calls == [("cover", "embed-model")]
    assert calls == [("cover", [1.0, 0.0])]
    assert result["meta"]["rule_ids"] == ["cover"]


@pytest.mark.parametrize("failure", ["raises", "wrong_shape", "wrong_dimension"])
def test_rules_embedding_failures_remain_lexical(monkeypatch, failure):
    rule = _rule("cover", "Cover", [1.0, 0.0], description="Cover grants bonuses.")

    class FakeInference:
        def embed(self, text, *, model=None):
            if failure == "raises":
                raise RuntimeError("offline")
            if failure == "wrong_dimension":
                return [1.0]
            return "not-a-vector"

        def submit_workflow(self, submission, *, message_id=None, role=None, request_options=None):
            return {"text": "answer"}

    fake = FakeInference()
    def settings_stub():
        return Settings(
            ollama=OllamaSettings(
                embedding_model="embed-model",
                embedding_dimensions=2,
            ),
            prompts=PromptSettings(rules_budget_chars=6000),
        )
    monkeypatch.setattr(rules_tool, "get_settings", settings_stub)
    monkeypatch.setattr(tool_sdk_adapters, "get_settings", settings_stub)

    result = rules_tool.run("cover", (lambda c: {**c, "services": build_tool_services(c)})({"inference": fake, "reference": {"rules": [rule]}}))
    assert result["meta"]["source"] == "rules"
