import { describe, expect, it } from "vitest";

import type {
  Armor,
  Background,
  ClassCatalogEntry,
  Condition,
  Creature,
  Feat,
  MagicItem,
  Rule,
  Section,
  Spell,
  Species,
  Weapon,
} from "../../types";
import type { CompendiumDomain, CompendiumEntry } from "./types";
import {
  RULES_BUCKET_MAX,
  buildNavigatorGroups,
  summarizeEntry,
} from "./navigatorModel";

function species(
  id: string,
  edition: Species["edition"],
  thirdParty = false,
): Species {
  return {
    id,
    name: id,
    edition,
    source: "test",
    publisher: null,
    third_party: thirdParty,
    source_key: id,
    document_key: "test",
    document_version: null,
    description: "",
  };
}

function classEntry(
  id: string,
  parentId: string | null,
  hitDie?: string,
): ClassCatalogEntry {
  return {
    id,
    name: id,
    edition: "5.5e",
    source: "test",
    publisher: "test",
    third_party: false,
    source_key: id,
    document_key: "test",
    document_version: null,
    caster_type: "NONE",
    description: "",
    features: [],
    hit_dice: hitDie ?? null,
    primary_abilities: [],
    saving_throws: [],
    subclass_of: parentId ? { key: parentId, name: parentId } : null,
  };
}

function weapon(id: string, damageType: string | null): Weapon {
  return {
    id,
    name: id,
    edition: "5.5e",
    source: "test",
    publisher: null,
    third_party: false,
    source_key: id,
    document_key: "test",
    document_version: null,
    damage_dice: "1d8",
    damage_type: damageType,
    distance_unit: "feet",
    is_improvised: false,
    is_simple: false,
    long_range: 0,
    range: 0,
    properties: [],
  };
}

function creature(id: string, type: string): Creature {
  return {
    id,
    name: id,
    edition: "5.5e",
    source: "test",
    publisher: null,
    third_party: false,
    source_key: id,
    size: "Small",
    type,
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
    cr: 0.25,
    experience_points: null,
    traits: [],
    actions: [],
    bonus_actions: [],
    reactions: [],
    legendary_actions: [],
  };
}

function rule(
  id: string,
  edition: Rule["edition"] = "5.5e",
  thirdParty = false,
): Rule {
  return {
    id,
    name: id,
    edition,
    source: "Test Rules",
    publisher: null,
    third_party: thirdParty,
    source_key: id,
    description: "",
    vector: [],
  };
}

function background(id: string, benefits: Background["benefits"]): Background {
  return {
    id,
    source_key: id,
    name: id,
    edition: "5.5e",
    source: "test",
    publisher: null,
    third_party: false,
    description: "",
    benefits,
  };
}

function catalogBase(id: string) {
  return {
    id,
    name: id,
    edition: null,
    source: "test",
    publisher: null,
    third_party: false,
    source_key: id,
  };
}

