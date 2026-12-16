# Vox Magistri: Executive Architecture Brief

**For:** AI architecture and delivery leaders  
**Purpose:** Orient a busy executive audience to what the solution is, how it
works, why its architecture matters, and what would be required for enterprise
adoption.  
**Snapshot:** 9 December 2026

> **Maturity boundary:** This is a local-first, single-user proof of solution
> design—not a production platform, security certification, compliance position,
> or claim of enterprise availability and scale. The standing project charter
> intentionally excludes productionization and multi-tenancy
> ([project constraints](constraints.md)).

**Evidence key:** **Fact** is supported by checked-in source. **Interpretation**
is an architectural judgement. **Open question** identifies a decision or
missing evidence.

## Executive summary

**Fact.** Vox Magistri is an AI-assisted Dungeon Master application comprising a
React/TypeScript client, FastAPI backend, deterministic game-domain services,
SQLite persistence, curated rules data, and a locally hosted Ollama model
([frontend package](../frontend/package.json),
[service composition](../app/services/build_services.py),
[runtime settings](../settings.json)).

**The architectural proposition is simple:** use generative AI where it adds
value—narration and assistance—while keeping state, rules-sensitive actions,
turn lifecycle, and audit history inside explicit server-side boundaries.

**Interpretation.** The most useful thing to assess is not the game itself. It
is the design pattern for a controlled AI application:

- the model is behind one governed service boundary;
- deterministic workflows own consequential state;
- reference material is distinguishable from model-generated content;
- durable receipts and audit records support traceability;
- APIs, decisions, tests, and engineering patterns are checked in with the code.

```mermaid
flowchart LR
    U[Player] --> C[React client]
    C -->|REST / WebSocket| A[FastAPI boundary]
    A --> D[Domain and turn services]
    A --> I[Inference service]
    D --> S[(SQLite)]
    I --> S
    I -->|Local HTTP| O[Ollama model]
    D --> R[Curated reference data]
    R --> I
```

## Solution essentials

### 1. User experience

The React client provides the campaign and game interaction layer. It obtains
state through typed REST calls and receives model progress and results through
WebSocket events
([frontend guide](../frontend/README.md), [API wiring](../app/factory.py)).

### 2. Application and domain boundary

FastAPI owns validation, versioned `/api/v1` routes, and transport concerns.
Routers call services through a central composition boundary rather than
reaching into persistence directly
([application factory](../app/factory.py),
[service dependencies](../app/deps.py)).

Turn, encounter, mutation, action-economy, and draft services handle the
deterministic game workflow. Their purpose is to ensure that state changes do
not depend on an LLM interpreting or applying them
([service composition](../app/services/build_services.py)).

### 3. Model boundary

All Ollama traffic is owned by `OllamaInferenceService` and its client. The
service serializes model work, queues requests, supports cancellation and
streaming, publishes typed events, and writes the final result through the
shared store
([inference service](../app/services/inference_service.py),
[Ollama client](../app/intelligence/client.py)).

**Fact.** Tools and transports do not have independent model clients; the
repository enforces this as an architecture rule
([pattern index](patterns/INDEX.md)).

### 4. Data and traceability

SQLite holds sessions, messages, character and encounter state, world
knowledge, mutation audit records, turn drafts, committed turns, and display
receipts. The schema evolves through an ordered, additive `user_version`
migration ladder
([SQLite store](../app/services/repos.py)).

Curated species, weapons, rules, and creature data are checked into the
repository, loaded at startup, and served as read-only reference material
([service composition](../app/services/build_services.py),
[pattern index](patterns/INDEX.md)).

Message corrections are non-destructive: revisions and canon status are
preserved so later prompts can distinguish accepted history from excluded
material ([message helpers](../app/services/messages.py)).

### 5. Integration

The backend exposes three delivery patterns, while the React client uses REST
for state operations and WebSocket for live inference events:

| Interface | Purpose |
|---|---|
| REST API | Session, campaign, reference, world, encounter, mutation, and turn operations |
| SSE | Backend endpoint for ordered inference events for one submitted message; not used by the React client |
| WebSocket | Current client transport for live tokens, status, cancellation, and durable result events |

