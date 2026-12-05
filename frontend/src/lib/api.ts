import { getApiBaseUrl, getApiToken } from './config'
import { toCharacterIn, type Character } from './character'
import type {
  EntityKind,
  EntityStatus,
  Encounter,
  EncounterParticipantCreate,
  Message,
  MessageListResp,
  SessionCreateResp,
  Species,
  SpeciesListResp,
  ToolInfo,
  ToolListResp,
  Weapon,
  WeaponListResp,
  WorldEntity,
  WorldEntityListResp,
  CampaignNote,
  CampaignNoteListResp,
  CampaignNoteCreateReq,
  CampaignNoteUpdateReq,
  Rule,
  RuleListResp,
  Creature,
  CreatureListResp,
} from '../types'

function authHeaders(): HeadersInit {
  return {
    Authorization: `Bearer ${getApiToken()}`,
    'Content-Type': 'application/json',
  }
}

async function parseJson<T>(response: Response): Promise<T> {
  if (!response.ok) {
    let detail = `Request failed: ${response.status}`
    try {
      // FastAPI 422 bodies carry an array here; only a string is a readable message.
      const body = (await response.json()) as { detail?: unknown }
      if (typeof body.detail === 'string' && body.detail) {
        detail = body.detail
      }
    } catch {
      // Ignore parse errors and keep the default message.
    }
    throw new Error(detail)
  }
  return (await response.json()) as T
}

export async function createSession(character?: Character | null): Promise<SessionCreateResp> {
  const url = `${getApiBaseUrl()}/api/v1/sessions`
  const init: RequestInit = character
    ? {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ character: toCharacterIn(character) }),
      }
    : { method: 'POST' }
  const response = await fetch(url, init)
  return parseJson<SessionCreateResp>(response)
}

export async function listMessages(sessionId: string): Promise<MessageListResp> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${sessionId}/messages`
  const response = await fetch(url, {
    headers: authHeaders(),
  })
  // Backend currently returns a bare array; SPEC-0010 will wrap it in {"messages": [...]}.
  const body = await parseJson<MessageListResp | MessageListResp['messages']>(response)
  return Array.isArray(body) ? { messages: body } : body
}

export interface WorldEntityCreatePayload {
  name: string
  kind: EntityKind
  aliases?: string[]
  notes?: string
  status?: EntityStatus
  session_id?: string | null
}

export interface WorldEntityPatchPayload {
  name?: string
  kind?: EntityKind
  aliases?: string[]
  notes?: string
  status?: EntityStatus
}

export async function getWorldEntities(sessionId?: string): Promise<WorldEntityListResp> {
  const query = sessionId ? `?session_id=${encodeURIComponent(sessionId)}` : ''
  const url = `${getApiBaseUrl()}/api/v1/world/entities${query}`
  const response = await fetch(url, {
    headers: authHeaders(),
  })
  return parseJson<WorldEntityListResp>(response)
}

export async function createWorldEntity(
  payload: WorldEntityCreatePayload,
): Promise<WorldEntity> {
  const url = `${getApiBaseUrl()}/api/v1/world/entities`
  const response = await fetch(url, {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify(payload),
  })
  return parseJson<WorldEntity>(response)
}

export async function updateWorldEntity(
  entityId: string,
  changes: WorldEntityPatchPayload,
): Promise<WorldEntity> {
  const sanitized = Object.fromEntries(
    Object.entries(changes).filter(([, value]) => value !== undefined && value !== null),
  )
  const url = `${getApiBaseUrl()}/api/v1/world/entities/${encodeURIComponent(entityId)}`
  const response = await fetch(url, {
    method: 'PATCH',
    headers: authHeaders(),
    body: JSON.stringify(sanitized),
  })
  return parseJson<WorldEntity>(response)
}

export async function deleteWorldEntity(entityId: string): Promise<void> {
  const url = `${getApiBaseUrl()}/api/v1/world/entities/${encodeURIComponent(entityId)}`
  const response = await fetch(url, {
    method: 'DELETE',
    headers: {
      Authorization: `Bearer ${getApiToken()}`,
    },
  })
  if (!response.ok) {
    let detail = `Request failed: ${response.status}`
    try {
      const body = (await response.json()) as { detail?: unknown }
      if (typeof body.detail === 'string' && body.detail) {
        detail = body.detail
      }
    } catch {
      // Ignore parse errors and keep the default message.
    }
    throw new Error(detail)
  }
}

export async function updateMessage(
  sessionId: string,
  messageId: string,
  changes: { content?: string; canon?: boolean },
): Promise<Message> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${sessionId}/messages/${messageId}`
  const response = await fetch(url, {
    method: 'PATCH',
    headers: authHeaders(),
    body: JSON.stringify(changes),
  })
  return parseJson<Message>(response)
}

export async function getIntelStatus(): Promise<{
  model_loaded: boolean
  queue_position: number | null
  estimated_wait_seconds: number | null
}> {
  const url = `${getApiBaseUrl()}/api/v1/intel/status`
  const response = await fetch(url)
  return parseJson(response)
}

