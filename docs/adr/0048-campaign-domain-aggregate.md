---
id: ADR-0048
status: proposed
date: 2026-12-11
requirement: REQ-0069
supersedes: null
superseded_by: null
---

# Campaign Domain Aggregate

## Context

REQ-0069 requests the first Campaign domain model without persistence, API,
service, or behavior work. The current domain already has a mutable
`Character` and `Party`; `Party` owns `PartyMember` character references,
membership, marching order and shared treasure in
`app/models/party/party.py`. `Character` owns its typed submodels in
`app/models/character/`. Campaign setup is presently only a session transport
projection (`CampaignSetupIn`) and stored as prompt/entity links, not a domain
aggregate.

An ADR is required because direct composition and referenced/normalized
association are genuinely viable shapes, and this choice establishes the
ownership boundary that later persistence and APIs will consume. The existing
PAT-ARCH-026 direction favors canonical typed shapes at the domain owner.

## Decision Drivers

Scores are 1–5; weighted total = sum(weight × score / 5).

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 15 | This is a starting in-memory model, not a storage or workflow feature. |
| Reversibility | 12 | No migration is needed now, but the serialized shape may become an API/persistence input later. |
| Maintainability for one person | 14 | Membership and character ownership must remain obvious and local. |
| Reuse of patterns/dependencies | 12 | Pydantic v2, `MutableDomainModel`, `Character` and `Party` already exist. |
| Fun / learning value | 4 | Focused aggregate modeling is useful; infrastructure would be premature. |
| Performance / scalability | 2 | Campaign and party graphs are small and have no scale target. |
| Security hardening | 1 | No new route, trust boundary or sensitive workflow is requested. |
| Domain ownership / non-duplication | 20 | Campaign must not acquire copies of character or party fields. |
| Validation and testability | 14 | Identity, association, JSON state and closed models must fail predictably. |
| Scope and extension safety | 6 | Extensibility must not become speculative campaign behavior. |

## Considered Options

1. **Composed campaign aggregate:** `Campaign` owns campaign identity and a
   typed state envelope, and directly composes one existing `Party`.
2. **Referenced campaign aggregate:** `Campaign` stores a `party_id`; a later
   service or repository resolves `Party` when needed.
3. **Duplicated member aggregate:** `Campaign` independently stores character
   ids/summaries and duplicates Party-like membership and party fields.

## Rubric Scoring

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity 15 | 4 — one model file composes the existing model | 3 — needs a resolver boundary that does not yet exist | 4 — a standalone collection is easy initially |
| Reversibility 12 | 4 — direct Pydantic round trips are local and not persisted yet | 5 — an id leaves association storage least constrained | 4 — still a new, easily changed pre-launch model |
| Maintainability 14 | 5 — Party remains the sole membership owner | 4 — ownership is clear, but association validity becomes a separate concern | 2 — `Party` and `Campaign` can drift on members/treasure/order |
| Reuse 12 | 5 — uses `Party`, `PartyMember`, `MutableDomainModel` and Pydantic | 4 — reuses only the identifier, not the live Party shape | 1 — rebuilds fields already present in `party.py` |
| Fun 4 | 3 — small domain composition with meaningful invariants | 4 — repository modeling is interesting but unrequired | 2 — mostly re-implements existing work |
| Performance 2 | 5 — in-process nested validation only | 4 — requires a later lookup if Party is needed | 5 — no lookup |
| Security 1 | 3 — no new trust boundary | 3 — no new trust boundary | 3 — no new trust boundary |
| Ownership 20 | 5 — Campaign/Party/Character each retain one clear owner | 4 — Party owns members, but Campaign cannot expose a validated Party by itself | 1 — duplicates Party concepts and can diverge from Character-owned data |
| Validation 14 | 5 — nested Party validation and typed state run on construction and assignment | 4 — validates an id but cannot validate the referenced Party in the model | 3 — requires parallel membership validators and snapshot rules |
| Scope 6 | 4 — state is an extension envelope; no services or game behavior are added | 5 — reference storage is minimal but postpones the model association | 3 — adds another membership vocabulary without an approved need |
| **Weighted Total** | **91.4** | **80.4** | **49.8** |

## Decision Outcome

Choose option 1. Add `Campaign` under `app/models/campaign/` and export it from
`app.models`. It MUST inherit `MutableDomainModel`, follow the existing closed,
assignment-validating Pydantic convention, and provide a generated bounded
identifier plus a bounded required-or-defaulted display name consistent with
`Party`.

`Campaign.party` MUST be the existing `Party` type (defaulted with
`default_factory`). Campaign code MUST NOT copy `PartyMember`, character
identity, membership lists, marching order or treasure. `Party` retains
ownership of membership and association to character identifiers; `Character`
retains ownership of character data. A Campaign may expose Party behavior
through the composed object, but MUST NOT add forwarding mutation methods in
this work.

Add a dedicated `CampaignState` model rather than an untyped field. For this
starting scope it is only a closed JSON-valued extension envelope, validated by
Pydantic, with no lifecycle, combat, world, prompt or persistence semantics.
Do not use `dict[str, Any]`, allow arbitrary model extras, or invent concrete
state keys before a requirement names them.

The Spec Writer MUST split implementation into self-contained, test-first
Python work packages: (1) Campaign/State model and package exports, (2) focused
construction, assignment, round-trip, nested Party reuse and unknown-field
tests, and (3) a mechanical import/export smoke check if the package requires
one. No package may add a route, repository, migration, campaign service,
session linkage, prompt behavior, or speculative mutation workflow. Character
and Party fields are evidence that the nested model is reused; they are not to
be re-specified as Campaign fields.

The trade-off is a nested serialized shape. That is preferable here because no
Campaign repository exists to resolve or validate a `party_id`, while the
current Pydantic aggregate can enforce ownership and validation immediately.

## Consequences

- Positive: campaign membership behavior stays in `Party`; character shape stays
  in `Character`.
- Positive: Pydantic catches invalid campaign, party and state values without
  introducing a service boundary.
- Negative: future persistence must intentionally decide how to store the nested
  Party; it is not defined by this decision.
- Follow-up: tests characterize JSON validation, model round trips, extra-field
  rejection and delegation to the existing Party methods.

## Pattern Impact

Use proposed PAT-ARCH-026 for canonical domain ownership. Use accepted
PAT-ARCH-005's Pydantic/closed-contract convention as domain guidance and
PAT-ARCH-008 only if later persistence is approved; neither pattern is changed.
No new pattern is needed because REQ-0069 applies the existing canonical-shape
pattern to one aggregate rather than establishing a second reusable convention.
