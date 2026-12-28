// @vitest-environment jsdom
import { act } from "react";
import { createRoot, type Root } from "react-dom/client";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { AboutModal } from "./AboutModal";
import { getAboutMetadata } from "../lib/api";
import type { AboutMetadata } from "../../types";

vi.mock("../lib/api", async () => {
  const actual =
    await vi.importActual<typeof import("../lib/api")>("../lib/api");
  return {
    ...actual,
    getAboutMetadata: vi.fn(),
  };
});

describe("AboutModel", () => {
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
    vi.restoreAllMocks();
    vi.unstubAllGlobals();
  });

  it("exposes the current model metadata contract without the legacy field", () => {
    const legacyFieldIsAbsent: "ollama_model" extends keyof AboutMetadata
      ? false
      : true = true;

    expect(legacyFieldIsAbsent).toBe(true);
  });

  it("renders active and verifier model metadata after opening", async () => {
    vi.mocked(getAboutMetadata).mockResolvedValue({
      application_name: "Vox Magistri",
      application_version: "1.2.3",
      ollama_active_model: "llama-active",
      ollama_verifier_model: "llama-verifier",
      python_version: "3.13.0",
      fastapi_version: "0.115.0",
      pydantic_version: "2.10.0",
      react_version: "18.3.1",
      vite_version: "5.4.11",
    });

    await act(async () => {
      root.render(<AboutModal open onClose={vi.fn()} />);
    });

    expect(getAboutMetadata).toHaveBeenCalledTimes(1);
    expect(container.textContent).toContain("Vox Magistri");
    expect(container.textContent).toContain("1.2.3");
    expect(container.textContent).toContain("Active model");
    expect(container.textContent).toContain("llama-active");
    expect(container.textContent).toContain("Verifier model");
    expect(container.textContent).toContain("llama-verifier");
    expect(container.textContent).toContain("3.13.0");
    expect(container.textContent).toContain("0.115.0");
    expect(container.textContent).toContain("2.10.0");
    expect(container.textContent).toContain("18.3.1");
    expect(container.textContent).toContain("5.4.11");
  });

  it("renders Unavailable for null values and tolerates an empty block", async () => {
    vi.mocked(getAboutMetadata).mockResolvedValue({
      application_name: "Vox Magistri",
      application_version: "1.2.3",
      ollama_active_model: "llama-active",
      ollama_verifier_model: "llama-active",
      python_version: null,
      fastapi_version: null,
      pydantic_version: null,
      react_version: null,
      vite_version: null,
    });

    await act(async () => {
      root.render(<AboutModal open onClose={vi.fn()} />);
    });
    expect(container.textContent?.match(/Unavailable/g)?.length).toBe(5);

    vi.mocked(getAboutMetadata).mockResolvedValue(undefined as never);
    await act(async () => {
      root.render(<AboutModal open={false} onClose={vi.fn()} />);
    });
    await act(async () => {
      root.render(<AboutModal open onClose={vi.fn()} />);
    });
    expect(container.textContent).toContain("Vox Magistri");
  });

  it.each([
    ["incomplete", {
      application_name: "Vox Magistri",
      application_version: "1.2.3",
      ollama_active_model: "llama-active",
      python_version: "3.13.0",
      fastapi_version: "0.115.0",
      pydantic_version: "2.10.0",
      react_version: "18.3.1",
      vite_version: "5.4.11",
    }],
    ["legacy-shaped", {
      application_name: "Vox Magistri",
      application_version: "1.2.3",
      ollama_model: "legacy-model",
      python_version: "3.13.0",
      fastapi_version: "0.115.0",
      pydantic_version: "2.10.0",
      react_version: "18.3.1",
      vite_version: "5.4.11",
    }],
  ])("treats %s model metadata as unavailable", async (_name, metadata) => {
    vi.mocked(getAboutMetadata).mockResolvedValue(metadata as AboutMetadata);

    await act(async () => {
      root.render(<AboutModal open onClose={vi.fn()} />);
    });

    expect(container.textContent).toContain("Metadata unavailable");
    expect(container.querySelector('[aria-label="Unavailable metadata"]')).not.toBeNull();
    expect(container.textContent).not.toContain(
      "ollama_active_model" in metadata ? metadata.ollama_active_model : "legacy-model",
    );
  });

  it("keeps identity and controls usable after failure", async () => {
    vi.mocked(getAboutMetadata).mockRejectedValue(new Error("offline"));
    const onClose = vi.fn();
    await act(async () => {
      root.render(<AboutModal open onClose={onClose} />);
    });

    expect(container.textContent).toContain("Vox Magistri");
    expect(container.textContent).toContain("locally inferred Dungeon Master");
    expect(container.textContent).toContain("Unavailable");
    const close = container.querySelector(
      '[aria-label="Close About Dialog"]',
    ) as HTMLButtonElement;
    close.click();
    expect(onClose).toHaveBeenCalledTimes(1);

    const backdrop = container.querySelector(
      '[role="dialog"]',
    ) as HTMLDivElement;
    backdrop.dispatchEvent(new MouseEvent("click", { bubbles: true }));
  });

  it("the helper calls only the About endpoint and uses JSON errors", async () => {
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(JSON.stringify({ detail: "About unavailable" }), {
        status: 503,
        headers: { "Content-Type": "application/json" },
      }),
    );
    vi.stubGlobal("fetch", fetchMock);
    const { getAboutMetadata: fetchAboutMetadata } =
      await vi.importActual<typeof import("../lib/api")>("../lib/api");

    await expect(fetchAboutMetadata()).rejects.toThrow("About unavailable");
    expect(fetchMock).toHaveBeenCalledWith("/api/v1/about");
  });
});
