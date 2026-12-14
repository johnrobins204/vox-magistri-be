import type { AppApiClient } from '../App'
import { EMPTY_TURN_DRAFT } from '../hooks/useTurnDraft'
import { getApiBaseUrl, getApiToken } from './config'
import type { Character } from './character'
import type {
  AboutMetadata,
  EntityKind,
  EntityStatus,
  Encounter,
  EncounterParticipantCreate,
  Message,
  MessageListResp,
  SessionCreateResp,
  ClassCatalogEntry,
  ClassCatalogFact,
  ClassCatalogListResp,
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
  CampaignSetup,
  CampaignPromptSuggestionReq,
  CampaignPromptSuggestionResp,
  OpeningNarrationResp,
  CharacterListResp,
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

export async function getAboutMetadata(): Promise<AboutMetadata> {
  const url = `${getApiBaseUrl()}/api/v1/about`
  const response = await fetch(url)
  return parseJson<AboutMetadata>(response)
}

export async function listCharacters(): Promise<CharacterListResp> {
  const url = `${getApiBaseUrl()}/api/v1/characters`
  const response = await fetch(url, {
    method: 'GET',
    headers: authHeaders(),
  })
  return parseJson<CharacterListResp>(response)
}

export async function createSession(
  character?: Character | null,
  campaignSetup?: CampaignSetup | null,
): Promise<SessionCreateResp> {
  const url = `${getApiBaseUrl()}/api/v1/sessions`
  const body: { character?: Character; campaign_setup?: CampaignSetup } = {}
  if (character) body.character = character
  if (campaignSetup) body.campaign_setup = campaignSetup
  const init: RequestInit =
    character || campaignSetup
      ? {
          method: 'POST',
          headers: authHeaders(),
          body: JSON.stringify(body),
        }
      : { method: 'POST', headers: authHeaders() }
  const response = await fetch(url, init)
  return parseJson<SessionCreateResp>(response)
}

export async function generateCampaignPrompt(
  req: CampaignPromptSuggestionReq,
): Promise<CampaignPromptSuggestionResp> {
  const url = `${getApiBaseUrl()}/api/v1/campaigns/prompt-suggestion`
  const response = await fetch(url, {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify(req),
  })
  return parseJson<CampaignPromptSuggestionResp>(response)
}

export async function openSession(sessionId: string): Promise<OpeningNarrationResp> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${encodeURIComponent(sessionId)}/opening`
  const response = await fetch(url, {
    method: 'POST',
    headers: authHeaders(),
  })
  return parseJson<OpeningNarrationResp>(response)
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
  const response = await fetch(url, { headers: authHeaders() })
  return parseJson(response)
}

export type TurnKind = 'action' | 'dialogue' | 'combination'

export interface TurnActionPayload {
  tool: 'roll' | 'attack'
  args: string
  target_id?: string
}

export type TurnDeclarationPayload =
  | { kind: 'dialogue'; dialogue_text: string }
  | { kind: 'action'; action: TurnActionPayload }
  | { kind: 'combination'; dialogue_text: string; action: TurnActionPayload }

export interface TurnResult {
  action_result: Record<string, unknown> | string | null
  narration: Record<string, unknown> | string
  advanced: boolean
  encounter: Encounter | null
  declaration_message_id?: string
  reply_message_id?: string
}

export interface TurnDraftPlan {
  actor_id?: string
  ruleset?: '5.5e'
  steps?: TurnDraftPlanStep[]
}

export type TurnPlanAbility =
  | 'strength'
  | 'dexterity'
  | 'constitution'
  | 'intelligence'
  | 'wisdom'
  | 'charisma'

export interface TurnDraftPlanStep {
  kind: 'move' | 'action' | 'bonus' | 'reaction' | 'check' | 'save' | 'cast' | 'resource' | 'end-turn'
  ruleset?: '5.5e'
  tool?: string | null
  args?: string | null
  target_id?: string | null
  target_ids?: string[]
  distance_feet?: number
  action_id?: string
  ability?: TurnPlanAbility
  skill?: string | null
  dc?: number
  spell_id?: string
  resource_id?: string
}

export interface TurnDraftValidation {
  valid: boolean
  errors: string[]
  guidance: string[]
}

export interface TurnDraft {
  draft_id: string
  session_id: string
  revision: number
  lifecycle: 'active' | 'canceled' | 'committed'
  prompt: string
  plan: TurnDraftPlan
  validation: TurnDraftValidation
}

export interface TurnDraftOperationResponse {
  status: 'started' | 'resumed' | 'updated' | 'canceled' | 'restarted' | 'authorized'
  draft: TurnDraft
}

export interface CommittedTurn {
  id: string
  session_id: string
  draft_id: string
  revision: number
  identity: string
  turn: Record<string, unknown>
  committed_at: string
}

export interface TurnCommitResultResponse {
  status: 'success' | 'display_failed'
  committed: true
  committed_turn: CommittedTurn
  action_result?: Record<string, unknown> | null
  action_evidence: Array<Record<string, unknown>>
  outcomes: Array<Record<string, unknown>>
  narration?: Record<string, unknown> | null
  advanced: boolean
  encounter?: Record<string, unknown> | null
  remaining_encounter?: Record<string, unknown> | null
  declaration_message_id?: string | null
  reply_message_id?: string | null
  display_error?: string | null
  retryable: boolean
  completed_ids: string[]
  rejected_ids: string[]
}

export interface TurnDraftPreviewResponse {
  draft: TurnDraft
  validation: TurnDraftValidation
  guidance: string[]
  samples: Array<Record<string, unknown>>
}

async function postTurnWorkflow(
  sessionId: string,
  action: Record<string, unknown>,
): Promise<TurnDraftOperationResponse | TurnDraftPreviewResponse | TurnCommitResultResponse> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${encodeURIComponent(sessionId)}/turn-workflow`
  const response = await fetch(url, {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify(action),
  })
  return parseJson<TurnDraftOperationResponse | TurnDraftPreviewResponse | TurnCommitResultResponse>(response)
}

