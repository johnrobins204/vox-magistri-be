import type { Message } from "../../types";

export interface DiaryModalProps {
  open: boolean;
  messages: Message[];
  sessionId: string;
  onClose: () => void;
}

export interface DiaryEntry {
  id: string;
  speaker: "The Dungeon Master" | "You";
  text: string;
  time: string;
}

export interface DiaryEntryRowProps {
  entry: DiaryEntry;
}
