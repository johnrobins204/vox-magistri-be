import { act, renderHook } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import * as manualPinLib from "../lib/manualWorldPin";
import type { WorldEntity } from "../../types";
import { useWorkspaceShell } from "./useWorkspaceShell";

vi.mock("../lib/manualWorldPin", () => ({
  submitManualWorldPin: vi.fn(),
}));

describe("useWorkspaceShell", () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  function setup(initialEntities: WorldEntity[] = []) {
    let entities = initialEntities;
    const setEntities = vi.fn((updater) => {
      entities = typeof updater === "function" ? updater(entities) : updater;
      return entities;
    });
    const onNewTale = vi.fn();

    const hook = renderHook(() =>
      useWorkspaceShell({
        sessionId: "sess-1",
        entities,
        setEntities,
        onNewTale,
      }),
    );

    return { ...hook, setEntities, onNewTale, getEntities: () => entities };
  }

  it("opens modals and dispatches new-tale from handleMenuAction", () => {
    const { result, onNewTale } = setup();

    act(() => {
      result.current.handleMenuAction("new-tale");
    });
    expect(onNewTale).toHaveBeenCalledTimes(1);

    act(() => {
      result.current.handleMenuAction("game-diary");
    });
    expect(result.current.diaryOpen).toBe(true);

    act(() => {
      result.current.closeDiary();
      result.current.handleMenuAction("world-builder");
    });
    expect(result.current.diaryOpen).toBe(false);
    expect(result.current.worldBuilderOpen).toBe(true);
  });

  it("opens and closes only the Compendium modal from menu actions", () => {
    const { result } = setup();

    act(() => {
      result.current.handleMenuAction("compendium");
    });

    expect(result.current.compendiumOpen).toBe(true);
    expect(result.current.activeFeature).toBeNull();
    expect(result.current.diaryOpen).toBe(false);
    expect(result.current.worldBuilderOpen).toBe(false);

    act(() => {
      result.current.closeCompendium();
    });
    expect(result.current.compendiumOpen).toBe(false);

    act(() => {
      result.current.handleMenuAction("game-diary");
    });
    expect(result.current.diaryOpen).toBe(true);
    expect(result.current.compendiumOpen).toBe(false);
  });

  it("focuses non-rejected entities in World Builder and ignores rejected ones", () => {
    const entities = [
      { id: "e-1", name: "Iron Keep", status: "canon" },
      { id: "e-2", name: "Scrapped Rumor", status: "rejected" },
    ] as unknown as WorldEntity[];

    const { result } = setup(entities);

    act(() => {
      result.current.handleOpenEntityInWorldBuilder("e-2");
    });
    expect(result.current.worldBuilderOpen).toBe(false);

    act(() => {
      result.current.handleOpenEntityInWorldBuilder("e-1");
    });
    expect(result.current.worldBuilderOpen).toBe(true);
    expect(result.current.focusEntityId).toBe("e-1");
    expect(result.current.selectedEntityId).toBe("e-1");
  });

  it("submits manual world pins and prepends the created entity", async () => {
    const created = {
      id: "pin-1",
      name: "Ancient Obelisk",
      status: "canon",
    } as unknown as WorldEntity;
    vi.mocked(manualPinLib.submitManualWorldPin).mockResolvedValue(created);

    const { result, getEntities } = setup();

    await act(async () => {
      await result.current.handleManualPin({
        name: "Ancient Obelisk",
        kind: "landmark",
        summary: "Carved with runes",
      } as never);
    });

    expect(manualPinLib.submitManualWorldPin).toHaveBeenCalledWith({
      name: "Ancient Obelisk",
      kind: "landmark",
      summary: "Carved with runes",
      session_id: "sess-1",
    });
    expect(getEntities()).toEqual([created]);
  });

  it("toggles combat workspace visibility and resets back to explorer", () => {
    const { result } = setup();

    expect(result.current.combatVisible).toBe(false);

    act(() => {
      result.current.handleOpenCombat();
    });
    expect(result.current.combatRequested).toBe(true);
    expect(result.current.combatVisible).toBe(true);

    act(() => {
      result.current.handleBackToExplorer();
    });
    expect(result.current.combatRequested).toBe(false);
    expect(result.current.combatVisible).toBe(false);
  });
});
