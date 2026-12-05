---
id: SPEC-0033
requirement: REQ-0044
adr: ADR-0028
status: draft
date: 2026-12-05
---

# Canonical entity-kind mapping and first-capture lore context (spec-lite)

## 1. Requirement

[REQ-0044](../requirements/LOG.md#req-0044);
[ADR-0028](../adr/0028-first-capture-lore-context.md) (proposed).

- The canonical wire vocabulary is `npc`, `place`, `faction`, `quest`, `item`,
  and `other`; recognized mappings, strict backend writes, and manual kind
  categorization MUST remain unchanged.
- Frontend reads normalize unknown or missing kinds to `other`; the explorer
  groups only the established six sections without changing navigation or
  selection contracts.
- On first `/narrate` capture only, lore notes receive one bounded contiguous
  excerpt covering the sentence before, mention sentence, and available
  sentence after.
- The existing pure mention detector and evidence snippet remain authoritative;
  the context is an additional candidate output, not a second extraction model.
- Existing entities, notes, and evidence MUST NOT be overwritten or backfilled;
  newly unclassified candidates continue to default to `other`.

## 2. Test Spec

Add tests before production changes. Frontend behavior tests MUST execute the
mapping and explorer builder rather than only searching source text; use Vitest,
with a focused `npm test -- --run` command and the production build. Backend
tests use the existing in-memory store and FastAPI `client` fixture.

### WP-1: Canonical frontend kind boundary

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-1.1 | Serialize and parse all canonical values | Each of the six accepted values serializes and decodes to the same lowercase value; no spelling is renamed or dropped | `frontend/src/lib/worldEntityKind.test.ts` |
| T-1.2 | Unknown inbound values | `undefined`, `null`, non-strings, and an unrecognized string decode to `other`, including values encountered at runtime despite the `EntityKind` type | `frontend/src/lib/worldEntityKind.test.ts` |
| T-1.3 | World-entity request and response boundary | List/create/patch paths preserve recognized kinds; outbound create and patch JSON contains canonical values; an unknown response kind becomes `other` without failing unrelated fields | `frontend/src/lib/api.test.ts` |
| T-1.4 | Frontend regression gate | The executable frontend tests pass and `npm run build` succeeds with no test-only globals in application code | `frontend/package.json`, `frontend/src/lib/worldEntityKind.test.ts`, `frontend/src/lib/api.test.ts` |

### WP-2: Explorer grouping and backend round trips

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-2.1 | Group every recognized kind | One entity of each canonical kind produces the matching section label and a leaf whose normalized `entity.kind` is unchanged | `frontend/src/lib/campaignExplorer.test.ts` |
| T-2.2 | Unknown kind fallback | A malformed entity passed directly to the builder appears once under `Other` and carries `kind: "other"`; rejected filtering and search behavior remain unchanged | `frontend/src/lib/campaignExplorer.test.ts` |
| T-2.3 | Backend parse/serialize round trip | Every `EntityKind` member parses in create, patch, query, and response models and serializes to its exact member value; unknown kind input is rejected with 422 | `tests/test_world_vocab.py`, `tests/test_world_api.py` |
| T-2.4 | Mining fallback boundary | Title-bearing mined candidates remain `npc`, while unclassified candidates remain `other`; no recognized place, faction, quest, or item is guessed from arbitrary prose | `tests/test_world_mentions.py`, `tests/test_world_mining.py` |
| T-2.5 | Existing explorer contract | The existing one-controller, status, search, entity selection, and production-build assertions remain green | `tests/test_campaign_explorer.py` |

### WP-3: Populate bounded lore on first capture only

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-3.1 | Three-sentence window for a candidate | A candidate's context is exactly the contiguous, whitespace-normalized sentence before, sentence containing its first mention, and sentence after, when all exist | `tests/test_world_mentions.py` |
| T-3.2 | One excerpt and evidence reuse | The detector exposes one context excerpt while retaining the existing separately bounded one-sentence `snippet`; extraction remains pure and uses the existing sentence model | `tests/test_world_mentions.py` |
| T-3.3 | First capture persistence | A newly created pending entity receives that single context in `notes`, while evidence retains the existing keys and `snippet`; notes do not duplicate or concatenate evidence excerpts | `tests/test_world_mining.py` |
| T-3.4 | Existing-row protection | Redetection and existing pending/canon/rejected entities do not rewrite notes or evidence; pending entities may retain only the current `message_ids` bump | `tests/test_world_mining.py` |
| T-3.5 | Missing neighboring sentence | A mention in the first or last sentence receives only the available contiguous side; no absent sentence is invented | `tests/test_world_mentions.py`, `tests/test_world_mining.py` |
| T-3.6 | Kind and manual categorization regression | First-capture title/default mapping remains `npc`/`other`, all six canonical kinds still work, and a manual PATCH can still categorize an entity after capture | `tests/test_world_mentions.py`, `tests/test_world_mining.py`, `tests/test_world_api.py` |

## 3. Work Packages

### WP-1: Enforce the canonical kind boundary in the frontend

- **Files:** `frontend/src/types.ts`,
  `frontend/src/lib/worldEntityKind.ts` (new),
  `frontend/src/lib/api.ts`, `frontend/src/lib/worldEntityKind.test.ts` (new),
  `frontend/src/lib/api.test.ts` (new), `frontend/package.json`,
  `frontend/package-lock.json`.
- **Inputs:** `app/type_defs.py::EntityKind` currently defines the six canonical
  lowercase wire values. `frontend/src/types.ts` currently repeats them as a
  union, and `parseJson` only casts response JSON. World-entity list/create/
  patch traffic is already centralized in `frontend/src/lib/api.ts`.
- **Outputs:** A single frontend constant tuple or map defines the six
  `EntityKind` values; the union is derived from it. A pure
  `worldEntityKind.ts` module provides parse/serialize helpers and a
  world-entity normalizer that changes only `kind`. World list/create/patch
  calls deserialize entity kinds through that normalizer, and create/patch
  requests serialize a supplied kind at the API boundary. Vitest is configured
  as the executable frontend unit-test runner, with a `test` script and the
  focused tests for the helpers and mocked world-entity requests.
- **Acceptance criteria:** All T-1.1 through T-1.4 tests MUST pass. For all six
  canonical values, both directions are lossless and exact. Unknown frontend
  runtime values MUST become `other`; this fallback MUST occur without dropping
  id, name, aliases, notes, status, evidence, session, or timestamps. Outbound
  create/patch bodies MUST send only the canonical string. Omitted patch kinds
  MUST remain omitted. The change MUST be limited to kind normalization and
  test infrastructure: it MUST NOT add a general JSON-schema client, alter
  endpoint shapes, introduce frontend enum values absent from
  `app/type_defs.py`, or store/display error strings in entity data.
- **Patterns used/created:** accepted
  [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md);
  no pattern created.

### WP-2: Normalize explorer grouping and lock the backend contract

- **Files:** `frontend/src/lib/campaignExplorer.ts`,
  `frontend/src/lib/campaignExplorer.test.ts` (new),
  `tests/test_campaign_explorer.py`, `tests/test_world_vocab.py`,
  `tests/test_world_api.py`, `tests/test_world_mentions.py`,
  `tests/test_world_mining.py`.
- **Inputs:** `frontend/src/lib/worldEntityKind.ts` provides the kind parser
  and normalizer from WP-1. `buildCampaignExplorerNodes` currently groups the
  unchecked `entity.kind` in a `Map<EntityKind, WorldEntity[]>`; the backend
  schema already uses `EntityKind` in request, response, and route types.
  `world_mentions.py` intentionally assigns `npc` for configured titles and
  `other` otherwise.
- **Outputs:** The explorer builder normalizes every entity before grouping and
  puts the normalized copy on the entity leaf. Executable frontend tests cover
  every canonical section and malformed fallback; existing source-contract tests
  gain only the assertions needed to keep normalization wired. Backend tests
  explicitly exercise every enum value across HTTP request/query/response paths
  and assert the strict unknown-value 422 behavior. Existing mention/mining
  tests explicitly retain the title/unknown fallback boundary.
- **Acceptance criteria:** All T-2.1 through T-2.5 tests MUST pass. A recognized
  kind MUST never enter the Other section solely because runtime data lacks a
  compile-time TypeScript guarantee. A truly unknown or missing kind MUST be
  represented once as `other`, not as an unlabeled section or a raw value. The
  six section labels and rejected-entity/search behavior MUST remain
  compatible with PAT-ARCH-017. Backend enum parsing MUST remain strict rather
  than converting invalid client writes to `other`; unknown read-time fallback
  is confined to the frontend boundary. `EntityKind`, world API shapes,
  persistence, mention heuristics, explorer identity, and contextual workspace
  behavior MUST NOT otherwise change.
- **Patterns used/created:** accepted
  [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md) and
  [PAT-ARCH-017](../patterns/architecture/PAT-ARCH-017-persistent-explorer-contextual-workspaces.md);
  no pattern created.

### WP-3: Add first-capture lore context without changing mapping

- **Files:** `app/intelligence/world_mentions.py`,
  `app/services/world_mining.py`, `tests/test_world_mentions.py`,
  `tests/test_world_mining.py`, `tests/test_world_api.py`.
- **Inputs:** `detect_mentions` is a pure stdlib detector producing immutable
  candidates with `name`, `kind`, `snippet`, and `count`. `_snippet` already
  identifies sentence boundaries and caps evidence text at 160 characters.
  `mine_reply` receives candidates and creates only previously unseen pending
  rows; existing canonical, rejected, and pending-name behavior and the
  `WorldStore.create_entity(notes=...)` boundary already exist. Notes are
  bounded to 1,000 characters at the API boundary.
- **Outputs:** Candidate detection exposes one additional contiguous context
  string derived in the same pure sentence pass as `snippet`. Mining passes
  that context as `notes` only in the first-capture `create_entity` call;
  evidence shape and `snippet` remain unchanged. Tests cover the complete
  T-3.1 through T-3.6 contract.
- **Acceptance criteria:** For a new candidate, notes contain one normalized
  contiguous window of the sentence before, mention sentence, and sentence
  after where available, with the whole value bounded to the existing
  1,000-character notes contract and no partial duplicate excerpts. A missing
  before or after sentence is omitted rather than synthesized. The evidence
  snippet remains its existing one-sentence bounded value and uses no second
  extraction implementation. Existing entities and their notes/evidence are
  never rewritten or backfilled; the established pending `message_ids` bump
  may continue. New candidates retain current title-to-`npc`, otherwise-`other`
  mapping; all canonical kinds and manual categorization remain supported.
  All T-3.1 through T-3.6 tests MUST pass.
- **Patterns used/created:** accepted
  [PAT-ARCH-012](../patterns/architecture/PAT-ARCH-012-post-reply-world-mining.md);
  no pattern created or changed.

## 4. Other Details (at most ten lines)

- **Risks:** Type assertions can hide malformed JSON, while sentence-window
  capping could truncate a long excerpt; executable tests cover both boundaries.
- **Rollback:** Revert the kind-mapping packages and test-runner dependency
  together, and revert first-capture writes without migrating stored rows.
- **Patterns applied:** PAT-ARCH-005 (accepted), PAT-ARCH-017 (accepted),
  PAT-ARCH-012 (accepted).
- **Patterns created:** none; no pattern is changed.
- **Non-goals:** New entity kinds, NLP kind inference, unknown-kind persistence,
  schema migration, historical backfill, API route/version changes, or
  explorer hierarchy redesign.
