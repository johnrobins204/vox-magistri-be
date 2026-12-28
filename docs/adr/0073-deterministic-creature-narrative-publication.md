---
id: ADR-0073
status: proposed
date: 2026-12-18
requirement: REQ-0104
supersedes: null
superseded_by: null
---

# Reconcile raw and published creature-narrative coverage at build time

## Context

[REQ-0104](../requirements/LOG.md#req-0104) addresses a publishing gap left by
the proposed ADR-0070 workflow: `outputs/` generation evidence and the
`app/reference/` runtime artifact are separate coverage layers, but
`scripts/build_creature_narratives.py` has only a destructive rebuild path and
neither `scripts/gate.sh` nor CI runs a no-write reconciliation. Existing
checked-in narrative coverage is stale: the checked index reports 450 clean, 19
`needs_review`, and 3,072 unavailable, while the deterministic render of current
inputs reports 3,429 clean, 110 `needs_review`, and 2 unavailable. Raw outputs
cover 3,539 of 3,541 catalog source keys.

| Fact | Evidence | Consequence |
|---|---|---|
| The builder already validates, renders deterministically, and atomically replaces exactly two artifacts | `scripts/build_creature_narratives.py`: `_render`, `_replace_pair`, `build_creature_narratives` | Add a check/report handoff to the existing package, not a runtime subsystem |
| Runtime availability is defined by the checked index and JSONL, never by raw file presence | `app/reference/creature_narratives.py`; `GET /creatures/{id}/narrative` in `app/api/v1/reference.py` | Raw and published counts must be reported separately |
| The frontend helper and pane consume the dedicated endpoint and validate its returned ID | `frontend/src/shared/lib/api.ts:getCreatureNarrative`; `CreatureNarrativePane.test.tsx` | Preserve the API boundary; never infer visibility from `outputs/` |
| Current detail composition derives the narrative ID from `variants[0]` before the selected entry | `CompendiumDetail.tsx` | The implementation handoff must assert that `entry.id` is the selected canonical ID |
| Current gates test synthetic builds but do not reconcile the repository inputs and published pair | `tests/ingestion/test_creature_narratives.py`; `scripts/gate.sh`; `.github/workflows/ci.yml` | A stale pair can pass CI and serve obsolete coverage |
| Existing accepted reference patterns keep raw provenance out of runtime | PAT-ARCH-006 and PAT-ARCH-007 | Reconciliation belongs to offline generation/CI |

## Decision Drivers

Scores are 1–5, multiplied by weight; maximum 130.

| Dimension | Weight | Why it matters |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | One part-time developer should extend the existing builder |
| Reversibility | 3 | Generated formats and publishing policy remain pre-launch and replaceable |
| Maintainability | 3 | Counts and mismatch causes must be understandable without code archaeology |
| Reuse of existing patterns/dependencies | 2 | Stdlib, Pydantic, pytest and the existing reference boundary suffice |
| Fun / learning value | 2 | Deterministic publication is useful learning, not a new platform |
| Performance / scalability | 1 | Reconciliation is offline; startup must remain metadata-only |
| Security hardening | 1 | No new trust or external boundary is requested |
| Two-layer coverage truthfulness | 4 | Raw generation coverage and API-visible coverage are distinct facts |
| Stale-publication prevention | 4 | Checked stale artifacts currently misstate thousands of creatures |
| Workflow/package boundary | 3 | Raw evidence, generation, runtime service and frontend must retain clear ownership |

## Considered Options

1. **Exact no-write check and explicit rebuild in the existing builder.** Render in
   memory, report raw and runtime coverage, byte-compare the expected pair with the
   checked pair in check mode, and atomically write only in rebuild mode; run check
   from a CI test or explicit gate.
2. **Separate reconciliation manifest.** Emit source/catalog fingerprints and
   counts in a third file, and gate that manifest without byte-comparing regenerated
   runtime artifacts.
3. **Status quo.** Keep manual builder writes, synthetic-only tests and no stale
   checked-artifact gate.

## Rubric Scoring

| Dimension | 1. Exact builder check/rebuild | 2. Separate manifest | 3. Status quo |
|---|---|---|---|
| Simplicity (3) | 5 — extends `_render` and adds a flag/report | 3 — adds another schema, writer and freshness contract | 5 — no edit |
| Reversibility (3) | 5 — generated pair and check mode remain replaceable | 3 — manifest meaning becomes a third durable contract | 5 — no new decision |
| Maintainability (3) | 5 — one renderer defines published truth | 3 — manifest and artifacts can independently drift | 1 — stale counts are already contradictory |
| Reuse (2) | 5 — uses current builder, Pydantic, pytest and JSONL/index | 4 — mostly the same stack but duplicates report data | 3 — preserves existing code only |
| Fun (2) | 3 — focused deterministic-tooling work | 3 — similar learning with extra schema | 1 — no new verification |
| Performance (1) | 5 — work remains an offline build/check | 5 — also offline | 5 — no added work |
| Security (1) | 5 — same trusted local inputs | 5 — same local boundary | 5 — no new boundary |
| Two-layer truth (4) | 5 — one report enumerates raw, mapped, clean, review and unavailable counts | 4 — reports raw and published counts, but not exact artifact equality | 1 — checked index alone is treated as publication fact |
| Stale prevention (4) | 5 — exact bytes expose stale index or JSONL before merge | 3 — stale or edited artifacts can still match unchanged fingerprints/counts | 1 — the 2,972+ state delta proves the current gap |
| Boundary (3) | 5 — raw files stay build-time inputs; frontend still sees canonical-ID API state | 4 — preserves runtime separation but adds a parallel publication record | 4 — current boundary is correct even though stale detection is absent |
| **Weighted total** | **126** | **91** | **71** |

## Decision Outcome

Choose **Option 1 (126/130)**. The builder owns one deterministic reconciliation
result with explicit `--check` and rebuild behavior. Check mode is no-write and
fails when either checked artifact differs from the rendered pair; normal rebuild
publishes both atomically. The report distinguishes raw file/catalog coverage
from runtime clean/review/unavailable coverage and lists mismatched or unmapped
keys and IDs. CI or an explicit gate must run the check.

Every valid source with exactly one catalog mapping publishes as `clean` or
`needs_review`; only absent, malformed, or ambiguous coverage remains
`unavailable`. Invalid candidates are reported by raw key and isolated from
other valid rows so one malformed generation cannot hide the rest of the
rebuild. `GET /creatures/{id}/narrative` remains the visibility authority.
The frontend handoff must use the selected entry's canonical `entry.id` (not
`variants[0].id`) and test ID preservation; it must not inspect `outputs/`.
The trade-off is a richer build-time report and one additional gate invocation
instead of a separate manifest or runtime freshness coupling.

## Consequences

- Positive: stale checked artifacts cannot silently pass the publication gate.
- Positive: raw generation completeness and frontend-visible coverage cannot be
  conflated.
- Negative: source changes require the small, explicit rebuild-and-review step.
- Follow-up package scope: builder/check mode, focused ingestion/gate tests, CI
  invocation, invalid-source isolation, regenerated pair, and the narrow
  selected-ID assertion/correction; no runtime service, schema, route,
  dependency, or inference change.

## Pattern Impact

- Uses PAT-ARCH-006 and PAT-ARCH-007, both **accepted**, unchanged.
- Uses the read-only runtime/API boundary from proposed ADR-0070; it does not
  accept that ADR or add a new pattern.
- No accepted pattern change and no new pattern are proposed.
