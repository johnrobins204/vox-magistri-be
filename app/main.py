import argparse
import asyncio
import sys
from collections.abc import Sequence

from uvicorn import Config, Server

from app.config import Settings, get_settings
from app.deps import get_inference_service
from app.factory import create_app
from app.repos import make_default_repos, seed_sample_data
from app.services.build_services import build_services
from app.services.logger import get_logger, init_logging

logger = get_logger("dnd_app")


def parse_args(argv: Sequence[str] | None = None, settings: Settings | None = None):
    if settings is None:
        settings = get_settings()
    p = argparse.ArgumentParser(prog="dnd-server")
    p.add_argument("--host", default=settings.server.host)
    p.add_argument("--port", type=int, default=settings.server.port)
    p.add_argument("--seed", action="store_true")
    p.add_argument("--no-tools", action="store_true")
    p.add_argument("--debug", action="store_true")
    return p.parse_args(argv)


async def _run_uvicorn(app, host: str, port: int, reload: bool = False):
    config = Config(app=app, host=host, port=port, reload=reload)
    server = Server(config=config)
    await server.serve()


def main(argv: Sequence[str] | None = None) -> int:
    settings = get_settings()
    args = parse_args(argv, settings)

    init_logging(log_dir=settings.logging.log_dir, debug_enabled=args.debug)
    logger.info("Starting DnD server", extra={"debug": args.debug})

    repos = make_default_repos(settings.database.url)

    if args.seed:
        try:
            seed_sample_data(repos)
        except Exception:
            logger.exception("Failed to seed sample data")

    try:
        services = build_services(repos, enable_tool_discovery=not args.no_tools)
    except Exception:
        logger.exception("Failed to build services")
        return 1

    try:
        app = create_app(services=services, debug_enabled=args.debug)
    except Exception:
        logger.exception("Failed to create FastAPI app")
        return 1

    async def _shutdown_services():
        inference = get_inference_service()
        shutdown_coro = getattr(inference, "shutdown", None)
        if shutdown_coro:
            await shutdown_coro()

    try:
        asyncio.run(_run_uvicorn(app, host=args.host, port=args.port, reload=args.debug))
    except KeyboardInterrupt:
        asyncio.run(_shutdown_services())
        return 0
    except Exception:
        logger.exception("Unhandled exception")
        asyncio.run(_shutdown_services())
        return 1

    asyncio.run(_shutdown_services())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
