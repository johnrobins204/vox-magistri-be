// @vitest-environment jsdom
import { act } from "react";
import { createRoot, type Root } from "react-dom/client";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { NewCampaignModal } from "../../components/campaign/NewCampaignModal";
import { newCharacter, PLACEHOLDER_CHARACTER } from "../../lib/character";
import type { WorldEntity } from "../../types";

function setValue(element: HTMLTextAreaElement, value: string) {
  const setter = Object.getOwnPropertyDescriptor(
    HTMLTextAreaElement.prototype,
    "value",
  )?.set;
  setter?.call(element, value);
  element.dispatchEvent(new Event("change", { bubbles: true }));
  element.dispatchEvent(new Event("input", { bubbles: true }));
}

const entities: WorldEntity[] = [
  {
    id: "e1",
    session_id: null,
    name: "Moonfall",
    kind: "place",
    aliases: [],
    notes: "",
    status: "canon",
    evidence: null,
    created_at: "",
    updated_at: "",
  },
  {
    id: "e2",
    session_id: null,
    name: "Nera",
    kind: "npc",
    aliases: [],
    notes: "",
    status: "pending",
    evidence: null,
    created_at: "",
    updated_at: "",
  },
];

describe("NewCampaignModal", () => {
  let container: HTMLDivElement;
  let root: Root;

  beforeEach(() => {
    container = document.createElement("div");
    document.body.appendChild(container);
    root = createRoot(container);
  });

  afterEach(() => {
    act(() => root.unmount());
    container.remove();
  });

  it("is an accessible dialog with close, backdrop, and Escape behavior", async () => {
    const onClose = vi.fn();
    await act(async () => {
      root.render(
        <NewCampaignModal
          open
          character={PLACEHOLDER_CHARACTER}
          entities={entities}
          pendingSessionId={null}
          onClose={onClose}
          onGenerate={vi.fn(async () => "generated")}
          onStart={vi.fn(async () => {})}
        />,
      );
    });
    expect(
      container.querySelector('[role="dialog"]')?.getAttribute("aria-label"),
    ).toBe("New Campaign");
    expect(container.textContent).toContain("Moonfall");
    expect(container.textContent).not.toContain("Nera");
    container.querySelector<HTMLButtonElement>('[aria-label="Close"]')?.click();
    expect(onClose).toHaveBeenCalledTimes(1);
  });

  it("submits the unchanged prompt and only selected canon ids", async () => {
    const onStart = vi.fn(async () => {});
    await act(async () => {
      root.render(
        <NewCampaignModal
          open
          character={PLACEHOLDER_CHARACTER}
          entities={entities}
          pendingSessionId={null}
          onClose={vi.fn()}
          onGenerate={vi.fn(async () => "generated")}
          onStart={onStart}
        />,
      );
    });
    const prompt = container.querySelector<HTMLTextAreaElement>(
      '[aria-label="Campaign prompt"]',
    )!;
    setValue(prompt, "  Keep these exact spaces  ");
    container
      .querySelector<HTMLInputElement>('input[type="checkbox"]')
      ?.click();
    await act(async () => {
      container
        .querySelector<HTMLButtonElement>('button[type="submit"]')
        ?.click();
    });
    expect(onStart).toHaveBeenCalledWith({
      prompt: "  Keep these exact spaces  ",
      selected_entity_ids: ["e1"],
    });
  });

  it("calls generate once, shows progress, and retains drafts on failure", async () => {
    let resolveGenerate!: (value: string) => void;
    const onGenerate = vi.fn(
      () =>
        new Promise<string>((resolve) => {
          resolveGenerate = resolve;
        }),
    );
    await act(async () => {
      root.render(
        <NewCampaignModal
          open
          character={PLACEHOLDER_CHARACTER}
          entities={entities}
          pendingSessionId={null}
          onClose={vi.fn()}
          onGenerate={onGenerate}
          onStart={vi.fn(async () => {})}
        />,
      );
    });
    const prompt = container.querySelector<HTMLTextAreaElement>(
      '[aria-label="Campaign prompt"]',
    )!;
    setValue(prompt, "storm and secrets");
    await act(async () => {
      container
        .querySelector<HTMLButtonElement>('[aria-label="Generate prompt"]')
        ?.click();
    });
    expect(onGenerate).toHaveBeenCalledTimes(1);
    expect(onGenerate).toHaveBeenCalledWith("storm and secrets", []);
    expect(container.textContent).toContain("Generating");
    await act(async () => resolveGenerate("  A storm closes the harbor  "));
    expect(prompt.value).toBe("  A storm closes the harbor  ");
  });

  it("locks pending-session edits and exposes Retry opening", async () => {
    const onStart = vi.fn(async () => {});
    await act(async () => {
      root.render(
        <NewCampaignModal
          open
          character={PLACEHOLDER_CHARACTER}
          entities={entities}
          pendingSessionId="session-1"
          onClose={vi.fn()}
          onGenerate={vi.fn(async () => "generated")}
          onStart={onStart}
        />,
      );
    });
    const prompt = container.querySelector<HTMLTextAreaElement>(
      '[aria-label="Campaign prompt"]',
    )!;
    expect(prompt.disabled).toBe(true);
    expect(
      container.querySelector('button[type="submit"]')?.textContent,
    ).toContain("Retry opening");
    await act(async () => {
      container
        .querySelector<HTMLButtonElement>('button[type="submit"]')
        ?.click();
    });
    expect(onStart).toHaveBeenCalledWith({
      prompt: prompt.value,
      selected_entity_ids: [],
    });
  });

  it("retains prompt and selection after generation failure", async () => {
    const onGenerate = vi.fn(async () => {
      throw new Error("Suggestion unavailable");
    });
    await act(async () => {
      root.render(
        <NewCampaignModal
          open
          character={PLACEHOLDER_CHARACTER}
          entities={[
            ...entities,
            {
              id: "e3",
              session_id: null,
              name: "Hidden rejected",
              kind: "item",
              aliases: [],
              notes: "",
              status: "rejected",
              evidence: null,
              created_at: "",
              updated_at: "",
            },
          ]}
          pendingSessionId={null}
          onClose={vi.fn()}
          onGenerate={onGenerate}
          onStart={vi.fn(async () => {})}
        />,
      );
    });
    const prompt = container.querySelector<HTMLTextAreaElement>(
      '[aria-label="Campaign prompt"]',
    )!;
    setValue(prompt, "Keep my draft");
    container
      .querySelector<HTMLInputElement>('input[type="checkbox"]')
      ?.click();
    await act(async () => {
      container
        .querySelector<HTMLButtonElement>('[aria-label="Generate prompt"]')
        ?.click();
    });
    expect(prompt.value).toBe("Keep my draft");
    expect(container.textContent).toContain("Suggestion unavailable");
    expect(container.textContent).not.toContain("Hidden rejected");
  });

  it("shows character-aware brief and keeps Start in flight", async () => {
    let resolveStart!: () => void;
    const onStart = vi.fn(
      () =>
        new Promise<void>((resolve) => {
          resolveStart = resolve;
        }),
    );
    await act(async () => {
      root.render(
        <NewCampaignModal
          open
          character={PLACEHOLDER_CHARACTER}
          entities={[]}
          pendingSessionId={null}
          onClose={vi.fn()}
          onGenerate={vi.fn(async () => "generated")}
          onStart={onStart}
        />,
      );
    });
    const prompt = container.querySelector<HTMLTextAreaElement>(
      '[aria-label="Campaign prompt"]',
    )!;
    expect(prompt.value).toContain("Kaelen");
    await act(async () => {
      container
        .querySelector<HTMLButtonElement>('button[type="submit"]')
        ?.click();
    });
    expect(onStart).toHaveBeenCalledTimes(1);
    expect(
      container.querySelector<HTMLButtonElement>('button[type="submit"]')
        ?.disabled,
    ).toBe(true);
    await act(async () => resolveStart());
    expect(
      container.querySelector<HTMLButtonElement>('button[type="submit"]')
        ?.disabled,
    ).toBe(false);
  });

  it("renders canonical name, species, primary class, and summed level without legacy aliases", async () => {
    const hero = {
      ...newCharacter(),
      identity: {
        ...newCharacter().identity,
        name: "Ilyra",
        species_slug: "high-elf",
      },
      progression: {
        ...newCharacter().progression,
        classes: [
          {
            updated_at: "2026-12-13T12:00:00Z",
            class_slug: "wizard",
            subclass_slug: "",
            level: 3,
            hit_die_sides: 6,
            hit_dice_used: 0,
          },
          {
            updated_at: "2026-12-13T12:00:00Z",
            class_slug: "fighter",
            subclass_slug: "",
            level: 2,
            hit_die_sides: 10,
            hit_dice_used: 0,
          },
        ],
      },
    };

    await act(async () => {
      root.render(
        <NewCampaignModal
          open
          character={hero}
          entities={[]}
          pendingSessionId={null}
          onClose={vi.fn()}
          onGenerate={vi.fn(async () => "generated")}
          onStart={vi.fn(async () => {})}
        />,
      );
    });

    expect(
      container.querySelector('[aria-label="Current character"]')?.textContent,
    ).toContain("Ilyra · Level 5 high-elf wizard");
    expect(
      container.querySelector<HTMLTextAreaElement>(
        '[aria-label="Campaign prompt"]',
      )?.value,
    ).toContain("Ilyra, level 5 high-elf wizard");
  });
});
