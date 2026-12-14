# Agentic Workflow Reference Architecture

Status: review draft · Snapshot date: 2026-12-09 · Repository: `vox-magistri-be`

**Audience:** Head of AI Architecture, Head of AI Engineering Delivery.
**Subject:** the *agent environment* that builds software in this repository: who
(or what) does which work, under which controls, with which evidence. It is **not**
an architecture of the Vox Magistri application; the app appears only as the thing
being built.

## How to read this document

Every claim carries one of three evidence labels so a reviewer can tell fact from intent.

| Label | Meaning |
|---|---|
| **[Verified]** | Observed in this repository on the snapshot date (file, script output, or test). Paths are given. |
| **[Convention]** | Stated in agent or instruction text and followed by prompting only. Nothing in code stops a violation. |
| **[Host]** | Provided by the VS Code / Copilot SDK runtime in the working session (agent roster, tool set). Not defined in this repo and may vary by session. |

Section 11 lists the gaps found while preparing this review. Section 12 is a proposed
agenda and the decisions requested.

---

## 1. Executive summary

The environment is a **human-gated, document-driven delivery pipeline run by
role-specialised agents**. One human owns every decision that is costly to reverse;
agents do the analysis, drafting, implementation and verification.

| Principle | How it is realised | Label |
|---|---|---|
| Human decides, agents propose | ADRs and patterns are authored as `proposed`; only the human moves them to `accepted`. Agents stage changes but never commit. | [Convention] |
| One role per agent, least tool per role | Eight repo-defined agents with different tool allow-lists; exactly three are code-writers, three are not user-invocable, two cannot execute commands and one cannot edit. | [Verified] `.github/agents/*.agent.md` |
| Traceability end to end | `REQ → ADR (optional) → SPEC → Work Package → Tests`, with the requirement store mutated only by a CLI. | [Verified] `docs/specs/README.md`, `scripts/backlog.py` |
| Rules as code, not prose | A pattern linter and a backlog schema test fail the build on drift. | [Verified] `tests/test_patterns.py`, `tests/test_backlog_schema.py` |
| Context is the cost, so keep it small | Spec slicer, terse backlog CLI, size budgets on specs and ADRs, "do not open" lists, subagents get paths not content. | [Verified] `scripts/spec_slice.py`, `tests/test_patterns.py` |
| One gate defines "done" | `scripts/gate.sh` (pytest, ruff, black) mirrors CI. See §11 for where they diverge. | [Verified] `scripts/gate.sh`, `.github/workflows/ci.yml` |
| Charter bounds scope | A written charter (solo, part-time hobby, no production intent) is the rubric input for every architecture decision. | [Verified] `docs/constraints.md` |

**Snapshot (2026-12-09), all [Verified]:** 55 requirements (40 completed, 10 backlog,
3 blocked, 2 in progress); 37 ADRs (24 accepted, 13 proposed); 24 patterns (20 accepted,
4 proposed); 41 specs; 151 test modules; 66 commits since the first on 2026-09-26.

**Headline findings for discussion** (detail in §11):

1. The local gate and CI check different things, and **neither runs the frontend unit tests**.
2. Human acceptance gates are real but **unenforced by tooling**; 13 ADRs and 4 patterns are still `proposed`.
3. Agent restrictions (no commit, read-only review, limited shell use) are **prompt-level**, not permission-level.
4. Several instruction documents have **drifted** from the repository (skills vs. prompts, gate scope).
5. There are **no delivery metrics** on agent first-pass success, rework or cost.

---

## 2. System context

```mermaid
flowchart LR
    H["Human owner<br/>(intent, acceptance, commit)"]
    subgraph IDE["VS Code with Copilot SDK host"]
        PA["Primary assistant"]
        AG["Specialised agents"]
        TL["Tool adapters"]
    end
    subgraph REPO["Repository"]
        CI1["Instructions, agents, skills<br/>(.github)"]
        GOV["Governance artifacts<br/>(docs, BACKLOG.json)"]
        SRC["Source and tests"]
        GATE["Gate and linters<br/>(scripts, tests)"]
    end
    GH["GitHub CI<br/>(ci.yml)"]
    H <--> PA
    PA --> AG
    PA --> TL
    AG --> TL
    CI1 -. loaded as context .-> PA
    CI1 -. defines roles .-> AG
    TL --> GOV
    TL --> SRC
    TL --> GATE
    H -- "review and commit" --> GH
    GH -- "feedback" --> H
```

