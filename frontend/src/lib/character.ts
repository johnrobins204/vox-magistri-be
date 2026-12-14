import type { CharacterResp } from "../types";

function formatSlugLabel(slug: string): string {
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
  if (classes.length === 0) {
    return "Unclassed";
  }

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
