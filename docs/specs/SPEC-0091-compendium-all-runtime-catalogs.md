---
id: SPEC-0091
requirement: REQ-0102
adr: ADR-0071
status: draft
date: 2026-12-17
---

# Compendium coverage for all runtime catalogs

## 1. Requirement

REQ-0102; [requirement record](../requirements/LOG.md#req-0102). ADR:
[ADR-0071](../adr/0071-expand-compendium-to-all-runtime-catalogs.md).

- The closed Compendium catalog set is exactly `species`, `classes`, `weapons`,
  `rules`, `creatures`, `backgrounds`, `armor`, `conditions`, `feats`,
  `magicitems`, `sections`, and `spells`.
- Use the existing paged reference client, feature registry, browser state,
  navigator, and private detail-card composition.
- Preserve existing six-domain behavior and render only named, typed semantic
  fields; never expose arbitrary residual data or auxiliary datasets.
- ADR-0071 is accepted; implementation follows this test-first spec.

## 2. Test Spec

Run focused frontend Vitest files with `cd frontend && npm run test -- <paths>`.
Tests require no network access. Backend route coverage for all 12 runtime
catalogs is existing regression evidence, not a backend change in this spec.

### WP-1

- **CAT-API-01** — Exercise the six new typed API loaders across two ordered
  pages using the production fetch path; each exact
  `/api/v1/reference/<dataset>?page=N&page_size=200` request returns the full
  ordered catalog without truncation. File: `frontend/src/shared/lib/api.test.ts`.
- **CAT-API-02** — Exercise HTTP failure and malformed later-page metadata for
  new loaders; the promise rejects with an actionable error and never resolves
  partial entries. File: `frontend/src/shared/lib/api.test.ts`.
- **CAT-UI-01** — Exercise domain controls, single-domain loading, name/id
  search, selection, and retry for all additions; exactly 12 domains appear,
  only the selected loader runs, the selected entry is reachable, and failures
  show an alert with Retry rather than partial results. File:
  `frontend/src/features/compendium-browser/Compendium.test.tsx`.
- **CAT-PATH-01** — Exercise rendered Compendium with the real API module and
  stubbed `fetch`; a matching catalog page sequence makes a final-page entry
  searchable/selectable, while a failed response produces the existing error
  state. File:
  `frontend/src/features/compendium-browser/Compendium.catalog-path.test.tsx`.
- **CAT-STRUCT-01** — Exercise structural invariants; registry keys equal the
  exact 12-name allowlist, feature-barrel ownership remains intact, and no
  auxiliary dataset is registered. File:
  `frontend/src/features/compendium-browser/compendium.structure.test.ts`.

### WP-2

- **CAT-DETAIL-ARMOR-01** — Exercise category, base AC, dexterity adjustment
  and cap, strength requirement, and stealth disadvantage; meaningful available
  values render with labels, absent optional values do not produce placeholders,
  and residual data is not rendered. File:
  `frontend/src/features/compendium-browser/components/Compendium.armor-conditions-feats.test.tsx`.
- **CAT-DETAIL-CONDITION-01** — Exercise condition with description and empty
  description; readable content renders and empty text is omitted. Same test file.
- **CAT-DETAIL-FEAT-01** — Exercise feat type, prerequisite, description, and
  named benefits; available benefits render as readable content and empty
  benefit lists omit the section. Same test file.
- **CAT-DETAIL-REGRESSION-01** — Exercise the six existing detail presenters
  after dispatch changes; established facts remain visible and no existing
  domain is routed to a new presenter. File:
  `frontend/src/features/compendium-browser/Compendium.test.tsx`.

### WP-3

- **CAT-DETAIL-MAGICITEM-01** — Exercise item type, rarity, attunement
  requirement/detail, and description; boolean false is represented truthfully,
  optional values are omitted when absent, and residual data is not rendered.
  File:
  `frontend/src/features/compendium-browser/components/Compendium.magicitems-sections-spells.test.tsx`.
- **CAT-DETAIL-SECTION-01** — Exercise section parent and description;
  available hierarchy and prose render with domain-appropriate labels, and a
  missing parent is omitted. Same test file.
- **CAT-DETAIL-SPELL-01** — Exercise spell level/school, casting time, range,
  duration, concentration/ritual, components/material, save or attack, damage,
  classes, description, and higher-level text; supplied facts render accurately
  and absent optional facts do not show fabricated values. Same test file.
- **CAT-DETAIL-REGRESSION-02** — Exercise existing semantic cards and creature
  detail tabs after all 12 domains are wired; facts, tabs, and lazy narrative
  request remain unchanged. File:
  `frontend/src/features/compendium-browser/Compendium.test.tsx`.

## 3. Work Packages

### WP-1: Add typed loaders and register the complete catalog set

- **Code-writer:** React Developer
- **Dependencies:** None.
- **Files:** `frontend/src/types.ts`; `frontend/src/shared/lib/api.ts`;
  `frontend/src/shared/lib/api.test.ts`;
  `frontend/src/features/compendium-browser/types.ts`;
  `frontend/src/features/compendium-browser/domainRegistry.ts`;
  `frontend/src/features/compendium-browser/navigatorModel.ts`;
  `frontend/src/features/compendium-browser/navigatorModel.test.ts`;
  `frontend/src/features/compendium-browser/components/ReferenceEntryCard.tsx`;
  `frontend/src/features/compendium-browser/Compendium.test.tsx`;
  new `Compendium.catalog-path.test.tsx` and `compendium.structure.test.ts`.
- **Inputs:** Existing GET envelope is
  `{dataset,page,page_size,total,next_page,entries}`; `fetchCatalogDataset`
  validates and accumulates pages of 200. New model fields: Armor
  (`category`, `ac_base`, `ac_add_dexmod`, `ac_cap_dexmod`,
  `grants_stealth_disadvantage`, `strength_score_required`); Condition
  (`description`); Feat (`type`, `prerequisite`, `description`,
  `benefits[{name,desc,type}]`); MagicItem (`type`, `rarity`,
  `requires_attunement`, `attunement_detail`, `description`); Section
  (`parent`, `description`); Spell (`level`, `school`, `classes`,
  `casting_time`, `range`, `range_text`, `range_unit`, `duration`,
  `concentration`, `ritual`, `verbal`, `somatic`, `material`,
  `material_specified`, `saving_throw_ability`, `attack_roll`, `damage_roll`,
  `damage_types`, `description`, `higher_level`). The feature remains the
  sole owner of domain registration and browser orchestration.
- **Outputs:** Six frontend catalog types and typed `getArmor`,
  `getConditions`, `getFeats`, `getMagicItems`, `getSections`, and `getSpells`
  loaders; registry with the original six entries retained and six additions
  using canonical runtime keys; integration and structural coverage.
- **Acceptance criteria:** Register exactly the 12 canonical keys, with UI
  labels Armor, Conditions, Feats, Magic Items, Sections, and Spells. New
  loaders use the shared paged helper and preserve complete page order and
  failure behavior. Each domain uses existing navigation, search, selection,
  loading, error, and retry state; only the selected catalog is requested.
  Do not register inventories, reconciliation, source snapshots, or narrative
  and internal auxiliary data. Added domains must use the existing flat
  navigator group until their domain-specific detail presenters are delivered
  in WP-2 and WP-3. Keep the current public barrel unchanged.
- **Test-first:** First write/run WP-1 tests and observe missing-loader/registry
  failures. Require focused WP-1 tests, `cd frontend && npm run build`, then
  `scripts/quick-regression.sh --frontend`.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-006, PAT-ARCH-032; none
  created.

### WP-2: Present armor, condition, and feat details

- **Code-writer:** React Developer
- **Dependencies:** WP-1.
- **Files:** New private `ArmorDetail.tsx`, `ConditionDetail.tsx`,
  `FeatDetail.tsx`; `ReferenceEntryCard.tsx`; new
  `Compendium.armor-conditions-feats.test.tsx`; `Compendium.test.tsx`.
- **Inputs:** WP-1 provides canonical keys, types, loaders, and shared
  selection/detail frame. Armor fields are category, base AC, dexterity
  modification/cap, stealth disadvantage, and strength requirement. Condition
  has description. Feat has type, prerequisite, description, and benefits.
  Existing semantic CSS hooks and `CompendiumRichText` are available.
- **Outputs:** Three private typed detail presenters connected to the existing
  `ReferenceEntryCard`, with focused normal/absent-value tests.
- **Acceptance criteria:** Selecting armor, conditions, or feats shows
  domain-appropriate facts and readable prose. Do not invent missing values,
  show empty placeholders, or render `residual`. Preserve six existing
  presenters and keep new presenter internals private. CAT-DETAIL tests above
  define the observable gate.
- **Test-first:** Add/run WP-2 tests first. Require focused WP-2 tests plus
  `Compendium.test.tsx`, frontend build, then
  `scripts/quick-regression.sh --frontend`.
- **Patterns used/created:** PAT-ARCH-006, PAT-ARCH-031, PAT-ARCH-032; none
  created.

### WP-3: Present magic item, section, and spell details

- **Code-writer:** React Developer
- **Dependencies:** WP-1 and WP-2.
- **Files:** New private `MagicItemDetail.tsx`, `SectionDetail.tsx`,
  `SpellDetail.tsx`; `ReferenceEntryCard.tsx`; new
  `Compendium.magicitems-sections-spells.test.tsx`; `Compendium.test.tsx`.
- **Inputs:** WP-1 provides canonical keys, types, loaders, and shared frame;
  WP-2 establishes the private presenter/dispatch convention. MagicItem fields
  are type, rarity, attunement requirement/detail, and description. Section
  fields are parent and description. Spell fields include level/school,
  classes, casting time, numeric/text range and unit, duration,
  concentration/ritual, verbal/somatic/material components and material text,
  saving throw or attack, damage expression/types, description, and
  higher-level text. Existing semantic CSS hooks and `CompendiumRichText` are
  available.
- **Outputs:** Three typed presenters added to the existing dispatcher with
  tests for accurate fields and absent optional values.
- **Acceptance criteria:** Selecting magicitems, sections, or spells displays
  truthful details from the listed fields. Render false booleans accurately;
  do not fabricate optional facts; omit absent optional sections; do not render
  `residual`. Preserve all existing and WP-2 details, including creature
  canon/narrative tabs and lazy narrative loading.
- **Test-first:** Add/run WP-3 tests first. Require focused WP-3 tests plus
  `Compendium.test.tsx`, frontend build, then
  `scripts/quick-regression.sh --frontend`.
- **Patterns used/created:** PAT-ARCH-006, PAT-ARCH-031, PAT-ARCH-032; none
  created.

## 4. Other Details

- **Risks:** Incorrect optional-field rendering or a widened registry may
  expose misleading facts or auxiliary catalogs; typed fixtures and closed-set
  structural tests constrain both.
- **Rollback plan:** Revert only frontend files in an individual package;
  retain existing paging and six-domain behavior.
- **Patterns applied/created:** PAT-ARCH-005, PAT-ARCH-006, PAT-ARCH-031,
  PAT-ARCH-032 applied; no patterns created or changed.
- **Non-goals:** Backend route/model or catalog ingestion changes; new CSS;
  source snapshots, internal datasets, inventory/reconciliation or creature
  narratives as domains; feature-barrel expansion.
