---
id: ADR-0068
status: accepted
date: 2026-12-17
requirement: REQ-0099
supersedes: null
superseded_by: null
---

# Complete, lossless Open5e catalogs use compact JSONL and manifest-driven access

## Context
REQ-0099 requires coverage of every supported Open5e dataset and upstream record,
whereas the current pipeline has 12 sync endpoints (`scripts/sync_open5e.py`) but
ingests only configured consumers, allowlists selected documents, projects narrow
fields, and applies 2 MB/2,000-entry JSON limits (`scripts/ingestion/config.py`).
`species.json` is still produced from `scripts/ingest_species.py`; runtime wiring
loads only six keys (`app/services/build_services.py`) and exposes six GET routes
(`app/api/v1/reference.py`). PAT-ARCH-006 and PAT-ARCH-007 accepted the earlier
consumer-only, allowlisted, size-capped JSON policy and therefore cannot govern
this requirement unchanged.

## Decision Drivers

| Dimension | Weight | Why |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | One part-time developer; retain the existing offline build-time boundary where possible. |
| Reversibility | 3 | The inventory, schemas and access contract will change as Open5e evolves. |
| Maintainability | 3 | Generated text must be reviewable and diagnostic failures actionable. |
| Existing patterns/dependencies | 2 | Stdlib JSON/Pydantic/FastAPI already cover ingestion, loading and serving. |
| Fun / learning | 2 | Constraints make learning legitimate, but not at the cost of completion. |
| Performance/scalability | 1 | The local manifest counts 8,630 dataset records; full in-memory JSON is avoidable, not a production-scale target. |
| Security hardening | 1 | Keep normal validation; no new service or production boundary is requested. |
| Complete inventory and runtime coverage | 3 | A retained source dataset/document/record MUST be traceable to an accessible runtime output. |
| Structure preservation | 3 | Useful nested fields and unknown-but-present upstream fields MUST NOT silently disappear. |
| Small storage/access shape | 3 | Current arbitrary limits conflict with complete retention, while full-list loading is the wrong access primitive. |

## Considered Options

1. **Compact JSONL catalogs with manifests and paged access.** One generated UTF-8
   JSONL file per supported dataset; one retained object per line; a manifest reports
   dataset, document, source count, output count, rejection and checksum facts.
2. **Full pretty JSON arrays, retaining the full-list loader and API.** Remove the
   budgets but otherwise extend the current PAT-ARCH-006/PAT-ARCH-007 shape.
3. **One generated read-only SQLite catalog.** Store each retained record as JSON
   plus indexed lookup columns, with paged API access.
4. **Status quo.** Keep consultant species, allowlists, consumer gating and the
   2 MB/2,000 limits.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong), multiplied by the weights above; maximum 120.

| Option | Simp (3) | Rev (3) | Maint (3) | Reuse (2) | Fun (2) | Perf (1) | Sec (1) | Coverage (3) | Preserve (3) | Shape (3) | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 JSONL + manifests | 5: extends offline generation and FastAPI rather than adding a store | 5: text catalogs and a manifest can be regenerated or resharded independently | 5: line-oriented outputs and explicit diagnostics are text-reviewable | 5: keeps Pydantic, stdlib and `app.reference` wiring | 3: introduces compact streaming but no new stack | 4: startup need only inventory/index metadata; APIs can page | 4: validates boundary objects like current loaders | 5: all 12 endpoints can be enumerated independently | 5: each source object can retain promoted and residual fields | 5: one copy per record, no 2 MB/2,000 cutoff, no database file | **114** |
| 2 Full JSON arrays | 4: nearest to current files and models | 3: future size changes force large whole-file rewrites | 2: current `creatures.json` and other full arrays become unreviewable multi-MB diffs | 5: directly reuses `load_entries` | 2: little novel implementation | 1: current `json.loads` and full-list responses load whole datasets | 4: unchanged trusted local-file boundary | 5: no arbitrary count cutoff if removed | 5: all fields can remain in each array object | 1: does not solve the full-list access shape | **79** |
| 3 SQLite catalog | 2: adds generated schema, builder, connection ownership and query APIs | 4: derived and replaceable, but migrations and schema become durable code | 3: compact runtime file but binary catalog diffs hide content | 4: PAT-ARCH-002 and stdlib sqlite3 already exist | 4: indexed catalog design is learnable | 5: paged indexed access is natural | 4: unchanged local trusted catalog; no new external service | 5: every retained record can be counted by dataset | 4: JSON payload preserves records but columns can drift from it | 4: compact random access, but adds a second persistent format | **91** |
| 4 Status quo | 5: no edit | 5: no new decision | 1: tests encode obsolete limits and six of twelve datasets lack runtime wiring | 3: continues current patterns where present | 1: adds no learning beyond known limitations | 3: small allowlisted files load cheaply but coverage is incomplete | 4: no new trust boundary | 1: consultant species and allowlisting violate complete coverage | 1: current projections discard residual fields | 1: explicitly relies on the rejected limits | **57** |

