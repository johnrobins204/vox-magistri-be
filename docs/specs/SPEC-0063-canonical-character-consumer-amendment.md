---
id: SPEC-0063
requirement: REQ-0072
adr: ADR-0050
amends: SPEC-0062
status: draft
date: 2026-12-11
---

# Final canonical Character consumer amendment

## 1. Requirement

[REQ-0072](../requirements/LOG.md#req-0072). This narrow amendment extends
[SPEC-0060](./SPEC-0060-action-economy-compatibility-removal.md), after
[SPEC-0061](./SPEC-0061-action-economy-fixture-migration-amendment.md) and
[SPEC-0062](./SPEC-0062-action-economy-production-reader-migration-amendment.md),
under accepted [ADR-0050](../adr/0050-action-economy-compatibility-removal.md).

- Authorize only the seven files evidenced by the 15 current full-suite
  failures: one prompt serializer and six test files.
- Use the strict canonical `Character` document; legacy flat name, HP or
  ability fields are rejected rather than translated.
- Preserve each covered workflow's output and state effects; JSON serialization
  changes only representation, not behavior.
- Do not modify unrelated backlog, schema, prompt-cleanup, code-habit,
  expected-count or inventory assertions.

## 2. Test Spec

Run the 15 named tests first as the failure baseline, then run the same exact
command after the migration. Fixtures, mocks and prompt assertions remain
observable contracts; no compatibility path is accepted as a pass. The test
scope intentionally excludes unrelated full-suite drift.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Campaign-prompt serialization through the API and Character-driven prompt consumer | The request fixture validates as a canonical Character and the generated prompt contains the same bounded, non-mutating campaign data; serialization is JSON-safe without a legacy branch | `tests/test_campaign_prompt_api.py::test_prompt_suggestion_returns_output_and_performs_no_writes` |
| T-1.2 | Slash attack and unknown-species prompting through canonical stored Character data | Existing tool reply, species fallback and character-section output remain unchanged while nested identity and long-form typed fields are consumed | `tests/test_character_dice_dispatch.py::test_attack_slash_command_creates_tool_reply`, `tests/test_character_wiring.py::test_unknown_species_degrades_to_name_only` |
| T-1.3 | Last-turn narration state compaction | The five state-reading tests use canonical Character fixtures; latest-turn selection, retry behavior, fallback and authoritative-state immutability remain unchanged | `tests/test_narrate_last_turn.py` |
| T-1.4 | Narrate adjudication/fallback with compact session state | Both tool tests use canonical Character fixtures and retain adjudication, fallback, metadata and no-mutation outcomes | `tests/test_tool_calling.py::test_narrate_adjudicates_with_compact_session_state`, `tests/test_tool_calling.py::test_narrate_invalid_adjudication_falls_back_without_state_mutation` |
| T-1.5 | Session opening paths in the failing suite | The five failing opening tests retain grounding, retry, lock cleanup, idempotence and concurrency behavior with only canonical or absent Character documents | `tests/test_turn_api.py` |
| T-1.6 | Serializer implementation boundary | `one_shot.py` emits deterministic JSON from the accepted canonical typed Character document; removed flat fields, duck-typed serializers, fallback aliases and compatibility projections are absent | `app/intelligence/prompts/one_shot.py` plus WP-1 tests |

## 3. Work Packages

### WP-1: Migrate the exact failing Character consumers and fixtures
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/prompts/one_shot.py`,
  `tests/test_campaign_prompt_api.py`,
  `tests/test_character_dice_dispatch.py`,
  `tests/test_character_wiring.py`,
  `tests/test_narrate_last_turn.py`,
  `tests/test_tool_calling.py`,
  `tests/test_turn_api.py`.
- **Inputs:** The 15 current failures named by T-1.1 through T-1.5 exist after
  SPEC-0062; the current owning model is `app.models.character.Character`;
  ADR-0050 is accepted and PAT-ARCH-026 requires one shared typed shape.
- **Outputs:** Canonical Character fixtures and direct dependent dereferences in
  the exact six tests; strict JSON-safe serialization in `one_shot.py` for the
  canonical value; unchanged workflow outputs, metadata and state transitions.
- **Acceptance criteria:** Run the exact command below successfully:
  `./venv-dnd-server/bin/python -m pytest -q
  tests/test_campaign_prompt_api.py::test_prompt_suggestion_returns_output_and_performs_no_writes
  tests/test_character_dice_dispatch.py::test_attack_slash_command_creates_tool_reply
  tests/test_character_wiring.py::test_unknown_species_degrades_to_name_only
  tests/test_narrate_last_turn.py::test_last_turn_selects_latest_and_excludes_admin_draft_and_commands
  tests/test_narrate_last_turn.py::test_last_turn_success_preserves_authoritative_state_without_mutation
  tests/test_narrate_last_turn.py::test_last_turn_failure_records_retryable_admin_error_without_recommit
  tests/test_narrate_last_turn.py::test_last_turn_adjudicator_fallback_still_narrates
  tests/test_narrate_last_turn.py::test_last_turn_narrator_fallback_is_retryable
  tests/test_tool_calling.py::test_narrate_adjudicates_with_compact_session_state
  tests/test_tool_calling.py::test_narrate_invalid_adjudication_falls_back_without_state_mutation
  tests/test_turn_api.py::test_opening_uses_exact_fresh_setup_entities_in_order
  tests/test_turn_api.py::test_opening_model_failure_is_502_and_retry_creates_one
  tests/test_turn_api.py::test_opening_locks_are_removed_after_success_failure_and_404
  tests/test_turn_api.py::test_concurrent_opening_calls_persist_one_narrative
  tests/test_turn_api.py::test_distinct_session_openings_are_not_serialized`.
  T-1.1 through T-1.6 pass. No file outside the seven listed files is edited.
  No flat `name`, `hp_current`, `hp_max` Character document is constructed or
  read; no compatibility constructor, legacy alias, projection, fallback
  serializer, duck-typed `hasattr` decoder, permissive validator or stored-data
  migration is added. Existing prompt bytes and semantics change only where a
  canonical source path is the unavoidable equivalent.
- **Patterns used/created:** PAT-ARCH-026 and PAT-SPEC-001 applied; none
  created.

## 4. Other Details
- **Risks:** Updating fixtures too broadly could hide behavior changes; retain their values and assertions.
- **Rollback plan:** Revert only WP-1's seven named files; no data or schema rollback is needed.
- **Patterns applied/created:** PAT-ARCH-026, PAT-SPEC-001; none created.
- **Non-goals:** compatibility, backlog/schema remediation, prompt-cleanup inventories, code-habit expected counts, frontend, persistence migration, dependencies and unrelated full-suite drift.
