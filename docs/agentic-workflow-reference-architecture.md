# Agentic Workflow Reference Architecture

## Purpose

This document is the current reference architecture for the environment that
builds and verifies Vox Magistri. It describes repository-owned instructions,
roles, artifacts, controls, and commands. It is not the application architecture;
the Vox Magistri runtime appears only as the subject being delivered.

This is a living current-state reference, not a historical audit. Completed
milestones, former directory layouts, retired tools, and past gap reports belong
in git history or scoped review artifacts rather than this document.

## 1. Design intent

The workflow is a **human-gated, document-driven delivery system** for a solo,
part-time hobby project. It is designed to:

- keep the human owner in control of irreversible decisions and commits;
- separate requirement, architecture, specification, implementation, and
  verification responsibilities;
- bound model context with narrow instructions and sliced work packages;
- preserve traceability from requirement to tests;
- convert checkable architecture rules into executable evidence;
- keep CSS, React/TypeScript, Python, and workflow documentation ownership
  distinct.

The standing charter in [constraints.md](constraints.md) supplies the decision
rubric. It favors the smallest complete edit, reversibility, maintainability for
one developer, and reuse of existing dependencies. Production hardening,
multi-tenancy, scale, and speculative compatibility are not implicit goals.

## 2. System boundaries

```mermaid
flowchart LR
    H["Human owner<br/>(intent, acceptance, commit)"]
    subgraph IDE["Copilot-enabled editor host"]
        P["Primary assistant"]
        A["Repository-defined agents"]
        T["Tools and language services"]
    end
    subgraph REPO["Repository"]
        I["Instructions and role definitions"]
        G["Backlog and governance artifacts"]
        S["Application source and tests"]
        V["Gate, linters, and CI"]
    end
    H <--> P
    P --> A
    P --> T
    A --> T
    T --> I
    T --> G
    T --> S
    T --> V
    H -- "review and commit" --> S
    V -- "feedback" --> H
```

Repository files control workflow behavior; the editor host supplies the runtime,
tool execution, agent routing, and session state. The host is not versioned in
this repository and may change independently of it.

The application's Ollama runtime is separate from the agent workflow. It is
application infrastructure, not the model used by the coding agents.

## 3. Layered configuration model

| Layer | Responsibility | Current owner |
|---|---|---|
| Repository policy | Architecture summary, conventions, coworking lifecycle, token-lean rules | [`.github/copilot-instructions.md`](../.github/copilot-instructions.md) |
| Entry pointer | Short route into repository policy and common commands | [`AGENTS.md`](../AGENTS.md) |
| Scoped guidance | Rules loaded only for tests, tools, or frontend work | [`.github/instructions/`](../.github/instructions/) |
| Agent roles | Per-role responsibilities, tool declarations, constraints, and handoffs | [`.github/agents/`](../.github/agents/) |
| Skills | User-invoked entry points for creating work, reviewing priorities, and wrapping up | [`.github/skills/`](../.github/skills/) |
| Governance artifacts | Requirements, decisions, specs, patterns, and the charter | [`.github/BACKLOG.json`](../.github/BACKLOG.json), [`docs/`](.) |
| Executable evidence | Tests, linters, formatters, package checks, and CI | [`scripts/gate.sh`](../scripts/gate.sh), [`tests/`](../tests/), [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) |

The always-on policy is intentionally concise. Scope-specific and role-specific
instructions carry detail only when that scope is active.

### Scoped instruction ownership

| Scope | Instruction file | Responsibility |
|---|---|---|
| `frontend/**` | [frontend.instructions.md](../.github/instructions/frontend.instructions.md) | React/TypeScript conventions, Vitest, accessibility, CSS ownership |
| `tests/**` | [tests.instructions.md](../.github/instructions/tests.instructions.md) | Fixture use, spec traceability, backlog integrity, test commands |
| `app/intelligence/tools/**` | [tools.instructions.md](../.github/instructions/tools.instructions.md) | Tool discovery, context trust, inference boundary, store access, testing |

## 4. Agent roles

The repository defines eight specialized agents.

