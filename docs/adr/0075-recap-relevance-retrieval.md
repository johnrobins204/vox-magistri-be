---
id: ADR-0075
status: accepted
date: 2026-12-28
requirement: REQ-0030
supersedes: null
superseded_by: null
---

# Recap selects older exchanges by relevance and recency

## Context

ADR-0020 fills a bounded recap with the newest older exchanges, so earlier facts
drop out in long sessions.

## Decision

When older exchanges exceed the budget, keep the closest match to the current
action, then the newest older exchange, then a second match if it fits, then
newer exchanges. Render them in story order. Embeddings go through the locked
inference service and are cached in memory. On failure, use the ADR-0020 recap.
This amends ADR-0020; its budget and canon rules still apply.

## Consequences

- No database change or generated summaries.
- The first narration after a restart embeds the older history.
- An exchange larger than the budget is still skipped.
- Vague actions may retrieve the wrong exchange.

## Evidence

Synthetic test with qwen3.5:9b and nomic-embed-text, 10 and 30 filler exchanges,
direct and indirect questions: 0/12 recalled without retrieval, 12/12 with it.