describe("buildNavigatorGroups", () => {
  it("NAVMODEL-01 assigns every entry once without mutating input", () => {
    const armor: Armor = {
      ...catalogBase("armor"),
      category: "light",
      ac_base: 11,
      ac_add_dexmod: true,
      ac_cap_dexmod: null,
      grants_stealth_disadvantage: false,
      strength_score_required: null,
    };
    const condition: Condition = {
      ...catalogBase("condition"),
      description: "",
    };
    const feat: Feat = {
      ...catalogBase("feat"),
      type: null,
      prerequisite: null,
      description: "",
      benefits: [],
    };
    const magicItem: MagicItem = {
      ...catalogBase("magic-item"),
      type: null,
      rarity: null,
      requires_attunement: false,
      attunement_detail: null,
      description: "",
    };
    const section: Section = {
      ...catalogBase("section"),
      parent: null,
      description: "",
    };
    const spell: Spell = {
      ...catalogBase("spell"),
      level: 0,
      school: null,
      classes: [],
      casting_time: "",
      range: null,
      range_text: "",
      range_unit: null,
      duration: "",
      concentration: false,
      ritual: false,
      verbal: false,
      somatic: false,
      material: false,
      material_specified: "",
      saving_throw_ability: null,
      attack_roll: false,
      damage_roll: "",
      damage_types: [],
      description: "",
      higher_level: "",
    };
    const samples: Record<CompendiumDomain, CompendiumEntry[]> = {
      species: [species("species-b", "5e"), species("species-a", "5.5e")],
      classes: [
        classEntry("class-root", null),
        classEntry("class-child", "class-root"),
      ],
      weapons: [weapon("weapon", "Slashing")],
      rules: [rule("rule")],
      creatures: [creature("creature", "Beast")],
      backgrounds: [background("background", [])],
      armor: [armor],
      conditions: [condition],
      feats: [feat],
      magicitems: [magicItem],
      sections: [section],
      spells: [spell],
    };

    for (const [domain, entries] of Object.entries(samples) as [
      CompendiumDomain,
      CompendiumEntry[],
    ][]) {
      const before = structuredClone(entries);
      const grouped = buildNavigatorGroups(domain, entries);
      const ids = grouped.flatMap((group) => group.items.map((item) => item.id));

      expect(ids).toHaveLength(entries.length);
      expect(new Set(ids)).toEqual(new Set(entries.map((entry) => entry.id)));
      expect(entries).toEqual(before);
      expect(buildNavigatorGroups(domain, [], entries)).toEqual([]);
    }

    for (const domain of [
      "armor",
      "conditions",
      "feats",
      "magicitems",
      "sections",
      "spells",
    ] as const) {
      const entries = samples[domain];
      expect(buildNavigatorGroups(domain, entries)).toEqual([
        { key: domain, label: null, items: entries },
      ]);
      expect(summarizeEntry(domain, entries[0])).toBe("");
    }
  });

  it("NAVMODEL-02 orders species edition buckets and puts null edition last", () => {
    const visible = [
      species("legacy", "5e"),
      species("other", null),
      species("third", "5.5e", true),
      species("current", "5.5e"),
    ];

    expect(buildNavigatorGroups("species", visible)).toMatchObject([
      { key: "5.5e", label: "5.5e", items: [{ id: "current" }] },
      { key: "5e", label: "5e", items: [{ id: "legacy" }] },
      {
        key: "third-party",
        label: "Third-party",
        items: [{ id: "third" }],
      },
      { key: "other", label: "Other", items: [{ id: "other" }] },
    ]);
  });

  it("NAVMODEL-03 groups classes by root and handles filtered roots and orphans", () => {
    const root = classEntry("Fighter", null, "d10");
    const child = classEntry("Champion", root.id);
    const secondChild = classEntry("Arcane Archer", root.id);
    const orphan = classEntry("Orphan", "missing-parent");
    const all = [secondChild, orphan, root, child];

    expect(buildNavigatorGroups("classes", [child, secondChild], all)).toEqual([
      {
        key: root.id,
        label: root.name,
        items: [secondChild, child],
      },
    ]);
    expect(buildNavigatorGroups("classes", [child, root], all)).toEqual([
      {
        key: root.id,
        label: root.name,
        items: [root, child],
      },
    ]);
    expect(buildNavigatorGroups("classes", [orphan], all)).toEqual([
      {
        key: "missing-parent",
        label: "missing-parent",
        items: [orphan],
      },
    ]);
  });

  it("NAVMODEL-04 groups weapons and creatures by normalized structured fields", () => {
    const weapons = [
      weapon("Sword", " Slashing "),
      weapon("Blank", "  "),
      weapon("Axe", "SLASHING"),
    ];
    const creatures = [
      creature("Wolf", " beast "),
      creature("Mystery", " "),
      creature("Bear", "BEAST"),
    ];

    expect(buildNavigatorGroups("weapons", weapons)).toMatchObject([
      {
        key: "slashing",
        label: "Slashing",
        items: [{ id: "Axe" }, { id: "Sword" }],
      },
      { key: "other", label: "Other", items: [{ id: "Blank" }] },
    ]);
    expect(buildNavigatorGroups("creatures", creatures)).toMatchObject([
      {
        key: "beast",
        label: "Beast",
        items: [{ id: "Bear" }, { id: "Wolf" }],
      },
      { key: "other", label: "Other", items: [{ id: "Mystery" }] },
    ]);
    expect(summarizeEntry("weapons", weapons[0])).toBe("1d8, Slashing");
    expect(summarizeEntry("creatures", creatures[0])).toBe(
      "CR 0.25, Small",
    );
  });

  it("NAVMODEL-05 bounds rule buckets and summarizes all six domains", () => {
    const bounded = [
      rule("Current B", "5.5e"),
      rule("Legacy", "5e"),
      rule("Third", "5.5e", true),
      rule("Unknown", null),
    ];
    expect(buildNavigatorGroups("rules", bounded)).toMatchObject([
      { key: "5.5e", label: "5.5e", items: [{ id: "Current B" }] },
      { key: "5e", label: "5e", items: [{ id: "Legacy" }] },
      {
        key: "third-party",
        label: "Third-party",
        items: [{ id: "Third" }],
      },
      { key: "other", label: "Other", items: [{ id: "Unknown" }] },
    ]);

    const tooMany = Array.from({ length: RULES_BUCKET_MAX + 1 }, (_, index) =>
      rule(index === 0 ? "9 Lives" : `A rule ${index}`),
    );
    const initialGroups = buildNavigatorGroups("rules", tooMany);
    expect(initialGroups.map((group) => group.key)).toEqual(["#", "A"]);
    expect(
      buildNavigatorGroups("rules", [tooMany[0]], tooMany).map(
        (group) => group.key,
      ),
    ).toEqual(["#"]);

    expect(
      buildNavigatorGroups("backgrounds", [
        background("Sage", []),
        background("Acolyte", null),
      ]),
    ).toMatchObject([
      {
        key: "backgrounds",
        label: null,
        items: [{ id: "Acolyte" }, { id: "Sage" }],
      },
    ]);

    const root = classEntry("Fighter", null, "d10");
    const child = classEntry("Champion", root.id);
    expect(summarizeEntry("species", species("Elf", "5.5e"))).toBe("");
    expect(summarizeEntry("classes", root, [root, child])).toBe(
      "Hit die: d10",
    );
    expect(summarizeEntry("classes", child, [root, child])).toBe(
      "Subclass of Fighter",
    );
    expect(
      summarizeEntry("weapons", {
        ...weapon("Club", null),
        damage_dice: null,
      }),
    ).toBe("");
    expect(summarizeEntry("creatures", creature("Bat", "Beast"))).toBe(
      "CR 0.25, Small",
    );
    expect(summarizeEntry("rules", rule("Actions"))).toBe("Test Rules");
    expect(
      summarizeEntry(
        "backgrounds",
        background("Sage", [
          { name: "Skill", description: "", type: "proficiency" },
        ]),
      ),
    ).toBe("test");
    expect(summarizeEntry("backgrounds", background("None", null))).toBe("test");
  });
});
