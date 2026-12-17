---
id: PAT-ARCH-032
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Dedicated frontend feature composition through its public barrel

## Problem

A multi-view frontend feature can leak internal component, hook, type, and style
ownership to neighboring features, producing parallel entry points and divergent
composition behavior.

## Context

Apply when a frontend feature has more than one internal component or workflow
and is composed by a different feature or application shell. Do not use this
pattern to merge unrelated business domains or to hide backend contract types.

## Solution

- Give the feature one dedicated directory and one public `index.ts` barrel.
- Export the feature-level composition component, its intended public hooks, and
  only the types required by consumers from that barrel.
- Compose the feature from neighboring features and shells through the barrel;
  direct imports of feature internals remain inside the owning directory.
- Keep domain registration, fetch orchestration, filtering, and private cards
  within the feature unless another concrete feature needs the same behavior.
- Import a feature-owned CSS module only from the component that owns it.
- Verify the public composition and absence of consumer-to-internal imports with
  frontend structural tests; domain behavior uses focused Vitest coverage.

## Consequences

- Feature ownership and allowed composition remain visible and refactorable.
- The barrel is a deliberate API, not a requirement to export every internal
  helper.
- Neighboring features avoid parallel copies but depend on the feature's public
  vocabulary.
- Each reusable extraction still requires a second concrete call site; this
  pattern does not justify a speculative shared abstraction layer.
- Acceptance record (2026-12-17): the human explicitly accepted PAT-ARCH-032
  and ADR-0065 together as the single frontend-only approval gate for REQ-0095.
  No second gate is required. That acceptance did not mark implementation
  complete; SPEC-0084 WP-4 now records the completed frontend implementation,
  evidence and handoff.
- Acceptance record (2026-12-17): the human explicitly accepted the
  host-placement correction in PAT-ARCH-032 and ADR-0066 together as the sole
  acceptance gate for REQ-0096. The feature's barrel, behavior, and styles stay
  unchanged; ADR-0066 supersedes ADR-0065 only for the application host.

## Examples

`frontend/src/features/compendium-browser/index.ts` is the intended public
boundary for the dedicated compendium selected by ADR-0065 / REQ-0095 and
specified and completed by SPEC-0084. ADR-0066 / REQ-0096 corrects its host:
the application shell composes a feature-owned modal through the barrel, while
Campaign Explorer does not surface the compendium. The feature continues to own
its registry, behavior, backgrounds client adaptation and CSS module.
