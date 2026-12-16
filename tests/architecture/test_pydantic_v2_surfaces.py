import ast
import os
import subprocess
import sys
from pathlib import Path

from app.schemas.v1 import (
    IntelligenceStatusResp,
    MessageCreateReq,
    MessageResp,
    SessionCreateResp,
    SessionSnapshotResp,
    ToolInvokeResp,
)

TARGETS = (
    Path("app/schemas/v1.py"),
    Path("app/api/v1/session.py"),
    Path("app/config.py"),
)


def test_t31_target_files_use_only_pydantic_v2_syntax():
    violations: list[str] = []

    for path in TARGETS:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef) and node.name == "Config":
                violations.append(f"{path}: class Config")
            if isinstance(node, ast.Constant) and node.value in {"orm_mode", "schema_extra"}:
                violations.append(f"{path}: {node.value}")
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "dict"
            ):
                violations.append(f"{path}:{node.lineno}: .dict()")

    assert violations == []


def test_t32_affected_models_preserve_defaults_payloads_and_examples():
    assert SessionCreateResp(session_id="session-1").model_dump() == {
        "session_id": "session-1",
        "capabilities": {},
    }
    assert MessageCreateReq(content="hello").model_dump() == {
        "client_message_id": None,
        "role": "user",
        "content": "hello",
        "meta": None,
        "narrative_only": False,
    }

    message = MessageResp.model_validate(
        {
            "id": "message-1",
            "role": "assistant",
            "content": "A goblin appears.",
            "status": "completed",
            "created_at": "2026-09-26T12:34:56+00:00",
            "updated_at": "2026-09-26T12:35:10+00:00",
        }
    )
    assert message.model_dump(mode="json") == {
        "id": "message-1",
        "client_message_id": None,
        "role": "assistant",
        "content": "A goblin appears.",
        "status": "completed",
        "meta": None,
        "created_at": "2026-09-26T12:34:56Z",
        "updated_at": "2026-09-26T12:35:10Z",
        "canon": True,
    }
    assert ToolInvokeResp(error="tool unavailable").model_dump() == {
        "text": None,
        "meta": None,
        "error": "tool unavailable",
    }
    assert IntelligenceStatusResp(model_loaded=True).model_dump() == {
        "model_loaded": True,
        "queue_position": None,
        "estimated_wait_seconds": None,
    }
    assert SessionSnapshotResp(
        session_id="session-1", entries=[message], snapshot_at=1695841234.567
    ).model_dump(mode="json")["entries"] == [message.model_dump(mode="json")]

    expected_examples = {
        SessionCreateResp: {
            "session_id": "b3f1c2d4-...",
            "capabilities": {"streaming": True},
        },
        MessageCreateReq: {
            "client_message_id": "client-123",
            "role": "user",
            "content": "Describe a goblin ambush in two sentences.",
            "meta": {"tone": "grimdark"},
            "narrative_only": False,
        },
        MessageResp: {
            "id": "a1b2c3d4-...",
            "client_message_id": "client-123",
            "role": "assistant",
            "content": "A band of goblins springs from the underbrush...",
            "status": "completed",
            "meta": {"length_tokens": 42},
            "created_at": "2026-09-26T12:34:56Z",
            "updated_at": "2026-09-26T12:35:10Z",
        },
        ToolInvokeResp: {
            "text": "The tavern is dimly lit, filled with the scent of oak and ale.",
            "meta": {"source": "narrate"},
            "error": None,
        },
        IntelligenceStatusResp: {
            "model_loaded": True,
            "queue_position": 2,
            "estimated_wait_seconds": 8.4,
        },
        SessionSnapshotResp: {
            "session_id": "b3f1c2d4-...",
            "entries": [],
            "snapshot_at": 1695841234.567,
        },
    }
    for model, expected in expected_examples.items():
        assert model.model_json_schema()["example"] == expected


def test_message_resp_normalizes_naive_timestamps_to_utc():
    message = MessageResp.model_validate(
        {
            "id": "message-naive",
            "status": "completed",
            "created_at": "2026-09-26T12:34:56",
            "updated_at": "2026-09-26T12:35:10",
        }
    )

    dumped = message.model_dump(mode="json")
    assert dumped["created_at"] == "2026-09-26T12:34:56Z"
    assert dumped["updated_at"] == "2026-09-26T12:35:10Z"


def test_t33_target_modules_build_without_pydantic_migration_warnings(monkeypatch):
    monkeypatch.setenv("VOX_MAGISTRI_APP__MAX_TURNS", "9")
    result = subprocess.run(
        [
            sys.executable,
            "-W",
            "always",
            "-c",
            (
                "import app.schemas.v1; "
                "import app.api.v1.session; "
                "from app.config import get_namespace; "
                "assert get_namespace('app')['max_turns'] == 9"
            ),
        ],
        check=False,
        capture_output=True,
        text=True,
        env=os.environ.copy(),
    )

    assert result.returncode == 0, result.stderr
    migration_messages = (
        "PydanticDeprecatedSince20",
        "config keys have changed in V2",
        "class-based `config`",
    )
    assert all(message not in result.stderr for message in migration_messages)
