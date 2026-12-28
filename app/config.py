# app/config.py
"""
Application configuration loader for the DnD server.

Features:
- Namespaced settings (ollama, app, server, tools, prompts, world, database, auth, logging)
- Typed Pydantic models for safety and autocomplete
- Single settings.json file at project root
- Read-only access (no setters)
- get_settings() returns the full typed Settings object
- get_namespace("ollama") returns a dict for that namespace
- get("ollama.active_model") returns a single value via dotted path
"""

from __future__ import annotations

import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StrictBool,
    field_validator,
    model_validator,
)

ENV_PREFIX = "VOX_MAGISTRI_"

# ------------------------------------------------------------
# Namespace Models
# ------------------------------------------------------------


class SettingsConfigurationError(ValueError):
    """Raised when settings cannot be loaded from the configured source."""


class LLMModelOptions(BaseModel):
    model_config = ConfigDict(extra="forbid")

    top_p: float | None = Field(default=None, ge=0, le=1)
    top_k: int | None = Field(default=None, ge=0)
    min_p: float | None = Field(default=None, ge=0, le=1)
    num_predict: int | None = Field(default=None, ge=-2)
    seed: int | None = Field(default=None)
    repeat_penalty: float | None = Field(default=None, ge=0)
    stop: list[str] | None = Field(default=None)


class OllamaSettings(BaseModel):
    model_config = ConfigDict(extra="forbid")

    base_url: str = Field(default="http://127.0.0.1:11434")
    active_model: str = Field(default="llama3.1:8b")
    verifier_model: str | None = Field(default=None)
    timeout_seconds: float = Field(default=30.0, gt=0)
    connect_timeout_seconds: float = Field(default=5.0, gt=0)
    probe_timeout_seconds: float = Field(default=5.0, gt=0)
    stream_timeout_seconds: float = Field(default=120.0, gt=0)
    shutdown_timeout_seconds: float = Field(default=5.0, gt=0)
    keep_alive: str | int | None = Field(default=None)

    @field_validator("keep_alive")
    @classmethod
    def _validate_keep_alive(cls, value: str | int | None) -> str | int | None:
        if isinstance(value, int) and not isinstance(value, bool) and value < -1:
            raise ValueError("keep_alive integer must be >= -1.")
        if isinstance(value, str) and not value.strip():
            raise ValueError("keep_alive string must not be blank.")
        return value

    stream: bool = Field(default=False)
    embedding_model: str | None = Field(default=None)
    embedding_dimensions: int | None = Field(default=None, ge=1)

    @field_validator("base_url", "active_model")
    @classmethod
    def validate_non_empty_text(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("must not be empty")
        return stripped

    @field_validator("embedding_model", "verifier_model", mode="before")
    @classmethod
    def normalize_optional_model(cls, value):
        if isinstance(value, str) and not value.strip():
            return None
        return value


class LLMModelDefaults(BaseModel):
    model_config = ConfigDict(extra="forbid")

    num_ctx: int = Field(default=8192, ge=1)
    adjudication_temperature: float = Field(default=0.15, ge=0)
    narration_temperature: float = Field(default=0.75, ge=0)
    think: StrictBool | Literal["low", "medium", "high"] | None = Field(default=None)
    options: LLMModelOptions = Field(default_factory=LLMModelOptions)


class LLMModelProfile(BaseModel):
    model_config = ConfigDict(extra="forbid")

    display_name: str | None = None
    num_ctx: int | None = Field(default=None, ge=1)
    adjudication_temperature: float | None = Field(default=None, ge=0)
    narration_temperature: float | None = Field(default=None, ge=0)
    think: StrictBool | Literal["low", "medium", "high"] | None = Field(default=None)
    options: LLMModelOptions | None = None

    @field_validator("display_name")
    @classmethod
    def validate_display_name(cls, value: str | None) -> str | None:
        if value is None:
            return None
        stripped = value.strip()
        if not stripped:
            raise ValueError("must not be empty")
        return stripped


class LLMModelsSettings(BaseModel):
    model_config = ConfigDict(extra="forbid")

    defaults: LLMModelDefaults = Field(default_factory=LLMModelDefaults)
    models: dict[str, LLMModelProfile] = Field(
        default_factory=lambda: {"llama3.1:8b": LLMModelProfile()}
    )

    @field_validator("models", mode="before")
    @classmethod
    def normalize_models(cls, value):
        if value is None or not isinstance(value, dict):
            return value
        normalized = {}
        for model_id, profile in value.items():
            normalized[str(model_id)] = (
                {"display_name": profile} if isinstance(profile, str) else profile
            )
        return normalized

    @field_validator("models")
    @classmethod
    def validate_model_ids(cls, value: dict[str, LLMModelProfile]) -> dict[str, LLMModelProfile]:
        if not value:
            raise ValueError("models must not be empty")
        if any(not model_id.strip() for model_id in value):
            raise ValueError("model IDs must not be blank")
        return value


class AppSettings(BaseModel):
    environment: str = Field(default="development")
    seed_sample_data: bool = Field(default=False)
    max_turns: int = Field(default=6)
    max_field_len: int = Field(default=240)
    recap_budget_chars: int = Field(default=1500, ge=0)


class ServerSettings(BaseModel):
    host: str = Field(default="127.0.0.1")
    port: int = Field(default=5000)
    allowed_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:5173", "http://127.0.0.1:5173"]
    )


class ToolSettings(BaseModel):
    enable_discovery: bool = Field(default=True)
    tool_packages: list[str] = Field(default_factory=lambda: ["app.intelligence.tools"])


