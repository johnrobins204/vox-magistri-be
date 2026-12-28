"""Typed, immutable option dataclasses for Ollama chat and generate requests."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.type_defs import InferenceRole


@dataclass(frozen=True)
class EffectiveInferenceProfile:
    """Immutable service-resolved model and request metadata."""

    role: InferenceRole
    model: str
    request_options: ChatRequestOptions


@dataclass(frozen=True)
class ModelOptions:
    """Common Ollama model-level sampling and context options."""

    temperature: float | None = None
    top_p: float | None = None
    top_k: int | None = None
    min_p: float | None = None
    num_ctx: int | None = None
    num_predict: int | None = None
    seed: int | None = None
    repeat_penalty: float | None = None
    stop: tuple[str, ...] | None = None

    def __post_init__(self) -> None:
        if self.temperature is not None and self.temperature < 0:
            raise ValueError("temperature must be non-negative.")
        if self.top_p is not None and not (0.0 <= self.top_p <= 1.0):
            raise ValueError("top_p must be between 0.0 and 1.0.")
        if self.top_k is not None and self.top_k < 0:
            raise ValueError("top_k must be non-negative.")
        if self.min_p is not None and not (0.0 <= self.min_p <= 1.0):
            raise ValueError("min_p must be between 0.0 and 1.0.")
        if self.num_ctx is not None and self.num_ctx < 1:
            raise ValueError("num_ctx must be at least 1.")
        if self.num_predict is not None and self.num_predict < -2:
            raise ValueError("num_predict must be at least -2.")
        if self.repeat_penalty is not None and self.repeat_penalty < 0:
            raise ValueError("repeat_penalty must be non-negative.")

    @classmethod
    def from_mapping(cls, data):
        if not data:
            return None
        stop = data.get("stop")
        return cls(**{**data, "stop": tuple(stop) if isinstance(stop, list | tuple) else stop})

    def merged_with(self, override):
        if override is None:
            return self
        return type(self)(
            **{
                k: getattr(override, k) if getattr(override, k) is not None else getattr(self, k)
                for k in self.__dataclass_fields__
            }
        )

    def to_payload(self) -> dict[str, Any]:
        payload: dict[str, Any] = {}
        if self.temperature is not None:
            payload["temperature"] = self.temperature
        if self.top_p is not None:
            payload["top_p"] = self.top_p
        if self.top_k is not None:
            payload["top_k"] = self.top_k
        if self.min_p is not None:
            payload["min_p"] = self.min_p
        if self.num_ctx is not None:
            payload["num_ctx"] = self.num_ctx
        if self.num_predict is not None:
            payload["num_predict"] = self.num_predict
        if self.seed is not None:
            payload["seed"] = self.seed
        if self.repeat_penalty is not None:
            payload["repeat_penalty"] = self.repeat_penalty
        if self.stop is not None:
            payload["stop"] = list(self.stop)
        return payload


@dataclass(frozen=True)
class ChatRequestOptions:
    """Top-level per-request Ollama parameters for /api/chat."""

    options: ModelOptions | None = None
    format: str | dict[str, Any] | None = None
    keep_alive: str | int | None = None
    think: bool | str | None = None

    def to_payload(self) -> dict[str, Any]:
        payload: dict[str, Any] = {}
        if self.options is not None:
            opts = self.options.to_payload()
            if opts:
                payload["options"] = opts
        if self.format is not None:
            payload["format"] = self.format
        if self.keep_alive is not None:
            payload["keep_alive"] = self.keep_alive
        if self.think is not None:
            payload["think"] = self.think
        return payload
