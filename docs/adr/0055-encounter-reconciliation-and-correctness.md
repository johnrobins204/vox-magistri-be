---
id: ADR-0055
status: proposed
date: 2026-12-13
requirement: REQ-0081
supersedes: null
superseded_by: null
---

# Reconcile encounter boundaries without expanding the design

## Context

This bounded pass follows encounter commits `60b63970`, `e8d35afb` and `0e232ed0`.
The current evidence is:

| Finding | Current evidence |
|---|---|
| Removal is invalid | `encounter_transitions.py` updates participants but not economies; `EncounterState` rejects economy-only ids; `_in_order` then revalidates. |
| Levels disagree | Direct input uses `LEVEL_CR_TABLE`; the mapper derives `level-2` through adjusted `level+1`. |
| Fields drift | `_parse_args` and `EncounterSpec` have `edition/cr_min/cr_max`, absent from `TOOL_SCHEMA` and `IntentResult`. |
| Creatures are untyped | The tool uses `Any`, mapping/attribute probing and recursive flattening although services load `Creature` values. |
| Normalization is duplicated | `EncounterService.start` and `add_participant` repeat linked HP/conditions and NPC defaults. |
| Advance is broad | `EncounterService.advance` converts every `Exception` to a 500 after expected-error handling. |

ADR-0043 already chose one encounter specification and explicit input boundaries;
PAT-ARCH-006/018/004 own typed creatures, copied mutation and tool errors. The
remaining choice is the canonical level-to-CR policy.

## Decision Drivers

Scores are 1 (poor) to 5 (strong); weighted total is `sum(weight * score / 5)`.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 15 | Bound the work to existing encounter modules. |
| Reversibility | 15 | Selection changes must be easy to review and revert. |
| Maintainability | 15 | Avoid parallel policy, schema and normalization paths. |
| Existing patterns/dependencies | 10 | Pydantic and existing encounter/reference patterns suffice. |
| Fun / learning value | 2 | Focused typing is useful; infrastructure is not. |
| Performance / scalability | 2 | The catalog is already in memory; scale is absent. |
| Security hardening | 2 | No trust-boundary change is requested. |
| Direct-tool preservation | 19 | `tests/test_encounter_tool.py` establishes direct slash behavior. |
| Cross-entry consistency | 20 | Direct and intent inputs must yield one candidate policy. |

## Considered Options

1. **Direct-policy canonicalization:** preserve `LEVEL_CR_TABLE`; use one shared
   difficulty projection, complete field declaration and typed `Creature` access.
2. **Intent-formula canonicalization:** make `level-2` through adjusted `level+1`
   authoritative and remove the table.
3. **Retain both policies:** fix other defects but leave direct and mapped CR
   defaults distinct.

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintainability | Existing reuse | Fun | Perf | Security | Direct preservation | Consistency | Weighted Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Direct policy | 5 — reuses table/types | 4 — localized behavior | 5 — one resolver | 5 — ADR-0043/PAT-006/018 | 3 — focused | 5 — same scan | 3 — unchanged | 5 — keeps direct `level=5` at 2–4 | 5 — shared policy | **95.4** |
| 2. Intent formula | 4 — removes table | 4 — localized but broad result change | 4 — one policy | 4 — existing stack | 3 — focused | 5 — same scan | 3 — unchanged | 1 — replaces every table result | 5 — shared formula | **72.2** |
| 3. Retain both | 5 — no policy edit | 5 — no behavior change | 1 — duplicate policy recurs | 3 — does not complete ADR-0043 | 1 — guard work | 5 — unchanged | 3 — unchanged | 5 — preserves both | 1 — mismatch remains | **65.6** |

## Decision Outcome

Choose option 1 (95.4 points).

- Put `LEVEL_CR_TABLE` behind one pure projection used by both input paths.
  Apply the mapper's existing easy `-2`, hard `+2` and deadly `+4` upper-bound
  adjustments to the table value, clamp at its lower bound, and let explicit
  CR bounds override defaults.
- Keep `EncounterSpec` and `TOOL_SCHEMA` in `encounter_schema.py`. Schema,
  parser, mapper and normalized intent must expose the same accepted fields.
- Use `Creature` as the catalog type; explicit typed projections replace probing
  and recursive `Any` fallback.
- Reuse one typed participant normalizer in start/add. Removal prunes the
  matching economy before revalidation. Advance catches only expected failures.
- Keep routes, storage, action-economy ownership and creature serialization
  unchanged. Mapped defaults change to established direct behavior.

## Test-First Specification

| First failing test | Required evidence |
|---|---|
| Existing removal | Transition and service/API removal of a real participant prunes its economy and revalidates; active successor/round and final removal still work. |
| Level parity | Representative levels and all difficulties produce equal direct/mapped candidate sets; explicit bounds win. |
| Field parity | Structural test rejects omitted or undeclared tool-input names across schema, parser and normalized intent, excluding intent envelope metadata. |
| Typed creature | Validated `Creature` fixtures prove CR, edition, typed region-text matching and rendering without recursive fallback. |
| Normalization | Start/add retain linked HP/conditions and default NPC profile through one helper. |
| Advance errors | Expected failures remain `EncounterError`; an injected unexpected commit failure propagates. |

## Consequences

- Positive: direct and intent inputs share selection and declaration behavior.
- Positive: removal revalidates one consistent aggregate under PAT-ARCH-018.
- Positive: typed `Creature` and field parity become executable constraints.
- Negative: mapped levels whose old formula differed from the table change.
- Follow-up: Spec Writer encodes the test table before implementation. No route,
  dependency, migration or hardening work is included.

## Pattern Impact

No pattern is created or changed. Apply ADR-0043 and PAT-ARCH-006/018/004.
PAT-ARCH-026 (proposed) remains the shape-ownership rule; its status and
semantics are unchanged.