Boundaries worth noting:

- **Agent runtime** (the host) is outside the repository and outside version control. The
  repository contributes only the customisation layer (§3, layer 3).
- **The application's own model runtime** (a local Ollama model) is a separate concern.
  It is not used by the agent workflow and is intentionally out of scope.
- **Commit and push are human actions.** The cleanup agent stages and drafts a message.

---

## 3. Layered architecture

| # | Layer | Responsibility | Concrete elements | Label |
|---|---|---|---|---|
| 1 | Interaction | Human states intent, answers decisions, accepts results | Chat session; `ask_user`-style forms; handoff buttons | [Host] |
| 2 | Runtime | Hosts the primary assistant, routes to agents, executes tools, keeps session state | VS Code + Copilot SDK; session workspace and todo/SQL state | [Host] |
| 3 | Customisation | Shapes behaviour per repository | `.github/copilot-instructions.md`, `AGENTS.md`, `.github/instructions/*` (path-scoped), `.github/agents/*`, `.github/skills/*` | [Verified] |
| 4 | Tools | Act on the world | File read/search/edit, shell, test runner, language services, GitHub, browser | [Host], restricted per agent by `tools:` front matter [Verified] |
| 5 | Governance artifacts | Durable decisions and plans | `.github/BACKLOG.json` (canonical), `docs/requirements/LOG.md` (generated), `docs/adr/`, `docs/specs/`, `docs/patterns/`, `docs/constraints.md` | [Verified] |
| 6 | Verification | Detect drift and regressions | `scripts/gate.sh`, `tests/test_patterns.py`, `tests/test_backlog_*.py`, CI | [Verified] |
| 7 | Source control | Human-reviewed system of record | git; human commit; CI on `main` and pull requests | [Verified] |

### 3.1 Customisation layer in detail

| Mechanism | Scope | Loaded when | Purpose |
|---|---|---|---|
| `AGENTS.md` | Repo | Always | Short pointer plus quick reference; keeps the entry cheap |
| `.github/copilot-instructions.md` | Repo | Always | Architecture, conventions, dev workflow, coworking workflow, token-lean rules |
| `.github/instructions/tests.instructions.md` | `tests/**` | When editing matching files | Test conventions, gate, backlog test pairing |
| `.github/instructions/tools.instructions.md` | `app/intelligence/tools/**` | When editing matching files | Tool module contract |
| `.github/agents/*.agent.md` | Per role | When the agent is invoked | Role, constraints, approach, output format, tools, model, handoffs |
| `.github/skills/new-req`, `wrap-up` | Entry points | User invokes (`disable-model-invocation: true`) | Start and finish a coworking cycle |
| `.github/skills/feature-priorities` | Planning | On request or by description match | Evidence-based prioritisation interview |

The design keeps **always-on context small** and pushes detail into path-scoped or
role-scoped files that load only when relevant. [Verified] Always-on instruction text is
about 9.5 KB (`AGENTS.md` plus `copilot-instructions.md`); the eight agent files total about 29 KB and load per role.

---

## 4. Agent catalog

### 4.1 Repository-defined agents [Verified]

| Agent | Role | Tools | Declared model | User-invocable | May delegate to | Writes |
|---|---|---|---|---|---|---|
| Coworking Orchestrator | Drives restate → architecture → spec | read, search, edit, execute, agent, todo | mai-code-2-flash | Yes | Senior Architect, Spec Writer, Python Developer, React Developer, CSS Developer | Backlog (via CLI) |
| Senior Architect | ADR decision, rubric, option scoring, pattern authoring | read, search, edit | mai-code-2 | No | none | `docs/adr/`, `docs/patterns/`, linter checks |
| Spec Writer | Test spec first, then self-contained work packages | read, search, edit | mai-code-2 | No | none | `docs/specs/` |
| Python Developer | Exactly one backend/tooling work package, test first | read, search, edit, execute, todo | mai-code-2-flash | Yes | none | Python code, scripts and tests in the package file list |
| React Developer | Exactly one frontend React/TypeScript task or work package, test first | read, search, edit, execute, todo | mai-code-2-flash | Yes | none | Components, client state/data flow, types and Vitest tests |
| Session Cleanup Agent | Gate, spec verification, backlog update, stage, draft commit | read, search, edit, execute, agent, todo | mai-code-2-flash | Yes | Code Reviewer Subagent | Backlog (via CLI), git index |
| Code Reviewer Subagent | Spec-compliance audit of the diff | read, search, execute | mai-code-2 | No | none | Nothing (report only) |
| CSS Developer | One frontend styling package end to end, test first | read, search, edit, execute, todo | mai-code-2-flash | Yes | none | `frontend/` styles and minimal structural TSX |

