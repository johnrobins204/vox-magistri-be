---
id: PAT-ARCH-028
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Canonical prompt-building package

## Problem

Prompt text can drift when a chat pipeline module, one-shot tools, workflow services,
compatibility aliases and adapter classes each construct model inputs independently.
Existing chat behavior also depends on pure, deterministic builders.

## Context

Use for every LLM prompt constructed by the backend. Session-chat ordering and bounded
context remain governed by PAT-ARCH-003, model invocation remains service-owned, and
tool, workflow and API callers retain their non-prompt responsibilities.

## Solution

1. `app.intelligence.prompts` is the canonical prompt-building package. It provides the
   supported import facade; internal modules split construction by stable concern.
2. Production callers import builders from that facade. Services, tools and routes may
   invoke the model and parse its result, but do not assemble prompt text locally.
3. Builders accept explicit plain values and return strings or chat-message lists. They
   do not read stores, settings files, globals, services or transports and do not call
   an LLM.
4. Configuration loading, state retrieval and bounded input selection remain outside
   prompt builders. Callers pass the selected data and settings values into them.
5. Existing prompt bytes and public result contracts are preserved during migration.
   Distinct formats are represented by named builders until an accepted ADR changes one.
6. Duplicate and compatibility modules are removed after characterization coverage;
   pre-launch internal aliases are not retained speculatively.
7. A migration linter limits prompt construction to the canonical package and an
   explicit small allowlist for checked compatibility surfaces.

## Consequences

- Positive: all prompt behavior has one owner, pure prompt functions are easy to
  test, and caller/service responsibilities stay separate.
- Negative: the package facade must stay intentional, and migration requires
  exact-output checks for legacy formats.
- Reversibility: internal concern modules may be split or merged without changing
  production caller imports.

## Examples

Introduced by ADR-0049 for REQ-0071. The package migration replaces the old
`prompt_builders.py`, `prompting.py`, `prompts.py`, `world_guide.py`,
`intent_prompt_builder.py`, `query_expansion.py`, `turn_plan_guide.py` and
`opening_narration.py` prompt ownership surfaces.
