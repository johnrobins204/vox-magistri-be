import { act, renderHook } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import type { Message, WsEvent } from "../../types";
import {
  sortEntriesByNewest,
  useSessionSocket,
  type SessionSocketLike,
} from "./useSessionSocket";

function createMockSocket() {
  const socket: SessionSocketLike = {
    readyState: 0, // CONNECTING
    onopen: null,
    onmessage: null,
    onerror: null,
    onclose: null,
    send: vi.fn(),
    close: vi.fn(() => {
      socket.readyState = 3; // CLOSED
      socket.onclose?.({});
    }),
  };

  return {
    socket,
    open() {
      socket.readyState = 1; // OPEN
      socket.onopen?.({});
    },
    emitEvent(event: WsEvent) {
      socket.onmessage?.({ data: JSON.stringify(event) });
    },
    emitRaw(data: string) {
      socket.onmessage?.({ data });
    },
  };
}

function makeMessage(overrides: Partial<Message> & { id: string }): Message {
  return {
    id: overrides.id,
    client_message_id: overrides.client_message_id ?? null,
    role: overrides.role ?? "assistant",
    content: overrides.content ?? "",
    status: overrides.status ?? "completed",
    canon: overrides.canon ?? true,
    meta: overrides.meta ?? {},
    created_at: overrides.created_at ?? "2026-12-15T00:00:00.000Z",
    updated_at: overrides.updated_at ?? "2026-12-15T00:00:00.000Z",
  };
}

describe("useSessionSocket", () => {
  it("stays closed when sessionId is null", () => {
    const socketFactory = vi.fn();
    const { result } = renderHook(() =>
      useSessionSocket({
        sessionId: null,
        socketFactory,
      }),
    );

    expect(socketFactory).not.toHaveBeenCalled();
    expect(result.current.connectionState).toBe("closed");
    expect(result.current.entries).toEqual([]);
  });

  it("connects, streams tokens into a pending message, and finalizes on done", () => {
    const mock = createMockSocket();
    const onTurnDone = vi.fn();
    const onOpen = vi.fn();

    const { result } = renderHook(() =>
      useSessionSocket({
        sessionId: "sess-1",
        buildSocketUrl: (id) => `ws://localhost/ws/${id}`,
        socketFactory: () => mock.socket,
        onOpen,
        onTurnDone,
      }),
    );

    expect(result.current.connectionState).toBe("connecting");

    act(() => {
      mock.open();
    });
    expect(result.current.connectionState).toBe("open");
    expect(onOpen).toHaveBeenCalledTimes(1);

    act(() => {
      mock.emitEvent({
        type: "token",
        message_id: "msg-1",
        content: "Hello ",
      } as WsEvent);
      mock.emitEvent({
        type: "token",
        message_id: "msg-1",
        content: "adventurer",
      } as WsEvent);
    });

    const pending = result.current.entries.find(
      (m) => m.id === "pending:msg-1",
    );
    expect(pending?.content).toBe("Hello adventurer");
    expect(pending?.status).toBe("running");

    act(() => {
      mock.emitEvent({
        type: "done",
        message_id: "msg-1",
        reply_id: "reply-1",
      } as WsEvent);
    });

    expect(result.current.entries.some((m) => m.id === "pending:msg-1")).toBe(
      false,
    );
    expect(onTurnDone).toHaveBeenCalledWith({
      message_id: "msg-1",
      reply_id: "reply-1",
    });
  });

  it("sends structured commands only when socket is open", () => {
    const mock = createMockSocket();
    const { result } = renderHook(() =>
      useSessionSocket({
        sessionId: "sess-1",
        buildSocketUrl: (id) => `ws://localhost/ws/${id}`,
        socketFactory: () => mock.socket,
      }),
    );

    expect(result.current.sendStatus()).toBe(false);
    expect(mock.socket.send).not.toHaveBeenCalled();

    act(() => {
      mock.open();
    });

    expect(result.current.sendUserMessage("look around", "cm-1", false)).toBe(
      true,
    );
    expect(result.current.sendRegenerate("msg-9")).toBe(true);
    expect(result.current.sendCancel("msg-9")).toBe(true);
    expect(result.current.sendStatus()).toBe(true);

    expect(mock.socket.send).toHaveBeenCalledTimes(4);
    expect(
      JSON.parse(
        (mock.socket.send as ReturnType<typeof vi.fn>).mock.calls[0][0],
      ),
    ).toEqual({
      action: "user_message",
      text: "look around",
      client_message_id: "cm-1",
      narrative_only: false,
    });
  });

  it("sorts entries chronologically with sortEntriesByNewest", () => {
    const later = makeMessage({
      id: "2",
      created_at: "2026-12-15T12:00:00.000Z",
    });
    const earlier = makeMessage({
      id: "1",
      created_at: "2026-12-15T11:00:00.000Z",
    });

    expect(sortEntriesByNewest([later, earlier]).map((m) => m.id)).toEqual([
      "1",
      "2",
    ]);
  });
});
