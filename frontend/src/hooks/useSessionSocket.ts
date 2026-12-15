import { useCallback, useEffect, useRef, useState } from "react";
import type { Message, WsEvent } from "../types";
import { toWebSocketUrl } from "../shared/lib/config";

export type SocketConnectionState = "connecting" | "open" | "closed" | "error";

export interface SessionQueueStatus {
  queuePosition: number | null;
  estimatedWaitSeconds: number | null;
}

export interface SessionSocketLike {
  readyState: number;
  onopen: ((event: unknown) => void) | null;
  onmessage: ((event: { data: string }) => void) | null;
  onerror: ((event: unknown) => void) | null;
  onclose: ((event: unknown) => void) | null;
  send: (data: string) => void;
  close: (code?: number, reason?: string) => void;
}

export interface UseSessionSocketOptions {
  sessionId: string | null;
  buildSocketUrl?: (sessionId: string) => string;
  socketFactory?: (url: string) => SessionSocketLike;
  onTurnDone?: (event: { message_id: string; reply_id: string }) => void;
  onEvent?: (event: WsEvent) => void;
}

export interface UseSessionSocketResult {
  connectionState: SocketConnectionState;
  entries: Message[];
  streamingByMessageId: Record<string, string>;
  queueStatus: SessionQueueStatus;
  socketError: string | null;
  sendJson: (payload: unknown) => boolean;
  upsertOptimisticEntry: (entry: Message) => void;
}

const IDLE_QUEUE: SessionQueueStatus = {
  queuePosition: null,
  estimatedWaitSeconds: null,
};
const WS_CONNECTING_STATE = 0;
const WS_OPEN_STATE = 1;

function defaultBuildSocketUrl(sessionId: string): string {
  return toWebSocketUrl(sessionId);
}

function defaultSocketFactory(url: string): SessionSocketLike {
  return new WebSocket(url) as unknown as SessionSocketLike;
}

function mergeMessageEntry(prev: Message[], incoming: Message): Message[] {
  const index = prev.findIndex(
    (m) =>
      m.id === incoming.id ||
      (incoming.client_message_id !== null &&
        m.client_message_id === incoming.client_message_id),
  );
  if (index === -1) {
    return [...prev, incoming];
  }
  const next = [...prev];
  next[index] = incoming;
  return next;
}

