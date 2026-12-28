"""Manifest-validated, lazy paged access to generated reference catalogs."""

from __future__ import annotations

import hashlib
import json
import os
from collections.abc import Iterator, Mapping, Sequence
from pathlib import Path
from threading import Lock
from typing import Any, BinaryIO, ClassVar, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

from app.reference.armor import Armor
from app.reference.backgrounds import Background
from app.reference.classes import ClassCatalogEntry
from app.reference.conditions import Condition
from app.reference.creatures import Creature
from app.reference.feats import Feat
from app.reference.magicitems import MagicItem
from app.reference.rules import Rule
from app.reference.sections import Section
from app.reference.species import Species
from app.reference.spells import Spell
from app.reference.weapons import Weapon
from app.services.logger import get_logger

logger = get_logger(__name__)

CATALOG_DATASETS = frozenset(
    {
        "armor",
        "backgrounds",
        "classes",
        "conditions",
        "creatures",
        "feats",
        "magicitems",
        "rules",
        "sections",
        "species",
        "spells",
        "weapons",
    }
)
type DatasetName = Literal[
    "armor",
    "backgrounds",
    "classes",
    "conditions",
    "creatures",
    "feats",
    "magicitems",
    "rules",
    "sections",
    "species",
    "spells",
    "weapons",
]
type CatalogEntry = (
    Armor
    | Background
    | ClassCatalogEntry
    | Condition
    | Creature
    | Feat
    | MagicItem
    | Rule
    | Section
    | Species
    | Spell
    | Weapon
)
type FileIdentity = tuple[int, int, int, int, int]

MODELS: dict[str, type[BaseModel]] = {
    "armor": Armor,
    "backgrounds": Background,
    "classes": ClassCatalogEntry,
    "conditions": Condition,
    "creatures": Creature,
    "feats": Feat,
    "magicitems": MagicItem,
    "rules": Rule,
    "sections": Section,
    "species": Species,
    "spells": Spell,
    "weapons": Weapon,
}


class CatalogRuntimeError(RuntimeError):
    """A generated catalog cannot safely serve a requested page."""


class CatalogDatasetManifest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    file: str
    line_count: int = Field(ge=0)
    output_count: int = Field(ge=0)
    rejection_count: int = Field(ge=0)
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    source_count: int = Field(ge=0)
    source_file: str
    source_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")

    @model_validator(mode="after")
    def _check_counts(self):
        if self.line_count != self.output_count or self.source_count != (
            self.output_count + self.rejection_count
        ):
            raise ValueError("catalog manifest counts do not reconcile")
        return self


class CatalogTotals(BaseModel):
    model_config = ConfigDict(extra="forbid")

    output_count: int = Field(ge=0)
    rejection_count: int = Field(ge=0)
    source_count: int = Field(ge=0)


class CatalogManifest(BaseModel):
    model_config = ConfigDict(extra="allow")

    version: str
    datasets: dict[str, CatalogDatasetManifest]
    totals: CatalogTotals

    @model_validator(mode="after")
    def _check_dataset_coverage(self):
        if set(self.datasets) != CATALOG_DATASETS:
            raise ValueError("catalog manifest must name exactly the 12 supported datasets")
        if (
            sum(item.source_count for item in self.datasets.values()),
            sum(item.output_count for item in self.datasets.values()),
            sum(item.rejection_count for item in self.datasets.values()),
        ) != (
            self.totals.source_count,
            self.totals.output_count,
            self.totals.rejection_count,
        ):
            raise ValueError("catalog manifest totals do not reconcile")
        return self


class CatalogReconciliationDataset(BaseModel):
    model_config = ConfigDict(extra="forbid")

    dataset: DatasetName
    output_count: int = Field(ge=0)
    rejection_count: int = Field(ge=0)
    source_count: int = Field(ge=0)
    status: Literal["reconciled"]


class CatalogReconciliation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    datasets: list[CatalogReconciliationDataset]
    status: Literal["reconciled"]
    totals: CatalogTotals

    @property
    def total_output_count(self) -> int:
        return self.totals.output_count


