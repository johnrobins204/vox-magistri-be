---
id: SPEC-0056
requirement: REQ-0069
adr: ADR-0048
status: draft
date: 2026-12-11
---

# Campaign domain model

## 1. Requirement

[REQ-0069](../requirements/LOG.md#req-0069). Architecture:
[ADR-0048](../adr/0048-campaign-domain-aggregate.md).

- `Campaign` composes one canonical `Party`; `Party` continues to own members,
  marching order and shared treasure, while `Character` owns character data.
- Campaign identity is a generated, bounded string id plus a non-empty bounded
  display name; new instances receive independent Party and state defaults.
- `CampaignState` is a closed mutable-domain extension envelope containing
  JSON values, not concrete campaign lifecycle, combat, world or prompt rules.
- Pydantic rejects invalid construction, invalid assignment and unknown fields;
  models round-trip through their Pydantic JSON form without projection code.
- Apply PAT-ARCH-026 and PAT-ARCH-005's Pydantic-v2/closed-contract guidance.
  No forwarding mutation API is added.

## 2. Test Spec

Run the focused campaign tests offline with pytest. Tests must observe public
Pydantic construction, assignment, serialization and model-export behavior;
they must not prescribe persistence, services or campaign behavior.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Construct `Campaign()` and inspect its public fields | It has a generated id of at most 64 characters, a non-empty display name of at most 120 characters, a canonical `Party`, a `CampaignState`, and the inherited timestamps; each default Party/state is independent between instances | `tests/test_campaign_model.py` |
| T-1.2 | Construct a campaign with explicit identity, Party and JSON state, then dump with `mode="json"` and validate it back | The round trip preserves identity and every supplied nested value, and `party` and `state` are restored as `Party` and `CampaignState` rather than copied dictionaries or parallel shapes | `tests/test_campaign_model.py` |
| T-1.3 | Import `Campaign` and `CampaignState` from both `app.models.campaign` and `app.models` | All four import paths succeed and resolve to the same class objects; neither package import exposes duplicate campaign classes | `tests/test_campaign_model.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Add a character id through the composed Party and serialize the Campaign | Membership remains represented only by `Party.members`; member ids, revision/snapshot data, marching order and treasure retain the existing Party shape, and Campaign declares no duplicate versions of those fields | `tests/test_campaign_validation.py` |
| T-2.2 | Construct and assign empty, whitespace-only, overlong campaign ids and names; construct malformed Party and state values | Pydantic `ValidationError` is raised at the Campaign or nested-model boundary, while valid assignment remains accepted; no custom campaign service or mutation method is required | `tests/test_campaign_validation.py` |
| T-2.3 | Validate Campaign and CampaignState inputs containing unknown fields, including unknown-field assignment | Extra keys fail on both models; valid JSON scalars, arrays and objects are accepted in the state envelope; Pydantic-rejected non-JSON values do not enter it | `tests/test_campaign_validation.py` |
| T-2.4 | Inspect the Campaign annotation and valid/invalid nested state round trips | `party` is exactly the existing `Party` type, `state` is exactly `CampaignState`, and JSON round trips preserve extension data without adding or interpreting campaign-specific keys | `tests/test_campaign_validation.py` |

## 3. Work Packages

### WP-1: Add the canonical Campaign aggregate and exports
- **Code-writer:** Python Developer
- **Files:** `app/models/campaign/__init__.py`,
  `app/models/campaign/campaign.py`, `app/models/__init__.py`,
  `tests/test_campaign_model.py`.
- **Inputs:** `app/models/base.py` supplies `MutableDomainModel`, whose
  configuration enforces assignment validation, closed models and stripped
  strings. `app/models/party/party.py` supplies the canonical `Party`; its
  existing id, name limits and default-factory style inform Campaign identity.
  [ADR-0048](../adr/0048-campaign-domain-aggregate.md) requires composition
  and a typed state envelope.
- **Outputs:** Define `CampaignState` and `Campaign` in the campaign owner
  module. Both use the existing mutable-domain convention. Campaign has
  `id`, `name`, `party` and `state` only as aggregate-level fields in addition
  to inherited `updated_at`; id is UUID-like generated text bounded to 64
  characters, name is required or defaulted but always 1–120 characters, and
  Party/state use independent `default_factory` values. State contains an
  `extensions` mapping typed with Pydantic's recursive JSON value type rather
  than `Any`; it defaults empty and defines no named gameplay keys. Export both
  classes through the campaign package and `app.models`. Add T-1.1–T-1.3
  before the production definitions.
- **Acceptance criteria:** T-1.1–T-1.3 pass. `Campaign.party` directly uses
  `Party`, `Campaign` does not copy or re-type any Party, PartyMember or
  Character field, and model validation/serialization relies on Pydantic rather
  than custom conversion helpers. No method for membership, combat, lifecycle,
  prompts, persistence, sessions or state mutation is introduced.
- **Patterns used/created:** PAT-ARCH-026, PAT-ARCH-005; none created.

### WP-2: Characterize Campaign validation and ownership boundaries
- **Code-writer:** Python Developer
- **Files:** `tests/test_campaign_validation.py`,
  `app/models/campaign/campaign.py`.
- **Inputs:** WP-1's `Campaign` and `CampaignState` classes are exported by
  `app.models`; `Party.add_member`, `PartyMember`, Party treasure and marching
  order already exist in `app/models/party/party.py`; no Character object is
  embedded by Campaign. Pydantic v2 `ValidationError` is the observable failure
  contract for field, nested-model and extra-field errors.
- **Outputs:** Add T-2.1–T-2.4 before any narrowly required correction to the
  campaign definitions. Exercise construction, assignment and JSON round trips
  for identity bounds, nested Party reuse, valid extension JSON and prohibited
  extras/non-JSON values. Keep existing Party behavior as the sole place where
  membership and marching-order operations occur.
- **Acceptance criteria:** T-2.1–T-2.4 pass. Invalid top-level and nested
  inputs fail predictably; valid assignment is validated immediately; unknown
  Campaign/State fields fail rather than being ignored; the `extensions`
  envelope accepts only Pydantic-typed JSON values and does not interpret keys.
  Campaign field annotations identify the canonical Party and CampaignState,
  and tests prove that Campaign exposes neither duplicate membership nor
  character-data fields. Any correction stays inside the two campaign model
  classes and does not add behavior elsewhere.
- **Patterns used/created:** PAT-ARCH-026, PAT-ARCH-005; none created.

## 4. Other Details (at most ten lines)
- **Risks:** A loosely typed state mapping could bypass validation; a duplicated Party field could create a second membership authority.
- **Rollback plan:** Revert the campaign package/export additions and their two focused test files; no data migration or compatibility restore is needed.
- **Patterns applied/created:** Proposed PAT-ARCH-026 and accepted PAT-ARCH-005 applied unchanged; no pattern changes or additions.
- **Non-goals:** Persistence, routes, schemas, services, repositories, migrations, session linkage, behavior/mutations, prompts, UI, lifecycle semantics and speculative state keys.