`model:` is a declared preference in the agent definition. Whether the host honours it
per invocation depends on the host and the user's subagent settings; treat it as intent.

Observations that matter for the architecture:

- **Model tiering is deliberate.** Orchestration, implementation and cleanup run on the
  lighter model; analysis, spec authoring and review run on the stronger one. This is
  only viable because work packages are written to be executable by a smaller model
  from a slice alone (§7).
- **Exactly three code-writers, with separate package roles.** Python Developer
  owns backend/tooling and Python governance, React Developer owns component
  behavior, client data flow and frontend structural tests, and CSS Developer
  owns visual styling and responsive behavior. A documentation/tooling package
  owns workflow/docs but not product behavior. CSS, React structural-test,
  Python governance/lint and workflow/docs work are separate one-writer
  packages rather than work one writer absorbs for another.
- **Least privilege by tool list.** The two design-authoring agents cannot execute commands;
  the reviewer cannot edit; only the orchestrator and cleanup agent can launch agents.
  None of the three code-writers can launch agents, so delegation depth is at most two.
- - **Delegation graph is shallow and acyclic.** Orchestrator → {Architect, Spec Writer,
  Python Developer, React Developer, CSS Developer}; Cleanup → {Reviewer}. No agent can
  re-enter the orchestrator.
- **CSS is governed as package work.** It preserves
  `primitives -> semantics -> components -> modules`, with leftward-only
  dependencies. `frontend/src/index.css` is the one global import owner, while
  the owning component imports its CSS module. Proposed semantic/ADR/pattern
  changes require explicit human acceptance before implementation; changing an
  accepted pattern also requires architect review and human sign-off.

### 4.2 Host-provided agents [Host]

The session also exposes general-purpose helpers: a lightweight command runner, a
full-capability implementer, a plan/implementation critic, a diff reviewer, a web/GitHub
researcher and a security reviewer. They are not defined in this repository and are used
for generic needs (long builds, exploratory research, independent review). In this
session the repository agents also appear under `vscode-agent-<hash>` aliases in the
roster; whether that duplication is intended should be confirmed (§11).

### 4.3 Skills [Verified]

| Skill | Trigger | Effect |
|---|---|---|
| `new-req` | User only | Starts the Coworking Orchestrator with the stated requirement |
| `wrap-up` | User only | Starts the Session Cleanup Agent for the active REQ/spec |
| `feature-priorities` | Ask or description match | Runs a five-call evidence snapshot, up to four interview forms, scores the backlog, recommends the next 1-3 requirements; **does not implement** |

---

## 5. Delivery lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor H as Human
    participant O as Coworking Orchestrator
    participant A as Senior Architect
    participant S as Spec Writer
    participant I as Selected code-writer
    participant C as Session Cleanup
    participant R as Code Reviewer
    participant G as Gate and CI

    H->>O: /new-req (requirement)
    O->>O: Restate in RFC 2119, backlog add (REQ id)
    O->>A: REQ id and restatement
    A->>A: Consult patterns, charter, ADR triggers
    A-->>O: ADR or no-ADR decision, proposed patterns
    O->>S: REQ id, ADR path
    S-->>O: SPEC path, work package list
    O-->>H: Request acceptance of proposed ADR and patterns
    H->>H: Accept or amend (HUMAN GATE 1)
    loop One work package at a time
        H->>I: Implement next work package
        I->>I: Read slice, write tests, make them fail
        I->>I: Implement, run gate
        I-->>H: Criteria met or not, files changed
    end
    H->>C: /wrap-up
    C->>G: scripts/gate.sh
    C->>R: Review (only if risky change)
    R-->>C: Fulfilled and gaps with file:line evidence
    C->>C: backlog task and set, git add
    C-->>H: Spec compliance, staged files, drafted commit
    H->>H: Review and commit (HUMAN GATE 2)
    H->>G: Push, CI runs
