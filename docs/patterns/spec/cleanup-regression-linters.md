---
id: PAT-SPEC-001
category: spec
status: proposed
supersedes: null
superseded_by: null
---

# Cleanup regression linters precede refactoring

## Problem

Cleanup can remove aliases, duplicate ownership, dead code and oversized
responsibilities while accidentally breaking an observable behavior or
recreating the same structural problem later.

## Context

Use for a work package that removes or decomposes existing implementation. Do
not use a repository-wide rule where the risk is confined to named modules,
symbols or collaborator boundaries. This pattern complements, rather than
replaces, existing architecture patterns.

## Solution

- In the first work package, inventory canonical exports, duplicate surfaces,
  targeted collaborator contracts, ownership boundaries, proven dead paths and
  decomposition limits.
- Add a mechanically checkable rule for a structural invariant before changing
  that invariant. Prefer AST inspection for Python names, imports, attributes
  and annotations; use exact text checks for paths or symbols when AST is not
  suitable.
- Limit every linter to named surfaces and explicit exceptions. Do not ban all
  flexible dictionaries, `Any`, `object`, private attributes or large files.
- Retain focused characterization tests for call counts, fallback metadata,
  error mapping, retry, transaction and audit behavior that cannot be expressed
  safely as an AST/text rule.
- When cleanup intentionally changes the inventory, update the corresponding
  linter in the same work package so it asserts the new canonical state.
- Record persistent pattern rules and their test names in
  `docs/patterns/INDEX.md`; rules local to one completed cleanup may remain in its
  dedicated focused test.

## Consequences

Adds up-front test and inventory work, but makes each later cleanup package
independently reviewable and protects both structure and behavior. Very broad
forbiddance would produce false positives and obscure the intended invariant.

## Examples

`tests/test_patterns.py` is the shared pattern-linter location.
`tests/test_adjudication_cleanup.py` and `tests/test_prompt_cleanup.py` already
use targeted AST/text assertions. REQ-0060 applies the pattern to SPEC-0047
WP-1 through WP-7.
