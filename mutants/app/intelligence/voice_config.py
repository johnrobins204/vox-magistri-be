from __future__ import annotations

import json
from pathlib import Path

from app.services.logger import get_logger

logger = get_logger(__name__)

VOICE_CONFIGS_PATH = Path(__file__).resolve().parent / "voice_configs" / "voice_configs.json"


def load_voice_configs(path: Path | str = VOICE_CONFIGS_PATH) -> dict[str, str]:
    """Load voice configuration, returning an empty mapping after logging a failure."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        reason = "missing"
    except (OSError, UnicodeDecodeError):
        reason = "unreadable"
    except ValueError:
        reason = "invalid_json"
    else:
        if isinstance(data, dict):
            configs: dict[str, str] = {}
            for key, value in data.items():
                if isinstance(key, str) and isinstance(value, str):
                    configs[key] = value
                else:
                    logger.warning("voice_configs.entry_dropped", extra={"key": str(key)})
            return configs
        reason = "not_object"
    logger.warning("voice_configs.unavailable", extra={"path": str(path), "reason": reason})
    return {}
