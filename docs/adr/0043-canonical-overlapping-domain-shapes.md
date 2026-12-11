---
id: ADR-0043
status: proposed
date: 2026-12-11
requirement: REQ-0064
supersedes: null
superseded_by: null
---

# Canonicalize overlapping character, turn and encounter shapes

## Context

REQ-0064 combines three verified duplication surfaces. `Character` in
`app/models/character/character.py` defines ability, identity, skill,
proficiency, spellcasting and progression variants locally while separate
`identity.py`, `skills.py`, `proficiencies.py`, `spellcasting.py` and
`progression.py` define richer versions; four concrete `Character` fields are
`Any`. `app/reference/creatures.py` defines a third ability model, and
`app/intelligence/character_mods.py` dynamically accepts short/long and
upper/lower spellings.

`app/schemas/action_economy.py` and `app/schemas/turn.py` independently define
the same nine discriminated steps, forcing `adapt_draft_plan`; tests currently
characterize that projection. Encounter intent is described by
`encounter_schema.py` and `intent_models.py`, converted to
`encounter_mapper.py::EncounterSearch`, then converted again to
`tools/encounter.py::EncounterSpec`.

PAT-ARCH-006 governs reference-data contracts, PAT-ARCH-022 governs the
accepted draft lifecycle, and PAT-SPEC-001 requires targeted characterization
before cleanup. Neither is changed by this decision.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | The requirement is a multi-surface reconciliation, not a domain rewrite. |
| Reversibility | 3 | Persisted character JSON and draft receipts already exist. |
| Maintainability for one part-time person | 3 | Duplicate validators currently make each schema change multi-location work. |
| Reuse of existing patterns/dependencies | 2 | Pydantic v2 and current character/domain modules already provide the needed types. |
| Fun / learning value | 2 | Direct typing and discriminated unions are bounded, useful work. |
| Performance / scalability | 1 | The models are local and no scale target is present. |
| Security hardening | 1 | No new trust boundary is requested. |
| Delivered behavior preservation | 3 | Character payloads, draft lifecycle and encounter selection are observable today. |
| Canonical-shape integrity | 3 | The purpose of REQ-0064 is to remove competing definitions and `Any`/adapter seams. |

## Considered Options

1. **Domain-owned canonical models:** consolidate character and ability
   definitions in `app/models/character/`; use one step union in
   `app.schemas.action_economy` for draft and execution plans; put one
   `EncounterSpec` in `encounter_schema.py` and make the mapper and tool consume
   it. Preserve public serialized forms with explicit boundary projections.
2. **Neutral shared-schema package:** create new shared DTOs for all three
   areas and keep domain-specific models as mappings into those DTOs.
3. **Status quo with guarded adapters:** retain parallel models, the `Any`
   fields and `adapt_draft_plan`, adding only structural tests and comments.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); weighted total uses 3/2/1 weights above.

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Perf | Security | Behavior | Canonical shape | Weighted total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Domain-owned | 5 — edits current owner modules | 4 — boundary projections can retain old formats | 5 — one definition per concept | 5 — existing Pydantic models are reused | 3 — focused typing work | 3 — no material path change | 3 — no new boundary | 4 — current tests can lock each projection | 5 — removes duplicate unions and local specs | **91** |
| 2. Neutral DTO package | 3 — adds a layer and four migration directions | 3 — projections and imports are harder to unwind | 4 — one type, but ownership is less local | 3 — existing models become wrappers | 4 — new modeling exercise | 3 — extra validation only if misused | 3 — no security change | 4 — can retain formats with mappings | 4 — canonical DTO, but local models may drift | **74** |
| 3. Guarded adapters | 5 — no consolidation | 5 — only tests/comments added | 1 — schema changes still cross duplicates | 4 — uses current code unchanged | 1 — mostly preserves debt | 3 — no runtime change | 3 — no security change | 5 — behavior is untouched | 1 — retains competing shapes | **67** |

## Decision Outcome

Choose option 1 (91 points). The current domain modules already provide the
correct ownership seams, so a new DTO layer would add indirection without a
second use case.

- `app/models/character/identity.py` owns the canonical ability-score shape;
  `Character.abilities` and creature ability data consume it. Internal consumers
  use that shape, while character/reference serialization projections preserve
  today's externally delivered field spellings.
- `Character` uses the concrete types from the existing character submodel
  modules for `spellcasting`, `progression`, `proficiencies` and `skills`; no
  duplicate class with the same meaning remains in `character.py`.
- The action-economy step union is the one mechanics union. Draft and execution
  plan containers may differ in empty/non-empty lifecycle rules, but share those
  exact step types and can be validated directly without `adapt_draft_plan`.
  Optional draft/tool metadata remains closed and server-owned on the shared
  steps so commit behavior is unchanged.
- `encounter_schema.py` owns the complete encounter specification and the tool
  declaration schema. `build_search` returns that specification, preserving
  its existing difficulty-to-CR behavior, and `tools/encounter.py` consumes it
  without a local dataclass or mapping adapter. Level/region/edition and direct
  argument behavior remain characterized by tests.

The trade-off is that accepted formats require a few explicit boundary
projections instead of letting each internal caller infer names dynamically.

## Consequences

- Positive: validation and type checking identify one definition for each
  overlapping concept.
- Positive: `adapt_draft_plan` and the encounter dataclass/mapping chain
  disappear rather than becoming another supported compatibility path.
- Negative: the first implementation package must lock character, draft and
  encounter serialization before moving types.
- Risk: richer character submodels may reject legacy stored values that old
  `Any` fields accepted; implementation must normalize known stored forms at
  the persistence boundary and fail tests if normalization changes output.
- Follow-up: PAT-SPEC-001 should drive named-scope lints/characterization tests
  for duplicate class names, `Any` annotations and the removed adapter.

## Pattern Impact

Create PAT-ARCH-026 as `proposed`. Use accepted PAT-ARCH-006, PAT-ARCH-022 and
PAT-SPEC-001 (frontmatter status accepted) and proposed PAT-ARCH-020/021 without
modifying them. No accepted pattern status or semantics changes.
