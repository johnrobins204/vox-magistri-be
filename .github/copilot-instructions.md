# vox-magistri-be — Agent Instructions

FastAPI backend for an AI Dungeon Master server. A local Ollama model generates
narration/adjudication. The React client is in `frontend/` within this repository.

## Architecture
- `app/main.py` — CLI entrypoint (`python -m app.main`). Builds repositories and
  services, creates the FastAPI app, then runs uvicorn.
- `app/factory.py` — `create_app(services=...)` builds the FastAPI app, stores
  collaborators on `app.state.services`, registers routers and CORS, and owns
  lifespan startup/shutdown cleanup.
- `app/config.py` — Typed Pydantic `Settings` loaded from root `settings.json`
  (namespaces: ollama, app, server, tools, prompts, world, database, auth,
  logging). Use `get_settings()` / `get_namespace()` / `get()`, never read
  `settings.json` directly elsewhere.
- `app/deps.py` — FastAPI dependency providers. Request handlers receive named
  collaborators through `Depends`; providers normally resolve from
  `request.app.state.services`. `set_services()` maintains the module fallback
  for non-request callers and existing tests.
- `app/services/build_services.py` — Constructs the runtime service dictionary:
  session/world repositories plus encounter, tool, inference, reference,
  mutation, turn-workflow, and turn-draft collaborators.
- `app/repos/` — `SqliteSessionStore` is the composed `SessionStore` facade over
  focused session, message, character, turn, and world repositories. The shared
  `SqliteDatabase` in `app/repos/db.py` owns the stdlib `sqlite3` connection,
  lock, migrations, recovery, and close lifecycle. Every conversation transport
  uses the facade through `get_session_store()`.
- Persistence — The default database URL is `sqlite:///./dnd.db`; tests use
  `:memory:`. Sessions and messages survive restarts, interrupted `queued` /
  `running` messages are marked `error` on open, and the schema follows the
  `user_version` migration ladder (PAT-ARCH-008). Characters are canonical rows
  in `characters`, linked to sessions through `session_characters`; the legacy
  `sessions.character` column is not the runtime authority.
- `app/api/v1/*` — Versioned REST and WebSocket adapters. Session, opening,
  turn-draft/commit, encounter, mutation, character, world, reference,
  intelligence/tool, campaign, and About routes are all registered in
  `app/factory.py`. The only WebSocket is
  `/api/v1/ws/sessions/{session_id}`. Shared submission, correction, regeneration,
  and snapshot logic belongs in `app/services/messages.py`, not in transports.
- `app/intelligence/` — Ollama client, registered inference workflows, stream
  orchestration, adjudication, and slash-tool dispatch. Canonical prompt text
  lives below `app/intelligence/prompts/`; production callers import its
  facade. `app/intelligence/client.py` owns HTTP/NDJSON Ollama transport.
- `app/intelligence/tools/` — Pluggable roll, attack, encounter, monster, rules,
  and narration tools. Follow `.github/instructions/tools.instructions.md`.
- `frontend/src/` — React/Vite application organized by `features/`, `shared/`,
  and `styles/`.

## Known gaps / traps (verified, not guesses)
- Tool discovery goes through `app.intelligence.tools.discover_tool_modules`, called by `ToolService.reload_tools()`; `tool_handler.get_registry()` shares it. Import failures are logged, not swallowed.
- All Ollama/model traffic must go through the public `OllamaInferenceService` interface so chat, narration, tools, and future callers share the serialization lock. Never reach into `.client`/`._client` or add another HTTP/model entry point. Add a regression test that fails if a new path bypasses the service.
- The inference service supports queued streaming, cancellation, health probes,
  one-shot generation, embeddings, and registered ephemeral workflows. The
  only the WebSocket adapter consumes live worker-owned events. It does not call
  Ollama directly.
- App shutdown uses the FastAPI lifespan handler in `app/factory.py` to close
  inference resources and the SQLite repository. Do not reintroduce
  deprecated `@app.on_event` hooks.

