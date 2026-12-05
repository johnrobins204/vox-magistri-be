---
id: ADR-0029
status: proposed
date: 2026-12-05
requirement: REQ-0046
supersedes: null
superseded_by: null
---

# Entity cards: anchored, client-derived overlays on existing narration marks

## Context
REQ-0046 is linked in `docs/requirements/LOG.md`. `App` already loads `WorldEntity[]`
for `NarrativeLog`, `CampaignExplorer`, and `WorldBuilderModal`; the entity read model
already contains the card fields (`frontend/src/types.ts`, `app/schemas/world.py`).
PAT-ARCH-014 keeps marks derived from that read model, and `mentions.ts` currently
returns the matched `WorldEntity`. The mark presently has only native `title` text
(ADR-0016), so accessible rich disclosure and its activation/dismissal behavior are
unresolved. The two viable overlay lifecycles below fire the ADR trigger.

| Fact | Where |
|---|---|
| One session/entity list is already fetched and retained in `App` | `frontend/src/App.tsx` |
| Marks include canon and pending entities and exclude rejected entities | `frontend/src/lib/mentions.ts` |
| Explorer selection opens the matching World Builder entry | `App.tsx`, `CampaignExplorer.tsx` |
| Raw text selection creates a separate pending manual pin | `NarrativeLog.tsx`, `lib/manualWorldPin.ts` |
| World Builder cards present name/kind, status, aliases, and notes | `WorldBuilderModal.tsx` |
| Existing transient UI uses Escape/outside dismissal and a fixed anchored toolbar | `Menu.tsx`, `WorldBuilderModal.tsx`, `index.css` |

## Decision Drivers
Scores are 1-5; weights total 100.

| Dimension | Weight | Why |
|---|---:|---|
| Simplicity / smallest edit | 14 | Standing solo, part-time constraint |
| Reversibility | 12 | Frontend-only behavior should be easy to remove |
| Maintainability for one person | 12 | Avoid parallel entity/card state models |
| Existing-pattern reuse | 10 | Reuse App entities, marks, Explorer selection, and local UI conventions |
| Fun / learning | 4 | Accessible contextual lore is useful learning, but not a new platform |
| Performance / scalability | 2 | The existing list and six visible turns are already bounded |
| Security beyond sane defaults | 2 | No new boundary or dependency is proposed |
| Requirement fit | 24 | Overlay, fields, visibility, and no duplicate data source must all hold |
| Accessible interaction | 12 | Hover must have an equivalent keyboard/focus path and dismissal |
| Selection/pinning coherence | 8 | The card must not conflict with World Builder or manual pins |

## Considered Options
1. **A — Anchored reusable non-modal entity card:** one card per active mark, using
   the matched object; fixed above its rectangle, with Escape/close/outside dismissal.
2. **B — Modal entity card:** hover/focus opens an `aria-modal` dialog styled like the
   existing dialogs, with close and backdrop dismissal.
3. **C — Status quo:** retain the native title only.

## Rubric Scoring

| Option | Simplicity 14 | Reversibility 12 | Maintainability 12 | Reuse 10 | Fun 4 | Perf 2 | Security 2 | Fit 24 | Accessibility 12 | Coherence 8 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| A | 5: one frontend component beside `NarrativeLog` | 5: no schema/API/state change | 4: one interaction owner uses `WorldEntity` | 5: extends PAT-014, App data, and existing fixed toolbar style | 4: compact rich lore interaction | 5: one in-memory card for visible marks | 5: no new exposure | 5: overlay reuses every required field | 5: focus trigger and closeable non-modal semantics | 5: explicit open action can use Explorer selection; hover is inert | **96.8** |
| B | 3: modal focus/lifecycle and backdrop are needed | 4: frontend only, but modal behavior is broader | 3: modal state must coexist with pin and edit state | 4: existing dialog CSS is reusable | 3: familiar but heavy | 5: one dialog | 5: no new exposure | 4: still renders fields, but hover becomes disruptive | 3: modal semantics are known, focus is moved merely by pointing | 4: can route open-to-builder explicitly | **72.4** |
| C | 5: no edit | 5: no rollback work | 5: no new code | 4: PAT-014 title remains | 1: required interaction absent | 5: zero added work | 5: unchanged | 1: no rich card or dismissible behavior | 1: native title is not a focus disclosure contract | 1: leaves existing pin behavior uncoordinated | **59.6** |

## Decision Outcome
Choose **A (96.8/100)**. Each current entity-mark span becomes a focusable trigger for
one `EntityCard` disclosure, with only one card active in a narration log. The card
uses the matched `WorldEntity` object from `segmentText`; there is no entity GET,
store, cache, or API addition.

Defaults:
- **Open:** pointer hover and keyboard focus open the card. Tap/click and Enter/Space
  toggle it; opening never selects the entity or opens World Builder.
- **Dismiss:** retain the card while pointer or focus is within the trigger/card; close
  on Escape, close button, outside pointer, or focus leaving both. Close by Escape or
  button restores focus to the trigger.
- **Position:** fixed above the trigger with an 8px viewport gutter, matching the
  manual-pin toolbar's visual treatment; flip below when vertical space is insufficient
  and clamp horizontally. There is no new positioning dependency.
- **Fields:** show name, human-readable kind, status, aliases, and full existing lore
  notes. Use `No aliases` / `No lore notes` for empty values. Do not show evidence
  snippets, ids, timestamps, or session scope.
- **Visibility:** keep canon solid and pending dashed from PAT-ARCH-014. Pending cards
  are visible and labeled Pending; rejected entities remain unmarked because
  `mentions.ts` excludes them, matching Explorer/World Builder defaults that hide
  rejected entries.
- **Selection:** an explicit `Open in World Builder` card action selects the entity
  through App's existing `selectedEntityId`/`focusEntityId` path. Hover/focus alone
  does not change retained Explorer selection.
- **Manual pins:** the card never creates a pin. Exact selection of text belonging to
  an existing mark must not offer `Pin to world assets`; unmarked text selection keeps
  the current pending-pin workflow.
- **Accessibility:** the trigger is keyboard reachable with a visible focus state,
  descriptive name, and `aria-controls`/`aria-expanded`; the card is a labelled
  non-modal region that contains no focus trap. Narration remains plain React text.

This trades away the stronger focus management of a modal to keep hover and keyboard
inspection lightweight and avoid interrupting narration.

## Consequences
- Positive: rich lore is available without another request or persistence path.
- Positive: existing pending/rejected, Explorer selection, and manual pin semantics
  remain explicit.
- Negative: transient DOM geometry and viewport-edge placement need browser checks.
- Risk accepted: repeated mentions each retain only local interaction state; a view
  may remount and close the card after narration updates.

## Pattern Impact
- Uses accepted PAT-ARCH-014 and PAT-ARCH-017 without mutation.
- Supersedes the native-title-only choice in ADR-0016 for this overlay interaction,
  while retaining its display-derived data rule.
- Creates proposed **PAT-ARCH-019** for contextual client-derived entity cards; human
  confirmation is required before acceptance.
