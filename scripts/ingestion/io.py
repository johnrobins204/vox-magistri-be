"""File operations for build-time Open5e ingestion."""

import json
import shutil
from pathlib import Path

from scripts.ingestion import config


def read_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_text(path: Path, text: str) -> None:
    Path(path).write_text(text, encoding="utf-8", newline="\n")


def read_text(path: Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def exists(path: Path) -> bool:
    return Path(path).exists()


def make_parent(path: Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)


def copy_file(source: Path, target: Path) -> None:
    shutil.copyfile(source, target)


def _load_reserved(out_path: Path) -> dict[str, str]:
    """source_key -> id from the previously committed file, so those ids never move."""
    if not exists(out_path):
        return {}
    return {
        record["source_key"]: record["id"]
        for record in read_json(out_path)
        if "source_key" in record
    }


def _load_overlays(dataset: str, overlay_path: Path | None) -> list[dict]:
    if overlay_path is None:
        path = config.OVERLAY_DIR / f"{dataset}.json"
        if not exists(path):
            return []
    else:
        path = overlay_path
    return read_json(path)


def _load_documents(snapshot_dir: Path) -> dict[str, dict] | None:
    path = Path(snapshot_dir) / config.DOCUMENTS_FILE
    if not exists(path):
        return None
    return {doc["key"]: doc for doc in read_json(path)}
