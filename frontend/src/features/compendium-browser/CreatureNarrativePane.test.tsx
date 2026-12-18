// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { CreatureNarrativePane } from "./components/CreatureNarrativePane";
import type { CompendiumModuleClasses } from "./types";

const api = vi.hoisted(() => ({ getCreatureNarrative: vi.fn() }));
vi.mock("../../shared/lib/api", () => api);

const common = {
  debug_enabled: false,
  id: "marsh-lurker",
  name: "Marsh Lurker",
  source_key: "marsh-lurker",
  source: "Test Bestiary",
  publisher: "Test Publisher",
  document_key: "test",
  document_version: "1",
};

const classes = {
  narrativePane: "narrativePane",
  narrativeState: "narrativeState",
  narrativeHeading: "narrativeHeading",
  narrativeProse: "narrativeProse",
  narrativeMeta: "narrativeMeta",
  narrativeEvidence: "narrativeEvidence",
  narrativePrompt: "narrativePrompt",
  narrativePromptMessages: "narrativePromptMessages",
  narrativePromptMessage: "narrativePromptMessage",
} as CompendiumModuleClasses;

afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});

describe("creature narrative pane", () => {
  it("renders clean AI prose as Markdown and hides debug provenance by default", async () => {
    api.getCreatureNarrative.mockResolvedValue({
      ...common,
      state: "clean",
      source_file: "marsh-lurker.json",
      model: "test-model",
      template: "compendium_v1",
      narrative: "A **watchful** creature moves through the reeds.",
      audit: { forbidden_hits: [], mechanics_leaks: [], second_person_hits: [] },
      messages: [{ role: "user", content: "Describe Marsh Lurker." }],
    });

    render(<CreatureNarrativePane creatureId="marsh-lurker" classes={classes} />);

    expect(await screen.findByText("AI-generated narrative")).toBeTruthy();
    expect(screen.getByText("watchful").tagName).toBe("STRONG");
    expect(screen.queryByText("test-model")).toBeNull();
    expect(screen.queryByText("Test Bestiary")).toBeNull();
    expect(screen.queryByText("compendium_v1")).toBeNull();
    expect(screen.queryByRole("button", { name: "Prompt" })).toBeNull();
    expect(api.getCreatureNarrative).toHaveBeenCalledWith("marsh-lurker");
  });

  it("uses an accessible collapsible Prompt control with read-only messages", async () => {
    api.getCreatureNarrative.mockResolvedValue({
      ...common,
      debug_enabled: true,
      state: "clean",
      source_file: "marsh-lurker.json",
      model: "test-model",
      template: "compendium_v1",
      narrative: "The lurker waits.",
      audit: { forbidden_hits: [], mechanics_leaks: [], second_person_hits: [] },
      messages: [
        { role: "system", content: "Stored prompt." },
        { role: "user", content: "Describe it." },
      ],
    });
    render(<CreatureNarrativePane creatureId="marsh-lurker" classes={classes} />);
    const prompt = await screen.findByRole("button", { name: "Prompt" });
    expect(prompt.getAttribute("aria-expanded")).toBe("false");

    fireEvent.click(prompt);
    expect(prompt.getAttribute("aria-expanded")).toBe("true");
    expect(screen.getByText("system")).toBeTruthy();
    expect(screen.getByText("Stored prompt.")).toBeTruthy();
    expect(screen.queryByRole("button", { name: /edit|save|regenerate/i })).toBeNull();
    fireEvent.click(prompt);
    expect(screen.queryByText("Stored prompt.")).toBeNull();
  });

  it.each([
    ["needs_review", {
      ...common,
      state: "needs_review",
      source_file: "marsh-lurker.json",
      model: "test-model",
      template: "compendium_v1",
      reason: "Audit hits require review.",
      evidence: { forbidden_hits: ["forbidden"], mechanics_leaks: [], second_person_hits: [] },
    }],
    ["unavailable", {
      ...common,
      state: "unavailable",
      reason: "No narrative mapping.",
      evidence: { candidate_ids: ["nearby-creature"] },
    }],
  ])("shows %s evidence without clean prose", async (state, payload) => {
    api.getCreatureNarrative.mockResolvedValue(payload);
    render(<CreatureNarrativePane creatureId="marsh-lurker" classes={classes} />);

    expect(await screen.findByText(new RegExp(payload.reason))).toBeTruthy();
    expect(screen.queryByText("AI-generated narrative")).toBeNull();
    expect(screen.queryByRole("button", { name: "Prompt" })).toBeNull();
    expect(screen.getByText(state === "needs_review" ? "Needs review" : "Narrative unavailable")).toBeTruthy();
    expect(screen.queryByText(/forbidden|nearby-creature/)).toBeNull();
  });

  it("retries failures and ignores stale creature results", async () => {
    let resolveFirst!: (value: unknown) => void;
    api.getCreatureNarrative
      .mockReturnValueOnce(new Promise((resolve) => { resolveFirst = resolve; }))
      .mockRejectedValueOnce(new Error("Narrative unavailable"))
      .mockResolvedValueOnce({
        ...common,
        id: "second",
        state: "clean",
        source_file: "second.json",
        model: "test-model",
        template: "compendium_v1",
        narrative: "The second creature.",
        audit: { forbidden_hits: [], mechanics_leaks: [], second_person_hits: [] },
        messages: [],
      });
    const view = render(
      <CreatureNarrativePane creatureId="first" classes={classes} />,
    );
    expect(screen.getByRole("status").textContent).toContain("Loading narrative");

    view.rerender(
      <CreatureNarrativePane creatureId="second" classes={classes} />,
    );
    expect(await screen.findByRole("alert")).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: "Retry" }));
    expect(await screen.findByText("The second creature.")).toBeTruthy();

    resolveFirst({
      ...common,
      id: "first",
      state: "clean",
      source_file: "first.json",
      model: "old-model",
      template: "old",
      narrative: "The stale first creature.",
      audit: { forbidden_hits: [], mechanics_leaks: [], second_person_hits: [] },
      messages: [],
    });
    await waitFor(() => expect(screen.queryByText("The stale first creature.")).toBeNull());
  });
});