class CatalogInventoryDataset(BaseModel):
    model_config = ConfigDict(extra="forbid")

    dataset: DatasetName
    file: str
    source_count: int
    output_count: int
    rejection_count: int
    line_count: int


class CatalogInventory(BaseModel):
    model_config = ConfigDict(extra="forbid")

    datasets: list[CatalogInventoryDataset]
    total_source_count: int
    total_output_count: int
    total_rejection_count: int


class CatalogPage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    dataset: DatasetName
    page: int
    page_size: int
    total: int
    next_page: int | None
    entries: list[CatalogEntry]


class CatalogListAdapter(Sequence[BaseModel]):
    """List-compatible lazy adapter for existing Python consumers."""

    def __init__(self, runtime: CatalogRuntime, dataset: str) -> None:
        self.runtime = runtime
        self.dataset = dataset
        self._loaded: list[BaseModel] | None = None

    @property
    def model(self) -> type[BaseModel]:
        return MODELS[self.dataset]

    def __len__(self) -> int:
        if self._loaded is not None:
            return len(self._loaded)
        return self.runtime._manifest.datasets[self.dataset].output_count

    def __iter__(self) -> Iterator[BaseModel]:
        if self._loaded is None:
            entries: list[BaseModel] = []
            page = 1
            while True:
                result = self.runtime.page(self.dataset, page, 200)
                entries.extend(result.entries)
                if result.next_page is None:
                    break
                page = result.next_page
            self._loaded = entries
        return iter(self._loaded)

    def __getitem__(self, index: int | slice) -> BaseModel | list[BaseModel]:
        return list(self)[index]


