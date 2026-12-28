"""Validated metadata and on-demand access to generated creature narratives."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

from app.services.logger import get_logger

logger = get_logger(__name__)

SHA256_PATTERN = r"^[0-9a-f]{64}$"
_RECORD_MATCH_FIELDS = (
    "document_key",
    "document_version",
    "id",
    "model",
    "name",
    "publisher",
    "source",
    "source_file",
    "source_key",
    "template",
)


class CreatureNarrativeRuntimeError(RuntimeError):
    """Generated narrative storage cannot safely serve a request."""


class AuditEvidence(BaseModel):
    model_config = ConfigDict(extra="forbid")

    forbidden_hits: list[str]
    mechanics_leaks: list[str]
    second_person_hits: list[str]


class StoredMessage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: str
    content: str


class _IndexItemBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    document_key: str | None
    document_version: str | None
    evidence: dict[str, Any]
    id: str | None
    name: str
    publisher: str | None
    reason: str | None
    source: str | None
    source_file: str | None = None
    source_key: str
    state: str


class CleanIndexItem(_IndexItemBase):
    state: Literal["clean"]
    line: int = Field(ge=1)
    line_sha256: str = Field(pattern=SHA256_PATTERN)
    model: str
    template: str
    source_file: str


class NeedsReviewIndexItem(_IndexItemBase):
    state: Literal["needs_review"]
    evidence: AuditEvidence
    model: str
    reason: str
    template: str
    source_file: str


class UnavailableIndexItem(_IndexItemBase):
    state: Literal["unavailable"]
    reason: str


IndexItem = Annotated[
    CleanIndexItem | NeedsReviewIndexItem | UnavailableIndexItem,
    Field(discriminator="state"),
]


class CreatureNarrativeIndex(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[IndexItem]
    jsonl: str
    jsonl_sha256: str = Field(pattern=SHA256_PATTERN)
    record_count: int = Field(ge=0)
    schema_version: Literal[1]

    @model_validator(mode="after")
    def _validate_links(self):
        clean = [item for item in self.items if item.state == "clean"]
        if len(clean) != self.record_count:
            raise ValueError("clean item count must equal record_count")
        ids = [item.id for item in self.items if item.id is not None]
        if len(ids) != len(set(ids)):
            raise ValueError("canonical creature ids must be unique")
        lines = [item.line for item in clean]
        if sorted(lines) != list(range(1, self.record_count + 1)):
            raise ValueError("clean item lines must be contiguous")
        return self


class CleanNarrativeRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    audit: AuditEvidence
    document_key: str | None
    document_version: str | None
    id: str
    messages: list[StoredMessage]
    model: str
    name: str
    narrative: str
    publisher: str | None
    source: str | None
    source_file: str
    source_key: str
    template: str


class CreatureNarrativeRuntime:
    """Keep the compact index in memory and parse one requested JSONL record."""

    index_name: str = "_creature-narratives-index.json"

    def __init__(
        self,
        directory: Path | None,
        index: CreatureNarrativeIndex | None = None,
        failure: CreatureNarrativeRuntimeError | None = None,
    ) -> None:
        self.directory = directory
        self._index = index
        self._failure = failure
        self._by_id = (
            {item.id: item for item in index.items if item.id is not None} if index else {}
        )

    @staticmethod
    def _load_index(index_path: Path) -> CreatureNarrativeIndex:
        try:
            raw_index = json.loads(index_path.read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            raise CreatureNarrativeRuntimeError("creature_narrative_index:missing") from exc
        except (OSError, UnicodeDecodeError) as exc:
            raise CreatureNarrativeRuntimeError("creature_narrative_index:unreadable") from exc
        except ValueError as exc:
            raise CreatureNarrativeRuntimeError("creature_narrative_index:invalid_json") from exc
        try:
            index = CreatureNarrativeIndex.model_validate(raw_index)
        except ValidationError as exc:
            raise CreatureNarrativeRuntimeError("creature_narrative_index:invalid_schema") from exc
        if Path(index.jsonl).name != index.jsonl or not index.jsonl.endswith(".jsonl"):
            raise CreatureNarrativeRuntimeError("creature_narrative_index:artifact_name_invalid")
        return index

    @staticmethod
    def _verify_artifact(root: Path, index: CreatureNarrativeIndex) -> None:
        artifact_path = root / index.jsonl
        try:
            artifact = artifact_path.read_bytes()
        except FileNotFoundError as exc:
            raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:missing") from exc
        except OSError as exc:
            raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:unreadable") from exc
        if hashlib.sha256(artifact).hexdigest() != index.jsonl_sha256:
            raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:checksum_mismatch")
        if len(artifact.splitlines()) != index.record_count:
            raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:line_count_mismatch")

    @classmethod
    def from_directory(cls, directory: Path | str) -> CreatureNarrativeRuntime:
        root = Path(directory)
        index = cls._load_index(root / cls.index_name)
        cls._verify_artifact(root, index)
        return cls(root, index)

    @classmethod
    def from_failure(cls, failure: CreatureNarrativeRuntimeError) -> CreatureNarrativeRuntime:
        return cls(None, failure=failure)

    @property
    def count(self) -> int:
        return len(self._index.items) if self._index is not None else 0

    def read(self, creature_id: str) -> dict[str, Any] | None:
        try:
            return self._read(creature_id)
        except CreatureNarrativeRuntimeError as exc:
            logger.error(
                "creature_narrative.read_failed",
                extra={"creature_id": creature_id, "reason": str(exc)},
            )
            raise

    @staticmethod
    def _read_line(path: Path, target_line: int) -> bytes:
        try:
            with path.open("rb") as stream:
                for line_number, line_bytes in enumerate(stream, 1):
                    if line_number == target_line:
                        return line_bytes.rstrip(b"\n")
                raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:line_missing")
        except CreatureNarrativeRuntimeError:
            raise
        except OSError as exc:
            raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:unreadable") from exc

    @staticmethod
    def _decode_and_verify_record(encoded: bytes, item: CleanIndexItem) -> dict[str, Any]:
        if hashlib.sha256(encoded).hexdigest() != item.line_sha256:
            raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:line_checksum_mismatch")
        try:
            record = CleanNarrativeRecord.model_validate_json(encoded)
        except (ValidationError, ValueError) as exc:
            raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:malformed_json") from exc
        indexed = item.model_dump()
        for field in _RECORD_MATCH_FIELDS:
            if getattr(record, field) != indexed[field]:
                raise CreatureNarrativeRuntimeError(f"creature_narrative_jsonl:{field}_mismatch")
        if record.audit.model_dump() != item.evidence:
            raise CreatureNarrativeRuntimeError("creature_narrative_jsonl:audit_mismatch")
        return {**record.model_dump(), "state": "clean"}

    def _read(self, creature_id: str) -> dict[str, Any] | None:
        if self._failure is not None:
            raise self._failure
        if self._index is None or self.directory is None:
            raise CreatureNarrativeRuntimeError("creature_narrative_runtime:unavailable")
        item = self._by_id.get(creature_id)
        if item is None:
            return None
        if item.state != "clean":
            return {**item.model_dump(exclude={"line", "line_sha256"})}
        encoded = self._read_line(self.directory / self._index.jsonl, item.line)
        return self._decode_and_verify_record(encoded, item)


def build_creature_narrative_runtime(
    directory: Path | str | None = None,
) -> CreatureNarrativeRuntime:
    root = Path(directory) if directory is not None else Path(__file__).resolve().parent
    try:
        return CreatureNarrativeRuntime.from_directory(root)
    except CreatureNarrativeRuntimeError as exc:
        logger.error(
            "creature_narrative.catalog_unavailable",
            extra={"reason": str(exc)},
        )
        return CreatureNarrativeRuntime.from_failure(exc)
