// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { CompendiumModal } from "./CompendiumModal";

vi.mock("../../shared/lib/api", () => ({
  getSpecies: vi.fn(async () => []),
  getClasses: vi.fn(async () => []),
  getWeapons: vi.fn(async () => []),
  getRules: vi.fn(async () => []),
  getCreatures: vi.fn(async () => []),
  getBackgrounds: vi.fn(async () => []),
}));

afterEach(cleanup);

describe("CompendiumModal", () => {
  it("renders nothing while closed", () => {
    render(<CompendiumModal open={false} onClose={vi.fn()} />);
    expect(screen.queryByRole("dialog")).toBeNull();
  });

  it("hosts the browser and closes from every shared Modal dismissal", async () => {
    const onClose = vi.fn();
    render(<CompendiumModal open onClose={onClose} />);

    const dialog = screen.getByRole("dialog", { name: "Compendium" });
    expect(dialog.classList.contains("modal")).toBe(true);
    expect(dialog.classList.contains("modal--xl")).toBe(true);
    expect(screen.getByRole("region", { name: "Compendium" })).toBeTruthy();
    expect(dialog.querySelector(".modal-body.modal-scroll")).toBeTruthy();
    expect(await screen.findByRole("button", { name: "Species" })).toBeTruthy();

    fireEvent.click(screen.getByRole("button", { name: "Close dialog" }));
    fireEvent.keyDown(document, { key: "Escape" });
    const backdrop = document.querySelector(".modal-backdrop") as HTMLElement;
    fireEvent.mouseDown(backdrop);
    fireEvent.click(backdrop);

    expect(onClose).toHaveBeenCalledTimes(3);
  });
});
