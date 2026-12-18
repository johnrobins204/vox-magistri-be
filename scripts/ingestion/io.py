"""Deterministic JSON and file helpers for Open5e ingestion."""

import hashlib
import json
import os
import shutil
import tempfile
from pathlib import Path


def read_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read_text(path: Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def exists(path: Path) -> bool:
    return Path(path).exists()


def compact_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def render_jsonl(records: list[dict]) -> str:
    if not records:
        return ""
    return "\n".join(compact_json(record) for record in records) + "\n"


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(Path(path).read_bytes())


def make_parent(path: Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, text: str) -> None:
    path = Path(path)
    make_parent(path)
    path.write_text(text, encoding="utf-8", newline="\n")


def replace_file(path: Path, content: bytes) -> None:
    """Atomically replace one generated file after validation has completed."""
    path = Path(path)
    make_parent(path)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(content)
        os.chmod(name, 0o644)
        os.replace(name, path)
    except BaseException:
        Path(name).unlink(missing_ok=True)
        raise


def copy_file(source: Path, target: Path) -> None:
    shutil.copyfile(source, target)


def load_documents(snapshot_dir: Path, file_name: str = "_documents.json") -> dict[str, dict]:
    rows = read_json(Path(snapshot_dir) / file_name)
    if not isinstance(rows, list):
        raise ValueError(f"{file_name} must contain a list")
    result: dict[str, dict] = {}
    for document in rows:
        if not isinstance(document, dict) or not isinstance(document.get("key"), str):
            raise ValueError(f"{file_name} contains an invalid document")
        key = document["key"]
        if key in result:
            raise ValueError(f"{file_name} contains duplicate document key {key!r}")
        result[key] = document
    return result
