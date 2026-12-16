import type { Character } from "../../shared/lib/character";
import type {
  CombatSide,
  Encounter,
  EncounterParticipantCreate,
} from "../../types";

export const COMBAT_SIDE_OPTIONS: CombatSide[] = ["hostile", "ally", "player"];

export function createPlayerParticipant(
  character: Character,
): EncounterParticipantCreate {
  return {
    name: character.identity.name,
    side: "player",
    initiative: 10,
    hp_current: character.hit_points.current,
    hp_max: character.hit_points.maximum,
    conditions: character.conditions,
    character_link: true,
  };
}

export function buildBeginParticipants(
  setup: EncounterParticipantCreate[],
  character: Character,
  hasCharacter: boolean,
): EncounterParticipantCreate[] {
  const participants = [...setup];
  if (
    hasCharacter &&
    !participants.some((participant) => participant.character_link)
  ) {
    participants.unshift(createPlayerParticipant(character));
  }
  return participants;
}

export function findLinkedCharacterState(
  encounter: Encounter | null,
): { hpCurrent: number; conditions: string[] } | null {
  const linked = encounter?.participants.find(
    (participant) => participant.character_link,
  );
  if (!linked) return null;
  return { hpCurrent: linked.hp_current, conditions: linked.conditions };
}

export function parseConditionsInput(raw: string): string[] {
  return raw
    .split(",")
    .map((value) => value.trim())
    .filter(Boolean);
}
