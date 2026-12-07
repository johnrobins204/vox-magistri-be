# services/inference_service.py

from __future__ import annotations

import asyncio
import math
import threading
import time
from collections import OrderedDict
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from queue import Empty, Full, Queue
from typing import Any
from uuid import uuid4

from app.intelligence.client import OllamaClient
from app.intelligence.prompt_builders import (
    build_campaign_system_section,
    build_character_section,
    build_chat_messages,
    build_encounter_section,
    build_sidechat_system_prompt,
    build_system_prompt,
    build_world_section,
    load_voice_configs,
    pack_recap_turns,
    select_recap_turns,
    select_world_entities,
)
from app.intelligence.tool_handler import detect_tool, message_kind
from app.reference.species import Species
from app.services.logger import get_logger
from app.services.messages import find_reply
from app.services.world_mining import mine_reply
from app.type_defs import InferenceEventKind, MessageKind

logger = get_logger(__name__)
MAX_QUEUE_SIZE = 20
MAX_TERMINAL_EVENTS = 100


@dataclass(frozen=True)
class InferenceEvent:
    kind: InferenceEventKind
    message_id: str
    text: str | None = None
    reply_id: str | None = None
    error: str | None = None

    @property
    def type(self) -> str:
        return str(self.kind)

    def __getitem__(self, key: str) -> Any:
        return getattr(self, key)


class InferenceSubscription:
    def __init__(self):
        self._queue: Queue[InferenceEvent] = Queue()

    def put(self, event: InferenceEvent) -> None:
        self._queue.put_nowait(event)

    def drain(self) -> list[InferenceEvent]:
        events: list[InferenceEvent] = []
        while True:
            try:
                events.append(self._queue.get_nowait())
            except Empty:
                return events


class InferenceCancelled(RuntimeError):
    pass


@dataclass
class InferenceJob:
    session_id: str
    message_id: str
    prompt: str
    store: Any
    enqueued_at: float = field(default_factory=time.time)


