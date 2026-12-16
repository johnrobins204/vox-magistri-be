import type { CharacterResp } from "../../types";

export type Character = CharacterResp;

export const ABILITY_KEYS = [
  "strength",
  "dexterity",
  "constitution",
  "intelligence",
  "wisdom",
  "charisma",
] as const;

const timestamp = () => new Date().toISOString();

export const newCharacter = (): Character => {
  const now = timestamp();
  return {
    updated_at: now,
    id: crypto.randomUUID(),
    identity: {
      updated_at: now,
      species_slug: "",
      subspecies_slug: "",
      background_slug: "",
      alignment: null,
      pronouns: "",
      name: "Unnamed Hero",
      age: "",
      height: "",
      weight: "",
      eyes: "",
      skin: "",
      hair: "",
      appearance: "",
      personality_traits: [],
      ideals: [],
      bonds: [],
      flaws: [],
      backstory: "",
    },
    proficiencies: {
      updated_at: now,
      saving_throws: [],
      half_skills: [],
      skills: [],
      expertise: [],
      armor: [],
      weapons: [],
      tools: [],
      languages: ["Common"],
    },
    hit_points: {
      updated_at: now,
      current: 10,
      maximum: 10,
      temporary: 0,
      hit_dice_current: {},
      hit_dice_max: {},
      death_successes: 0,
      death_failures: 0,
    },
    ac: 10,
    abilities: {
      updated_at: now,
      strength: 10,
      dexterity: 10,
      constitution: 10,
      intelligence: 10,
      wisdom: 10,
      charisma: 10,
    },
    conditions: [],
    treasure: {
      updated_at: now,
      purse: {
        updated_at: now,
        cp: 0,
        sp: 0,
        ep: 0,
        gp: 0,
        pp: 0,
      },
      valuables: [],
      coin_weight_divisor: 50,
    },
    notes: "",
    inventory: {
      updated_at: now,
      equipment: {
        updated_at: now,
        weapons: [],
        armor: [],
        wondrous_items: [],
        max_attuned_items: 3,
      },
      consumables: [],
      general_items: [],
      quest_items: [],
      containers: [],
    },
    mounts_and_vehicles: [],
    strongholds: [],
    ruleset: "5.5e",
    economy_profile: {
      updated_at: now,
      combat_stats: {
        updated_at: now,
        speed_walk: 30,
        speed_fly: 0,
        speed_swim: 0,
        speed_climb: 0,
        speed_burrow: 0,
        armor_class: 10,
        initiative_bonus: 0,
        passive_perception: 10,
        passive_investigation: 10,
        passive_insight: 10,
      },
      resources: {
        updated_at: now,
        features: {},
        inventory_charges: {},
      },
    },
    spellcasting: {
      updated_at: now,
      spellcasting_ability: null,
      slots: {},
      pact_slots: null,
      spells: [],
      dc_bonus: 0,
      attack_bonus: 0,
    },
    progression: {
      updated_at: now,
      classes: [],
      xp: 0,
      milestone_leveling: true,
      feats: [],
    },
    skills: {
      updated_at: now,
      misc_skill_bonuses: {},
      misc_save_bonuses: {},
      passive_bonuses: {},
    },
  };
};

export const PLACEHOLDER_CHARACTER: Character = {
  ...newCharacter(),
  id: "placeholder-hero",
  identity: {
    ...newCharacter().identity,
    name: "Kaelen",
    species_slug: "wood-elf",
  },
  progression: {
    ...newCharacter().progression,
    classes: [
      {
        updated_at: newCharacter().updated_at,
        class_slug: "ranger",
        subclass_slug: "",
        level: 3,
        hit_die_sides: 10,
        hit_dice_used: 0,
      },
    ],
  },
  hit_points: {
    ...newCharacter().hit_points,
    current: 24,
    maximum: 28,
  },
  ac: 14,
  abilities: {
    updated_at: newCharacter().updated_at,
    strength: 12,
    dexterity: 16,
    constitution: 13,
    intelligence: 11,
    wisdom: 15,
    charisma: 10,
  },
  conditions: ["Blessed"],
};

export function modifier(score: number): string {
  const mod = Math.floor((score - 10) / 2);
  return mod >= 0 ? `+${mod}` : `${mod}`;
}

