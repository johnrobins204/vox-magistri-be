---
id: SPEC-0088
requirement: REQ-0099
adr: ADR-0068
status: draft
date: 2026-12-17
---

# Complete Open5e catalog pipeline

## 1. Requirement

[REQ-0099](../requirements/LOG.md#req-0099); proposed [ADR-0068](../adr/0068-complete-open5e-catalog-pipeline.md).

- One supported registry MUST cover armor, backgrounds, classes, conditions, creatures, feats, magicitems, rules, sections, species, spells and weapons.
- Every source document and record MUST be retained, or have one explicit technical/licensing rejection with machine-readable evidence; consultant species input is removed.
- Promoted fields retain their useful types and structure; all remaining meaningful upstream fields are retained in a lossless residual structure with source/document provenance.
- Compact per-dataset JSONL plus a catalog manifest replaces JSON-array size/count ceilings; runtime metadata is loaded at startup and records are paged on demand.
- Generated attribution, reconciliation and runtime tests MUST prove source-to-JSONL-to-service-to-API coverage and fail loudly on unexplained loss or invalid output.

## 2. Test Spec

Network-free synthetic fixtures define the contract; tests that consume local `dnd_data/` snapshots MUST skip with an explicit reason when a snapshot is absent. Each package runs its tests before implementation and names one acceptance gate. **Global blocker:** no package that depends on proposed ADR-0068 or the proposed PAT-ARCH-006/PAT-ARCH-007 semantics may edit production sources or generated catalogs until a human explicitly accepts the ADR and both pattern changes and records that acceptance in the handoff/evidence. PAT-ARCH-005 remains unchanged.

### WP-1

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| INV-01 | Compare sync registry, ingestion registry and synthetic run inventory | The exact 12-dataset set is present; missing, duplicate or unknown datasets fail with their names | `tests/ingestion/test_complete_open5e_catalog.py` |
| INV-02 | Ingest a fixture containing retained, technical-reject and licensing-reject records | Every upstream record key appears exactly once in generated records or `_rejections.json`, with nonempty category/reason/source context; unexplained loss fails | `tests/ingestion/test_complete_open5e_catalog.py` |
| PRJ-01 | Project nested, null, list and unknown upstream fields | Useful promoted fields retain value/type; every non-promoted meaningful field/value survives in residual data with source key and document key/version | `tests/ingestion/test_complete_open5e_catalog.py` |
| LIM-01 | Generate a catalog above 2,000 records and 2 MB | JSONL generation succeeds without a count/byte cutoff and manifest line/checksum/count facts match output | `tests/ingestion/test_complete_open5e_catalog.py` |
| GOV-01 | Inspect ingestion and reference ownership | No consultant path or `scripts/ingest_species.py`; no `MAX_BYTES`, `MAX_ENTRIES`, consumer allowlist or unexplained document allowlist remains in the Open5e pipeline | `tests/ingestion/test_complete_open5e_catalog.py` |
| REC-01 | Corrupt counts, keys, checksums or attribution in a fixture | Reconciliation reports the first concrete mismatch and exits nonzero; no partial success diagnostic is emitted | `tests/ingestion/test_complete_open5e_catalog.py` |

### WP-2

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| SYN-01 | Exercise sync with all 12 mocked endpoints and documents | Raw documents/records and source counts remain intact in the scratch manifest; API version routing, paging and failure atomicity remain | `tests/ingestion/test_sync_open5e.py` |
| GEN-01 | Run the offline generator over all 12 synthetic datasets | `_catalog-manifest.json`, one compact UTF-8 JSONL file per dataset, `_rejections.json` and `_reconciliation.json` are deterministic and internally consistent | `tests/ingestion/test_complete_open5e_catalog.py` |
| GEN-02 | Regenerate attribution from retained records | Every retained document occurs once with all nonempty license names; an unrepresentable OGL/other license requirement is rejected and never attributed as silently retained | `tests/ingestion/test_open5e_attribution.py` |
| GEN-03 | Remove the consultant species fixture from generation | Species output is derived only from Open5e and generation has no import, path or fallback for `docs/from_consultant` | `tests/ingestion/test_complete_open5e_catalog.py` |
| GEN-04 | Omit, duplicate or corrupt a source key/document link | Generation fails before replacing committed outputs and names dataset, record key and defect | `tests/ingestion/test_complete_open5e_catalog.py` |

### WP-3

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| RUN-01 | Build services from a valid 12-dataset manifest | Startup loads one validated inventory/index without eagerly parsing all JSONL records; all 12 dataset keys are available through the catalog reader | `tests/reference/test_catalog_runtime.py` |
| RUN-02 | Page, validate and seek a synthetic JSONL catalog | Requests return validated entries, exact page metadata and stable ordering; malformed lines, duplicate ids/keys or bad page bounds fail loudly | `tests/reference/test_catalog_runtime.py` |
| API-01 | Exercise every `/api/v1/reference/{dataset}` route | All 12 datasets return a typed paged envelope and 503/diagnostic failure rather than an empty silent catalog for missing/invalid generated data | `tests/reference/test_catalog_runtime.py` |
| API-02 | Exercise inventory and reconciliation routes/objects | Catalog inventory names 12 datasets and source/output/rejection counts; reconciliation evidence is runtime-accessible without exposing scratch filesystem paths or upstream URLs in app responses | `tests/reference/test_reference_wiring.py` |
| RUN-03 | Exercise existing species, class, weapon, rule, creature, background consumers | Existing typed list access remains available through narrow lazy adapters while service construction itself reads only manifest metadata | `tests/reference/test_reference_wiring.py` |

### WP-4

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| UI-01 | Mock paged responses for species, classes, weapons, rules, creatures and backgrounds | Shared API adapters follow all pages and return the same typed arrays consumed today; invalid page envelopes reject loudly | `frontend/src/shared/lib/api.test.ts` |
| UI-02 | Switch compendium/search domains and character wizard catalog loading | Current six consumers still populate, filter and select without loading or displaying six new datasets | `frontend/src/features/compendium-browser/Compendium.test.tsx`, `frontend/src/features/character-builder/wizard/CharacterWizard.test.tsx` |
| UI-03 | Inspect client reference contracts | Types preserve promoted fields needed by current UI and allow only documented provenance/residual additions; no consultant species assumption remains | `frontend/src/shared/lib/api.test.ts` |

## 3. Work Packages

### WP-1: Lock complete-pipeline tests and the acceptance gate
- **Code-writer:** Python Developer
- **Files:** add `tests/ingestion/test_complete_open5e_catalog.py`; update `tests/ingestion/test_sync_open5e.py`, `tests/ingestion/test_open5e_attribution.py`, `tests/ingestion/test_reference_budget.py`, `tests/reference/test_catalog_runtime.py`, `tests/reference/test_reference_wiring.py`; tests only, no production or generated files.
- **Inputs:** REQ-0099, proposed ADR-0068, the exact 12 names in `scripts/sync_open5e.py`, and existing synthetic ingestion/reference fixtures. The human acceptance gate in the Test Spec applies before this package begins.
- **Outputs:** failing, network-free structural, projection, rejection, no-limit, attribution and fail-loud reconciliation tests covering this package's Test Spec; replacement expectations remove obsolete budget/allowlist assumptions.
- **Acceptance criteria:** Write and run tests first. Register the exact 12-dataset invariant in one test constant, prove consultant removal structurally, assert complete record-key partitioning between retained/rejected outputs, require recursive residual preservation and provenance, reject 2,000/2 MB assumptions, and make corruption diagnostics actionable. Tests MUST fail only on missing REQ-0099 behavior and leave all production/generated files unchanged. Acceptance gate: human has explicitly accepted ADR-0068 and the required PAT-ARCH-006/PAT-ARCH-007 semantic changes before the package executes.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-006 (accepted baseline; proposed change), PAT-ARCH-007 (accepted baseline; proposed change), PAT-SPEC-001; none created.

### WP-2: Generate complete lossless Open5e catalogs and evidence
- **Code-writer:** Python Developer
- **Files:** `scripts/sync_open5e.py`; `scripts/ingestion/config.py`, `scripts/ingestion/core.py`, `scripts/ingestion/io.py`, `scripts/ingestion/attribution.py`, `scripts/ingestion/open5e.py`, `scripts/ingestion/armor.py`, `scripts/ingestion/backgrounds.py`, `scripts/ingestion/classes.py`, `scripts/ingestion/creatures.py`, `scripts/ingestion/feats.py`, `scripts/ingestion/magicitems.py`, `scripts/ingestion/rules_conditions.py`, `scripts/ingestion/sections.py`, `scripts/ingestion/spells.py`, `scripts/ingestion/weapons.py`; delete `scripts/ingest_species.py`; add/remove generated files as follows: add `app/reference/armor.jsonl`, `backgrounds.jsonl`, `classes.jsonl`, `conditions.jsonl`, `creatures.jsonl`, `feats.jsonl`, `magicitems.jsonl`, `rules.jsonl`, `sections.jsonl`, `species.jsonl`, `spells.jsonl`, `weapons.jsonl`, `_catalog-manifest.json`, `_rejections.json`, `_reconciliation.json`; regenerate `app/reference/ATTRIBUTION.md` and required license files; delete obsolete `app/reference/armor.json`, `backgrounds.json`, `classes.json`, `conditions.json`, `creatures.json`, `feats.json`, `magicitems.json`, `rules.json`, `sections.json`, `species.json`, `spells.json`, `weapons.json`; update `tests/ingestion/test_sync_open5e.py`, `tests/ingestion/test_complete_open5e_catalog.py`, `tests/ingestion/test_open5e_attribution.py`, `tests/ingestion/test_reference_budget.py`.
- **Inputs:** the 12 Open5e snapshot files and document snapshot described by the enhanced scratch manifest; WP-1 tests; proposed storage/provenance contract in ADR-0068. No package may use `docs/from_consultant`, current `species.json`, a “no consumer” policy or a silent default allowlist.
- **Outputs:** deterministic offline JSONL catalogs with typed promoted fields plus a lossless residual, source/document metadata on every retained record, complete rejection report, all-source attribution, compact manifest and source-to-output reconciliation report.
- **Acceptance criteria:** Run the WP-2 tests first, then implement the smallest shared registry/JSONL writer/manifest layer while retaining focused domain projection owners. Resolve every source record by stable dataset/source key; preserve all useful upstream structure after promotion, preserve every omitted record in an explicit rejection entry, and fail before replacing outputs on unresolved documents, missing license obligations, duplicate keys, invalid records or reconciliation mismatch. The 12-dataset manifest MUST include source/output/rejection counts, checksums and document/license facts. Remove stale byte/entry checks and consultant code/artifact; do not add an arbitrary replacement ceiling. Sync remains the only network owner and writes only gitignored scratch files. Satisfy WP-2 Test Spec, then run the focused ingestion suite. Acceptance gate: proposed ADR-0068 semantics and PAT-ARCH-006/PAT-ARCH-007 changes are explicitly human-accepted before any listed production/generated file is changed.
- **Patterns used/created:** PAT-ARCH-006 proposed change; PAT-ARCH-007 proposed change; PAT-ARCH-005 for read contracts; PAT-SPEC-001; none created.

### WP-3: Load and serve paged runtime catalogs
- **Code-writer:** Python Developer
- **Files:** add `app/reference/catalogs.py`; update `app/reference/__init__.py`, `app/reference/loader.py`, `app/reference/armor.py`, `app/reference/backgrounds.py`, `app/reference/classes.py`, `app/reference/conditions.py`, `app/reference/creatures.py`, `app/reference/feats.py`, `app/reference/magicitems.py`, `app/reference/rules.py`, `app/reference/sections.py`, `app/reference/species.py`, `app/reference/spells.py`, `app/reference/weapons.py`; update `app/services/build_services.py`, `app/api/v1/reference.py`, `app/schemas/v1.py`; update `tests/reference/test_catalog_runtime.py` and `tests/reference/test_reference_wiring.py`.
- **Inputs:** generated files and manifest from WP-2; all 12 names and generated entry shapes; existing FastAPI dependency/service composition and existing current-consumer model behavior; accepted ADR/pattern semantics.
- **Outputs:** a manifest-backed catalog reader that validates inventory once, resolves JSONL records/page ranges on demand, exposes lazy legacy list adapters for current Python consumers, and provides one typed paged envelope for every dataset. Inventory and reconciliation are represented as typed runtime metadata.
- **Acceptance criteria:** Run WP-3 tests first. On service build, validate manifest coverage, file presence/checksums and all 12 registration without loading every record. On access, read/validate only the requested dataset/page, preserve stable source order, reject malformed JSONL, duplicate ids/source keys and invalid pagination, and return actionable 503 details while logging counts/reasons only. Expose `GET /api/v1/reference/{dataset}` plus a typed inventory route under the same prefix; page metadata includes dataset, page, page size, total and next page. Keep current server consumers working through lazy typed adapters and do not import scripts or perform network I/O from `app/`. Satisfy WP-3 Test Spec and run focused reference tests. Acceptance gate: the human acceptance recorded for WP-1 remains explicit and the WP-2 outputs pass `_reconciliation.json` verification before runtime wiring starts.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-006 proposed change, PAT-ARCH-007 proposed change, PAT-ARCH-024; none created.

### WP-4: Adapt only current React reference consumers
- **Code-writer:** React Developer
- **Files:** `frontend/src/types.ts`, `frontend/src/shared/lib/api.ts`, `frontend/src/shared/lib/api.test.ts`, `frontend/src/features/compendium-browser/Compendium.test.tsx`, `frontend/src/features/character-builder/wizard/CharacterWizard.test.tsx`; no CSS or compendium-domain additions.
- **Inputs:** the WP-3 paged response schema and unchanged server route names for species, classes, weapons, rules, creatures and backgrounds; existing current UI TypeScript shapes; the UI still exposes only its present six domains.
- **Outputs:** small typed pagination helpers that collect all pages for the six existing browser/wizard loaders and preserve their promise contract; tests for malformed envelopes, multi-page loading and unchanged current UI behavior.
- **Acceptance criteria:** Write/update the WP-4 tests first. Update only shared API and affected types; current `getSpecies`, `getClasses`, `getWeapons`, `getRules`, `getCreatures` and `getBackgrounds` continue returning their existing arrays, with page traversal ordered and bounded by the server metadata. Do not add twelve new visual experiences, CSS, feature routes or eager consumers for the six newly available datasets. Fail on a missing/invalid next page instead of returning partial data. Satisfy WP-4 Test Spec and run the focused Vitest suite, frontend build and `quick-regression --frontend`. Acceptance gate: WP-3 API response models and all 12 routes pass the Python reference suite before frontend implementation begins.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-032; none created.

## 4. Other Details (at most ten lines)
- **Risks:** JSONL line corruption or upstream key drift can hide loss; checksums, strict validation and record-key partition reconciliation fail the build.
- **Risks:** retained licenses may require unavailable text or human review; those records must be explicit licensing rejections, never silent omissions.
- **Rollback plan:** revert each package independently in reverse order, restore the prior generated arrays/loader only as a coordinated rollback, and retain the failed reconciliation/rejection evidence for diagnosis.
- **Patterns applied/created:** PAT-ARCH-005, PAT-ARCH-024, PAT-ARCH-032 and PAT-SPEC-001 applied; accepted PAT-ARCH-006/007 have proposed ADR-0068 changes requiring explicit human sign-off; none created.
- **Non-goals:** live upstream API access from the app, SQLite storage, new compendium UI domains, rule-content expansion, CSS work, production hardening, backward-compatibility aliases or unrelated reference consumers.