class OllamaInferenceService:
    """
    Production-grade inference adapter for the FastAPI backend.

    Features:
    - FIFO job queue
    - Background worker thread
    - Status tracking (queued, running, completed, error, cancelled)
    - Queue position and ETA estimation
    - REST: enqueue + background processing
    - WebSocket: direct streaming via generate_tokens
    """

    def __init__(
        self,
        settings,
        tool_service=None,
        species: list[Species] | None = None,
        world_store=None,
        mention_stoplist: Iterable[str] | None = None,
    ):
        # settings must provide ollama.base_url and ollama.model
        self._client = OllamaClient(
            base_url=settings.ollama.base_url,
            default_model=settings.ollama.model,
            timeout_seconds=settings.ollama.timeout_seconds,
        )
        self._embedding_model: str | None = settings.ollama.embedding_model
        self._embedding_dimensions: int | None = settings.ollama.embedding_dimensions
        self.model_loaded: bool = False

        # Slash dispatch (SPEC-0007 WP-7); None disables it and every message uses the chat path.
        self._tool_service = tool_service
        tool_guide = tool_service.build_tool_guide() if tool_service is not None else None

        # Prompt pipeline (SPEC-0006, SPEC-0023 WP-3): voice configs are read once, here, and
        # feed both the DM system message and the player side-chat system message.
        voice_configs = load_voice_configs()
        self._system_prompt = build_system_prompt(settings.prompts, voice_configs)
        self._sidechat_prompt = build_sidechat_system_prompt(voice_configs, tool_guide=tool_guide)
        self._max_turns = settings.app.max_turns
        self._max_field_len = settings.app.max_field_len
        self._recap_budget_chars = settings.app.recap_budget_chars
        # Character species lookup (SPEC-0013 D2): built once here, never per job.
        self._species_by_id: dict[str, Species] = {s.id: s for s in (species or [])}
        # Canon world entities for the narrator (SPEC-0015 WP-6); None or budget 0 disables it.
        self._world_store = world_store
        self._world_budget: int = settings.world.entity_budget_chars
        # Post-reply mention detection (SPEC-0019 WP-5): switch, candidate cap, stop list.
        self._detect: bool = settings.world.detect_mentions
        self._max_candidates: int = settings.world.max_candidates_per_reply
        self._mention_stoplist: frozenset[str] = frozenset(mention_stoplist or ())

        # Job queue and worker control
        self._queue: Queue[InferenceJob] = Queue(maxsize=MAX_QUEUE_SIZE)
        self._shutdown_flag = threading.Event()
        # Serializes every Ollama chat call: the worker's chat and generate (ADR-0004).
        # Non-reentrant; never held around store writes or status updates.
        self._ollama_lock = threading.Lock()
        self._avg_job_seconds: float = 5.0  # simple ETA heuristic

        # Cancellation tracking
        self._cancelled: set[str] = set()
        self._active_streams: dict[str, Any] = {}
        self._subscribers: dict[str, set[InferenceSubscription]] = {}
        self._pending_events: OrderedDict[str, list[InferenceEvent]] = OrderedDict()
        self._terminal_events: OrderedDict[str, InferenceEvent] = OrderedDict()
        self.MAX_TERMINAL_EVENTS = MAX_TERMINAL_EVENTS
        self._events_lock = threading.Lock()

        # Start background worker
        self._worker = threading.Thread(
            target=self._worker_loop,
            name="ollama-inference-worker",
            daemon=True,
        )
        self._worker.start()
        logger.info("OllamaInferenceService worker started")

    def subscribe(self, message_id: str) -> InferenceSubscription:
        subscription = InferenceSubscription()
        with self._events_lock:
            self._subscribers.setdefault(message_id, set()).add(subscription)
            pending = self._pending_events.pop(message_id, [])
            terminal = self._terminal_events.get(message_id)
        for event in pending:
            subscription.put(event)
        if terminal is not None:
            subscription.put(terminal)
        return subscription

    def unsubscribe(self, message_id: str, subscription: InferenceSubscription) -> None:
        with self._events_lock:
            subscribers = self._subscribers.get(message_id)
            if subscribers is not None:
                subscribers.discard(subscription)
                if not subscribers:
                    self._subscribers.pop(message_id, None)

    def _publish(self, event: InferenceEvent, terminal: bool = False) -> None:
        with self._events_lock:
            if event.message_id in self._terminal_events:
                return
            if terminal:
                self._terminal_events[event.message_id] = event
                self._terminal_events.move_to_end(event.message_id)
                while len(self._terminal_events) > self.MAX_TERMINAL_EVENTS:
                    self._terminal_events.popitem(last=False)
            subscribers = tuple(self._subscribers.get(event.message_id, ()))
            if not subscribers and not terminal and event.kind == InferenceEventKind.TOKEN:
                self._pending_events.setdefault(event.message_id, []).append(event)
                self._pending_events.move_to_end(event.message_id)
                while len(self._pending_events) > self.MAX_TERMINAL_EVENTS:
                    self._pending_events.popitem(last=False)
            for subscription in subscribers:
                subscription.put(event)

    # ------------------------------------------------------------
    # Queueing (REST path)
    # ------------------------------------------------------------
    def enqueue(self, *, session_id: str, message_id: str, prompt: str, store) -> bool:
        """
        Enqueue a job for background processing.
        The session store already has a message record; we only update its status.
        """
        with self._events_lock:
            self._terminal_events.pop(message_id, None)
            self._pending_events.pop(message_id, None)
        job = InferenceJob(
            session_id=session_id,
            message_id=message_id,
            prompt=prompt,
            store=store,
        )
        try:
            # Mark queued before the job is visible to the worker (no race with running)
            self._update_message_status(store, session_id, message_id, "queued")
            self._queue.put_nowait(job)
        except Full:
            logger.warning("enqueue.queue_full", extra={"session_id": session_id})
            self._update_message_status(
                store, session_id, message_id, "error", {"error": "inference queue full"}
            )
            return False
        except Exception as exc:
            logger.exception("enqueue failed", extra={"error": str(exc)})
            return False

        logger.info(
            "enqueue",
            extra={
                "session_id": session_id,
                "message_id": message_id,
                "prompt_len": len(prompt),
            },
        )
        return True

    def queue_position(self, message_id: str | None) -> int | None:
        """
        Position of a queued message (0 = next up), or None if it is not waiting in the queue.
        If message_id is None, return the number of waiting jobs.
        """
        items = list(self._queue.queue)
        if message_id is None:
            return len(items)
        for idx, job in enumerate(items):
            if job.message_id == message_id:
                return idx
        return None

    def estimate_wait(self, message_id: str | None) -> float | None:
        """Rough ETA from queue position and average job time; None if not waiting."""
        pos = self.queue_position(message_id)
        if pos is None:
            return None
        return float(pos) * self._avg_job_seconds

    # ------------------------------------------------------------
    # Background worker
    # ------------------------------------------------------------
    def _worker_loop(self) -> None:
        """
        Background loop that consumes jobs from the queue and calls Ollama.
        Updates message status and appends the reply as a new assistant message.
        """
        logger.info("Inference worker loop started")
        while not self._shutdown_flag.is_set():
            try:
                job = self._queue.get(timeout=0.5)
            except Empty:
                continue

            # Check cancellation
            if job.message_id in self._cancelled:
                self._cancelled.discard(job.message_id)
                logger.info(
                    "job cancelled before start",
                    extra={
                        "session_id": job.session_id,
                        "message_id": job.message_id,
                    },
                )
                self._update_message_status(job.store, job.session_id, job.message_id, "cancelled")
                self._publish(
                    InferenceEvent(
                        kind=InferenceEventKind.CANCELLED,
                        message_id=job.message_id,
                    ),
                    terminal=True,
                )
                self._queue.task_done()
                continue

            # Mark as running
            self._update_message_status(job.store, job.session_id, job.message_id, "running")
            if job.message_id in self._cancelled:
                self._cancelled.discard(job.message_id)
                self._update_message_status(job.store, job.session_id, job.message_id, "cancelled")
                self._publish(
                    InferenceEvent(
                        kind=InferenceEventKind.CANCELLED,
                        message_id=job.message_id,
                    ),
                    terminal=True,
                )
                self._queue.task_done()
                continue

            start = time.time()
            try:
                logger.info(
                    "job.start",
                    extra={
                        "session_id": job.session_id,
                        "message_id": job.message_id,
                    },
                )
                name, args = (
                    detect_tool(job.prompt) if self._tool_service is not None else (None, None)
                )
                # /narrate with text is a narrator chat turn (SPEC-0023 WP-4); empty /narrate stays a
                # tool call and errors with the usage text.
                narrate = name == "narrate" and bool((args or "").strip())
                list_tools = getattr(self._tool_service, "list_tools", None)
                narrate_registered = bool(
                    narrate
                    and self._tool_service is not None
                    and callable(list_tools)
                    and "narrate" in list_tools()
                )
                if name is not None and (not narrate or narrate_registered):
                    # Slash job (PAT-ARCH-004): run the tool here, outside _ollama_lock. No chat
                    # builder and no client.chat.
                    logger.info(
                        "tool.dispatch",
                        extra={
                            "session_id": job.session_id,
                            "message_id": job.message_id,
                            "tool": name,
                        },
                    )
                    result = self._tool_service.invoke(
                        name,
                        args or "",
                        {
                            "store": job.store,
                            "session_id": job.session_id,
                            "message_id": job.message_id,
                            "inference": self,
                            "world_store": self._world_store,
                        },
                    )
                    text = result["text"]
                    if job.message_id in self._cancelled:
                        raise InferenceCancelled()
                    reply_id = self._append_reply(
                        job.store,
                        job.session_id,
                        job.message_id,
                        text,
                        meta={**result["meta"], "tool": name, "kind": message_kind(name)},
                    )
                    if name == "narrate" and str(args or "").strip().lower() == "last-turn":
                        turn_identity = (result.get("meta") or {}).get("turn_identity")
                        if isinstance(turn_identity, str) and turn_identity:
                            try:
                                job.store.update_message_status(
                                    job.session_id,
                                    job.message_id,
                                    "completed",
                                    {
                                        "turn_identity": turn_identity,
                                        "narrative_only": True,
                                    },
                                )
                            except Exception:
                                logger.warning(
                                    "narrate.last_turn_declaration_link_failed",
                                    extra={
                                        "session_id": job.session_id,
                                        "turn_identity": turn_identity,
                                    },
                                )
                            save = getattr(job.store, "save_committed_turn_display", None)
                            if callable(save):
                                try:
                                    save(
                                        job.session_id,
                                        turn_identity,
                                        status="success",
                                        narration=text,
                                        declaration_message_id=job.message_id,
                                        reply_message_id=reply_id,
                                        retryable=False,
                                    )
                                except Exception:
                                    logger.warning(
                                        "narrate.last_turn_display_save_failed",
                                        extra={
                                            "session_id": job.session_id,
                                            "turn_identity": turn_identity,
                                        },
                                    )
                else:
                    history = job.store.list_messages(job.session_id)
                    current = job.store.get_message(job.session_id, job.message_id)
                    character = job.store.get_character(job.session_id)
                    encounter = job.store.get_encounter(job.session_id)
                    # /narrate uses the DM narrator system message; plain chat the side-chat one.
                    system = self._system_prompt if narrate else self._sidechat_prompt
                    current_text = args.strip() if narrate else job.prompt
                    species_resolved = False
                    recap_pairs = 0
                    recap_chars = 0
                    campaign_prompt: str | None = None
                    if narrate:
                        try:
                            setup = job.store.get_campaign_setup(job.session_id)
                            campaign_prompt = setup["prompt"] if setup is not None else None
                        except Exception:
                            logger.warning(
                                "campaign_setup.unavailable",
                                extra={
                                    "session_id": job.session_id,
                                    "message_id": job.message_id,
                                },
                            )
                        campaign_section = build_campaign_system_section(campaign_prompt)
                        if campaign_section:
                            system = system + "\n\n" + campaign_section
                    if narrate and self._recap_budget_chars > 0:
                        recap_turns = select_recap_turns(
                            history,
                            job.message_id,
                            max_turns=self._max_turns,
                            narrative_only=bool(
                                current
                                and (current.get("meta") or {}).get("narrative_only") is True
                            ),
                        )
                        recap, recap_pairs = pack_recap_turns(
                            recap_turns,
                            self._recap_budget_chars,
                        )
                        if recap:
                            system = system + "\n\n" + recap
                            recap_chars = len(recap)
                    encounter_section = build_encounter_section(encounter)
                    if encounter_section:
                        system = system + "\n\n" + encounter_section
                    if character is not None:
                        species = self._species_by_id.get(character.get("species_id") or "")
                        species_resolved = species is not None
                        section = build_character_section(
                            character,
                            species.name if species else None,
                            species.character_creation_implications if species else None,
                            max_field_len=self._max_field_len,
                        )
                        system = system + "\n\n" + section
                    messages = build_chat_messages(
                        system,
                        history,
                        job.message_id,
                        current_text,
                        max_turns=self._max_turns,
                        max_field_len=self._max_field_len,
                        narrative_only=bool(
                            current and (current.get("meta") or {}).get("narrative_only") is True
                        ),
                    )
                    if self._world_store is not None and self._world_budget > 0:
                        messages = self._inject_world(
                            messages,
                            job,
                            campaign_prompt if narrate else None,
                        )
                    logger.info(
                        "prompt.built",
                        extra={
                            "session_id": job.session_id,
                            "message_id": job.message_id,
                            "history_count": len(messages) - 2,
                            "message_count": len(messages),
                            "character": character is not None,
                            "species_resolved": species_resolved,
                            "recap_pairs": recap_pairs,
                            "recap_chars": recap_chars,
                            "encounter_participants": len(
                                encounter.get("participants", [])
                                if encounter and encounter.get("active") is True
                                else []
                            ),
                        },
                    )
                    text = self._stream_chat(job, messages)

                    # Append the reply as a new assistant message; the user message is untouched.
                    # Player side-chat is admin kind; /narrate is narrative and mined (SPEC-0023).
                    reply_meta = (
                        {"tool": "narrate", "kind": message_kind("narrate")}
                        if narrate
                        else {"kind": MessageKind.ADMIN}
                    )
                    if job.message_id in self._cancelled:
                        raise InferenceCancelled()
                    reply_id = self._append_reply(
                        job.store,
                        job.session_id,
                        job.message_id,
                        text,
                        meta=reply_meta,
                    )
                if job.message_id in self._cancelled:
                    raise InferenceCancelled()
                self._update_message_status(job.store, job.session_id, job.message_id, "completed")
                self._publish(
                    InferenceEvent(
                        kind=InferenceEventKind.DONE,
                        message_id=job.message_id,
                        reply_id=reply_id,
                    ),
                    terminal=True,
                )

                duration = time.time() - start
                # Simple moving average for ETA
                self._avg_job_seconds = (self._avg_job_seconds * 0.8) + (duration * 0.2)

                logger.info(
                    "job.completed",
                    extra={
                        "session_id": job.session_id,
                        "message_id": job.message_id,
                        "duration": duration,
                    },
                )
                # Only /narrate is mined (PAT-ARCH-012); side-chat and other tools are not.
                if name == "narrate" and str(args or "").strip().lower() != "last-turn":
                    self._detect_mentions(job, reply_id, text)
            except InferenceCancelled:
                logger.info(
                    "job.cancelled",
                    extra={
                        "session_id": job.session_id,
                        "message_id": job.message_id,
                    },
                )
                self._update_message_status(job.store, job.session_id, job.message_id, "cancelled")
                self._publish(
                    InferenceEvent(
                        kind=InferenceEventKind.CANCELLED,
                        message_id=job.message_id,
                    ),
                    terminal=True,
                )
            except Exception as exc:
                logger.error(
                    "job.failed",
                    extra={
                        "session_id": job.session_id,
                        "message_id": job.message_id,
                        "error_type": type(exc).__name__,
                    },
                )
                self._update_message_status(
                    job.store,
                    job.session_id,
                    job.message_id,
                    "error",
                    {"error": str(exc)},
                )
                self._publish(
                    InferenceEvent(
                        kind=InferenceEventKind.ERROR,
                        message_id=job.message_id,
                        error=str(exc),
                    ),
                    terminal=True,
                )
            finally:
                self._queue.task_done()

        logger.info("Inference worker loop exiting")

    def _stream_chat(self, job: InferenceJob, messages: list[dict[str, str]]) -> str:
        """Stream one chat job under the Ollama lock, publishing provisional tokens."""
        with self._ollama_lock:
            if job.message_id in self._cancelled:
                raise InferenceCancelled()

            # Compatibility for existing one-shot test doubles that override chat only.
            if "chat" in vars(self._client):
                text = self._client.chat(messages)
                if job.message_id in self._cancelled:
                    raise InferenceCancelled()
                return text

            iterator = self._client.chat_stream(messages)
            with self._events_lock:
                self._active_streams[job.message_id] = iterator
            parts: list[str] = []
            try:
                for token in iterator:
                    if job.message_id in self._cancelled:
                        raise InferenceCancelled()
                    if token:
                        parts.append(str(token))
                        self._publish(
                            InferenceEvent(
                                kind=InferenceEventKind.TOKEN,
                                message_id=job.message_id,
                                text=str(token),
                            )
                        )
                if job.message_id in self._cancelled:
                    raise InferenceCancelled()
                return "".join(parts)
            finally:
                with self._events_lock:
                    self._active_streams.pop(job.message_id, None)
                close = getattr(iterator, "close", None)
                if callable(close):
                    try:
                        close()
                    except Exception:
                        logger.exception(
                            "stream.close_failed",
                            extra={
                                "session_id": job.session_id,
                                "message_id": job.message_id,
                            },
                        )

    def _inject_world(
        self,
        messages: list[dict[str, str]],
        job: InferenceJob,
        campaign_prompt: str | None = None,
    ) -> list[dict[str, str]]:
        """Append the canon world section to the system message (SPEC-0015 WP-6). Fail-soft."""
        try:
            entities = self._world_store.list_entities(job.session_id)
        except Exception:
            logger.warning(
                "world.unavailable",
                extra={"session_id": job.session_id, "message_id": job.message_id},
            )
            entities = []
        query_texts = [m["content"] for m in messages[1:]]
        if campaign_prompt:
            query_texts.append(campaign_prompt)
        selected = select_world_entities(entities, query_texts, self._world_budget)
        section = build_world_section(selected)
        if not section:
            return messages
        messages[0] = {"role": "system", "content": messages[0]["content"] + "\n\n" + section}
        logger.info(
            "world.injected",
            extra={
                "session_id": job.session_id,
                "message_id": job.message_id,
                "candidates": len(entities),
                "selected": len(selected),
            },
        )
        return messages

    def _detect_mentions(self, job: InferenceJob, reply_id: str, text: str) -> None:
        """Mine a finished reply into pending world rows (SPEC-0019 WP-5). Fail-soft: never raises
        and never changes a message status. Counts only in logs (PAT-ARCH-012 rule 6)."""
        if self._world_store is None or not self._detect:
            return
        started = time.perf_counter()
        try:
            reply = job.store.get_message(job.session_id, reply_id)
            if reply is None or not reply["canon"]:
                return
            character = job.store.get_character(job.session_id)
            stoplist = set(self._mention_stoplist)
            if character is not None and character.get("name"):
                stoplist.add(character["name"])
            counts = mine_reply(
                self._world_store,
                session_id=job.session_id,
                reply_id=reply_id,
                text=text,
                stoplist=stoplist,
                max_candidates=self._max_candidates,
            )
            logger.info(
                "world.detected",
                extra={
                    "session_id": job.session_id,
                    "message_id": job.message_id,
                    "reply_id": reply_id,
                    **counts,
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                },
            )
        except Exception as exc:
            logger.warning(
                "world.detect_failed",
                extra={
                    "session_id": job.session_id,
                    "message_id": job.message_id,
                    "error": str(exc),
                },
            )

    # ------------------------------------------------------------
    # Store helpers (best-effort, no strict schema assumptions)
    # ------------------------------------------------------------
    def _update_message_status(
        self, store, session_id: str, message_id: str, status: str, meta: dict | None = None
    ) -> None:
        try:
            store.update_message_status(
                session_id,
                message_id,
                status,
                meta={"updated_by": "inference_worker", **(meta or {})},
            )
        except Exception:
            logger.exception(
                "update_message_status failed",
                extra={"session_id": session_id, "message_id": message_id, "status": status},
            )

    def _append_reply(
        self,
        store,
        session_id: str,
        user_message_id: str,
        text: str,
        meta: dict | None = None,
    ) -> str:
        """
        Write the reply for a user message: revise the existing reply in place (regenerate,
        PAT-ARCH-010), else append a new assistant message linked by meta.reply_to. Exceptions
        propagate so the worker marks the job as error.
        """
        existing = find_reply(store, session_id, user_message_id)
        if existing is not None:
            store.update_message(
                session_id, existing["id"], content=text, meta=meta, reason="regenerate"
            )
            logger.info(
                "reply.revised",
                extra={
                    "session_id": session_id,
                    "message_id": user_message_id,
                    "reply_id": existing["id"],
                },
            )
            return existing["id"]
        reply_id = str(uuid4())
        store.create_message(
            session_id,
            reply_id,
            {
                "role": "assistant",
                "content": text,
                "meta": {**(meta or {}), "reply_to": user_message_id},
            },
            status="completed",
        )
        store.update_message_status(session_id, reply_id, "completed")
        logger.info(
            "reply.appended",
            extra={"session_id": session_id, "message_id": user_message_id, "reply_id": reply_id},
        )
        return reply_id

    # ------------------------------------------------------------
    # Locked model access
    # ------------------------------------------------------------
    def _call_locked(
        self,
        call: Callable[..., Any],
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        """Run one client call under the shared Ollama lock."""
        with self._ollama_lock:
            return call(*args, **kwargs)

    # ------------------------------------------------------------
    # Single-prompt generation (tools, e.g. narrate)
    # ------------------------------------------------------------
    def generate(self, prompt: str) -> str:
        """Run one prompt through Ollama under the shared lock and return the reply text."""
        return self._call_locked(self._client.generate, prompt)

    def embed(self, text: str, *, model: str | None = None) -> list[float]:
        """Embed text through the Ollama client under the shared inference lock."""
        model_name = model or self._embedding_model
        if not model_name:
            return []
        vector = self._call_locked(self._client.embed, text, model=model_name)
        if not isinstance(vector, list) or not all(
            isinstance(value, int | float)
            and not isinstance(value, bool)
            and math.isfinite(float(value))
            for value in vector
        ):
            raise ValueError("Embedding endpoint returned an invalid vector.")
        result = [float(value) for value in vector]
        if self._embedding_dimensions is not None and len(result) != self._embedding_dimensions:
            raise ValueError("Embedding vector dimension mismatch.")
        return result

    def probe_health(self) -> bool:
        """Probe model availability without taking the inference serialization lock."""
        healthy = bool(self._client.probe_health())
        self.model_loaded = healthy
        return healthy

    # ------------------------------------------------------------
    # Token generation (WebSocket path)
    # ------------------------------------------------------------
    async def generate_tokens(
        self,
        *,
        prompt: str,
        session_id: str | None,
        message_id: str,
    ):
        """
        WebSocket streaming path: call Ollama synchronously and yield tokens.
        For now, we yield the full text as a single token; later you can
        switch to Ollama's streaming API and chunk by tokens.
        """
        try:
            logger.info(
                "ws.generate_tokens.start",
                extra={"session_id": session_id, "message_id": message_id},
            )
            text = await asyncio.to_thread(self.generate, prompt)
            # Simple single-token stream; you can split by sentences or tokens later.
            yield text
            logger.info(
                "ws.generate_tokens.done",
                extra={"session_id": session_id, "message_id": message_id},
            )
        except Exception as exc:
            logger.error(
                "ws.generate_tokens.failed",
                extra={
                    "session_id": session_id,
                    "message_id": message_id,
                    "error_type": type(exc).__name__,
                },
            )
            yield f"[error] {exc}"

    # ------------------------------------------------------------
    # Cancellation
    # ------------------------------------------------------------
    def cancel(self, message_id: str) -> bool:
        """
        Mark a message as cancelled; worker will skip it if not yet started.
        """
        try:
            self._cancelled.add(message_id)
            with self._events_lock:
                stream = self._active_streams.get(message_id)
            self._publish(
                InferenceEvent(
                    kind=InferenceEventKind.CANCELLED,
                    message_id=message_id,
                ),
                terminal=True,
            )
            if stream is not None:
                close = getattr(stream, "close", None)
                if callable(close):
                    try:
                        close()
                    except Exception:
                        logger.exception(
                            "cancel.stream_close_failed",
                            extra={"message_id": message_id},
                        )
            logger.info("cancel", extra={"message_id": message_id})
            return True
        except Exception:
            logger.exception("cancel failed", extra={"message_id": message_id})
            return False

    # ------------------------------------------------------------
    # Token validation (stub)
    # ------------------------------------------------------------
    def validate_token(self, token: str) -> bool:
        # For now, accept any token; your require_local_token already checks "Bearer dev".
        return True

    # ------------------------------------------------------------
    # Shutdown hook
    # ------------------------------------------------------------
    async def shutdown(self):
        """
        Signal the worker to stop and wait for it to exit.
        """
        logger.info("OllamaInferenceService shutdown requested")
        self._shutdown_flag.set()
        try:
            if self._worker.is_alive():
                self._worker.join(timeout=5.0)
        except Exception:
            logger.exception("Error joining worker thread")
