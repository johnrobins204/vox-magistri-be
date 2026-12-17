---
id: PAT-ARCH-032
category: architecture
status: proposed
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

## Examples

`frontend/src/features/compendium-browser/index.ts` is the intended public
boundary for the dedicated compendium selected by ADR-0065 / REQ-0095.
