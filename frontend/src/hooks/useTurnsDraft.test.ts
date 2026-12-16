import { act, renderHook } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { useTurnsLogic } from "./index";

describe("useTurnsLogic", () => {
  it("initializes in chat mode and resets cleanly on session change", () => {
    const setDraft = vi.fn();
    const setErrorText = vi.fn();
    const setMessages = vi.fn();
    const enqueueNarration = vi.fn();
    const turnSessionRef = { current: "sess-1" };

    const { result } = renderHook(() =>
      useTurnsLogic({
        sessionId: "sess-1",
        draft: "initial text",
        setDraft,
        setErrorText,
        setMessages,
        byNewest: (msgs) => msgs,
        enqueueNarration,
        turnSessionRef,
      }),
    );

    expect(result.current.composerMode).toBe("chat");

    act(() => {
      result.current.resetForSession("sess-2", "preserved draft");
    });

    expect(setDraft).toHaveBeenCalledWith("preserved draft");
    expect(setErrorText).toHaveBeenCalledWith("");
  });
});
