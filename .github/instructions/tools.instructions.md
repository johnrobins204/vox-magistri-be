---
description: "Tool module contract and conventions for app/intelligence/tools."
applyTo: "app/intelligence/tools/**"
---
- A tool is a module in `app/intelligence/tools/` exposing `NAME: str` and
  `run(args: str, context: dict)`. Discovery requires only those two exports.
  `DESCRIPTION` should be a one-line picker description; `USAGE`, `GUIDE_HINT`,
  `TOOL_SCHEMA`, and `preflight` are optional metadata or workflow contracts.
  `run` returns `str` or `{"text": str, "meta": dict}`.
- Raise `app.intelligence.tools.ToolError` for bad user input; its message is
  shown to the user (HTTP 400 on direct `/invoke`; a slash command marks the
  user message `error`). `WorkflowCancelled` must remain distinguishable from an
  ordinary tool error. Other unexpected exceptions are bugs and propagate to the
  transport boundary.
- Discovery goes only through `app.intelligence.tools.discover_tool_modules` (ADR-0001); do not add a second registry or import path.
- Context: use the server-owned collaborators supplied by `ToolService`.
  `SERVER_CONTEXT_KEYS` and every default-context key are protected from
  `client_context`; the service drops attempted overrides and logs only their
  names. Server-supplied worker context adds session/message identity and other
  authoritative values. Use `context["inference"]` for all model work and
  `context.get("rng")` for randomness; never construct an Ollama client.
- Model calls should use the public inference service. One-shot generation may
  call `generate`; structured or multi-step work must submit a registered
  `WorkflowSubmission` through `submit_workflow`. Do not add raw model transport,
  inline workflow registries, or prompt-building ownership outside
  `app.intelligence.prompts`.
- Store access must remain narrow and server-derived. Tools may use explicit
  read methods needed by their contract, such as character and encounter reads.
  `character_mods.require_character(context)` is the canonical required-character
  helper. Do not add arbitrary repository access or client-selected IDs.
  `/narrate` is the explicit exception allowed to persist committed-turn display
  state and its durable declaration/reply messages; ordinary tools must not write
  conversation rows or game state directly.
- `context["reference"]` is the in-memory reference catalog for classes, species,
  weapons, rules, and creatures, set by `build_services`; read it, never open
  `app/reference/*.json` or `dnd_data/`. A tool that puts catalog text into a
  prompt follows PAT-ARCH-009: deterministic selection, a chars budget from
  settings, never truncate an entry, `meta.source` is the dataset name or
  `training` with an always-present id list, and a training reply gets a fixed
  "not checked" sentence. `/rules` is the example. A tool that shows one named
  catalog entry follows PAT-ARCH-011: `/attack` and `/monster` render a catalog
  entry with code and make no LLM call on a hit.
- Slash commands `/name args` are dispatched by the inference worker (`detect_tool`, PAT-ARCH-004); the result is stored as an assistant reply with `meta.tool` and `meta.reply_to`. An unknown `/x` is an error and is not sent to the LLM. `clear` is deleted (REQ-0008, human decision 2026-10-11): there is no `clear` tool and no replacement, and `/clear` is an unknown tool (chat: the user message is marked `error`; `POST /api/v1/intel/tools/clear/invoke`: HTTP 404).
- `ToolService.invoke` and `preflight` raise `UnknownToolError` for an
  unregistered name and propagate tool exceptions unchanged. Neither method
  holds the registry lock while tool code runs. `invoke` normalizes supported
  results to `{"text", "meta"}` and owns the `/attack` action-economy commit
  orchestration after a successful tool result.
- Log with `get_logger(__name__)`; never log prompts.
- Tests must not need network or Ollama (see `tests/test_tool_calling.py`,
  `tests/test_roll.py`, `tests/test_slash_dispatch.py`, `tests/test_rules_tool.py`,
  and `tests/test_monster_tool.py`).