| Agent | Purpose | Tool posture | May delegate |
|---|---|---|---|
| Coworking Orchestrator | Restate and log a requirement, obtain architecture review, obtain a spec | Read, search, execute, agent | Architect, Spec Writer, Python, React, CSS |
| Senior Architect | Decide whether an ADR is required, score options, and write or amend architecture artifacts | Read, search, edit | No |
| Spec Writer | Create a test-first spec and self-contained work packages | Read, search, edit | No |
| Python Developer | Implement exactly one backend, tooling, or Python-governance package | Read, search, edit, execute | No |
| React Developer | Implement one frontend behavior, integration, or TypeScript work package | Read, search, edit, execute | No |
| CSS Developer | Implement one frontend styling, responsive, or visual-behavior package | Read, search, edit, execute | No |
| Code Reviewer Subagent | Audit a diff against the requirement, spec, tests, and patterns | Read, search | No |
| Session Cleanup Agent | Verify work, update backlog state, stage changes, and draft the commit message | Read, search, execute, agent | Code Reviewer |

### Role boundaries

- The orchestrator coordinates; it does not perform architecture or spec
  analysis.
- The Senior Architect and Spec Writer author decisions and plans but do not
  execute commands.
- The three code-writers are mutually scoped:
  - **Python Developer:** backend, scripts, and Python governance;
  - **React Developer:** React/TypeScript structure, behavior, client data flow,
    and structural Vitest coverage;
  - **CSS Developer:** visual styling, cascade architecture, responsive behavior,
    and minimal TSX required to apply styles.
- Workflow and documentation tooling is a separate documentation package and
  does not absorb CSS or product behavior.
- The Code Reviewer is read-only.
- Cleanup may stage files and draft a message but does not commit or push.

Tool declarations are repository policy. Actual capabilities and irreversible
action boundaries are enforced by the host runtime.

## 5. Skills and request routing

| Skill | Current entry point | Effect |
|---|---|---|
| `new-req` | User invokes with a requirement | Starts the Coworking Orchestrator |
| `wrap-up` | User invokes after implementation | Starts the Session Cleanup Agent |
| `backlog-review` | User requests prioritization or a description match triggers it | Reviews current backlog state and recommends priorities; does not implement |

The canonical file locations are:

- [new-req](../.github/skills/new-req/SKILL.md)
- [wrap-up](../.github/skills/wrap-up/SKILL.md)
- [backlog-review](../.github/skills/feature-priorities/SKILL.md)

Use the specialized workflow for governed or cross-cutting requirements. A
small, reversible, single-module change may be implemented directly and verified
with the applicable gate.

## 6. Delivery lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor H as Human owner
    participant O as Orchestrator
    participant A as Senior Architect
    participant S as Spec Writer
    participant I as Assigned writer
    participant C as Session Cleanup
    participant R as Code Reviewer
    participant V as Gate and CI

    H->>O: Requirement
    O->>O: Restate in RFC 2119 and log REQ
    O->>A: Request architecture review
    A-->>O: ADR/no-ADR decision and pattern impact
    O->>S: Request test-first specification
    S-->>O: SPEC and work packages
    O-->>H: Request acceptance of proposed decisions
    H->>H: Accept, amend, or reject
    loop One work package at a time
        H->>I: Assign one package
        I->>I: Write focused tests and implement
        I->>V: Run applicable checks
        I-->>H: Evidence and any unmet criteria
    end
    H->>C: Wrap up
    C->>V: Run applicable verification
    C->>R: Review when risk or scope requires it
    R-->>C: Spec-compliance findings
    C->>C: Update backlog and stage diff
    C-->>H: Verification summary and drafted commit
    H->>V: Commit and receive CI result
