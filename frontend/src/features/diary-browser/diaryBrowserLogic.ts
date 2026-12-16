import type { Message } from "../../types";
import { isAdmin, replyIndex } from "../../shared/lib/kind";
import type { DiaryEntry } from "./types";

export function formatDiaryClock(value: string): string {
  const date = new Date(value);
  if (Number.isNaN(date.valueOf())) return value;
  return date.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}

export function isRollResultMessage(message: Message): boolean {
  const meta = message.meta as { tool?: string } | null;
  return meta?.tool === "roll";
}

export function hasToolCall(message: Message | undefined): boolean {
  return typeof message?.meta?.tool === "string";
}

export function buildDiaryEntries(messages: Message[]): DiaryEntry[] {
  const replies = replyIndex(messages);
  return messages
    .filter(
      (m) =>
        !isRollResultMessage(m) &&
        !isAdmin(m) &&
        !(m.role === "user" && hasToolCall(replies.get(m.id))) &&
        (m.content ?? "").trim(),
    )
    .map((m) => ({
      id: m.id,
      speaker: m.role === "assistant" ? "The Dungeon Master" : "You",
      text: m.content ?? "",
      time: formatDiaryClock(m.created_at),
    }));
}

export function countDiaryRolls(messages: Message[]): number {
  return messages.filter(isRollResultMessage).length;
}

export function formatDiaryTranscript(
  sessionId: string,
  entries: DiaryEntry[],
): string {
  const lines = entries.map((e) => `${e.speaker} (${e.time})\n${e.text}`);
  return `Vox Magistri — Session Diary\nSession ${sessionId}\n\n${lines.join("\n\n")}`;
}
