---
id: ADR-0066
status: accepted
date: 2026-12-17
requirement: REQ-0096
supersedes: ADR-0065
superseded_by: null
---

# Host the compendium in the established application menu modal flow

## Context

REQ-0096 corrects the completed hosting choice in
[ADR-0065](./0065-dedicated-frontend-compendium-composition.md) and
[SPEC-0084](../specs/SPEC-0084-dedicated-frontend-compendium.md). The six-domain
browser, its public barrel, and its CSS are implemented and remain unchanged as
features. The current host is Campaign Explorer
(`frontend/src/features/campaign-browser/CampaignExplorer.tsx`), while the
application already routes menu actions through
`frontend/src/shared/shell/useWorkspaceShell.ts` and renders feature-owned
modals through the shared `Modal` primitive
(`frontend/src/shared/shell/FeatureModal.tsx`,
`frontend/src/shared/ui/Modal.tsx`). This correction is frontend-only and the
human accepted it together with the PAT-ARCH-032 correction as the sole
approval gate for REQ-0096.

This ADR is required because it changes an accepted decision: ADR-0065
explicitly chose a retained Campaign Explorer workspace. It also makes the
implementation-specific example in accepted PAT-ARCH-032 stale. No new
architecture is otherwise needed.

## Decision Drivers

Scores are 1–5; weighted totals are `sum(score × weight) / 5`.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 20 | The correction should move hosting, not recreate the six-domain browser. |
| Reversibility | 15 | The host is a pre-launch navigation choice and should remain easy to relocate. |
| Maintainability for one part-time person | 15 | One clear modal owner avoids another parallel composition path. |
| Reuse of patterns/dependencies | 10 | `Menu`, `useWorkspaceShell`, `Modal`, and PAT-ARCH-032 already cover the needed wiring. |
| Fun / learning value | 5 | A small, coherent shell integration is useful without framework work. |
| Performance / scalability | 5 | This only changes component mounting; no catalog or network behavior needs to change. |
| Security hardening | 5 | No new route, trust boundary, or dependency is introduced. |
| Requirement fit | 15 | The Explorer entry must disappear and a menu action must open the existing feature as a modal. |
| Host cohesion | 10 | The modal lifecycle should remain beside the existing feature-owned modal implementations. |

## Considered Options

1. **Feature-owned `CompendiumModal`, opened by one shell state.** Export the modal
   composition through the compendium barrel; it wraps `Compendium` in shared
   `Modal`. Add one `MenuAction` and one `useWorkspaceShell` open state, then
   remove the Campaign Explorer reference node and host state.
2. **App-owned wrapper around the existing `Compendium`.** Add shell state and a
   menu action, but have `App.tsx` wrap the barrel-exported `Compendium`
   directly in `Modal`.
3. **Extend `FeatureModal` into a compendium host.** Add `compendium` to
   `FeatureKey`, branch inside `FeatureModal`, and import the feature barrel.
4. **Status quo.** Keep the accepted REQ-0095 Campaign Explorer workspace.

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Performance | Security | Fit | Host cohesion | Total |
|---|---|---|---|---|---|---|---|---|---:|
| 1. Feature-owned modal | 4 — one small modal component plus existing shell states in `useWorkspaceShell.ts` | 5 — menu and shell wiring can change without moving catalog ownership | 5 — follows feature-owned `DiaryModal`/`WorldBuilderModal` composition | 5 — uses `Modal`, the menu dispatcher, and PAT-ARCH-032 barrel | 3 — modest typed composition | 5 — mounts only one existing browser | 5 — no new external boundary | 5 — menu host and no Explorer reference satisfy REQ-0096 | 5 — modal ownership stays with `compendium-browser` | **94** |
| 2. App-owned wrapper | 5 — needs no new modal component in the feature | 5 — the host is isolated in `App.tsx` | 3 — shell presentation logic accumulates in the application composition root | 4 — reuses `Modal` and the barrel, but not feature-owned modal precedent | 2 — mostly wiring | 5 — same single mount | 5 — no new external boundary | 4 — satisfies the UI requirement but weakens feature ownership | 2 — existing specialized modals live outside `App.tsx` despite being mounted there | **82** |
| 3. Extend `FeatureModal` | 3 — requires a type union and content branch in a generic placeholder modal | 4 — reversible, but the component has static roadmap content today | 4 — one shell file owns more mixed concerns | 5 — direct reuse of `FeatureModal` and active-feature state | 2 — generic extension offers little new value | 5 — same single mount | 5 — no new external boundary | 4 — still a menu modal, but `FeatureModal` is currently fixed-size descriptive content | 3 — would mix a full interactive browser with placeholder features | **76** |
| 4. Status quo | 5 — no edit | 5 — unchanged | 3 — retains the current Explorer-specific state in `useCampaignExplorer.ts` | 4 — retains accepted PAT-ARCH-032 barrel composition | 1 — no correction work | 5 — no new mount path | 5 — no new exposure | 1 — expressly violates the required menu/modal placement and Explorer removal | 1 — keeps the feature in the wrong host | **60** |

## Decision Outcome

Choose **Option 1 (94/100)**. The compendium feature should own a
barrel-exported modal composition that wraps the unchanged six-domain
`Compendium` with the shared `Modal`. The application shell should own only one
open/close state reached through a `compendium` menu action. Campaign Explorer
should lose its reference node, selection state, import, and rendered
Compendium; the rules/search/domain/filter/retry behavior, public barrel boundary,
and `Compendium.module.css` remain the existing implementation. This trades one
small feature-owned adapter for keeping `App.tsx` and the generic
`FeatureModal` free of compendium-specific composition.

This is a correction to the host selected by ADR-0065/SPEC-0084, not a new
reference-domain requirement and not a reason to redo the accepted six-domain
architecture.

## Consequences

- Positive: the menu/modal placement matches the existing specialized-modal
  shell and PAT-ARCH-017 no longer treats Compendium as an Explorer workspace.
- Positive: the compendium registry, loaders, search, styles, and public-barrel
  rule are preserved rather than reimplemented.
- Negative: `PAT-ARCH-017` retains Campaign Explorer as the contextual workspace
  for campaign entities and notes; its users must not infer Compendium membership
  from this former integration.
- No backend, dependency, API, catalog, or CSS-layer change is needed.
- Accepted package scope: one React test-first implementation package covering
  menu action, shell open/close state, modal composition/barrel structure, and
  removal of the Explorer integration. This acceptance update is the required
  documentation correction; no CSS, backend, Python application, or additional
  documentation package is needed.
- Acceptance record (2026-12-17): the human explicitly accepted this ADR and
  the PAT-ARCH-032 host-placement correction together as the sole acceptance
  gate for REQ-0096. No additional acceptance gate is required before
  implementation. ADR-0065 is now superseded for host placement while its
  accepted six-domain, barrel, frontend-only, and CSS outcomes remain in force.

## Pattern Impact

PAT-ARCH-032's core accepted rule remains valid: the compendium remains composed
across a feature boundary only through `features/compendium-browser/index.ts`.
Its implementation-specific example is corrected by this accepted decision: the
application shell composes the feature-owned modal through that barrel rather
than Campaign Explorer composing the browser. This ADR supersedes ADR-0065 as
the host-placement authority while retaining its six-domain, barrel,
frontend-only, and CSS decisions. PAT-ARCH-031 is unchanged because styles are
preserved.
