// @vitest-environment jsdom
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { cleanup, render, screen, within } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import type { Background, Creature, Rule } from "../../../types";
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

describe("DETAIL-EXT-01 rule semantics", () => {
  it("renders rich Markdown without ordering or provenance residual", () => {
    const rule: Rule = {
      ...record,
      id: "movement",
      name: "Movement",
      description:
        "## Travel pace\n\n- Walk\n- March\n\n| Pace | Distance |\n| --- | ---: |\n| Fast | 4 miles |",
      vector: [],
      residual: {
        order: 12,
        document: { key: "ordering-only" },
        unknown: "not for display",
      },
    };

    render(<ReferenceEntryCard catalog="rules" entry={rule} />);

    const description = screen.getByRole("region", { name: "Description" });
    expect(
      within(description).getByRole("heading", { name: "Travel pace" }),
    ).toBeTruthy();
    expect(within(description).getAllByRole("listitem")).toHaveLength(2);
    expect(within(description).getByRole("table")).toBeTruthy();
    expect(description.textContent).not.toContain("ordering-only");
    expect(description.textContent).not.toContain("[object Object]");
    expect(document.body.textContent).not.toContain("not for display");
  });
});

describe("DETAIL-EXT-02 and DETAIL-EXT-03 creature semantics", () => {
  it("renders the complete promoted stat block and only reviewed residual fields", () => {
    const unknownAttackFields = {
      unknown_attack_fact: "hidden attack metadata",
    };
    const unknownActionFields = {
      crossreferences: { to: ["ignored"] },
      action_type: "ACTION",
    };
    const creature: Creature = {
      ...record,
      id: "night-prowler",
      name: "Night Prowler",
      size: "Medium",
      type: "Monstrosity",
      alignment: "neutral",
      armor_class: 16,
      armor_detail: "natural armor",
      hit_points: 76,
      hit_dice: "9d8 + 36",
      speed: { walk: 40, climb: 30 },
      ability_scores: {
        strength: 18,
        dexterity: 16,
        constitution: 19,
        intelligence: 7,
        wisdom: 14,
        charisma: 8,
      },
      saving_throws: { dexterity: 6, wisdom: 5 },
      skill_bonuses: { perception: 8, stealth: 6 },
      damage_vulnerabilities: "radiant",
      damage_resistances: "cold",
      damage_immunities: "poison",
      condition_immunities: "charmed, poisoned",
      passive_perception: 18,
      senses: { darkvision: 60 },
      languages: "understands Common but cannot speak",
      cr: 6,
      experience_points: 2300,
      traits: [
        {
          name: "Keen Senses",
          desc: "Advantage on **Perception** checks.",
          usage: "At will",
        },
      ],
      actions: [
        {
          name: "Bite",
          desc: "A vicious bite.",
          usage: "1/turn",
        },
        { name: "Multiattack", desc: "The prowler attacks twice." },
      ],
      bonus_actions: [
        { name: "Fade", desc: "The prowler hides.", usage: "Recharge 5-6" },
      ],
      reactions: [{ name: "Parry", desc: "Add 2 to AC." }],
      legendary_actions: [
        {
          name: "Shadow Step",
          desc: "The prowler teleports.",
          cost: 2,
          usage: "1/round",
        },
      ],
      residual: {
        initiative_bonus: 3,
        modifiers: {
          strength: 4,
          dexterity: 3,
          constitution: 4,
          intelligence: -2,
          wisdom: 2,
          charisma: -1,
        },
        category: "Monsters",
        environments: [
          { key: "forest", name: "Forest" },
          { key: "ruins", name: "Ruins" },
        ],
        normal_sight_range: 5280,
        blindsight_range: 10,
        darkvision_range: 60,
        tremorsense_range: 20,
        truesight_range: 30,
        actions: [
          {
            name: "Bite",
            ...unknownActionFields,
            attacks: [
              {
                name: "Bite attack",
                attack_type: "WEAPON",
                to_hit_mod: 7,
                reach: 5,
                range: 20,
                long_range: 60,
                distance_unit: "feet",
                damage_die_count: 2,
                damage_die_type: "D6",
                damage_bonus: 4,
                damage_type: { key: "piercing", name: "Piercing" },
                extra_damage_die_count: 1,
                extra_damage_die_type: "D8",
                extra_damage_bonus: 2,
                extra_damage_type: { key: "cold", name: "Cold" },
                target_creature_only: true,
                ...unknownAttackFields,
              },
            ],
          },
        ],
        unknown: { secret: "hidden residual metadata" },
        proficiency_bonus: 9,
      },
    };

    render(<ReferenceEntryCard catalog="creatures" entry={creature} />);

    expect(screen.getByText("Creature · Medium Monstrosity")).toBeTruthy();
    const facts = screen.getByRole("group", { name: "Creature facts" });
    expect(facts.textContent).toContain("Armor class16 (natural armor)");
    expect(facts.textContent).toContain("Hit points76 (9d8 + 36)");
    expect(facts.textContent).toContain("Alignmentneutral");
    expect(facts.textContent).toContain("Initiative+3");
    expect(facts.textContent).toContain("SpeedWalk 40 ft., Climb 30 ft.");
    expect(facts.textContent).toContain("CategoryMonsters");
    expect(facts.textContent).toContain("Challenge rating6");
    expect(facts.textContent).toContain("Experience points2,300 XP");
    expect(facts.textContent).toContain("EnvironmentsForest, Ruins");

    const abilities = screen.getByRole("group", { name: "Ability scores" });
    for (const text of [
      "STR18 (+4)",
      "DEX16 (+3)",
      "CON19 (+4)",
      "INT7 (-2)",
      "WIS14 (+2)",
      "CHA8 (-1)",
    ]) {
      expect(abilities.textContent).toContain(text);
    }

    const proficiencies = screen.getByRole("group", {
      name: "Proficiencies and defenses",
    });
    expect(proficiencies.textContent).toContain("Saving throwsDex +6, Wis +5");
    expect(proficiencies.textContent).toContain("SkillsPerception +8, Stealth +6");
    expect(proficiencies.textContent).toContain("Damage vulnerabilitiesRadiant");
    expect(proficiencies.textContent).toContain("Damage resistancesCold");
    expect(proficiencies.textContent).toContain("Damage immunitiesPoison");
    expect(proficiencies.textContent).toContain(
      "Condition immunitiesCharmed, poisoned",
    );

    const senses = screen.getByRole("group", { name: "Senses and languages" });
    expect(senses.textContent).toContain("Passive perception18");
    expect(senses.textContent).toContain("SensesNormal 5,280 ft., Blindsight 10 ft., Darkvision 60 ft., Tremorsense 20 ft., Truesight 30 ft.");
    expect(senses.textContent).toContain(
      "Languagesunderstands Common but cannot speak",
    );
    expect(senses.textContent?.match(/Darkvision 60 ft\./g)).toHaveLength(1);

    for (const [regionName, itemName] of [
      ["Traits", "Keen Senses"],
      ["Actions", "Bite"],
      ["Bonus actions", "Fade"],
      ["Reactions", "Parry"],
      ["Legendary actions", "Shadow Step"],
    ]) {
      const region = screen.getByRole("region", { name: regionName });
      expect(within(region).getByRole("heading", { name: itemName })).toBeTruthy();
    }
    expect(screen.getByText("Perception").tagName).toBe("STRONG");
    expect(screen.getByText("At will")).toBeTruthy();
    expect(screen.getByText("Costs 2 legendary actions")).toBeTruthy();

    const bite = screen.getByRole("region", { name: "Bite attack" });
    expect(bite.textContent).toContain("Weapon");
    expect(bite.textContent).toContain("To hit+7");
    expect(bite.textContent).toContain("Reach5 feet");
    expect(bite.textContent).toContain("Range20/60 feet");
    expect(bite.textContent).toContain("Damage2d6 + 4 Piercing");
    expect(bite.textContent).toContain("Extra damage1d8 + 2 Cold");
    expect(bite.textContent).toContain("Target limitationCreatures only");
    expect(bite.textContent).not.toContain("hidden attack metadata");

    expect(document.body.textContent).not.toContain("hidden residual metadata");
    expect(document.body.textContent).not.toContain("[object Object]");
    expect(document.body.textContent).not.toContain("proficiency_bonus");
  });

  it("handles absent optional residual values without emitting empty facts", () => {
    const creature: Creature = {
      ...record,
      id: "empty-creature",
      name: "Empty Creature",
      size: "",
      type: "",
      alignment: "",
      armor_class: null,
      armor_detail: "",
      hit_points: null,
      hit_dice: "",
      speed: {},
      ability_scores: {
        strength: 10,
        dexterity: 10,
        constitution: 10,
        intelligence: 10,
        wisdom: 10,
        charisma: 10,
      },
      saving_throws: {},
      skill_bonuses: {},
      damage_vulnerabilities: "",
      damage_resistances: "",
      damage_immunities: "",
      condition_immunities: "",
      passive_perception: null,
      senses: {},
      languages: "",
      cr: 0,
      experience_points: null,
      traits: [],
      actions: [],
      bonus_actions: [],
      reactions: [],
      legendary_actions: [],
      residual: {},
    };

    render(<ReferenceEntryCard catalog="creatures" entry={creature} />);

    expect(screen.getByText("Creature")).toBeTruthy();
    expect(screen.queryByText("undefined")).toBeNull();
    expect(screen.queryByText("null")).toBeNull();
  });
});

