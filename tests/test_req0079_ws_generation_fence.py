"""Bounded characterization of stalled WebSocket reply generation."""

import asyncio

from app.api.v1 import ws as ws_api

INNER_TIMEOUT_SECONDS = 0.02
OUTER_FENCE_SECONDS = 0.5


class RecordingSocket:
    def __init__(self) -> None:
        self.events: list[dict] = []

    async def send_json(self, data, mode="text") -> None:
        self.events.append(data)


class StalledSubscription:
    def __init__(self) -> None:
        self.started = asyncio.Event()
        self.release = asyncio.Event()
        self.wait_cancelled = False

    async def wait(self) -> list:
        self.started.set()
        try:
            await self.release.wait()
        except asyncio.CancelledError:
            self.wait_cancelled = True
            raise
        raise AssertionError("the stalled subscription must not emit events")


class StalledInference:
    def __init__(self, subscription: StalledSubscription) -> None:
        self.subscription = subscription
        self.subscribed: list[str] = []
        self.unsubscribed: list[tuple[str, StalledSubscription]] = []

    def queue_position(self, message_id: str | None) -> int:
        return 0

    def subscribe(self, message_id: str) -> StalledSubscription:
        self.subscribed.append(message_id)
        return self.subscription

    def unsubscribe(self, message_id: str, subscription: StalledSubscription) -> None:
        self.unsubscribed.append((message_id, subscription))


class QueuedStore:
    def __init__(self, user: dict) -> None:
        self.user = user

    def get_message(self, session_id: str, message_id: str) -> dict:
        return {**self.user, "status": "queued"}


async def test_stalled_reply_emits_one_terminal_timeout_and_unsubscribes(monkeypatch):
    """T-4.1."""
    user = {"id": "queued-user", "role": "user", "content": "hello"}
    socket = RecordingSocket()
    subscription = StalledSubscription()
    inference = StalledInference(subscription)
    store = QueuedStore(user)
    monkeypatch.setattr(ws_api, "_reply_timeout_seconds", lambda _inference: INNER_TIMEOUT_SECONDS)

    await asyncio.wait_for(
        ws_api._await_reply(socket, store, inference, "session-1", user),
        timeout=OUTER_FENCE_SECONDS,
    )

    assert subscription.started.is_set()
    assert subscription.wait_cancelled
    assert socket.events == [
        {
            "type": "error",
            "message": "Timed out waiting for reply",
            "message_id": "queued-user",
        }
    ]
    assert inference.subscribed == ["queued-user"]
    assert inference.unsubscribed == [("queued-user", subscription)]


async def test_stalled_reply_is_terminated_by_an_independent_hard_fence(monkeypatch):
    """T-4.2: a broken inner await path fails at this outer deadline."""
    user = {"id": "fenced-user", "role": "user", "content": "hello"}
    socket = RecordingSocket()
    subscription = StalledSubscription()
    inference = StalledInference(subscription)
    store = QueuedStore(user)
    monkeypatch.setattr(ws_api, "_reply_timeout_seconds", lambda _inference: INNER_TIMEOUT_SECONDS)

    await asyncio.wait_for(
        ws_api._await_reply(socket, store, inference, "session-1", user),
        timeout=OUTER_FENCE_SECONDS,
    )

    assert OUTER_FENCE_SECONDS > INNER_TIMEOUT_SECONDS
    assert subscription.started.is_set()
    assert len(socket.events) == 1
    assert socket.events[0]["message_id"] == "fenced-user"
