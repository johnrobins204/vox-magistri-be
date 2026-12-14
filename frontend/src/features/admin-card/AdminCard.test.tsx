// @vitest-environment jsdom
import { act } from "react";
import { createRoot, type Root } from "react-dom/client";
import { afterEach, describe, expect, it } from "vitest";
import { AdminCard } from "../../components/campaign/AdminCard";
import type { Message } from "../../types";

describe("AdminCard durable receipts", () => {
  let container: HTMLDivElement;
  let root: Root;
  afterEach(() => {
    if (root) act(() => root.unmount());
    container?.remove();
  });

  function mount(reply: Message, commitResult?: unknown) {
    container = document.createElement("div");
    document.body.appendChild(container);
    root = createRoot(container);
    act(() =>
      root.render(
        <AdminCard
          command={null}
          reply={reply}
          onToggleCanon={() => {}}
          commitResult={commitResult as never}
        />,
      ),
    );
  }

  it("projects complete durable resolution evidence after reload", () => {
    mount({
      id: "receipt-1",
      client_message_id: null,
      role: "assistant",
      content: "Turn resolved",
      status: "completed",
      canon: true,
      meta: {
        kind: "admin",
        receipt: true,
        turn_identity: "turn-1",
        receipt_identity: "receipt:1",
        evidence: {
          resolution: {
            turn_identity: "turn-1",
            receipt_identity: "receipt:1",
            turn_id: "turn-row-1",
            prompt: "I attack",
            plan: { actor_id: "hero", steps: [{ action_id: "attack" }] },
            outcomes: [{ step_id: "attack", success: true }],
            tool_results: [{ tool: "roll", result: "18" }],
            state_result: { hp: 12 },
            audit: { target_id: "enemy" },
          },
        },
      },
      created_at: "2026-01-01T00:00:00Z",
      updated_at: "2026-01-01T00:00:00Z",
    });

    expect(container.textContent).toContain("turn-1");
    expect(container.textContent).toContain("I attack");
    expect(container.textContent).toContain("attack");
    expect(container.textContent).toContain("enemy");
    const details = container.querySelector<HTMLDetailsElement>(
      "details.receipt-evidence",
    );
    expect(details).not.toBeNull();
    expect(container.querySelector("pre")?.textContent).toContain(
      '"tool_results"',
    );
  });

  it("uses the transient commit only as an unmatched receipt fallback", () => {
    mount(
      {
        id: "receipt-current",
        client_message_id: null,
        role: "assistant",
        content: "The turn is committed",
        status: "completed",
        canon: true,
        meta: {
          kind: "admin",
          receipt: true,
          turn_identity: "turn-1",
          evidence: {},
        },
        created_at: "2026-01-01T00:00:00Z",
        updated_at: "2026-01-01T00:00:00Z",
      },
      {
        status: "success",
        committed: true,
        committed_turn: {
          id: "turn-row-1",
          identity: "turn-1",
          draft_id: "d1",
          revision: 1,
          session_id: "s1",
          turn: {},
          committed_at: "2026-01-01T00:00:00Z",
        },
        action_evidence: [{ step_id: "attack-1" }],
        outcomes: [{ step_id: "attack-1", success: true }],
        action_result: { state: "updated" },
        narration: null,
        advanced: true,
        retryable: false,
        completed_ids: ["attack-1"],
        rejected_ids: [],
      },
    );

    expect(container.textContent).toContain("attack-1");
    expect(container.querySelector("pre")?.textContent).toContain(
      "action_evidence",
    );
  });

  it("bounds malformed and missing evidence with diagnostics instead of throwing", () => {
    mount({
      id: "receipt-bad",
      client_message_id: null,
      role: "assistant",
      content: null,
      status: "completed",
      canon: true,
      meta: {
        kind: "admin",
        receipt: true,
        turn_identity: 42,
        evidence: { resolution: { outcomes: "unknown", plan: null } },
      },
      created_at: "2026-01-01T00:00:00Z",
      updated_at: "2026-01-01T00:00:00Z",
    });
    expect(container.textContent).toContain("Unknown turn");
    expect(container.textContent).toContain("Show your work");
    expect(container.querySelector("pre")?.textContent).toContain(
      '"outcomes": "unknown"',
    );
  });
});
