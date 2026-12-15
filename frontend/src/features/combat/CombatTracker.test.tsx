// @vitest-environment jsdom
import { act } from "react";
import { createRoot, type Root } from "react-dom/client";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { newCharacter } from "../../shared/lib/character";
import {
  getEncounter,
  startEncounter,
  updateEncounterParticipant,
} from "../../shared/lib/api";
import { CombatTracker } from "./CombatTracker";

vi.mock("../../shared/lib/api", () => ({
  getEncounter: vi.fn(),
  startEncounter: vi.fn(),
  advanceEncounter: vi.fn(),
  endEncounter: vi.fn(),
  removeEncounterParticipant: vi.fn(),
  updateEncounterParticipant: vi.fn(),
}));

const hero = {
  ...newCharacter(),
  identity: { ...newCharacter().identity, name: "Canonical Hero" },
  hit_points: { ...newCharacter().hit_points, current: 17, maximum: 23 },
  conditions: ["Blessed"],
};

describe("CombatTracker canonical character integration", () => {
  let container: HTMLDivElement;
  let root: Root;

  beforeEach(() => {
    container = document.createElement("div");
    document.body.appendChild(container);
    root = createRoot(container);
    vi.clearAllMocks();
    vi.mocked(getEncounter).mockResolvedValue(null);
  });

  afterEach(() => {
    act(() => root.unmount());
    container.remove();
  });

  it("creates a linked participant from canonical nested name, HP, and conditions", async () => {
    vi.mocked(startEncounter).mockResolvedValue({
      id: "encounter-1",
      active: true,
      round: 1,
      active_participant_id: "participant-1",
      participants: [
        {
          id: "participant-1",
          name: hero.identity.name,
          side: "player",
          initiative: 10,
          hp_current: 17,
          hp_max: 23,
          conditions: ["Blessed"],
          character_link: true,
          order: 0,
        },
      ],
    });

    await act(async () => {
      root.render(
        <CombatTracker
          sessionId="session-1"
          character={hero}
          hasCharacter
          onError={vi.fn()}
          onCharacterUpdate={vi.fn()}
        />,
      );
    });
    await act(async () => undefined);
    await act(async () => {
      container.querySelector<HTMLButtonElement>("button:not(.ghost)")?.click();
    });

    expect(startEncounter).toHaveBeenCalledWith("session-1", [
      {
        name: "Canonical Hero",
        side: "player",
        initiative: 10,
        hp_current: 17,
        hp_max: 23,
        conditions: ["Blessed"],
        character_link: true,
      },
    ]);
  });

  it("reports linked HP and condition changes from combat updates", async () => {
    const onCharacterUpdate = vi.fn();
    vi.mocked(getEncounter).mockResolvedValue({
      id: "encounter-1",
      active: true,
      round: 1,
      active_participant_id: "participant-1",
      participants: [
        {
          id: "participant-1",
          name: hero.identity.name,
          side: "player",
          initiative: 10,
          hp_current: 17,
          hp_max: 23,
          conditions: [],
          character_link: true,
          order: 0,
        },
      ],
    });
    vi.mocked(updateEncounterParticipant).mockResolvedValue({
      id: "encounter-1",
      active: true,
      round: 1,
      active_participant_id: "participant-1",
      participants: [
        {
          id: "participant-1",
          name: hero.identity.name,
          side: "player",
          initiative: 10,
          hp_current: 9,
          hp_max: 23,
          conditions: ["Prone"],
          character_link: true,
          order: 0,
        },
      ],
    });

    await act(async () => {
      root.render(
        <CombatTracker
          sessionId="session-1"
          character={hero}
          hasCharacter
          onError={vi.fn()}
          onCharacterUpdate={onCharacterUpdate}
        />,
      );
    });
    await act(async () => undefined);
    const hp = container.querySelector<HTMLInputElement>(
      'input[type="number"]',
    )!;
    const setter = Object.getOwnPropertyDescriptor(
      HTMLInputElement.prototype,
      "value",
    )?.set;
    setter?.call(hp, "9");
    await act(async () =>
      hp.dispatchEvent(new FocusEvent("focusout", { bubbles: true })),
    );

    expect(updateEncounterParticipant).toHaveBeenCalledWith(
      "session-1",
      "participant-1",
      {
        hp_current: 9,
      },
    );
    expect(onCharacterUpdate).toHaveBeenLastCalledWith(9, ["Prone"]);
  });
});