The contracts are versioned and checked in
([OpenAPI](api/openapi.json), [WebSocket contract](api/websocket.md)).

## Why the architecture is credible

| Design choice | Executive significance |
|---|---|
| **One model boundary** | Prevents each feature from inventing its own model path, failure handling, concurrency, or prompt controls. |
| **Server-owned state transitions** | Keeps consequential game mutations deterministic, typed, auditable, and independent of generated text. |
| **One session-store boundary** | Gives REST, WebSocket, and snapshots a consistent source of truth rather than separate transport-specific state. |
| **Grounded versus generated content** | Allows reference-backed results to be identified distinctly from fallback model knowledge. |
| **Durable audit and turn receipts** | Supports reconstruction of “what changed, why, and with which committed input.” |
| **Architecture expressed as code and tests** | Patterns, API contracts, migration rules, and CI checks reduce undocumented architectural drift ([CI workflow](../.github/workflows/ci.yml)). |

**Interpretation.** This is the strongest signal for a solution-design
discussion: the AI is deliberately placed inside a wider deterministic system,
not used as the system of record.

## Runtime and operating posture

**Fact.** The documented runtime is developer-local:

- React/Vite on `127.0.0.1:5173`
- FastAPI/Uvicorn on `127.0.0.1:5000`
- SQLite at `./dnd.db`
- Ollama on `127.0.0.1:11434`

The supplied launcher starts the frontend and backend as local processes
([restart script](../restart.sh), [settings](../settings.json)).

**Fact.** CI runs backend linting, formatting and tests, followed by a frontend
production build ([CI workflow](../.github/workflows/ci.yml)).

**Open questions for an enterprise operating model:**

- Where will the client, API, state, and model execute?
- Who owns model risk, application support, data stewardship, and platform
  operations?
- What are the target availability, recovery, scale, retention, privacy, and
  residency requirements?
- What identity, authorization, secrets, observability, incident, and change
  controls are required?
- How will prompt injection, unsafe output, model drift, evaluation, and human
  approval be governed?

None of those concerns should be read as implemented because the logical
boundaries exist.

## Security, assurance, and maturity gaps

| Area | What is evidenced | What is not yet evidenced |
|---|---|---|
| Access | Routes requiring local access validate a bearer token against the configured `auth.local_dev_token`; input/output use typed models ([service dependencies](../app/deps.py)). | Enterprise identity, roles, scoped authorization, secrets management, workload identity |
| AI control | One inference boundary, bounded prompt inputs, explicit source attribution, cancellation and failure handling | Model-risk assessment, adversarial testing, output policy, evaluation suite, human-oversight policy |
| Data | Durable local state, migrations, canon history, mutation and turn records | Classification, retention, deletion, backup/restore, encryption, residency, privacy assessment |
| Operations | CI checks and local startup/shutdown handling | Production telemetry, SLOs, runbooks, incident response, capacity tests, HA/DR |
| Governance | Decisions, patterns, contracts, and specifications are versioned beside code ([pattern index](patterns/INDEX.md)) | Enterprise ownership, approval workflow, control mapping, regulatory accountability |

> **Important:** The local token dependency compares the supplied token with a
> configured shared credential ([service dependencies](../app/deps.py)). It
> does not establish user identity, provide roles, or constitute production
> authentication.

## Leadership decisions and discussion prompts

1. **What is the intended product outcome?** Is this a demonstration,
   an internal tool, or the foundation for an enterprise service?
2. **Where must AI add value?** Preserve the boundary between generated
   narration/assistance and deterministic, state-changing workflows.
3. **What controls are mandatory?** Define identity, model-risk, data,
   observability, security, and human-approval requirements before selecting
   deployment technology.
4. **Which parts should remain local versus enterprise-managed?** Model
   locality, data residency, persistence, secrets, and operational ownership
   need explicit choices.
5. **What evidence is required for promotion?** Agree the minimum threat model,
   evaluation suite, recovery test, load test, audit evidence, and ownership
   model.

**Bottom line:** Vox Magistri demonstrates a disciplined AI application
architecture in miniature. Its value is the clarity of its boundaries and
traceability—not a claim that those boundaries alone constitute an
enterprise-ready platform.
