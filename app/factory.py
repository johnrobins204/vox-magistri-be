# app/factory.py
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1 import (
    about,
    campaign,
    characters,
    encounter,
    intelligence,
    mutations,
    reference,
    session,
    turn,
    world,
    ws,
)
from app.deps import set_services
from app.services.logger import get_logger

logger = get_logger(__name__)


def create_app(*, services, title: str = "DnD DM Server") -> FastAPI:
    """
    Create and configure the FastAPI app, wiring the provided services into deps.
    The `services` object should be the same dict or dataclass returned by build_services().
    """
    app = FastAPI(title=title)
    app.state.services = services
    set_services(services)

    @app.exception_handler(RequestValidationError)
    async def turn_kind_validation_exception(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        if request.url.path.endswith("/turn"):
            try:
                body = await request.json()
            except Exception:
                body = {}
            kind = body.get("kind")
            has_dialogue = body.get("dialogue_text") is not None
            has_action = body.get("action") is not None
            mismatch = (
                (kind == "action" and has_dialogue)
                or (kind == "dialogue" and has_action)
                or (kind == "combination" and (not has_dialogue or not has_action))
            )
            if mismatch:
                if kind == "action":
                    detail = "dialogue_text is not allowed for action"
                elif kind == "dialogue":
                    detail = "action is not allowed for dialogue"
                elif not has_dialogue:
                    detail = "dialogue_text is required"
                else:
                    detail = "action is required"
                return JSONResponse(status_code=400, content={"detail": detail})
        errors = []
        for error in exc.errors():
            errors.append(
                {
                    "type": error.get("type"),
                    "loc": list(error.get("loc", [])),
                    "msg": error.get("msg"),
                    "input": error.get("input"),
                }
            )
        return JSONResponse(status_code=422, content={"detail": errors})

    # CORS - adjust origins for your dev environment
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ------------------------------------------------------------
    # Include Routers (v1 API)
    # ------------------------------------------------------------
    app.include_router(about.router)  # /api/v1/about
    app.include_router(campaign.router)  # /api/v1/campaigns/...
    app.include_router(characters.router)  # /api/v1/characters/...
    app.include_router(session.router)  # /api/v1/sessions/...
    app.include_router(intelligence.router)  # /api/v1/intel/...
    app.include_router(ws.router)  # /api/v1/ws/...
    app.include_router(reference.router)  # /api/v1/reference/...
    app.include_router(world.router)  # /api/v1/world/...
    app.include_router(encounter.router)  # /api/v1/sessions/.../encounter
    app.include_router(mutations.router)  # /api/v1/sessions/.../mutations
    app.include_router(turn.router)  # /api/v1/sessions/{session_id}/opening|turn

    # ------------------------------------------------------------
    # Startup hook: optional warmup
    # ------------------------------------------------------------
    @app.on_event("startup")
    async def _on_startup():
        logger.info("App startup: checking services")
        inference = services.get("inference") or getattr(services, "inference", None)
        if inference is not None and getattr(inference, "model_loaded", False):
            logger.info("Inference model loaded")
        else:
            logger.info("Inference model not loaded or not provided")

    # ------------------------------------------------------------
    # Shutdown hook: graceful cleanup
    # ------------------------------------------------------------
    @app.on_event("shutdown")
    async def _on_shutdown():
        logger.info("App shutdown: cleaning up services")
        inference = services.get("inference") or getattr(services, "inference", None)
        if inference is not None:
            shutdown_coro = getattr(inference, "shutdown", None)
            if shutdown_coro:
                try:
                    await shutdown_coro()
                except Exception:
                    logger.exception("Error shutting down inference service")
        session_store = services.get("session") or getattr(services, "session", None)
        if session_store is not None:
            close = getattr(session_store, "close", None)
            if close is not None:
                try:
                    close()
                except Exception:
                    logger.exception("Error closing session repository")

    return app
