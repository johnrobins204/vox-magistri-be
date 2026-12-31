// @vitest-environment jsdom
import { act, renderHook, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import {
  getTurnInterviewHistory,
  submitTurnInterview,
  type TurnDraft,
} from "../../shared/lib/api";

import { useTurnInterview } from "./useTurnInterview";

vi.mock("../../shared/lib/api", () => ({
  getTurnInterviewHistory: vi.fn(),
  submitTurnInterview: vi.fn(),
}));

function draft(
  draftId = "draft-1",
  revision = 1,
): TurnDraft {
  return {
    draft_id: draftId,
    session_id: "session-1",
    revision,
    lifecycle: "active",
    prompt: "I consider my options.",
    plan: {
      actor_id: "player",
      ruleset: "5.5e",
      steps: [],
    },
    validation: {
      valid: true,
      errors: [],
      guidance: [],
    },
  };
}

function deferred<T>() {
  let resolve!: (value: T) => void;
  let reject!: (reason: Error) => void;

  const promise = new Promise<T>((res, rej) => {
    resolve = res;
    reject = rej;
  });

  return { promise, resolve, reject };
}

const emptyHistory = (
  draftId = "draft-1",
  revision = 1,
) => ({
  draft_id: draftId,
  revision,
  messages: [],
});

describe("useTurnInterview", () => {
  beforeEach(() => {
    vi.resetAllMocks();

    vi.stubGlobal("crypto", {
      randomUUID: vi.fn(() => "request-123"),
    });

    vi.mocked(getTurnInterviewHistory).mockResolvedValue(
      emptyHistory(),
    );

    vi.mocked(submitTurnInterview).mockResolvedValue({
      draft_id: "draft-1",
      revision: 1,
      message_id: "question-1",
      reply_id: "reply-1",
      reply: "You may attempt that.",
      authoritative: false,
    });
  });

  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it("does not load history without an active draft", async () => {
    const { result } = renderHook(() =>
      useTurnInterview({
        sessionId: "session-1",
        draft: null,
      }),
    );

    expect(result.current.active).toBe(false);
    expect(result.current.messages).toEqual([]);
    expect(getTurnInterviewHistory).not.toHaveBeenCalled();
  });

  it("restores persisted conversation for the active revision", async () => {
    vi.mocked(getTurnInterviewHistory).mockResolvedValueOnce({
      draft_id: "draft-1",
      revision: 1,
      messages: [
        { role: "user", content: "Can I move?" },
        { role: "assistant", content: "Yes, within your speed." },
      ],
    });

    const { result } = renderHook(() =>
      useTurnInterview({
        sessionId: "session-1",
        draft: draft(),
      }),
    );

    await waitFor(() => {
      expect(result.current.messages).toHaveLength(2);
    });

    expect(getTurnInterviewHistory).toHaveBeenCalledWith(
      "session-1",
      "draft-1",
      1,
    );

    expect(result.current.messages[1].content).toBe(
      "Yes, within your speed.",
    );
  });

  it("submits once and reloads server-owned history", async () => {
    vi.mocked(getTurnInterviewHistory)
      .mockResolvedValueOnce(emptyHistory())
      .mockResolvedValueOnce({
        draft_id: "draft-1",
        revision: 1,
        messages: [
          { role: "user", content: "Can I move?" },
          { role: "assistant", content: "You may attempt that." },
        ],
      });

    const { result } = renderHook(() =>
      useTurnInterview({
        sessionId: "session-1",
        draft: draft(),
      }),
    );

    await waitFor(() => {
      expect(result.current.loadingHistory).toBe(false);
    });

    act(() => {
      result.current.changeQuestion("Can I move?");
    });

    await act(async () => {
      await result.current.ask();
    });

    expect(submitTurnInterview).toHaveBeenCalledTimes(1);

    expect(submitTurnInterview).toHaveBeenCalledWith(
      "session-1",
      {
        draft_id: "draft-1",
        revision: 1,
        request_id: "request-123",
        message: "Can I move?",
      },
    );

    expect(result.current.messages).toHaveLength(2);
    expect(result.current.question).toBe("");
    expect(result.current.error).toBe("");
  });

  it("prevents duplicate submissions while inference is running", async () => {
    const pending = deferred<Awaited<
      ReturnType<typeof submitTurnInterview>
    >>();

    vi.mocked(submitTurnInterview).mockReturnValueOnce(
      pending.promise,
    );

    const { result } = renderHook(() =>
      useTurnInterview({
        sessionId: "session-1",
        draft: draft(),
      }),
    );

    await waitFor(() => {
      expect(result.current.loadingHistory).toBe(false);
    });

    act(() => {
      result.current.changeQuestion("Can I attack?");
    });

    let first!: Promise<void>;

    act(() => {
      first = result.current.ask();
    });

    expect(result.current.submitting).toBe(true);

    await act(async () => {
      await result.current.ask();
    });

    expect(submitTurnInterview).toHaveBeenCalledTimes(1);

    await act(async () => {
      pending.resolve({
        draft_id: "draft-1",
        revision: 1,
        message_id: "question-1",
        reply_id: "reply-1",
        reply: "You may attempt that.",
        authoritative: false,
      });

      await first;
    });

    expect(result.current.submitting).toBe(false);
  });

  it("preserves the question and request ID after an ambiguous failure", async () => {
    vi.mocked(submitTurnInterview)
      .mockRejectedValueOnce(new Error("Network unavailable"))
      .mockResolvedValueOnce({
        draft_id: "draft-1",
        revision: 1,
        message_id: "question-1",
        reply_id: "reply-1",
        reply: "You may attempt that.",
        authoritative: false,
      });

    const { result } = renderHook(() =>
      useTurnInterview({
        sessionId: "session-1",
        draft: draft(),
      }),
    );

    await waitFor(() => {
      expect(result.current.loadingHistory).toBe(false);
    });

    act(() => {
      result.current.changeQuestion("Can I move?");
    });

    await act(async () => {
      await result.current.ask();
    });

    expect(result.current.question).toBe("Can I move?");
    expect(result.current.error).toBe("Network unavailable");

    await act(async () => {
      await result.current.ask();
    });

    const calls = vi.mocked(submitTurnInterview).mock.calls;

    expect(calls).toHaveLength(2);
    expect(calls[0][1].request_id).toBe(
      calls[1][1].request_id,
    );
  });

  it("ignores stale history after a revision change", async () => {
    const oldHistory = deferred<
      Awaited<ReturnType<typeof getTurnInterviewHistory>>
    >();

    vi.mocked(getTurnInterviewHistory)
      .mockReturnValueOnce(oldHistory.promise)
      .mockResolvedValueOnce({
        draft_id: "draft-1",
        revision: 2,
        messages: [
          { role: "assistant", content: "Revision two." },
        ],
      });

    const { result, rerender } = renderHook(
      ({ revision }) =>
        useTurnInterview({
          sessionId: "session-1",
          draft: draft("draft-1", revision),
        }),
      {
        initialProps: { revision: 1 },
      },
    );

    rerender({ revision: 2 });

    await waitFor(() => {
      expect(result.current.messages[0]?.content).toBe(
        "Revision two.",
      );
    });

    await act(async () => {
      oldHistory.resolve({
        draft_id: "draft-1",
        revision: 1,
        messages: [
          { role: "assistant", content: "Stale revision." },
        ],
      });
    });

    expect(result.current.messages[0].content).toBe(
      "Revision two.",
    );
  });

  it("does not show previous-session history after switching sessions", async () => {
    const oldHistory = deferred<
      Awaited<ReturnType<typeof getTurnInterviewHistory>>
    >();

    vi.mocked(getTurnInterviewHistory)
      .mockReturnValueOnce(oldHistory.promise)
      .mockResolvedValueOnce({
        draft_id: "draft-2",
        revision: 1,
        messages: [
          { role: "assistant", content: "New session." },
        ],
      });

    const { result, rerender } = renderHook(
      ({ sessionId, draftId }) =>
        useTurnInterview({
          sessionId,
          draft: draft(draftId),
        }),
      {
        initialProps: {
          sessionId: "session-1",
          draftId: "draft-1",
        },
      },
    );

    rerender({
      sessionId: "session-2",
      draftId: "draft-2",
    });

    await waitFor(() => {
      expect(result.current.messages[0]?.content).toBe(
        "New session.",
      );
    });

    await act(async () => {
      oldHistory.resolve({
        draft_id: "draft-1",
        revision: 1,
        messages: [
          { role: "assistant", content: "Old session." },
        ],
      });
    });

    expect(result.current.messages[0].content).toBe(
      "New session.",
    );
  });

  it("uses a new request ID after a known persistence failure", async () => {
    const ids = ["request-first", "request-retry"];

    vi.stubGlobal("crypto", {
      randomUUID: vi.fn(() => ids.shift() ?? "unexpected-request"),
    });

    vi.mocked(submitTurnInterview)
      .mockRejectedValueOnce(
        new Error("interview_failed_use_new_request_id"),
      )
      .mockResolvedValueOnce({
        draft_id: "draft-1",
        revision: 1,
        message_id: "question-2",
        reply_id: "reply-2",
        reply: "You can attempt that.",
        authoritative: false,
      });

    const { result } = renderHook(() =>
      useTurnInterview({
        sessionId: "session-1",
        draft: draft(),
      }),
    );

    await waitFor(() => {
      expect(result.current.loadingHistory).toBe(false);
    });

    act(() => {
      result.current.changeQuestion("Can I attack?");
    });

    await act(async () => {
      await result.current.ask();
    });

    expect(result.current.question).toBe("Can I attack?");
    expect(result.current.error).toContain(
      "interview_failed_use_new_request_id",
    );

    await act(async () => {
      await result.current.ask();
    });

    const calls = vi.mocked(submitTurnInterview).mock.calls;

    expect(calls).toHaveLength(2);
    expect(calls[0][1].request_id).toBe("request-first");
    expect(calls[1][1].request_id).toBe("request-retry");
  });


  it("keeps a newer submission active when an older revision completes", async () => {
    const first = deferred<Awaited<ReturnType<typeof submitTurnInterview>>>();
    const second = deferred<Awaited<ReturnType<typeof submitTurnInterview>>>();

    vi.mocked(submitTurnInterview)
      .mockReturnValueOnce(first.promise)
      .mockReturnValueOnce(second.promise);

    vi.mocked(getTurnInterviewHistory).mockImplementation(
      async (_sessionId, draftId, revision) =>
        emptyHistory(draftId, revision),
    );

    const { result, rerender } = renderHook(
      ({ revision }) =>
        useTurnInterview({
          sessionId: "session-1",
          draft: draft("draft-1", revision),
        }),
      { initialProps: { revision: 1 } },
    );

    await waitFor(() => {
      expect(result.current.loadingHistory).toBe(false);
    });

    act(() => {
      result.current.changeQuestion("First question");
    });

    let firstRequest!: Promise<void>;

    act(() => {
      firstRequest = result.current.ask();
    });

    expect(result.current.submitting).toBe(true);

    rerender({ revision: 2 });

    await waitFor(() => {
      expect(result.current.loadingHistory).toBe(false);
    });

    act(() => {
      result.current.changeQuestion("Second question");
    });

    let secondRequest!: Promise<void>;

    act(() => {
      secondRequest = result.current.ask();
    });

    expect(submitTurnInterview).toHaveBeenCalledTimes(2);
    expect(vi.mocked(submitTurnInterview).mock.calls[1][1].revision).toBe(2);
    expect(result.current.submitting).toBe(true);

    await act(async () => {
      first.resolve({
        draft_id: "draft-1",
        revision: 1,
        message_id: "old-question",
        reply_id: "old-reply",
        reply: "Old reply",
        authoritative: false,
      });
      await firstRequest;
    });

    // Completing revision 1 must not unlock revision 2.
    expect(result.current.submitting).toBe(true);

    await act(async () => {
      await result.current.ask();
    });

    expect(submitTurnInterview).toHaveBeenCalledTimes(2);

    await act(async () => {
      second.resolve({
        draft_id: "draft-1",
        revision: 2,
        message_id: "new-question",
        reply_id: "new-reply",
        reply: "New reply",
        authoritative: false,
      });
      await secondRequest;
    });

    expect(result.current.submitting).toBe(false);
    expect(result.current.question).toBe("");
    expect(result.current.error).toBe("");
  });

});
