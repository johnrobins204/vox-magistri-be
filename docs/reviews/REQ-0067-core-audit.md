# REQ-0067 core behavior audit

SPEC-0054 WP-5 audits the current owners after the completed WP-1 through WP-4
changes. The original `app/services/repos.py` owner is now the composed
`app/repos/` facade, and the original workflow owner is
`app/services/turn/turn_workflow_service.py`; no ownership is moved by this
review.

## Behavior-to-test matrix

| Hotspot | Public core behavior | Existing evidence | Owner / uncovered delta |
|---|---|---|---|
| Repository | Session/message reads are fresh copies; unknown sessions remain `None`/empty and unknown writes raise | `tests/test_sqlite_store.py::test_empty_and_unknown_sessions`, `test_create_message_and_reads`, `test_reads_return_fresh_dicts`, `test_unknown_writes_raise_keyerror` | REQ-0067; no gap. Persistence and transaction ownership retained by PAT-ARCH-001/002. |
| Repository | Message status/meta updates and duplicate/serialization failures are atomic | `tests/test_sqlite_store.py::test_duplicate_session_and_message_ids_raise_integrityerror`, `test_update_status_and_meta_are_atomic`, `test_restart_*`; `tests/test_message_corrections_store.py` | REQ-0067; no gap. Do not duplicate store revision assertions. |
| Repository | Mutation preparation/commit, fresh return values, audit, target checks, and rollback are atomic | `tests/test_mutation_store.py::test_mutation_state_and_audit_commit_one_transaction_and_return_copies`, `test_invalid_or_foreign_mutation_rolls_back`, `test_foreign_session_and_target_and_sqlite_error_roll_back` | REQ-0067 with PAT-ARCH-018; no gap. Alias `save_mutation_result` is retained, owned elsewhere by REQ-0062/REQ-0066. |
| Repository | Draft start/update/cancel, committed-turn replay, receipt/message writes, and rollback outcomes are atomic | `tests/test_turn_store.py::test_draft_save_update_cancel_survive_reopen_and_return_copies`, `test_commit_turn_is_atomic_idempotent_and_returns_copies`, `test_commit_rejections_and_sqlite_failure_roll_back`, `test_receipt_insert_failure_rolls_back_turn_and_messages` | REQ-0067 with PAT-ARCH-022; no gap. Store helper extraction remains retained under REQ-0062, not redesigned. |
| Shared messages | Submission owns role/meta/kind, idempotency and accepted/rejected queue outcomes | `tests/test_messages_helper.py::test_submit_creates_user_message_and_enqueues`, `test_submit_forces_user_role_and_strips_reserved_meta`, `test_submit_idempotent_on_client_message_id`, `test_submit_reports_queue_full`; `tests/test_message_kind.py` | Existing semantics remain owned by their REQ-0011/0012/0023-era suites; no new assertion added. |
| Shared messages | Snapshot is copy-only and unknown sessions do not create state | `tests/test_messages_helper.py::test_build_snapshot_returns_copies`, `test_build_snapshot_unknown_session_is_none` | REQ-0067; no gap. |
| Shared messages | Reply lookup/correction validates role, content, source, in-flight state and canon; revisions are persisted without mutating input | `tests/test_messages_corrections.py::test_find_reply`, `test_correct_edit_and_canon`, `test_correct_rejects`, `test_correct_content_blocked_while_regenerating`; `tests/test_message_corrections_store.py` | Existing correction owner retained; no duplicate characterization. |
| Shared messages | Regeneration reuses the source, blocks active work, and restores prior status/meta on a full queue | `tests/test_messages_corrections.py::test_regenerate_enqueues_user_message`, `test_regenerate_rejects`, `test_regenerate_queue_full_restores_user_message`; `tests/test_regenerate_worker.py` | Existing regeneration owner retained; no gap. |
| Mutation service | Closed typed registry, copy-only `prepare`, one audited commit, participant linkage and stable target/conflict errors | `tests/test_game_mutation_service.py::test_mutation_registry_is_exact_closed_union`, `test_prepare_is_copy_only_and_mutate_commits_prepared_outcome_once`, `test_mutate_does_not_reclassify_unexpected_programmer_errors`; `tests/test_combat_mutation.py` | REQ-0067/PAT-ARCH-018; preparation is copy-only and commit is sole write. No production delta. |
| Mutation service | Audit read and commit I/O boundaries map unknown/invalid/unavailable outcomes without mutating state | New `tests/test_game_mutation_service.py::test_list_audit_uses_the_committed_read_surface_and_maps_failures`, `test_mutate_maps_commit_io_failure_without_reclassifying_programmer_errors` | REQ-0067 genuine gap closed. This is a service-boundary characterization, not duplicate store transaction coverage. |
| Turn workflow | Draft lock, preflight, authoritative execution, one commit and display-ready result remain in one orchestrator | `tests/test_turn_workflow_service.py`; `tests/test_turn_commit_workflow.py::test_commit_draft_prepares_then_submits_one_store_commit`, `test_stale_draft_writes_nothing`, `test_later_tool_failure_leaves_attack_and_economy_uncommitted`; `tests/test_turn_api.py` | REQ-0067 with PAT-ARCH-020/021/022; no gap. Service placement is retained under REQ-0066. |
| Turn workflow | Replays return the original receipt; copied pending effects become committed metadata; rollback leaves draft active; later display failure is not a gameplay rollback | `tests/test_turn_commit_workflow.py::test_repeated_commit_replays_the_same_receipt_without_mutation`, `test_commit_marks_copied_pending_effects_before_persisting_payload`, `test_narration_failure_after_commit_is_display_only`, `test_display_state_failure_is_surfaced_as_retryable_display_failure`; `tests/test_turn_audit_characterization.py` | REQ-0067/PAT-ARCH-022/023; no gap. Display ownership remains retained, not redesigned. |

## Overlap and stop/retain decisions

- **Retained, owned elsewhere — REQ-0062:** runtime aliases, Protocol/collaborator
  typing, extracted-helper inventories and residual cleanup inventories remain
  governed by `tests/test_code_habits_inventory.py`,
  `tests/test_cleanup_surfaces.py` and the WP-10 closure in
  `docs/reviews/REQ-0062-code-habits-baseline.md`. This audit adds no duplicate
  structural assertion.
- **Retained, owned elsewhere — REQ-0066:** provider/service placement and
  package ownership are not changed because current tests already guard the
  canonical facade/orchestrator boundaries.
- **Retained, no reassignment — REQ-0011, REQ-0012, REQ-0023, REQ-0039:** the
  existing behavior suites remain the evidence for their established message,
  mutation and workflow surfaces; WP-5 neither duplicates those assertions nor
  claims their ownership.
- **Gate-only maintenance:** WP-2's settings namespace changed the environment
  override shape. `tests/test_local_auth_boundaries.py` now uses
  `VOX_MAGISTRI_AUTH__LOCAL_DEV_TOKEN`; this changes no production behavior and
  closes the stale REQ-0067 gate failure.

## Production-change check

No production edit was needed: both newly characterized mutation-service error
paths passed against the existing observable core. Therefore every production
file change remains owned by completed WP-1 through WP-4; aliases, dependency
ownership and REQ-0066 service placement were not redesigned.
