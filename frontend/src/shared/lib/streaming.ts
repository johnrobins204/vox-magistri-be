export type ProvisionalText = Record<string, string>

export function appendToken(
  provisional: ProvisionalText,
  messageId: string,
  content: string,
): ProvisionalText {
  return {
    ...provisional,
    [messageId]: `${provisional[messageId] ?? ''}${content}`,
  }
}

export function clearProvisional(
  provisional: ProvisionalText,
  messageId: string,
): ProvisionalText {
  const next = { ...provisional }
  delete next[messageId]
  return next
}
