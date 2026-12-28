---
id: SPEC-0093
requirement: REQ-0104
adr: ADR-0073
status: draft
date: 2026-12-18
---

# Deterministic creature-narrative publication

## 1. Requirement

[REQ-0104](../requirements/LOG.md#req-0104). Proposed
[ADR-0073](../adr/0073-deterministic-creature-narrative-publication.md) selects
an exact, no-write check plus an explicit rebuild in the existing builder.

- **Acceptance gate G0 — BLOCKING:** human acceptance of ADR-0073 MUST be
  recorded before any implementation package is handed to a writer.
- Raw `outputs/` coverage and published `app/reference/` coverage are separate
  facts; both counts and mismatch causes MUST be reported.
- The deterministic renderer is the publication authority. Check mode compares
  expected and checked-in bytes without writing; rebuild atomically replaces
  the index/JSONL pair.
- Every valid, uniquely catalog-mapped source publishes as `clean` or
  `needs_review`. Only absent, malformed, name-mismatched or ambiguous candidates
  remain unavailable, and one invalid candidate MUST NOT suppress valid rows.
- The frontend uses the selected entry's canonical `entry.id`; raw file
  presence is never a visibility signal. The existing narrative endpoint remains
  the sole runtime authority.

## 2. Test Spec

Every package is test-first. Do not hand a package to a writer until G0 is
explicitly accepted and evidenced. Add the named tests first, run them to observe
the expected red failure, implement only that package, then run its focused gate
before broader regression checks. Python gates run with the repository venv;
frontend focused gates run from `frontend/`.

### WP-1

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| NAR-PUB-01 | A mixed fixture produces separate raw, catalog-mapped, clean, `needs_review`, unavailable and invalid counts; mismatches name raw keys/catalog IDs and check mode is no-write | `tests/ingestion/test_creature_narratives.py` |
| NAR-PUB-02 | Exact checked artifacts pass; a changed index or JSONL fails check with artifact-specific mismatch evidence while preserving both files and exit status is non-zero at the CLI boundary | same |
| NAR-PUB-03 | A malformed source is isolated: valid mapped sources still publish, the malformed raw key is unavailable/invalid in the report, and unrelated source work survives rebuild | same |
| NAR-PUB-04 | Rebuild is byte-stable and atomically publishes the pair; valid `clean` and `needs_review` mappings remain distinct from genuinely unavailable mappings | same |
| NAR-PUB-05 | Clean and `needs_review` rows from the rendered pair remain readable through the existing runtime service/API contract; invalid or missing rows are unavailable rather than inferred from raw files | `tests/reference/test_creature_narrative_service.py` |

### WP-2

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| NAR-GATE-01 | Repository `--check` reconciles current raw outputs, canonical creatures and checked narrative artifacts without writing; output visibly reports both coverage layers and any mismatches | `tests/ingestion/test_creature_narratives.py` |
| NAR-GATE-02 | A checked-in stale artifact is rejected by the CI/check entrypoint before API visibility can be trusted | same |
| NAR-GATE-03 | After the explicit rebuild, checked index counts and JSONL checksums agree with the runtime reader, while all remaining unavailable rows have a reported genuine cause | `tests/reference/test_creature_narrative_service.py` |

### WP-3

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| NAR-UI-01 | Creature narrative tab selection calls the endpoint with the currently selected canonical entry ID, including after an edition change | `frontend/src/features/compendium-browser/Compendium.test.tsx` |
| NAR-UI-02 | The tab state remains stable across an edition switch, the selected-ID response is validated at the API boundary, and no component inspects raw generation files | same and `frontend/src/features/compendium-browser/CreatureNarrativePane.test.tsx` |
| NAR-UI-03 | A missing or `needs_review` endpoint result remains an API-observed state, not a conclusion derived from output-file presence | `frontend/src/features/compendium-browser/CreatureNarrativePane.test.tsx` |

## 3. Work Packages

### WP-1: Add exact two-layer reconciliation to the builder

- **Code-writer:** Python Developer
- **Files:** `scripts/build_creature_narratives.py`;
  `tests/ingestion/test_creature_narratives.py`;
  `tests/reference/test_creature_narrative_service.py`; verify only
  `app/reference/creature_narratives.py` and `app/api/v1/reference.py`.
- **Inputs:** G0 is explicitly accepted and evidence identifies ADR-0073 as
  accepted. The current builder validates Pydantic models, renders deterministic
  bytes, and atomically replaces the two narrative artifacts. The existing
  runtime service/index, endpoint and test fixtures define API visibility.
- **Outputs:** One deterministic reconciliation/report model; separate raw and
  runtime coverage counts; raw-key/catalog-ID mismatch evidence; a CLI `--check`
  no-write path and explicit rebuild path; malformed-source isolation; focused
  builder and API-boundary regression tests.
- **Acceptance criteria:** Run NAR-PUB-01..05 first and retain the red failure.
  The named acceptance gate is the focused ingestion and reference test command
  for those files. Rendering MUST process valid candidates independently of
  malformed ones, report raw files (valid/invalid/mapped/unmapped), report
  runtime `clean`/`needs_review`/`unavailable`, and identify unavailable causes.
  Check mode MUST compute the exact pair in memory, make no filesystem changes,
  print the report, and fail on either byte mismatch. Rebuild mode MUST remain
  explicit and atomically publish both artifacts. Every valid unique
  source-key/catalog match MUST be `clean` or `needs_review`; only absent,
  malformed, name-mismatched or ambiguous coverage MAY be unavailable. The
  existing service/API tests MUST prove `clean` and `needs_review` availability
  by canonical ID without any `outputs/` dependency. Pass focused tests, then
  the Python lint/format and relevant reference regressions.
- **Patterns used/created:** PAT-ARCH-006 and PAT-ARCH-007 (accepted); none
  created.

### WP-2: Gate and publish the canonical narrative pair

- **Code-writer:** Python Developer
- **Files:** `app/reference/_creature-narratives-index.json`;
  `app/reference/creature_narratives.jsonl`;
  `tests/ingestion/test_creature_narratives.py`;
  `tests/reference/test_creature_narrative_service.py`;
  `.github/workflows/ci.yml`.
- **Inputs:** G0 is explicitly accepted. WP-1's check/rebuild CLI and reconciliation
  report are implemented with green NAR-PUB tests. Repository `outputs/` and
  `app/reference/creatures.jsonl` are the declared build inputs; no raw file is a
  runtime dependency.
- **Outputs:** Regenerated canonical narrative artifacts from the explicit
  rebuild command; a repository-level stale-artifact test; CI invocation of the
  no-write reconciliation check with visible two-layer counts/mismatches.
- **Acceptance criteria:** Run NAR-GATE-01..03 first and retain the red failure.
  The named acceptance gate is the repository reconciliation test plus the
  builder `--check` command. Rebuild MUST derive only the two listed runtime
  artifacts from current catalog/source inputs; then the same check MUST pass
  without modifying them. CI MUST run that check and expose its report. After
  publication, every valid uniquely mapped candidate is indexed as `clean` or
  `needs_review`, and each unavailable item has a genuine reported cause.
  The runtime reader's checksums/counts and canonical-ID endpoint behavior MUST
  remain valid. Pass focused tests, `scripts/quick-regression.sh`, and the full
  `scripts/gate.sh`; do not hand off stale generated bytes.
- **Patterns used/created:** PAT-ARCH-006 and PAT-ARCH-007 (accepted); none
  created.

### WP-3: Request the selected creature by canonical ID

- **Code-writer:** React Developer
- **Files:** `frontend/src/features/compendium-browser/components/CompendiumDetail.tsx`;
  `frontend/src/features/compendium-browser/Compendium.test.tsx`;
  `frontend/src/features/compendium-browser/CreatureNarrativePane.test.tsx`; verify only
  `frontend/src/features/compendium-browser/components/CreatureNarrativePane.tsx`,
  `frontend/src/shared/lib/api.ts`.
- **Inputs:** G0 is explicitly accepted. The detail receives the currently
  selected canonical `entry` and its ordered `variants`; the existing API helper
  requests and validates a canonical creature ID; the pane already represents
  clean, review and unavailable API results.
- **Outputs:** Detail composition that passes `entry.id` to the narrative pane
  and bounded tests proving ID changes follow edition selection while preserving
  the active narrative tab.
- **Acceptance criteria:** Run NAR-UI-01..03 first and retain the red failure.
  The named acceptance gate is focused Vitest for `Compendium.test.tsx` and
  `CreatureNarrativePane.test.tsx`. With the narrative tab open, an edition
  change MUST retain that tab and request the newly selected entry's exact
  canonical ID. The component MUST NOT choose `variants[0]`, inspect `outputs/`,
  or infer availability from generated-file presence. `getCreatureNarrative`
  response-ID validation and clean/needs-review/unavailable rendering MUST
  remain unchanged. No backend, schema, styling or API route edit is allowed.
  Pass focused tests, full frontend tests and the frontend build.
- **Patterns used/created:** PAT-ARCH-006 and PAT-ARCH-007 (accepted); none
  created.

## 4. Other Details (at most ten lines)
- **Risks:** Checked artifacts are large and stale; malformed-row isolation must not weaken Pydantic evidence or exact-byte determinism.
- **Rollback plan:** Restore the prior index/JSONL pair together; remove only the check/gate and selected-ID delta.
- **Patterns applied/created:** PAT-ARCH-006 and PAT-ARCH-007 accepted and reused unchanged; none created.
- **Non-goals:** No runtime schema/route/service redesign, output generation-model change, frontend styling, inference work, or raw-file browser access.
- **Acceptance:** Proposed ADR-0073 blocks all dependent writers until a human explicitly accepts it; this spec does not infer or record acceptance.
