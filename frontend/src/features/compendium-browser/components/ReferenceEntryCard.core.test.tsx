// @vitest-environment jsdom
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { cleanup, render, screen, within } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import type { ClassCatalogEntry, Species, Weapon } from "../../../types";
import { ReferenceEntryCard } from "./ReferenceEntryCard";

afterEach(cleanup);

const record = {
  edition: "5.5e" as const,
  source: "Rules",
  publisher: "Publisher",
  third_party: false,
  source_key: "fixture",
  document_key: "fixture",
  document_version: null,
};

describe("DETAIL-CORE-01 species semantics", () => {
  it("renders promoted and allowlisted residual facts in labelled semantic sections", () => {
    const species: Species = {
      ...record,
      id: "wood-elf",
      name: "Wood Elf",
      description: "A people of the **deep woods**.",
      creature_type: "Humanoid",
      character_creation_implications:
        "Choose an ability score increase and an elven lineage.",
      residual: {
        is_subspecies: true,
        subspecies_of: "Elf",
        traits: [
          {
            name: "Third",
            order: 3,
            desc: "The final trait.",
            type: "hidden metadata",
          },
          {
            name: "First",
            order: 1,
            desc: "The **first** trait.",
          },
          {
            name: "Second",
            order: null,
            desc: "The stable-source-order trait.",
          },
        ],
        unknown: { not: "for display" },
      },
    };

    render(<ReferenceEntryCard catalog="species" entry={species} />);

    expect(screen.getByText("Species · Subspecies of Elf")).toBeTruthy();
    const description = screen.getByRole("region", { name: "Description" });
    expect(within(description).getByText("deep woods").tagName).toBe("STRONG");

    expect(
      screen
        .getByRole("group", { name: "Species facts" })
        .textContent,
    ).toContain("Creature typeHumanoid");
    expect(
      screen.getByRole("region", { name: "Character creation" }).textContent,
    ).toContain("Choose an ability score increase");

    const traits = screen.getByRole("region", { name: "Traits" });
    const items = within(traits).getAllByRole("listitem");
    expect(items.map((item) => item.textContent?.trim())).toEqual([
      "FirstThe first trait.",
      "ThirdThe final trait.",
      "SecondThe stable-source-order trait.",
    ]);
    expect(traits.textContent).not.toContain("hidden metadata");
    expect(traits.textContent).not.toContain("[object Object]");
  });
});

describe("DETAIL-CORE-02 class semantics", () => {
  it("renders all promoted class fields and rich features in level/name order", () => {
    const classEntry: ClassCatalogEntry = {
      ...record,
      id: "battle-mage",
      name: "Battle Mage",
      description: "A hybrid class.\n\n## Battlefield role\nControl and strike.",
      caster_type: "HALF",
      hit_dice: "D8",
      primary_abilities: ["Intelligence", { name: "Dexterity" }],
      saving_throws: [{ name: "Wisdom" }, "Intelligence"],
      subclass_of: { key: "mage", name: "Mage" },
      features: [
        {
          key: "proficiency-bonus",
          name: "Proficiency Bonus",
          desc: "[Column data]",
          feature_type: "PROFICIENCY_BONUS",
          gained_at: [],
          data_for_class_table: [
            { level: 3, column_value: "+2" },
            { level: 1, column_value: "+2" },
            { level: 2, column_value: "+2" },
            { level: 4, column_value: "+2" },
          ],
        },
        {
          key: "zeta",
          name: "Zeta",
          desc: "A later feature.",
          feature_type: "CLASS_LEVEL_FEATURE",
          gained_at: [{ level: 6, detail: null }],
        },
        {
          key: "beta",
          name: "Beta",
          desc: "Second at **level two**.",
          feature_type: "CLASS_LEVEL_FEATURE",
          gained_at: [{ level: 2, detail: null }],
        },
        {
          key: "alpha",
          name: "Alpha",
          desc: "First with a subheading.\n\n## Tactics\nHold the line.",
          feature_type: "CLASS_LEVEL_FEATURE",
          gained_at: [{ level: 2, detail: null }],
        },
      ],
      residual: { ignored: true },
    };

    render(<ReferenceEntryCard catalog="classes" entry={classEntry} />);

    expect(screen.getByText("Class · Subclass of Mage")).toBeTruthy();
    expect(
      screen.getByRole("region", { name: "Description" }).textContent,
    ).toContain("Battlefield role");
    const facts = screen.getByRole("group", { name: "Class facts" });
    expect(facts.textContent).toContain("Hit dieD8");
    expect(facts.textContent).toContain("Primary abilitiesIntelligence, Dexterity");
    expect(facts.textContent).toContain("Saving throwsWisdom, Intelligence");
    expect(facts.textContent).toContain("SpellcastingHalf");

    const features = screen.getByRole("region", { name: "Class features" });
    const featureNames = within(features)
      .getAllByRole("heading", { level: 5 })
      .map((heading) => heading.textContent);
    expect(featureNames).toEqual([
      "Level 2 · Alpha",
      "Level 2 · Beta",
      "Level 6 · Zeta",
    ]);
    expect(within(features).getByRole("heading", { name: "Tactics" })).toBeTruthy();
    expect(within(features).getByText("level two").tagName).toBe("STRONG");
    expect(features.textContent).not.toContain("[object Object]");

    const progression = screen.getByRole("region", {
      name: "Class progression",
    });
    const table = within(progression).getByRole("table", {
      name: "Class progression",
    });
    expect(within(table).getAllByRole("columnheader").map((cell) => cell.textContent))
      .toEqual(["Level", "Proficiency Bonus"]);
    expect(
      within(table).getAllByRole("row").slice(1).map((row) => row.textContent),
    ).toEqual(["1+2", "2+2", "3+2", "4+2"]);
    expect(progression.textContent).not.toContain("[Column data]");
  });

  it("omits NONE spellcasting", () => {
    render(
      <ReferenceEntryCard
        catalog="classes"
        entry={{
          ...record,
          id: "fighter",
          name: "Fighter",
          description: "",
          caster_type: "NONE",
          hit_dice: "D10",
          primary_abilities: [],
          saving_throws: [],
          subclass_of: null,
          features: [],
        }}
      />,
    );

    expect(screen.queryByText("Spellcasting")).toBeNull();
  });
});

