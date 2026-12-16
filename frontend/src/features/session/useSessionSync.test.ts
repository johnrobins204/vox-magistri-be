import { act, renderHook, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import * as api from "../../shared/lib/api";
import * as corrections from "../../shared/lib/corrections";
import * as rosterLib from "../../shared/lib/roster";
import type { Message } from "../../types";
import { useSessionSocket } from "./useSessionSocket";
import { useSessionSync } from "./useSessionSync";

const socketState = {
  connectionState: "open" as "connecting" | "open" | "closed" | "error",
  entries: [] as Message[],
  queueStatus: {
    queuePosition: null as number | null,
    estimatedWaitSeconds: null as number | null,
  },
  sendUserMessage: vi.fn(
    (_text: string, _clientMessageId: string, _narrativeOnly: boolean) => true,
  ),
  sendStatus: vi.fn(() => true),
  sendRegenerate: vi.fn(() => true),
  sendCancel: vi.fn(() => true),
  upsertOptimisticEntry: vi.fn(),
  setEntries: vi.fn(),
};

vi.mock("./useSessionSocket", () => ({
  sortEntriesByNewest: (msgs: Message[]) =>
    [...msgs].sort((a, b) => a.created_at.localeCompare(b.created_at)),
  useSessionSocket: vi.fn(() => socketState),
}));

vi.mock("../../shared/lib/api", () => ({
  createSession: vi.fn(),
  getIntelStatus: vi.fn(),
  getWorldEntities: vi.fn(),
  listMessages: vi.fn(),
  updateMessage: vi.fn(),
}));

describe("useSessionSync", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    localStorage.clear();
    socketState.connectionState = "open";
    socketState.queueStatus = {
      queuePosition: null,
      estimatedWaitSeconds: null,
    };
    vi.spyOn(rosterLib, "sendableHero").mockReturnValue(null);
    vi.spyOn(corrections, "isCanon").mockImplementation((msg) => msg.canon);
  });

  function setup(
    overrides: Partial<Parameters<typeof useSessionSync>[0]> = {},
  ) {
    const setDraft = vi.fn();
    const setErrorText = vi.fn();
    const onSessionChanged = vi.fn();
    const bootstrapHeroRef = {
      current: { roster: [], activeCharacterId: null as string | null },
    };

    const hook = renderHook(() =>
      useSessionSync({
        sessionStorageKey: "vox.session_id",
        draft: "hello tavern",
        setDraft,
        setErrorText,
        composerMode: "chat",
        bootstrapHeroRef,
        onSessionChanged,
        ...overrides,
      }),
    );

    return { ...hook, setDraft, setErrorText, onSessionChanged };
  }

  it("bootstraps intel status, restores a valid stored session, and loads history + entities", async () => {
    localStorage.setItem("vox.session_id", "sess-stored");
    vi.mocked(api.getIntelStatus).mockResolvedValue({
      model_loaded: true,
      queue_position: 2,
      estimated_wait_seconds: 15,
    } as never);
    vi.mocked(api.listMessages).mockResolvedValue({
      messages: [
        {
          id: "m-1",
          client_message_id: null,
          role: "assistant",
          content: "Welcome",
          status: "completed",
          canon: true,
          meta: {},
          created_at: "2026-12-15T00:00:01.000Z",
          updated_at: "2026-12-15T00:00:01.000Z",
        },
      ],
    } as never);
    vi.mocked(api.getWorldEntities).mockResolvedValue({
      entities: [{ id: "ent-1", name: "Red Dragon", status: "canon" }],
    } as never);

    const { result, onSessionChanged } = setup();

    await waitFor(() => {
      expect(result.current.sessionId).toBe("sess-stored");
    });

    expect(result.current.modelLoaded).toBe(true);
    expect(result.current.queuePosition).toBe(2);
    expect(result.current.eta).toBe(15);
    expect(onSessionChanged).toHaveBeenCalledWith("sess-stored");

    await waitFor(() => {
      expect(socketState.setEntries).toHaveBeenCalled();
      expect(result.current.entities).toHaveLength(1);
    });
  });

  it("creates a new session when no stored session exists", async () => {
    vi.mocked(api.getIntelStatus).mockResolvedValue({
      model_loaded: true,
      queue_position: null,
      estimated_wait_seconds: null,
    } as never);
    vi.mocked(api.createSession).mockResolvedValue({
      session_id: "sess-fresh",
    } as never);
    vi.mocked(api.listMessages).mockResolvedValue({ messages: [] } as never);
    vi.mocked(api.getWorldEntities).mockResolvedValue({
      entities: [],
    } as never);

    const { result } = setup();

    await waitFor(() => {
      expect(result.current.sessionId).toBe("sess-fresh");
    });

    expect(api.createSession).toHaveBeenCalledWith(null);
    expect(localStorage.getItem("vox.session_id")).toBe("sess-fresh");
  });

  it("submits normal chat in chat mode and clears draft", async () => {
    vi.mocked(api.getIntelStatus).mockResolvedValue({
      model_loaded: true,
      queue_position: null,
      estimated_wait_seconds: null,
    } as never);
    vi.mocked(api.createSession).mockResolvedValue({
      session_id: "sess-1",
    } as never);
    vi.mocked(api.listMessages).mockResolvedValue({ messages: [] } as never);
    vi.mocked(api.getWorldEntities).mockResolvedValue({
      entities: [],
    } as never);

    const { result, setDraft } = setup();

    await waitFor(() => {
      expect(result.current.sessionId).toBe("sess-1");
    });

    act(() => {
      result.current.submitNormalChat();
    });

    expect(socketState.sendUserMessage).toHaveBeenCalledWith(
      "hello tavern",
      expect.any(String),
      false,
    );
    expect(setDraft).toHaveBeenCalledWith("");
    expect(result.current.isSending).toBe(true);
  });

  it("toggles canon and updates entries via updateMessage", async () => {
    vi.mocked(api.getIntelStatus).mockResolvedValue({
      model_loaded: true,
      queue_position: null,
      estimated_wait_seconds: null,
    } as never);
    vi.mocked(api.createSession).mockResolvedValue({
      session_id: "sess-1",
    } as never);
    vi.mocked(api.listMessages).mockResolvedValue({ messages: [] } as never);
    vi.mocked(api.getWorldEntities).mockResolvedValue({
      entities: [],
    } as never);

    const msg: Message = {
      id: "msg-1",
      client_message_id: null,
      role: "assistant",
      content: "A mysterious note",
      status: "completed",
      canon: true,
      meta: {},
      created_at: "2026-12-15T00:00:00.000Z",
      updated_at: "2026-12-15T00:00:00.000Z",
    };

    const updated = { ...msg, canon: false };
    vi.mocked(api.updateMessage).mockResolvedValue(updated);

    const { result } = setup();

    await waitFor(() => {
      expect(result.current.sessionId).toBe("sess-1");
    });

    await act(async () => {
      await result.current.toggleCanon(msg);
    });

    expect(api.updateMessage).toHaveBeenCalledWith("sess-1", "msg-1", {
      canon: false,
    });
    expect(socketState.upsertOptimisticEntry).toHaveBeenCalledWith(updated);
  });

  it("correlates narration terminal events by the persisted server id", async () => {
    vi.mocked(api.getIntelStatus).mockResolvedValue({
      model_loaded: true,
      queue_position: null,
      estimated_wait_seconds: null,
    } as never);
    vi.mocked(api.createSession).mockResolvedValue({
      session_id: "sess-1",
    } as never);
    vi.mocked(api.listMessages).mockResolvedValue({ messages: [] } as never);
    vi.mocked(api.getWorldEntities).mockResolvedValue({
      entities: [],
    } as never);

    const { result } = setup();
    await waitFor(() => {
      expect(result.current.sessionId).toBe("sess-1");
    });

    act(() => {
      result.current.enqueueNarration("turn:1");
    });
    const clientId = socketState.sendUserMessage.mock.calls.at(-1)?.[1];
    const options = vi.mocked(useSessionSocket).mock.calls.at(-1)?.[0];
    expect(clientId).toEqual(expect.any(String));
    expect(options).toBeDefined();

    act(() => {
      options?.onEvent?.({
        type: "entry",
        entry: {
          id: "server-user-1",
          client_message_id: clientId,
          role: "user",
          content: "/narrate last-turn",
          status: "queued",
          canon: true,
          meta: {},
          created_at: "2026-12-15T00:00:00.000Z",
          updated_at: "2026-12-15T00:00:00.000Z",
        },
      });
      options?.onTurnDone?.({
        message_id: "server-user-1",
        reply_id: "server-reply-1",
      });
    });

    expect(result.current.narrationUnavailable).toBe(false);

    act(() => {
      options?.onClose?.();
    });

    expect(result.current.narrationUnavailable).toBe(false);
  });
});
