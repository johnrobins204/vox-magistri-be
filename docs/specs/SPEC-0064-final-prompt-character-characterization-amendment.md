---
id: SPEC-0064
requirement: REQ-0072
adr: ADR-0050
amends: SPEC-0063
status: draft
date: 2026-12-11
---

# Final prompt Character characterization amendment

## 1. Requirement

[REQ-0072](../requirements/LOG.md#req-0072). This amendment extends
[SPEC-0063](./SPEC-0063-canonical-character-consumer-amendment.md) under the
existing accepted [ADR-0050](../adr/0050-action-economy-compatibility-removal.md);
it creates no ADR.

- Authorize only the three named characterization-test updates below.
- Campaign prompt Character inputs use the strict canonical `Character` shape.
- Expected prompt JSON reflects canonical validation/defaulting and serialization;
  sparse legacy or unrelated Pydantic payloads are not preserved.
- Update only the affected fixtures and assertions; unrelated assertions,
  production code and backlog/code-habit failures remain outside scope.
- No compatibility serializer, fallback, alias or projection is permitted.

## 2. Test Spec

Run exactly the three nodes with the local Python venv. The pre-existing
characterization intent remains intact, but Character prompt observations must
match the canonical model rather than the former permissive input shape.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Campaign-prompt serialization beside typed adjudication serialization | The campaign assertion uses a canonical `Character` and pins its complete canonical JSON representation; the adjudication, safety-bound and non-mutation assertions remain unchanged | `tests/test_prompt_canonical_package.py::test_typed_and_mapping_inputs_serialize_safely_without_mutation` |
| T-1.2 | Exact rules, monster and campaign prompt formats | Rules and monster bytes remain pinned, while the campaign assertion supplies a canonical Character and expects strict canonical model JSON plus the unchanged entity lines and directives | `tests/test_prompt_canonical_package.py::test_rules_monster_and_campaign_formats_are_pinned` |
| T-1.3 | Repeatability and input immutability across pure builders | The campaign builder receives a canonical Character; repeated output, prompt purity and unchanged state/entity/history inputs remain observable, with no permissive Character round-trip asserted | `tests/test_prompt_canonical_package.py::test_pure_builders_are_repeatable_and_do_not_mutate_inputs` |

## 3. Work Packages

### WP-1: Update the three strict Character prompt characterizations
- **Code-writer:** Python Developer
- **Files:** `tests/test_prompt_canonical_package.py`.
- **Inputs:** SPEC-0063's strict `build_campaign_prompt_suggestion_prompt`
  implementation validates with `app.models.character.Character` and serializes
  its canonical JSON. The only authorized failing nodes are T-1.1 through T-1.3.
- **Outputs:** Canonical Character fixtures and directly affected expected prompt
  JSON/assertions inside exactly T-1.1 through T-1.3. Inputs and observations
  unrelated to Character serialization in those tests remain unchanged.
- **Acceptance criteria:** Run this exact command successfully:
  `./venv-dnd-server/bin/python -m pytest -q
  tests/test_prompt_canonical_package.py::test_typed_and_mapping_inputs_serialize_safely_without_mutation
  tests/test_prompt_canonical_package.py::test_rules_monster_and_campaign_formats_are_pinned
  tests/test_prompt_canonical_package.py::test_pure_builders_are_repeatable_and_do_not_mutate_inputs`.
  T-1.1 through T-1.3 pass. No other test node or file is edited. No production
  file changes. The Character fixtures are canonical, expected output is the
  strict validated/defaulted JSON, and generic Pydantic or sparse legacy
  Character serialization is not expected. No compatibility behavior, alias,
  coercion, projection, serializer, fallback or production shim is added.
- **Patterns used/created:** PAT-SPEC-001 and PAT-ARCH-026 applied; none created.

## 4. Other Details
- **Risks:** Broadly rewriting the characterization file could hide unrelated prompt regressions; restrict edits to the three named nodes.
- **Rollback plan:** Revert only the authorized assertions/fixtures in WP-1.
- **Patterns applied/created:** PAT-SPEC-001, PAT-ARCH-026; none created; no new pattern.
- **Non-goals:** Production, compatibility, ADR, backlog, unrelated full-suite/code-habit failures, schema, frontend or dependency changes.
