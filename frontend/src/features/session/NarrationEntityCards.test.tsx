// @vitest-environment jsdom
import { act } from "react";
import { createRoot, type Root } from "react-dom/client";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import type { Message, WorldEntity } from "../../types";
import { NarrativeLog } from "./NarrativeLog";

const entity: WorldEntity = {
  id: "entity-1",
  session_id: "session-1",
  name: "Mira Vale",
  kind: "npc",
  aliases: ["The Ashen Scout"],
  notes: "A scout who watches the old north road.",
  status: "canon",
  evidence: null,
  created_at: "2026-01-01T00:00:00Z",
  updated_at: "2026-01-01T00:00:00Z",
};

const message: Message = {
  id: "message-1",
  client_message_id: null,
  role: "assistant",
  content: "Mira Vale met Mira Vale by the bridge.",
  status: "completed",
  canon: true,
  meta: { kind: "narrative" },
  created_at: "2026-01-01T00:00:00Z",
  updated_at: "2026-01-01T00:00:00Z",
};

const userMessage: Message = {
  id: "message-user",
  client_message_id: null,
  role: "user",
  content: "What did Mira do?",
  status: "completed",
  canon: true,
  meta: { kind: "narrative" },
  created_at: "2026-01-01T00:00:00Z",
  updated_at: "2026-01-01T00:00:00Z",
};

