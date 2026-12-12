"""SPEC-0067 WP-2 backend import-direction regressions."""

from __future__ import annotations

import ast
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.factory import create_app

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app"


def _parse(relative_path: str) -> ast.Module:
    return ast.parse((APP / relative_path).read_text(encoding="utf-8"))


def _runtime_imports(relative_path: str) -> set[str]:
    tree = _parse(relative_path)
    imports: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.If) and ast.unparse(node.test) == "TYPE_CHECKING":
            continue
        for child in ast.walk(node):
            if isinstance(child, ast.Import):
                imports.update(alias.name for alias in child.names)
            elif isinstance(child, ast.ImportFrom) and child.module:
                imports.add(child.module)
    return imports


def test_python_import_layers_are_acyclic() -> None:
    character_package_imports = _runtime_imports("models/character/__init__.py")
    character_model_imports = _runtime_imports("models/character/character.py")

    assert "app.models.action_economy" not in character_package_imports
    assert "app.models.action_economy" not in character_model_imports
    assert "app.models.action_economy.actors" in character_model_imports


def test_schemas_and_pure_builders_do_not_import_runtime_services() -> None:
    prohibited_prefixes = ("app.services", "app.deps", "app.api", "app.factory")
    imports = {
        module
        for path in ("schemas/turn.py", "intelligence/prompts/chat.py")
        for module in _runtime_imports(path)
    }

    assert not any(module.startswith(prohibited_prefixes) for module in imports)


def test_service_registry_is_owned_by_each_fastapi_app() -> None:
    first_services = {"session": object(), "inference": object()}
    second_services = {"session": object(), "inference": object()}
    first = create_app(services=first_services)
    second = create_app(services=second_services)

    assert first.state.services is first_services
    assert second.state.services is second_services
    assert first.state.services is not second.state.services

    providers = _parse("deps.py")
    service_provider = next(
        node
        for node in providers.body
        if isinstance(node, ast.FunctionDef) and node.name == "get_services"
    )
    assert [
        arg.annotation and ast.unparse(arg.annotation) for arg in service_provider.args.args
    ] == ["HTTPConnection"]


def test_provider_wiring_and_turn_contract_remain_operational(app: FastAPI) -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/sessions/validation/turn-workflow",
            headers={"Authorization": "Bearer dev"},
            json={"action": "start_turn", "prompt": "  Wait.  ", "plan": None},
        )

    assert response.status_code == 404
    assert response.json() == {"detail": "Session not found"}
