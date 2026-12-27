import { act, renderHook, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import * as api from "../../shared/lib/api";
import type { WsEvent } from "../../types";
import { useSessionSync } from "./useSessionSync";

const mock = vi.hoisted(() => ({
  emit: (_event: unknown) => {},
  socket: {
    connectionState: "open",
    queueStatus: { queuePosition: null, estimatedWaitSeconds: null },
    setEntries: () => {},
    sendUserMessage: () => true,
  },
}));

vi.mock("../../shared/lib/api", async (original) => ({
  ...(await original<typeof import("../../shared/lib/api")>()),
  createSession: vi.fn(),
  getIntelStatus: vi.fn(),
  getWorldEntities: vi.fn(),
  listMessages: vi.fn(),
}));

vi.mock("./useSessionSocket", async (original) => ({
  ...(await original<typeof import("./useSessionSocket")>()),
  useSessionSocket: (options: { onEvent: (event: unknown) => void }) => {
    mock.emit = options.onEvent;
    return mock.socket;
  },
}));

const params = {
  sessionStorageKey: "key",
  draft: "",
  setDraft: vi.fn(),
  setErrorText: vi.fn(),
  composerMode: "chat" as const,
  bootstrapHeroRef: { current: { roster: [], activeCharacterId: null } },
};

describe("useSessionSync bootstrap and narration failures", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    localStorage.clear();
    vi.mocked(api.getIntelStatus).mockResolvedValue({ model_loaded: true } as never);
    vi.mocked(api.getWorldEntities).mockResolvedValue({ entities: [] } as never);
    vi.mocked(api.listMessages).mockResolvedValue({ messages: [] } as never);
    vi.mocked(api.createSession).mockResolvedValue({ session_id: "new-1" } as never);
  });

  it("replaces a stale stored session", async () => {
    localStorage.setItem("key", "stale");
    vi.mocked(api.listMessages).mockRejectedValueOnce(new Error("gone"));
    const { result } = renderHook(() => useSessionSync(params));
    await waitFor(() => expect(result.current.sessionId).toBe("new-1"));
    expect(localStorage.getItem("key")).toBe("new-1");
  });

  it("reports a bootstrap failure", async () => {
    vi.mocked(api.createSession).mockRejectedValue(new Error("offline"));
    renderHook(() => useSessionSync(params));
    await waitFor(() => expect(params.setErrorText).toHaveBeenCalledWith("offline"));
  });

  it("ignores unrelated errors but not uncorrelated ones", async () => {
    const { result } = renderHook(() => useSessionSync(params));
    await waitFor(() => expect(result.current.sessionId).toBe("new-1"));
    act(() => result.current.enqueueNarration("turn-1"));
    act(() => mock.emit({ type: "error", message: "x", message_id: "other" } as WsEvent));
    expect(result.current.narrationUnavailable).toBe(false);
    act(() => mock.emit({ type: "error", message: "x" } as WsEvent));
    expect(result.current.narrationUnavailable).toBe(true);
  });
});
