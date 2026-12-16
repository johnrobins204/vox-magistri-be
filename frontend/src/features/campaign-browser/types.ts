import type { Character } from "../../shared/lib/character";
import type {
  CampaignNote,
  CampaignSetup,
  EntityKind,
  WorldEntity,
} from "../../types";

export type ExplorerNode =
  | {
      kind: "section";
      key: `kind:${EntityKind}`;
      entityKind: EntityKind;
      label: string;
      children: EntityExplorerNode[];
    }
  | EntityExplorerNode;

export type EntityExplorerNode = {
  kind: "entity";
  key: `entity:${string}`;
  entity: WorldEntity;
  status: WorldEntity["status"];
};

export type CampaignNoteExplorerNode = {
  kind: "note";
  key: `note:${string}`;
  note: CampaignNote;
};

export type ReferenceExplorerNode = {
  kind: "reference";
  key: "reference:rules" | "reference:creatures";
  catalog: "rules" | "creatures";
  label: string;
};

export interface CampaignExplorerProps {
  entities: WorldEntity[];
  sessionId?: string;
  selectedEntityId: string | null;
  onEntitySelect: (entityId: string | null) => void;
  onCombatOpen?: () => void;
}

export interface CampaignNoteEditorProps {
  sessionId: string;
  note: CampaignNote | null;
  onSaved: (note: CampaignNote) => void;
  onDeleted: (noteId: string) => void;
  onCancel: () => void;
}

export interface NewCampaignModalProps {
  open: boolean;
  character: Character | null;
  entities: WorldEntity[];
  pendingSessionId: string | null;
  onClose: () => void;
  onGenerate: (brief: string, selectedIds: string[]) => Promise<string>;
  onStart: (setup: CampaignSetup) => Promise<void>;
}