export function useSessionSocket({
  sessionId,
  buildSocketUrl = defaultBuildSocketUrl,
  socketFactory = defaultSocketFactory,
  onTurnDone,
  onEvent,
}: UseSessionSocketOptions): UseSessionSocketResult {
  const [connectionState, setConnectionState] =
    useState<SocketConnectionState>("closed");
  const [entries, setEntries] = useState<Message[]>([]);
  const [streamingByMessageId, setStreamingByMessageId] = useState<
    Record<string, string>
  >({});
  const [queueStatus, setQueueStatus] =
    useState<SessionQueueStatus>(IDLE_QUEUE);
  const [socketError, setSocketError] = useState<string | null>(null);

  const socketRef = useRef<SessionSocketLike | null>(null);
  const callbacksRef = useRef({ onTurnDone, onEvent });
  callbacksRef.current = { onTurnDone, onEvent };

  const upsertOptimisticEntry = useCallback((entry: Message) => {
    setEntries((prev) => mergeMessageEntry(prev, entry));
  }, []);

  const sendJson = useCallback((payload: unknown): boolean => {
    const socket = socketRef.current;
    if (!socket || socket.readyState !== WS_OPEN_STATE) {
      return false;
    }
    socket.send(
      typeof payload === "string" ? payload : JSON.stringify(payload),
    );
    return true;
  }, []);

  useEffect(() => {
    if (!sessionId) {
      setConnectionState("closed");
      setEntries([]);
      setStreamingByMessageId({});
      setQueueStatus(IDLE_QUEUE);
      return;
    }

    let disposed = false;
    setConnectionState("connecting");
    setEntries([]);
    setStreamingByMessageId({});
    setQueueStatus(IDLE_QUEUE);
    setSocketError(null);

    const socket = socketFactory(buildSocketUrl(sessionId));
    socketRef.current = socket;

    socket.onopen = () => {
      if (disposed) return;
      setConnectionState("open");
      setSocketError(null);
    };

    socket.onmessage = (rawEvent) => {
      if (disposed) return;

      let event: WsEvent;
      try {
        event = JSON.parse(rawEvent.data) as WsEvent;
      } catch {
        return;
      }

      callbacksRef.current.onEvent?.(event);

      switch (event.type) {
        case "snapshot":
          setEntries(event.entries);
          setStreamingByMessageId({});
          setQueueStatus(IDLE_QUEUE);
          break;

        case "entry":
          setEntries((prev) => mergeMessageEntry(prev, event.entry));
          if (
            event.entry.status === "completed" ||
            event.entry.status === "error" ||
            event.entry.status === "cancelled"
          ) {
            setStreamingByMessageId((prev) => {
              if (!(event.entry.id in prev)) return prev;
              const next = { ...prev };
              delete next[event.entry.id];
              return next;
            });
          }
          break;

        case "token":
          setStreamingByMessageId((prev) => ({
            ...prev,
            [event.message_id]: (prev[event.message_id] ?? "") + event.content,
          }));
          break;

        case "done":
          setStreamingByMessageId((prev) => {
            const next = { ...prev };
            delete next[event.message_id];
            delete next[event.reply_id];
            return next;
          });
          setQueueStatus(IDLE_QUEUE);
          callbacksRef.current.onTurnDone?.({
            message_id: event.message_id,
            reply_id: event.reply_id,
          });
          break;

        case "status":
          setQueueStatus({
            queuePosition: event.queue_position,
            estimatedWaitSeconds: event.estimated_wait_seconds,
          });
          break;

        case "cancelled":
          setStreamingByMessageId((prev) => {
            if (!(event.message_id in prev)) return prev;
            const next = { ...prev };
            delete next[event.message_id];
            return next;
          });
          setEntries((prev) =>
            prev.map((m) =>
              m.id === event.message_id ? { ...m, status: "cancelled" } : m,
            ),
          );
          setQueueStatus(IDLE_QUEUE);
          break;

        case "error":
          setSocketError(event.message);
          if (event.message_id) {
            setStreamingByMessageId((prev) => {
              if (!(event.message_id! in prev)) return prev;
              const next = { ...prev };
              delete next[event.message_id!];
              return next;
            });
            setEntries((prev) =>
              prev.map((m) =>
                m.id === event.message_id ? { ...m, status: "error" } : m,
              ),
            );
          }
          setQueueStatus(IDLE_QUEUE);
          break;
      }
    };

    socket.onerror = () => {
      if (disposed) return;
      setConnectionState("error");
      setSocketError("Session WebSocket error");
    };

    socket.onclose = () => {
      if (disposed) return;
      setConnectionState("closed");
      if (socketRef.current === socket) {
        socketRef.current = null;
      }
    };

    return () => {
      disposed = true;
      const prevOnOpen = socket.onopen;
      socket.onopen = null;
      socket.onmessage = null;
      socket.onerror = null;
      socket.onclose = null;
      if (socket.readyState === WS_OPEN_STATE) {
        socket.close();
      } else if (socket.readyState === WS_CONNECTING_STATE) {
        socket.onopen = (ev) => {
          prevOnOpen?.(ev);
          socket.close();
        };
      }
      if (socketRef.current === socket) {
        socketRef.current = null;
      }
    };
  }, [sessionId, buildSocketUrl, socketFactory]);

  return {
    connectionState,
    entries,
    streamingByMessageId,
    queueStatus,
    socketError,
    sendJson,
    upsertOptimisticEntry,
  };
}
