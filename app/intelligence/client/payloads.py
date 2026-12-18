"""Pure Ollama JSON payload extraction and validation helpers."""

from __future__ import annotations

import math

from app.intelligence.client.contracts import IntelligenceError


def _normalize_model_tag(name: str) -> str:
    """Append ':latest' when a model reference omits an explicit tag."""
    stripped = name.strip()
    if not stripped:
        return ""
    last_segment = stripped.rsplit("/", maxsplit=1)[-1]
    return stripped if ":" in last_segment else f"{stripped}:latest"


def format_available_models(payload: object) -> str:
    """Format model names returned by Ollama /api/tags."""
    if not isinstance(payload, dict):
        raise ValueError("Invalid tags payload.")
    tags = payload.get("models", [])
    if not isinstance(tags, list):
        raise ValueError("Invalid tags models payload.")
    names = [
        str(tag.get("model") or tag.get("name") or "?")
        for tag in tags
        if isinstance(tag, dict)
    ]
    return ", ".join(names) or "none"


def has_model(payload: object, model_name: str) -> bool:
    """Return True when /api/tags matches model_name (normalizing implicit ':latest')."""
    target = _normalize_model_tag(model_name)
    if not target or not isinstance(payload, dict):
        return False
    models = payload.get("models")
    if not isinstance(models, list):
        return False
    for item in models:
        if not isinstance(item, dict):
            continue
        for key in ("model", "name"):
            candidate = item.get(key)
            if isinstance(candidate, str) and _normalize_model_tag(candidate) == target:
                return True
    return False


def extract_chat_content(payload: object) -> str:
    """Extract non-empty message content from an Ollama /api/chat response."""
    if not isinstance(payload, dict):
        raise IntelligenceError("Intelligence endpoint returned an invalid response.")
    message = payload.get("message", {})
    if not isinstance(message, dict):
        raise IntelligenceError("Intelligence endpoint returned an invalid response.")
    content = message.get("content")
    if not isinstance(content, str) or not content:
        raise IntelligenceError("Intelligence endpoint returned an empty response.")
    return content


def extract_embedding(payload: object) -> list[float]:
    """Extract and validate one finite float vector from an Ollama /api/embed response."""
    if not isinstance(payload, dict):
        raise IntelligenceError("Embedding endpoint returned an invalid response.")
    embeddings = payload.get("embeddings")
    if not isinstance(embeddings, list) or not embeddings:
        raise IntelligenceError("Embedding endpoint returned an empty vector.")
    vector = embeddings[0]
    if not isinstance(vector, list) or not vector:
        raise IntelligenceError("Embedding endpoint returned an empty vector.")
    if not all(
        isinstance(value, int | float) and not isinstance(value, bool) for value in vector
    ):
        raise IntelligenceError("Embedding endpoint returned an invalid vector.")
    result = [float(value) for value in vector]
    if not all(math.isfinite(value) for value in result):
        raise IntelligenceError("Embedding endpoint returned a non-finite vector.")
    return result