/** Classic 4d6 drop-the-lowest. */
export function rollAbilityScore(): number {
  const rolls = Array.from(
    { length: 4 },
    () => 1 + Math.floor(Math.random() * 6),
  );
  rolls.sort((a, b) => b - a);
  return rolls[0] + rolls[1] + rolls[2];
}

const clamp = (value: number, min: number, max: number) =>
  Math.min(max, Math.max(min, value));

// Trim, then cap, then trim again so a cut never leaves trailing spaces.
const cap = (value: string, max: number) => value.trim().slice(0, max).trim();
const SLUG_PATTERN = /^(?:|[a-z0-9]+(?:-[a-z0-9]+)*)$/;

export function normalizeCharacter(character: Character): Character {
  const abilities = { ...character.abilities };
  for (const key of ABILITY_KEYS) {
    abilities[key] = clamp(Math.round(abilities[key] || 0), 0, 30);
  }
  const maximum = clamp(Math.round(character.hit_points.maximum || 1), 1, 999);
  const normalizeSlug = (value: string) => {
    const slug = cap(value, 64);
    return SLUG_PATTERN.test(slug) ? slug : "";
  };
  return {
    ...character,
    id: cap(character.id, 64) || "hero",
    identity: {
      ...character.identity,
      name: cap(character.identity.name, 60) || "Unnamed Hero",
      species_slug: normalizeSlug(character.identity.species_slug),
      subspecies_slug: normalizeSlug(character.identity.subspecies_slug),
      background_slug: normalizeSlug(character.identity.background_slug),
      pronouns: cap(character.identity.pronouns, 80),
    },
    hit_points: {
      ...character.hit_points,
      current: clamp(Math.round(character.hit_points.current || 0), 0, maximum),
      maximum,
      temporary: clamp(Math.round(character.hit_points.temporary || 0), 0, 999),
      death_successes: clamp(
        Math.round(character.hit_points.death_successes || 0),
        0,
        3,
      ),
      death_failures: clamp(
        Math.round(character.hit_points.death_failures || 0),
        0,
        3,
      ),
    },
    ac: clamp(Math.round(character.ac || 0), 0, 30),
    abilities,
    conditions: character.conditions
      .map((condition) => cap(condition, 40))
      .filter(Boolean)
      .slice(0, 8),
    notes: cap(character.notes, 4000),
    progression: {
      ...character.progression,
      classes: character.progression.classes.map((entry) => ({
        ...entry,
        level: clamp(Math.round(entry.level || 1), 1, 20),
        hit_die_sides: clamp(Math.round(entry.hit_die_sides || 8), 4, 12),
        hit_dice_used: clamp(Math.round(entry.hit_dice_used || 0), 0, 20),
      })),
      xp: clamp(
        Math.round(character.progression.xp || 0),
        0,
        Number.MAX_SAFE_INTEGER,
      ),
    },
  };
}
const isObject = (value: unknown): value is Record<string, unknown> =>
  typeof value === "object" && value !== null && !Array.isArray(value);
const hasString = (value: Record<string, unknown>, key: string) =>
  typeof value[key] === "string";
const hasNumber = (value: Record<string, unknown>, key: string) =>
  typeof value[key] === "number" && Number.isFinite(value[key]);
const hasBoolean = (value: Record<string, unknown>, key: string) =>
  typeof value[key] === "boolean";
const hasStrings = (value: Record<string, unknown>, key: string) =>
  Array.isArray(value[key]) &&
  value[key].every((item) => typeof item === "string");
const hasNumberRecord = (value: Record<string, unknown>, key: string) =>
  isObject(value[key]) &&
  Object.values(value[key]).every(
    (item) => typeof item === "number" && Number.isFinite(item),
  );
const isUpdated = (value: unknown): value is Record<string, unknown> =>
  isObject(value) && hasString(value, "updated_at");

const LEGACY_ROOT_KEYS = [
  "name",
  "lineage",
  "charClass",
  "char_class",
  "level",
  "hpCurrent",
  "hpMax",
  "hp_current",
  "hp_max",
  "speciesId",
  "species_id",
] as const;

const IDENTITY_STRING_KEYS = [
  "pronouns",
  "name",
  "age",
  "height",
  "weight",
  "eyes",
  "skin",
  "hair",
  "appearance",
  "backstory",
] as const;

const IDENTITY_LIST_KEYS = [
  "personality_traits",
  "ideals",
  "bonds",
  "flaws",
] as const;

