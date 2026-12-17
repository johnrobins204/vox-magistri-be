import { describe, expect, it } from "vitest";

import {
  ABILITY_KEYS,
  isCharacter,
  newCharacter,
  normalizeCharacter,
  type Character,
} from "../../shared/lib/character";
import {
  createCharacterDocument,
  InvalidDocumentError,
  parseCharacterDocumentJson,
  reviseCharacterDocument,
  serializeCharacterDocument,
  toLibraryEntry,
} from "../../shared/lib/characterDocument";
import { createSessionCharacterSnapshot } from "./sessionCharacter";

const completeCharacter = (): Character => {
  const character = newCharacter();
  return {
    ...character,
    id: "hero-1",
    identity: {
      ...character.identity,
      name: "  Rowan  ",
      species_slug: "wood-elf",
      personality_traits: ["Curious"],
      backstory: "A complete preserved biography.",
    },
    progression: {
      ...character.progression,
      classes: [
        {
          updated_at: "2026-01-01T00:00:00.000Z",
          class_slug: "ranger",
          subclass_slug: "gloom-stalker",
          level: 3,
          hit_die_sides: 10,
          hit_dice_used: 1,
        },
      ],
      xp: 900,
      feats: ["observant"],
    },
    hit_points: {
      ...character.hit_points,
      current: 99,
      maximum: 24,
      temporary: 3,
    },
    abilities: {
      ...character.abilities,
      strength: 12,
      dexterity: 18,
      constitution: 2,
    },
    notes: "Keep this field through every round trip.",
  };
};

describe("canonical character shape", () => {
  it("creates, validates, and normalizes a complete nested character without losing fields", () => {
    const original = completeCharacter();
    const normalized = normalizeCharacter(original);

    expect(ABILITY_KEYS).toEqual([
      "strength",
      "dexterity",
      "constitution",
      "intelligence",
      "wisdom",
      "charisma",
    ]);
    expect(isCharacter(normalized)).toBe(true);
    expect(normalized).toMatchObject({
      id: "hero-1",
      identity: {
        name: "Rowan",
        species_slug: "wood-elf",
        personality_traits: ["Curious"],
        backstory: "A complete preserved biography.",
      },
      hit_points: { current: 24, maximum: 24, temporary: 3 },
      progression: {
        classes: [{ class_slug: "ranger", level: 3 }],
        xp: 900,
        feats: ["observant"],
      },
      abilities: { strength: 12, dexterity: 18, constitution: 2 },
      notes: "Keep this field through every round trip.",
    });
    expect(normalized).not.toHaveProperty("name");
    expect(normalized).not.toHaveProperty("lineage");
    expect(normalized).not.toHaveProperty("charClass");
    expect(normalized).not.toHaveProperty("level");
    expect(normalized).not.toHaveProperty("hpCurrent");
    expect(normalized).not.toHaveProperty("hpMax");
    expect(normalized.abilities).not.toHaveProperty("STR");
  });

  it("rejects flat and incomplete records", () => {
    expect(
      isCharacter({
        id: "flat",
        name: "Flat Hero",
        charClass: "Ranger",
        level: 1,
        hpCurrent: 10,
        hpMax: 10,
        abilities: { STR: 10, DEX: 10, CON: 10, INT: 10, WIS: 10, CHA: 10 },
      }),
    ).toBe(false);
    expect(isCharacter({ ...newCharacter(), progression: {} })).toBe(false);
    expect(isCharacter({ ...newCharacter(), name: "Legacy duplicate" })).toBe(
      false,
    );
  });
});

describe("canonical character documents", () => {
  it("creates, revises, serializes, parses, and derives library data from nested paths", () => {
    const character = normalizeCharacter(completeCharacter());
    const created = createCharacterDocument(character);
    const revised = reviseCharacterDocument(created, {
      ...character,
      notes: "A revised note.",
    });
    const parsed = parseCharacterDocumentJson(
      serializeCharacterDocument(revised),
    );

    expect(parsed).toEqual(revised);
    expect(parsed.character).toEqual(revised.character);
    expect(createSessionCharacterSnapshot(parsed)).toBe(parsed.character);
    expect(toLibraryEntry(parsed, "roster/hero-1.json")).toEqual({
      characterId: "hero-1",
      name: "Rowan",
      lineage: "wood-elf",
      level: 3,
      charClass: "ranger",
      modifiedAt: revised.revision.modifiedAt,
      storageRef: "roster/hero-1.json",
    });
  });

  it("rejects malformed and flat documents without coercion", () => {
    const valid = createCharacterDocument(newCharacter());
    const flat = {
      ...valid,
      character: {
        id: "flat",
        name: "Flat Hero",
        level: 1,
        hpCurrent: 10,
        hpMax: 10,
        abilities: { STR: 10, DEX: 10, CON: 10, INT: 10, WIS: 10, CHA: 10 },
      },
    };

    expect(() => parseCharacterDocumentJson(JSON.stringify(flat))).toThrow(
      InvalidDocumentError,
    );
    expect(() => parseCharacterDocumentJson("not json")).toThrow(
      InvalidDocumentError,
    );
  });
});
