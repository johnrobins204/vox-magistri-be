---
id: SPEC-0091
requirement: REQ-0102
adr: ADR-0071
status: draft
date: 2026-12-17
---

# Compendium coverage for all runtime catalogs

## 1. Requirement
REQ-0102; [requirement record](../requirements/LOG.md#req-0102). ADR: [ADR-0071](../adr/0071-expand-compendium-to-all-runtime-catalogs.md).
- The closed Compendium catalog set is exactly: `species`, `classes`, `weapons`, `rules`, `creatures`, `backgrounds`, `armor`, `conditions`, `feats`, `magicitems`, `sections`, `spells`.
- Use the existing paged reference client, feature registry, browser state, navigator, and private detail-card composition.
- Preserve existing six-domain behavior and render only named, typed semantic fields; never expose arbitrary `residual` data or other auxiliary datasets.
- ADR-0071 is proposed. Human acceptance is required before any production implementation in these packages.

## 2. Test Spec
Run focused frontend Vitest files with `cd frontend && npm run test -- <paths>`. Tests must be written and run before their corresponding production edits; new tests must first demonstrate the missing behavior. No tests require network access. The existing production route coverage in `tests/reference/test_reference_wiring.py` verifies all 12 runtime catalog endpoints, paged envelopes, and unavailable/corrupt-catalog failures; it is regression evidence, not a backend change in this spec.

### WP-1
- **CAT-API-01** — Exercise the six new typed API loaders across two ordered pages using the production fetch path; each exact `/api/v1/reference/<dataset>?page=N&page_size=200` request returns the full ordered catalog without truncation. File: `frontend/src/shared/lib/api.test.ts`.
- **CAT-API-02** — Exercise HTTP failure and malformed later-page metadata for new loaders; the promise rejects with an actionable error and never resolves partial entries. File: `frontend/src/shared/lib/api.test.ts`.
- **CAT-UI-01** — Exercise Compendium domain controls, single-domain loading, name/id search, selection, and retry for all six additions; exactly 12 domains appear, only the selected loader runs, the selected entry is reachable, and failures show an alert with Retry rather than partial results. File: `frontend/src/features/compendium-browser/Compendium.test.tsx`.
- **CAT-PATH-01** — Exercise the rendered Compendium with the real API module and stubbed `fetch`; a matching catalog page sequence makes a final-page entry searchable/selectable, while a failed response produces the existing error state. File: `frontend/src/features/compendium-browser/Compendium.catalog-path.test.tsx`.
- **CAT-STRUCT-01** — Exercise structural invariants; registry keys equal the exact 12-name allowlist, existing feature-barrel ownership remains intact, and no auxiliary dataset is registered. File: `frontend/src/features/compendium-browser/compendium.structure.test.ts`.

### WP-2
- **CAT-DETAIL-ARMOR-01** — Exercise armor facts including category, base AC, dexterity adjustment/cap, strength requirement, and stealth disadvantage; meaningful available values render with labels, absent optional values do not produce placeholders, and residual data is not rendered. File: `frontend/src/features/compendium-browser/components/Compendium.armor-conditions-feats.test.tsx`.
- **CAT-DETAIL-CONDITION-01** — Exercise a condition with description and one with an empty description; the description is rendered as readable content and empty text is omitted. File: `frontend/src/features/compendium-browser/components/Compendium.armor-conditions-feats.test.tsx`.
- **CAT-DETAIL-FEAT-01** — Exercise feat type, prerequisite, description, and named benefits; available benefits render as readable content and empty benefit lists omit the section. File: `frontend/src/features/compendium-browser/components/Compendium.armor-conditions-feats.test.tsx`.
- **CAT-DETAIL-REGRESSION-01** — Exercise all six pre-existing detail presenters after the dispatch change; their established detail facts remain visible and no existing domain is routed to a new presenter. File: `frontend/src/features/compendium-browser/Compendium.test.tsx`.

### WP-3
- **CAT-DETAIL-MAGICITEM-01** — Exercise item type, rarity, attunement requirement/detail, and description; boolean false is represented truthfully, optional values are omitted when absent, and residual data is not rendered. File: `frontend/src/features/compendium-browser/components/Compendium.magicitems-sections-spells.test.tsx`.
- **CAT-DETAIL-SECTION-01** — Exercise section parent and description; available hierarchy and prose render with domain-appropriate labels, and a missing parent is omitted. File: `frontend/src/features/compendium-browser/components/Compendium.magicitems-sections-spells.test.tsx`.
- **CAT-DETAIL-SPELL-01** — Exercise spell level/school, casting time, range, duration, concentration/ritual, components/material, save or attack, damage, classes, description, and higher-level text; supplied facts render accurately and absent optional facts do not show fabricated values. File: `frontend/src/features/compendium-browser/components/Compendium.magicitems-sections-spells.test.tsx`.
- **CAT-DETAIL-REGRESSION-02** — Exercise the existing semantic cards and creature detail tabs after all 12 domains are wired; their existing facts, tabs, and lazy narrative request remain unchanged. File: `frontend/src/features/compendium-browser/Compendium.test.tsx`.

## 3. Work Packages

### WP-1: Add typed loaders and register the complete catalog set
- **Code-writer:** React Developer
- **Dependencies:** None.
- **Files:** `frontend/src/types.ts`; `frontend/src/shared/lib/api.ts`; `frontend/src/shared/lib/api.test.ts`; `frontend/src/features/compendium-browser/types.ts`; `frontend/src/features/compendium-browser/domainRegistry.ts`; `frontend/src/features/compendium-browser/Compendium.test.tsx`; `frontend/src/features/compendium-browser/Compendium.catalog-path.test.tsx` (new); `frontend/src/features/compendium-browser/compendium.structure.test.ts`.
- **Inputs:** The existing GET `/{dataset}` response envelope is `{dataset,page,page_size,total,next_page,entries}`; `fetchCatalogDataset` already validates and accumulates pages of 200. Runtime models for the six additions expose these typed fields: Armor (`category`, `ac_base`, `ac_add_dexmod`, `ac_cap_dexmod`, `grants_stealth_disadvantage`, `strength_score_required`); Condition (`description`); Feat (`type`, `prerequisite`, `description`, `benefits[{name,desc,type}]`); MagicItem (`type`, `rarity`, `requires_attunement`, `attunement_detail`, `description`); Section (`parent`, `description`); Spell (`level`, `school`, `classes`, `casting_time`, `range`, `range_text`, `range_unit`, `duration`, `concentration`, `ritual`, `verbal`, `somatic`, `material`, `material_specified`, `saving_throw_ability`, `attack_roll`, `damage_roll`, `damage_types`, `description`, `higher_level`). The feature remains the sole owner of domain registration and browser orchestration.
- **Outputs:** Six frontend catalog types and typed `getArmor`, `getConditions`, `getFeats`, `getMagicItems`, `getSections`, and `getSpells` loaders; a registry with the original six entries retained and six additions using canonical runtime keys; integration and structural coverage of the existing client/feature path.
- **Acceptance criteria:** Register exactly the 12 canonical keys, with UI labels Armor, Conditions, Feats, Magic Items, Sections, and Spells. The new loaders use the shared paged helper and preserve complete page order and failure behavior. Each domain uses the existing navigation, search, selection, loading, error, and retry state; only the selected catalog is requested. Do not register inventories, reconciliation, source snapshots, or narrative/internal auxiliary data. Keep the current public barrel unchanged. CAT-API-01/02, CAT-UI-01, CAT-PATH-01, and CAT-STRUCT-01 define the observable gate.
- **Test-first and acceptance gate:** Human acceptance of ADR-0071 is required before production edits. First write/run the WP-1 tests and observe the missing-loader/registry failures. Before acceptance, require the focused WP-1 Vitest files to pass, `cd frontend && npm run build`, then `scripts/quick-regression.sh --frontend`.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-006, PAT-ARCH-032; none created.

### WP-2: Present armor, condition, and feat details
- **Code-writer:** React Developer
- **Dependencies:** WP-1; use its six-domain types and registry, and implement only armor, conditions, and feats in this package.
- **Files:** `frontend/src/features/compendium-browser/components/ArmorDetail.tsx` (new); `frontend/src/features/compendium-browser/components/ConditionDetail.tsx` (new); `frontend/src/features/compendium-browser/components/FeatDetail.tsx` (new); `frontend/src/features/compendium-browser/components/ReferenceEntryCard.tsx`; `frontend/src/features/compendium-browser/components/Compendium.armor-conditions-feats.test.tsx` (new); `frontend/src/features/compendium-browser/Compendium.test.tsx`.
- **Inputs:** WP-1 provides the canonical domain keys, typed entry fields, paged loaders, and shared selection/detail frame. Armor values are category, base AC, dexterity modification and cap, stealth disadvantage, and strength requirement. Condition has a description. Feat has type, prerequisite, description, and benefits with optional names/types and descriptive text. Existing semantic CSS hooks and `CompendiumRichText` are available.
- **Outputs:** Three private typed detail presenters connected to the existing `ReferenceEntryCard`; focused render tests for normal and absent optional data.
- **Acceptance criteria:** Selecting armor, conditions, or feats in Compendium shows the corresponding record's named, domain-appropriate facts and readable prose. Do not invent missing values, show empty placeholder labels, or render `residual`. Preserve the existing six presenters' behavior and keep new presenter internals private to the feature. CAT-DETAIL-ARMOR-01, CAT-DETAIL-CONDITION-01, and CAT-DETAIL-FEAT-01 define the observable gate.
- **Test-first and acceptance gate:** Human acceptance of ADR-0071 is required before production edits. First add/run the WP-2 tests and observe their missing-presenter failures. Before acceptance, require the focused WP-2 tests plus `Compendium.test.tsx` to pass, `cd frontend && npm run build`, then `scripts/quick-regression.sh --frontend`.
- **Patterns used/created:** PAT-ARCH-006, PAT-ARCH-031, PAT-ARCH-032; none created.

### WP-3: Present magic item, section, and spell details
- **Code-writer:** React Developer
- **Dependencies:** WP-1 and WP-2; preserve WP-2's presenters and dispatcher additions while implementing only magicitems, sections, and spells.
- **Files:** `frontend/src/features/compendium-browser/components/MagicItemDetail.tsx` (new); `frontend/src/features/compendium-browser/components/SectionDetail.tsx` (new); `frontend/src/features/compendium-browser/components/SpellDetail.tsx` (new); `frontend/src/features/compendium-browser/components/ReferenceEntryCard.tsx`; `frontend/src/features/compendium-browser/components/Compendium.magicitems-sections-spells.test.tsx` (new); `frontend/src/features/compendium-browser/Compendium.test.tsx`.
- **Inputs:** WP-1 provides canonical domain keys, typed entries, loaders, and the shared detail frame. WP-2 has established the private presenter/dispatch convention; preserve its three presenters. MagicItem fields are type, rarity, attunement requirement/detail, and description. Section fields are parent and description. Spell fields include level/school, classes, casting time, numeric/text range and unit, duration, concentration/ritual, verbal/somatic/material components and material text, saving throw or attack, damage expression/types, description, and higher-level text. Existing semantic CSS hooks and `CompendiumRichText` are available.
- **Outputs:** Three private typed detail presenters added to the existing dispatcher and focused tests for accurate fields and absent optional facts.
- **Acceptance criteria:** Selecting magicitems, sections, or spells displays meaningful, truthful details from the fields listed in this package's Inputs. Render false booleans accurately; do not fabricate spell range, school, or other absent optional values; omit absent optional sections; do not render `residual`. Preserve all existing and WP-2 detail behavior, including the creature canon/narrative tabs and lazy narrative loading. CAT-DETAIL-MAGICITEM-01, CAT-DETAIL-SECTION-01, CAT-DETAIL-SPELL-01, and CAT-DETAIL-REGRESSION-02 define the observable gate.
- **Test-first and acceptance gate:** Human acceptance of ADR-0071 is required before production edits. First add/run the WP-3 tests and observe their missing-presenter failures. Before acceptance, require the focused WP-3 tests plus `Compendium.test.tsx` to pass, `cd frontend && npm run build`, then `scripts/quick-regression.sh --frontend`.
- **Patterns used/created:** PAT-ARCH-006, PAT-ARCH-031, PAT-ARCH-032; none created.

## 4. Other Details (at most ten lines)
- **Risks:** Incorrect optional-field rendering or a widened registry may expose misleading facts or auxiliary catalogs; typed fixtures and closed-set structural tests constrain both.
- **Rollback plan:** Revert only the frontend files in the individual package; retain the existing paged API and six-domain behavior.
- **Patterns applied/created:** PAT-ARCH-005, PAT-ARCH-006, PAT-ARCH-031, PAT-ARCH-032 applied; no patterns created or changed.
- **Non-goals:** Backend route/model or catalog ingestion changes; new CSS; source snapshots, internal datasets, inventory/reconciliation or creature narratives as domains; feature-barrel expansion.
