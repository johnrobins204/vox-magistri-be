import { useCallback, useEffect, useRef, useState } from "react";
import {
  getTurnInterviewHistory,
  submitTurnInterview,
  type TurnDraft,
  type TurnInterviewMessage,
} from "../../shared/lib/api";

interface UseTurnInterviewParams {
  sessionId: string;
  draft: TurnDraft | null;
}

interface PendingQuestion {
  requestId: string;
  message: string;
  identity: string;
}

function errorMessage(error: unknown): string {
  return error instanceof Error
    ? error.message
    : "Turn interview unavailable";
}

export function useTurnInterview({
  sessionId,
  draft,
}: UseTurnInterviewParams) {
  const draftId = draft?.lifecycle === "active"
    ? draft.draft_id
    : null;

  const revision = draftId ? draft?.revision ?? 0 : 0;

  const identity = draftId
    ? `${sessionId}:${draftId}:${revision}`
    : "";

  const [messages, setMessages] = useState<TurnInterviewMessage[]>([]);
  const [question, setQuestion] = useState("");
  const [loadingHistory, setLoadingHistory] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  const pendingRef = useRef<PendingQuestion | null>(null);
  const submittingRef = useRef(false);
  const identityRef = useRef(identity);

  // Update immediately during render so late asynchronous responses
  // cannot be applied to a different draft revision.
  identityRef.current = identity;

  useEffect(() => {
    let cancelled = false;

    setMessages([]);
    setError("");
    setLoadingHistory(false);
    setSubmitting(false);

    pendingRef.current = null;
    submittingRef.current = false;

    if (!draftId || !sessionId) {
      return () => {
        cancelled = true;
      };
    }

    setLoadingHistory(true);

    void getTurnInterviewHistory(sessionId, draftId, revision)
      .then((history) => {
        if (cancelled || identityRef.current !== identity) return;

        setMessages(history.messages);
      })
      .catch((cause: unknown) => {
        if (cancelled || identityRef.current !== identity) return;

        setError(errorMessage(cause));
      })
      .finally(() => {
        if (cancelled || identityRef.current !== identity) return;

        setLoadingHistory(false);
      });

    return () => {
      cancelled = true;
    };
  }, [sessionId, draftId, revision, identity]);

  const ask = useCallback(async () => {
    const text = question.trim();

    if (
      !sessionId ||
      !draftId ||
      !text ||
      submittingRef.current ||
      loadingHistory
    ) {
      return;
    }

    const currentIdentity = identity;

    const existing = pendingRef.current;

    const requestId =
      existing?.identity === currentIdentity &&
      existing.message === text
        ? existing.requestId
        : crypto.randomUUID();

    pendingRef.current = {
      requestId,
      message: text,
      identity: currentIdentity,
    };

    submittingRef.current = true;
    setSubmitting(true);
    setError("");

    try {
      await submitTurnInterview(sessionId, {
        draft_id: draftId,
        revision,
        request_id: requestId,
        message: text,
      });

      if (identityRef.current !== currentIdentity) return;

      // Reload the persisted conversation rather than constructing
      // a second client-owned copy of the assistant reply.
      const history = await getTurnInterviewHistory(
        sessionId,
        draftId,
        revision,
      );

      if (identityRef.current !== currentIdentity) return;

      setMessages(history.messages);
      setQuestion("");
      pendingRef.current = null;
    } catch (cause) {
      if (identityRef.current !== currentIdentity) return;

      const message = errorMessage(cause);
      setError(message);

      // A known failed request identity cannot be reused.
      // Other failures retain the ID for safe completed replay.
      if (message.includes("interview_failed_use_new_request_id")) {
        pendingRef.current = null;
      }
    } finally {
      if (identityRef.current === currentIdentity) {
        submittingRef.current = false;
        setSubmitting(false);
      }
    }
  }, [
    sessionId,
    draftId,
    revision,
    identity,
    question,
    loadingHistory,
  ]);

  const changeQuestion = useCallback((value: string) => {
    setQuestion(value);
    setError("");

    if (pendingRef.current?.message !== value.trim()) {
      pendingRef.current = null;
    }
  }, []);

  return {
    messages,
    question,
    loadingHistory,
    submitting,
    error,
    active: Boolean(draftId),
    ask,
    changeQuestion,
  };
}
