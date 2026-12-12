import logging

from app.intelligence.prompts import build_query_expansion_prompt
from app.intelligence.query_expansion import expand_query_for_5e


def test_expansion_uses_generate_callable_and_returns_normalized_terms(caplog):
    prompts = []

    def generate(prompt):
        prompts.append(prompt)
        return "Grappling,  Ability Checks , cover"

    question = "How do I hold someone while fighting?"
    with caplog.at_level(logging.INFO):
        terms = expand_query_for_5e(question, generate)

    assert terms == ["grappling", "ability checks", "cover"]
    assert len(prompts) == 1
    assert question in prompts[0]
    assert prompts[0] == (
        "You are a D&D 5e rules parser.\n"
        f'The player asked: "{question}"\n\n'
        "List 3 to 5 official D&D 5e mechanical terms, conditions, actions, or skills relevant "
        "to answering this.\n"
        "Return ONLY a comma-separated list. No introductory text, no markdown, no explanations."
    )
    assert question not in caplog.text
    assert "ability checks" not in caplog.text


def test_expansion_failure_is_fail_soft_and_logs_only_error_type(caplog):
    secret = "provider echoed the prompt"

    def generate(prompt):
        raise RuntimeError(secret)

    with caplog.at_level(logging.WARNING):
        assert expand_query_for_5e("secret question", generate) == []

    assert secret not in caplog.text
    assert caplog.records[-1].error_type == "RuntimeError"


def test_query_expansion_prompt_builder_is_exact_and_plain():
    question = "How do I hold someone while fighting?"
    assert build_query_expansion_prompt(question) == (
        "You are a D&D 5e rules parser.\n"
        f'The player asked: "{question}"\n\n'
        "List 3 to 5 official D&D 5e mechanical terms, conditions, actions, or skills relevant "
        "to answering this.\n"
        "Return ONLY a comma-separated list. No introductory text, no markdown, no explanations."
    )