export const startTurn = (sessionId: string, prompt = '', plan?: TurnDraftPlan) =>
  postTurnWorkflow(sessionId, { action: 'start_turn', prompt, ...(plan ? { plan } : {}) }) as Promise<TurnDraftOperationResponse>

export const updateTurnDraft = (sessionId: string, draftId: string, revision: number, prompt?: string, plan?: TurnDraftPlan) =>
  postTurnWorkflow(sessionId, { action: 'update_draft', draft_id: draftId, revision, ...(prompt !== undefined ? { prompt } : {}), ...(plan ? { plan } : {}) }) as Promise<TurnDraftOperationResponse>

export const previewTurnDraft = (sessionId: string, draftId: string, revision: number) =>
  postTurnWorkflow(sessionId, { action: 'preview_draft', draft_id: draftId, revision }) as Promise<TurnDraftPreviewResponse>

export const cancelTurnDraft = (sessionId: string, draftId: string, revision: number) =>
  postTurnWorkflow(sessionId, { action: 'cancel_turn', draft_id: draftId, revision }) as Promise<TurnDraftOperationResponse>

export const restartTurnDraft = (sessionId: string, draftId: string, revision: number) =>
  postTurnWorkflow(sessionId, { action: 'restart_turn', draft_id: draftId, revision }) as Promise<TurnDraftOperationResponse>

export const commitTurnDraft = (sessionId: string, draftId: string, revision: number) =>
  postTurnWorkflow(sessionId, { action: 'commit_turn', draft_id: draftId, revision }) as Promise<TurnCommitResultResponse>

export const startTurnDraft = startTurn
export const updateDraft = updateTurnDraft
export const previewDraft = previewTurnDraft
export const cancelTurn = cancelTurnDraft
export const restartTurn = restartTurnDraft
export const commitTurn = commitTurnDraft

