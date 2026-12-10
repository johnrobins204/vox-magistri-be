---
id: PAT-ARCH-024
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Canonical agent configuration with scoped guidance and executable evidence

## Problem

Mixed-stack repositories accumulate stale, duplicated and weakly verified agent
instructions when global policy, subsystem rules, role contracts and completion
evidence are authored independently in every customization file.

## Context

Use when changing `.github` agent instructions, scoped instructions, skills,
verification gates or evaluation assets for this repository. Do not use it to
move application architecture into prose or to add production controls without
a concrete requirement.

## Solution

- Keep `.github/copilot-instructions.md` as the one canonical repository-wide
  policy source; `AGENTS.md` is a compact pointer/quick reference, not a second
  specification.
- Put stack-local conventions in the narrowest applicable scoped instruction.
  Add a scope only when its rule is stable, local and not already enforced by a
  linter, type checker, test or nearby executable configuration.
- Keep custom roles only when their tool boundary, isolated context or output
  contract differs. Link to canonical policy rather than copying normative
  procedures into role files.
- Prefer an existing test, build, lint or CI command over a prose completion
  claim. Local and CI acceptance commands must name the same product scope.
- Replace a false-success command with a real check or remove the command.
- Add deterministic validation for customization rules only after the exact
  invariant is named; use focused tests rather than broad text bans.
- Trial expensive context, permission or evaluation infrastructure on real
  repository tasks before making it permanent. One change per trial keeps
  reversibility and attribution clear.

## Consequences

This reduces drift and context cost, but scoped files and role contracts require
human review when harness support changes. A canonical textual source remains
advisory; security and irreversible-action guarantees must come from actual tool
or platform boundaries.

## Examples

`AGENTS.md` already points to `.github/copilot-instructions.md`;
`tests.instructions.md` and `tools.instructions.md` demonstrate path scopes.
REQ-0061 / ADR-0040 applies the pattern to the current gate and agent assets.
