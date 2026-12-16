import type { Character } from "../../shared/lib/character";
import type {
  CombatSide,
  Encounter,
  EncounterParticipant,
  EncounterParticipantCreate,
} from "../../types";

export type CombatLoadState = "pending" | "ready" | "error";

export interface CombatTrackerProps {
  sessionId: string;
  character: Character;
  hasCharacter: boolean;
  onError: (message: string) => void;
  onCharacterUpdate: (hpCurrent: number, conditions: string[]) => void;
  onActiveChange?: (active: boolean) => void;
}

export interface CombatSetupFormProps {
  setup: EncounterParticipantCreate[];
  name: string;
  side: CombatSide;
  initiative: number;
  hp: number;
  busy: boolean;
  hasCharacter: boolean;
  onNameChange: (value: string) => void;
  onSideChange: (value: CombatSide) => void;
  onInitiativeChange: (value: number) => void;
  onHpChange: (value: number) => void;
  onAddParticipant: () => void;
  onRemoveSetupIndex: (index: number) => void;
  onAddPlayer: () => void;
  onBegin: () => void;
}

export interface CombatParticipantRowProps {
  participant: EncounterParticipant;
  isActive: boolean;
  onUpdateHp: (participantId: string, nextHp: number) => Promise<boolean>;
  onUpdateConditions: (
    participantId: string,
    conditions: string[],
  ) => Promise<boolean>;
  onRemove: (participantId: string) => void;
  onError: (message: string) => void;
}

export interface CombatActiveOrderProps {
  encounter: Encounter;
  busy: boolean;
  onUpdateHp: (participantId: string, nextHp: number) => Promise<boolean>;
  onUpdateConditions: (
    participantId: string,
    conditions: string[],
  ) => Promise<boolean>;
  onRemoveParticipant: (participantId: string) => void;
  onAdvanceTurn: () => void;
  onEndCombat: () => void;
  onError: (message: string) => void;
}
