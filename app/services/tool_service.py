# services/tool_service.py
"""
ToolService: discover, register, and invoke tool modules under intelligence.tools.

Responsibilities:
- Discover tool modules in the intelligence.tools package and register callable tool entrypoints.
- Provide a stable `invoke(name, args, context, *, client_context)` API for UI and services.
- Expose tool metadata/schemas for callers without coupling tool execution to LLM orchestration.
- Allow reloading tools during development.

Boundary rules:
- ToolService is tool-agnostic: it never inspects tool-specific argument syntax, resolves
  tool-specific intents, or invokes inference models. Callers own LLM turns and any
  pre-invocation intent resolution, passing results via `context`.
- Tools return display-ready output (`str` or `{"text": str, "meta": dict}`) without
  requiring callers to parse or post-process `"text"`.

Tool contract (expected in each tool module):
- NAME: str
- DESCRIPTION: str (optional, one line, shown in the client tool picker)
- USAGE: str (optional, slash usage string for the tool guide)
- GUIDE_HINT: str (optional, usage guidance for the tool guide)
- TOOL_SCHEMA: dict | Any (optional, structured schema exposed to callers)
- run(args: str, context: dict) -> str | {"text": str, "meta": dict}

Context built for each tool, lowest to highest precedence:
1. `client_context` (untrusted). Keys in SERVER_CONTEXT_KEYS, and keys present in
   `default_context`, are dropped; their names (never values) are logged once at WARNING.
2. `self.default_context` (server objects, e.g. "repos", "inference"). Tools that
   require model output call `context["inference"].generate(prompt)`; they never access
   an Ollama client or other transport implementation.
3. `context` (server-supplied by the caller; may carry protected keys).
A "logger" is supplied if none of the above provides one.

Error behaviour (ADR-0004 D3):
- `invoke` raises `UnknownToolError("Unknown tool: <name>")` for an unregistered name.
- Exceptions raised by a tool propagate unchanged (`ToolError` is for user-facing input errors).
- The registry lock is held only while the tool is looked up, never while it runs.
- Results are normalized to `{"text": str, "meta": dict}`; any other result type raises TypeError.

Usage:
    svc = ToolService(default_context={"repos": repos, "reference": reference})
    svc.reload_tools()
    svc.invoke("attack", "longsword vs 15")
"""

from __future__ import annotations

import threading
import types
from collections.abc import Callable
from typing import Any

from app.intelligence.prompts import ToolGuideEntry, build_tool_guide
from app.intelligence.tools import ToolError, discover_tool_modules
from app.services.tool_sdk_adapters import build_tool_services
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.services.logger import get_logger

logger = get_logger(__name__)

# Keys a client may never supply through `client_context` (ADR-0004 D3).
SERVER_CONTEXT_KEYS = frozenset(
    {
        "inference",
        "repos",
        "store",
        "session_id",
        "message_id",
        "logger",
        "rng",
        "mutation",
        "mutation_workflow",
        "mutation_required",
        "target_id",
        "target_participant_id",
        "participant_id",
        "source",
        "action_economy",
        "actor_id",
        "pending_effect",
        "attack_plan",
        "defer_effects",
    }
)


class UnknownToolError(LookupError):
    """Raised by ToolService when no tool is registered under the given name."""


