// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { Compendium } from "./Compendium";

afterEach(() => {
  cleanup();
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

function armorEntry(id: string, name: string) {
  return {
    id,
    name,
    edition: "5.5e",
    source: "Test",
    publisher: null,
    third_party: false,
    source_key: id,
    category: "heavy",
    ac_base: 18,
    ac_add_dexmod: false,
    ac_cap_dexmod: null,
    grants_stealth_disadvantage: true,
    strength_score_required: 15,
  };
}

describe("Compendium catalog API path", () => {
  it("searches and selects a final-page entry through the real API module", async () => {
    const firstPage = Array.from({ length: 200 }, (_, index) =>
      armorEntry(`armor-${index}`, `Armor ${index}`),
    );
    const lastEntry = armorEntry("plate-armor-final", "Plate Armor Final");
    const fetchMock = vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset: "armor",
        page: 1,
        page_size: 200,
        total: 201,
        next_page: 2,
        entries: firstPage,
      }), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset: "armor",
        page: 2,
        page_size: 200,
        total: 201,
        next_page: null,
        entries: [lastEntry],
      }), { status: 200 }));
    vi.stubGlobal("fetch", fetchMock);

    render(<Compendium initialDomain="armor" />);

    await screen.findByRole("navigation", { name: "Armor entries" });
    fireEvent.change(screen.getByRole("searchbox", { name: "Search armor" }), {
      target: { value: "plate-armor-final" },
    });
    const finalEntry = await screen.findByRole("button", {
      name: "Plate Armor Final",
    });
    fireEvent.click(finalEntry);

    expect(finalEntry.getAttribute("aria-current")).toBe("true");
    expect(fetchMock.mock.calls.map(([url]) => url)).toEqual([
      "/api/v1/reference/armor?page=1&page_size=200",
      "/api/v1/reference/armor?page=2&page_size=200",
    ]);
  });

  it("renders the existing alert and retry state for a failed real API response", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async () => new Response(
        JSON.stringify({ detail: "Armor catalog unavailable" }),
        { status: 503 },
      )),
    );

    render(<Compendium initialDomain="armor" />);

    expect((await screen.findByRole("alert")).textContent).toContain(
      "Armor catalog unavailable",
    );
    expect(screen.getByRole("button", { name: "Retry" })).toBeTruthy();
  });
});
