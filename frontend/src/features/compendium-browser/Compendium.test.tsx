// @vitest-environment jsdom
import { act, cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import type {
  Background,
  ClassCatalogEntry,
  Creature,
  Rule,
  Species,
  Weapon,
} from "../../types";
import { Compendium } from "./Compendium";
import { COMPENDIUM_DOMAINS } from "./domainRegistry";

const api = vi.hoisted(() => ({
  getSpecies: vi.fn(),
  getClasses: vi.fn(),
  getWeapons: vi.fn(),
  getRules: vi.fn(),
  getCreatures: vi.fn(),
  getBackgrounds: vi.fn(),
  getArmor: vi.fn(),
  getConditions: vi.fn(),
  getFeats: vi.fn(),
  getMagicItems: vi.fn(),
  getSections: vi.fn(),
  getSpells: vi.fn(),
  getCreatureNarrative: vi.fn(),
}));

vi.mock("../../shared/lib/api", () => api);

const species: Species = {
  id: "elf",
  name: "Elf",
  edition: "5.5e",
  source: "SRD",
  publisher: "Publisher",
  third_party: false,
  source_key: "elf",
  document_key: "srd-2024",
  document_version: null,
  description: "A long-lived people.",
  residual: {
    traits: [{ name: "Fey Ancestry", desc: "Choose Fey Ancestry." }],
  },
};
const legacySpecies: Species = {
  ...species,
  id: "human",
  name: "Human",
  edition: "5e",
};
const classEntry: ClassCatalogEntry = {
  id: "fighter",
  name: "Fighter",
  edition: "5.5e",
  source: "SRD",
  publisher: "Publisher",
  third_party: false,
  source_key: "fighter",
  document_key: "srd-2024",
  document_version: null,
  caster_type: "NONE",
  description: "",
  hit_dice: "D10",
  primary_abilities: [],
  saving_throws: [],
  subclass_of: null,
  features: [],
};
const weapon: Weapon = {
  id: "longsword",
  name: "Longsword",
  edition: "5.5e",
  source: "SRD",
  publisher: "Publisher",
  third_party: false,
  source_key: "longsword",
  document_key: "srd-2024",
  document_version: null,
  damage_dice: "1d8",
  damage_type: "slashing",
  properties: ["versatile"],
  range: 5,
  long_range: 5,
  distance_unit: "ft",
  is_simple: false,
  is_improvised: false,
};
const rule: Rule = {
  id: "grappled",
  name: "Grappled",
  edition: "5.5e",
  source: "SRD",
  publisher: "Publisher",
  third_party: false,
  source_key: "grappled",
  description: "A grappled creature has speed zero.",
  vector: [],
};
const creature: Creature = {
  id: "goblin",
  name: "Goblin",
  edition: "5.5e",
  source: "SRD",
  publisher: "Publisher",
  third_party: false,
  source_key: "goblin",
  size: "Small",
  type: "humanoid",
  alignment: "neutral evil",
  armor_class: 15,
  armor_detail: "leather armor",
  hit_points: 7,
  hit_dice: "2d6",
  speed: { walk: 30 },
  ability_scores: {
    strength: 8,
    dexterity: 14,
    constitution: 10,
    intelligence: 10,
    wisdom: 8,
    charisma: 8,
  },
  saving_throws: {},
  skill_bonuses: {},
  damage_vulnerabilities: "",
  damage_resistances: "",
  damage_immunities: "",
  condition_immunities: "",
  passive_perception: 9,
  senses: { darkvision: 60 },
  languages: "Common, Goblin",
  cr: 0.25,
  experience_points: 50,
  traits: [],
  actions: [],
  bonus_actions: [],
  reactions: [],
  legendary_actions: [],
};
const background: Background = {
  id: "temple-acolyte",
  source_key: "acolyte",
  name: "Acolyte",
  edition: "5.5e",
  source: "SRD",
  publisher: "Publisher",
  third_party: false,
  description: "A temple attendant.",
  benefits: [{ name: "Shelter", description: "Find sanctuary.", type: "feature" }],
};

beforeEach(() => {
  api.getCreatureNarrative.mockReset();
  api.getCreatureNarrative.mockResolvedValue({
    debug_enabled: false,
    id: "goblin",
    name: "Goblin",
    source_key: "goblin",
    source: "SRD",
    publisher: "Publisher",
    document_key: "srd",
    document_version: "1",
    state: "unavailable",
    reason: "No narrative mapping.",
    evidence: {},
  });
});

afterEach(() => {
  cleanup();
  vi.restoreAllMocks();
  vi.clearAllMocks();
});

async function openSpecies() {
  api.getSpecies.mockResolvedValue([species, legacySpecies]);
  render(<Compendium initialDomain="species" />);
  await screen.findByRole("navigation", { name: "Species entries" });
}

const currentElf: Species = {
  ...species,
  id: "elf-current",
  name: "Elf",
  source: "5e 2024 Rules",
  document_key: "srd-2024",
  source_key: "srd-2024_elf",
  description: "Current elf text.",
};
const legacyElf: Species = {
  ...species,
  id: "elf-legacy",
  name: "Elf",
  edition: "5e",
  source: "5e 2014 Rules",
  document_key: "srd-2014",
  source_key: "srd_elf",
  description: "Legacy elf text.",
};

async function openLogicalElf() {
  api.getSpecies.mockResolvedValue([legacyElf, currentElf]);
  render(<Compendium initialDomain="species" />);
  await screen.findByRole("navigation", { name: "Species entries" });
  await act(async () => {}); // let the load effects finish before clicking
}

function stubNavigatorVisible(visible: boolean) {
  vi.spyOn(HTMLElement.prototype, "getClientRects").mockImplementation(function () {
    const paneNav = this.getAttribute?.("aria-label")?.endsWith(" entries");
    return (paneNav && !visible ? [] : [
      { width: 1 } as DOMRect,
    ]) as unknown as DOMRectList;
  });
}

describe("EDITION-01 logical navigator projection", () => {
  it("renders one logical row while raw search and source filtering retain identity", async () => {
    await openLogicalElf();

    expect(screen.getByRole("button", { name: /^5\.5e \(1\)$/i })).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    const logicalElf = screen.getByRole("button", { name: /^Elf$/i });
    expect(screen.getAllByRole("button", { name: /^Elf$/i })).toHaveLength(1);
    fireEvent.click(logicalElf);

    fireEvent.change(screen.getByRole("searchbox", { name: "Search species" }), {
      target: { value: "elf-legacy" },
    });
    const searchedElf = screen.getByRole("button", { name: /^Elf$/i });
    expect(screen.getAllByRole("button", { name: /^Elf$/i })).toHaveLength(1);
    expect(searchedElf.getAttribute("aria-current")).toBe("true");

    fireEvent.change(screen.getByRole("searchbox", { name: "Search species" }), {
      target: { value: "" },
    });
    fireEvent.change(screen.getByRole("combobox", { name: "Filter by source" }), {
      target: { value: "5e 2014 Rules" },
    });
    expect(screen.getAllByRole("button", { name: /^Elf$/i })).toHaveLength(1);
    expect(screen.getByRole("button", { name: /^Elf$/i }).getAttribute("aria-current"))
      .toBe("true");
  });
});

describe("EDITION-02 edition switching", () => {
  it("switches exact raw details in one logical item without refetching", async () => {
    await openLogicalElf();
    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    const logicalElf = screen.getByRole("button", { name: /^Elf$/i });
    fireEvent.click(logicalElf);

    expect(screen.getByRole("heading", { name: "Elf" })).toBeTruthy();
    expect(screen.getByText("Current elf text.")).toBeTruthy();
    const editions = screen.getByRole("group", { name: "Edition" });
    const current = within(editions).getByRole("radio", { name: "5.5e" }) as HTMLInputElement;
    const legacy = within(editions).getByRole("radio", { name: "5e" }) as HTMLInputElement;
    expect(current.checked).toBe(true);
    expect(legacy.checked).toBe(false);

    fireEvent.click(legacy);

    expect(screen.getByRole("region", { name: "Entry detail" })).toBeTruthy();
    expect(logicalElf.getAttribute("aria-current")).toBe("true");
    expect(current.checked).toBe(false);
    expect(legacy.checked).toBe(true);
    expect(screen.getByText("Legacy elf text.")).toBeTruthy();
    expect(screen.queryByText("Current elf text.")).toBeNull();
    expect(api.getSpecies).toHaveBeenCalledTimes(1);
  });
});

describe("EDITION-03 edition control lifecycle", () => {
  it("hides for one variant and preserves narrow-pane focus and Back selection", async () => {
    stubNavigatorVisible(false);
    await openLogicalElf();
    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    const logicalElf = screen.getByRole("button", { name: /^Elf$/i });
    fireEvent.click(logicalElf);
    const heading = screen.getByRole("heading", { name: "Elf" });
    await waitFor(() => expect(document.activeElement).toBe(heading));

    fireEvent.click(screen.getByRole("radio", { name: "5e" }));
    expect(screen.getByRole("heading", { name: "Elf" })).toBe(heading);
    expect(
      screen.getByRole("region", { name: "Entry detail" })
        .closest("[data-pane]")
        ?.getAttribute("data-pane"),
    ).toBe("detail");
    fireEvent.click(screen.getByRole("button", { name: "Back to species list" }));
    await waitFor(() => expect(document.activeElement).toBe(logicalElf));

    cleanup();
    api.getSpecies.mockResolvedValue([currentElf]);
    render(<Compendium initialDomain="species" />);
    await screen.findByRole("navigation", { name: "Species entries" });
    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    fireEvent.click(screen.getByRole("button", { name: /^Elf$/i }));
    expect(screen.queryByRole("group", { name: "Edition" })).toBeNull();
  });
});

describe("EDITION-04 existing domain and detail state contracts", () => {
  it("keeps creature detail-tab state without refetching on edition change", async () => {
    const currentGoblin: Creature = {
      ...creature,
      id: "goblin-current",
      source: "5e 2024 Rules",
      document_key: "srd-2024",
      source_key: "srd-2024_goblin",
    };
    const legacyGoblin: Creature = {
      ...creature,
      id: "goblin-legacy",
      edition: "5e",
      source: "5e 2014 Rules",
      document_key: "srd-2014",
      source_key: "srd_goblin",
    };
    api.getCreatures.mockResolvedValue([legacyGoblin, currentGoblin]);
    render(<Compendium initialDomain="creatures" />);
    await screen.findByRole("navigation", { name: "Creatures entries" });
    fireEvent.click(screen.getByRole("button", { expanded: false }));
    fireEvent.click(screen.getByRole("button", { name: /Goblin.*CR 0.25, Small/i }));
    fireEvent.click(screen.getByRole("tab", { name: "AI narrative" }));
    await screen.findByText("No narrative mapping.");
    expect(api.getCreatureNarrative).toHaveBeenCalledTimes(1);
    expect(api.getCreatureNarrative).toHaveBeenLastCalledWith(currentGoblin.id);

    fireEvent.click(screen.getByRole("radio", { name: "5e" }));

    expect(screen.getByRole("tab", { name: "AI narrative" }).getAttribute("aria-selected"))
      .toBe("true");
    expect(api.getCreatures).toHaveBeenCalledTimes(1);
    expect(api.getCreatureNarrative).toHaveBeenCalledTimes(1);
    expect(api.getCreatureNarrative).toHaveBeenLastCalledWith(currentGoblin.id);
  });
});

describe("NAV-SEM-01 disclosure navigator semantics", () => {
  it("uses named nested disclosure navigation without tree roles", async () => {
    await openSpecies();

    const current = screen.getByRole("button", { name: /^5\.5e \(1\)$/i });
    const legacy = screen.getByRole("button", { name: /^5e \(1\)$/i });
    expect(current.getAttribute("aria-expanded")).toBe("false");
    expect(legacy.getAttribute("aria-expanded")).toBe("false");
    expect(screen.queryByRole("button", { name: /^Elf$/i })).toBeNull();
    expect(screen.queryAllByRole("tree")).toHaveLength(0);
    expect(screen.queryAllByRole("treeitem")).toHaveLength(0);

    fireEvent.click(current);
    expect(current.getAttribute("aria-expanded")).toBe("true");
    expect(screen.getByRole("button", { name: /^Elf$/i })).toBeTruthy();
    fireEvent.click(current);
    expect(screen.queryByRole("button", { name: /^Elf$/i })).toBeNull();
  });
});

describe("NAV-SEL-01 navigator selection", () => {
  it("shows a placeholder, selects one entry, and presents its facts", async () => {
    await openSpecies();
    expect(screen.getByText("Select an entry to see its details.")).toBeTruthy();

    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    const elf = screen.getByRole("button", { name: /^Elf$/i });
    fireEvent.click(elf);

    expect(elf.getAttribute("aria-current")).toBe("true");
    expect(screen.getByRole("region", { name: "Entry detail" })).toBeTruthy();
    expect(screen.getByRole("heading", { name: "Elf" })).toBeTruthy();
    expect(screen.getByText("Choose Fey Ancestry.")).toBeTruthy();
  });
});

describe("NAV-SRCH-01 search and status", () => {
  it("expands matching groups, reports matches, and collapses after clearing", async () => {
    await openSpecies();
    const search = screen.getByRole("searchbox", { name: "Search species" });

    fireEvent.change(search, { target: { value: "elf" } });
    expect(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }).getAttribute("aria-expanded")).toBe("true");
    expect(screen.queryByRole("button", { name: /^5e \(1\)$/i })).toBeNull();
    expect(screen.getByRole("status").textContent).toBe("Showing 1 of 2 species.");

    fireEvent.change(search, { target: { value: "missing" } });
    expect(screen.getByRole("status").textContent).toBe("No species match.");

    fireEvent.change(search, { target: { value: "" } });
    expect(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }).getAttribute("aria-expanded")).toBe("false");

    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    fireEvent.click(screen.getByRole("button", { name: /^Elf$/i }));
    fireEvent.change(search, { target: { value: "human" } });
    fireEvent.change(search, { target: { value: "" } });
    expect(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }).getAttribute("aria-expanded")).toBe("true");
    expect(screen.getByRole("button", { name: /^5e \(1\)$/i }).getAttribute("aria-expanded")).toBe("false");
  });

  it("distinguishes an empty catalog from no matches", async () => {
    api.getSpecies.mockResolvedValue([]);
    render(<Compendium initialDomain="species" />);
    await waitFor(() =>
      expect(screen.getByRole("status").textContent).toBe(
        "No species available.",
      ),
    );
  });
});