class PromptVoiceSettings(BaseModel):
    tone: str = Field(default="neutral")
    persona: str = Field(default="classic_dm")
    sensory_focus: str = Field(default="balanced")
    consequence_level: str = Field(default="moderate")


class PromptSettings(BaseModel):
    enable_narration: bool = Field(default=True)
    enable_adjudication: bool = Field(default=True)
    verbosity_default: str = Field(default="normal")
    # Counts only the rules text placed in the prompt (not instructions or the question). 0 = always answer from training data.
    rules_budget_chars: int = Field(default=6000, ge=0)
    dm_voice: PromptVoiceSettings = Field(default_factory=PromptVoiceSettings)


class WorldSettings(BaseModel):
    enable_world_guidance: bool = Field(default=True)
    default_modes: list[str] = Field(
        default_factory=lambda: ["Clarify", "Expand", "Connect", "Challenge"]
    )
    # Counts only the canon entity text placed in the narrator prompt. 0 = no entity injection.
    entity_budget_chars: int = Field(default=1500, ge=0)
    detect_mentions: bool = Field(default=True)
    # Caps proposed (pending) entities per reply. 0 = propose nothing.
    max_candidates_per_reply: int = Field(default=3, ge=0)


class DatabaseSettings(BaseModel):
    url: str = Field(default="sqlite:///./dnd.db")
    echo: bool = Field(default=False)


class AuthSettings(BaseModel):
    local_dev_token: str = Field(default="dev")


class LoggingSettings(BaseModel):
    level: str = Field(default="INFO")
    log_dir: str = Field(default="logs")


# ------------------------------------------------------------
# Root Settings Model
# ------------------------------------------------------------


class Settings(BaseModel):
    ollama: OllamaSettings = Field(default_factory=OllamaSettings)
    llm_models: LLMModelsSettings = Field(default_factory=LLMModelsSettings)
    app: AppSettings = Field(default_factory=AppSettings)
    server: ServerSettings = Field(default_factory=ServerSettings)
    tools: ToolSettings = Field(default_factory=ToolSettings)
    prompts: PromptSettings = Field(default_factory=PromptSettings)
    world: WorldSettings = Field(default_factory=WorldSettings)
    database: DatabaseSettings = Field(default_factory=DatabaseSettings)
    auth: AuthSettings = Field(default_factory=AuthSettings)
    logging: LoggingSettings = Field(default_factory=LoggingSettings)

    @model_validator(mode="after")
    def validate_selected_models(self) -> Settings:
        model_ids = self.llm_models.models
        for field in ("active_model", "verifier_model"):
            model_id = getattr(self.ollama, field)
            if model_id is not None and model_id not in model_ids:
                raise ValueError(f"ollama.{field} references unknown model ID '{model_id}'")
        return self


# ------------------------------------------------------------
# File Loader
# ------------------------------------------------------------


def _load_json(path: str) -> dict:
    """Load a strict JSON object, returning defaults only when the file is absent."""
    if not os.path.exists(path):
        return {}

    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f, parse_constant=_reject_json_constant)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        raise SettingsConfigurationError(
            f"Unable to load strict JSON configuration from {path}: {exc}"
        ) from exc

    if not isinstance(data, dict):
        raise SettingsConfigurationError(
            f"Unable to load strict JSON configuration from {path}: "
            "the root value must be an object"
        )
    return data


def _reject_json_constant(value: str):
    raise ValueError(f"{value} is not valid standard JSON")


# ------------------------------------------------------------
# Settings Accessors
# ------------------------------------------------------------


@lru_cache
def get_settings() -> Settings:
    """
    Load settings.json once and cache it.
    Prefixed environment variables override nested JSON values.
    """
    data = _load_json(str(Path(__file__).resolve().parents[1] / "settings.json"))

    env_overrides: dict[str, dict[str, str]] = {}

    for key, value in os.environ.items():
        if not key.startswith(ENV_PREFIX):
            continue

        nested_key = key.removeprefix(ENV_PREFIX)
        if "__" not in nested_key:
            continue

        namespace, field = nested_key.split("__", 1)
        namespace = namespace.lower()
        field = field.lower()
        if namespace == "ollama" and field in {"model", "default_options"}:
            raise SettingsConfigurationError(
                f"Environment override '{key}' uses removed legacy field " f"'ollama.{field}'"
            )
        namespace_model = Settings.model_fields.get(namespace)
        if (
            namespace_model is not None
            and namespace_model.annotation is not None
            and field in namespace_model.annotation.model_fields
        ):
            env_overrides.setdefault(namespace, {})[field] = value

    merged = {**data}

    for ns, fields in env_overrides.items():
        merged.setdefault(ns, {})
        merged[ns].update(fields)

    return Settings(**merged)


def get_namespace(name: str) -> dict[str, Any]:
    """
    Return a namespace as a plain dictionary.
    Example: get_namespace("ollama")
    """
    settings = get_settings()
    ns = getattr(settings, name, None)
    if ns is None:
        raise KeyError(f"Namespace '{name}' not found")
    return ns.model_dump()


def get(path: str) -> Any:
    """
    Return a single setting via dotted path.
    Example: get("ollama.active_model")
    """
    settings = get_settings()
    parts = path.split(".")
    obj = settings
    for part in parts:
        obj = getattr(obj, part, None)
        if obj is None:
            raise KeyError(f"Setting '{path}' not found")
    return obj
