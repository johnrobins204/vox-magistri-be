---
id: ADR-0020
status: accepted
date: 2026-12-01
requirement: REQ-0030
supersedes: null
superseded_by: null
---

# Deterministic recap supplies continuity before generated summaries

## Context

The DM currently receives the most recent completed messages only. Once canon story
turns leave `settings.app.max_turns`, the model cannot recall those events from session
state. The reported play-session failure is specifically forgotten history.

All messages are already persisted in SQLite, including narrative kind, canon status,
and reply relationships. A new summary column or an LLM-generated rolling summary
would add latency, staleness, and migration concerns before the current records have
been evaluated as a continuity source.

## Decision

1. Existing persisted messages remain the continuity source of truth. The first slice
   adds no schema, campaign model, scene model, or second resident model.
2. For `/narrate` jobs only, a pure builder selects completed, canon narrative
   user/assistant turns that fall before the existing recent-message window.
3. The selected content is rendered as one bounded `EARLIER STORY RECAP` system
   section and added after the base narrator prompt and before character/world
   context. Individual entries are not truncated; entries that would exceed the
   remaining budget are skipped.
4. `settings.app.recap_budget_chars` defaults to 1500. A value of 0 disables recap
   injection while preserving the rest of the prompt pipeline.
5. Recap text is derived at job time, so message edits, regeneration, and canon
   changes take effect without invalidation or a second storage representation.
6. The worker logs only recap turn count and character count. Prompt or recap text is
   never logged.
7. The first slice runs a measured playtest. Across five probes drawn from older
   narrative turns, at least three must be recalled correctly. Median
   `job.completed.duration` is recorded against a same-session pre-change baseline;
   no automatic latency limit is imposed in this slice.
8. If the recall checkpoint fails, stored summaries, model-generated summaries, or
   other representation changes require a separate architecture decision. Any model
   call must use the existing locked inference service and one resident model.

## Alternatives

- **Stored summary column:** provides compact prompts but introduces migration and
  invalidation work and can become stale after edits or canon changes.
- **LLM rolling summary now:** may compress better, but adds model quality, latency,
  trigger, failure, and lock concerns before deterministic evidence is gathered.
- **Status quo:** the smallest edit, but it does not address the observed
  multi-session continuity failure.

## Consequences

### Positive

- No database migration or new model call.
- Recaps cannot drift from the message source after corrections.
- The prompt remains bounded and testable with plain dictionaries.
- The checkpoint produces direct evidence for whether LLM summarization is needed.

### Negative

- Raw older turns may use the recap budget less efficiently than a generated summary.
- A replayed or long session may omit older facts outside the budget.
- Deterministic recaps cannot infer themes; they preserve explicit recorded facts only.

## Pattern impact

PAT-ARCH-003 is amended: the narrator system context may include a bounded recap
assembled by a pure builder from completed canon narrative turns older than
`max_turns`. Recent history remains the existing ordered message list; the recap is
not another duplicated history window.
