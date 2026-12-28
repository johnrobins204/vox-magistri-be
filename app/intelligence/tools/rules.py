# app/intelligence/tools/rules.py
"""
`/rules` tool (SPEC-0014 WP-2 and WP-7; ADR-0009, PAT-ARCH-009).

`select_rules` is pure: stdlib only, no I/O, no logging, no mutation of its arguments.
`run` selects from `context["reference"]["rules"]` (the in-memory catalog loaded at startup),
builds the rules consult prompt and makes exactly one `generate` call. It never touches the
store, never writes messages, and logs counts only.
"""

from __future__ import annotations

import math
import re
from collections.abc import Sequence
from typing import Any

from app.config import get_settings
from app.intelligence.embeddings import cosine_similarity
from app.intelligence.prompts import build_rules_prompt
from app.intelligence.tools.sdk import ToolContext, ToolError
from app.intelligence.workflows import (
    PlainChatOutput,
    RulesQueryExpansionOutput,
    RulesTrainingFallbackOutput,
    WorkflowCancelled,
)
from app.reference.rules import Rule
from app.services.logger import get_logger
from app.type_defs import InferenceRole

logger = get_logger(__name__)

NAME = "rules"
DESCRIPTION = "Look up a rule from the rules reference."

USAGE = "Usage: /rules <your rules question>"
GUIDE_HINT = 'the player asks how a rule works. E.g. "How does grappling work?" -> /rules grapple'
HELP = (
    "Look up a D&D rule from the SRD reference catalog "
    "(or fall back to general rules knowledge if no matching excerpt is found)."
)

INVALID = f"Invalid rule request.  Use {USAGE}"

_INFERENCE_MISSING = "Rules consultation service is unavailable."
TRAINING_DISCLAIMER = "Not checked against the SRD rules text."

MAX_RULES = 3
NAME_WEIGHT = 3
TEXT_WEIGHT = 1
MIN_SCORE = 3

MIN_PLURAL_WORD_LEN = 3
MIN_TOKEN_LEN = 2
LEXICAL_HYBRID_WEIGHT = 0.4
VECTOR_HYBRID_WEIGHT = 0.6
MIN_HYBRID_SCORE = 0.3
DEFAULT_EDITION_RANK = 2

# 2024 (5.5e) first on ties; anything else ranks 2.
_EDITION_RANK = {"5.5e": 0, "5e": 1}

_STOPWORDS = frozenset(
    """
    a an the and or of to in on at for with from by is are was were be been am do does did
    can could should would will may might how what when where which who whom why if it its i me
    my you your he she they them their we us our this that these those as not no any there rule
    rules work works happen happens also about into than then so just get gets
    """.split()
)


def _fold(token: str) -> str:
    if len(token) > MIN_PLURAL_WORD_LEN and token.endswith("ies"):
        return token[:-3] + "y"
    if len(token) > MIN_PLURAL_WORD_LEN and token.endswith("s") and not token.endswith("ss"):
        return token[:-1]
    return token


