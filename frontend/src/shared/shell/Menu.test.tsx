// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { Menu } from "./Menu";

afterEach(cleanup);

describe("Menu", () => {
  it("offers Compendium and closes after dispatching it", () => {
    const onAction = vi.fn();
    render(<Menu sessionId="session-1" onAction={onAction} />);

    const trigger = screen.getByTitle("Table menu");
    fireEvent.click(trigger);

    fireEvent.click(screen.getByRole("menuitem", { name: /Compendium/ }));

    expect(onAction).toHaveBeenCalledWith("compendium");
    expect(screen.queryByRole("menu")).toBeNull();
    expect(trigger.getAttribute("aria-expanded")).toBe("false");
  });
});