## Decision Outcome
Choose option 1. It is the only text-reviewable option that removes the JSON size
and entry ceilings without moving all records into runtime memory or introducing
a second persistence system. It wins 114/120. The trade-off is a small
catalog-manifest/JSONL loader and paged response contract instead of
the current eager list contract.

### Required resolution

- **Consultant removal:** `scripts/ingest_species.py` and the consultant-backed
  species artifact are retired. Open5e becomes the only species source; no
  `docs/from_consultant` file is a runtime or generation input.
- **Inventory and rejection:** sync starts from one supported-dataset registry.
  Generated inventory contains every endpoint, all upstream document metadata and
  per-dataset source/output counts. Every omitted document or record receives one
  explicit technical or licensing rejection reason in a committed rejection
  report; unexplained loss and “no consumer” omission fail the build.
- **Field preservation:** promote stable, useful fields into typed catalog shapes.
  Preserve remaining upstream keys and nested values in a lossless residual
  structure with stable provenance (`source_key`, document key/version). Models
  cannot use silent extra-field discarding for generated catalogs.
- **Storage/access:** replace 2 MB/2,000-entry tests with compact one-object-per-line
  JSONL plus a catalog manifest. Runtime loads inventory/index metadata once and
  reads or validates only the dataset/page required. No arbitrary record or file
  ceiling substitutes for completeness.
- **Runtime/API:** generation, service assembly, `GET` routing and page metadata
  cover all 12 datasets. Existing frontend datasets retain their result shape
  only where adapters require it; new datasets may use the paged catalog endpoint.
- **Frontend:** change only current consumers whose response, species provenance or
  type shape changes. Do not add twelve new UI experiences in this requirement.
- **Attribution:** regenerate attribution from every retained document, including
  each license required by its metadata; no retained document may be missing.
- **Reconciliation/fail-loud:** tests compare upstream manifest counts and keys to
  generated catalog counts and keys, then exercise every runtime service key and
  API path. Missing files, unknown datasets, unexplained count/key loss, orphaned
  attribution, invalid records and unavailable runtime catalogs fail loudly.

## Consequences

- Positive: complete text-reviewable coverage, no arbitrary cutoff, low-memory
  paging, and one evidence chain from source through output to runtime.
- Negative: existing eager helpers/models and full-list frontend adapters need a
  narrow migration; generated text can still be larger than today's projections.
- Risk accepted: raw Open5e snapshots remain gitignored build inputs, while
  generated catalogs, inventory, rejection report and attribution are committed.
- Acceptance record (2026-12-17): the human explicitly accepted ADR-0068 for
  REQ-0099, including the proposed semantic changes to PAT-ARCH-006 and
  PAT-ARCH-007, with no notes.

## Pattern Impact

- **PAT-ARCH-006 accepted — human sign-off required:** remove the “under 2 MB and
  2,000 entries” scope; allow compact JSONL and paged access while retaining
  read-only, offline, generated reference data.
- **PAT-ARCH-007 accepted — human sign-off required:** replace consumer-only
  allowlisting, consultant-overlay precedence and narrow projection with a
  complete inventory, explicit rejection, lossless residual fields and all-dataset
  runtime registration.
- Do not edit either accepted pattern before explicit human acceptance. PAT-ARCH-005
  still governs explicit response models/envelopes; the spec will define one
  paged-envelope projection where needed.
