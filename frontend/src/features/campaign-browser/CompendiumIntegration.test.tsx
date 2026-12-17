// @vitest-environment jsdom
import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import type { CampaignNote, WorldEntity } from "../../types";
import { CampaignExplorer } from "./CampaignExplorer";

const api = vi.hoisted(() => ({
  getCampaignNotes: vi.fn(async () => []),
}));
vi.mock("../../shared/lib/api", () => api);

const entity: WorldEntity = {
  id: "entity-1",
  session_id: "session-1",
  name: "Old Tower",
  kind: "place",
  aliases: [],
  notes: "",
  status: "canon",
  evidence: null,
  created_at: "2026-01-01T00:00:00Z",
  updated_at: "2026-01-01T00:00:00Z",
};
const note: CampaignNote = {
  id: "note-1",
  session_id: "session-1",
  title: "Tower notes",
  content: "The tower is abandoned.",
  created_at: "2026-01-01T00:00:00Z",
  updated_at: "2026-01-01T00:00:00Z",
};

afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});

describe("Campaign Explorer without Compendium hosting", () => {
  it("retains entity, note, and combat workspaces without reference controls", async () => {
    api.getCampaignNotes.mockResolvedValue([note]);
    const onEntitySelect = vi.fn();
    const onCombatOpen = vi.fn();
    render(
      <CampaignExplorer
        entities={[entity]}
        sessionId="session-1"
        selectedEntityId={null}
        onEntitySelect={onEntitySelect}
        onCombatOpen={onCombatOpen}
      />,
    );
    await act(async () => {
      await Promise.resolve();
    });

    expect(screen.queryByText("Rules & Reference")).toBeNull();
    expect(screen.queryByText("Compendium")).toBeNull();

    fireEvent.click(
      screen.getAllByRole("treeitem", { name: "Open Combat tracker" }).at(-1)!,
    );
    expect(onCombatOpen).toHaveBeenCalledTimes(1);

    fireEvent.click(screen.getByRole("button", { name: /Places/ }));
    fireEvent.click(
      screen.getAllByRole("treeitem", { name: /Old Tower/ }).at(-1)!,
    );
    expect(onEntitySelect).toHaveBeenCalledWith("entity-1");

    fireEvent.click(screen.getByRole("button", { name: /Notes/ }));
    fireEvent.click(screen.getByRole("treeitem", { name: "Tower notes" }));
    expect(screen.getByDisplayValue("Tower notes")).toBeTruthy();
  });
});
