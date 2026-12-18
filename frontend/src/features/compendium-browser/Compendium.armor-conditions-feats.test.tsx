// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import type { Armor, Condition, Feat } from "../../types";
import { Compendium } from "./Compendium";

const api = vi.hoisted(() => ({
  getArmor: vi.fn(),
  getConditions: vi.fn(),
  getFeats: vi.fn(),
}));

vi.mock("../../shared/lib/api", () => api);

function catalogBase(id: string) {
  return {
    id,
    name: id,
    edition: "5.5e" as const,
    source: "SRD",
    publisher: null,
    third_party: false,
    source_key: id,
  };
}

const armor: Armor = {
  ...catalogBase("chain-shirt"),
  name: "Chain Shirt",
  category: "medium",
  ac_base: 13,
  ac_add_dexmod: true,
  ac_cap_dexmod: 2,
  grants_stealth_disadvantage: true,
  strength_score_required: 13,
  residual: { private_note: "do not show armor residual" },
};

const armorWithoutOptionalValues: Armor = {
  ...catalogBase("plate"),
  name: "Plate",
  category: "heavy",
  ac_base: 18,
  ac_add_dexmod: false,
  ac_cap_dexmod: null,
  grants_stealth_disadvantage: false,
  strength_score_required: null,
};

const condition: Condition = {
  ...catalogBase("blinded"),
  name: "Blinded",
  description: "A blinded creature can't see.",
};

const emptyCondition: Condition = {
  ...catalogBase("unlisted"),
  name: "Unlisted",
  description: "",
};

const feat: Feat = {
  ...catalogBase("alert"),
  name: "Alert",
  type: "origin",
  prerequisite: "None",
  description: "Always ready for danger.",
  benefits: [
    {
      name: "Initiative",
      desc: "Add your proficiency bonus to initiative.",
      type: "initiative",
    },
  ],
  residual: { private_note: "do not show feat residual" },
};

const featWithoutBenefits: Feat = {
  ...catalogBase("empty-feat"),
  name: "Empty Feat",
  type: null,
  prerequisite: null,
  description: "",
  benefits: [],
};

afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});

async function selectEntry(
  domain: "armor" | "conditions" | "feats",
  name: string,
) {
  render(<Compendium initialDomain={domain} />);
  await screen.findByRole("navigation", {
    name: `${domain === "conditions" ? "Conditions" : domain[0].toUpperCase() + domain.slice(1)} entries`,
  });
  fireEvent.click(await screen.findByRole("button", { name }));
}

describe("CAT-DETAIL-ARMOR-01 armor detail", () => {
  it("renders labeled armor facts without exposing residual data", async () => {
    api.getArmor.mockResolvedValue([armor]);
    await selectEntry("armor", "Chain Shirt");

    expect(screen.getByText("Category")).toBeTruthy();
    expect(screen.getByText("medium")).toBeTruthy();
    expect(screen.getByText("Base AC")).toBeTruthy();
    expect(screen.getAllByText("13")).toHaveLength(2);
    expect(screen.getByText("Add Dexterity modifier")).toBeTruthy();
    expect(screen.getByText("2")).toBeTruthy();
    expect(screen.getByText("Strength requirement")).toBeTruthy();
    expect(screen.getByText("Stealth disadvantage")).toBeTruthy();
    expect(screen.getAllByText("Yes")).toHaveLength(2);
    expect(screen.queryByText("do not show armor residual")).toBeNull();
  });

  it("omits absent optional armor values while retaining explicit false values", async () => {
    api.getArmor.mockResolvedValue([armorWithoutOptionalValues]);
    await selectEntry("armor", "Plate");

    expect(screen.queryByText("Dexterity modifier cap")).toBeNull();
    expect(screen.queryByText("Strength requirement")).toBeNull();
    expect(screen.getAllByText("No")).toHaveLength(2);
  });
});

describe("CAT-DETAIL-CONDITION-01 condition detail", () => {
  it("renders the condition description as readable content", async () => {
    api.getConditions.mockResolvedValue([condition]);
    await selectEntry("conditions", "Blinded");

    expect(screen.getByRole("heading", { name: "Description" })).toBeTruthy();
    expect(screen.getByText("A blinded creature can't see.")).toBeTruthy();
  });

  it("omits an empty condition description", async () => {
    api.getConditions.mockResolvedValue([emptyCondition]);
    await selectEntry("conditions", "Unlisted");

    expect(screen.queryByRole("heading", { name: "Description" })).toBeNull();
  });
});

describe("CAT-DETAIL-FEAT-01 feat detail", () => {
  it("renders feat facts, prose, and named benefits", async () => {
    api.getFeats.mockResolvedValue([feat]);
    await selectEntry("feats", "Alert");

    expect(screen.getByText("Type")).toBeTruthy();
    expect(screen.getByText("origin")).toBeTruthy();
    expect(screen.getByText("Prerequisite")).toBeTruthy();
    expect(screen.getByText("None")).toBeTruthy();
    expect(screen.getByText("Always ready for danger.")).toBeTruthy();
    expect(screen.getByRole("heading", { name: "Initiative" })).toBeTruthy();
    expect(screen.getByText("Add your proficiency bonus to initiative.")).toBeTruthy();
    expect(screen.queryByText("do not show feat residual")).toBeNull();
  });

  it("omits empty feat descriptions and benefit sections", async () => {
    api.getFeats.mockResolvedValue([featWithoutBenefits]);
    await selectEntry("feats", "Empty Feat");

    expect(screen.queryByRole("heading", { name: "Description" })).toBeNull();
    expect(screen.queryByRole("heading", { name: "Feat benefits" })).toBeNull();
  });
});
