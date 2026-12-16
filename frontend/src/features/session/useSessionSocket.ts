import { useCallback, useEffect, useRef, useState } from "react";
import type { Message, WsEvent } from "../../types";
import { openSessionSocket } from "../../shared/lib/ws";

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
  onTurnDone?: (event: { message_id: string; reply_id?: string }) => void;
  onEvent?: (event: WsEvent) => void;
  onOpen?: () => void;
  onClose?: () => void;
  onError?: (message: string) => void;
}

export interface UseSessionSocketResult {
  connectionState: SocketConnectionState;
  entries: Message[];
  streamingByMessageId: Record<string, string>;
  queueStatus: SessionQueueStatus;
  socketError: string | null;
  sendJson: (payload: unknown) => boolean;
  sendUserMessage: (
    text: string,
    clientMessageId: string,
    narrativeOnly: boolean,
  ) => boolean;
  sendStatus: () => boolean;
  sendRegenerate: (messageId: string) => boolean;
  sendCancel: (messageId: string) => boolean;
  upsertOptimisticEntry: (entry: Message) => void;
  setEntries: React.Dispatch<React.SetStateAction<Message[]>>;
}

const IDLE_QUEUE: SessionQueueStatus = {
  queuePosition: null,
  estimatedWaitSeconds: null,
};
const WS_CONNECTING_STATE = 0;
const WS_OPEN_STATE = 1;

function defaultBuildSocketUrl(sessionId: string): string {
  return sessionId;
}

function defaultSocketFactory(sessionId: string): SessionSocketLike {
  const like: SessionSocketLike = {
    readyState: WS_CONNECTING_STATE,
    onopen: null,
    onmessage: null,
    onerror: null,
    onclose: null,
    send: (raw: string) => {
      const msg = JSON.parse(raw) as Record<string, unknown>;
      if (msg.action === "user_message") {
        underlying.sendUserMessage(
          String(msg.text ?? ""),
          String(msg.client_message_id ?? ""),
          Boolean(msg.narrative_only),
        );
      } else if (msg.action === "status") {
        underlying.sendStatus();
      } else if (msg.action === "regenerate") {
        underlying.sendRegenerate(String(msg.message_id ?? ""));
      } else if (msg.action === "cancel") {
        underlying.sendCancel(String(msg.message_id ?? ""));
      }
    },
    close: () => underlying.close(),
  };
  const underlying = openSessionSocket(sessionId, {
    onOpen: () => {
      like.readyState = WS_OPEN_STATE;
      like.onopen?.({});
    },
    onEvent: (event) => {
      like.onmessage?.({ data: JSON.stringify(event) });
    },
    onError: (err) => {
      like.onerror?.(err);
    },
    onClose: () => {
      like.readyState = 3;
      like.onclose?.({});
    },
  });
  return like;
}

export function sortEntriesByNewest(messages: Message[]): Message[] {
  return [...messages].sort((a, b) => a.created_at.localeCompare(b.created_at));
}

function mergeMessageEntry(prev: Message[], incoming: Message): Message[] {
  const index = prev.findIndex(
    (m) =>
      m.id === incoming.id ||
      (incoming.client_message_id !== null &&
        m.client_message_id === incoming.client_message_id),
  );
  if (index === -1) {
    return sortEntriesByNewest([...prev, incoming]);
  }
  const next = [...prev];
  next[index] = incoming;
  return sortEntriesByNewest(next);
}

function removePendingReply(prev: Message[], messageId: string): Message[] {
  const pendingId = `pending:${messageId}`;
  const filtered = prev.filter((entry) => entry.id !== pendingId);
  return filtered.length === prev.length ? prev : sortEntriesByNewest(filtered);
}

