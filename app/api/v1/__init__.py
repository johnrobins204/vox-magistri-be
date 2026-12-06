"""
Version 1 API namespace.

Routers exposed here:
- intelligence: intelligence-related endpoints
- reference: read-only reference data (species catalog)
- session: chat/session lifecycle endpoints
- ws: WebSocket endpoints
"""

from app.api.v1 import (
    about,
    campaign,
    encounter,
    intelligence,
    mutations,
    reference,
    session,
    turn,
    world,
    ws,
)

__all__ = [
    "about",
    "campaign",
    "session",
    "intelligence",
    "mutations",
    "reference",
    "encounter",
    "world",
    "turn",
    "ws",
]
