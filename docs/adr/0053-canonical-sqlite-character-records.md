---
id: ADR-0053
status: proposed
date: 2026-12-12
requirement: REQ-0077
supersedes: ADR-0008
superseded_by: null
---

# Canonical SQLite character records with explicit portable-document projections

## Context

REQ-0077 ([LOG](../requirements/LOG.md)) makes characters independently persistent and
visible through backend read/list workflows. It does not request frontend UI work.

Verified state:

- `_MIGRATIONS` in `app/repos/db.py` adds only `sessions.character TEXT`; there is no
  `characters` table.
- `app/repos/sessions.py` serializes the `Character` model into that column during session
  creation and reads only through `get_character(session_id)`.
- `SessionStore` and the mutation/turn paths call that session-scoped method; mutation
  updates currently write `sessions.character`.
- `app/api/v1/session.py` creates characters indirectly with a session and has no character
  list/read route. PAT-ARCH-005 requires named collection envelopes and response models.
- `app/models/character/character.py` owns the backend model and already provides explicit
  portable-document conversion. `frontend/src/lib/characterDocument.ts` separately models
  the browser exchange document; neither is a backend persistence repository.

This changes the accepted storage decision in ADR-0008, exceeds an additive single-column
edit because existing JSON needs a one-time data migration, and offers several viable table
shapes. It therefore requires an ADR.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 3 | The project is solo and part-time. |
| Reversibility | 3 | Changing persisted identity and relationship shape is harder to undo than route code. |
| Maintainability for one person | 3 | Existing character reads are spread across prompt, mutation and turn workflows. |
| Reuse of patterns/dependencies | 2 | `sqlite3`, Protocols, migrations and FastAPI response models already exist. |
| Fun / learning value | 2 | A clear character domain record is useful without speculative infrastructure. |
| Performance / scalability | 1 | Household-scale SQLite; LLM latency dominates, per `docs/constraints.md`. |
| Security beyond sane defaults | 1 | No production or multi-tenant hardening is in scope. |
| Requirement fit / persistence integrity | 3 | Every record must survive independently and be listable. |
| Portable-boundary clarity | 2 | Browser document format must remain an explicit projection, not storage ownership. |

## Considered Options

1. **Canonical backend row:** add `characters(id, data, created_at, updated_at)` storing the
   validated `Character.model_dump(mode="json")`, plus a `session_characters` link table.
   Backfill non-null `sessions.character` values once; all reads/writes then use the row.
2. **Portable-document row:** add `characters` but store the camelCase
   `vox-character` document envelope directly from the frontend contract.
3. **Normalized character schema:** map the full nested `Character` model into many scalar
   columns and child tables.
4. **Status quo plus discovery:** keep `sessions.character` as storage and implement list/read
   by scanning sessions.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong). Weight: High 3, Medium 2, Low 1.

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Performance | Security | Requirement fit | Boundary clarity | Weighted total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Canonical row + link | 4 — two tables and one small repo | 4 — old column can remain untouched during cutover | 4 — all access funnels through one repo/model | 5 — PAT-ARCH-001/002/008 and current `Character` | 3 — focused domain persistence | 4 — indexed PK reads; JSON body is bounded by model fields | 3 — same local-token routes and validation | 5 — records are independently addressable/listable | 5 — portable methods stay at the boundary | **84** |
| 2. Portable-document row | 4 — one JSON row still | 3 — storage is coupled to a versioned external envelope | 3 — backend runtime fields require repeated projection | 3 — uses SQLite JSON but duplicates frontend ownership | 3 — useful format work | 3 — parse/projection on every backend access | 3 — same API validation | 4 — dedicated records exist | 2 — browser exchange becomes persistence format | **64** |
| 3. Fully normalized schema | 2 — many nested maps and joins in `app/models/character/` | 2 — each domain field shape becomes migration work | 2 — broad mapper surface for a changing model | 2 — existing model and JSON pattern are bypassed | 4 — strong relational modelling exercise | 4 — field queries are possible, though none are required | 3 — no additional boundary | 5 — characters are first-class | 4 — document projection remains explicit | **60** |
| 4. Scan session JSON | 5 — only adds repository selectors/routes | 5 — no schema change | 4 — few changes now, but character access remains session-coupled | 4 — reuses existing route/store | 2 — little new domain clarity | 2 — listing requires scanning every session | 3 — same current boundary | 1 — directly violates canonical-table MUST | 1 — no independent backend identity | **64** |

## Decision Outcome

Choose **Option 1, canonical backend row plus session link**, with a weighted score of
**84/100**. The trade is that listing/editing uses a JSON document body rather than
relational queries over individual character fields; this matches the existing
validated `Character` model and PAT-ARCH-002's JSON-TEXT practice without speculative
normalization.

Implementation shape:

- Add `characters(id TEXT PRIMARY KEY, data TEXT NOT NULL, created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL)`.
- Add `session_characters(session_id TEXT PRIMARY KEY, character_id TEXT NOT NULL)` with
  SQLite foreign keys. A character is canonical; a session holds a link, not the JSON
  body.
- Add a narrowly scoped, versioned one-time backfill in `SqliteDatabase` for every
  non-null legacy `sessions.character`. This is the explicit non-additive migration
  exception required by PAT-ARCH-008; after it, runtime readers and writers do not
  inspect `sessions.character`.
- Keep the legacy column unused rather than perform a destructive drop on this hobby
  project's existing database.
- Extend the composed SQLite repository/`SessionStore` boundary with explicit character
  get/list operations. Session creation validates and persists a character row atomically
  with its link; character mutations update that row. Reusing the same stable character
  id targets the same canonical row.
- Add `GET /api/v1/characters/{character_id}` and `GET /api/v1/characters` with typed
  responses and `{"characters": [...]}` for the collection, following PAT-ARCH-005.
- `Character.to_portable_document` / `from_portable_document` and the frontend
  `CharacterDocumentV1` conversion functions remain transport/import-export projections.
  Database rows store the canonical backend shape, not the portable envelope. No
  frontend UI is included.

## Consequences

- **Positive:** characters have durable independent identity and deterministic list/read
  visibility; existing prompt, turn and mutation consumers keep using Protocol methods.
- **Positive:** no runtime dependency is added; existing Pydantic validation and portable
  conversion remain the boundary contracts.
- **Negative:** character JSON remains opaque to SQL queries. Relational subqueries are
  deferred until a named query requirement exists.
- **Trade:** stable character ids identify canonical records, so two sessions linked to
  the same id observe the same persisted character state.
- **Follow-up:** after human acceptance, ADR-0008's storage outcome and its
  `superseded_by` metadata must be updated for ADR-0053.

## Pattern Impact

- **Uses unchanged:** PAT-ARCH-001, PAT-ARCH-002, PAT-ARCH-005 and PAT-ARCH-008.
- **Boundary guidance only:** PAT-ARCH-026 (proposed) is consistent with canonical
  `Character` ownership and explicit portable projections, but is not changed.
- **No new or modified pattern is required.** The legacy data backfill is an ADR-approved
  one-time exception to PAT-ARCH-008's additive-only mechanism, not a new general pattern.
