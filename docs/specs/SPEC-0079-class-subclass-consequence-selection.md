---
id: SPEC-0079
requirement: REQ-0088
adr: ADR-0060
status: draft
date: 2026-12-13
---

# Class and subclass consequence selection

## 1. Requirement

[REQ-0088](../requirements/LOG.md#req-0088); proposed [ADR-0060](../adr/0060-class-subclass-reference-selection.md).

- ADR-0060 and its narrow exception to accepted PAT-ARCH-006 require explicit human acceptance before implementation; neither is accepted by this spec.
- Publication and completion additionally require a source, coverage, facts and rights audit; unresolved items block the catalog rather than justify invented facts.
- Each track retains its raw IDs and all other character fields; mismatch resolution is explicit, never automatic.
- This addresses only part of [REQ-0087's pending class dependency](SPEC-0078-guided-full-character-wizard.md#4-other-details); do not close that dependency or REQ-0087.

## 2. Test Spec

Write executable tests before implementation and observe failure; run relevant Python tests and frontend Vitest/build after each applicable package. Use synthetic, openly authored fixture facts, not unverified source prose. WP-1's audit may start before approval; no implementation of the proposed exception or feature begins before explicit human acceptance of ADR-0060 and the PAT-ARCH-006 exception. No package may declare the requirement complete with audit or approval blockers outstanding.

### WP-1

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| CLASS-AUDIT-01 | Compare local snapshot and authoritative 2024 SRD for every parent and subclass | Dated census identifies source keys, names, parent mappings, missing/extra records and verified facts; no 2014/third-party substitution | `docs/evaluations/class-reference-audit.md` |
| CLASS-AUDIT-02 | Verify source chain and rights for each proposed field and attribution | Report cites actual source/version/location, license terms, field provenance, required notices and reviewer evidence; unknown rights or discrepancies are named blockers, never assumed permissions | `docs/evaluations/class-reference-audit.md` |
| CLASS-AUDIT-03 | Apply the minimum usable-fact and completeness gates to the census | Each expected class has a verified hit-die fact and level-labelled feature; each expected subclass has a verified level-labelled feature. List exact failing IDs/facts, or explain why an authoritative expected-ID census cannot yet be made; status remains blocked if any gate is unknown | `docs/evaluations/class-reference-audit.md` |

### WP-2

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| CLASS-INGEST-01 | Deterministic ingest of synthetic mixed-edition/source records | Only allowlisted 2024 entries project to stable unique repo slugs, retained source keys, verified facts and linked parents; no raw prose or runtime network access | `tests/test_ingest_classes.py` |
| CLASS-INGEST-02 | Missing parent, duplicate ID/key, invalid level, factless entry, non-2024 entry, incomplete census or unapproved rights | Publication/CI validation fails with actionable IDs and reasons; nothing silently fills gaps or ships as complete | `tests/test_ingest_classes.py` |
| CLASS-INGEST-03 | Committed catalog, audit and attribution | Dataset is reproducible, matches the audited complete census and evidence for each projected field; required notices are present and size/count budgets pass | `tests/test_ingest_classes.py`, `tests/test_reference_budget.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| CLASS-READ-01 | Valid catalog model, service wiring and GET `/api/v1/reference/classes` | A typed `classes` collection contains the documented IDs, facts, provenance and parent links; no write endpoint is introduced | `tests/test_reference_classes_route.py`, `tests/test_reference_wiring.py` |
| CLASS-READ-02 | Missing, unreadable, invalid and duplicate data and invalid parent links | Runtime loading is fail-soft with diagnostic logging; no orphan is exposed; strict CI validates the complete committed catalog and fails on any bad entry or relationship | `tests/test_reference_classes_loader.py` |
| CLASS-READ-03 | Unavailable reference service, empty dataset and OpenAPI | Unavailable service returns 503 `detail`; a loaded empty catalog returns 200 with `classes: []`; schema snapshot matches the typed GET contract | `tests/test_reference_classes_route.py`, `tests/test_openapi_snapshot.py`, `docs/api/openapi.json` |

### WP-4

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| CLASS-CLIENT-01 | Typed GET success, empty, HTTP failure and malformed response | Client returns a validated collection or rejects; never treats a malformed payload as a trustworthy empty/success result | `frontend/src/lib/api.test.ts` |
| CLASS-CLIENT-02 | Adapt class and subclass records with synthetic facts | Tiles have catalog IDs, names, source/edition and only returned facts; feature levels are labelled display-only; records with no usable facts are not selectable | `frontend/src/components/character/wizard/catalogAdapters.test.ts` |

### WP-5

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| CLASS-SELECT-01 | Two tracks, keyboard/activation, selected semantics and parent filtering | Per-track class and subclass choices show truthful facts, accessible names and pressed state; only the chosen track's matching slug changes, and only its parent's subclasses are offered | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |
| CLASS-SELECT-02 | Change parent with existing subclass, unknown raw IDs and explicit clear | Existing subclass remains visible with mismatch notice until explicitly replaced or cleared; raw fields remain editable and no unrelated field changes | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |
| CLASS-SELECT-03 | Loading, empty catalog, no parent, no matching subclasses, unavailable service, HTTP/malformed failure and retry | Distinct accessible states are truthful; retry works for errors; raw editing and values survive all states and stale requests cannot overwrite newer parent choices | `frontend/src/components/character/wizard/ConsequenceSelector.test.tsx`, `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |
| CLASS-SAVE-01 | Multiple non-default tracks and unrelated nested values through selection, navigation, save and reopen | One complete canonical record round-trips exactly except the expressly selected IDs; no HP, proficiency, feature, level, hit-die or other consequence mutation, automatic grants, or character write request occurs on selection | `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/CharacterCreator.test.tsx` |

## 3. Work Packages

### WP-1: Audit provenance, coverage and rights

- **Code-writer:** Python Developer.
- **Files:** `docs/evaluations/class-reference-audit.md` (new; evidence report only).
- **Inputs:** [ADR-0060](../adr/0060-class-subclass-reference-selection.md); local `dnd_data/_manifest.json`, `_documents.json`, `classes.json` and `app/reference/ATTRIBUTION.md`; independently inspect the authoritative 2024 SRD and license at the cited official source. Scratch data is gitignored and must not be committed.
- **Outputs:** Dated, reviewable audit with exact source URLs/version and access dates, evidence of authority and license, a census keyed by source record and parent, field-level mapping to source locations and rights, necessary notices, proposed stable slug mapping and specific missing facts/records/rights.
- **Acceptance criteria:** Pass CLASS-AUDIT-01–03 by review. Audit all expected 2024 SRD classes/subclasses, including absent and orphaned records, source keys, mappings and facts; compare to the authoritative source, not merely Open5e metadata. For publication require a class hit-die fact plus at least one named feature with level, and at least one named subclass feature with level, each accurate and licensed for display; these are reference facts, not grants. Verify CC BY 4.0 applicability and every attribution condition and any upstream transformations or independent third-party rights. Do not copy unlicensed source prose into the report. Record each unresolved issue concretely and keep publication blocked; inability to access official material is itself a blocker. An audit reporting blockers is a valid audit deliverable, not feature acceptance. Human approval cannot be inferred from this report.
- **Patterns used/created:** PAT-ARCH-006, PAT-ARCH-007, PAT-ARCH-030; none created.

### WP-2: Curate and validate the class dataset

- **Code-writer:** Python Developer.
- **Files:** `scripts/ingest_open5e.py`, `app/reference/classes.json` (new), `app/reference/ATTRIBUTION.md`, `tests/test_ingest_classes.py` (new), `tests/test_reference_budget.py`.
- **Inputs:** Human acceptance of [ADR-0060](../adr/0060-class-subclass-reference-selection.md) and its PAT-ARCH-006 exception; a completed, unblocked `docs/evaluations/class-reference-audit.md` establishing rights, census, source mappings and notices. If absent, stop; do not generate or publish a catalog. Input snapshot is local `dnd_data/classes.json` and `_documents.json`; no runtime network.
- **Outputs:** Deterministically generated, git-canonical 2024-only catalog and required attribution. Each entry has `id`, `name`, `edition` (`5.5e`), `source`, `publisher`, `third_party` (false), `source_key`, nullable `parent_id`, and nonempty `facts`; each fact has `kind` (`hit_die` or `feature`), `value` (verified die notation or feature name), and nullable `level` (required integer 1–20 for features). `parent_id: null` denotes a class; a subclass points to its class's repo-owned ID. IDs are stable unique lowercase hyphenated slugs, with no silent collisions.
- **Acceptance criteria:** Pass CLASS-INGEST-01–03. Allowlist `srd-2024` only, compare actual census and links to the audit, require the audit's rights for each projected field and all notices, and reject missing/invalid facts, dangling parents, duplicates, wrong edition and unverified content. Every parent has a hit die and a level-labelled feature; every subclass has a level-labelled feature. Use only audited facts; no descriptions or copied unverified prose. Keep within PAT-ARCH-007's 2 MB/2,000-entry budget; fail with concrete diagnostics instead of substituting another source or publishing partial coverage. Facts are display-only and do not alter character records. Do not change any character write path.
- **Patterns used/created:** PAT-ARCH-006, PAT-ARCH-007; none created.

### WP-3: Serve the read-only catalog

- **Code-writer:** Python Developer.
- **Files:** `app/reference/classes.py` (new), `app/reference/loader.py`, `app/services/build_services.py`, `app/api/v1/reference.py`, `app/schemas/v1.py`, `docs/api/openapi.json`, `tests/test_reference_classes_loader.py` (new), `tests/test_reference_classes_route.py` (new), `tests/test_reference_wiring.py`, `tests/test_openapi_snapshot.py`.
- **Inputs:** Human acceptance of [ADR-0060](../adr/0060-class-subclass-reference-selection.md) and the PAT-ARCH-006 exception; an audited `app/reference/classes.json` with entries `{id,name,edition,source,publisher,third_party,source_key,parent_id,facts}`, where facts are `{kind,value,level}`, as in `docs/evaluations/class-reference-audit.md`. An unblocked complete audit and required notices are prerequisites; otherwise stop.
- **Outputs:** Typed Pydantic catalog and a single GET `/api/v1/reference/classes` returning `{"classes": [...]}`, wired into the existing startup reference service, plus checked-in OpenAPI.
- **Acceptance criteria:** Pass CLASS-READ-01–03. Load once and fail softly with diagnostics, never expose an orphaned subclass after validation; CI fails hard for malformed/duplicate entries, invalid links, wrong edition or missing mandatory facts. A missing/unreadable/invalid dataset loads to an empty collection, while an unavailable reference service yields 503. Retain the existing route envelope/error conventions and no runtime network dependency. Do not add writes, character validation, rules processing or a character mutation endpoint.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-006 (approved narrow exception only), PAT-ARCH-007; none created.

### WP-4: Add typed class reference client and tile adapter

- **Code-writer:** React Developer.
- **Files:** `frontend/src/types.ts`, `frontend/src/lib/api.ts`, `frontend/src/lib/api.test.ts`, `frontend/src/components/character/wizard/catalogAdapters.ts`, `frontend/src/components/character/wizard/catalogAdapters.test.ts`.
- **Inputs:** Human acceptance of [ADR-0060](../adr/0060-class-subclass-reference-selection.md) and the PAT-ARCH-006 exception; unblocked source audit and GET `/api/v1/reference/classes` returning `{"classes": [...]}`. Each entry has `id`, `name`, `edition: "5.5e"`, `source`, `publisher`, `third_party: false`, `source_key`, `parent_id: string | null`, and `facts: {kind: "hit_die" | "feature", value: string, level: number | null}[]`; feature levels are integers 1–20.
- **Outputs:** Validated typed GET client and pure adapters into the existing `ConsequenceTileOption` shape, preserving parent association for filtering.
- **Acceptance criteria:** Pass CLASS-CLIENT-01–02. Reject malformed envelopes, IDs, provenance, fact types/levels or parent associations rather than inventing facts; return empty for a valid empty collection and propagate HTTP errors. Render only source-returned facts and provenance; a feature's name and level describe reference information, not something granted. No hardcoded rules prose, character edits, new dependency or backend changes.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-030; none created.

### WP-5: Connect per-track selectors to the canonical wizard

- **Code-writer:** React Developer.
- **Files:** `frontend/src/components/character/wizard/steps/ProgressionStep.tsx`, `frontend/src/components/character/wizard/ConsequenceSelector.tsx`, `frontend/src/components/character/wizard/ConsequenceSelector.test.tsx`, `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/CharacterCreator.test.tsx`.
- **Inputs:** Human acceptance of [ADR-0060](../adr/0060-class-subclass-reference-selection.md) and the PAT-ARCH-006 exception; unblocked audit and a validated class GET/adapter. The existing wizard owns one cloned `Character` draft and path patch callback; `progression.classes[]` contains `class_slug`, `subclass_slug`, `level`, `hit_die_sides`, `hit_dice_used` and timestamps. The existing selector/tile and `consequence-tiles.css` provide semantics and styling.
- **Outputs:** Class and parent-filtered subclass selectors inside each track, retaining both raw slug editors and the canonical controller/save path.
- **Acceptance criteria:** Pass CLASS-SELECT-01–03 and CLASS-SAVE-01. Selecting a class patches only that index's `class_slug`; selecting or explicitly clearing a subclass patches only that index's `subclass_slug`. A changed parent never clears an old subclass: show the raw value and an accessible mismatch notice, with explicit replacement/clear. Unknown IDs remain visible and editable. Distinguish loading, valid empty, no selected parent, no matching subclasses, unavailable and retryable failure without inventing options or silently overwriting values; reject stale responses. Preserve every track and all unrelated fields through navigation and complete save/reopen; selection must not write characters, calculate mechanics or grant features. Use existing button/pressed/focus styles; no CSS package is needed unless visual verification reveals a separate styling defect, which blocks completion until separately specified.
- **Patterns used/created:** PAT-ARCH-030; none created.

## 4. Other Details

- **Risks/evidence:** `dnd_data/_manifest.json` identifies 151 mixed-source Open5e class records fetched 2026-11-01; the snapshot is scratch, not a verified catalog. `app/reference/ATTRIBUTION.md` identifies WotC's 2024 rules as CC BY 4.0; this is metadata, not field-level rights verification.
- **Blockers:** No independently verified official-source census, complete parent mapping, fact accuracy/coverage, field-level rights or attribution compliance is evidenced here; exact affected IDs remain unknown until WP-1. ADR-0060 and the PAT-ARCH-006 exception also await explicit human acceptance.
- **Rollback plan:** Revert catalog, read endpoint and selectors together; retain raw editors and canonical stored slugs, with no data migration or character rewrites.
- **Patterns applied/created:** PAT-ARCH-005/006/007 accepted; PAT-ARCH-030 accepted in its file despite stale INDEX status; no new patterns. PAT-SPEC-001 is cleanup-specific and PAT-CODE-001 applies only to Python logging.
- **Non-goals:** Mechanics engine, grants, calculations, character mutation as a selection consequence, new runtime dependencies, backlog edits, or completing REQ-0087's broader class/level-feature/hit-dice dependency.
