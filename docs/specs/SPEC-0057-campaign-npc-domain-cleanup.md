---
id: SPEC-0057
requirement: REQ-0069
adr: ADR-0048
status: draft
date: 2026-12-11
---

# Campaign NPC domain cleanup

## 1. Requirement

[REQ-0069](../requirements/LOG.md#req-0069). Architecture:
[ADR-0048](../adr/0048-campaign-domain-aggregate.md).

- This follow-up owns only the in-memory Python campaign/NPC domain shape;
  source NPC content remains outside `CampaignNpc`.
- A campaign NPC is one campaign-specific record associated with a required
  source-NPC identifier; it carries context and state, not a copied source
  name, aliases, description, profile or stats.
- `CampaignNpcStatus` and any campaign asset reference are closed typed
  domain models/vocabularies, with independent collection defaults.
- Campaign NPC and source-NPC identifiers are unique within one Campaign;
  campaign-owned association collections reject duplicates and invalid refs.
- Public campaign types are available from both campaign and root model
  package exports. No new ADR or pattern change is required.

## 2. Test Spec

Run the focused tests offline with pytest. Add the tests before production
changes. Observe Pydantic construction, assignment, JSON round trips,
validation and import identity; do not use stores, routes, services or schemas.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Construct two `CampaignNpc` values with only `source_npc_id` and inspect defaults | Each receives an id at most 64 characters, status `unintroduced`, independent `known_by_party`, `relationships` and `secrets` lists, and no source-owned content fields | `tests/test_campaign_npc_model.py` |
| T-1.2 | Construct with every defined status and with invalid/blank status values | Exactly `unintroduced`, `active`, `missing`, `transformed`, `dead` and `retired` validate as `CampaignNpcStatus`; unknown strings and invalid assignment raise `ValidationError` | `tests/test_campaign_npc_model.py` |
| T-1.3 | Construct and round-trip a `CampaignNpc` and `CampaignAssetRef` through JSON | All campaign-specific values, enum values and typed asset references survive; restored references are `CampaignAssetRef`, not dictionaries, and no source data is embedded or required | `tests/test_campaign_npc_model.py` |
| T-1.4 | Construct or assign blank, whitespace-only and overlong `source_npc_id` or asset-ref ids, duplicate `known_by_party` values, or an NPC asset reference to the same `source_npc_id` | `ValidationError` reports the violated field/invariant; non-empty valid values are stripped and accepted | `tests/test_campaign_npc_model.py` |
| T-1.5 | Construct and assign Campaign NPC collections with duplicate `CampaignNpc.id` values or duplicate `source_npc_id` values; add a valid distinct pair | Duplicate campaign and source associations fail at the Campaign boundary, while distinct records and independent `Campaign.npcs` defaults succeed | `tests/test_campaign_npc_model.py` |
| T-1.6 | Supply `known_by_party` values outside the composed Party and duplicate relationship references | Campaign validation rejects unknown party member ids and duplicate `(kind, id)` references, while the same relationships in independent NPCs remain allowed | `tests/test_campaign_npc_model.py` |
| T-1.7 | Import public types from both `app.models.campaign` and `app.models` | `Campaign`, `CampaignState`, `CampaignNpc`, `CampaignNpcStatus` and `CampaignAssetRef` resolve to the same class objects on both paths, with no compatibility aliases or duplicate classes | `tests/test_campaign_npc_model.py` |

## 3. Work Packages

### WP-1: Complete the typed Campaign NPC domain boundary
- **Code-writer:** Python Developer
- **Files:** `app/models/campaign/campaign_npc.py`,
  `app/models/campaign/campaign.py`,
  `app/models/campaign/__init__.py`, `app/models/__init__.py`,
  `tests/test_campaign_npc_model.py`.
- **Inputs:** `MutableDomainModel` provides closed models, assignment
  validation and whitespace stripping. `new_domain_id` supplies bounded
  prefixed ids. `EntityKind` is the existing closed source-asset kind
  vocabulary. `Campaign` already directly composes the canonical `Party`.
  Existing draft fields may remain only when they are campaign-specific:
  `role_in_campaign`, disposition, party knowledge, relationships, secrets and
  campaign/player notes.
- **Outputs:** Make `CampaignNpcStatus` a public `StrEnum` with the six values
  named in T-1.2. Define a closed public `CampaignAssetRef` with
  `kind: EntityKind` and `id: str` bounded to 1–64 characters. The id
  identifies the referenced source asset, not a Campaign-local model.
  Complete `CampaignNpc` as a usable
  `MutableDomainModel`: generated id, required bounded `source_npc_id`, typed
  status, campaign-specific scalar/context fields, and independent factories
  for all list collections. Remove any unresolved forward reference and any
  field that copies source-NPC-owned identity, narrative, mechanics or profile
  data. Add local validation for unique stripped `known_by_party` ids, unique
  relationship `(kind, id)` pairs, and rejection of an NPC relationship whose
  id equals `source_npc_id`. Add Campaign-level validation for unique NPC ids,
  unique source associations, and `known_by_party` ids belonging to
  `Campaign.party.member_ids`; preserve Pydantic assignment validation on the
  `npcs` field. Export every public campaign type through both package
  surfaces. Implement T-1.1–T-1.7 test-first.
- **Acceptance criteria:** The expected outcomes in this package's Test Spec
  subsection pass. `CampaignNpc` can be constructed and round-tripped without
  any store or source-object lookup, but source association is always explicit
  and required. Source name/aliases/description/notes, mechanics, stats and
  NPCProfile are absent from `CampaignNpc`; campaign notes and role are the
  only named narrative overlays. `CampaignAssetRef` is the sole representation
  of relationship references. Campaign rejects duplicate record/source
  associations and invalid party-knowledge references on validation and
  assignment. Collection defaults do not share mutable state. Exports contain
  one canonical class per type. No persistence, route, schema, service,
  repository, migration, prompt or production-hardening work is added.
- **Patterns used/created:** Proposed PAT-ARCH-026 applied unchanged;
  accepted PAT-ARCH-005 Pydantic-v2/closed-contract guidance applied; none
  created.

## 4. Other Details (at most ten lines)
- **Risks:** A copied display/source field could drift from the canonical NPC; mutating a nested list in place is not parent-validated by Pydantic.
- **Rollback plan:** Revert the five scoped model/export/test files; no data migration or runtime wiring rollback is needed.
- **Patterns applied/created:** Proposed PAT-ARCH-026 and accepted PAT-ARCH-005 applied unchanged; no additions or status changes.
- **Non-goals:** Persistence, routes, API schemas, services, repositories, migrations, lookups/resolution, prompts, UI, lifecycle behavior, combat and production hardening.
