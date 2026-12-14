import type React from "react";
import type { EntityKind, EntityStatus, WorldEntity } from "../../types";

export interface WorldBuilderModalProps {
  open: boolean;
  sessionId: string | null;
  entities: WorldEntity[];
  focusEntityId?: string | null;
  onFocusCleared?: () => void;
  onClose: () => void;
  onEntitiesChange: React.Dispatch<React.SetStateAction<WorldEntity[]>>;
}

export type ActiveTab = "discoveries" | "canon";

export type FormState =
  | { mode: "create" }
  | { mode: "edit"; entity: WorldEntity; presetStatus?: EntityStatus };

export interface EntityFormDraft {
  name: string;
  kind: EntityKind;
  aliases: string;
  notes: string;
  status: EntityStatus;
  isGlobal: boolean;
}

export interface ValidatedEntityPayload {
  name: string;
  kind: EntityKind;
  aliases: string[];
  notes: string;
}