def _tokens(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {_fold(word) for word in words if len(word) >= MIN_TOKEN_LEN and word not in _STOPWORDS}


def _name_key(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def _is_finite_vector(vec: Sequence[Any] | None) -> bool:
    return bool(vec) and all(
        isinstance(value, int | float)
        and not isinstance(value, bool)
        and math.isfinite(float(value))
        for value in vec
    )


def _score_rule(
    rule: Rule,
    query_tokens: set[str],
    query_vector: list[float] | None,
    has_valid_query_vec: bool,
) -> tuple[float, float, bool]:
    name_tokens = _tokens(rule.name)
    name_hits = len(query_tokens & name_tokens)
    text_hits = len((query_tokens - name_tokens) & _tokens(rule.description))
    lexical_score = float(NAME_WEIGHT * name_hits + TEXT_WEIGHT * text_hits)

    if (
        has_valid_query_vec
        and query_vector is not None
        and rule.vector
        and len(query_vector) == len(rule.vector)
        and _is_finite_vector(rule.vector)
    ):
        vector_score = cosine_similarity(query_vector, rule.vector)
        if math.isfinite(vector_score):
            return lexical_score, vector_score, True
    return lexical_score, 0.0, False


def _normalize_value(val: float, minimum: float, span: float) -> float:
    if span > 0:
        return (val - minimum) / span
    return 1.0 if val > 0 else 0.0


def _merge_hybrid_scores(
    raw_results: list[tuple[Rule, float, float]],
    has_vectors: bool,
) -> list[tuple[float, Rule]]:
    if not has_vectors:
        return [(lex, rule) for rule, lex, _vec in raw_results if lex >= MIN_SCORE]

    lex_vals = [r[1] for r in raw_results]
    vec_vals = [r[2] for r in raw_results]
    lex_min, lex_max = min(lex_vals), max(lex_vals)
    vec_min, vec_max = min(vec_vals), max(vec_vals)
    lex_span = lex_max - lex_min
    vec_span = vec_max - vec_min

    scored: list[tuple[float, Rule]] = []
    for rule, lex, vec in raw_results:
        norm_lex = _normalize_value(lex, lex_min, lex_span)
        norm_vec = _normalize_value(vec, vec_min, vec_span)
        hybrid_score = (norm_lex * LEXICAL_HYBRID_WEIGHT) + (norm_vec * VECTOR_HYBRID_WEIGHT)
        if hybrid_score >= MIN_HYBRID_SCORE or lex >= MIN_SCORE:
            scored.append((hybrid_score, rule))
    return scored


def _dedupe_and_pack(scored: list[tuple[float, Rule]], budget_chars: int) -> list[Rule]:
    scored.sort(
        key=lambda item: (
            -item[0],
            _EDITION_RANK.get(item[1].edition, DEFAULT_EDITION_RANK),
            item[1].id,
        ),
    )

    seen: set[str] = set()
    ranked: list[Rule] = []
    for _score, rule in scored:
        key = _name_key(rule.name)
        if key not in seen:
            seen.add(key)
            ranked.append(rule)

    if not ranked or len(ranked[0].description) > budget_chars:
        return []

    chosen: list[Rule] = []
    used = 0
    for rule in ranked:
        if len(chosen) >= MAX_RULES:
            break
        size = len(rule.description)
        if used + size <= budget_chars:
            chosen.append(rule)
            used += size
    return chosen


def select_rules(
    question: str,
    rules: Sequence[Rule],
    budget_chars: int,
    query_vector: list[float] | None = None,
) -> list[Rule]:
    """
    Hybrid Retrieval: Merges Lexical (keyword) and Semantic (vector) scores.
    Matches the Min-Max normalization and weighted merge from the C# architecture.
    """
    q = _tokens(question)
    if not q or not rules or budget_chars <= 0:
        return []

    has_valid_query_vec = _is_finite_vector(query_vector)
    raw_results: list[tuple[Rule, float, float]] = []
    semantic_count = 0

    for rule in rules:
        lex, vec, is_semantic = _score_rule(rule, q, query_vector, has_valid_query_vec)
        if is_semantic:
            semantic_count += 1
        raw_results.append((rule, lex, vec))

    scored = _merge_hybrid_scores(raw_results, semantic_count > 0)
    return _dedupe_and_pack(scored, budget_chars)


def _workflow_message_id(context: dict) -> str | None:
    message_id = context.get("message_id")
    return message_id if isinstance(message_id, str) else None


def _submit_workflow(inference_facade, workflow: str, input_data: dict, message_id: str | None):
    return inference_facade.submit_workflow(
        workflow,
        input_data,
        message_id=message_id,
        role=InferenceRole.ADJUDICATION,
    )


def _embed_question(
    question: str,
    catalog: Sequence[Rule],
    inference_service: Any,
    settings: Any,
) -> list[float] | None:
    embedding_model = settings.ollama.embedding_model
    embedding_dimensions = settings.ollama.embedding_dimensions
    has_populated_vectors = any(bool(getattr(rule, "vector", None)) for rule in catalog)

    if not (
        has_populated_vectors and embedding_model and question and inference_service is not None
    ):
        return None

    embed = getattr(inference_service, "embed", None)
    if not callable(embed):
        return None

    try:
        candidate = embed(question, model=embedding_model)
        if (
            isinstance(candidate, list)
            and _is_finite_vector(candidate)
            and (embedding_dimensions is None or len(candidate) == embedding_dimensions)
        ):
            return [float(value) for value in candidate]
    except Exception as exc:  # noqa: BLE001  # Embedding is optional for lexical lookup.
        logger.warning(
            "rules.embedding_failed",
            extra={"error_type": type(exc).__name__},
        )
    return None


def _expand_and_select(
    question: str,
    catalog: Sequence[Rule],
    budget: int,
    inference_service: Any,
    message_id: str | None,
) -> list[Rule]:
    try:
        expansion = RulesQueryExpansionOutput.model_validate(
            _submit_workflow(
                inference_service,
                "rules_query_expansion",
                {"question": question},
                message_id,
            )
        )
        if expansion.terms:
            combined_question = question + " " + " ".join(expansion.terms)
            return select_rules(combined_question, catalog, budget)
    except WorkflowCancelled:
        raise
    except Exception as exc:  # noqa: BLE001  # Query expansion must not block lexical fallback.
        logger.warning(
            "rules.query_expansion_failed",
            extra={"error_type": type(exc).__name__},
        )
    return []


def _generate_rules_answer(
    question: str,
    chosen: list[Rule],
    inference_service: Any,
    message_id: str | None,
) -> str:
    if chosen:
        excerpts = [{"name": r.name, "edition": r.edition, "text": r.description} for r in chosen]
        return PlainChatOutput.model_validate(
            _submit_workflow(
                inference_service,
                "plain_chat",
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": build_rules_prompt(question, excerpts),
                        }
                    ]
                },
                message_id,
            )
        ).text

    return RulesTrainingFallbackOutput.model_validate(
        _submit_workflow(
            inference_service,
            "rules_training_fallback",
            {"question": question},
            message_id,
        )
    ).text


