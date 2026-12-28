# Vox Magistri

Vox Magistri is a local AI Dungeon Master application for running and persisting
tabletop roleplaying campaigns. A FastAPI backend coordinates game state and
Ollama-backed narration, while a React interface provides the playboard,
campaign tools, characters, combat tracking, and reference browsing.

## Features

- Campaign and session creation with persistent character data
- Ollama-generated opening narration, chat, and `/narrate` replies
- Structured turn drafting, validation, preview, and commit workflows
- Character, inventory, party, action-economy, and encounter state
- World entities, campaign notes, canon corrections, and narration references
- Combat tracking and auditable game-state mutations
- Curated class, species, weapon, creature, and rules-reference data
- Slash tools for rolls, attacks, encounters, monsters, rules, and narration
- REST session operations and WebSocket live session updates
- React/Vite client with browser-based tests
- SQLite persistence across backend restarts

## Prerequisites

- Python 3.13
- Node.js 20
- [Ollama](https://ollama.com/) running locally

The checked-in configuration expects these Ollama models:

```bash
ollama pull qwen3.5:9b
ollama pull nomic-embed-text
```

## Quick start

From the repository root:

```bash
python3.13 -m venv venv-dnd-server
./venv-dnd-server/bin/pip install -r requirements-dev.txt
npm --prefix frontend ci
cp frontend/.env.example frontend/.env
./restart.sh
```

Then open:

- Frontend: <http://127.0.0.1:5173>
- Backend: <http://127.0.0.1:5000>
- API documentation: <http://127.0.0.1:5000/docs>

Press `Ctrl+C` to stop both development servers. To start with sample data:

```bash
./restart.sh --seed
```

The `restart.sh` script forwards additional arguments to the backend.

## Backend only

Activate the virtual environment or call its Python executable directly:

```bash
./venv-dnd-server/bin/python -m app.main --debug
```

Useful backend flags:

```text
--host HOST    Override the bind host
--port PORT    Override the bind port
--seed         Seed sample data
--no-tools     Skip tool discovery
--debug        Enable Uvicorn reload and debug logging
```

The backend host and port default to the typed values in `settings.json`.
Use `VOX_MAGISTRI_SERVER__HOST` and `VOX_MAGISTRI_SERVER__PORT` for process
overrides. Explicit `--host` and `--port` arguments take priority.

## Frontend only

```bash
cd frontend
npm ci
cp .env.example .env
npm run dev
```

By default, the checked-in environment example keeps the development token and
uses same-origin relative `/api` requests. Vite proxies `/api` to the local
backend for both development and preview, including WebSocket upgrades:

```dotenv
VITE_API_TOKEN=dev
```

Set an absolute `VITE_API_BASE_URL` only when the frontend should bypass that
same-origin proxy, for example
`VITE_API_BASE_URL=https://api.example.test`. The WebSocket client uses the
configured host with `ws:`/`wss:` or, by default, the browser's current origin.

See [frontend/README.md](frontend/README.md) for frontend-specific commands.

## Configuration

Runtime configuration is stored in [settings.json](settings.json) and loaded
through the typed Pydantic models in [app/config.py](app/config.py). Its major
namespaces are:

- `ollama`: API URL, active/verifier model selection, embedding model, and timeout
- `llm_models`: shared role temperatures, context/`think` behavior, sampler defaults, and per-model overrides
- `app`: runtime and history limits
- `server`: backend host, port, and allowed origins
- `tools`: tool discovery
- `prompts`: narration, adjudication, voice, and rules context
- `world`: world guidance and entity-mention settings
- `database`: SQLite connection URL
- `auth`: local development token settings
- `logging`: log level and directory

Nested values can be overridden only with the `VOX_MAGISTRI_` prefix and a
double-underscore namespace separator, for example
`VOX_MAGISTRI_OLLAMA__ACTIVE_MODEL` or `VOX_MAGISTRI_DATABASE__URL`.

The default database is `./dnd.db`. It is created on the first backend run and
persists sessions, messages, characters, world data, encounters, and turn
history. Delete it to start with an empty local database.

## API

The backend exposes versioned endpoints under `/api/v1`, including:

- `/sessions`: session creation, messages, corrections, regeneration, and
  cancellation
- `/sessions/{session_id}/opening`: idempotent opening narration
- `/sessions/{session_id}/turn-workflow`: turn draft, preview, restart, cancel,
  and commit operations
- `/characters`: canonical character listing and reads
- `/sessions/{session_id}/encounter`: encounter and participant management
- `/sessions/{session_id}/mutations`: typed game-state mutations and audit data
- `/world`: world entities and campaign notes
- `/reference`: classes, species, weapons, rules, and creatures
- `/intel`: model status, tool discovery/invocation, and session snapshots
- `/campaigns`: campaign prompt assistance
- `/about`: curated application and runtime metadata
- `/ws/sessions/{session_id}`: real-time session events

Interactive documentation is generated by FastAPI at `/docs` and `/redoc`.

## Testing and checks

Run the full local gate used by CI:

```bash
scripts/gate.sh
```

It runs pytest, Ruff, Black, frontend dependency installation, Vitest, and the
frontend production build. Run it after all coordinated work packages for a
requirement are complete, or earlier for a risky cross-cutting change.

After each work package, run the curated cross-cutting regression suite:

```bash
scripts/quick-regression.sh
scripts/quick-regression.sh --frontend  # also run the frontend smoke set
```

For a focused backend test:

```bash
scripts/gate.sh tests/test_x.py -k test_name
```

Pytest generates `htmlcov/index.html` by default. Use `--no-cov` to skip coverage.
Focused runs through `scripts/gate.sh` already disable coverage.

Run frontend checks separately when iterating on the client:

```bash
npm --prefix frontend test
npm --prefix frontend run build
```

## Repository map

```text
app/
  api/v1/          FastAPI routes
  intelligence/    prompting, Ollama integration, and pluggable tools
  models/          character, inventory, party, and encounter domain models
  repos/           composed SQLite repositories and migration owner
  reference/       checked-in reference data and loaders
  schemas/         API and workflow contracts
  services/        application services and workflow orchestration
frontend/
  src/App.tsx      application composition and session lifecycle
  src/features/    feature-owned React components and behavior
  src/hooks/       shared client lifecycle hooks
  src/shared/      shared API, domain, shell, and UI modules
  src/styles/      layered global styles and feature-local CSS modules
tests/             backend test suite
docs/              architecture decisions, specs, and project patterns
scripts/           gate, data ingestion, and maintenance commands
```

The architectural entrypoint is [app/main.py](app/main.py). It constructs the
repositories and services and then passes them to
[app/factory.py](app/factory.py), which wires the FastAPI application.

## Local-development scope

Vox Magistri currently targets a trusted local development environment. The
default bearer token is `dev`, SQLite stores local data, and CORS is configured
for the Vite development server. The current authentication mechanism is not a
production security boundary.

Reference-data provenance and licensing information is maintained in
[app/reference/ATTRIBUTION.md](app/reference/ATTRIBUTION.md).
