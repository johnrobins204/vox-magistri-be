# app/deps.py
import secrets
from typing import Any

from fastapi import Header, HTTPException
from starlette.requests import HTTPConnection

from app.config import get_settings

_services: dict[str, Any] | None = None


def set_services(services: dict[str, Any]) -> None:
    global _services
    _services = services


# Dependency getters used by routers
def get_services(connection: HTTPConnection = None) -> dict[str, Any]:
    if connection is not None:
        return connection.app.state.services
    if _services is None:
        raise RuntimeError("Services not configured. Call create_app(services=...) first.")
    return _services


def get_inference_service(connection: HTTPConnection = None):
    return get_services(connection).get("inference")


def get_session_store(connection: HTTPConnection = None):
    return get_services(connection).get("session")


def get_tool_service(connection: HTTPConnection = None):
    return get_services(connection).get("tool")


def get_reference(connection: HTTPConnection = None):
    return get_services(connection).get("reference")


def get_reference_narratives(connection: HTTPConnection = None):
    return get_services(connection).get("reference_narratives")


def get_world_store(connection: HTTPConnection = None):
    return get_services(connection).get("world")


def get_encounter_service(connection: HTTPConnection = None):
    return get_services(connection).get("encounter")


def get_mutation_service(connection: HTTPConnection = None):
    return get_services(connection).get("mutation")


def get_action_economy_service(connection: HTTPConnection = None):
    services = get_services(connection)
    economy = services.get("action_economy")
    if economy is not None:
        return economy
    turn = services.get("turn")
    return getattr(turn, "action_economy", None) if turn is not None else None


def get_turn_workflow_service(connection: HTTPConnection = None):
    return get_services(connection).get("turn")


def get_turn_draft_service(connection: HTTPConnection = None):
    return get_services(connection).get("turn_draft")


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



def get_turn_interview_service(connection: HTTPConnection = None):
    """Resolve the session-scoped turn interview service."""
    return get_services(connection).get("turn_interview")
