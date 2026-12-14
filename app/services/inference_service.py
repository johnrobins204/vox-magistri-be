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

from pydantic import BaseModel

from app.intelligence.client import OllamaClient
from app.intelligence.prompts import (
    build_final_chat_messages,
    build_sidechat_system_prompt,
    build_system_prompt,
    pack_recap_turns,
    select_recap_turns,
    select_world_entities,
)
from app.intelligence.tool_handler import detect_tool, message_kind
from app.intelligence.tools import ToolError
from app.intelligence.voice_config import load_voice_configs
from app.intelligence.workflows import (
    PlainChatOutput,
    WorkflowCancelled,
    WorkflowExecutor,
    WorkflowSubmission,
    WorkflowTrace,
    resolve_workflow,
)
from app.intelligence.workflows.contracts import PUBLIC_WORKFLOW_ERROR
from app.models.character.character import Character
from app.reference.species import Species
from app.services.inference_lifecycle import classify_job_dispatch
from app.services.logger import get_logger
from app.services.tool_service import UnknownToolError
from app.services.world_mining import mine_reply
from app.type_defs import InferenceEventKind, MessageKind

logger = get_logger(__name__)
MAX_QUEUE_SIZE = 3
MAX_TERMINAL_EVENTS = 100


def _public_error_message(exc: Exception) -> str:
    if isinstance(exc, ToolError | UnknownToolError):
        return str(exc)
    return PUBLIC_WORKFLOW_ERROR


@dataclass(frozen=True)
class InferenceEvent:
    kind: InferenceEventKind
    message_id: str
    text: str | None = None
    reply_id: str | None = None
    error: str | None = None
    trace: dict[str, Any] | None = None

    @property
    def type(self) -> str:
        return str(self.kind)

    def __getitem__(self, key: str) -> Any:
        return getattr(self, key)


class InferenceSubscription:
    def __init__(self, *, include_traces: bool = False):
        self.include_traces = include_traces
        self._queue: Queue[InferenceEvent] = Queue()
        self._wakeup_lock = threading.Lock()
        self._waiter: tuple[asyncio.AbstractEventLoop, asyncio.Future[None]] | None = None
        self._closed = False

    def put(self, event: InferenceEvent) -> None:
        with self._wakeup_lock:
            if self._closed:
                return
            self._queue.put_nowait(event)
            waiter = self._waiter
            self._waiter = None
        if waiter is not None:
            loop, future = waiter
            loop.call_soon_threadsafe(self._wake, future)

    @staticmethod
    def _wake(future: asyncio.Future[None]) -> None:
        if not future.done():
            future.set_result(None)

    def drain(self) -> list[InferenceEvent]:
        events: list[InferenceEvent] = []
        while True:
            try:
                events.append(self._queue.get_nowait())
            except Empty:
                return events

    async def wait(self) -> list[InferenceEvent]:
        loop = asyncio.get_running_loop()
        with self._wakeup_lock:
            if not self._queue.empty():
                return self.drain()
            if self._closed:
                return []
            future: asyncio.Future[None] = loop.create_future()
            self._waiter = (loop, future)
        try:
            await future
        finally:
            with self._wakeup_lock:
                if self._waiter is not None and self._waiter[1] is future:
                    self._waiter = None
        return self.drain()

    def close(self) -> None:
        with self._wakeup_lock:
            if self._closed:
                return
            self._closed = True
            waiter = self._waiter
            self._waiter = None
        if waiter is not None:
            loop, future = waiter
            loop.call_soon_threadsafe(self._wake, future)


class InferenceCancelled(WorkflowCancelled, RuntimeError):
    pass


@dataclass
class InferenceJob:
    session_id: str
    message_id: str
    prompt: str
    store: Any
    enqueued_at: float = field(default_factory=time.time)
    ready: threading.Event = field(default_factory=threading.Event)
    accepted: bool = False


