---
id: SPEC-0087
requirement: REQ-0098
adr: null
status: draft
date: 2026-12-17
---

# Ingest all snapshot background documents

## 1. Requirement

[REQ-0098](../requirements/LOG.md#req-0098); ADR: none.

- The background allowlist MUST cover every document represented in `dnd_data/backgrounds.json`.
- Generation MUST preserve the existing projection and produce 58 records in `app/reference/backgrounds.json`.
- `dnd_data/backgrounds.json` is the sole content input; `docs/from_consultant/dnd_all_background_full_list.json` MUST NOT be read or edited.
- Edit only named package files and preserve all unrelated staged, unstaged, tracked and untracked work.

## 2. Test Spec

The Python Developer writes and runs the tests before changing ingestion. The focused gate is `./venv-dnd-server/bin/pytest tests/ingestion/test_ingest_backgrounds.py`; ingestion remains offline and uses temporary output directories except when checking committed data.

### WP-1

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| BG-01 | Compare the configured background document keys with the document keys resolved from every entry in `dnd_data/backgrounds.json` | Both sets are equal, so no represented document is dropped by allowlisting | `tests/ingestion/test_ingest_backgrounds.py` |
| BG-02 | Ingest the checked-in snapshot into a temporary output and compare it with the committed background catalog | The temporary ingest returns 58, its source keys equal all 58 snapshot source keys, and the committed `app/reference/backgrounds.json` contains the same 58 normalized records | `tests/ingestion/test_ingest_backgrounds.py` |
| BG-03 | Inspect the background ingestion configuration and owner module for consultant-background provenance | Neither references or accepts `docs/from_consultant/dnd_all_background_full_list.json`, and source records come only through the supplied `dnd_data` snapshot path | `tests/ingestion/test_ingest_backgrounds.py` |

## 3. Work Packages

### WP-1: Test and generate the complete background catalog
- **Code-writer:** Python Developer
- **Files:** `tests/ingestion/test_ingest_backgrounds.py`; `scripts/ingestion/config.py`; `app/reference/backgrounds.json`; `app/reference/ATTRIBUTION.md`. Inputs only: `dnd_data/backgrounds.json`, `dnd_data/_documents.json`. Forbidden: `docs/from_consultant/dnd_all_background_full_list.json`.
- **Inputs:** The 58 snapshot entries and `_documents.json` document metadata are available; existing background projection, stable-id, budget and attribution behavior remains authoritative; all unrelated worktree state is an immutable baseline.
- **Outputs:** test-first coverage for BG-01 through BG-03, an explicit background allowlist covering every snapshot document, a deterministic 58-record canonical catalog, and attribution for every used document.
- **Acceptance criteria:** Add BG-01 through BG-03 first and run the focused gate; before production edits, it MUST fail because the present allowlist or five-record output does not satisfy the 58-record contract. Then update only `scripts/ingestion/config.py`, regenerate `app/reference/backgrounds.json` and generated `app/reference/ATTRIBUTION.md` through the existing background ingestion command, and rerun the focused gate. The resulting source-key set MUST equal the snapshot's 58 source keys, every snapshot document MUST be represented, existing normalized fields and stable ids MUST remain valid, and budget/regeneration coverage MUST pass. The named acceptance gate is the passing focused suite plus `tests/ingestion/test_reference_budget.py` regeneration checks and `scripts/quick-regression.sh`. Before editing, record worktree state; do not reset, restore, stash, overwrite or stage unrelated work. Do not edit, use as an input, or add references to the forbidden consultant JSON, and verify its diff is empty.
- **Patterns used/created:** PAT-ARCH-006 (accepted); PAT-ARCH-007 (accepted); none created.

## 4. Other Details (at most ten lines)
- **Risks:** expanding the allowlist introduces third-party attribution and stable-id collisions; the source-key, normalization and budget gates detect these.
- **Rollback plan:** revert only the named config, test and generated-file edits from this spec; leave unrelated work and the consultant JSON untouched.
- **Patterns applied/created:** PAT-ARCH-006 and PAT-ARCH-007 (accepted); no pattern changes or new patterns.
- **Non-goals:** changing the snapshot, consultant data, projection schema, runtime loading/API behavior, sync behavior or any other dataset.