```

### 5.1 Stage contract

| Stage | Input | Agent | Output | Mechanical check | Human gate |
|---|---|---|---|---|---|
| 1 Restate and log | Free-text requirement | Orchestrator | RFC 2119 restatement; `REQ-NNNN` created `in_progress` with four default tasks | `backlog.py` writes; schema test | None |
| 2 Architecture review | REQ id, restatement | Senior Architect | ADR (`proposed`) or "no ADR, pattern X applies"; new patterns at `proposed` | ADR under 10,000 bytes; linter for any checkable pattern rule | **Accept** ADR and patterns |
| 3 Spec | REQ id, ADR path | Spec Writer | `docs/specs/SPEC-NNNN-*.md`: Test Spec first, then packages, then other details | Spec under 20,000 bytes; `spec_slice.py --list` parses | Review (implicit) |
| 4 Implement | One accepted `WP-n` slice | Python, React or CSS Developer; docs packages use the documentation/tooling role | Tests first, then code/docs limited to the package file list | Targeted checks, then applicable gate/build/docs check | Chooses when to start next package |
| 5 Verify and stage | REQ/spec, diff | Cleanup (+ Reviewer if risky) | Backlog updated, changes staged, commit drafted | `scripts/gate.sh`; reviewer cites `file:line` | **Commit** |

Stages 1 to 3 are the orchestrator's "three steps"; its own text also numbers
architecture and spec as stages 3 and 4. That is a labelling inconsistency, not a
behavioural one (§11).

### 5.2 Fast paths

| Condition | Path |
|---|---|
| Architect finds no ADR trigger and an existing pattern covers the work | "Spec-lite" passed to the Spec Writer; ADR skipped |
| React behavior or TypeScript integration task | React Developer directly or from a frontend work package |
| Styling or frontend layout package | CSS Developer, test first after the acceptance gate |
| Prioritisation question | `feature-priorities` skill; output feeds a later `/new-req` |
| Trivial, single-module, reversible change | Direct edit with the gate; the coworking flow is for non-trivial requirements |

### 5.3 ADR triggers [Verified] `docs/adr/README.md`

An ADR is required when the change is costly to reverse, adds a dependency or external
service, changes a cross-cutting convention, deviates from an `accepted` pattern, or has
two or more viable approaches. Every ADR scores options against `docs/constraints.md`
weights; "do nothing" is a legitimate option.

---

## 6. Governance model

### 6.1 Artifact lifecycle and authority

| Artifact | Source of truth | Who may create | Who may change status | Mutation path |
|---|---|---|---|---|
| Requirement | `.github/BACKLOG.json` | Orchestrator | Orchestrator and cleanup agent | `scripts/backlog.py` only |
| Requirements log | `docs/requirements/LOG.md` | Generated | n/a (read-only view) | `backlog.py sync` |
| ADR | `docs/adr/NNNN-*.md` | Senior Architect | `proposed → accepted`: **human**; `→ superseded`: via a replacing ADR | Edit |
| Pattern | `docs/patterns/<cat>/PAT-*.md` + `INDEX.md` | Any agent, at `proposed` | `→ accepted`: **human**; changing an accepted one: Architect plus human sign-off | Edit |
| Spec | `docs/specs/SPEC-NNNN-*.md` | Spec Writer | n/a | Edit; sliced for reads |
| Charter | `docs/constraints.md` | Human | Human | Edit |
| Code and tests | git | Python Developer, React Developer, CSS Developer | Human commit | Edit then stage |
| Workflow documentation/tooling docs | Named documentation files | Documentation/tooling package | Human commit | Edit then stage; never owns CSS or product implementation |

### 6.2 Traceability chain

`REQ-ID → ADR-ID (optional) → SPEC-ID → WP-n → test ids`. The requirement carries
`adr` and `spec` fields (`backlog.py set REQ-NNNN --adr … --spec …`), the spec carries
the REQ id in front matter, tests are expected to map to Test Spec entries
(`tests.instructions.md`), and the pattern index cites the ADR/REQ that created each
pattern. [Verified] Reverse lookup (code to requirement) is by git history and
references, not by a tool.

### 6.3 Decision rubric

Architecture decisions use a weighted rubric seeded from the charter [Verified]:

| Dimension | Weight |
|---|---|
| Simplicity / smallest edit | High |
| Reversibility | High |
| Maintainability for one part-time person | High |
| Reuse of existing patterns and dependencies | Medium |
| Fun / learning value | Medium |
| Performance / scalability | Low |
| Security hardening beyond sane defaults | Low |

Non-negotiable: no scope growth toward production hardening unless the human asks. The
charter is the single most important input to "how autonomous may the agents be": it
bounds the blast radius of a wrong agent decision to a hobby project.

---

## 7. Context economy ("token-lean") design

Context size per model call is treated as the primary cost driver. [Verified] mechanisms:

| Mechanism | Problem solved | Enforcement |
|---|---|---|
| `scripts/spec_slice.py SPEC WP-n` | A package writer needs one package, not a 20 KB spec | Tool; agent text forbids reading whole specs |
| `scripts/backlog.py` terse commands | `BACKLOG.json` and `LOG.md` are large | Agent text forbids opening them; schema test |
| Spec ≤ 20,000 B, ADR ≤ 10,000 B (new ones) | Artifacts grow without bound | `tests/test_patterns.py` |
| "Mechanically enforced" table in the pattern INDEX | Agents re-reading pattern prose to re-check rules | Convention plus the linter itself |
| "Do not open" list (`docs/specs/`, `docs/adr/`, `dnd_data/`, `app/reference/*.json`) | Large, rarely relevant | [Convention] |
| Subagents receive ids and paths and return short summaries | Pasted documents and diffs inflate every hop | [Convention] |
| Gate prints one line per passing step | Passing logs are noise | `scripts/gate.sh` |
| Path-scoped instruction files | Always-on text stays small | Host feature |

Work packages must be self-contained so a smaller model can run from a slice:
explicit file list, stated inputs and outputs, acceptance criteria that do not point at
another package or at the Requirement section. [Verified] `docs/specs/README.md`.

---

## 8. Control model

### 8.1 Preventive: rules that fail the build [Verified]

| Rule | Test |
|---|---|
| No `getLogger()` or `print()` in `app/` (except logger module) | `test_pat_code_001_*` |
| `sqlite3` imported only in the store module | `test_pat_arch_002_*` |
| Routers never import the store implementation | `test_pat_arch_001_*` |
| Prompt builders and adjudication assembly are pure (no store, HTTP, service locator) | `test_pat_arch_003_*`, `test_pat_arch_023_*` |
| Model transport reachable only through the inference service | `test_pat_arch_003_004_*` |
| Tool modules follow the contract; tools use the service boundary | `test_pat_arch_004_*` |
| Migration ladder contiguous and additive | `test_pat_arch_008_*` |
| Message `kind` is server-owned; no slash-text sniffing | `test_pat_arch_013_*` |
| New spec and ADR size budgets | `test_new_specs_*`, `test_new_adrs_*` |
| Backlog schema, LOG round-trips, guidance docs describe the canonical workflow | `tests/test_backlog_schema.py` |

The last row is notable: the instructions that agents read are themselves under test, so
a change to the backlog workflow cannot silently leave the guidance stale.

### 8.2 Detective: gate and CI

| Check | `scripts/gate.sh` | `.github/workflows/ci.yml` |
|---|---|---|
| pytest | Yes | Yes |
| ruff (`app tests scripts`) | Yes | Yes |
| black `--check` (`app tests scripts`) | Yes | Yes |
| Frontend type-check and build (`npm run build`) | **No** | Yes |
| Frontend unit tests (`npm test`, Vitest) | **No** | **No** |
| Trigger | On demand, by agent | Push to `main`, pull requests |

### 8.3 Human gates

| Gate | When | Decision | Mechanically enforced? |
|---|---|---|---|
| G1 Acceptance | After stage 3, before any dependent implementation | Explicitly accept or amend proposed semantic/ADR/pattern changes; accepted-pattern changes also need architect review and human sign-off | Governance checks plus workflow convention |
| G2 Package selection | Between packages | Start next work package; confirm the spec still stands | No |
| G3 Commit | After stage 5 | Review the diff and drafted message; commit and push | Agents are told not to commit [Convention] |
| G4 Charter change | Any time | Expand scope beyond the charter | Charter text only |
| G5 Accepted-pattern change | When a design would alter one | Explicit sign-off | Convention |

### 8.4 Agent restrictions: what is and is not enforced

| Restriction | Source | Enforcement |
|---|---|---|
| Architect and Spec Writer cannot run commands | Tool allow-list | **Structural** [Verified] |
| Code Reviewer cannot edit | Tool allow-list | **Structural** [Verified] |
| Code-writers cannot launch agents | Tool allow-list | **Structural** [Verified] |
| Reviewer and cleanup agent use `execute` only for read-only git and named scripts | Agent text | **Prompt only** |
| No `git commit` or `git push` by cleanup or code-writers | Agent text | **Prompt only** |
| Every package writer edits only inside the package file list | Agent text | **Prompt only**; the diff review in stage 5 is the detective control |
| Never hand-edit `BACKLOG.json` / `LOG.md` | Agent text and schema test | Detective only: drift is caught after the fact by `sync --check` and the schema test |
| Do not mark an ADR or pattern `accepted` | Agent text | **Prompt only** |

---

## 9. Request routing

| Request type | Route | Why |
|---|---|---|
| New feature, need, or bug with design impact | `/new-req` → full pipeline | Needs traceability, architecture check, spec |
| "What should we build next?" | `feature-priorities` skill | Evidence-based; does not change code |
| React component behavior, state, hooks, client data flow, TypeScript/API integration | React Developer | Own React and Vitest checks; use the same spec pipeline for governed work |
| Styling, responsive layout, accessibility of existing UI | CSS Developer | Own the four-layer CSS architecture and focused checks after acceptance |
| React structural tests, markup or TypeScript behavior | React Developer | Structural/frontend behavior remains separate from CSS |
| Python governance or lint tooling | Python Developer | Backend/tooling owner keeps governance checks with Python |
| Agent workflow or documentation tooling changes | Documentation/tooling package | Must not own or implement CSS, frontend or other product behavior |
| Small, reversible, single-module change | Direct edit plus gate | Charter: smallest edit |
| "Is this finished?" | `/wrap-up` | Gate, spec check, backlog, staging |
| Question about the code | Direct read/search | No workflow needed |
| Security-sensitive review | Host Security Review agent | Specialist, independent of the author |
| Documentation of the agent environment itself (this document) | Direct work; not the app backlog | The coworking backlog is for application requirements |

---

## 10. Definition of done

A requirement is complete only when all of the following hold. Items 1 to 3 are
mechanical; 4 to 6 rely on the cleanup agent and the human.

1. `scripts/gate.sh` passes (pytest including the pattern linter, ruff, black).
2. Backlog schema and generated log are in sync (`backlog.py sync --check`).
3. New specs and ADRs are inside their size budgets.
4. Each work package was executed test-first and its acceptance criteria are marked
   met with evidence; unmet items
   become follow-ups, and the requirement is **not** marked complete while gaps remain.
5. Production wiring has a real caller and the end-to-end path was exercised where
   practical; any manual-only gap is recorded as incomplete, not implied covered.
   [Verified] `.github/copilot-instructions.md`
6. The human reviews the staged diff and commits.

---

## 11. Gaps, risks and drift (found while preparing this review)

Severity is relative to this project's charter. Each item states what was verified.

| # | Finding | Evidence | Impact | Suggested action | Sev. |
|---|---|---|---|---|---|
| F1 | **Frontend unit tests are not run anywhere.** `frontend/package.json` defines `npm test` (Vitest) and the frontend has `*.test.tsx` files, but neither `gate.sh` nor `ci.yml` calls it; CI runs only `npm run build`. | `scripts/gate.sh`, `.github/workflows/ci.yml`, `frontend/package.json` | A green gate and green CI can coexist with failing UI tests. Verification is currently manual (backlog follow-ups cite manual Vitest runs). | Add `npm test` to CI; decide whether the gate includes frontend steps. | High |
| F2 | **Gate and CI are not equivalent**, despite guidance saying the gate runs "the same three steps". Gate has no frontend build; CI has no distinction for agent runs. | Same files | Agent "done" can be weaker than CI "done". | Make one definition authoritative, e.g. gate calls the same commands as CI. | Med |
| F3 | **Human acceptance (G1) is only partly enforced.** Focused governance checks can pin named accepted artifacts, but the general rule still depends on workflow text and package review. | `tests/test_patterns.py`, handoff and package guidance | A proposed decision outside a focused check could still be implemented without the acceptance evidence being reviewed. | Keep one explicit pre-implementation gate in each governed flow; consider a general spec-to-decision status check later. | Med |
| F4 | **Several restrictions are prompt-level.** "No commit", "read-only execute", "stay in file list" depend on model compliance. | §8.4 | Low impact at hobby scale; would matter with more autonomy or more contributors. | Keep the diff review at stage 5; consider host-level command allow-lists if available. | Low |
| F5 | **Documentation drift:** (a) guidance refers to `/new-req` and `/wrap-up` *prompts*, but `.github/prompts/` is empty and they are skills in `.github/skills/`; (b) `tests.instructions.md` and `AGENTS.md` say the gate runs `ruff`/`black` on `app tests`, the script and CI also cover `scripts`. | Directory listing; `scripts/gate.sh` | Misleads new readers and agents; (b) could make an agent narrow its lint scope. | Update the three texts; the backlog schema test already guards similar guidance and could be extended. | Low |
| F6 | **Stage numbering inconsistency** in the orchestrator definition (three steps, but "stage 3" and "stage 4" for architecture and spec). | `coworking.agent.md` | Cosmetic; can confuse handoff language. | Align numbering. | Low |
| F7 | **Status lag example:** REQ-0045 shows all four tasks complete but status `in_progress` with open follow-ups. | `backlog.py show REQ-0045` | Dashboard can overstate WIP (2 in progress today). | Define when a requirement with only follow-ups is closed. | Low |
| F8 | **No delivery or agent-effectiveness metrics.** The repository holds no record of first-pass work-package success, reviewer-found gaps, rework loops or token/model cost per requirement. | Repo review; no such script or artifact located | The model-tiering and slicing bets cannot be evaluated with data. | Start with two cheap signals: unmet-criteria count per package (already reported by each code-writer) and gate failures per requirement. | Med |
| F9 | **Review independence is conditional.** The reviewer is invoked only for "risky" changes (persistence, migrations, worker, auth, cross-language API changes, or about 400+ changed lines) or when the assigned developer reports unmet criteria, and by the same agent that is closing the work. | `session-cleanup.agent.md` | Acceptable at this scale; a systematic blind spot for medium-risk changes. | Keep threshold; log when review was skipped. | Low |
| F10 | **Duplicate agent registrations** (`vscode-agent-<hash>` aliases beside named agents) in the session roster. | Session agent roster [Host] | Possible confusion in routing or double listing. | Confirm whether intended. | Low |
| F11 | **Manual hygiene check persists.** The retired duplicate-basename scanner is replaced by "eyeball `git ls-files`" after large refactors, a recurring issue per the instructions. | `.github/copilot-instructions.md` | Repeats a known defect class by hand. | Add a small linter test (name collisions across folders with allow-list). | Low |
| F12 | **Single human is the only approver and sole reviewer.** | Charter | By design for the project; not transferable to a team as is. | See §13. | Info |

---

## 12. Proposed review agenda

Suggested 60 minutes. Walk §2 to §5 (15 min), then the split below (30 min), then
decisions (15 min).

### 12.1 For the Head of AI Architecture

1. **Authority model.** Is "agents propose, human accepts, linter enforces" the right
   split? Which decisions deserve structural rather than prompt-level control (F3, F4)?
2. **Pattern governance.** Patterns have a lifecycle and some are checked by code. Is
   "prefer a check over prose" a rule worth standardising?
3. **Context architecture.** Are slicing, size budgets and path-scoped instructions a
   reusable approach to bounded context? What fails at larger repositories?
4. **Role and model tiering.** Is the weaker-model-for-execution, stronger-model-for-
   judgement split justified without data (F8)?
5. **Boundaries.** Agents may author governance artifacts but not accept them. Where
   should that line move as trust grows?

### 12.2 For the Head of AI Engineering Delivery

1. **Flow and WIP.** 40 completed, 2 in progress, 10 backlog, 3 blocked. Is the unit of
   flow (one work package at a time) right? What would parallel packages require?
2. **Definition of done.** Is §10 acceptable, and should gate and CI be unified (F1, F2)?
3. **Quality signals.** Which metrics matter first (F8), and who owns collecting them?
4. **Review policy.** Is risk-triggered review enough (F9), or should some classes of
   change always get independent review?
5. **Cost.** Context cost is the stated primary driver; what budget or reporting would
   make that measurable per requirement?

### 12.3 Decisions requested

| Decision | Options | Owner |
|---|---|---|
| Authoritative definition of "done" | Gate mirrors CI exactly; or CI mirrors gate | Delivery |
| Frontend tests in gate/CI | Add `npm test` to CI only; or both | Delivery |
| Enforce acceptance gate | Linter check on spec to ADR status; or periodic triage | Architecture |
| Metrics to start capturing | Unmet criteria and gate failures per REQ; model/cost if available | Delivery |
| Drift remediation (F5, F6) | Fix now as one doc change | Either |

---

## 13. Transferability: what changes beyond a solo project

The workflow is calibrated by the charter to one part-time developer. If reused for a
team or a production product, these assumptions need to be revisited deliberately:

| Assumption today | Becomes a question at scale |
|---|---|
| One human is architect, approver, reviewer and committer | Separate roles; review quorum; protected branches and required status checks |
| Hardening is out of scope | Security, privacy and compliance would enter the rubric with real weights |
| Prompt-level agent restrictions are acceptable | Tool and command permissions would need structural enforcement |
| Hand-curated backlog in git | Integration with an issue tracker; concurrent edits to `BACKLOG.json` |
| No agent-effectiveness data | Needed to justify model tiering and agent autonomy |
| Single repository, single environment | Multi-repo pattern libraries; shared agent definitions |

What is likely to transfer unchanged: the REQ→ADR→SPEC→WP→test chain, tests that lint
the architecture, deterministic CLIs for shared state, bounded work packages, and the
"agents propose, humans accept" rule.

---

## Appendix A. Artifact and command index

| Need | Location or command |
|---|---|
| Always-on agent guidance | `AGENTS.md`, `.github/copilot-instructions.md` |
| Scoped rules | `.github/instructions/tests.instructions.md`, `.github/instructions/tools.instructions.md` |
| Agent definitions | `.github/agents/*.agent.md` |
| Skills and entry points | `.github/skills/{new-req,wrap-up,feature-priorities}/SKILL.md` |
| Charter and rubric | `docs/constraints.md` |
| ADR rules and template | `docs/adr/README.md`, `docs/adr/TEMPLATE.md` |
| Spec rules and template | `docs/specs/README.md`, `docs/specs/TEMPLATE.md` |
| Pattern library | `docs/patterns/INDEX.md`, `docs/patterns/README.md` |
| Requirements (canonical / view) | `.github/BACKLOG.json` / `docs/requirements/LOG.md` (never hand-edit) |
| Backlog CLI | `./venv-dnd-server/bin/python scripts/backlog.py {next-id,list,show,add,set,task,add-task,followup,sync}` |
| Spec slice | `./venv-dnd-server/bin/python scripts/spec_slice.py SPEC-NNNN [WP-n \| --list]` |
| Full gate | `scripts/gate.sh` |
| Gate on touched tests only | `scripts/gate.sh tests/test_x.py -k name` |
| Backlog workflow tests | `./venv-dnd-server/bin/python -m pytest -q tests/test_backlog_cli.py tests/test_backlog_schema.py` |
| CI | `.github/workflows/ci.yml` |

## Appendix B. Glossary

| Term | Meaning |
|---|---|
| REQ | Requirement entry in the backlog, restated in RFC 2119 language |
| ADR | Architecture Decision Record (MADR style, weighted rubric) |
| SPEC | Test-first specification divided into work packages |
| WP | Work package: self-contained unit sized for a smaller model |
| PAT | Pattern in the library; may have a mechanical check |
| Gate | `scripts/gate.sh`, the local quiet equivalent of CI |
| Slice | Output of `spec_slice.py` for one work package |
| Handoff | Offered transition from one agent to the next, never automatic (`send: false`) |

## Appendix C. How this review was evidenced

Counts and findings were produced on the snapshot date by reading the agent,
instruction, skill, ADR, spec and pattern READMEs and the gate, CI and slicer scripts;
by running `scripts/backlog.py list` and `show`; by counting `status:` front-matter
lines in `docs/adr/` and `docs/patterns/`; and by checking that `npm test` is absent
from `scripts/gate.sh` and `.github/workflows/ci.yml`. The gate itself was not run for
this document because no code changed. [Host] statements describe the session's visible
roster and tools and may differ in another session.