## Conventions
- Errors: catch the narrow failures an operation can handle. At true lifecycle
  or transport boundaries, a broad exception may be used only when it is
  immediately logged with `logger.exception(...)` and the boundary explicitly
  remains fail-soft.
- Logging: use `app.services.logger.get_logger(__name__)`, not the stdlib `logging` module directly. Logs are JSON-formatted.
- Services are composed as a plain dictionary, while FastAPI routes receive
  named collaborators through `Depends`. Do not add a new service locator or
  per-route construction path.
- Settings: add new config under the right namespace in both `app/config.py` (Pydantic model) and `settings.json` (actual values).

### Code-habit rules (REQ-0062)
- This is a pre-launch development environment. Backward compatibility is not a
  decision driver and MUST NOT be prioritized over the cleanest current shape.
- Do not add compatibility aliases, backward-compatibility shims, migration
  wrappers, dual constructor/field names, or deprecation paths; reshape existing
  callers and stored contracts directly. Add compatibility only when the human
  explicitly requests a named external boundary.
- Type collaborators with a small Protocol; do not probe with `callable(getattr(...))`.
- Give collaborators one constructor shape; do not accept `store` and `session_store` aliases.
- Do not silently swallow exceptions. Catch specific exceptions, or mark and log a true boundary.
- Keep one failure contract per operation: return a typed failure or raise, not both for the same failure.

## Dev workflow
- Python 3.13 venv at `venv-dnd-server/` (gitignored). Activate or call binaries directly: `./venv-dnd-server/bin/python`.
- Run the server: `./restart.sh` or `python -m app.main --debug` (add `--seed` to seed sample data, `--no-tools` to skip tool discovery). The first real run creates a gitignored `dnd.db` in the working directory; sessions survive a restart. Delete `dnd.db` to start empty.
- Runtime deps: `requirements.txt`. Dev deps (pytest, ruff, black): `requirements-dev.txt` — install with `pip install -r requirements-dev.txt`.
- Tests: `pytest` (config in `pyproject.toml`, tests live in `tests/`). Use the `app`/`client` fixtures in `tests/conftest.py` (builds a real app with `:memory:` SQLite repos, no network/Ollama required).
- Lint/format: `ruff check app tests scripts` and `black --check app tests scripts`.
- Frontend: `npm ci`, `npm run test` (`vitest run`) and `npm run build` in `frontend/`.
  Frontend-local React/TypeScript scope:
  [.github/instructions/frontend.instructions.md](instructions/frontend.instructions.md).
- CI (`.github/workflows/ci.yml`) runs the same Python and frontend scopes. Run
  `scripts/quick-regression.sh` after every work package and `scripts/gate.sh`
  once all coordinated work packages are complete or a risky cross-cutting
  change warrants it. The full gate runs pytest, ruff, black, then frontend
  install/test/build.
- Do not call a feature complete because its isolated helpers have tests. Verify that production wiring has a real caller, exercise the end-to-end or integration path where practical, and record any manual-only gap as incomplete rather than implying runtime coverage.

## Coworking workflow (requirements → architecture → spec → implement → wrap-up)
For any non-trivial requirement, need, or desired outcome, use the **Coworking
Orchestrator** custom agent instead of free-form changes. It runs three steps:
restate the requirement in RFC 2119 language and log it (`scripts/backlog.py add`
adds the canonical `.github/BACKLOG.json` entry and regenerates the read-only
`docs/requirements/LOG.md` view) →
architecture review via the **Senior Architect**
agent (decides if an ADR is needed, writes it under `docs/adr/` with a weighted
rubric from `docs/constraints.md`) → spec via the **Spec Writer** agent
(test-spec-first, then self-contained work packages, under `docs/specs/`).
Every step MUST consult `docs/patterns/INDEX.md` before producing new
architecture, specs, or code — new patterns can be authored freely at
`status: proposed`, but changing an `accepted` pattern requires the architect
plus explicit human sign-off. `docs/constraints.md` is the standing charter:
this is a solo, part-time hobby project — prefer the smallest edit, avoid
speculative abstraction, and don't scope-creep toward production hardening.