const PROFICIENCY_KEYS = [
  "saving_throws",
  "half_skills",
  "skills",
  "expertise",
  "armor",
  "weapons",
  "tools",
  "languages",
] as const;

const HP_NUMBER_KEYS = [
  "current",
  "maximum",
  "temporary",
  "death_successes",
  "death_failures",
] as const;

const CLASS_NUMBER_KEYS = ["level", "hit_die_sides", "hit_dice_used"] as const;
const PURSE_KEYS = ["cp", "sp", "ep", "gp", "pp"] as const;
const EQUIPMENT_LIST_KEYS = ["weapons", "armor", "wondrous_items"] as const;
const INVENTORY_LIST_KEYS = [
  "consumables",
  "general_items",
  "quest_items",
  "containers",
] as const;
const COMBAT_STAT_KEYS = [
  "speed_walk",
  "speed_fly",
  "speed_swim",
  "speed_climb",
  "speed_burrow",
  "armor_class",
  "initiative_bonus",
  "passive_perception",
  "passive_investigation",
  "passive_insight",
] as const;

function isValidIdentity(identity: unknown): boolean {
  if (!isUpdated(identity)) return false;
  const validAlignment =
    identity.alignment === null || typeof identity.alignment === "string";
  return (
    validAlignment &&
    hasString(identity, "species_slug") &&
    hasString(identity, "subspecies_slug") &&
    hasString(identity, "background_slug") &&
    IDENTITY_STRING_KEYS.every((key) => hasString(identity, key)) &&
    IDENTITY_LIST_KEYS.every((key) => hasStrings(identity, key))
  );
}

function isValidProficiencies(proficiencies: unknown): boolean {
  return (
    isUpdated(proficiencies) &&
    PROFICIENCY_KEYS.every((key) => hasStrings(proficiencies, key))
  );
}

function isValidHitPoints(hp: unknown): boolean {
  return (
    isUpdated(hp) &&
    HP_NUMBER_KEYS.every((key) => hasNumber(hp, key)) &&
    hasNumberRecord(hp, "hit_dice_current") &&
    hasNumberRecord(hp, "hit_dice_max")
  );
}

function isValidAbilities(abilities: unknown): boolean {
  return (
    isUpdated(abilities) &&
    ABILITY_KEYS.every((key) => hasNumber(abilities, key)) &&
    !["STR", "DEX", "CON", "INT", "WIS", "CHA"].some((key) => key in abilities)
  );
}

function isValidClassEntry(entry: unknown): boolean {
  return (
    isUpdated(entry) &&
    hasString(entry, "class_slug") &&
    hasString(entry, "subclass_slug") &&
    CLASS_NUMBER_KEYS.every((key) => hasNumber(entry, key))
  );
}

function isValidProgression(progression: unknown): boolean {
  return (
    isUpdated(progression) &&
    Array.isArray(progression.classes) &&
    progression.classes.every(isValidClassEntry) &&
    hasNumber(progression, "xp") &&
    hasBoolean(progression, "milestone_leveling") &&
    hasStrings(progression, "feats")
  );
}

function isValidTreasure(treasure: unknown): boolean {
  if (!isUpdated(treasure)) return false;
  const purse = treasure.purse;
  return (
    isUpdated(purse) &&
    PURSE_KEYS.every((key) => hasNumber(purse, key)) &&
    Array.isArray(treasure.valuables) &&
    hasNumber(treasure, "coin_weight_divisor")
  );
}

function isValidInventory(inventory: unknown): boolean {
  if (!isUpdated(inventory)) return false;
  const equipment = inventory.equipment;
  return (
    isUpdated(equipment) &&
    EQUIPMENT_LIST_KEYS.every((key) => Array.isArray(equipment[key])) &&
    hasNumber(equipment, "max_attuned_items") &&
    INVENTORY_LIST_KEYS.every((key) => Array.isArray(inventory[key]))
  );
}

function isValidEconomyProfile(economy: unknown): boolean {
  if (!isUpdated(economy)) return false;
  const combat = economy.combat_stats;
  const resources = economy.resources;
  return (
    isUpdated(combat) &&
    COMBAT_STAT_KEYS.every((key) => hasNumber(combat, key)) &&
    isUpdated(resources) &&
    isObject(resources.features) &&
    isObject(resources.inventory_charges)
  );
}