def run(args: str, context: ToolContext | dict[str, Any]) -> dict[str, Any]:
    question = (args or "").strip()
    if not question:
        raise ToolError(USAGE)
    if question.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    if isinstance(context, ToolContext):
        services = context.services
        message_id = context.message_id
    else:
        services = context.get("services")
        message_id = _workflow_message_id(context)

    if services is not None and services.reference is not None:
        catalog = services.reference.rules()
    elif isinstance(context, dict) and isinstance(context.get("reference"), dict):
        catalog = context["reference"].get("rules") or []
    else:
        catalog = []

    settings = get_settings()
    budget = settings.prompts.rules_budget_chars
    inference_facade = services.inference if services is not None else None

    has_populated_vectors = any(bool(getattr(rule, "vector", None)) for rule in catalog)
    query_vector = (
        inference_facade.embed(question)
        if has_populated_vectors and inference_facade is not None
        else None
    )
    chosen = select_rules(question, catalog, budget, query_vector) if catalog else []

    if inference_facade is None:
        raise ToolError(_INFERENCE_MISSING)

    if catalog and not chosen:
        chosen = _expand_and_select(question, catalog, budget, inference_facade, message_id)

    source = "rules" if chosen else "training"
    reply = _generate_rules_answer(question, chosen, inference_facade, message_id)

    text = str(reply).rstrip()
    if source == "training":
        text = f"{text}\n\n{TRAINING_DISCLAIMER}"

    logger.info(
        "rules.consulted",
        extra={
            "source": source,
            "rule_count": len(chosen),
            "excerpt_chars": sum(len(r.description) for r in chosen),
        },
    )
    return {
        "text": text,
        "meta": {"tool": NAME, "source": source, "rule_ids": [r.id for r in chosen]},
    }
