---
id: PAT-ARCH-026
category: architecture
status: proposed
supersedes: null
superseded_by: null
---

# Canonical shared shape with explicit boundary projections

## Problem
The same game concept can acquire parallel Pydantic or dataclass definitions,
loosen to `Any`, and grow adapter functions as it crosses model, reference, tool
and workflow modules. Validation and maintenance then depend on which
representation a caller happened to receive.

## Context
Apply when at least two current modules model the same mutable or validated
concept and their consumers are required to agree. Do not create a shared model
for merely similar data, or move domain ownership into a generic schemas layer
without at least two concrete consumers.

## Solution
- Name one owning module near the domain concept and place the canonical
  Pydantic/discriminated union shape there.
- All in-process consumers import or type that shape directly; concrete
  submodels are not widened to `Any` or rebuilt as local dataclasses.
- Preserve external JSON and dataset contracts with small explicit projections
  at transport, persistence or ingest boundaries, not alternate in-process
  models or workflow-to-workflow adapters.
- If a draft and execution view need different cardinality or lifecycle rules,
  share their step union and validators; vary only the enclosing model.
- Add characterization tests for every observable projection before removing an
  adapter or duplicate type.

## Consequences
The dependency direction is clearer and the set of valid values is validated
once. Boundary projections remain intentional maintenance points when two
published formats intentionally differ, and a change to the canonical model
must be reviewed across all direct consumers.

## Examples
Proposed for REQ-0064 in ADR-0043: character ability/submodel types owned by
`app/models/character/`, action-economy steps shared by draft and execution
plans, and one encounter specification owned by
`app/intelligence/encounter_schema.py`.