After the spec: one of three code-writers executes a work package at a time,
test-first: the **Python Developer** owns backend/tooling code, the **React
Developer** owns component behavior and TypeScript integration, and the **CSS
Developer** owns visual styling and responsive behavior. The **Session Cleanup
Agent** then runs the applicable checks, verifies against the spec, updates the
backlog and stages changes with a drafted commit message — you review and
commit. Orchestrators offer these as handoff buttons; `/new-req` and `/wrap-up`
skills start the first and last stage.

Route a work package to exactly one code-writer. Split cross-layer requirements
into coordinated packages; do not ask one code-writer to absorb another layer.
CSS follows `primitives -> semantics -> components -> modules`, dependencies
point leftward only, `frontend/src/index.css` is the one global import owner,
and each CSS module is imported only by its owning component. Keep CSS,
lint/tooling, and workflow/docs as separate routes: CSS belongs to the CSS
Developer, frontend structural TypeScript/Vitest checks to the React Developer,
Python governance checks to the Python Developer, and workflow/docs to a
documentation/tooling package. Workflow/docs, a documentation-only route that
records decisions, ownership, evidence, handoffs, and package verification
without editing application or visual sources, must not implement CSS or
product behavior.

Every implementation package is test-first. Proposed semantic, ADR or pattern
changes block implementation until explicit human acceptance. Changing an
accepted pattern requires architect review plus explicit human sign-off;
accepted status is never inferred from a draft.

## Token-lean workflow rules
Repository-wide policy for agent configuration follows
[PAT-ARCH-024](../docs/patterns/architecture/PAT-ARCH-024-agent-configuration-layers.md).
Keep one canonical instruction source, use narrow scoped guidance, preserve
distinct role/tool contracts, and verify changes with executable evidence.
Consult `docs/patterns/INDEX.md` before new architecture, specs, or code;
accepted patterns and ADRs require explicit human sign-off before semantic
changes. Prefer the smallest complete edit.

Custom-agent tool allowlists are advisory configuration only; actual security
and irreversible-action boundaries come from host tool enforcement.

Context size per model call is the main cost, so keep it small:
- `.github/BACKLOG.json` is the sole canonical requirements source;
  `docs/requirements/LOG.md` is a generated, read-only view. Mutate requirements
  only through `python scripts/backlog.py` (`next-id`, `list`, `show`, `add`,
  `set`, `task`, `add-task`, `followup`, `sync [--check]`). `add` and `set`
  regenerate the full LOG; use `python scripts/backlog.py sync` to regenerate it
  and `python scripts/backlog.py sync --check` to check drift. Never read or
  hand-edit either aggregate file. Its schema is enforced by
  `tests/test_backlog_schema.py`.
- Never read a whole spec to implement or verify one work package: use
  `python scripts/spec_slice.py SPEC-NNNN [WP-n | --list]`. New specs stay under
  20,000 bytes and new ADRs under 10,000 bytes (enforced in `tests/test_patterns.py`).
- Configuration experiments may use the lightweight paired trial in
  `docs/evaluations/agent-configuration/README.md`; record results with
  `RESULT.template.md`, use fresh worktrees/copies, change one variable, and
  require no service, dependency, secret or external benchmark.
- Pattern rules that can be checked live in `tests/test_patterns.py` and are listed
  in the INDEX "Mechanically enforced" table; do not open those pattern docs just to
  re-check a rule. Prefer adding a check to the linter over adding prose.
- While iterating, run only the tests you touched:
  `scripts/gate.sh tests/test_x.py -k name`. This focused mode disables coverage.
  Run `scripts/quick-regression.sh` after each package (`--frontend` for client
  packages). Run the full `scripts/gate.sh` once the coordinated work packages
  for the requirement are complete.
- Do not open `docs/specs/`, `docs/adr/`, `docs/from_consultant/`, `dnd_data/` or
  `app/reference/*.json` unless the task names them; they are large and rarely needed.
- Subagents get ids and file paths, not pasted document contents, and return short
  summaries, not diffs or passing logs.