function isValidSpellcastingAndSkills(
  spellcasting: unknown,
  skills: unknown,
): boolean {
  if (!isUpdated(spellcasting) || !isUpdated(skills)) return false;
  const validAbility =
    spellcasting.spellcasting_ability === null ||
    typeof spellcasting.spellcasting_ability === "string";
  const validPact =
    spellcasting.pact_slots === null || isObject(spellcasting.pact_slots);
  return (
    validAbility &&
    isObject(spellcasting.slots) &&
    validPact &&
    Array.isArray(spellcasting.spells) &&
    hasNumber(spellcasting, "dc_bonus") &&
    hasNumber(spellcasting, "attack_bonus") &&
    hasNumberRecord(skills, "misc_skill_bonuses") &&
    hasNumberRecord(skills, "misc_save_bonuses") &&
    hasNumberRecord(skills, "passive_bonuses")
  );
}

export function isCharacter(value: unknown): value is Character {
  if (
    !isObject(value) ||
    !hasString(value, "updated_at") ||
    !hasString(value, "id")
  )
    return false;
  if (LEGACY_ROOT_KEYS.some((key) => key in value)) return false;

  return (
    hasNumber(value, "ac") &&
    hasStrings(value, "conditions") &&
    hasString(value, "notes") &&
    Array.isArray(value.mounts_and_vehicles) &&
    Array.isArray(value.strongholds) &&
    value.ruleset === "5.5e" &&
    isValidIdentity(value.identity) &&
    isValidProficiencies(value.proficiencies) &&
    isValidHitPoints(value.hit_points) &&
    isValidAbilities(value.abilities) &&
    isValidProgression(value.progression) &&
    isValidTreasure(value.treasure) &&
    isValidInventory(value.inventory) &&
    isValidEconomyProfile(value.economy_profile) &&
    isValidSpellcastingAndSkills(value.spellcasting, value.skills)
  );
}

export function formatSlugLabel(slug: string): string {
  return slug
    .split(/[-_]+/)
    .filter(Boolean)
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join(" ");
}

export function getTotalLevel(character: CharacterResp): number {
  return character.progression.classes.reduce(
    (total, entry) => total + entry.level,
    0,
  );
}

export function formatClassSummary(character: CharacterResp): string {
  const { classes } = character.progression;
  if (classes.length === 0) return "Unclassed";

  return classes
    .map((entry) => {
      const base = formatSlugLabel(entry.class_slug);
      const sub = entry.subclass_slug
        ? ` (${formatSlugLabel(entry.subclass_slug)})`
        : "";
      return `${base}${sub} ${entry.level}`;
    })
    .join(" / ");
}

type Primitive = string | number | boolean | bigint | symbol | null | undefined;

export type Path<T, Depth extends number[] = []> =
  Depth["length"] extends 8 ? never :
  T extends Primitive ? never :
  T extends ReadonlyArray<infer Item> ? `${number}` | `${number}.${Path<Item, [...Depth, 1]>}` :
  T extends object ? {
    [K in keyof T & string]: K | (Path<T[K], [...Depth, 1]> extends infer Sub extends string ? `${K}.${Sub}` : never)
  }[keyof T & string] : never;

export type PathValue<T, P extends string> =
  P extends `${infer Head}.${infer Tail}` ?
    Head extends keyof T ? PathValue<T[Head], Tail> :
    T extends ReadonlyArray<infer Item> ? (Head extends `${number}` ? PathValue<Item, Tail> : never) :
    T extends Record<string, infer Val> ? PathValue<Val, Tail> : never :
  P extends keyof T ? T[P] :
  T extends ReadonlyArray<infer Item> ? (P extends `${number}` ? Item : never) :
  T extends Record<string, infer Val> ? Val : never;

export type CharacterPath = Path<Character>;
export type CharacterPathValue<P extends CharacterPath> = PathValue<Character, P>;

export function setCharacterPath<P extends CharacterPath>(
  character: Character,
  path: P,
  value: CharacterPathValue<P>,
): Character {
  const parts = String(path).split(".");
  const clone = structuredClone(character);
  let cursor: Record<string, unknown> | unknown[] = clone as unknown as Record<string, unknown>;
  for (const part of parts.slice(0, -1)) {
    cursor = (Array.isArray(cursor) ? cursor[Number(part)] : cursor[part]) as Record<string, unknown> | unknown[];
  }
  const final = parts.at(-1)!;
  if (Array.isArray(cursor)) cursor[Number(final)] = value;
  else cursor[final] = value;
  return clone;
}
