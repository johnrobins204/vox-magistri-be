import { act, renderHook } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import * as api from "../../shared/lib/api";
import * as rosterLib from "../../shared/lib/roster";
import type { Character } from "../../shared/lib/character";
import { useCampaignRoster } from "../../hooks/useCampaignRoster";

vi.mock("../shared/lib/api", () => ({
  createSession: vi.fn(),
  generateCampaignPrompt: vi.fn(),
  listMessages: vi.fn(),
  openSession: vi.fn(),
}));

const heroA = {
  id: "char-a",
  identity: { name: "Aldric" },
  hit_points: { current: 20, max: 20 },
  conditions: [],
} as unknown as Character;

const heroB = {
  id: "char-b",
  identity: { name: "Lyra" },
  hit_points: { current: 18, max: 18 },
  conditions: [],
} as unknown as Character;

describe("useCampaignRoster", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
    localStorage.clear();
    vi.spyOn(rosterLib, "loadRoster").mockReturnValue([heroA, heroB]);
    vi.spyOn(rosterLib, "loadActiveId").mockReturnValue("char-a");
    vi.spyOn(rosterLib, "resolveActive").mockImplementation(
      (roster, activeId) => roster.find((c) => c.id === activeId) ?? roster[0],
    );
    vi.spyOn(rosterLib, "sendableHero").mockImplementation(
      (roster, activeId) => roster.find((c) => c.id === activeId) ?? null,
    );
    vi.spyOn(rosterLib, "saveRoster").mockImplementation(() => {});
    vi.spyOn(rosterLib, "saveActiveId").mockImplementation(() => {});
    vi.spyOn(rosterLib, "upsertCharacter").mockImplementation(
      (roster, next) => {
        const idx = roster.findIndex((c) => c.id === next.id);
        if (idx === -1) return [...roster, next];
        const copy = [...roster];
        copy[idx] = next;
        return copy;
      },
    );
    vi.spyOn(rosterLib, "removeCharacter").mockImplementation((roster, id) =>
      roster.filter((c) => c.id !== id),
    );
  });

  function setupHook() {
    const setSessionId = vi.fn();
    const setEntries = vi.fn();
    const consumedCampaignDraftRef = { current: null as string | null };

    const hook = renderHook(() =>
      useCampaignRoster({
        sessionStorageKey: "vox.session_id",
        draft: "scout ahead",
        setSessionId,
        setEntries,
        sortEntriesByNewest: (msgs) => msgs,
        consumedCampaignDraftRef,
      }),
    );

    return { ...hook, setSessionId, setEntries };
  }

  it("opens new campaign modal when switching to another hero after confirmation", () => {
    vi.spyOn(window, "confirm").mockReturnValue(true);
    const { result } = setupHook();

    act(() => {
      result.current.handleSelectCharacter("char-b");
    });

    expect(window.confirm).toHaveBeenCalledWith("Start a new tale with Lyra?");
    expect(result.current.newCampaignOpen).toBe(true);
    expect(result.current.pendingHero?.id).toBe("char-b");
  });

  it("does not switch session when confirmation is declined", () => {
    vi.spyOn(window, "confirm").mockReturnValue(false);
    const { result } = setupHook();

    act(() => {
      result.current.handleSelectCharacter("char-b");
    });

    expect(result.current.newCampaignOpen).toBe(false);
  });

  it("creates, opens, and switches to a new campaign session", async () => {
    vi.mocked(api.createSession).mockResolvedValue({
      session_id: "sess-new",
    } as never);
    vi.mocked(api.openSession).mockResolvedValue(undefined as never);
    vi.mocked(api.listMessages).mockResolvedValue({ messages: [] } as never);

    const { result, setSessionId, setEntries } = setupHook();

    act(() => {
      result.current.startNewSession(heroB);
    });

    await act(async () => {
      await result.current.handleStartCampaign({
        title: "Shattered Spire",
      } as never);
    });

    expect(api.createSession).toHaveBeenCalledWith(heroB, {
      title: "Shattered Spire",
    });
    expect(api.openSession).toHaveBeenCalledWith("sess-new");
    expect(localStorage.getItem("vox.session_id")).toBe("sess-new");
    expect(setEntries).toHaveBeenCalledWith([]);
    expect(setSessionId).toHaveBeenCalledWith("sess-new");
    expect(result.current.newCampaignOpen).toBe(false);
    expect(result.current.takePreservedDraft()).toBe("scout ahead");
  });
});
