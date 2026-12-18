---
id: SPEC-0090
requirement: REQ-0101
adr: ADR-0070
status: draft
date: 2026-12-17
---

# Audited creature narrative reference pane

## 1. Requirement

[REQ-0101](../requirements/LOG.md#req-0101); proposed [ADR-0070](../adr/0070-audited-creature-narrative-reference.md). **ADR-0070 is not accepted.**

- **Gate G1 — unsatisfied:** a human MUST explicitly accept ADR-0070 before WP-1, WP-2, WP-3 or WP-4 changes any implementation, generated artifact, test or visual source. WP-5 records, but never grants, that acceptance.
- Preserve paged Open5e mechanics responses: generated prose and stored messages load only through the dedicated creature-narrative GET contract. Open5e remains authoritative.
- Normalize audit-clean records to compact JSONL plus a small state/index file; flagged or unmappable output returns explicit `needs_review` or `unavailable` evidence and never clean prose.
- Keep the pane creature-only and private to the Compendium feature, with an “AI-generated” label, provenance, and an expandable read-only Prompt control.
- Add no write/regeneration path, persistence revision, tab/domain, inference call, or consumer in adjudication or `/monster`.

## 2. Test Spec

Every implementation package writes its listed tests first, retains the expected red run, and then edits production/generated files. G1 is the named acceptance gate for WP-1 through WP-4. Python commands use `./venv-dnd-server/bin/python` and `scripts/gate.sh <target>`; frontend commands run in `frontend/`. After package completion run the stated focused suite and `scripts/quick-regression.sh` (`--frontend` for React/CSS). The full coordinated gate runs after WP-5.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| NAR-GEN-01 | Synthetic clean `outputs/*_compendium_v1.json` and a matching creature catalog | One compact JSONL record retains ID, AI narrative, model/template/source, audit and messages; deterministic index line/checksum metadata points to it | `tests/ingestion/test_creature_narratives.py` |
| NAR-GEN-02 | Forbidden, second-person or mechanics audit hits | No flagged record enters JSONL; its indexed state is `needs_review` with the nonempty hit evidence and no narrative/messages | same file |
| NAR-GEN-03 | Missing, duplicate-name or ambiguous catalog mapping | Index retains one explicit `unavailable` state and reason; generation never attaches text to a guessed creature | same file |
| NAR-GEN-04 | Repeat generation and malformed source | A second run is byte-stable; invalid JSON/schema/audit shape fails before replacing either generated artifact | same file |
| NAR-GEN-05 | Clean mechanics/generated boundaries | Generation changes only narrative artifacts and never edits `creatures.jsonl`, Open5e models or prompt builders | same file |

### WP-2

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| NAR-RUN-01 | Runtime construction from a synthetic index/JSONL pair | Startup validates compact metadata/checksum but does not parse narrative/messages until a requested ID is read | `tests/reference/test_creature_narratives.py` |
| NAR-API-01 | Clean `GET /api/v1/reference/creatures/{id}/narrative` | 200 typed response has `state: clean`, AI-generated narrative, messages, audit/model/template/source provenance and matching creature ID | same file |
| NAR-API-02 | Needs-review, unavailable and unknown IDs | Known flagged/unavailable IDs return visible 200 state/evidence; an unknown ID returns 404; none is relabelled clean | same file |
| NAR-API-03 | Corrupt or absent referenced JSONL line/file/index | The endpoint gives an actionable 503, logs one catalog failure, and never falls back to raw `outputs/` | same file |
| NAR-ISO-01 | Existing catalog and mechanics consumers | Paged creature payload keys remain unchanged; the new service has no inference, adjudication or `/monster` consumer; POST/PUT/PATCH/DELETE return 405 | same file and `tests/reference/test_reference_wiring.py` |
| NAR-OPENAPI-01 | Checked API contract | OpenAPI contains exactly the dedicated GET and typed response/schema changes | `tests/api/test_openapi_snapshot.py`, `docs/api/openapi.json` |

### WP-3

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| NAR-CLIENT-01 | API helper for a creature ID | It issues the encoded dedicated GET, validates the clean/review/unavailable discriminant and fails loudly on malformed payloads | `frontend/src/shared/lib/api.test.ts` |
| NAR-UI-01 | Select a clean creature | Only the creature detail starts an on-demand load; “AI-generated” and prose/provenance render, while other domains and catalog load shapes make no narrative request | `frontend/src/features/compendium-browser/CreatureNarrativePane.test.tsx` |
| NAR-UI-02 | Prompt control and expansion | A keyboard-accessible control expands to stored role/content messages, is collapsible, and exposes no edit/save/regenerate action | same file |
| NAR-UI-03 | Flagged, unavailable, loading and failure states | Needs-review/audit evidence or unavailable reason is visible without prose; loading, retry, stale-request and domain/selection changes do not show another creature’s state | same file and `frontend/src/features/compendium-browser/Compendium.test.tsx` |
| NAR-STRUCT-01 | Feature boundary | Pane/API state remain private to `compendium-browser`; its public barrel and six-domain registry are unchanged; no new route/tab/domain or neighboring-feature internal import appears | `frontend/src/features/compendium-browser/compendium.structure.test.ts` |

### WP-4

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| NAR-CSS-01 | Ownership and layers | The existing module remains the owner under `@layer modules`; no import, primitive declaration, new semantic token or global stylesheet is added | `frontend/src/styles/compendium.css.test.ts` |
| NAR-CSS-02 | Pane readability | AI label, provenance, state evidence, prose and long prompt messages wrap; prompt content can scroll locally and causes no page-level horizontal overflow | same file |
| NAR-CSS-03 | Controls and states | Prompt/loading/review/failure hooks are focus-visible, preserve reduced-motion behavior and do not imitate write controls; the creator owns all hooks | same file and `frontend/src/styles/style-audit.test.ts` |

### WP-5

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| NAR-DOC-01 | Acceptance and package evidence | ADR-0070 has recorded human acceptance before implementation; each WP has truthful red/green command evidence, no unrun claim, and the spec status reflects completion only after the full gate | `docs/specs/SPEC-0090-audited-creature-narrative-reference.md` |
| NAR-DOC-02 | Slice and scope handoff | `spec_slice.py SPEC-0090 --list` lists WP-1..WP-5; each Files list is explicit and workflow/docs edited no application/visual source | same file and `scripts/spec_slice.py` |

## 3. Work Packages

### WP-1: Build audited narrative JSONL and compact state index
- **Code-writer:** Python Developer
- **Files:** `scripts/build_creature_narratives.py` (new); `tests/ingestion/test_creature_narratives.py` (new); `app/reference/creature_narratives.jsonl` (generated); `app/reference/_creature-narratives-index.json` (generated); verify only `outputs/*_compendium_v1.json`, `app/reference/creatures.jsonl`, and `app/intelligence/prompts/`.
- **Inputs:** **G1 must be explicitly accepted and recorded before this package starts.** Synthetic tests and existing local outputs; existing creature catalog IDs/names/source provenance; ADR-0070’s JSONL/index decision and audit truthfulness rule.
- **Outputs:** One deterministic stdlib/Pydantic-validated build script, clean-only JSONL, and one compact index covering clean, `needs_review`, and `unavailable` outcomes for mapped/missing catalog IDs. Each index item carries its state, evidence/reason and source/provenance facts; clean items also carry line/checksum lookup facts.
- **Acceptance criteria:** Write and run NAR-GEN-01..05 first and retain the red. Build all artifacts in memory and atomically replace them only after every output and creature mapping has reconciled. Audit clean means all three audit hit arrays are present and empty; any nonempty array is `needs_review` and its prose/messages are excluded from JSONL. No exact unique mapping means `unavailable`, never a nearest-match guess. Preserve stored messages as data only; do not import or add a prompt builder. Keep Open5e artifacts and model/runtime code unchanged. Pass the focused ingestion test, pattern checks and `scripts/quick-regression.sh`.
- **Patterns used/created:** PAT-ARCH-006 and PAT-ARCH-007 (accepted generated-reference boundary); PAT-ARCH-028 (accepted, no prompt construction); none created.

### WP-2: Add lazy narrative reader and typed read endpoint
- **Code-writer:** Python Developer
- **Files:** `app/reference/creature_narratives.py` (new); `app/services/build_services.py`; `app/deps.py`; `app/api/v1/reference.py`; `app/schemas/v1.py`; `tests/reference/test_creature_narratives.py` (new); `tests/reference/test_reference_wiring.py`; `tests/api/test_openapi_snapshot.py`; `docs/api/openapi.json`.
- **Inputs:** **G1 is accepted and recorded; WP-1 artifacts/tests are green.** Service composition uses one `reference_narratives` collaborator; the compact index is available beside `creature_narratives.jsonl`; existing reference route/service conventions and PAT-ARCH-005 apply.
- **Outputs:** A typed index/line reader that loads only metadata at construction and one record on request; a `GET /api/v1/reference/creatures/{id}/narrative` response with discriminated clean/`needs_review`/`unavailable` state; service/dependency wiring and OpenAPI evidence.
- **Acceptance criteria:** Write and run NAR-RUN-01..NAR-OPENAPI-01 first and retain the red. The clean response contains creature ID, state, AI-generated narrative, model, template, source, audit evidence and stored prompt messages. Review/unavailable responses expose provenance/state/evidence without narrative/messages. Unknown ID is 404; invalid generated storage is 503; no raw `outputs/` read occurs at runtime. Keep page envelopes byte-for-byte free of narrative fields and index data. Register the collaborator without placing it in tool/inference context and add a structural assertion that no adjudication or `/monster` path imports it. No write route, regeneration, inference, persistence or schema migration. Pass focused reference/OpenAPI tests, `scripts/quick-regression.sh`, and update the checked-in OpenAPI snapshot only from the live app.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-006 and PAT-ARCH-007 (accepted); PAT-ARCH-024 for service wiring; none created.

### WP-3: Build private creature narrative state and pane
- **Code-writer:** React Developer
- **Files:** `frontend/src/types.ts`; `frontend/src/shared/lib/api.ts`; `frontend/src/shared/lib/api.test.ts`; `frontend/src/features/compendium-browser/types.ts`; `frontend/src/features/compendium-browser/components/CompendiumDetail.tsx`; `frontend/src/features/compendium-browser/components/CreatureNarrativePane.tsx` (new); `frontend/src/features/compendium-browser/CreatureNarrativePane.test.tsx` (new); `frontend/src/features/compendium-browser/Compendium.test.tsx`; `frontend/src/features/compendium-browser/compendium.structure.test.ts`; verify only `index.ts`, `domainRegistry.ts`, `CreatureDetail.tsx`, and `Compendium.tsx`.
- **Inputs:** **G1 is accepted and recorded; WP-2 endpoint/OpenAPI is green.** Existing selected creature ID/detail frame and six-domain Compendium registry are present; the feature barrel remains unchanged; client contracts can represent the server’s three-state discriminant.
- **Outputs:** One typed API helper and private hook/state/pane composition under `compendium-browser`; on-demand fetch only after a creature is selected; visible AI label, provenance, narrative, state evidence and Prompt expansion.
- **Acceptance criteria:** Write and run NAR-CLIENT-01..NAR-STRUCT-01 first and retain the red. Selecting a creature fetches exactly its narrative URL; changing selection/domain ignores stale results. Only clean state renders prose/messages; review/unavailable state renders an explicit reason/evidence and never an “AI-generated clean” presentation. The Prompt button uses native accessible expansion semantics and displays message role/content read-only. Preserve the six domains, public barrel, catalog loaders, mechanics `CreatureDetail`, focus/back lifecycle, and no-new-route rule. Do not add save/edit/regenerate controls, mutation calls, CSS, backend files or dependencies. Pass focused Vitest, `npm run test`, `npm run build`, and `scripts/quick-regression.sh --frontend`.
- **Patterns used/created:** PAT-ARCH-032 (accepted); PAT-ARCH-028 (prompt display is provenance, not construction); none created.

### WP-4: Style narrative provenance, states and prompt expansion
- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/modules/Compendium.module.css`; `frontend/src/styles/compendium.css.test.ts`; `frontend/src/styles/style-audit.test.ts` (test-only addition if needed); verify only all React/TypeScript files and `frontend/src/index.css`.
- **Inputs:** **G1 is accepted and recorded; WP-3 is merged with final class hooks.** Existing four-layer CSS and semantic roles suffice; `Compendium.tsx` remains the sole module-style owner and private TSX receives classes.
- **Outputs:** Module-local rules for AI/provenance/state/narrative/prompt disclosure and local overflow, plus source tests. No global import or new token/component stylesheet.
- **Acceptance criteria:** Write and run NAR-CSS-01..03 first and retain the red. Edit only the named module/tests: use leftward semantic roles, `@layer modules`, long-text wrapping, and local overflow for prompt messages. Give focus-visible, loading, review, unavailable and expanded control states distinguishable non-color cues without animation or write-action styling. Do not edit TS/TSX, React tests, primitives/semantics/components CSS, dependencies or global imports. If a hook or required semantic role is absent, stop and report rather than bridging ownership. Pass focused CSS/style audits, `npm run test`, `npm run build`, and `scripts/quick-regression.sh --frontend`.
- **Patterns used/created:** PAT-ARCH-031 and PAT-ARCH-032 (accepted); none created.

### WP-5: Record acceptance, verification and coordinated handoff
- **Code-writer:** Documentation/Tooling Writer (workflow/docs route; documentation-only)
- **Files:** `docs/specs/SPEC-0090-audited-creature-narrative-reference.md`; verify only `docs/adr/0070-audited-creature-narrative-reference.md`, `docs/patterns/INDEX.md`, `app/`, `frontend/`, and `tests/`. No application, visual, ADR, LOG, pattern, backlog or test edit.
- **Inputs:** Human acceptance of ADR-0070 is visibly recorded, WP-1..WP-4 retained their red evidence and reached green, and the coordinator supplies actual command results. This package cannot infer or create G1.
- **Outputs:** A verification-evidence subsection after Section 4 and an appropriate `draft`/implemented status update, naming each WP owner, commands, red/green result, and any performed/not-performed manual evidence without changing the approved contract.
- **Acceptance criteria:** Verify the human acceptance record first; if absent, stop with implementation blocked. Record NAR-DOC-01..02 truthfully, never claim an unrun command or accept an ADR. Run `./venv-dnd-server/bin/python scripts/spec_slice.py SPEC-0090 --list`, focused relevant suites, `scripts/quick-regression.sh --frontend`, and the full `scripts/gate.sh`; list unrelated failures. This package edits documentation only and does not implement product behavior, mutate LOG/backlog, alter accepted patterns, or commit.
- **Patterns used/created:** PAT-ARCH-024 (accepted workflow evidence); none created.

## 4. Other Details (at most ten lines)
- **Risks:** output names/creature names may be ambiguous; flagged prose can be mistaken for clean unless state is discriminated end-to-end; prompt text is large and needs local wrapping.
- **Rollback plan:** revert WP-5..WP-1 in reverse; remove only the endpoint/pane/styles and generated narrative pair; existing catalog pages and Open5e mechanics remain the baseline.
- **Patterns applied/created:** PAT-ARCH-005, 006, 007, 028, 031 and 032, accepted; no new pattern created.
- **Non-goals:** writes, saves, regeneration UI, mutations/revisions, new tabs/domains/routes beyond the single GET, persistence or model calls, generated text in adjudication/`/monster`, and changes to Open5e mechanics authority.
