---
id: SPEC-0058
requirement: REQ-0070
adr: ADR-0047
status: draft
date: 2026-12-11
---

# Package the action-economy models

## 1. Requirement

[REQ-0070](../requirements/LOG.md#req-0070). Governing architecture:
[ADR-0047](../adr/0047-canonical-action-economy-actor-resource-boundaries.md)
(proposed); no new ADR is required.

- Replace the `app/models/action_economy.py` module with a package containing
  `state.py`, `resources.py`, `actors.py`, `legacy.py` and `__init__.py`.
- Preserve every current `app.models.action_economy` import and `__all__` name:
  `EconomyCombatStats`, `FiniteActionEconomy`, `MovementState`, `NPCProfile`,
  `ParticipantEconomyState`, `PersistentEconomyProfile`, `PersistentResource`,
  `PersistentResourceState`, `PlanProgress`, `ResolvedActor`, `Ruleset`, and
  `project_legacy_economy_profile`.
- Characterize public exports, accepted validation inputs, error classes/messages,
  serialized shapes and `PersistentResource` compatibility before moving code.
- Keep legacy dictionary/integer validation and projection in `legacy.py` or an
  explicit external/persistence boundary. Do not add compatibility aliases to
  canonical models; any removal needs caller coverage and human sign-off.
- Preserve observable behavior, avoid an import cycle through
  `app.models.character`, and use focused tests because unrelated campaign-model
  import errors currently block the full Python suite.

## 2. Test Spec

Tests are test-first and run offline. Each package adds or updates its listed tests
before production edits. Focused action-economy tests take precedence over the
known unrelated full-pytest campaign-model collection/import blocker; the final
run must attempt pytest and record that blocker without attributing it to this
refactor.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Snapshot the current package-level public surface | The exact twelve `__all__` names are importable from `app.models.action_economy`, have the characterized object kinds and remain stable across direct and wildcard imports | `tests/test_action_economy_package.py` |
| T-1.2 | Validate all currently supported model inputs | State alias spellings, progress bounds, resource dictionaries/integers, profile dictionaries, actor documents and invalid `extra` fields produce the same value, mutation behavior and validation error class/message | `tests/test_action_economy_package.py`, `tests/test_action_economy_models.py`, `tests/test_action_economy_legacy.py` |
| T-1.3 | Round-trip representative Character, encounter/NPC and portable documents | Canonical fields and characterized legacy fields, nested resource dictionaries, spell slots and `model_dump(mode="json")` shapes remain byte-for-byte equivalent at the JSON-value level | `tests/test_action_economy_package.py`, `tests/test_action_economy_legacy.py` |
| T-1.4 | Exercise `PersistentResource` compatibility and failures | Integer construction/equality, `current`/`uses_remaining`/`max`/`max_uses` access, spend/recharge and over-maximum or exhausted errors retain their current observable behavior | `tests/test_action_economy_package.py`, `tests/test_action_economy_resources.py` |
| T-1.5 | Record a named compatibility inventory with caller evidence | Every public alias/legacy shape is classified retained-boundary or removable, and no removal is enabled without a matching safe-caller test and sign-off | `tests/test_action_economy_package.py`, `tests/test_action_economy_cleanup.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Import each required submodule and every public root export | `state.py`, `resources.py`, `actors.py`, `legacy.py` and `__init__.py` exist; root imports expose the exact characterized names, and no required module is missing | `tests/test_action_economy_package.py` |
| T-2.2 | Import `Character`, `EncounterState`, the character package and action-economy consumers in adversarial order | All imports succeed in clean processes with no partially initialized module or runtime `Character` cycle | `tests/test_action_economy_package.py` |
| T-2.3 | Run the existing action-economy model, legacy, resource and resolution suites after the move | Validation values, error outcomes, model dumps, copy-first mutations and actor resolution are unchanged | `tests/test_action_economy_models.py`, `tests/test_action_economy_legacy.py`, `tests/test_action_economy_resources.py`, `tests/test_action_economy_resolutions.py` |
| T-2.4 | Inspect source layout | `app/models/action_economy.py` is absent; state/resource/actor types and compatibility helpers are in their intended modules; canonical helpers are not duplicated across modules | `tests/test_action_economy_package.py`, `tests/test_patterns.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Validate legacy profiles only through named boundary entry points | Legacy dictionaries, integer charges, old spell/proficiency/check shapes and external projections behave as characterized, while pure consumers receive typed current models | `tests/test_action_economy_legacy.py`, `tests/test_action_economy_package.py` |
| T-3.2 | Scan production imports for removed or added compatibility behavior | No canonical state/resource/actor class gains an alias; legacy coercion/projector symbols occur only in `legacy.py` or explicit Character/encounter boundary code | `tests/test_action_economy_cleanup.py`, `tests/test_patterns.py` |
| T-3.3 | Parameterize every migrated caller of a signed-off removable compatibility spelling | The caller uses the canonical shape and retains the same model value, serialization and mechanics; no untested caller loses a supported input | `tests/test_action_economy_cleanup.py`, relevant existing action-economy caller test |
| T-3.4 | Re-run compatibility cases not signed off for removal | Every retained boundary form keeps its characterized validation, projection, errors and `PersistentResource` behavior | `tests/test_action_economy_resources.py`, `tests/test_action_economy_legacy.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Run the named focused Python suites | All action-economy model, cleanup, actor, store, executor, transition, resource and package tests pass | Focused action-economy files in `tests/` |
| T-4.2 | Inspect the package with AST/text checks | The required module inventory, exact `__all__`, acyclic imports and boundary-only legacy handling pass; old `action_economy.py` is not recreated | `tests/test_action_economy_package.py`, `tests/test_patterns.py` |
| T-4.3 | Attempt the full Python suite | A pass is accepted; otherwise the known unrelated campaign-model import/collection blocker is recorded with the focused passing evidence, and no new action-economy failure is hidden | `pytest` and the implementation handoff record |
| T-4.4 | Verify human gates against the approval record | Package extraction is not accepted without split sign-off; compatibility behavior is removed only for the explicitly approved inventory and otherwise remains covered at a boundary | `tests/test_action_economy_cleanup.py`, implementation handoff record |

## 3. Work Packages

### WP-1: Characterize the public and legacy model boundary
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_package.py` (new),
  `tests/test_action_economy_models.py`, `tests/test_action_economy_legacy.py`,
  `tests/test_action_economy_resources.py`, `tests/test_action_economy_cleanup.py`.
- **Inputs:** Current `app/models/action_economy.py` is the baseline. Existing
  callers are the direct imports in `app/` plus the existing action-economy
  suites. ADR-0047 defines the canonical/boundary distinction. Production code
  is not edited by this package.
- **Outputs:** A test-first characterization of the twelve root exports, required
  package inventory, accepted alias/legacy inputs, JSON shapes, errors, copy
  semantics and `PersistentResource` compatibility. The cleanup inventory names
  each retained boundary and each candidate removal with caller coverage.
- **Acceptance criteria:** T-1.1–T-1.5 pass against the pre-refactor module.
  Characterization uses observable public behavior rather than private helper
  implementation. Any unsupported or ambiguous current shape is recorded as
  retained, not silently broadened or removed.
- **Patterns used/created:** PAT-SPEC-001 (proposed) applied; PAT-ARCH-026
  (proposed) applied; no pattern created.

### WP-2: Split the module into cohesive package modules
- **Code-writer:** Python Developer
- **Files:** `app/models/action_economy.py` (remove),
  `app/models/action_economy/__init__.py` (new),
  `app/models/action_economy/state.py` (new),
  `app/models/action_economy/resources.py` (new),
  `app/models/action_economy/actors.py` (new),
  `app/models/action_economy/legacy.py` (new),
  `tests/test_action_economy_package.py`, `tests/test_patterns.py`.
- **Inputs:** The characterization from WP-1 defines the observable baseline.
  The approved package split maps transient state and `Ruleset` to `state.py`;
  combat/resources to `resources.py`; actor/profile/economy aggregate types to
  `actors.py`; legacy validation/projection helpers to `legacy.py`; public exports
  to `__init__.py`. Approval of this exact split is a required gate.
- **Outputs:** The old module is replaced by the five-file package. `__init__.py`
  reproduces the prior `__all__` and import paths. Runtime actor typing uses
  `TYPE_CHECKING`/deferred annotations where needed, so loading either
  `app.models.character` or the package cannot re-enter a partially initialized
  module.
- **Acceptance criteria:** T-2.1–T-2.4 pass. Every characterized behavior,
  validation result, error, alias, serializer output and copied model value is
  unchanged. Root object identities are stable within the package; direct
  submodule imports are additive, but callers continue to use the preserved
  root surface. No production behavior outside this module package changes.
- **Patterns used/created:** PAT-SPEC-001 and proposed PAT-ARCH-026 applied;
  no pattern created.

### WP-3: Confine compatibility at boundaries and migrate proven callers
- **Code-writer:** Python Developer
- **Files:** `app/models/action_economy/legacy.py`,
  `app/models/action_economy/resources.py`,
  `app/models/action_economy/actors.py`,
  `app/models/action_economy/__init__.py`,
  `app/models/character/character.py`, `app/models/encounter.py`,
  `tests/test_action_economy_legacy.py`, `tests/test_action_economy_resources.py`,
  `tests/test_action_economy_cleanup.py`, `tests/test_patterns.py`, plus only the
  named caller files approved by the compatibility inventory.
- **Inputs:** The package split passes its characterization. The inventory
  distinguishes external/persistence inputs from internal construction. A human
  has explicitly approved the package split and the exact compatibility removals;
  absent approval, no removal is performed and all boundary forms are retained.
- **Outputs:** `legacy.py` exclusively owns legacy economy-profile validation,
  dictionary/integer resource coercion, and external/projection helpers.
  Canonical state/resource/actor types expose current typed shapes and acquire no
  new aliases. Approved internal callers construct typed canonical resources or
  call a named boundary decoder; every other external form continues through the
  tested boundary.
- **Acceptance criteria:** T-3.1–T-3.4 pass. Pure resolution/service logic receives
  typed objects and contains no legacy dictionary/integer branching.
  Characterized API, receipt, session, encounter, portable and model-dump shapes
  do not change. A compatibility spelling is removed only if all callers are
  enumerated, canonicalized and covered; otherwise it is retained in `legacy.py`
  or the explicit Character/encounter boundary.
- **Patterns used/created:** Proposed PAT-ARCH-021/026 and PAT-SPEC-001 applied;
  no pattern created.

### WP-4: Verify package structure and gated sign-off
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_package.py`,
  `tests/test_action_economy_cleanup.py`, `tests/test_patterns.py`, implementation
  handoff/record (existing project format), and no production file except a
  defect-fixing edit required by a focused failure.
- **Inputs:** The package inventory, root exports, characterization, import-cycle
  checks and optional approved caller migrations have been implemented.
  The current unrelated campaign-model full-suite blocker is known but must be
  independently recorded by the final run.
- **Outputs:** Focused structural/public-surface evidence, the result of an
  attempted full Python suite, and a sign-off record tying the exact package
  split and each compatibility removal to human approval. No unapproved removal
  or hidden full-suite failure is accepted.
- **Acceptance criteria:** T-4.1–T-4.4 pass. The focused suites report no
  action-economy regression. A full-suite campaign blocker is recorded as
  unrelated only when no action-economy-focused failure is present. The final
  report identifies the five package files, the exact `__all__`, and any retained
  or removed compatibility forms.
- **Patterns used/created:** PAT-SPEC-001 and proposed PAT-ARCH-026 applied;
  no pattern created.

## 4. Other Details (at most ten lines)
- **Risks:** Import order can trigger the `Character`/actors cycle; hidden integer
  callers or serializer differences could escape characterization; broad pytest
  failure can obscure focused regressions.
- **Rollback plan:** Revert one package at a time; restore the single
  `action_economy.py` and its unchanged serializers before any later caller
  cleanup if behavior diverges.
- **Patterns applied/created:** PAT-SPEC-001; proposed PAT-ARCH-021/026; no pattern
  created or status changed.
- **Human sign-off:** S1—approve the exact five-module split before WP-2; S2—approve
  each compatibility removal after WP-1 caller coverage. Unapproved forms remain
  retained at a named boundary.
- **Non-goals:** Rules behavior, API/receipt redesign, storage-schema change,
  new mechanics, frontend work, unrelated cleanup, campaign-model repair or
  production implementation in this spec-writing workflow.
