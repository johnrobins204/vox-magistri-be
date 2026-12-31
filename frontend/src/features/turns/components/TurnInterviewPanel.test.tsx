// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { TurnInterviewPanel } from "./TurnInterviewPanel";

type Interview = React.ComponentProps<
  typeof TurnInterviewPanel
>["interview"];

function interview(
  overrides: Partial<Interview> = {},
): Interview {
  return {
    active: true,
    messages: [],
    question: "",
    loadingHistory: false,
    submitting: false,
    error: "",
    ask: vi.fn(async () => {}),
    changeQuestion: vi.fn(),
    ...overrides,
  };
}

describe("TurnInterviewPanel", () => {
  afterEach(() => {
    cleanup();
  });

  it("is hidden without an active draft", () => {
    render(
      <TurnInterviewPanel
        interview={interview({ active: false })}
      />,
    );

    expect(
      screen.queryByRole("region", { name: "DM Interview" }),
    ).toBeNull();
  });

  it("shows persisted questions and advisory DM replies", () => {
    render(
      <TurnInterviewPanel
        interview={interview({
          messages: [
            {
              role: "user",
              content: "Can I move toward the goblin?",
            },
            {
              role: "assistant",
              content: "You can move within your remaining speed.",
            },
          ],
        })}
      />,
    );

    expect(
      screen.getByRole("region", { name: "DM Interview" }),
    ).toBeTruthy();

    expect(
      screen.getByText("Can I move toward the goblin?"),
    ).toBeTruthy();

    expect(
      screen.getByText(
        "You can move within your remaining speed.",
      ),
    ).toBeTruthy();

    expect(
      screen.getByText(/DM guidance is advisory/),
    ).toBeTruthy();
  });

  it("submits the player's question explicitly", () => {
    const ask = vi.fn(async () => {});
    const changeQuestion = vi.fn();

    const { rerender } = render(
      <TurnInterviewPanel
        interview={interview({
          question: "",
          ask,
          changeQuestion,
        })}
      />,
    );

    const input = screen.getByRole("textbox", {
      name: "Ask the DM",
    });

    const button = screen.getByRole("button", {
      name: "Ask DM",
    });

    expect(button.hasAttribute("disabled")).toBe(true);
    expect(ask).not.toHaveBeenCalled();

    fireEvent.change(input, {
      target: { value: "Can I attack?" },
    });

    expect(changeQuestion).toHaveBeenCalledWith(
      "Can I attack?",
    );

    rerender(
      <TurnInterviewPanel
        interview={interview({
          question: "Can I attack?",
          ask,
          changeQuestion,
        })}
      />,
    );

    fireEvent.click(
      screen.getByRole("button", { name: "Ask DM" }),
    );

    expect(ask).toHaveBeenCalledTimes(1);
  });

  it("disables submission while inference is running", () => {
    const ask = vi.fn(async () => {});

    render(
      <TurnInterviewPanel
        interview={interview({
          question: "Can I move?",
          submitting: true,
          ask,
        })}
      />,
    );

    expect(
      screen.getByRole("button", { name: "Asking…" })
        .hasAttribute("disabled"),
    ).toBe(true);

    expect(
      screen.getByText(
        "The DM is considering your question…",
      ),
    ).toBeTruthy();

    expect(ask).not.toHaveBeenCalled();
  });

  it("displays interview errors without hiding the question", () => {
    render(
      <TurnInterviewPanel
        interview={interview({
          question: "Can I move?",
          error: "Turn interviewer unavailable",
        })}
      />,
    );

    expect(
      screen.getByRole("alert").textContent,
    ).toContain("Turn interviewer unavailable");

    expect(
      (screen.getByRole("textbox", {
        name: "Ask the DM",
      }) as HTMLTextAreaElement).value,
    ).toBe("Can I move?");
  });

  it("prevents submission while history is loading", () => {
    render(
      <TurnInterviewPanel
        interview={interview({
          question: "Can I move?",
          loadingHistory: true,
        })}
      />,
    );

    expect(
      screen.getByText("Loading conversation…"),
    ).toBeTruthy();

    expect(
      screen.getByRole("button", { name: "Ask DM" })
        .hasAttribute("disabled"),
    ).toBe(true);
  });
});