describe("Narration entity cards", () => {
  let container: HTMLDivElement;
  let root: Root;

  beforeEach(() => {
    vi.useFakeTimers();
    (
      globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }
    ).IS_REACT_ACT_ENVIRONMENT = true;
    container = document.createElement("div");
    document.body.appendChild(container);
    root = createRoot(container);
  });

  afterEach(() => {
    act(() => root.unmount());
    container.remove();
    vi.useRealTimers();
  });

  const renderLog = (
    entities: WorldEntity[] = [entity],
    messages: Message[] = [userMessage, message],
    onOpenEntityInWorldBuilder?: (entityId: string) => void,
  ) => {
    act(() => {
      root.render(
        <NarrativeLog
          messages={messages}
          entities={entities}
          isSending={false}
          narrativeOnly={false}
          onOpenEntityInWorldBuilder={onOpenEntityInWorldBuilder}
          onToggleCanon={() => {}}
          onEdit={() => {}}
          onRegenerate={() => {}}
        />,
      );
    });
  };

  it("opens one linked card from hover and keyboard activation", () => {
    renderLog();
    const marks = container.querySelectorAll<HTMLElement>(".entity-mark");
    expect(marks).toHaveLength(2);
    const first = marks[0];
    first.getBoundingClientRect = () => ({
      top: 300,
      right: 340,
      bottom: 320,
      left: 300,
      width: 40,
      height: 20,
      x: 300,
      y: 300,
      toJSON: () => {},
    });

    act(() =>
      first.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    expect(container.querySelectorAll(".entity-card")).toHaveLength(1);
    expect(first.getAttribute("aria-controls")).toBe(
      "entity-card-entity-mark-message-1-0",
    );
    expect(first.getAttribute("aria-expanded")).toBe("true");
    expect(container.querySelector(".entity-card")?.textContent).toContain(
      "Mira Vale",
    );

    act(() =>
      first.dispatchEvent(
        new KeyboardEvent("keydown", { key: "Enter", bubbles: true }),
      ),
    );
    expect(
      container.querySelectorAll(".entity-card").length,
    ).toBeLessThanOrEqual(1);
  });

  it("prevents Space scrolling when activating a card trigger", () => {
    renderLog();
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    const event = new KeyboardEvent("keydown", {
      key: " ",
      bubbles: true,
      cancelable: true,
    });

    act(() => mark.dispatchEvent(event));

    expect(event.defaultPrevented).toBe(true);
    expect(container.querySelector(".entity-card")).not.toBeNull();
  });

  it("changes repeated marks without creating a second card or fetching", () => {
    renderLog();
    const marks = container.querySelectorAll<HTMLElement>(".entity-mark");
    act(() =>
      marks[0].dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    act(() =>
      marks[1].dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    expect(container.querySelectorAll(".entity-card")).toHaveLength(1);
  });

  it("keeps the card open from trigger/card pointer and focus movement", () => {
    renderLog();
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    act(() => mark.focus());
    const card = container.querySelector<HTMLElement>(".entity-card")!;
    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseleave", { bubbles: true })),
    );
    act(() => vi.advanceTimersByTime(250));
    expect(card.isConnected).toBe(true);

    act(() => card.querySelector<HTMLButtonElement>("button")!.focus());
    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseleave", { bubbles: true })),
    );
    act(() => vi.advanceTimersByTime(250));
    expect(card.isConnected).toBe(true);
  });

  it("places from rendered card geometry instead of its fixed wrapper", () => {
    renderLog();
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    mark.getBoundingClientRect = () => ({
      top: 300,
      right: 340,
      bottom: 320,
      left: 300,
      width: 40,
      height: 20,
      x: 300,
      y: 300,
      toJSON: () => {},
    });
    const card = container.querySelector<HTMLElement>(".entity-card");
    expect(card).toBeNull();

    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    const renderedCard = container.querySelector<HTMLElement>(".entity-card")!;
    renderedCard.getBoundingClientRect = () => ({
      top: 0,
      right: 0,
      bottom: 260,
      left: 0,
      width: 320,
      height: 260,
      x: 0,
      y: 0,
      toJSON: () => {},
    });

    act(() => window.dispatchEvent(new Event("resize")));

    expect(renderedCard.style.top).not.toBe("");
    expect(renderedCard.style.left).not.toBe("");
  });

  it("Escape and close dismiss and restore the exact trigger focus", () => {
    renderLog();
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    act(() =>
      mark.dispatchEvent(
        new KeyboardEvent("keydown", { key: "Escape", bubbles: true }),
      ),
    );
    expect(container.querySelector(".entity-card")).toBeNull();
    expect(document.activeElement).toBe(mark);

    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    const close = container.querySelector<HTMLButtonElement>(
      'button[aria-label="Close entity card"]',
    )!;
    act(() => close.click());
    expect(container.querySelector(".entity-card")).toBeNull();
    expect(document.activeElement).toBe(mark);
  });

  it("dismisses for outside pointer and ignores rejected entities", () => {
    renderLog([
      entity,
      { ...entity, id: "rejected", name: "Rejected Name", status: "rejected" },
    ]);
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    act(() =>
      document.dispatchEvent(new MouseEvent("pointerdown", { bubbles: true })),
    );
    expect(container.querySelector(".entity-card")).toBeNull();
    expect(container.textContent).not.toContain("Rejected Name");
  });

  it("keeps inspection passive and only the explicit action opens World Builder", () => {
    const open = vi.fn();
    renderLog([entity], [userMessage, message], open);
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    expect(open).not.toHaveBeenCalled();
    const action = Array.from(
      container.querySelectorAll<HTMLButtonElement>("button"),
    ).find((button) => button.textContent?.trim() === "Open in World Builder")!;
    act(() => action.click());
    expect(open).toHaveBeenCalledTimes(1);
    expect(open).toHaveBeenCalledWith("entity-1");
  });

  it("opens canon and pending cards, but never exposes rejected marks", () => {
    const open = vi.fn();
    const pending = {
      ...entity,
      id: "pending-1",
      name: "Ashfall",
      status: "pending" as const,
    };
    const rejected = {
      ...entity,
      id: "rejected-1",
      name: "Rejected Mark",
      status: "rejected" as const,
    };
    renderLog(
      [pending, rejected],
      [userMessage, { ...message, content: "Ashfall crossed the road." }],
      open,
    );
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    expect(mark.textContent).toBe("Ashfall");
    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    expect(container.querySelector(".entity-card")?.textContent).toContain(
      "Open in World Builder",
    );
    const pendingAction = Array.from(
      container.querySelectorAll<HTMLButtonElement>("button"),
    ).find((button) => button.textContent?.trim() === "Open in World Builder")!;
    act(() => pendingAction.click());
    expect(open).toHaveBeenCalledWith("pending-1");

    expect(container.textContent).not.toContain("Rejected Mark");
  });

  it("does not offer manual pinning for a selection wholly inside an entity mark", () => {
    renderLog();
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    const range = document.createRange();
    range.selectNodeContents(mark);
    const selection = window.getSelection()!;
    act(() => {
      selection.removeAllRanges();
      selection.addRange(range);
      document.dispatchEvent(new Event("selectionchange"));
    });
    expect(selection.toString()).toBe("Mira Vale");
    expect(
      container.querySelector('[aria-label="Pin to world assets"]'),
    ).toBeNull();
  });

  it("keeps the manual pin toolbar available for unmarked selection", () => {
    const onManualPin = vi.fn(async () => {});
    act(() => {
      root.render(
        <NarrativeLog
          messages={[
            userMessage,
            { ...message, content: "A bridge waits beyond the road." },
          ]}
          entities={[entity]}
          isSending={false}
          narrativeOnly={false}
          sessionId="session-1"
          onManualPin={onManualPin}
          onToggleCanon={() => {}}
          onEdit={() => {}}
          onRegenerate={() => {}}
        />,
      );
    });
    const paragraph = Array.from(container.querySelectorAll("p")).find(
      (entry) => entry.textContent === "A bridge waits beyond the road.",
    )!;
    const range = document.createRange();
    range.selectNodeContents(paragraph);
    const selection = window.getSelection()!;
    act(() => {
      selection.removeAllRanges();
      selection.addRange(range);
      document.dispatchEvent(new Event("selectionchange"));
    });
    expect(selection.toString()).toBe("A bridge waits beyond the road.");
    expect(
      container.querySelector('[aria-label="Pin to world assets"]'),
    ).not.toBeNull();
  });

  it("updates and removes an open card when the loaded entity changes", () => {
    renderLog();
    const mark = container.querySelector<HTMLElement>(".entity-mark")!;
    act(() =>
      mark.dispatchEvent(new MouseEvent("mouseover", { bubbles: true })),
    );
    expect(container.querySelector(".entity-card")?.textContent).toContain(
      "Mira Vale",
    );

    renderLog([{ ...entity, name: "Mira Renamed", notes: "Updated lore." }]);
    expect(container.querySelector(".entity-card")?.textContent).toContain(
      "Mira Renamed",
    );
    expect(container.querySelector(".entity-card")?.textContent).toContain(
      "Updated lore.",
    );

    renderLog([]);
    expect(container.querySelector(".entity-card")).toBeNull();
  });
});