export async function getSpecies(): Promise<Species[]> {
  const url = `${getApiBaseUrl()}/api/v1/reference/species`
  const response = await fetch(url)
  const body = await parseJson<SpeciesListResp>(response)
  return body.species
}

export async function getWeapons(): Promise<Weapon[]> {
  const url = `${getApiBaseUrl()}/api/v1/reference/weapons`
  const response = await fetch(url)
  const body = await parseJson<WeaponListResp>(response)
  return body.weapons
}

export async function getCampaignNotes(sessionId: string): Promise<CampaignNote[]> {
  const url = `${getApiBaseUrl()}/api/v1/world/notes?session_id=${encodeURIComponent(sessionId)}`
  const response = await fetch(url, { headers: authHeaders() })
  const body = await parseJson<CampaignNoteListResp>(response)
  return body.notes
}

export async function listCampaignNotes(sessionId: string): Promise<CampaignNote[]> {
  return getCampaignNotes(sessionId)
}

export async function createCampaignNote(
  sessionId: string,
  payload: CampaignNoteCreateReq,
): Promise<CampaignNote> {
  const url = `${getApiBaseUrl()}/api/v1/world/notes?session_id=${encodeURIComponent(sessionId)}`
  const response = await fetch(url, {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify(payload),
  })
  return parseJson<CampaignNote>(response)
}

export async function updateCampaignNote(
  noteId: string,
  changes: CampaignNoteUpdateReq,
): Promise<CampaignNote> {
  const url = `${getApiBaseUrl()}/api/v1/world/notes/${encodeURIComponent(noteId)}`
  const response = await fetch(url, {
    method: 'PATCH',
    headers: authHeaders(),
    body: JSON.stringify(changes),
  })
  return parseJson<CampaignNote>(response)
}

export async function deleteCampaignNote(noteId: string): Promise<void> {
  const url = `${getApiBaseUrl()}/api/v1/world/notes/${encodeURIComponent(noteId)}`
  const response = await fetch(url, {
    method: 'DELETE',
    headers: { Authorization: `Bearer ${getApiToken()}` },
  })
  if (!response.ok) await parseJson(response)
}

export async function getRules(): Promise<Rule[]> {
  const response = await fetch(`${getApiBaseUrl()}/api/v1/reference/rules`)
  const body = await parseJson<RuleListResp>(response)
  return body.rules
}

export async function getCreatures(): Promise<Creature[]> {
  const response = await fetch(`${getApiBaseUrl()}/api/v1/reference/creatures`)
  const body = await parseJson<CreatureListResp>(response)
  return body.creatures
}

export async function getTools(): Promise<ToolInfo[]> {
  const url = `${getApiBaseUrl()}/api/v1/intel/tools`
  const response = await fetch(url)
  const body = await parseJson<ToolListResp>(response)
  return body.tools
}

const encounterUrl = (sessionId: string) =>
  `${getApiBaseUrl()}/api/v1/sessions/${encodeURIComponent(sessionId)}/encounter`

export async function getEncounter(sessionId: string): Promise<Encounter | null> {
  const response = await fetch(encounterUrl(sessionId), { headers: authHeaders() })
  if (response.status === 404) return null
  return parseJson<Encounter>(response)
}

export async function startEncounter(
  sessionId: string,
  participants: EncounterParticipantCreate[],
): Promise<Encounter> {
  const response = await fetch(encounterUrl(sessionId), {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify({ participants }),
  })
  return parseJson<Encounter>(response)
}

export async function addEncounterParticipant(
  sessionId: string,
  participant: EncounterParticipantCreate,
): Promise<Encounter> {
  const response = await fetch(`${encounterUrl(sessionId)}/participants`, {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify(participant),
  })
  return parseJson<Encounter>(response)
}

export async function updateEncounterParticipant(
  sessionId: string,
  participantId: string,
  changes: { hp_current?: number; conditions?: string[] },
): Promise<Encounter> {
  const response = await fetch(
    `${encounterUrl(sessionId)}/participants/${encodeURIComponent(participantId)}`,
    {
      method: 'PATCH',
      headers: authHeaders(),
      body: JSON.stringify(changes),
    },
  )
  return parseJson<Encounter>(response)
}

export async function removeEncounterParticipant(
  sessionId: string,
  participantId: string,
): Promise<Encounter | null> {
  const response = await fetch(
    `${encounterUrl(sessionId)}/participants/${encodeURIComponent(participantId)}`,
    { method: 'DELETE', headers: authHeaders() },
  )
  return parseJson<Encounter | null>(response)
}

export async function advanceEncounter(sessionId: string): Promise<Encounter> {
  const response = await fetch(`${encounterUrl(sessionId)}/advance`, {
    method: 'POST',
    headers: authHeaders(),
  })
  return parseJson<Encounter>(response)
}

export async function endEncounter(sessionId: string): Promise<void> {
  const response = await fetch(encounterUrl(sessionId), {
    method: 'DELETE',
    headers: { Authorization: `Bearer ${getApiToken()}` },
  })
  if (!response.ok) {
    await parseJson(response)
  }
}