describe("NAV-DOM-01 domain and request behavior", () => {
  it("keeps all six semantic presenters behind the existing domain navigator", async () => {
    api.getRules.mockResolvedValue([rule]);
    api.getCreatures.mockResolvedValue([creature]);
    api.getBackgrounds.mockResolvedValue([background]);
    render(<Compendium initialDomain="rules" />);

    const tabs = screen.getByRole("navigation", { name: "Compendium domains" });
    expect(within(tabs).getAllByRole("button").map((button) => button.textContent).slice(0, 6))
      .toEqual(["Species", "Classes", "Weapons", "Rules", "Creatures", "Backgrounds"]);

    await screen.findByRole("navigation", { name: "Rules entries" });
    for (const [domain, entryName, detailText] of [
      ["rules", /Grappled.*SRD/i, "A grappled creature has speed zero."],
      ["creatures", /Goblin.*CR 0.25, Small/i, "Humanoid"],
      ["backgrounds", /Acolyte.*SRD/i, "A temple attendant."],
    ] as const) {
      if (domain !== "rules") {
        fireEvent.click(screen.getByRole("button", {
          name: domain === "creatures" ? "Creatures" : "Backgrounds",
        }));
        await screen.findByRole("navigation", {
          name: `${domain === "creatures" ? "Creatures" : "Backgrounds"} entries`,
        });
      }
      const group = screen.queryByRole("button", { expanded: false });
      if (group) fireEvent.click(group);
      fireEvent.click(screen.getByRole("button", { name: entryName }));
      expect(screen.getByRole("region", { name: "Entry detail" })).toBeTruthy();
      expect(screen.getAllByText(new RegExp(detailText, "i")).length).toBeGreaterThan(0);
    }
  });

  it("registers twelve domains and loads only the selected catalog", async () => {
    expect(COMPENDIUM_DOMAINS.map(({ key }) => key)).toEqual([
      "species",
      "classes",
      "weapons",
      "rules",
      "creatures",
      "backgrounds",
      "armor",
      "conditions",
      "feats",
      "magicitems",
      "sections",
      "spells",
    ]);
    expect(COMPENDIUM_DOMAINS.map(({ label }) => label)).toEqual([
      "Species",
      "Classes",
      "Weapons",
      "Rules",
      "Creatures",
      "Backgrounds",
      "Armor",
      "Conditions",
      "Feats",
      "Magic Items",
      "Sections",
      "Spells",
    ]);
    api.getWeapons.mockResolvedValue([weapon]);
    render(<Compendium initialDomain="weapons" />);

    await screen.findByRole("navigation", { name: "Weapons entries" });
    fireEvent.click(screen.getByRole("button", { name: /Slashing.*1/i }));
    fireEvent.click(screen.getByRole("button", { name: /Longsword.*1d8, slashing/i }));
    expect(screen.getByRole("heading", { name: "Longsword" })).toBeTruthy();
    expect(api.getSpecies).not.toHaveBeenCalled();
    expect(api.getClasses).not.toHaveBeenCalled();
  });

  it.each([
    ["armor", "Armor", "getArmor", "plate-armor", "Plate Armor"],
    ["conditions", "Conditions", "getConditions", "blinded", "Blinded"],
    ["feats", "Feats", "getFeats", "alert", "Alert"],
    ["magicitems", "Magic Items", "getMagicItems", "bag-of-holding", "Bag of Holding"],
    ["sections", "Sections", "getSections", "combat", "Combat"],
    ["spells", "Spells", "getSpells", "fireball", "Fireball"],
  ] as const)(
    "loads, searches, selects, and retries the %s domain",
    async (domain, label, loaderName, id, name) => {
      const loader = api[loaderName];
      loader.mockRejectedValueOnce(new Error(`${label} unavailable`));
      render(<Compendium initialDomain={domain} />);

      const domainButton = await screen.findByRole("button", { name: label });
      expect(domainButton.getAttribute("aria-pressed")).toBe("true");
      expect((await screen.findByRole("alert")).textContent).toContain(
        `${label} unavailable`,
      );
      expect(api.getSpecies).not.toHaveBeenCalled();
      expect(api.getClasses).not.toHaveBeenCalled();
      expect(api.getWeapons).not.toHaveBeenCalled();
      expect(api.getRules).not.toHaveBeenCalled();
      expect(api.getCreatures).not.toHaveBeenCalled();
      expect(api.getBackgrounds).not.toHaveBeenCalled();

      loader.mockResolvedValueOnce([{ id, name }]);
      fireEvent.click(screen.getByRole("button", { name: "Retry" }));
      await screen.findByRole("navigation", { name: `${label} entries` });
      const search = screen.getByRole("searchbox", { name: `Search ${domain}` });
      fireEvent.change(search, { target: { value: id } });
      const entry = await screen.findByRole("button", { name });
      fireEvent.click(entry);

      expect(entry.getAttribute("aria-current")).toBe("true");
      expect(loader).toHaveBeenCalledTimes(2);
      expect(screen.getByRole("region", { name: "Entry detail" })).toBeTruthy();
    },
  );

  it("loads narrative only from the creature AI tab and clears it with domain changes", async () => {
    api.getCreatures.mockResolvedValue([creature]);
    api.getRules.mockResolvedValue([rule]);
    api.getCreatureNarrative.mockResolvedValue({
      debug_enabled: false,
      id: "goblin",
      name: "Goblin",
      source_key: "goblin",
      source: "SRD",
      publisher: "Publisher",
      document_key: "srd",
      document_version: "1",
      state: "unavailable",
      reason: "No narrative mapping.",
      evidence: {},
    });
    render(<Compendium initialDomain="creatures" />);
    await screen.findByRole("navigation", { name: "Creatures entries" });
    expect(api.getCreatureNarrative).not.toHaveBeenCalled();

    fireEvent.click(screen.getByRole("button", { expanded: false }));
    fireEvent.click(screen.getByRole("button", { name: /Goblin.*CR 0.25, Small/i }));
    expect(api.getCreatureNarrative).not.toHaveBeenCalled();
    fireEvent.click(screen.getByRole("tab", { name: "AI narrative" }));
    expect(await screen.findByText("No narrative mapping.")).toBeTruthy();
    expect(api.getCreatureNarrative).toHaveBeenCalledTimes(1);

    fireEvent.click(screen.getByRole("button", { name: "Rules" }));
    await screen.findByRole("navigation", { name: "Rules entries" });
    expect(screen.queryByText("No narrative mapping.")).toBeNull();
    expect(api.getCreatureNarrative).toHaveBeenCalledTimes(1);
  });

  it("clears selection, expansion, and detail on a domain change", async () => {
    api.getSpecies.mockResolvedValue([species]);
    api.getClasses.mockResolvedValue([classEntry]);
    render(<Compendium />);
    await screen.findByRole("navigation", { name: "Species entries" });
    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    fireEvent.click(screen.getByRole("button", { name: /^Elf$/i }));

    fireEvent.click(screen.getByRole("button", { name: "Classes" }));
    await screen.findByRole("navigation", { name: "Classes entries" });
    expect(screen.getByText("Select an entry to see its details.")).toBeTruthy();
    expect(screen.getByRole("button", { name: /Fighter.*1/i }).getAttribute("aria-expanded")).toBe("false");
  });

  it("shows loading, retries failures, and ignores stale domain requests", async () => {
    let resolveSpecies!: (value: Species[]) => void;
    const speciesRequest = new Promise<Species[]>((resolve) => {
      resolveSpecies = resolve;
    });
    api.getSpecies
      .mockReturnValueOnce(speciesRequest)
      .mockRejectedValueOnce(new Error("Catalog unavailable"));
    api.getClasses.mockResolvedValue([classEntry]);

    render(<Compendium />);
    expect(screen.getByRole("status").textContent).toContain("Loading species");
    fireEvent.click(screen.getByRole("button", { name: "Classes" }));
    await screen.findByRole("navigation", { name: "Classes entries" });
    resolveSpecies([species]);
    await waitFor(() => expect(screen.queryByRole("navigation", { name: "Species entries" })).toBeNull());

    fireEvent.click(screen.getByRole("button", { name: "Species" }));
    expect((await screen.findByRole("alert")).textContent).toContain("Catalog unavailable");
    api.getSpecies.mockResolvedValueOnce([species]);
    fireEvent.click(screen.getByRole("button", { name: "Retry" }));
    expect(await screen.findByRole("navigation", { name: "Species entries" })).toBeTruthy();
  });

  it.each([
    ["species", [species], /Elf/i, "Choose Fey Ancestry."],
    ["classes", [classEntry], /Fighter.*Hit die: D10/i, "D10"],
    ["weapons", [weapon], /Longsword.*1d8, slashing/i, "1d8"],
    ["rules", [rule], /Grappled.*SRD/i, "A grappled creature has speed zero."],
    ["creatures", [creature], /Goblin.*CR 0.25, Small/i, "CR 0.25"],
    ["backgrounds", [background], /Acolyte.*SRD/i, "A temple attendant."],
  ] as const)("preserves truthful %s detail after dispatch changes", async (domain, entries, entryName, fact) => {
    api[`get${domain[0].toUpperCase()}${domain.slice(1)}` as keyof typeof api].mockResolvedValue(entries);
    render(<Compendium initialDomain={domain} />);
    await screen.findByRole("navigation");
    const group = screen.queryByRole("button", { expanded: false });
    if (group) fireEvent.click(group);
    fireEvent.click(screen.getByRole("button", { name: entryName }));
    expect(screen.getAllByText(new RegExp(fact.replace(".", "\\."))).length).toBeGreaterThan(0);
  });
});

