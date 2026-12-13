---
id: SPEC-0072
requirement: REQ-0080
adr: null
status: draft
date: 2026-12-12
---

# Encounter Tool Behavior Coverage

## 1. Requirement
REQ-0080; [requirement log row](../requirements/LOG.md#req-0080). ADR: none.
- Add tests only; leave production code unchanged.
- Tests use inline creature catalogs and injected deterministic RNG; no network, model, or filesystem dependency.
- Exercise both observable tool behavior and the actual `ToolService` discovery/invocation path.
- Keep the scope separate from REQ-0079's repository, turn/SQLite, world-mention, and domain-boundary work.

## 2. Test Spec
Write assertions before any implementation changes; this work has no implementation changes. Use pytest with small inline catalogs and a deterministic RNG whose `choice` records the candidates and returns a known entry. The tests must pass without network or Ollama.

### WP-1
- **E-T1 — Inclusive CR filtering and rendering:** Call `run("cr_min=1/2 cr_max=1", ...)` against, in order, creatures `{id: "below", name: "Below", cr: "1/4"}`, `{id: "lower", name: "Lower Boundary", cr: "1/2"}`, `{id: "upper", name: "Upper Boundary", cr: 1}`, and `{id: "above", name: "Above", cr: 1.25}`. Assert the RNG receives only Lower Boundary and Upper Boundary in source order; have it select Upper Boundary. Assert exact text `Random Encounter\n\nMonster: Upper Boundary\nCR: 1.0` and metadata `{"tool": "encounter", "monster_id": "upper", "monster_name": "Upper Boundary", "cr": 1.0, "region": None, "edition": None, "candidate_count": 2, "selection_method": "random_filtered"}`. Target: `tests/test_encounter_tool.py`.
- **E-T2 — Combined filters and level defaults:** Call `run("level=5 region=FOREST edition=2014", ...)` with first match `{id: "forest-scout", name: "Forest Scout", cr: 2, regions: ["forest"], edition: "5e"}`, second match at CR 4 tagged forest/2014, and near misses outside CR 2–4, outside forest, or edition 2024. Assert only the two matches reach the RNG in source order; selecting Forest Scout returns exact text `Random Encounter\n\nMonster: Forest Scout\nCR: 2.0\nRegion Filter: forest\nEdition Filter: 2014` and metadata with id `forest-scout`, CR 2.0, normalized filters, and `candidate_count: 2`. Target: `tests/test_encounter_tool.py`.
- **E-T3 — Invalid input has no random side effect:** Parametrize `level=0`, `region=Atlantis`, `edition=2025`, and `cr_min=3 cr_max=2`. Assert `ToolError` messages respectively equal `Level must be between 1 and 20.`, `Unknown region 'atlantis'.`, `Edition must be 2014 or 2024.`, and `cr_min cannot be greater than cr_max.`; the RNG is never called. Target: `tests/test_encounter_tool.py`.
- **E-T4 — Help, missing catalog, and empty matches:** Assert `run("help", {})` returns exactly `{"text": encounter.HELP, "meta": {"tool": "encounter", "help": True}}` without choosing. Missing or empty creatures raise `The creature catalog is empty or unavailable.`; a nonempty catalog filtered to zero matches raises `No creatures match the requested filters.` Target: `tests/test_encounter_tool.py`.

### WP-2
- **E-T5 — Real discovery and invocation:** Construct `ToolService` with discovery enabled, a server catalog containing a forest CR-1/2 5e `Server Goblin` with id `server-goblin`, and deterministic RNG. Assert `list_tools()["encounter"] == "app.intelligence.tools.encounter"`; invoke with `level=1 region=forest edition=2014` and `client_context={"reference": {"creatures": []}}`. Assert the server catalog wins and the result is exactly `{"text": "Random Encounter\n\nMonster: Server Goblin\nCR: 0.5\nRegion Filter: forest\nEdition Filter: 2014", "meta": {"tool": "encounter", "monster_id": "server-goblin", "monster_name": "Server Goblin", "cr": 0.5, "region": "forest", "edition": "2014", "candidate_count": 1, "selection_method": "random_filtered"}}`. Target: `tests/test_encounter_tool_service.py`.

## 3. Work Packages

### WP-1: Characterize encounter's public behavior
- **Code-writer:** Python Developer
- **Files:** `tests/test_encounter_tool.py`
- **Inputs:** Existing `app.intelligence.tools.encounter.run` contract; construct all creatures and deterministic RNG locally in this test file. Do not use database, session, worker, or model fixtures.
- **Outputs:** Focused public-entrypoint tests for filtered selection, rendering/metadata, input validation, and catalog/no-match behavior.
- **Acceptance criteria:** E-T1–E-T4 pass and assertions distinguish the specified observable outputs and side effects. Keep every catalog synthetic and every selection deterministic. Do not edit `app/intelligence/tools/encounter.py` or any other production file.
- **Patterns used/created:** PAT-ARCH-004 (accepted); PAT-ARCH-006 (accepted); no pattern created or changed.
- **Command:** `./venv-dnd-server/bin/python -m pytest -q tests/test_encounter_tool.py`

### WP-2: Verify ToolService discovery and invocation
- **Code-writer:** Python Developer
- **Files:** `tests/test_encounter_tool_service.py`
- **Inputs:** Existing `ToolService` discovery and `invoke` APIs; create a local catalog and deterministic RNG in this test file, independent of WP-1 fixtures.
- **Outputs:** An integration behavior test invoking the discovered `encounter` module through a real `ToolService`, not a directly imported helper.
- **Acceptance criteria:** E-T5 passes with discovery enabled; the test proves the module is registered under the `encounter` name, invocation applies the requested filters, a client catalog cannot replace the server default catalog, and the returned normalized payload contains the exact expected selection text and metadata. Do not edit production code or depend on SQLite, turns, world mentions, or domain boundary behavior.
- **Patterns used/created:** PAT-ARCH-004 (accepted); PAT-ARCH-006 (accepted); no pattern created or changed.
- **Command:** `./venv-dnd-server/bin/python -m pytest -q tests/test_encounter_tool_service.py`

Run both new files together after both packages: `./venv-dnd-server/bin/python -m pytest -q tests/test_encounter_tool.py tests/test_encounter_tool_service.py`. Check style with `./venv-dnd-server/bin/ruff check tests/test_encounter_tool.py tests/test_encounter_tool_service.py` and `./venv-dnd-server/bin/black --check tests/test_encounter_tool.py tests/test_encounter_tool_service.py`.

## 4. Other Details
- **Risks:** Tests that assert private helper details would be brittle; assert public outputs, selected candidates, exceptions, and RNG effects instead.
- **Rollback plan:** Remove only the two new test files if coverage is invalidated; production behavior is untouched.
- **Patterns applied/created:** PAT-ARCH-004 accepted; PAT-ARCH-006 accepted; none created or changed.
- **Non-goals:** Production edits, test changes for REQ-0079, SQLite/turn persistence, repo_helpers, world-mentions, domain boundaries, stochastic quality, and real model/reference-data integration.
