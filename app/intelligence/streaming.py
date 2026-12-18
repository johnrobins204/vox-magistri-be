"""Pure NDJSON state transitions for streamed intelligence responses."""

from __future__ import annotations

import json
from dataclasses import dataclass


class StreamProtocolError(ValueError):
    """The model returned an invalid stream payload."""


@dataclass(frozen=True)
class DecodedStreamPayload:
    tokens: tuple[str, ...]
    pending: str
    done: bool


def _decode_payload(payload: object) -> tuple[str | None, bool]:
    if not isinstance(payload, dict):
        raise StreamProtocolError("Intelligence endpoint returned an invalid streaming response.")
    error = payload.get("error")
    if error is not None:
        detail = error.strip() if isinstance(error, str) else str(error)
        raise StreamProtocolError(
            f"Intelligence endpoint returned an error: {detail or 'unknown error'}"
        )
    if payload.get("done") is True:
        message = payload.get("message")
        if isinstance(message, dict):
            content = message.get("content")
            if isinstance(content, str) and content:
                return content, True
        return None, True
    message = payload.get("message")
    if not isinstance(message, dict):
        raise StreamProtocolError("Intelligence endpoint returned an invalid streaming response.")
    content = message.get("content")
    if not isinstance(content, str):
        raise StreamProtocolError("Intelligence endpoint returned an invalid streaming response.")
    return content or None, False


def decode_stream_payload(pending: str, chunk: str) -> DecodedStreamPayload:
    """Decode every complete JSON value added by one transport chunk."""
    remainder = pending + chunk
    tokens: list[str] = []
    while remainder:
        try:
            payload, end = json.JSONDecoder().raw_decode(remainder)
        except json.JSONDecodeError:
            break
        remainder = remainder[end:].lstrip()
        token, done = _decode_payload(payload)
        if token is not None:
            tokens.append(token)
        if done:
            return DecodedStreamPayload(tuple(tokens), remainder, True)
    return DecodedStreamPayload(tuple(tokens), remainder, False)
