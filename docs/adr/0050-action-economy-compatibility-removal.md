---
id: ADR-0050
status: accepted
date: 2026-12-11
requirement: REQ-0072
supersedes: null
superseded_by: null
---

# Strict Canonical Action-Economy Cutover

## Context

REQ-0072 completes the canonical model direction from
[ADR-0047](./0047-canonical-action-economy-actor-resource-boundaries.md), but
explicitly removes its proposed compatibility projections. The current code
still has `app/models/action_economy/legacy.py`, legacy `Character`/NPC profile
projection, integer and dictionary resource decoding, old spell/proficiency
shape serializers, service kwargs aliases and wrapper exports. Existing
fixtures and callers consume those surfaces. This is a non-additive storage
contract change, while accepted PAT-ARCH-008 requires an ADR for such changes.

The repository's pre-launch policy requires one current shape and forbids
compatibility shims. Canonical actor ownership, typed resolution, copy-first
execution and atomic workflow behavior remain governed by PAT-ARCH-021 and
ADR-0047. Only their legacy-boundary accommodation is displaced here.

## Decision Drivers

Scores are 1–5; weighted total = sum(weight × score / 5).

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 18 | The current code already has canonical types beneath `legacy.py`; removal should avoid another adapter layer. |
| Reversibility | 10 | This changes local JSON/session fixtures and wire input, but pre-launch recovery does not require supported coexistence. |
| Maintainability for one person | 18 | `legacy.py` makes one concept have decoder, subclass, property and serializer branches. |
| Reuse of patterns/dependencies | 10 | Pydantic models, PAT-ARCH-021 ownership and PAT-SPEC-001 cleanup guards already exist. |
| Fun / learning value | 3 | Focused typed-model cleanup is useful; migration infrastructure is not the requirement. |
| Performance / scalability | 2 | All options operate on small in-process Pydantic documents. |
| Security hardening | 2 | Strict rejection is sane boundary validation, not a new security program. |
| Mechanical behavior preservation | 17 | Spending, recharge, resolution and atomic commit behavior must remain unchanged. |
| Canonical boundary integrity | 20 | Old and new forms must not coexist in validation, wire output or persistence. |

## Considered Options

1. **Strict canonical cutover.** Replace callers, fixtures, session/API inputs
   and persisted JSON fixtures with canonical typed documents; reject old
   documents; remove all decoders, legacy subclasses, serializers and properties.
2. **One-off development-data converter.** Add a run-once offline converter for
   old local/fixture JSON, while keeping runtime models canonical and strict.
3. **Status quo compatibility boundaries.** Retain `legacy.py`, dual constructors
   and serializers, changing only selected in-process types.

## Rubric Scoring

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity 18 | 4 — reuses the existing canonical Pydantic submodels and deletes one compatibility module | 3 — adds a separate conversion utility and invocation workflow | 4 — preserves the existing files, but leaves `actors.py` validators and serializers |
| Reversibility 10 | 3 — old local JSON must be regenerated, which is acceptable before launch | 4 — the converter can transform an export before runtime | 5 — runtime reads and writes both current shapes |
| Maintainability 18 | 5 — typed resolution has one field model and no `Any`-projecting legacy helper | 4 — runtime stays canonical, but conversion rules require maintenance | 1 — `legacy.py` plus model private state and overridden equality remain live |
| Reuse 10 | 5 — directly uses Character submodels, `PersistentResourceState` and PAT-SPEC-001 | 4 — also uses current models but adds project-specific conversion | 2 — bypasses REQ-0062 and PAT-ARCH-026's one-shape direction |
| Fun 3 | 4 — bounded model and caller cleanup | 3 — mostly migration utility work | 2 — extends compatibility branches |
| Performance 2 | 5 — removes validation/serialization indirection | 4 — conversion is offline; runtime is still canonical | 3 — legacy projections execute on routine model serialization |
| Security 2 | 4 — canonical models reject unexpected old fields | 4 — runtime validation is equally strict | 2 — multiple accepted spell/resource forms widen boundary validation |
| Behavior preservation 17 | 4 — tests can preserve spending, recharge, actor ownership and atomic commits while changing only contracts | 4 — behavior can be preserved through converted inputs | 5 — observable legacy wire/storage behavior remains unchanged |
| Boundary integrity 20 | 5 — old JSON, wire and stored forms are unrepresentable in runtime models | 4 — old forms survive only in temporary tooling, not runtime | 1 — old forms remain deliberately supported |
| **Weighted Total** | **88.0** | **75.8** | **56.2** |

## Decision Outcome

Choose option 1. One strict canonical action-economy model owns mechanics
in-process, on the API boundary and in persisted JSON. `Character` economy
submodels, `NPCProfile`, `PersistentResourceState`, spell slots/spells, and
proficiency/skill fields are direct typed fields. Old count/resource
dictionaries, alias fields, compatibility subclasses, equality/index behavior,
projection serializers, compatibility properties and service call shims are
removed rather than moved. Invalid old documents fail normal typed validation.

This intentionally does not retain the external-shape behavior accepted as an
implementation allowance in ADR-0047: REQ-0072 and REQ-0062 explicitly prioritize
the strict pre-launch cutover. The trade-off is requiring current local data,
fixtures and callers to be regenerated or edited as canonical JSON instead of
continuing to run old documents.

## Consequences

- Positive: there is one validated resource, spellcasting, proficiency and actor
  shape across model, API and persistence boundaries.
- Positive: `legacy.py`, compatibility projections and alternate constructor
  names cannot silently diverge from mechanics.
- Positive: character/NPC ownership, copy-first execution and atomic commit remain
  unchanged from ADR-0047/PAT-ARCH-021.
- Negative: existing local databases or clients using the old shape must be
  reset or updated; they receive no runtime fallback.
- Follow-up: the spec must inventory named legacy exports and callers first,
  then add focused structural checks and behavior characterizations per
  PAT-SPEC-001 before production deletion. Work must remain within the requested
  model, caller, fixture, API, session and persistence surfaces.

## Pattern Impact

Uses accepted PAT-ARCH-008 and PAT-SPEC-001, and proposed PAT-ARCH-021 and
PAT-ARCH-026. No accepted pattern is changed and no new pattern is required.
PAT-ARCH-021/PAT-ARCH-026 remain `proposed` pending human sign-off.

## Human Signoff

Human signoff: accepted for execution (2026-12-11).
