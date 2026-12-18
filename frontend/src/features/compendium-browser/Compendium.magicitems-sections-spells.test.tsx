// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import type { MagicItem, Section, Spell } from "../../types";
import { Compendium } from "./Compendium";

const api = vi.hoisted(() => ({
  getMagicItems: vi.fn(),
  getSections: vi.fn(),
  getSpells: vi.fn(),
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

const magicItem: MagicItem = {
  ...catalogBase("cloak-of-protection"),
  name: "Cloak of Protection",
  type: "Wondrous item",
  rarity: "Rare",
  requires_attunement: true,
  attunement_detail: "by a creature",
  description: "You gain a **+1 bonus** to AC and saving throws.",
  residual: { private_note: "do not show magic item residual" },
};

const magicItemWithoutOptionalFacts: MagicItem = {
  ...catalogBase("mundane-charm"),
  name: "Mundane Charm",
  type: null,
  rarity: null,
  requires_attunement: false,
  attunement_detail: null,
  description: "",
};

const section: Section = {
  ...catalogBase("combat"),
  name: "Combat",
  parent: "Playing the Game",
  description: "Combat is an **interaction** between opposing sides.",
  residual: { private_note: "do not show section residual" },
};

const sectionWithoutParent: Section = {
  ...catalogBase("movement"),
  name: "Movement",
  parent: null,
  description: "Movement and position determine where a creature can go.",
};

const spell: Spell = {
  ...catalogBase("fireball"),
  name: "Fireball",
  level: 3,
  school: "Evocation",
  classes: ["Sorcerer", "Wizard"],
  casting_time: "1 action",
  range: 150,
  range_text: "150 feet",
  range_unit: "feet",
  duration: "Instantaneous",
  concentration: false,
  ritual: false,
  verbal: true,
  somatic: true,
  material: true,
  material_specified: "A tiny ball of bat guano and sulfur.",
  saving_throw_ability: "Dexterity",
  attack_roll: false,
  damage_roll: "8d6",
  damage_types: ["fire"],
  description: "A bright streak flashes from your pointing finger.",
  higher_level: "The damage increases by 1d6 for each slot level above 3.",
  residual: { private_note: "do not show spell residual" },
};

const spellWithNumericRange: Spell = {
  ...spell,
  id: "warding-light",
  name: "Warding Light",
  level: 1,
  school: null,
  classes: [],
  range: 30,
  range_text: "",
  range_unit: "ft.",
  duration: "",
  concentration: true,
  ritual: true,
  verbal: false,
  somatic: false,
  material: false,
  material_specified: "",
  saving_throw_ability: null,
  attack_roll: true,
  damage_roll: "",
  damage_types: [],
  description: "",
  higher_level: "",
};

const emptySpell: Spell = {
  ...spellWithNumericRange,
  id: "quiet-sigil",
  name: "Quiet Sigil",
  level: 0,
  range: null,
  range_text: "Self",
  range_unit: null,
  concentration: false,
  ritual: false,
  attack_roll: false,
};

afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});

async function selectEntry(
  domain: "magicitems" | "sections" | "spells",
  entryName: string,
) {
  render(<Compendium initialDomain={domain} />);
  const label =
    domain === "magicitems"
      ? "Magic Items"
      : domain === "sections"
        ? "Sections"
        : "Spells";
  await screen.findByRole("navigation", { name: `${label} entries` });
  fireEvent.click(await screen.findByRole("button", { name: entryName }));
}

describe("CAT-DETAIL-MAGICITEM-01 magic-item detail", () => {
  it("renders item facts and description without exposing residual data", async () => {
    api.getMagicItems.mockResolvedValue([magicItem]);
    await selectEntry("magicitems", "Cloak of Protection");

    const facts = screen.getByRole("group", { name: "Magic item facts" });
    expect(facts.textContent).toContain("TypeWondrous item");
    expect(facts.textContent).toContain("RarityRare");
    expect(facts.textContent).toContain("Requires attunementYes");
    expect(facts.textContent).toContain("Attunement detailby a creature");
    expect(screen.getByText("+1 bonus").tagName).toBe("STRONG");
    expect(document.body.textContent).not.toContain("do not show magic item residual");
  });

  it("renders a false attunement requirement and omits absent optional facts", async () => {
    api.getMagicItems.mockResolvedValue([magicItemWithoutOptionalFacts]);
    await selectEntry("magicitems", "Mundane Charm");

    const facts = screen.getByRole("group", { name: "Magic item facts" });
    expect(facts.textContent).toContain("Requires attunementNo");
    expect(screen.queryByText("Type")).toBeNull();
    expect(screen.queryByText("Rarity")).toBeNull();
    expect(screen.queryByText("Attunement detail")).toBeNull();
    expect(screen.queryByRole("heading", { name: "Description" })).toBeNull();
  });
});

describe("CAT-DETAIL-SECTION-01 section detail", () => {
  it("renders the section parent and rich description", async () => {
    api.getSections.mockResolvedValue([section]);
    await selectEntry("sections", "Combat");

    const facts = screen.getByRole("group", { name: "Section facts" });
    expect(facts.textContent).toContain("ParentPlaying the Game");
    expect(screen.getByText("interaction").tagName).toBe("STRONG");
    expect(document.body.textContent).not.toContain("do not show section residual");
  });

  it("omits a missing parent", async () => {
    api.getSections.mockResolvedValue([sectionWithoutParent]);
    await selectEntry("sections", "Movement");

    expect(screen.queryByText("Parent")).toBeNull();
    expect(screen.getByText("Movement and position determine where a creature can go.")).toBeTruthy();
  });
});

describe("CAT-DETAIL-SPELL-01 spell detail", () => {
  it("renders spell facts, components, outcomes, and both prose sections", async () => {
    api.getSpells.mockResolvedValue([spell]);
    await selectEntry("spells", "Fireball");

    const facts = screen.getByRole("group", { name: "Spell facts" });
    expect(facts.textContent).toContain("Level3");
    expect(facts.textContent).toContain("SchoolEvocation");
    expect(facts.textContent).toContain("ClassesSorcerer, Wizard");
    expect(facts.textContent).toContain("Casting time1 action");
    expect(facts.textContent).toContain("Range150 feet");
    expect(facts.textContent).toContain("DurationInstantaneous");
    expect(facts.textContent).toContain("ConcentrationNo");
    expect(facts.textContent).toContain("RitualNo");
    expect(facts.textContent).toContain("Verbal componentsYes");
    expect(facts.textContent).toContain("Somatic componentsYes");
    expect(facts.textContent).toContain("Material componentsYes");
    expect(facts.textContent).toContain(
      "MaterialA tiny ball of bat guano and sulfur.",
    );
    expect(facts.textContent).toContain("Saving throwDexterity");
    expect(facts.textContent).toContain("Attack rollNo");
    expect(facts.textContent).toContain("Damage8d6");
    expect(facts.textContent).toContain("Damage typesfire");
    expect(screen.getByText("A bright streak flashes from your pointing finger.")).toBeTruthy();
    expect(
      screen.getByText("The damage increases by 1d6 for each slot level above 3."),
    ).toBeTruthy();
    expect(document.body.textContent).not.toContain("do not show spell residual");
  });

  it("uses the numeric range and unit when range text is absent", async () => {
    api.getSpells.mockResolvedValue([spellWithNumericRange]);
    await selectEntry("spells", "Warding Light");

    expect(screen.getByRole("group", { name: "Spell facts" }).textContent).toContain(
      "Range30 ft.",
    );
    const facts = screen.getByRole("group", { name: "Spell facts" });
    expect(facts.textContent).toContain("ConcentrationYes");
    expect(facts.textContent).toContain("RitualYes");
    expect(facts.textContent).toContain("Verbal componentsNo");
    expect(facts.textContent).toContain("Somatic componentsNo");
    expect(facts.textContent).toContain("Material componentsNo");
    expect(facts.textContent).toContain("Attack rollYes");
    expect(facts.textContent).not.toContain("School");
    expect(facts.textContent).not.toContain("Classes");
    expect(facts.textContent).not.toContain("Duration");
    expect(facts.textContent).not.toContain("Saving throw");
    expect(facts.textContent).not.toContain("Damage");
    expect(screen.queryByRole("heading", { name: "Description" })).toBeNull();
    expect(screen.queryByRole("heading", { name: "At higher levels" })).toBeNull();
  });

  it("preserves cantrip level and text range without inventing optional facts", async () => {
    api.getSpells.mockResolvedValue([emptySpell]);
    await selectEntry("spells", "Quiet Sigil");

    const facts = screen.getByRole("group", { name: "Spell facts" });
    expect(facts.textContent).toContain("Level0");
    expect(facts.textContent).toContain("RangeSelf");
    expect(facts.textContent).toContain("ConcentrationNo");
    expect(facts.textContent).toContain("Attack rollNo");
    expect(facts.textContent).not.toContain("undefined");
    expect(facts.textContent).not.toContain("null");
    expect(document.body.textContent).not.toContain("[object Object]");
  });
});
