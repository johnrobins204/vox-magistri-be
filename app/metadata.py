import json
import platform
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from app.config import get_settings

APPLICATION_NAME = "Vox Magistri"
APPLICATION_VERSION = "0.1.0"


def _installed_version(package: str) -> str | None:
    try:
        return version(package)
    except PackageNotFoundError:
        return None


def _frontend_version(package: str) -> str | None:
    try:
        lock_path = Path("frontend/package-lock.json")
        lock = json.loads(lock_path.read_text(encoding="utf-8"))
        entry = lock["packages"][f"node_modules/{package}"]
        return entry["version"]
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError):
        return None


def _python_version() -> str | None:
    return platform.python_version()


def _safe_installed_version(package: str) -> str | None:
    try:
        return _installed_version(package)
    except Exception:  # noqa: BLE001  # About metadata must remain available on package errors.
        return None


def get_about_metadata() -> dict:
    settings = get_settings()
    active_model = settings.ollama.active_model
    return {
        "application_name": APPLICATION_NAME,
        "application_version": APPLICATION_VERSION,
        "ollama_active_model": active_model,
        "ollama_verifier_model": settings.ollama.verifier_model or active_model,
        "python_version": _python_version(),
        "fastapi_version": _safe_installed_version("fastapi"),
        "pydantic_version": _safe_installed_version("pydantic"),
        "react_version": _frontend_version("react"),
        "vite_version": _frontend_version("vite"),
    }