```

### Stage contract

| Stage | Responsible role | Required output | Human decision |
|---|---|---|---|
| 1. Restate and log | Orchestrator | RFC 2119 requirement and `REQ-NNNN` entry | Confirm or refine intent if needed |
| 2. Architecture review | Senior Architect | ADR or explicit no-ADR decision; affected patterns | Accept or amend proposed decisions |
| 3. Specification | Spec Writer | Test Spec, ordered work packages, file boundaries, rollback notes | Review and accept implementation direction |
| 4. Implementation | Exactly one assigned code-writer per package | Tests first, production change, focused evidence | Select the next package |
| 5. Verification and staging | Cleanup, optionally reviewer | Gate result, spec assessment, backlog update, staged diff | Review and commit |

An implementation package may not rely on an unaccepted proposed ADR, semantic
change, or pattern. Changing an accepted pattern additionally requires architect
review and explicit human sign-off.

## 7. Artifact authority and traceability

### Canonical artifacts

| Artifact | Authority | Mutation rule |
|---|---|---|
| Requirement | [`.github/BACKLOG.json`](../.github/BACKLOG.json) | Change only through `scripts/backlog.py` |
| Requirements log | [`docs/requirements/LOG.md`](requirements/LOG.md) | Generated read-only view; never hand-edit |
| ADR | [`docs/adr/`](adr/) | Senior Architect authors; human accepts or rejects |
| Pattern | [`docs/patterns/`](patterns/) plus [INDEX.md](patterns/INDEX.md) | Proposed first; accepted-pattern changes require sign-off |
| Spec | [`docs/specs/`](specs/) | Spec Writer authors; implementation reads one slice at a time |
| Charter | [constraints.md](constraints.md) | Human-owned decision constraints |
| Code and tests | git | Writers edit; human reviews and commits |

The traceability chain is:

```text
REQ → ADR (when required) → SPEC → WP-n → tests and executable checks
```

Requirements carry links to their ADR and spec. Specs identify their requirement
and split acceptance evidence by work package. Patterns point back to the
decision or requirement that introduced them.

### Backlog commands

```bash
./venv-dnd-server/bin/python scripts/backlog.py next-id
./venv-dnd-server/bin/python scripts/backlog.py list
./venv-dnd-server/bin/python scripts/backlog.py show REQ-NNNN
./venv-dnd-server/bin/python scripts/backlog.py add --title ... --restatement ...
./venv-dnd-server/bin/python scripts/backlog.py set REQ-NNNN [options]
./venv-dnd-server/bin/python scripts/backlog.py task REQ-NNNN "task text" COMPLETE
./venv-dnd-server/bin/python scripts/backlog.py sync --check
```

Do not read or hand-edit the canonical aggregate JSON or generated aggregate log
when the CLI can answer the question.

## 8. Work-package design and context economy

Context size is treated as a cost and reliability constraint.

| Mechanism | Current purpose |
|---|---|
| `scripts/spec_slice.py` | Supplies only front matter, Test Spec context, and one package |
| Backlog CLI | Avoids loading large requirement aggregates |
| ADR size budget | Policy requires new ADRs at or below 10,000 bytes |
| Spec size budget | Policy requires new specs at or below 20,000 bytes |
| Pattern index | Inventories patterns and mechanically enforced rules |
| Scoped instructions | Keeps unrelated policy out of the active context |
| One-writer packages | Prevents one agent from absorbing CSS, React, Python, or docs ownership |

A package must contain:

- an explicit file list;
- stated inputs and outputs;
- acceptance criteria complete within the package slice;
- no dependency on an unseen package or conversation-only instruction;
- test-first execution;
- one intended writer.

Typical commands:

```bash
./venv-dnd-server/bin/python scripts/spec_slice.py SPEC-NNNN --list
./venv-dnd-server/bin/python scripts/spec_slice.py SPEC-NNNN WP-n
```

## 9. Executable governance

### Structural and semantic checks

| Rule family | Current evidence |
|---|---|
| Centralized logging | [`tests/test_patterns.py`](../tests/test_patterns.py) |
| Repository and SQLite boundaries | `test_pat_arch_001_*`, `test_pat_arch_002_*` |
| Pure canonical prompt builders | `test_pat_arch_003_*`, `test_pat_arch_028_*` |
| Tool contract and service-owned model transport | `test_pat_arch_004_*`, `test_pat_arch_003_004_*` |
| Migration-ladder shape | `test_pat_arch_008_*` |
| World-mining purity | `test_pat_arch_012_*` |
| Server-owned message kind and no frontend slash sniffing | `test_pat_arch_013_*` |
| Pure adjudication assembly | `test_pat_arch_023_*` |
| ADR/spec document budgets | `test_new_adrs_*`, `test_new_specs_*` |
| Backlog schema and generated-log integrity | [`tests/test_backlog_schema.py`](../tests/test_backlog_schema.py) |
| Agent-configuration consistency | [`tests/test_agent_configuration.py`](../tests/test_agent_configuration.py) |
| CSS layer ownership and dependency direction | Python and Vitest style-governance tests |

Not every pattern is mechanically enforceable. Where semantics cannot be
expressed safely as a linter, focused characterization and integration tests
provide the evidence.

### Full gate

```bash
scripts/gate.sh
```

The full gate runs, in order:

1. pytest;
2. Ruff over `app`, `tests`, and `scripts`;
3. Black check over `app`, `tests`, and `scripts`;
4. `npm ci` in `frontend/`;
5. `npm run test` in `frontend/`;
6. `npm run build` in `frontend/`.

Passing output is intentionally compact; a failing step prints its full output.

Focused backend iteration uses:

```bash
scripts/gate.sh tests/test_x.py -k test_name
```

This partial form runs only pytest for the supplied selector. It is not a
substitute for the full gate at completion.

CI in [ci.yml](../.github/workflows/ci.yml) runs the same Python and frontend
product scopes. It runs on pushes to `main` and on pull requests.

## 10. Human controls and current limitations

### Human decisions

The human owner:

- accepts, amends, or rejects proposed ADRs and patterns;
- confirms semantic changes before implementation;
- chooses which work package runs next;
- decides whether incomplete work is a follow-up or a blocking gap;
- reviews and commits the staged diff;
- controls changes to the project charter.

### Prompt policy versus structural enforcement

Some controls are executable, including backlog schema validation, pattern
linting, document budgets, and the full gate. Other controls are workflow
policy, including package file boundaries, explicit acceptance checks, no
commit/push by cleanup agents, and independent-review thresholds.

Repository agent tool declarations and host enforcement are separate concerns.
Do not describe a prompt-level restriction as a security boundary unless the host
structurally enforces it.

### Definition of done

A governed requirement is complete only when:

1. proposed decisions needed by the work were accepted before implementation;
2. each executed package's acceptance criteria are met with evidence;
3. production wiring has a real caller;
4. focused checks and the full applicable gate pass;
5. backlog state and generated requirements are synchronized;
6. unresolved gaps are recorded rather than implied complete;
7. the human has reviewed the staged changes and owns the commit.

Isolated helper tests alone are not proof of completion.

## 11. Change-routing summary

| Change type | Route |
|---|---|
| New governed requirement | `new-req` → Orchestrator → Architect → Spec Writer |
| Backend or tooling work package | Python Developer |
| React/TypeScript behavior or integration | React Developer |
| CSS, visual, responsive, or layout work | CSS Developer |
| Workflow, agent configuration, or documentation tooling | Separate documentation/tooling package |
| Implementation verification | Session Cleanup Agent |
| Independent spec-compliance review | Code Reviewer Subagent |
| Small reversible local change | Direct implementation plus applicable checks |

## 12. Reference index

| Need | Location |
|---|---|
| Repository policy | [`.github/copilot-instructions.md`](../.github/copilot-instructions.md) |
| Short entry guidance | [`AGENTS.md`](../AGENTS.md) |
| Charter and rubric | [constraints.md](constraints.md) |
| Requirement workflow | [requirements/README.md](requirements/README.md) |
| ADR workflow | [adr/README.md](adr/README.md) |
| Spec workflow | [specs/README.md](specs/README.md) |
| Pattern workflow | [patterns/README.md](patterns/README.md) and [patterns/INDEX.md](patterns/INDEX.md) |
| Backlog CLI | [`scripts/backlog.py`](../scripts/backlog.py) |
| Spec slicer | [`scripts/spec_slice.py`](../scripts/spec_slice.py) |
| Full gate | [`scripts/gate.sh`](../scripts/gate.sh) |
| CI | [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) |
