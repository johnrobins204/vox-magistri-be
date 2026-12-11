# app/deps.py
import secrets
from typing import Any

from fastapi import Header, HTTPException

from app.config import get_settings

# Module-level container for services. create_app() will call set_services().
_services: Any | None = None


def set_services(services: Any) -> None:
    """
    Called once at app creation time to make the services available to dependency functions.
    `services` can be a dict or a dataclass with attributes like 'inference', 'session', 'tool', etc.
    """
    global _services
    _services = services


# Dependency getters used by routers
def get_services():
    if _services is None:
        raise RuntimeError("Services not configured. Call create_app(services=...) first.")
    return _services


def get_inference_service():
    s = get_services()
    # support both dict and attribute access
    return s.get("inference") if isinstance(s, dict) else getattr(s, "inference", None)


def get_session_store():
    s = get_services()
    return s.get("session") if isinstance(s, dict) else getattr(s, "session", None)


def get_tool_service():
    s = get_services()
    return s.get("tool") if isinstance(s, dict) else getattr(s, "tool", None)


def get_reference():
    s = get_services()
    return s.get("reference") if isinstance(s, dict) else getattr(s, "reference", None)


def get_world_store():
    s = get_services()
    return s.get("world") if isinstance(s, dict) else getattr(s, "world", None)


def get_encounter_service():
    s = get_services()
    return s.get("encounter") if isinstance(s, dict) else getattr(s, "encounter", None)


def get_mutation_service():
    s = get_services()
    return s.get("mutation") if isinstance(s, dict) else getattr(s, "mutation", None)


def get_action_economy_service():
    s = get_services()
    economy = s.get("action_economy") if isinstance(s, dict) else getattr(s, "action_economy", None)
    if economy is not None:
        return economy
    turn = s.get("turn") if isinstance(s, dict) else getattr(s, "turn", None)
    return getattr(turn, "action_economy", None) if turn is not None else None


def get_turn_workflow_service():
    s = get_services()
    return s.get("turn") if isinstance(s, dict) else getattr(s, "turn", None)


def get_turn_draft_service():
    s = get_services()
    if isinstance(s, dict):
        turn = s.get("turn")
    else:
        turn = getattr(s, "turn", None)
    if turn is not None:
        return getattr(turn, "draft_service", None)
    return None


def is_valid_local_token(token: str | None) -> bool:
    if not token:
        return False
    configured = get_settings().auth.local_dev_token
    return secrets.compare_digest(token.encode(), configured.encode())


def require_local_token(authorization: str | None = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid token")
    token = authorization.split(" ", 1)[1]
    if not is_valid_local_token(token):
        raise HTTPException(status_code=401, detail="Missing or invalid token")
    return token