describe("DETAIL-CORE-03 weapon semantics", () => {
  it("renders each retained property with distinct meaning and record detail", () => {
    const weapon: Weapon = {
      ...record,
      id: "war-spear",
      name: "War Spear",
      damage_dice: "1d8",
      damage_type: "Piercing",
      range: 20,
      long_range: 60,
      distance_unit: "feet",
      is_simple: false,
      is_improvised: false,
      properties: ["Thrown", "Versatile", "Legacy name only"],
      residual: {
        properties: [
          {
            property: {
              name: "Thrown",
              type: "Combat",
              desc: "You can throw the weapon.",
            },
            detail: "20/60 feet",
          },
          {
            property: {
              name: "Versatile",
              type: null,
              desc: "Use two hands for more damage.",
            },
            detail: "1d10",
          },
        ],
        ignored: { not: "for display" },
      },
    };

    render(<ReferenceEntryCard catalog="weapons" entry={weapon} />);

    const facts = screen.getByRole("group", { name: "Weapon facts" });
    expect(facts.textContent).toContain("CategoryMartial");
    expect(facts.textContent).toContain("Damage1d8 Piercing");
    expect(facts.textContent).toContain("Range20/60 feet");

    const properties = screen.getByRole("region", { name: "Weapon properties" });
    const thrown = within(properties).getByRole("group", { name: "Thrown" });
    expect(thrown.textContent).toContain("TypeCombat");
    expect(thrown.textContent).toContain("MeaningYou can throw the weapon.");
    expect(thrown.textContent).toContain("Record detail20/60 feet");
    const versatile = within(properties).getByRole("group", { name: "Versatile" });
    expect(versatile.textContent).toContain("MeaningUse two hands for more damage.");
    expect(versatile.textContent).toContain("Record detail1d10");
    expect(versatile.textContent).not.toContain("Type");
    expect(
      within(properties).getByRole("group", { name: "Legacy name only" }),
    ).toBeTruthy();
    expect(properties.textContent).not.toContain("[object Object]");
  });
});

describe("DETAIL-CORE-04 privacy and structural hooks", () => {
  it("keeps the core presenters private and out of the feature barrel", () => {
    const featureRoot = resolve(import.meta.dirname, "..");
    const barrel = readFileSync(resolve(featureRoot, "index.ts"), "utf8");
    const card = readFileSync(
      resolve(featureRoot, "components/ReferenceEntryCard.tsx"),
      "utf8",
    );

    expect(barrel).not.toMatch(/SpeciesDetail|ClassDetail|WeaponDetail/);
    expect(card).toContain("<SpeciesDetail");
    expect(card).toContain("<ClassDetail");
    expect(card).toContain("<WeaponDetail");
  });
});
