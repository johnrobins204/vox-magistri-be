---
id: SPEC-0030
requirement: REQ-0041
adr: ADR-0025
status: draft
date: 2026-12-05
---

# Stable three-zone playboard and Game Tools refactor (spec-lite)

## 1. Requirement

[REQ-0041](../requirements/LOG.md#req-0041); [ADR-0025](../adr/0025-stable-three-zone-playboard.md).

- Persistent zone identities, accessible names, stable ids, and visible labels are
  left `Hero & Party`, center `Game Table`, and right `Game Tools`.
- The user-approved narrow priority is `Game Table`, `Hero & Party`, `Game Tools`;
  DOM/source order MUST follow it, while named desktop grid areas place the zones
  hero/table/tools without tabs, duplicates, or hidden copies.
- `Game Tools` is an intentional status/tool-launch zone, not a general second
  action surface; the encounter tracker is retained as its unique stateful
  affordance.
- Duplicate functionality: `DiceTray` die buttons, count/modifier/custom/advantage/
  disadvantage rolls all duplicate `/roll`; its weapon picker and attack action
  duplicate `/attack`, including the dedicated weapon fetch and callbacks.
- Unique functionality: `CombatTracker` owns persistent participant, initiative, HP,
  condition, turn, and hero-link state. `/encounter` only selects a creature and is
  not a replacement; roll and attack behavior MUST remain reachable through
  `Composer`/`SlashPicker` and the existing slash dispatch.

## 2. Test Spec

Focused tests MUST stay frontend/source-contract tests that do not need Ollama.
Existing backend tool tests provide slash parity and MUST remain green.

### WP-1: Zone identity and responsive order

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-1.1 | Persistent identities | Each zone has its specified stable id, accessible name, and visible heading; identities remain present independently of tracker/session/hero state | `tests/test_playboard_zones.py` |
| T-1.2 | Priority and placement | Source/accessible order is table/hero/tools; desktop named areas place hero/table/tools left/center/right; at 1080px and below, the order remains table/hero/tools with no tab or hidden copy | `tests/test_playboard_zones.py` |
| T-1.3 | Build contract | The reorganized frontend compiles without changing zone or accessibility contracts | `tests/test_playboard_zones.py` |

### WP-2: Complete right-panel deduplication

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-2.1 | Removed duplicate surface | `App` neither imports nor renders `DiceTray`; its component file and dedicated CSS are absent; no roll/attack shortcut callbacks remain | `tests/test_playboard_zones.py` |
| T-2.2 | Removed supporting wiring | `App` no longer fetches the weapon catalog solely for the tray and no dice/attack launcher is recreated in `Game Tools` | `tests/test_playboard_zones.py` |
| T-2.3 | Not hidden/redecorated | Contract inspection rejects moved, collapsed, display-hidden, renamed, or visually repurposed tray equivalents | `tests/test_playboard_zones.py` |

### WP-3: Reachability and unique Game Tools behavior

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-3.1 | Slash discovery and selection | `Composer` still fetches tools and `SlashPicker` still selects discovered `/roll` and `/attack` commands into the composer | `tests/test_playboard_zones.py` |
| T-3.2 | Roll/attack parity | Existing parser, attack, and production-graph end-to-end behavior remains green after the frontend launcher removal | `tests/test_roll.py`, `tests/test_attack_tool.py`, `tests/test_character_dice_dispatch.py` |
| T-3.3 | Unique tracker behavior | `Game Tools` retains encounter setup, participants, initiative, HP, conditions, turn advancement, end, and character synchronization; `/encounter` remains selection-only | `tests/test_playboard_zones.py` |

## 3. Work Packages

### WP-1: Establish persistent zones and user-approved responsive order

- **Files:** `frontend/src/App.tsx`, `frontend/src/components/CharacterPanel.tsx`,
  `frontend/src/components/CombatTracker.tsx`, `frontend/src/index.css`,
  `tests/test_playboard_zones.py`.
- **Inputs:** The current `App` mounts `CharacterPanel`, the narrative session view,
  and `CombatTracker`; the narrow breakpoint is 1080px; desktop widths currently
  use a three-column board.
- **Outputs:** Table-first DOM and accessible order; stable, visible
  `Hero & Party`, `Game Table`, and `Game Tools` wrappers; named desktop grid areas
  that place those identities left/center/right; narrow stacking in the approved
  priority order; focused source-contract tests.
- **Acceptance criteria:** The playboard MUST satisfy this package's Test Spec.
  Zone ids, labels, and visible headings MUST persist independently of loading,
  empty, or session state. Source order MUST be Game Table, Hero & Party, Game Tools.
  At narrow widths the same order MUST be visual; at desktop widths named grid
  areas MUST produce left Hero & Party, center Game Table, right Game Tools. Tabs,
  hidden copies, reordered inaccessible DOM, and zone repurposing are prohibited.
- **Patterns used/created:** accepted [PAT-ARCH-016](../patterns/architecture/PAT-ARCH-016-stable-semantic-playboard-zones.md).

### WP-2: Remove duplicate dice and attack launchers completely

- **Files:** `frontend/src/App.tsx`, `frontend/src/components/DiceTray.tsx`,
  `frontend/src/index.css`, `tests/test_playboard_zones.py`.
- **Inputs:** `DiceTray` provides only duplicate roll and attack entry points:
  standard/custom/advantage/disadvantage dice requests map to `/roll`; its weapon
  selection, AC input, and attack button map to `/attack`. `App` supplies a
  dedicated weapon fetch and callbacks for this component.
- **Outputs:** Delete the orphan `DiceTray` component and its dedicated styles;
  remove its import/rendering, weapon-only fetch/state, and roll/attack callbacks
  from `App`; add source-contract tests proving complete deletion.
- **Acceptance criteria:** `Game Tools` MUST contain no duplicate dice or attack
  launcher. The removed component, imports, rendering, fetch, state, callbacks, and
  dedicated style selectors MUST be absent. Moving, hiding, collapsing, renaming,
  restyling, embedding, or replacing the tray with an equivalent UI DOES NOT satisfy
  this package. Roll and attack dispatch MUST continue to enter through the
  composer's slash workflow, not a replacement shortcut. This package MUST satisfy
  its Test Spec.
- **Patterns used/created:** accepted [PAT-ARCH-016](../patterns/architecture/PAT-ARCH-016-stable-semantic-playboard-zones.md),
  [PAT-ARCH-004](../patterns/architecture/PAT-ARCH-004-slash-tools-in-worker.md).

### WP-3: Preserve slash reachability and retain only unique Game Tools behavior

- **Files:** `frontend/src/App.tsx`, `frontend/src/components/Composer.tsx`,
  `frontend/src/components/SlashPicker.tsx`, `frontend/src/components/CombatTracker.tsx`,
  `frontend/src/lib/slash.ts`, `app/intelligence/tools/roll.py`,
  `app/intelligence/tools/attack.py`, `app/intelligence/tools/encounter.py`,
  `tests/test_playboard_zones.py`, `tests/test_roll.py`, `tests/test_attack_tool.py`,
  `tests/test_character_dice_dispatch.py`.
- **Inputs:** Tool discovery supplies `roll` and `attack`; selecting a slash item
  inserts `"/name "` into the composer. The existing backend tools and tests own
  parsing and dispatch. `CombatTracker` uses encounter REST state; `/encounter`
  selects one catalog creature without creating or mutating tracker state.
- **Outputs:** Focused reachability and uniqueness assertions; unchanged slash-tool
  behavior; `CombatTracker` retained in `Game Tools` with its current setup, update,
  turn, end, and character synchronization behavior.
- **Acceptance criteria:** Existing end-to-end behavior MUST remain reachable
  through `/roll` and `/attack` in `Composer`/`SlashPicker`, with the listed
  backend tests green. `Game Tools` MUST retain the encounter tracker because it
  manages persistent state absent from `/encounter`; its existing operations MUST
  remain usable. Any additional Game Tools launcher added as part of this work
  MUST be justified as unique rather than duplicate. No slash backend, parser,
  encounter, or API contract is reimplemented. This package MUST satisfy its
  Test Spec.
- **Patterns used/created:** accepted [PAT-ARCH-016](../patterns/architecture/PAT-ARCH-016-stable-semantic-playboard-zones.md).

## 4. Other Details (at most ten lines)
- **Risks:** visual desktop placement could drift from table-first DOM; deleting tray
  wiring could disrupt the encounter tracker's independent character link.
- **Rollback plan:** revert the localized frontend/CSS/test diff; no data, transport,
  API, schema, or slash-tool migration is involved.
- **Patterns applied:** PAT-ARCH-016 (accepted), PAT-ARCH-004 (accepted).
- **Patterns created:** none.
- **Non-goals:** party-edit expansion, combat-rule changes, new combat slash commands,
  `/encounter` state management, dice/parser/backend/API/schema changes, or unrelated UI work.
