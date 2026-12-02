---
id: SPEC-0025
requirement: REQ-0030
adr: ADR-0020
status: accepted
date: 2026-12-01
---

# Add deterministic continuity recap for narrator prompts

## 1. Requirement

REQ-0030 and ADR-0020.

- Existing persisted messages MUST remain the continuity source.
- Completed canon narrative turns outside the recent window MUST be eligible for recap.
- `/narrate` prompts MUST receive at most the configured recap character budget.
- Other slash commands and plain side-chat MUST NOT receive a recap.
- No database migration or LLM call is allowed in this slice.
- Prompt/recap content MUST NOT be logged.
- The playtest MUST measure recall and latency before generated summaries are added.

## 2. Test Spec

Run focused work-package tests during implementation and `scripts/gate.sh` at the end.

### WP-1 tests

- A pure selector returns only completed, canon, narrative user/reply pairs older
  than the recent-message window.
- Admin, failed, in-flight, non-canon, orphaned, and current-turn rows are omitted.
- Existing recent messages are not duplicated in the recap.
- Tests live in `tests/test_recap_builder.py`.

### WP-2 tests

- Entries keep whole content and never truncate an entry.
- Older eligible pairs are added within `recap_budget_chars`; a pair that cannot fit
  is skipped without consuming budget for a partial entry.
- `0` returns an empty recap; deterministic output is stable for identical input.
- Session ids, prompt text, and message content never appear in builder logs; the
  pure builder does not log.
- Tests live in `tests/test_recap_builder.py`.

### WP-3 tests

- `AppSettings.recap_budget_chars` defaults to 1500 and rejects negative values.
- `settings.json` contains the matching app setting.
- A worker `/narrate` call includes recap between the base system prompt and
  character/world context.
- Plain chat and every non-`/narrate` slash path do not include recap.
- Logging records only recap pair/character counts.
- Tests live in `tests/test_recap_settings.py` and the prompt-pipeline tests.

### WP-4 tests

- An edited or regenerated canon reply is reflected on the next narrator turn
  without invalidation state.
- Marking the reply or source message non-canon removes the pair from recap.
- Existing recent-history behavior and `narrative_only` filtering remain unchanged.
- Tests live in `tests/test_recap_pipeline.py`.

### WP-5 tests

- A documented playtest record has five older-story probes.
- At least three of five correct recalls pass the recall checkpoint.
- The pre-change and post-change median `job.completed.duration` values and sample
  count are recorded; there is no fixed latency pass/fail threshold.
- Tests enforce the record shape, not LLM prose quality.
- Location: `tests/test_recap_playtest.py` plus a checked-in playtest result artifact.

## 3. Work Packages

### WP-1: Select recap source turns

- **Files:** `app/intelligence/prompt_builders.py`, `tests/test_recap_builder.py`.
- **Inputs:** Plain message dictionaries with role, status, canon, and meta.
- **Outputs:** Pure selection of completed canon narrative source/reply pairs outside
  the recent window.
- **Acceptance:** WP-1 tests pass. Selection reads plain dictionaries only and has no
  I/O, logging, store, or model dependency.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-010, PAT-ARCH-013.

### WP-2: Render a bounded recap

- **Files:** `app/intelligence/prompt_builders.py`,
  `tests/test_recap_builder.py`.
- **Inputs:** Selected pairs and `recap_budget_chars`.
- **Outputs:** Deterministic recap text or an empty string.
- **Acceptance:** WP-2 tests pass; whole entries only; no secret text in logs because
  the builder does not log.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-009's bounded-whole-entry rule.

### WP-3: Inject recap into narrator jobs

- **Files:** `app/config.py`, `settings.json`,
  `app/services/inference_service.py`, settings and prompt-pipeline tests.
- **Inputs:** WP-1 and WP-2 plus existing `list_messages` call in the worker.
- **Outputs:** Validated app setting, one recap selection per `/narrate` job, bounded
  system-section injection, and counts-only logging.
- **Acceptance:** WP-3 tests pass; no recap is added to plain chat or other tools;
  model calls and `_ollama_lock` behavior remain unchanged.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-004.

### WP-4: Verify correction-aware continuity

- **Files:** `tests/test_recap_pipeline.py` and, if required, the pure recap helpers.
- **Inputs:** WP-1 through WP-3 and existing correction/regeneration behavior.
- **Outputs:** End-to-end proof that the next recap reflects current canon state.
- **Acceptance:** WP-4 tests pass and no persistence or invalidation state is added.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-010.

### WP-5: Run and record the playtest checkpoint

- **Files:** A small checked-in playtest result under `docs/playtests/`,
  `tests/test_recap_playtest.py`.
- **Inputs:** A real multi-turn `/narrate` session and a same-session latency
  baseline with the model/host conditions recorded.
- **Outputs:** Five recall probes with outcomes and median pre/post
  `job.completed.duration` samples.
- **Acceptance:** At least 3/5 probes are correct; measurements are recorded even
  when the user imposes no fixed latency limit. If recall fails, REQ-0030 remains
  in progress and no summary storage is implemented without a new ADR.
- **Patterns:** PAT-ARCH-003, PAT-CODE-001.

## 4. Other Details

- **Risks:** Raw turns may consume the budget before the most important old fact;
  context limits can make the model ignore correctly injected recap.
- **Rollback:** Set `app.recap_budget_chars` to 0.
- **Non-goals:** generated summaries, summary-table migration, second model,
  campaign/quest/scene schema, real-time streaming, and frontend recap redesign.