class _ServiceWorkflowProvider:
    def __init__(
        self,
        call: Callable[[list[dict[str, str]], Callable[[str], None]], str],
    ) -> None:
        self._call = call

    def chat(
        self,
        messages: list[dict[str, str]],
        emit_token: Callable[[str], None],
    ) -> str:
        return self._call(messages, emit_token)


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
        self._shutdown_lock = threading.Lock()
        self._shutdown_complete = False
        # Serializes every Ollama chat call: the worker's chat and generate (ADR-0004).
        # Non-reentrant; never held around store writes or status updates.
        self._ollama_lock = threading.Lock()
        self._avg_job_seconds: float = 5.0  # simple ETA heuristic

        # Cancellation tracking
        self._cancelled: set[str] = set()
        self._active_streams: dict[str, Any] = {}
        self._subscribers: dict[str, set[InferenceSubscription]] = {}
        self._terminal_events: OrderedDict[str, InferenceEvent] = OrderedDict()
        self._queue_lock = threading.Lock()
        self._commit_lock = threading.Lock()
        self._tracked_messages: set[str] = set()
        self._committed_messages: set[str] = set()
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

    def subscribe(self, message_id: str, *, include_traces: bool = False) -> InferenceSubscription:
        subscription = InferenceSubscription(include_traces=include_traces)
        with self._events_lock:
            self._subscribers.setdefault(message_id, set()).add(subscription)
            terminal = self._terminal_events.get(message_id)
            if terminal is not None and (
                terminal.kind != InferenceEventKind.TRACE or include_traces
            ):
                subscription.put(terminal)
        return subscription

    def unsubscribe(self, message_id: str, subscription: InferenceSubscription) -> None:
        with self._events_lock:
            subscribers = self._subscribers.get(message_id)
            if subscribers is not None:
                subscribers.discard(subscription)
                if not subscribers:
                    self._subscribers.pop(message_id, None)
        subscription.close()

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
            for subscription in subscribers:
                if event.kind == InferenceEventKind.TRACE and not subscription.include_traces:
                    continue
                subscription.put(event)

    # ------------------------------------------------------------
    # Queueing (REST path)
    # ------------------------------------------------------------
    def enqueue(self, *, session_id: str, message_id: str, prompt: str, store) -> bool:
        """
        Enqueue a job for background processing.
        The session store already has a message record; we only update its status.
        """
        # Resolve the closed declaration before a queue slot is occupied.
        resolve_workflow(WorkflowSubmission(workflow="plain_chat", input={}))
        with self._queue_lock:
            if message_id in self._tracked_messages:
                return False
            with self._events_lock:
                self._terminal_events.pop(message_id, None)
            job = InferenceJob(
                session_id=session_id,
                message_id=message_id,
                prompt=prompt,
                store=store,
            )
            try:
                self._tracked_messages.add(message_id)
                self._update_message_status(store, session_id, message_id, "queued")
                self._queue.put_nowait(job)
                job.accepted = True
                job.ready.set()
            except Full:
                job.ready.set()
                self._tracked_messages.discard(message_id)
                logger.warning("enqueue.queue_full", extra={"session_id": session_id})
                self._update_message_status(
                    store, session_id, message_id, "error", {"error": "inference queue full"}
                )
                return False
            except Exception as exc:
                logger.exception("enqueue failed", extra={"error": str(exc)})
                self._remove_queued_job(job)
                job.ready.set()
                self._tracked_messages.discard(message_id)
                synchronized = False
                try:
                    self._update_message_status(
                        store,
                        session_id,
                        message_id,
                        "error",
                        {"error": PUBLIC_WORKFLOW_ERROR},
                    )
                    synchronized = True
                except Exception:
                    logger.exception(
                        "enqueue.error_status_failed",
                        extra={"session_id": session_id, "message_id": message_id},
                    )
                if not synchronized:
                    return False
                raise

        logger.info(
            "enqueue",
            extra={
                "session_id": session_id,
                "message_id": message_id,
                "prompt_len": len(prompt),
            },
        )
        return True

    def _remove_queued_job(self, job: InferenceJob) -> bool:
        """Best-effort rollback for a job inserted before enqueue bookkeeping failed."""
        with self._queue.mutex:
            try:
                self._queue.queue.remove(job)
            except ValueError:
                return False
            self._queue.unfinished_tasks -= 1
            self._queue.not_full.notify()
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
        """Consume queued jobs while lifecycle details remain in `_process_job`."""
        logger.info("Inference worker loop started")
        while not self._shutdown_flag.is_set():
            try:
                job = self._queue.get(timeout=0.5)
            except Empty:
                continue
            try:
                job.ready.wait()
                if job.accepted:
                    self._process_job(job)
            finally:
                self._queue.task_done()
        logger.info("Inference worker loop exiting")

    def _process_job(self, job: InferenceJob) -> None:
        if self._cancel_job(job, log=True):
            return
        start = time.time()
        try:
            self._update_message_status(job.store, job.session_id, job.message_id, "running")
            if self._cancel_job(job):
                return
            logger.info(
                "job.start", extra={"session_id": job.session_id, "message_id": job.message_id}
            )
            name, args, reply_id, text = self._execute_job(job)
            self._raise_if_cancelled(job.message_id)
            self._publish(
                InferenceEvent(InferenceEventKind.DONE, job.message_id, reply_id=reply_id),
                terminal=True,
            )
            with self._queue_lock:
                self._tracked_messages.discard(job.message_id)
            with self._commit_lock:
                self._committed_messages.discard(job.message_id)
            duration = time.time() - start
            self._avg_job_seconds = (self._avg_job_seconds * 0.8) + (duration * 0.2)
            logger.info(
                "job.completed",
                extra={
                    "session_id": job.session_id,
                    "message_id": job.message_id,
                    "duration": duration,
                },
            )
            if name == "narrate" and str(args or "").strip().lower() != "last-turn":
                self._detect_mentions(job, reply_id, text)
        except InferenceCancelled:
            self._cancel_job(job, force=True)
        except Exception as exc:  # noqa: BLE001  # Isolate failures to keep the worker loop alive.
            self._fail_job(job, exc)

    def _cancel_job(self, job: InferenceJob, *, force: bool = False, log: bool = False) -> bool:
        if not force and job.message_id not in self._cancelled:
            return False
        self._cancelled.discard(job.message_id)
        if log:
            logger.info(
                "job cancelled before start",
                extra={"session_id": job.session_id, "message_id": job.message_id},
            )
        logger.info(
            "job.cancelled", extra={"session_id": job.session_id, "message_id": job.message_id}
        )
        if not self._update_message_status(
            job.store,
            job.session_id,
            job.message_id,
            "cancelled",
            suppress_errors=True,
        ):
            self._fail_job(job, RuntimeError("cancellation status update failed"))
            return True
        self._publish(InferenceEvent(InferenceEventKind.CANCELLED, job.message_id), terminal=True)
        with self._queue_lock:
            self._tracked_messages.discard(job.message_id)
        return True

    def _fail_job(self, job: InferenceJob, exc: Exception) -> None:
        logger.error(
            "job.failed",
            extra={
                "session_id": job.session_id,
                "message_id": job.message_id,
                "error_type": type(exc).__name__,
            },
        )
        durable = False
        try:
            self._update_message_status(
                job.store,
                job.session_id,
                job.message_id,
                "error",
                {"error": _public_error_message(exc)},
            )
            durable = True
        except Exception:
            logger.exception(
                "job.error_status_failed",
                extra={"session_id": job.session_id, "message_id": job.message_id},
            )
        if durable:
            self._publish(
                InferenceEvent(
                    InferenceEventKind.ERROR,
                    job.message_id,
                    error=_public_error_message(exc),
                ),
                terminal=True,
            )
        with self._queue_lock:
            self._tracked_messages.discard(job.message_id)

    def _raise_if_cancelled(self, message_id: str) -> None:
        if message_id in self._cancelled:
            raise InferenceCancelled()

    def _execute_job(self, job: InferenceJob) -> tuple[str | None, str | None, str, str]:
        name, args = detect_tool(job.prompt) if self._tool_service is not None else (None, None)
        list_tools = getattr(self._tool_service, "list_tools", None)
        registered = frozenset(list_tools()) if callable(list_tools) else frozenset()
        dispatch = classify_job_dispatch(name, args, registered)
        if dispatch.use_tool:
            reply_id, text = self._execute_tool_job(job, dispatch)
        else:
            reply_id, text = self._execute_chat_job(job, dispatch)
        return dispatch.name, dispatch.args, reply_id, text

    def _execute_tool_job(self, job: InferenceJob, dispatch) -> tuple[str, str]:
        logger.info(
            "tool.dispatch",
            extra={
                "session_id": job.session_id,
                "message_id": job.message_id,
                "tool": dispatch.name,
            },
        )
        result = self._tool_service.invoke(
            dispatch.name,
            dispatch.args or "",
            {
                "store": job.store,
                "session_id": job.session_id,
                "message_id": job.message_id,
                "inference": self,
                "world_store": self._world_store,
            },
        )
        text = result["text"]
        self._raise_if_cancelled(job.message_id)
        reply_id = self._append_reply(
            job.store,
            job.session_id,
            job.message_id,
            text,
            meta={**result["meta"], "tool": dispatch.name, "kind": message_kind(dispatch.name)},
        )
        if dispatch.name == "narrate" and str(dispatch.args or "").strip().lower() == "last-turn":
            self._record_last_turn_narration(job, reply_id, text, result)
        return reply_id, text

    def _record_last_turn_narration(
        self, job: InferenceJob, reply_id: str, text: str, result: dict
    ) -> None:
        turn_identity = (result.get("meta") or {}).get("turn_identity")
        if not isinstance(turn_identity, str) or not turn_identity:
            return
        try:
            job.store.update_message_status(
                job.session_id,
                job.message_id,
                "completed",
                {"turn_identity": turn_identity, "narrative_only": True},
            )
        except Exception:  # noqa: BLE001  # Declaration linkage is best-effort after narration.
            logger.warning(
                "narrate.last_turn_declaration_link_failed",
                extra={"session_id": job.session_id, "turn_identity": turn_identity},
            )
        self._save_last_turn_display(job, reply_id, text, turn_identity)

    def _save_last_turn_display(
        self, job: InferenceJob, reply_id: str, text: str, turn_identity: str
    ) -> None:
        save = getattr(job.store, "save_committed_turn_display", None)
        if not callable(save):
            return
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
        except Exception:  # noqa: BLE001  # Durable display retry metadata is best-effort.
            logger.warning(
                "narrate.last_turn_display_save_failed",
                extra={"session_id": job.session_id, "turn_identity": turn_identity},
            )

    def _execute_chat_job(self, job: InferenceJob, dispatch) -> tuple[str, str]:
        messages, narrate = self._build_chat_job_messages(job, dispatch)
        workflow = resolve_workflow(
            WorkflowSubmission(
                workflow="plain_chat",
                input={"messages": messages},
            )
        )
        submission = WorkflowSubmission(workflow="plain_chat", input={"messages": messages})
        reply_id: str | None = None

        def commit(output) -> None:
            nonlocal reply_id
            meta = (
                {"tool": "narrate", "kind": message_kind("narrate")}
                if narrate
                else {"kind": MessageKind.ADMIN}
            )
            self._raise_if_cancelled(job.message_id)
            reply_id = self._append_reply(
                job.store,
                job.session_id,
                job.message_id,
                output.text,
                meta=meta,
            )

        output = PlainChatOutput.model_validate(
            self._execute_registered_workflow(
                workflow,
                submission,
                provider_call=lambda chat_messages, _emit_token: self._stream_chat(
                    job, chat_messages
                ),
                message_id=job.message_id,
                commit=commit,
            )
        )
        if reply_id is None:
            raise RuntimeError("workflow commit did not produce a reply")
        return reply_id, output.text

    def _record_workflow_trace(self, message_id: str, trace: WorkflowTrace) -> None:
        self._publish(
            InferenceEvent(
                InferenceEventKind.TRACE,
                message_id,
                trace=trace.model_dump(mode="json"),
            )
        )

    def _build_chat_job_messages(self, job: InferenceJob, dispatch):
        history = job.store.list_messages(job.session_id)
        current = job.store.get_message(job.session_id, job.message_id)
        raw_character = job.store.get_character(job.session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        encounter = job.store.get_encounter(job.session_id)
        current_text = dispatch.args.strip() if dispatch.narrate else job.prompt
        campaign_prompt = self._campaign_context(job) if dispatch.narrate else None
        recap_turns, recap_pairs, recap_chars = self._recap_context(
            job, history, current, dispatch.narrate
        )
        species_name, species_implications, species_resolved = self._species_context(character)
        narrative_only = bool(current and (current.get("meta") or {}).get("narrative_only") is True)
        assembly = {
            "campaign_prompt": campaign_prompt,
            "recap_turns": recap_turns,
            "recap_budget_chars": self._recap_budget_chars,
            "encounter": encounter,
            "character": character,
            "species_name": species_name,
            "species_implications": species_implications,
            "max_turns": self._max_turns,
            "max_field_len": self._max_field_len,
            "narrative_only": narrative_only,
        }
        system = self._system_prompt if dispatch.narrate else self._sidechat_prompt
        messages = build_final_chat_messages(
            system, history, job.message_id, current_text, **assembly
        )
        messages = self._inject_world_context(
            job,
            system,
            messages,
            history,
            current_text,
            assembly,
            dispatch.narrate,
            campaign_prompt,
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
        return messages, dispatch.narrate

    def _campaign_context(self, job: InferenceJob) -> str | None:
        try:
            setup = job.store.get_campaign_setup(job.session_id)
            return setup["prompt"] if setup is not None else None
        except Exception:  # noqa: BLE001  # Campaign context is optional prompt input.
            logger.warning(
                "campaign_setup.unavailable",
                extra={"session_id": job.session_id, "message_id": job.message_id},
            )
            return None

    def _recap_context(self, job, history, current, narrate):
        if not narrate or self._recap_budget_chars <= 0:
            return [], 0, 0
        turns = select_recap_turns(
            history,
            job.message_id,
            max_turns=self._max_turns,
            narrative_only=bool(
                current and (current.get("meta") or {}).get("narrative_only") is True
            ),
        )
        recap, pairs = pack_recap_turns(turns, self._recap_budget_chars)
        return turns, pairs, len(recap)

    def _species_context(self, character):
        species = (
            self._species_by_id.get(character.identity.species_slug)
            if character is not None
            else None
        )
        if species is None:
            return None, None, False
        return species.name, species.character_creation_implications, True

    def _inject_world_context(
        self, job, system, messages, history, current_text, assembly, narrate, campaign_prompt
    ):
        if self._world_store is None or self._world_budget <= 0:
            return messages
        try:
            entities = self._world_store.list_entities(job.session_id)
        except Exception:  # noqa: BLE001  # World guidance is optional prompt input.
            logger.warning(
                "world.unavailable",
                extra={"session_id": job.session_id, "message_id": job.message_id},
            )
            entities = []
        query_texts = [message["content"] for message in messages[1:]]
        if campaign_prompt and narrate:
            query_texts.append(campaign_prompt)
        selected = select_world_entities(entities, query_texts, self._world_budget)
        if not selected:
            return messages
        messages = build_final_chat_messages(
            system,
            history,
            job.message_id,
            current_text,
            selected_world_entities=selected,
            **assembly,
        )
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
            raw_character = job.store.get_character(job.session_id)
            character = (
                Character.model_validate(raw_character) if raw_character is not None else None
            )
            stoplist = set(self._mention_stoplist)
            if character is not None:
                stoplist.add(character.identity.name)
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
        except Exception as exc:  # noqa: BLE001  # Mining must never change completed reply status.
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
        self,
        store,
        session_id: str,
        message_id: str,
        status: str,
        meta: dict | None = None,
        *,
        suppress_errors: bool = False,
    ) -> bool:
        try:
            store.update_message_status(
                session_id,
                message_id,
                status,
                meta={"updated_by": "inference_worker", **(meta or {})},
            )
            return True
        except Exception:
            logger.exception(
                "update_message_status failed",
                extra={"session_id": session_id, "message_id": message_id, "status": status},
            )
            if not suppress_errors:
                raise
            return False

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
        with self._commit_lock:
            self._raise_if_cancelled(user_message_id)
            reply = store.commit_inference_reply(
                session_id,
                user_message_id,
                text,
                meta=meta,
                reply_id=str(uuid4()),
            )
            self._committed_messages.add(user_message_id)
            reply_id = reply["id"]
        logger.info(
            "reply.committed",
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
        """Run one prompt through the registered workflow boundary."""
        return self.submit_workflow(
            WorkflowSubmission(
                workflow="plain_chat",
                input={"messages": [{"role": "user", "content": prompt}]},
            )
        ).text

    def submit_workflow(
        self,
        submission: WorkflowSubmission,
        *,
        message_id: str | None = None,
    ) -> BaseModel:
        """Execute one registered, ephemeral call-response workflow."""
        workflow = resolve_workflow(submission)
        committed: BaseModel | None = None

        def provider_call(
            messages: list[dict[str, str]],
            emit_token: Callable[[str], None],
        ) -> str:
            if message_id is not None:
                self._raise_if_cancelled(message_id)
            text = self._call_locked(self._client.chat, messages)
            if message_id is not None:
                self._raise_if_cancelled(message_id)
            emit_token(text)
            return text

        def commit(output) -> None:
            nonlocal committed
            if message_id is not None:
                self._raise_if_cancelled(message_id)
            committed = output.model_copy(deep=True)

        def emit_token(token: str) -> None:
            if message_id is not None:
                self._publish(
                    InferenceEvent(
                        kind=InferenceEventKind.TOKEN,
                        message_id=message_id,
                        text=token,
                    )
                )

        result = self._execute_registered_workflow(
            workflow,
            submission,
            provider_call=provider_call,
            message_id=message_id,
            commit=commit,
            emit_token=emit_token,
        )
        if committed is None or result != committed:
            raise RuntimeError("workflow commit did not complete")
        return committed

    def _execute_registered_workflow(
        self,
        workflow,
        submission: WorkflowSubmission,
        *,
        provider_call: Callable[[list[dict[str, str]], Callable[[str], None]], str],
        message_id: str | None,
        commit: Callable[[object], None],
        emit_token: Callable[[str], None] | None = None,
    ) -> BaseModel:
        def trace_event(trace: WorkflowTrace) -> None:
            if message_id is not None:
                self._record_workflow_trace(message_id, trace)

        executor = WorkflowExecutor(
            _ServiceWorkflowProvider(provider_call),
            trace=trace_event,
            emit_token=emit_token,
        )
        return executor.execute(workflow, submission, commit=commit)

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
        except Exception as exc:  # noqa: BLE001  # The stream boundary must emit a user-safe error.
            logger.error(
                "ws.generate_tokens.failed",
                extra={
                    "session_id": session_id,
                    "message_id": message_id,
                    "error_type": type(exc).__name__,
                },
            )
            yield f"[error] {PUBLIC_WORKFLOW_ERROR}"

    # ------------------------------------------------------------
    # Cancellation
    # ------------------------------------------------------------
    def cancel(self, message_id: str) -> bool:
        """
        Mark a message as cancelled; worker will skip it if not yet started.
        """
        try:
            with self._commit_lock:
                if message_id in self._committed_messages:
                    return False
                self._cancelled.add(message_id)
            with self._events_lock:
                stream = self._active_streams.get(message_id)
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
        Stop worker use, close active streams, and close the Ollama transport.
        """
        with self._shutdown_lock:
            if self._shutdown_complete:
                return
            self._shutdown_complete = True
            self._shutdown_flag.set()
            with self._events_lock:
                streams = tuple(self._active_streams.values())

        logger.info("OllamaInferenceService shutdown requested")
        for stream in streams:
            try:
                stream.close()
            except (OSError, RuntimeError):
                logger.exception("Error closing active stream during shutdown")
        try:
            if self._worker.is_alive():
                self._worker.join(timeout=5.0)
        except Exception:
            logger.exception("Error joining worker thread")
        try:
            self._client.close()
        except (OSError, RuntimeError):
            logger.exception("Error closing Ollama client")
