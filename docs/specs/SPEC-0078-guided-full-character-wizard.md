---
id: SPEC-0078
requirement: REQ-0087
adr: ADR-0059
status: accepted
date: 2026-12-13
---

# Guided full-character-sheet wizard

## 1. Requirement

[REQ-0087](../requirements/LOG.md#req-0087); accepted [ADR-0059](../adr/0059-guided-full-character-wizard.md).

- **Acceptance gate:** Human acceptance is recorded for ADR-0059 and PAT-ARCH-030.
- Use coordinated modules: one cloned canonical draft/controller owns ordered navigation and save; explicit steps own typed path edits.
- Cover every serialized `CharacterResp` field, including nested/list/map/`updated_at` fields, in sheet order; save once with the complete record and never project a partial shape.
- Use existing species and weapon reads for consequence tiles; absent consequence catalogs remain unavailable with raw canonical editing, and are never fabricated or added backend-side by this spec.
- React behavior and CSS are separate: WP-1/WP-2 are React, while WP-3 owns wizard chrome/layout/steps and WP-4 independently owns shared tile states.

## 2. Test Spec

Write tests first with Vitest/jsdom and observe failures before implementation. After each package, run `npm run test` and `npm run build` in `frontend/`. Synthetic records must use non-default values in every leaf category and prove round-trip preservation.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| WIZARD-GATE-01 | Architecture/pattern gate and declared file shape | Tests/source audit fail while either linked artifact is not human-accepted; the accepted implementation has a controller plus explicit step modules, not one monolithic creator | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |
| WIZARD-NAV-01 | Ordered steps, Previous/Next, focus, Escape, cancel and completion | Headings follow the declared sheet order, each transition retains the cloned draft, focus enters the step heading, Previous never clears data, cancel/roster/close discard edits, and save occurs only at Record/review | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |
| WIZARD-FIELDS-01 | Edit every canonical leaf through its assigned step, including list/map add-remove and timestamps | Every `CharacterResp` path in the WP-1 matrix is editable; invalid required/enum/range states block forward/save; all other paths preserve exact values and save emits one complete `Character` | `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx` |
| WIZARD-SAVE-01 | New and existing characters, validation failure, and roster integration | `newCharacter` opens as a complete draft, existing records are deep-cloned, failed validation emits no callback, one valid save emits the nested record, and the creator retains its existing select/delete/close callbacks | `frontend/src/components/character/CharacterCreator.test.tsx` |
| WIZARD-COVERAGE-01 | A reviewable field-to-step inventory versus `CharacterResp` and backend nested model fields | A source test or explicit exhaustive fixture reports zero omitted writable leaf paths, zero duplicate owners, and no flat/legacy aliases | `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx` |

### WP-2

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| TILE-SELECT-01 | Select species and weapon entries through accessible consequence tiles | Tile semantics expose id, label, summary, factual consequences and selected state; keyboard/activation patches only `identity.species_slug` or the intended equipment item; selection survives step navigation | `frontend/src/components/character/wizard/ConsequenceTile.test.tsx` |
| TILE-ADAPT-01 | Adapt existing species and weapon reads into tile facts | Species uses `character_creation_implications`; weapons use only response facts such as damage, range and properties; no generated/hardcoded consequence prose or new fetch route appears | `frontend/src/components/character/wizard/catalogAdapters.test.ts` |
| TILE-STATES-01 | Catalog loading, success, empty, failure, retry and missing backend domain | Each state is distinct and announced; supported data can be retried; unavailable domains retain the raw canonical field editor and never turn labels/suggestions into false consequences | `frontend/src/components/character/wizard/ConsequenceSelector.test.tsx` |
| TILE-CATALOG-01 | Domain fields not backed by a catalog | Lineage, class/subclass, background, alignment, feats, proficiencies, spells and other item/asset/resource choices never receive invented consequence tiles; gap-aware unavailable UI and raw editing remain usable | `frontend/src/components/character/wizard/ConsequenceSelector.test.tsx` |
| TILE-ROUNDTRIP-01 | Tile selection plus raw edits through final save | A selected catalog id and all unrelated canonical values round-trip exactly; only existing GET species/weapons APIs are called and no backend implementation is required | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |

### WP-3

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| WIZARD-CSS-01 | Wizard shell, step rail/header, footer, sheet grids and focus hooks at wide/narrow widths | Existing CSS layers render readable modal chrome and character-sheet grouping without horizontal overflow; controls remain reachable and focus/disabled states remain visible | `frontend/src/styles/character-wizard.css.test.ts` |
| WIZARD-CSS-02 | Distinct presentation for each step, roster/editor transitions and long collection/map content | Stable semantic hooks support sheet-like compact lists, wrapping labels, scrollable content and responsive reflow without inline styles or feature-specific base primitives | `frontend/src/styles/character-wizard.css.test.ts` |
| WIZARD-CSS-03 | Cascade ownership and no duplicate visual system | `index.css` imports the wizard stylesheet once in the component layer; no primitive/modal/button redefinition, `@import` in feature CSS, `!important`, or broad global selector is introduced | `frontend/src/styles/style-audit.test.ts` |

### WP-4

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| TILE-CSS-01 | Shared tile selected, hover, focus-visible, disabled and loading states | Every state is visually distinct, keyboard-operable and token-based at all supported widths; selected state is not conveyed by color alone | `frontend/src/styles/consequence-tiles.css.test.ts` |
| TILE-CSS-02 | Tile fact/summary/provenance layout and empty/error/unavailable states | Long factual text wraps, grids reflow, state messages remain readable, and unavailable content cannot look like a selectable tile | `frontend/src/styles/consequence-tiles.css.test.ts` |
| TILE-CSS-03 | Independent tile CSS ownership and cascade order | The tile stylesheet is imported once after wizard chrome and before responsive overrides; no primitive or species-browser behavior is duplicated or globally rewritten | `frontend/src/styles/style-audit.test.ts` |

## 3. Work Packages

### WP-1: Build the canonical guided wizard controller and field steps

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/CharacterCreator.tsx`, `frontend/src/components/character/CharacterCreator.test.tsx`, `frontend/src/components/character/wizard/CharacterWizard.tsx` (new), `frontend/src/components/character/wizard/characterWizardTypes.ts` (new), `frontend/src/components/character/wizard/steps/*.tsx` (new: `IdentityOriginStep`, `ProgressionStep`, `AbilitiesProficienciesStep`, `CombatResourcesStep`, `EquipmentTreasureStep`, `SpellcastingStep`, `StoryStep`, `AssetsStep`, `RecordStep`), `frontend/src/components/character/wizard/CharacterWizard.test.tsx` (new), `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx` (new).
- **Inputs:** Accepted ADR-0059/PAT-ARCH-030, the existing `CharacterResp`/`Character`, `newCharacter`, `normalizeCharacter`, roster callbacks and `CharacterCreator` entry; React 18/Vitest and dependencies stay unchanged.
- **Outputs:** One deep-cloned draft controller, ordered accessible navigation, explicit matrix-owning steps, canonical validation/save integration and focused ownership tests.
- **Field matrix (exact step ownership):**
  - **Identity & Origin:** `identity.{updated_at,species_slug,subspecies_slug,background_slug,alignment,pronouns,name,age,height,weight,eyes,skin,hair,appearance}`.
  - **Class & Progression:** `progression.{updated_at,xp,milestone_leveling,feats}` and every `classes[]` entry's `{updated_at,class_slug,subclass_slug,level,hit_die_sides,hit_dice_used}`.
  - **Abilities & Proficiencies:** `abilities.{updated_at,strength,dexterity,constitution,intelligence,wisdom,charisma}`; `proficiencies.{updated_at,saving_throws,half_skills,skills,expertise,armor,weapons,tools,languages}`; `skills.{updated_at,misc_skill_bonuses,misc_save_bonuses,passive_bonuses}`.
  - **Combat & Resources:** `ac`, `conditions`, `hit_points.{updated_at,current,maximum,temporary,hit_dice_current,hit_dice_max,death_successes,death_failures}`; all `economy_profile.{updated_at,combat_stats,resources}` leaves, where combat stats are `{updated_at,speed_walk,speed_fly,speed_swim,speed_climb,speed_burrow,armor_class,initiative_bonus,passive_perception,passive_investigation,passive_insight}` and every feature/charge resource is `{updated_at,remaining,maximum,recharge_on}`.
  - **Equipment & Treasure:** every `treasure` leaf (`updated_at`, purse timestamp/`cp/sp/ep/gp/pp`, valuables entry timestamp/`name/category/unit_value_gp/quantity/unit_weight_lb/appraised/notes/location`, `coin_weight_divisor`); every `inventory`/equipment/collection item leaf. Shared item fields are `{updated_at,id,item_slug,name,quantity,unit_weight_lb,unit_value_gp,rarity,magical,requires_attunement,attuned,container_id,notes}`; add weapon `{weapon_slug,equipped_slot,damage_dice,damage_type,versatile_dice,weapon_properties,range_normal,range_long,attack_bonus,damage_bonus}`, armor `{armor_slug,armor_category,equipped,base_ac,ac_bonus,min_strength,stealth_disadvantage}`, wondrous `{equipped_slot,max_charges,charges_remaining,recharge_formula,ac_bonus}`, consumable `{consumable_category,effect_summary,heal_dice,spell_slug}`, quest `{quest_slug,origin_location,is_key_item,revealed_lore,handed_over_to}`, and container `{updated_at,id,item_slug,name,tare_weight_lb,capacity_lb,weight_reduction_factor,notes}`; include `inventory.updated_at`, `equipment.{updated_at,max_attuned_items}`, and all five item collections.
  - **Spellcasting:** `spellcasting.updated_at`, `spellcasting_ability`, `slots[]` and `pact_slots` with `{updated_at,slot_level,max_slots,used_slots}`, `spells[]` with `{updated_at,spell_slug,prepared,always_prepared}`, `dc_bonus`, `attack_bonus`.
  - **Story:** `identity.{personality_traits,ideals,bonds,flaws,backstory}` and `notes`.
  - **Assets:** every mount/vehicle `{updated_at,id,name,kind,creature_slug,armor_class,max_hp,current_hp,speed_ft,carrying_capacity_lb,crew_required,passenger_capacity,stabled_location,notes}`; every stronghold `{updated_at,id,name,asset_type,location,treasury,upkeep_gp_per_tenday,facilities,retainers,notes}`, where treasury repeats all Treasure fields in Equipment & Treasure, facility is `{updated_at,id,name,facility_type,tier,operational,notes}`, and retainer is `{updated_at,id,name,role,wage_gp_per_day,loyalty,notes}`.
  - **Record:** top-level `{updated_at,id,ruleset}`.
- **Acceptance criteria:** The ordered headings are Identity & Origin, Class & Progression, Abilities & Proficiencies, Combat & Resources, Equipment & Treasure, Spellcasting, Story, Assets, Record. Each matrix path has exactly one writable owner, including add/remove for lists/maps, and a visible editable representation for timestamps and wire identifiers rather than silently hiding them. Steps patch immutable nested paths in the same cloned object and preserve all unowned values. Forward/save validation uses current field bounds/enums; save emits one normalized complete object and does not call any save callback while invalid. Previous, Next, focus transfer, Escape, cancel and roster behavior are public/observable. Existing creator entry, active selection, delete and close behaviors remain. No flat alias, partial `Character`, schema form engine, generated consequence, backend file, new dependency or catalog request is introduced. Pass WIZARD-GATE-01 through WIZARD-COVERAGE-01.
- **Patterns used/created:** accepted [PAT-ARCH-030](../patterns/architecture/PAT-ARCH-030-guided-canonical-character-sheet.md), [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md) and [PAT-ARCH-026](../patterns/architecture/PAT-ARCH-026-canonical-shared-shape.md) unchanged; none created.

### WP-2: Add truthful consequence-tile selectors and catalog adapters

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/wizard/ConsequenceTile.tsx` (new), `frontend/src/components/character/wizard/ConsequenceSelector.tsx` (new), `frontend/src/components/character/wizard/catalogAdapters.ts` (new), `frontend/src/components/character/wizard/ConsequenceTile.test.tsx` (new), `frontend/src/components/character/wizard/ConsequenceSelector.test.tsx` (new), `frontend/src/components/character/wizard/catalogAdapters.test.ts` (new), the WP-1 step/controller files receiving supported selectors, and `frontend/src/lib/api.ts` (only if a typed existing-read composition helper is needed).
- **Inputs:** Accepted ADR-0059/PAT-ARCH-030; WP-1 raw-field wizard and patch callbacks; only `getSpecies` and `getWeapons`, with factual species implications and weapon stats. The eight gap tasks below exist before this package starts.
- **Outputs:** Shared accessible selectors, species/weapon adapters, distinct catalog states, and origin/equipment integration retaining raw editors.
- **Acceptance criteria:** A rendered tile always identifies the option and renders one or more consequences copied or derived from backend facts plus provenance where available; selected state is exposed semantically. Species writes only `identity.species_slug`; choosing a weapon initializes or updates the selected existing equipment-instance path from weapon facts without deleting user instance fields. No consequences are authored for a missing domain. For every other represented choice (lineage, class/subclass, background, alignment, feat, proficiency/skill/save/tool/language, spell/preparation/slot, non-weapon item, mount/vehicle, stronghold/facility/retainer, limited resource), show an explicit unavailable-catalog state when richer selection is desired and keep the raw WP-1 editor reachable. No class suggestion label, rule prose or LLM text becomes a consequence. Fetch failure and empty catalogs are distinguishable from “backend domain not represented.” Retry, keyboard use and focus are testable. No backend endpoint, dependency or data fabrication is added. Pass TILE-SELECT-01 through TILE-ROUNDTRIP-01.
- **Patterns used/created:** accepted PAT-ARCH-030; PAT-ARCH-006 unchanged for backend-truthful reference data; none created.

### WP-3: Style guided wizard chrome, responsive sheet layout and step presentation

- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/character-wizard.css` (new), `frontend/src/index.css`, `frontend/src/styles/character-wizard.css.test.ts` (new), `frontend/src/styles/style-audit.test.ts`, and `frontend/src/styles/character-creator.css` (remove/adjust only rules superseded by stable wizard hooks).
- **Inputs:** Accepted ADR-0059/PAT-ARCH-030; WP-1 semantic/style hooks. Existing tokens and cascade/component owners are authoritative.
- **Outputs:** One feature stylesheet for wizard chrome, responsive sheet grids, collections, actions and step presentation, plus source-audit tests.
- **Acceptance criteria:** Style `.character-wizard` without restyling global primitives or the playboard. Wide layouts use recognizable sheet sections; narrow layouts reflow to one column in document/step order without fixed width overflow. Navigation remains understandable at narrow widths, footer controls stay reachable in the modal scroll model, and long list/map/timestamp/decimal content wraps or scrolls locally. Use existing tokens, reduced-motion, focus-visible, disabled and selected semantics; no inline style, `!important`, duplicate `.button`/input/modal system, new dependency or behavior logic. Import once in the components layer before responsive rules. Pass WIZARD-CSS-01 through WIZARD-CSS-03.
- **Patterns used/created:** accepted PAT-ARCH-030; existing CSS ownership/cascade conventions; none created.

### WP-4: Style shared consequence-tile states

- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/consequence-tiles.css` (new), `frontend/src/index.css`, `frontend/src/styles/consequence-tiles.css.test.ts` (new), `frontend/src/styles/style-audit.test.ts`.
- **Inputs:** Accepted ADR-0059/PAT-ARCH-030; WP-2 tile/state hooks and WP-3 wizard chrome. The species browser is only a visual reference.
- **Outputs:** Independent token-based tile-state and factual-content CSS with responsive and cascade tests.
- **Acceptance criteria:** Tiles form a responsive grid and keep label, summary, consequences and provenance visually ordered. Selected state includes a non-color indicator; hover, focus-visible, disabled and loading are visibly distinct and accessible, while error/empty/unavailable messages cannot mimic actionable selection. Long factual text wraps without clipping and narrow layouts use a single column. Do not copy or globally replace species-browser selectors, restyle primitives, alter React state, add dependencies or use `!important`. Load once after wizard styles and before responsive rules. Pass TILE-CSS-01 through TILE-CSS-03.
- **Patterns used/created:** accepted PAT-ARCH-030; existing CSS component-layer ownership; none created.

## 4. Other Details (at most ten lines)

- **Acceptance gate:** Human acceptance of ADR-0059 and PAT-ARCH-030 is recorded; WP-1 through WP-4 may proceed.
- **Backlog gaps (separate tasks, not frontend implementation):** (1) species lineage/subspecies relationships/consequences; (2) classes/subclasses/level features/hit dice; (3) backgrounds/alignments/feats.
- **Backlog gaps:** (4) skill/save/tool/language/proficiency option catalogs; (5) spell catalog plus preparation/slot consequences; (6) armor/wondrous/consumable/general/quest/container catalogs and complete weapon defaults.
- **Backlog gaps:** (7) mount/vehicle and stronghold/facility/retainer catalogs; (8) limited-use feature/resource catalogs and economy constraints. WP-2 requires all eight as distinct task records.
- **Risks:** A field can be omitted in a leaf/list/map wrapper, or a missing catalog can be mistaken for an empty catalog; the exhaustive ownership and distinct-state tests are required gates.
- **Rollback plan:** Revert the four frontend packages together; no backend schema/data migration or persistent-record migration is introduced.
- **Patterns applied/created:** accepted PAT-ARCH-030; PAT-ARCH-005/PAT-ARCH-006/PAT-ARCH-026 unchanged; no pattern created.
- **Non-goals:** Backend catalogs/routes/models, backend consequence authoring, generated advice, D&D rules calculations, schema inference, new dependencies, compatibility aliases, or mobile production hardening.