class ToolService:
    def __init__(
        self,
        default_context: dict[str, Any] | None = None,
        discover_on_init: bool = True,
    ):
        self.default_context = default_context.copy() if default_context else {}
        self._registry: dict[str, Callable[[str, dict[str, Any]], Any]] = {}
        self._modules: dict[str, types.ModuleType] = {}
        self._lock = threading.RLock()

        if discover_on_init:
            self.reload_tools()

    # -------------------------
    # Discovery and management
    # -------------------------
    def reload_tools(self) -> None:
        """
        Discover and (re)load tool modules under app.intelligence.tools.
        Imports modules and registers any module that exposes:
            NAME: str
            run: callable(args: str, context: dict) -> Any
        """
        with self._lock:
            self._registry.clear()
            self._modules.clear()
            for name, mod in discover_tool_modules().items():
                self._registry[name] = mod.run
                self._modules[name] = mod

    def list_tools(self) -> dict[str, str]:
        """Return a mapping of tool name -> module __name__ for discovered tools."""
        with self._lock:
            return {
                name: getattr(self._modules.get(name), "__name__", "") for name in self._registry
            }

    def build_tool_guide(self) -> str:
        """Render the side-chat tool guide from currently discovered tool modules."""
        with self._lock:
            entries = [
                ToolGuideEntry(
                    name=name,
                    usage=getattr(mod, "USAGE", f"/{name}"),
                    hint=getattr(mod, "GUIDE_HINT", getattr(mod, "DESCRIPTION", "")),
                )
                for name, mod in self._modules.items()
            ]
        return build_tool_guide(entries)

    def list_tool_descriptions(self) -> dict[str, str]:
        """
        Return a mapping of tool name -> one-line DESCRIPTION for every registered tool.
        Empty string when the tool has no module, no DESCRIPTION, or a non-str DESCRIPTION.
        """
        with self._lock:
            descriptions: dict[str, str] = {}
            for name in self._registry:
                value = getattr(self._modules.get(name), "DESCRIPTION", None)
                descriptions[name] = value.strip() if isinstance(value, str) else ""
            return descriptions

    def get_tool_schema(self, name: str) -> Any:
        """
        Return the optional TOOL_SCHEMA exported by a registered tool module, or None.
        Raises UnknownToolError if `name` is not registered.
        """
        with self._lock:
            if name not in self._registry:
                raise UnknownToolError(f"Unknown tool: {name}")
            module = self._modules.get(name)
        return getattr(module, "TOOL_SCHEMA", None)

    # -------------------------
    # Invocation
    # -------------------------
    def invoke(
        self,
        name: str,
        args: str = "",
        context: dict[str, Any] | None = None,
        *,
        client_context: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Invoke a registered tool by name.

        name: tool name (as defined by tool module's NAME)
        args: freeform string passed to the tool
        context: server-supplied context, merged over default_context (highest precedence)
        client_context: untrusted context from the client; protected keys are dropped

        Returns: {"text": str, "meta": dict}

        Raises:
            UnknownToolError: no tool is registered under `name`
            TypeError: the tool returned an unsupported result type
            Any exception raised by the tool, unchanged
        """
        with self._lock:
            tool = self._registry.get(name)
            defaults = dict(self.default_context)
        if tool is None:
            raise UnknownToolError(f"Unknown tool: {name}")

        ctx = self._build_context(defaults, context, client_context, tool_name=name)
        result = tool(args, ctx)
        if name == "attack":
            economy = ctx.get("action_economy")
            pending = (
                result.get("meta", {}).get("pending_effect") if isinstance(result, dict) else None
            )
            if (
                economy is not None
                and isinstance(pending, dict)
                and ctx.get("defer_effects") is not True
            ):
                session_id = ctx.get("session_id")
                store = ctx.get("store")
                if not isinstance(session_id, str) or not session_id:
                    raise ToolError("Session not found.")
                actor_id = ctx.get("actor_id")
                if (not isinstance(actor_id, str) or not actor_id) and store is not None:
                    encounter = store.get_encounter(session_id)
                    actor_id = (
                        encounter.get("active_participant_id") if encounter is not None else None
                    )
                if not isinstance(actor_id, str) or not actor_id:
                    raise ToolError("Actor not found.")
                plan = ActionEconomyPlan(
                    actor_id=actor_id,
                    ruleset="5.5e",
                    steps=[{"kind": "action", "action_id": "attack"}],
                )
                try:
                    committed = economy.commit_step(
                        session_id,
                        plan,
                        source="ToolService:/attack",
                        pending_effect=pending,
                    )
                except ActionEconomyError as exc:
                    raise ToolError(str(exc)) from None
                except Exception:  # noqa: BLE001  # Mutation internals must not leak tool callers.
                    raise ToolError("Mutation could not be committed") from None
                audit_id = committed["audit"]["id"]
                damage = pending["amount"]
                meta = dict(result["meta"])
                meta["committed"] = True
                meta["audit_id"] = audit_id
                meta["pending_effect"] = None
                meta["committed_effect"] = pending
                result = {
                    "text": f"{result['text']} Committed damage: {damage}. Audit: {audit_id}.",
                    "meta": meta,
                }
        return _normalize_result(name, result)

    def preflight(
        self,
        name: str,
        args: str = "",
        context: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Run a registered tool's non-randomizing argument preflight."""
        with self._lock:
            module = self._modules.get(name)
            defaults = dict(self.default_context)
            registered = name in self._registry
        if not registered:
            raise UnknownToolError(f"Unknown tool: {name}")
        validate = getattr(module, "preflight", None)
        if not callable(validate):
            raise ToolError(f"Tool {name} cannot be preflighted")
        ctx = self._build_context(defaults, context, None, tool_name=name)
        result = validate(args, ctx)
        return _normalize_result(name, result)

    def _build_context(
        self,
        defaults: dict[str, Any],
        context: dict[str, Any] | None,
        client_context: dict[str, Any] | None,
        *,
        tool_name: str,
    ) -> dict[str, Any]:
        ctx: dict[str, Any] = {}
        dropped: list[str] = []
        for key, value in (client_context or {}).items():
            if key in SERVER_CONTEXT_KEYS or key in defaults:
                dropped.append(key)
            else:
                ctx[key] = value
        ctx.update(defaults)
        if context:
            ctx.update(context)
        if dropped:
            logger.warning(
                "Dropped client context keys for tool %s: %s",
                tool_name,
                ", ".join(sorted(dropped)),
            )
        if "logger" not in ctx:
            ctx["logger"] = _SimpleLogger()
        if "services" not in ctx:
            ctx["services"] = build_tool_services(ctx)
        return ctx

    # -------------------------
    # Helpers
    # -------------------------
    def register_tool(
        self,
        name: str,
        func: Callable[[str, dict[str, Any]], Any],
        module: types.ModuleType | None = None,
    ) -> None:
        """Manually register a tool function under `name`. Useful for tests or dynamic tools."""
        with self._lock:
            self._registry[name] = func
            if module is not None:
                self._modules[name] = module
            else:
                self._modules.pop(name, None)

    def unregister_tool(self, name: str) -> None:
        with self._lock:
            self._registry.pop(name, None)
            self._modules.pop(name, None)


class _SimpleLogger:
    """Tiny logger used in contexts where no logger is provided."""

    def info(self, msg: str) -> None:
        try:
            logger.info(msg)
        except Exception:
            logger.exception("Tool context info log failed")

    def warning(self, msg: str) -> None:
        try:
            logger.warning(msg)
        except Exception:
            logger.exception("Tool context warning log failed")

    def warn(self, msg: str) -> None:
        self.warning(msg)

    def error(self, msg: str) -> None:
        try:
            logger.error(msg)
        except Exception:
            logger.exception("Tool context error log failed")


def _normalize_result(name: str, result: Any) -> dict[str, Any]:
    """Return a tool result as {"text": str, "meta": dict}; reject any other type."""
    if isinstance(result, str):
        return {"text": result, "meta": {}}
    if isinstance(result, dict) and isinstance(result.get("text"), str):
        return {"text": result["text"], "meta": dict(result.get("meta") or {})}
    raise TypeError(f"Tool {name} returned an unsupported result type")


if __name__ == "__main__":
    svc = ToolService(default_context={})
    logger.info("Discovered tools: %s", svc.list_tools())
