"""Typed loader for domain game rules, storage limits, and runtime budgets."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, fields
from pathlib import Path
from typing import TypeVar

_DEFAULT_CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "constants.json"
_T = TypeVar("_T")


def _load_section(cls: type[_T], data: dict[str, int], env_prefix: str = "VOX_") -> _T:
    kwargs: dict[str, int] = {}
    for field in fields(cls):  # type: ignore[arg-type]
        env_key = f"{env_prefix}{field.name.upper()}"
        raw_env = os.getenv(env_key)
        if raw_env is not None:
            kwargs[field.name] = int(raw_env)
        elif field.name in data:
            kwargs[field.name] = int(data[field.name])
    return cls(**kwargs)


@dataclass(frozen=True)
class GameRules:
    """Tabletop 5e mechanics and progression bounds."""

    d20_nat_crit: int = 20
    max_character_level: int = 20
    max_spell_level: int = 9
    max_dc: int = 30
    max_ac: int = 40
    max_damage_amount: int = 999
    ranged_weapon_threshold_ft: int = 15
    recharge_d6_max: int = 6


@dataclass(frozen=True)
class StorageLimits:
    """Persistence, identifier, and API payload bounds."""

    session_id_max_len: int = 64
    draft_id_max_len: int = 64
    identity_max_len: int = 128
    query_max_limit: int = 1000
    campaign_brief_max_chars: int = 8000
    condition_label_max_len: int = 40


@dataclass(frozen=True)
class RuntimeBudgets:
    """Prompt, adjudication, and mutation safety caps."""

    max_evidence_items: int = 20
    max_adjudication_targets: int = 20
    max_recent_turns: int = 6
    max_campaign_setup_ids: int = 12
    max_conditions_per_mutation: int = 8
    min_keyword_token_len: int = 3


def load_constants(
    config_path: Path | None = None,
) -> tuple[GameRules, StorageLimits, RuntimeBudgets]:
    path = config_path or Path(os.getenv("VOX_CONSTANTS_FILE", _DEFAULT_CONFIG_PATH))
    payload = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return (
        _load_section(GameRules, payload.get("game_rules", {})),
        _load_section(StorageLimits, payload.get("storage_limits", {})),
        _load_section(RuntimeBudgets, payload.get("runtime_budgets", {})),
    )


RULES, LIMITS, BUDGETS = load_constants()