describe("NAV-PANE-01 responsive pane focus flow", () => {
  it("focuses detail on a hidden narrow navigator and Back restores entry focus", async () => {
    stubNavigatorVisible(false);
    await openSpecies();
    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    const entry = screen.getByRole("button", { name: /^Elf$/i });
    entry.focus();
    fireEvent.click(entry);

    const heading = screen.getByRole("heading", { name: "Elf" });
    await waitFor(() => expect(document.activeElement).toBe(heading));
    expect(screen.getByRole("region", { name: "Entry detail" }).closest("[data-pane]")?.getAttribute("data-pane")).toBe("detail");

    fireEvent.click(screen.getByRole("button", { name: "Back to species list" }));
    expect(screen.getByRole("navigation", { name: "Species entries" }).closest("[data-pane]")?.getAttribute("data-pane")).toBe("list");
    expect(document.activeElement).toBe(entry);
  });

  it("keeps focus on the entry when the navigator remains visible", async () => {
    stubNavigatorVisible(true);
    await openSpecies();
    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    const entry = screen.getByRole("button", { name: /^Elf$/i });
    entry.focus();
    fireEvent.click(entry);
    await waitFor(() => expect(document.activeElement).toBe(entry));
  });

  it("restores an entry removed by filtering when Back returns to the list", async () => {
    stubNavigatorVisible(false);
    await openSpecies();
    fireEvent.click(screen.getByRole("button", { name: /^5\.5e \(1\)$/i }));
    fireEvent.click(screen.getByRole("button", { name: /^Elf$/i }));

    fireEvent.change(screen.getByRole("searchbox", { name: "Search species" }), {
      target: { value: "missing" },
    });
    fireEvent.click(screen.getByRole("button", { name: "Back to species list" }));

    expect(
      (screen.getByRole("searchbox", { name: "Search species" }) as HTMLInputElement)
        .value,
    ).toBe("");
    await waitFor(() =>
      expect(document.activeElement).toBe(
        screen.getByRole("button", { name: /^Elf$/i }),
      ),
    );
  });
});