describe("DETAIL-EXT-04 background semantics", () => {
  it("renders every promoted benefit in deterministic semantic groups", () => {
    const background: Background = {
      ...record,
      id: "watcher",
      name: "Watcher",
      description: "A **patient observer**.",
      benefits: [
        {
          type: "future_named_benefit",
          name: "Night Contacts",
          description: "Know the keepers of every gate.",
        },
        {
          type: "equipment",
          name: "Starting Equipment",
          description: "A cloak and a signal whistle.",
        },
        {
          type: "skill_proficiency",
          name: "Skills",
          description: "Perception and Insight.",
        },
        {
          type: "equipment",
          name: "Ready Pack",
          description: "Contains a map.",
        },
      ],
      residual: {
        benefits: [{ type: "equipment", name: "duplicate" }],
        crossreferences: { to: ["do not render"] },
      },
    };

    render(<ReferenceEntryCard catalog="backgrounds" entry={background} />);

    expect(screen.getByText("patient observer").tagName).toBe("STRONG");
    const groups = screen
      .getByRole("region", { name: "Background benefits" })
      .querySelectorAll("section[aria-label]");
    expect(Array.from(groups).map((group) => group.getAttribute("aria-label"))).toEqual([
      "Skills",
      "Equipment",
      "Future named benefit",
    ]);
    const equipment = screen.getByRole("group", { name: "Equipment" });
    expect(within(equipment).getAllByRole("heading", { level: 6 })).toHaveLength(2);
    expect(within(equipment).getByText("Starting Equipment")).toBeTruthy();
    expect(within(equipment).getByText("Ready Pack")).toBeTruthy();
    expect(screen.getByRole("group", { name: "Future named benefit" })).toBeTruthy();
    expect(document.body.textContent).not.toContain("do not render");
    expect(document.body.textContent).not.toContain("[object Object]");
  });
});

describe("DETAIL-EXT-05 existing frame and privacy", () => {
  it("keeps presenters private and wired through the existing card heading", () => {
    const featureRoot = resolve(import.meta.dirname, "..");
    const barrel = readFileSync(resolve(featureRoot, "index.ts"), "utf8");
    const card = readFileSync(
      resolve(featureRoot, "components/ReferenceEntryCard.tsx"),
      "utf8",
    );

    expect(barrel).not.toMatch(/RuleDetail|CreatureDetail|BackgroundDetail/);
    expect(card).toContain("<RuleDetail");
    expect(card).toContain("<CreatureDetail");
    expect(card).toContain("<BackgroundDetail");
  });
});
