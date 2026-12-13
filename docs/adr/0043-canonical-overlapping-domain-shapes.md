---
id: ADR-0043
status: accepted
date: 2026-12-11
requirement: REQ-0064
supersedes: null
superseded_by: null
---

# Canonicalize overlapping turn and encounter shapes

## Context

REQ-0064 identified several overlapping model surfaces. Human review now
authorizes the draft/action-step and encounter reconciliation and explicitly
defers creature/reference ability-score reconciliation from this requirement.
`app/reference/creatures.py` may therefore retain its boundary-specific score
shape; it is not a prerequisite or blocker for the authorized work.

`app/models/character/ability.py::AbilityScores` and the `Character` submodels
are already canonical and complete from prior refactors. `Character` and its
ability consumers use those concrete models, including
`app/models/action_economy/actors.py` and
`app/intelligence/character_mods.py`. This ADR does not reopen that ownership,
move `AbilityScores`, unify it with `Creature`, or alter character/reference
serialization.

The remaining duplication is concrete. `app/schemas/action_economy.py` and
`app/schemas/turn.py` define the same nine discriminated steps, requiring
`adapt_draft_plan` between draft and execution. Encounter intent is converted
from `encounter_schema.py` inputs through
`encounter_mapper.py::EncounterSearch`, then through
`tools/encounter.py::EncounterSpec`.

PAT-ARCH-006 governs reference-data boundaries, PAT-ARCH-022 governs the
draft lifecycle, and PAT-SPEC-001 requires characterization before cleanup.
No character or creature boundary change is part of this decision.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | Complete two bounded reconciliations without reopening character/reference models. |
| Reversibility | 3 | Draft receipts and encounter selection are observable today. |
| Maintainability for one part-time person | 3 | Duplicate validators and adapters require parallel edits. |
| Reuse of existing patterns/dependencies | 2 | Existing Pydantic discriminated unions are sufficient. |
| Fun / learning value | 2 | Direct typing and canonical schema ownership are bounded work. |
| Performance / scalability | 1 | No scale target is present. |
| Security hardening | 1 | No new trust boundary is requested. |
| Delivered behavior preservation | 3 | Draft lifecycle and encounter selection must remain observable. |
| Canonical-shape integrity | 3 | REQ-0064 must remove the authorized duplicate shapes and adapters. |

## Considered Options

1. **Domain-owned canonical models for authorized surfaces:** keep the
   completed character models unchanged, share the action-economy step union
   with drafts, and own one complete encounter specification in
   `encounter_schema.py`. Preserve behavior through explicit input and output
   boundaries.
2. **Original broad reconciliation:** also unify `Character` and `Creature`
   ability-score models and broaden the requirement into reference-data
   projection. This is deferred by human decision.
3. **Neutral shared-schema package:** introduce a DTO layer for turn and
   encounter data, retaining mappings into domain-specific models.
4. **Status quo with guarded adapters:** retain duplicate step classes,
   `adapt_draft_plan`, `EncounterSearch`, and the tool-local `EncounterSpec`,
   adding only characterization tests.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); weighted total uses the 3/2/1 weights above.

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Perf | Security | Behavior | Canonical shape | Weighted total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Authorized domain-owned | 5 | 4 | 5 | 5 | 3 | 3 | 3 | 4 | 5 | **91** |
| 2. Broad reconciliation | 2 | 3 | 4 | 3 | 3 | 3 | 3 | 3 | 4 | **66** |
| 3. Neutral DTO package | 3 | 3 | 4 | 3 | 4 | 3 | 3 | 4 | 4 | **74** |
| 4. Guarded adapters | 5 | 5 | 1 | 4 | 1 | 3 | 3 | 5 | 1 | **67** |

## Decision Outcome

Choose option 1 (91 points).

- Preserve `app/models/character/ability.py::AbilityScores` and its current
  `Character`, action-economy and character-modifier consumers as the completed
  canonical character implementation. Do not modify them for REQ-0064.
- Keep the creature/reference ability-score model and its serialization
  deferred. No new alias, direct import, compatibility shim or projection
  between `Character` and `Creature` is authorized here.
- `app.schemas.action_economy` owns the one mechanics step union. Draft and
  execution plan containers may retain different empty/non-empty lifecycle
  rules but MUST use those same step types. Closed server/tool metadata needed
  by drafts remains explicit on the shared step types. Callers validate a
  draft directly as `ActionEconomyPlan`; `adapt_draft_plan` is removed.
- `app/intelligence/encounter_schema.py` owns the complete closed encounter
  specification and its tool declaration. Direct tool arguments and
  `IntentResult` mapping are explicit boundaries that produce that shape;
  `EncounterSearch`, the tool-local `EncounterSpec`, and `_spec_from_mapped`
  are removed. Existing normalization, CR/default/override behavior, errors,
  filtering and output remain unchanged.
- Store and wire forms remain explicit boundaries under REQ-0062: reshape
  internal callers directly and do not add compatibility aliases or adapters.

## Consequences

- Positive: authorized turn and encounter consumers validate against one
  definition, while completed character ownership remains stable.
- Positive: `adapt_draft_plan` and the encounter mapping chain disappear rather
  than becoming supported compatibility paths.
- Positive: deferred creature data cannot block preview, commit or encounter
  implementation.
- Negative: shared step models must carry the smallest closed set of draft/tool
  metadata without leaking it from mechanics serialization.
- Risk: encounter intent currently lacks fields such as edition and explicit CR
  bounds that direct arguments support. The canonical schema and boundary
  validators must preserve every current accepted route without making one
  input mode silently acquire another's behavior.
- Follow-up: implement the two authorized package scopes in SPEC-0051 with
  characterization tests first; pursue creature/reference reconciliation only
  under separate human-approved work.

## Pattern Impact

Apply PAT-ARCH-026 (accepted) to the turn and encounter shapes and retain its
explicit-boundary rule. Apply PAT-SPEC-001 (proposed) for characterization,
PAT-ARCH-006 (accepted) at the reference boundary and PAT-ARCH-022 (accepted)
for draft lifecycle preservation. No pattern status or semantics change; the
deferred creature/Character decision is scope-specific.