export function useSessionSocket({
  sessionId,
  buildSocketUrl = defaultBuildSocketUrl,
  socketFactory = defaultSocketFactory,
  onTurnDone,
  onEvent,
  onOpen,
  onClose,
  onError,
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
  const callbacksRef = useRef({
    buildSocketUrl,
    socketFactory,
    onTurnDone,
    onEvent,
    onOpen,
    onClose,
    onError,
  });
  callbacksRef.current = {
    buildSocketUrl,
    socketFactory,
    onTurnDone,
    onEvent,
    onOpen,
    onClose,
    onError,
  };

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

  const sendUserMessage = useCallback(
    (text: string, clientMessageId: string, narrativeOnly: boolean): boolean =>
      sendJson({
        action: "user_message",
        text,
        client_message_id: clientMessageId,
        narrative_only: narrativeOnly,
      }),
    [sendJson],
  );

  const sendStatus = useCallback(
    (): boolean => sendJson({ action: "status" }),
    [sendJson],
  );

  const sendRegenerate = useCallback(
    (messageId: string): boolean =>
      sendJson({
        action: "regenerate",
        message_id: messageId,
      }),
    [sendJson],
  );

  const sendCancel = useCallback(
    (messageId: string): boolean =>
      sendJson({
        action: "cancel",
        message_id: messageId,
      }),
    [sendJson],
  );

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

    const socket = callbacksRef.current.socketFactory(callbacksRef.current.buildSocketUrl(sessionId));
    socketRef.current = socket;

    socket.onopen = () => {
      if (disposed) return;
      setConnectionState("open");
      setSocketError(null);
      callbacksRef.current.onOpen?.();
    };

    socket.onmessage = (rawEvent) => {
      if (disposed) return;

      let event: WsEvent;
      try {
        event = JSON.parse(rawEvent.data) as WsEvent;
      } catch {
        setSocketError("Invalid event payload from server");
        callbacksRef.current.onError?.("Invalid event payload from server");
        return;
      }

      callbacksRef.current.onEvent?.(event);

      switch (event.type) {
        case "snapshot":
          setEntries(sortEntriesByNewest(event.entries));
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

        case "token": {
          const nextContent =
            (streamingByMessageId[event.message_id] ?? "") + event.content;
          setStreamingByMessageId((prev) => ({
            ...prev,
            [event.message_id]: (prev[event.message_id] ?? "") + event.content,
          }));
          setEntries((prev) => {
            const pendingId = `pending:${event.message_id}`;
            const existingPending = prev.find(
              (entry) => entry.id === pendingId,
            );
            const accumulated = existingPending
              ? existingPending.content + event.content
              : nextContent;
            const now = new Date().toISOString();
            const nextMessage: Message = existingPending
              ? { ...existingPending, content: accumulated, updated_at: now }
              : {
                  id: pendingId,
                  client_message_id: null,
                  role: "assistant",
                  content: accumulated,
                  status: "running",
                  canon: true,
                  meta: { reply_to: event.message_id },
                  created_at: now,
                  updated_at: now,
                };
            return mergeMessageEntry(prev, nextMessage);
          });
          break;
        }

        case "done":
          setStreamingByMessageId((prev) => {
            const next = { ...prev };
            delete next[event.message_id];
            if (event.reply_id) delete next[event.reply_id];
            return next;
          });
          setEntries((prev) =>
            sortEntriesByNewest(
              removePendingReply(prev, event.message_id).map((m) =>
                m.id === event.message_id ? { ...m, status: "completed" } : m,
              ),
            ),
          );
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
            sortEntriesByNewest(
              removePendingReply(prev, event.message_id).map((m) =>
                m.id === event.message_id ? { ...m, status: "cancelled" } : m,
              ),
            ),
          );
          setQueueStatus(IDLE_QUEUE);
          break;

        case "error":
          setSocketError(event.message);
          callbacksRef.current.onError?.(event.message);
          if (event.message_id) {
            setStreamingByMessageId((prev) => {
              if (!(event.message_id! in prev)) return prev;
              const next = { ...prev };
              delete next[event.message_id!];
              return next;
            });
            setEntries((prev) =>
              sortEntriesByNewest(
                removePendingReply(prev, event.message_id!).map((m) =>
                  m.id === event.message_id ? { ...m, status: "error" } : m,
                ),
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
      setSocketError("WebSocket error");
      callbacksRef.current.onError?.("WebSocket error");
    };

    socket.onclose = () => {
      if (disposed) return;
      setConnectionState("closed");
      if (socketRef.current === socket) {
        socketRef.current = null;
      }
      callbacksRef.current.onClose?.();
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
  }, [sessionId]);

  return {
    connectionState,
    entries,
    streamingByMessageId,
    queueStatus,
    socketError,
    sendJson,
    sendUserMessage,
    sendStatus,
    sendRegenerate,
    sendCancel,
    upsertOptimisticEntry,
    setEntries,
  };
}
