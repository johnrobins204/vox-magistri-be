---
id: ADR-0070
status: proposed
date: 2026-12-17
requirement: REQ-0101
supersedes: null
superseded_by: null
---

# Serve audited creature narratives as a read-only side artifact

## Context
REQ-0101 introduces generated creature prose to the existing Compendium without
changing its six-domain navigation, paged mechanics catalog, or runtime model path.
The approved direction is a creature-only read pane backed by a dedicated on-demand
GET contract. The 415 files matching `outputs/*_compendium_v1.json` already carry
`model`, `template`, `creature`, `messages`, `audit`, and final `response`; some
contain non-empty audit hit arrays. These files are generation evidence, not a
runtime catalog.

## Findings

| Fact | Evidence | Consequence |
|---|---|---|
| Narrative payloads include multi-message prompts and generated prose, so they are materially heavier than catalog summaries | `outputs/a5e-mm_aboleth_compendium_v1.json`, including two revisions, and the shorter `a5e-mm_abominable-snowman_compendium_v1.json` | Keep narrative and messages behind a separate on-demand read |
| Audit status is explicit but can be flagged | `outputs/a5e-mm_ice-mephit_compendium_v1.json` has a non-empty audit hit array; clean examples have three empty arrays | Normalize a visible state and evidence; never infer clean from response presence |
| The reference pipeline already supports compact text catalogs, manifests, indexes and paged access | ADR-0068; PAT-ARCH-006; PAT-ARCH-007 | Reuse offline generation and a read-only reference service |
| Every REST route needs an explicit model and documented contract | PAT-ARCH-005 (accepted) | Add one typed GET response, not an untyped catalog field |
| Compendium composition stays private behind its feature barrel | PAT-ARCH-032 (accepted) | Add a private creature pane and fetch hook; do not expand the six-domain public surface |
| Stored prompt display does not construct or invoke a model prompt | PAT-ARCH-028 (accepted) | Treat `messages` as provenance data; do not create a new prompt builder or inference call |

## Decision Drivers

Scores are 1 (poor) to 5 (strong), multiplied by weight; maximum 125.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | One part-time developer should extend the current reference and Compendium paths |
| Reversibility | 3 | Generated artifacts and presentation contracts are pre-launch and will be regenerated |
| Maintainability | 3 | Audit state, IDs and provenance must remain reviewable across 415 source files |
| Reuse of existing patterns/dependencies | 2 | Stdlib generation, Pydantic, FastAPI and current React tests already suffice |
| Fun / learning value | 2 | It is legitimate, but must not justify new infrastructure |
| Performance / scalability | 1 | Narrative and prompt text should not inflate page responses or startup state |
| Security hardening | 1 | This is trusted local read-only reference data, not a new trust boundary |
| Audit truthfulness | 4 | Flagged prose must never be presented as clean |
| On-demand payload fit | 3 | Narrative/messages are large and used only when a creature pane asks for them |
| Mechanics isolation | 3 | Open5e data must remain authoritative for adjudication and `/monster` |

## Considered Options

1. **One normalized JSONL narrative artifact plus compact manifest/index.**
   Write audit-clean narrative records once; index clean, needs-review and missing
   states with explicit evidence; load only the index and resolve one line on demand.
2. **One normalized JSON artifact per creature plus compact index.** Keep the
   source file count, but rewrite each file to a stable runtime shape and read one
   file by index entry on demand.
3. **Status quo.** Keep generated files in `outputs/` and expose no Compendium
   narrative pane or endpoint.

## Rubric Scoring

Scores are grounded in the output shape and accepted patterns above.

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity (3) | 4: one builder follows ADR-0068 JSONL/manifest precedent | 3: 415 normalized files add filesystem and write bookkeeping | 5: no edit |
| Reversibility (3) | 5: the artifact and index are independently replaceable | 5: each generated record is independently replaceable | 5: no new contract |
| Maintainability (3) | 5: line-oriented records and one manifest are reviewable and countable | 2: state is distributed across hundreds of files | 1: no normalization or fail-loud audit state exists |
| Reuse (2) | 5: directly reuses PAT-ARCH-005/006/007 and ADR-0068 | 4: reuses the same stack, but not the compact-catalog shape | 3: retains files only, with no runtime reuse |
| Fun (2) | 4: adds small indexed access without a new store | 3: file generation is straightforward but repetitive | 1: no feature |
| Performance (1) | 5: startup loads metadata; one requested line is decoded | 4: one file is decoded, but startup still needs an index | 5: no added runtime work |
| Security (1) | 5: trusted generated data crosses one typed read boundary | 5: same local-file trust boundary | 5: no new boundary |
| Audit truthfulness (4) | 5: index can require clean state and retain separate flagged evidence | 5: per-file state can represent clean and flagged separately | 1: callers cannot distinguish generated output safely |
| On-demand fit (3) | 5: id lookup returns only one narrative/messages payload | 5: direct file read returns only one requested payload | 1: no on-demand contract exists |
| Mechanics isolation (3) | 5: separate dataset and route cannot alter creature catalog consumers | 5: separate files and route preserve isolation | 5: output files are currently isolated |
| **Weighted total** | **120** | **103** | **73** |

## Decision Outcome

Choose **option 1 (120/125)**. Build one compact normalized JSONL generated artifact
for audit-clean creature narratives plus a manifest/index that records clean,
`needs_review`, and unavailable states. Flagged output never enters the clean
narrative records; the index or response exposes its audit evidence without exposing
its prose as clean. Narrative and prompt `messages` load only after a request for
`GET /api/v1/reference/creatures/{id}/narrative`.

The typed response includes the state, clearly marked AI-generated narrative,
audit/model/template/source provenance and stored prompt messages. The Compendium
feature renders that response in a creature-only expandable pane with an AI
generated label and Prompt control. Catalog page shapes remain unchanged. No
write, regeneration, persistence, tab, domain, or runtime inference path is added,
and no narrative consumer is wired into adjudication or `/monster`.

The trade-off is a small generation/index format and one lazy reader instead of
directly serving the existing evidence files.

## Consequences

- Positive: paged mechanics stay compact; clean and flagged evidence remain distinct;
  prompt provenance is inspectable without model invocation.
- Positive: Open5e remains the mechanics authority and the Compendium feature keeps
  its existing public barrel and six-domain identity.
- Negative: the generated artifact requires an ingest/validation step when outputs
  change, and every source record needs a stable creature-ID mapping.
- Risk accepted: a missing or ambiguous mapping is an explicit unavailable state,
  not a reason to return another creature's narrative or infer a clean result.

## Pattern Impact

- PAT-ARCH-005, PAT-ARCH-006, PAT-ARCH-007, PAT-ARCH-028 and PAT-ARCH-032 are
  **accepted and reused unchanged**.
- No new pattern is needed: the JSONL/index mechanics, typed read route and
  feature-private UI each have an accepted governing pattern, while the audit
  classification is feature-specific.