class CatalogRuntime(Mapping[str, CatalogListAdapter]):
    """One validated inventory with lazy list adapters and page reads."""

    manifest_name: ClassVar[str] = "_catalog-manifest.json"
    reconciliation_name: ClassVar[str] = "_reconciliation.json"
    max_page_size: ClassVar[int] = 200

    def __init__(
        self,
        directory: Path,
        manifest: CatalogManifest,
        reconciliation: CatalogReconciliation,
        file_identities: dict[str, FileIdentity],
    ) -> None:
        self.directory = directory
        self._manifest = manifest
        self.reconciliation = reconciliation
        self._file_identities = file_identities
        self._line_offsets = {dataset: [0] for dataset in CATALOG_DATASETS}
        self._dataset_locks = {dataset: Lock() for dataset in CATALOG_DATASETS}
        ordered = sorted(CATALOG_DATASETS)
        self.inventory = CatalogInventory(
            datasets=[
                CatalogInventoryDataset(
                    dataset=dataset,
                    file=manifest.datasets[dataset].file,
                    line_count=manifest.datasets[dataset].line_count,
                    output_count=manifest.datasets[dataset].output_count,
                    rejection_count=manifest.datasets[dataset].rejection_count,
                    source_count=manifest.datasets[dataset].source_count,
                )
                for dataset in ordered
            ],
            total_source_count=manifest.totals.source_count,
            total_output_count=manifest.totals.output_count,
            total_rejection_count=manifest.totals.rejection_count,
        )
        self._adapters = {dataset: CatalogListAdapter(self, dataset) for dataset in ordered}

    @classmethod
    def from_directory(cls, directory: Path | str) -> CatalogRuntime:
        root = Path(directory)
        manifest = cls._read_manifest(root / cls.manifest_name)
        file_identities = cls._validate_files(root, manifest)
        reconciliation = cls._read_reconciliation(root / cls.reconciliation_name, manifest)
        return cls(root, manifest, reconciliation, file_identities)

    @staticmethod
    def _read_json(path: Path, label: str) -> object:
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            raise CatalogRuntimeError(f"{label}:missing") from exc
        except (OSError, UnicodeDecodeError) as exc:
            raise CatalogRuntimeError(f"{label}:unreadable") from exc
        except ValueError as exc:
            raise CatalogRuntimeError(f"{label}:invalid_json") from exc

    @classmethod
    def _read_manifest(cls, path: Path) -> CatalogManifest:
        try:
            return CatalogManifest.model_validate(cls._read_json(path, "catalog_manifest"))
        except ValidationError as exc:
            raise CatalogRuntimeError("catalog_manifest:invalid_schema") from exc

    @classmethod
    def _validate_files(cls, root: Path, manifest: CatalogManifest) -> dict[str, FileIdentity]:
        identities: dict[str, FileIdentity] = {}
        for dataset, fact in manifest.datasets.items():
            if Path(fact.file).name != fact.file or not fact.file.endswith(".jsonl"):
                raise CatalogRuntimeError(f"{dataset}:manifest_file_invalid")
            path = root / fact.file
            try:
                actual, identity = cls._sha256_and_identity(path)
            except FileNotFoundError as exc:
                raise CatalogRuntimeError(f"{dataset}:missing_file") from exc
            if actual != fact.sha256:
                raise CatalogRuntimeError(f"{dataset}:checksum_mismatch")
            identities[dataset] = identity
        return identities

    @classmethod
    def _read_reconciliation(cls, path: Path, manifest: CatalogManifest) -> CatalogReconciliation:
        try:
            reconciliation = CatalogReconciliation.model_validate(
                cls._read_json(path, "catalog_reconciliation")
            )
        except ValidationError as exc:
            raise CatalogRuntimeError("catalog_reconciliation:invalid_schema") from exc
        facts = {fact.dataset: fact for fact in reconciliation.datasets}
        if set(facts) != CATALOG_DATASETS or len(reconciliation.datasets) != len(CATALOG_DATASETS):
            raise CatalogRuntimeError("catalog_reconciliation:dataset_coverage")
        if reconciliation.totals != manifest.totals:
            raise CatalogRuntimeError("catalog_reconciliation:totals_mismatch")
        for dataset, fact in manifest.datasets.items():
            result = facts[dataset]
            if (
                result.output_count != fact.output_count
                or result.source_count != fact.source_count
                or result.rejection_count != fact.rejection_count
            ):
                raise CatalogRuntimeError(f"{dataset}:reconciliation_count_mismatch")
        return reconciliation

    @classmethod
    def _sha256_and_identity(cls, path: Path) -> tuple[str, FileIdentity]:
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            before = cls._stream_identity(stream)
            for chunk in iter(lambda: stream.read(64 * 1024), b""):
                digest.update(chunk)
            after = cls._stream_identity(stream)
        if before != after:
            raise CatalogRuntimeError(f"{path.stem}:changed_during_validation")
        return digest.hexdigest(), after

    @staticmethod
    def _stream_identity(stream: BinaryIO) -> FileIdentity:
        stat = os.fstat(stream.fileno())
        return (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)

    def __getitem__(self, dataset: str) -> CatalogListAdapter:
        if dataset not in self._adapters:
            raise KeyError(dataset)
        return self._adapters[dataset]

    def __iter__(self) -> Iterator[str]:
        return iter(self._adapters)

    def __len__(self) -> int:
        return len(self._adapters)

    def page(self, dataset: str, page: int = 1, page_size: int = 50) -> CatalogPage:
        if dataset not in CATALOG_DATASETS:
            raise ValueError(f"unknown catalog dataset: {dataset}")
        fact = self._manifest.datasets[dataset]
        last_page = max(1, (fact.output_count + page_size - 1) // page_size) if page_size > 0 else 0
        if page < 1 or page_size < 1 or page_size > self.max_page_size or page > last_page:
            raise ValueError(
                f"{dataset}:invalid_pagination page={page} page_size={page_size} "
                f"last_page={last_page}"
            )
        start = (page - 1) * page_size
        end = min(start + page_size, fact.output_count)
        entries = self._read_page(dataset, start, end)
        return CatalogPage(
            dataset=dataset,
            page=page,
            page_size=page_size,
            total=fact.output_count,
            next_page=page + 1 if end < fact.output_count else None,
            entries=entries,
        )

    def _read_page(self, dataset: str, start: int, end: int) -> list[CatalogEntry]:
        with self._dataset_locks[dataset]:
            return self._read_page_locked(dataset, start, end)

    def _read_page_locked(self, dataset: str, start: int, end: int) -> list[CatalogEntry]:
        fact = self._manifest.datasets[dataset]
        model = MODELS[dataset]
        path = self.directory / fact.file
        entries: list[BaseModel] = []
        seen_ids: set[str] = set()
        seen_source_keys: set[str] = set()
        read = 0
        try:
            with path.open("rb") as stream:
                identity = self._stream_identity(stream)
                self._validate_cached_identity(dataset, path, fact.sha256, stream, identity)
                offsets = self._line_offsets[dataset]
                first = min(start, len(offsets) - 1)
                stream.seek(offsets[first])
                for index in range(first, end):
                    line = stream.readline()
                    if not line:
                        break
                    if len(offsets) == index + 1:
                        offsets.append(stream.tell())
                    if index < start:
                        continue
                    read += 1
                    try:
                        raw: Any = json.loads(line)
                    except ValueError as exc:
                        self._log_failure(dataset, "malformed_json", index + 1)
                        raise CatalogRuntimeError(
                            f"{dataset}:malformed_json at line {index + 1}"
                        ) from exc
                    try:
                        entry = model.model_validate(raw)
                    except ValidationError as exc:
                        self._log_failure(dataset, "invalid_record", index + 1)
                        raise CatalogRuntimeError(
                            f"{dataset}:invalid_record at line {index + 1}"
                        ) from exc
                    if entry.id in seen_ids:
                        self._log_failure(dataset, "duplicate_id", index + 1)
                        raise CatalogRuntimeError(f"{dataset}:duplicate_id at line {index + 1}")
                    source_key = getattr(entry, "source_key", None)
                    if source_key is not None and source_key in seen_source_keys:
                        self._log_failure(dataset, "duplicate_source_key", index + 1)
                        raise CatalogRuntimeError(
                            f"{dataset}:duplicate_source_key at line {index + 1}"
                        )
                    seen_ids.add(entry.id)
                    if source_key is not None:
                        seen_source_keys.add(source_key)
                    entries.append(entry)
                if self._stream_identity(stream) != identity:
                    self._line_offsets[dataset] = [0]
                    self._log_failure(dataset, "checksum_mismatch", None)
                    raise CatalogRuntimeError(f"{dataset}:checksum_mismatch")
        except OSError as exc:
            self._log_failure(dataset, "unreadable", None)
            raise CatalogRuntimeError(f"{dataset}:unreadable") from exc
        expected = end - start
        if read != expected:
            self._log_failure(dataset, "line_count_mismatch", None, read, expected)
            raise CatalogRuntimeError(
                f"{dataset}:line_count_mismatch expected {expected} got {read}"
            )
        return entries  # type: ignore[return-value]

    def _validate_cached_identity(
        self,
        dataset: str,
        path: Path,
        expected_sha256: str,
        stream: BinaryIO,
        identity: FileIdentity,
    ) -> None:
        if identity == self._file_identities[dataset]:
            return
        stream.seek(0)
        digest = hashlib.sha256()
        for chunk in iter(lambda: stream.read(64 * 1024), b""):
            digest.update(chunk)
        after = self._stream_identity(stream)
        if identity != after or digest.hexdigest() != expected_sha256:
            self._line_offsets[dataset] = [0]
            self._log_failure(dataset, "checksum_mismatch", None)
            raise CatalogRuntimeError(f"{dataset}:checksum_mismatch")
        self._file_identities[dataset] = after
        self._line_offsets[dataset] = [0]

    @staticmethod
    def _log_failure(
        dataset: str,
        reason: str,
        line: int | None,
        observed: int | None = None,
        expected: int | None = None,
    ) -> None:
        logger.error(
            "catalog.read_failed",
            extra={
                "dataset": dataset,
                "reason": reason,
                "line": line,
                "observed_count": observed,
                "expected_count": expected,
            },
        )


def build_catalog_runtime(directory: Path | str | None = None) -> CatalogRuntime:
    root = Path(directory) if directory is not None else Path(__file__).resolve().parent
    return CatalogRuntime.from_directory(root)