export async function postTurn(
  sessionId: string,
  body: TurnDeclarationPayload,
  advance = false,
): Promise<TurnResult> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${encodeURIComponent(sessionId)}/turn${advance ? '?advance=true' : ''}`
  const response = await fetch(url, {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify(body),
  })
  return parseJson<TurnResult>(response)
}

export async function getSpecies(): Promise<Species[]> {
  const url = `${getApiBaseUrl()}/api/v1/reference/species`
  const response = await fetch(url)
  const body = await parseJson<SpeciesListResp>(response)
  return body.species
}

const classIdPattern = /^[a-z0-9]+(?:-[a-z0-9]+)*$/

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

function hasOnlyKeys(value: Record<string, unknown>, keys: readonly string[]): boolean {
  return Object.keys(value).every((key) => keys.includes(key))
}

function isClassCatalogFact(value: unknown): value is ClassCatalogFact {
  if (!isRecord(value) || !hasOnlyKeys(value, ['kind', 'value', 'level'])) return false
  if (typeof value.value !== 'string' || value.value.length === 0) return false
  if (value.kind === 'hit_die') {
    return ['D6', 'D8', 'D10', 'D12'].includes(value.value) && value.level === null
  }
  return value.kind === 'feature'
    && typeof value.level === 'number'
    && Number.isInteger(value.level)
    && value.level >= 1
    && value.level <= 20
}

function isClassCatalogEntry(value: unknown): value is ClassCatalogEntry {
  if (!isRecord(value) || !hasOnlyKeys(value, [
    'id',
    'name',
    'edition',
    'source',
    'publisher',
    'third_party',
    'source_key',
    'parent_id',
    'facts',
  ])) return false

  if (
    typeof value.id !== 'string'
    || !classIdPattern.test(value.id)
    || typeof value.name !== 'string'
    || value.name.length === 0
    || value.edition !== '5.5e'
    || typeof value.source !== 'string'
    || value.source.length === 0
    || typeof value.publisher !== 'string'
    || value.publisher.length === 0
    || value.third_party !== false
    || typeof value.source_key !== 'string'
    || value.source_key.length === 0
    || !(value.parent_id === null
      || (typeof value.parent_id === 'string' && classIdPattern.test(value.parent_id)))
    || !Array.isArray(value.facts)
    || value.facts.length === 0
    || !value.facts.every(isClassCatalogFact)
  ) return false

  const facts = value.facts
  if (value.parent_id === null) {
    return facts.some((fact) => fact.kind === 'hit_die')
      && facts.some((fact) => fact.kind === 'feature')
  }
  return !facts.some((fact) => fact.kind === 'hit_die')
    && facts.some((fact) => fact.kind === 'feature')
}

function isClassCatalogResponse(payload: unknown): payload is ClassCatalogListResp {
  if (!isRecord(payload) || !Array.isArray(payload.classes)) return false
  const classes = payload.classes
  if (!classes.every(isClassCatalogEntry)) return false

  const byId = new Map(classes.map((entry) => [entry.id, entry]))
  if (byId.size !== classes.length) return false
  return classes.every((entry) => {
    if (entry.parent_id === null) return true
    const parent = byId.get(entry.parent_id)
    return parent !== undefined && parent.id !== entry.id && parent.parent_id === null
  })
}

export async function getClasses(): Promise<ClassCatalogEntry[]> {
  const url = `${getApiBaseUrl()}/api/v1/reference/classes`
  const response = await fetch(url, { method: 'GET' })
  const payload = await parseJson<unknown>(response)
  if (!isClassCatalogResponse(payload)) {
    throw new Error('Invalid class catalog response')
  }
  return payload.classes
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
  const response = await fetch(url, { headers: authHeaders() })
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


export function createHttpAppApi(baseUrl = "/api"): AppApiClient {
  return {
    async loadCampaign(sessionId: string) {
      const res = await fetch(
        `${baseUrl}/sessions/${encodeURIComponent(sessionId)}/messages`,
      );
      if (!res.ok) {
        throw new Error(`Failed to load campaign (${res.status})`);
      }
      const data = (await res.json()) as MessageListResp;
      return {
        sessionId,
        draft: EMPTY_TURN_DRAFT,
        version: data.messages.length,
      };
    },

    async createCampaign(setup: CampaignSetup) {
      const res = await fetch(`${baseUrl}/sessions`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(setup),
      });
      if (!res.ok) {
        throw new Error(`Failed to create campaign (${res.status})`);
      }
      const created = (await res.json()) as SessionCreateResp;
      return {
        ...created,
        draft: EMPTY_TURN_DRAFT,
        version: 0,
      };
    },

    async submitTurn(sessionId: string, draft, characterId: string | null) {
      const res = await fetch(
        `${baseUrl}/sessions/${encodeURIComponent(sessionId)}/messages`,
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            content: draft.text,
            selected_entity_ids: draft.selected_entity_ids,
            character_id: characterId,
          }),
        },
      );
      if (!res.ok) {
        throw new Error(`Failed to submit turn (${res.status})`);
      }
    },
  };
}
