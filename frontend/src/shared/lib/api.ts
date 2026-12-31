import { getApiBaseUrl, getApiToken } from "./config";
import type { Character } from "./character";
import type {
  AboutMetadata,
  Armor,
  Background,
  Condition,
  EntityKind,
  EntityStatus,
  Encounter,
  EncounterParticipantCreate,
  Message,
  MessageListResp,
  Feat,
  MagicItem,
  Section,
  Spell,
  SessionCreateResp,
  ClassCatalogEntry,
  Species,
  ToolInfo,
  ToolListResp,
  Weapon,
  WorldEntity,
  WorldEntityListResp,
  CampaignNote,
  CampaignNoteListResp,
  CampaignNoteCreateReq,
  CampaignNoteUpdateReq,
  Rule,
  Creature,
  CreatureNarrativeAudit,
  CreatureNarrativeResp,
  ReferenceCatalogPageResp,
  CampaignSetup,
  CampaignPromptSuggestionReq,
  CampaignPromptSuggestionResp,
  OpeningNarrationResp,
  CharacterListResp,
  CharacterResp,
} from "../../types";

function authHeaders(): HeadersInit {
  return {
    Authorization: `Bearer ${getApiToken()}`,
    "Content-Type": "application/json",
  };
}

async function parseJson<T>(response: Response): Promise<T> {
  if (!response.ok) {
    let detail = `Request failed: ${response.status}`;
    try {
      // FastAPI 422 bodies carry an array here; only a string is a readable message.
      const body = (await response.json()) as { detail?: unknown };
      if (typeof body.detail === "string" && body.detail) {
        detail = body.detail;
      }
    } catch {
      // Ignore parse errors and keep the default message.
    }
    throw new Error(detail);
  }
  return (await response.json()) as T;
}

export async function getAboutMetadata(): Promise<AboutMetadata> {
  const url = `${getApiBaseUrl()}/api/v1/about`;
  const response = await fetch(url);
  return parseJson<AboutMetadata>(response);
}

export async function listCharacters(): Promise<CharacterListResp> {
  const url = `${getApiBaseUrl()}/api/v1/characters`;
  const response = await fetch(url, {
    method: "GET",
    headers: authHeaders(),
  });
  return parseJson<CharacterListResp>(response);
}

export async function getCharacter(
  characterId: string,
): Promise<CharacterResp> {
  const url = `${getApiBaseUrl()}/api/v1/characters/${encodeURIComponent(characterId)}`;
  const response = await fetch(url, {
    method: "GET",
    headers: authHeaders(),
  });
  return parseJson<CharacterResp>(response);
}

export async function createCharacter(
  character: Character,
): Promise<CharacterResp> {
  const url = `${getApiBaseUrl()}/api/v1/characters`;
  const response = await fetch(url, {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify(character),
  });
  return parseJson<CharacterResp>(response);
}

export async function updateCharacter(
  characterId: string,
  character: Character,
): Promise<CharacterResp> {
  const url = `${getApiBaseUrl()}/api/v1/characters/${encodeURIComponent(characterId)}`;
  const response = await fetch(url, {
    method: "PUT",
    headers: authHeaders(),
    body: JSON.stringify(character),
  });
  return parseJson<CharacterResp>(response);
}

export async function deleteCharacter(characterId: string): Promise<void> {
  const url = `${getApiBaseUrl()}/api/v1/characters/${encodeURIComponent(characterId)}`;
  const response = await fetch(url, {
    method: "DELETE",
    headers: {
      Authorization: `Bearer ${getApiToken()}`,
    },
  });
  if (!response.ok) {
    await parseJson(response);
  }
}

export async function createSession(
  character?: Character | null,
  campaignSetup?: CampaignSetup | null,
): Promise<SessionCreateResp> {
  const url = `${getApiBaseUrl()}/api/v1/sessions`;
  const body: { character?: Character; campaign_setup?: CampaignSetup } = {};
  if (character) body.character = character;
  if (campaignSetup) body.campaign_setup = campaignSetup;
  const init: RequestInit =
    character || campaignSetup
      ? {
          method: "POST",
          headers: authHeaders(),
          body: JSON.stringify(body),
        }
      : { method: "POST", headers: authHeaders() };
  const response = await fetch(url, init);
  return parseJson<SessionCreateResp>(response);
}

export async function generateCampaignPrompt(
  req: CampaignPromptSuggestionReq,
): Promise<CampaignPromptSuggestionResp> {
  const url = `${getApiBaseUrl()}/api/v1/campaigns/prompt-suggestion`;
  const response = await fetch(url, {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify(req),
  });
  return parseJson<CampaignPromptSuggestionResp>(response);
}

export async function openSession(
  sessionId: string,
): Promise<OpeningNarrationResp> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${encodeURIComponent(sessionId)}/opening`;
  const response = await fetch(url, {
    method: "POST",
    headers: authHeaders(),
  });
  return parseJson<OpeningNarrationResp>(response);
}

export async function listMessages(
  sessionId: string,
): Promise<MessageListResp> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${sessionId}/messages`;
  const response = await fetch(url, {
    headers: authHeaders(),
  });
  return parseJson<MessageListResp>(response);
}

export interface WorldEntityCreatePayload {
  name: string;
  kind: EntityKind;
  aliases?: string[];
  notes?: string;
  status?: EntityStatus;
  session_id?: string | null;
}

export interface WorldEntityPatchPayload {
  name?: string;
  kind?: EntityKind;
  aliases?: string[];
  notes?: string;
  status?: EntityStatus;
}

export async function getWorldEntities(
  sessionId?: string,
): Promise<WorldEntityListResp> {
  const query = sessionId ? `?session_id=${encodeURIComponent(sessionId)}` : "";
  const url = `${getApiBaseUrl()}/api/v1/world/entities${query}`;
  const response = await fetch(url, {
    headers: authHeaders(),
  });
  return parseJson<WorldEntityListResp>(response);
}

export async function createWorldEntity(
  payload: WorldEntityCreatePayload,
): Promise<WorldEntity> {
  const url = `${getApiBaseUrl()}/api/v1/world/entities`;
  const response = await fetch(url, {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify(payload),
  });
  return parseJson<WorldEntity>(response);
}

export async function updateWorldEntity(
  entityId: string,
  changes: WorldEntityPatchPayload,
): Promise<WorldEntity> {
  const sanitized = Object.fromEntries(
    Object.entries(changes).filter(
      ([, value]) => value !== undefined && value !== null,
    ),
  );
  const url = `${getApiBaseUrl()}/api/v1/world/entities/${encodeURIComponent(entityId)}`;
  const response = await fetch(url, {
    method: "PATCH",
    headers: authHeaders(),
    body: JSON.stringify(sanitized),
  });
  return parseJson<WorldEntity>(response);
}

export async function deleteWorldEntity(entityId: string): Promise<void> {
  const url = `${getApiBaseUrl()}/api/v1/world/entities/${encodeURIComponent(entityId)}`;
  const response = await fetch(url, {
    method: "DELETE",
    headers: {
      Authorization: `Bearer ${getApiToken()}`,
    },
  });
  if (!response.ok) {
    let detail = `Request failed: ${response.status}`;
    try {
      const body = (await response.json()) as { detail?: unknown };
      if (typeof body.detail === "string" && body.detail) {
        detail = body.detail;
      }
    } catch {
      // Ignore parse errors and keep the default message.
    }
    throw new Error(detail);
  }
}

export async function updateMessage(
  sessionId: string,
  messageId: string,
  changes: { content?: string; canon?: boolean },
): Promise<Message> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${sessionId}/messages/${messageId}`;
  const response = await fetch(url, {
    method: "PATCH",
    headers: authHeaders(),
    body: JSON.stringify(changes),
  });
  return parseJson<Message>(response);
}

export async function getIntelStatus(): Promise<{
  model_loaded: boolean;
  queue_position: number | null;
  estimated_wait_seconds: number | null;
}> {
  const url = `${getApiBaseUrl()}/api/v1/intel/status`;
  const response = await fetch(url, { headers: authHeaders() });
  return parseJson(response);
}

export type TurnKind = "action" | "dialogue" | "combination";

export interface TurnActionPayload {
  tool: "roll" | "attack";
  args: string;
  target_id?: string;
}

export type TurnDeclarationPayload =
  | { kind: "dialogue"; dialogue_text: string }
  | { kind: "action"; action: TurnActionPayload }
  | { kind: "combination"; dialogue_text: string; action: TurnActionPayload };

export interface TurnResult {
  action_result: Record<string, unknown> | string | null;
  narration: Record<string, unknown> | string;
  advanced: boolean;
  encounter: Encounter | null;
  declaration_message_id?: string;
  reply_message_id?: string;
}

export interface TurnDraftPlan {
  actor_id?: string;
  ruleset?: "5.5e";
  steps?: TurnDraftPlanStep[];
}

export type TurnPlanAbility =
  | "strength"
  | "dexterity"
  | "constitution"
  | "intelligence"
  | "wisdom"
  | "charisma";

export interface TurnDraftPlanStep {
  kind:
    | "move"
    | "action"
    | "bonus"
    | "reaction"
    | "check"
    | "save"
    | "cast"
    | "resource"
    | "end-turn";
  ruleset?: "5.5e";
  tool?: string | null;
  args?: string | null;
  target_id?: string | null;
  target_ids?: string[];
  distance_feet?: number;
  action_id?: string;
  ability?: TurnPlanAbility;
  skill?: string | null;
  dc?: number;
  spell_id?: string;
  resource_id?: string;
}

export interface TurnDraftValidation {
  valid: boolean;
  errors: string[];
  guidance: string[];
}

export interface TurnDraft {
  draft_id: string;
  session_id: string;
  revision: number;
  lifecycle: "active" | "canceled" | "committed";
  prompt: string;
  plan: TurnDraftPlan;
  validation: TurnDraftValidation;
}

export interface TurnDraftOperationResponse {
  status:
    "started" | "resumed" | "updated" | "canceled" | "restarted" | "authorized";
  draft: TurnDraft;
}

export interface CommittedTurn {
  id: string;
  session_id: string;
  draft_id: string;
  revision: number;
  identity: string;
  turn: Record<string, unknown>;
  committed_at: string;
}

export interface TurnCommitResultResponse {
  status: "success" | "display_failed";
  committed: true;
  committed_turn: CommittedTurn;
  action_result?: Record<string, unknown> | null;
  action_evidence: Array<Record<string, unknown>>;
  outcomes: Array<Record<string, unknown>>;
  narration?: Record<string, unknown> | null;
  advanced: boolean;
  encounter?: Record<string, unknown> | null;
  remaining_encounter?: Record<string, unknown> | null;
  declaration_message_id?: string | null;
  reply_message_id?: string | null;
  display_error?: string | null;
  retryable: boolean;
  completed_ids: string[];
  rejected_ids: string[];
}

export interface TurnMechanicalPreviewStep {
  index: number;
  kind: TurnDraftPlanStep["kind"];
  definition_id: string;
  activation: { kind: string; name: string };
  resource_cost: { kind: string; amount: number };
  target_ids: string[];
}

export interface TurnMechanicalPreview {
  actor_id: string;
  authoritative: false;
  steps: TurnMechanicalPreviewStep[];
  remaining: {
    walk_feet: number;
    action: number;
    bonus: number;
    reaction: number;
  };
}

export interface TurnDraftPreviewResponse {
  draft: TurnDraft;
  validation: TurnDraftValidation;
  guidance: string[];
  samples: Array<Record<string, unknown>>;
  mechanics?: TurnMechanicalPreview | null;
}

async function postTurnWorkflow(
  sessionId: string,
  action: Record<string, unknown>,
): Promise<
  | TurnDraftOperationResponse
  | TurnDraftPreviewResponse
  | TurnCommitResultResponse
> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${encodeURIComponent(sessionId)}/turn-workflow`;
  const response = await fetch(url, {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify(action),
  });
  return parseJson<
    | TurnDraftOperationResponse
    | TurnDraftPreviewResponse
    | TurnCommitResultResponse
  >(response);
}

export const startTurn = (
  sessionId: string,
  prompt = "",
  plan?: TurnDraftPlan,
) =>
  postTurnWorkflow(sessionId, {
    action: "start_turn",
    prompt,
    ...(plan ? { plan } : {}),
  }) as Promise<TurnDraftOperationResponse>;

export const updateTurnDraft = (
  sessionId: string,
  draftId: string,
  revision: number,
  prompt?: string,
  plan?: TurnDraftPlan,
) =>
  postTurnWorkflow(sessionId, {
    action: "update_draft",
    draft_id: draftId,
    revision,
    ...(prompt !== undefined ? { prompt } : {}),
    ...(plan ? { plan } : {}),
  }) as Promise<TurnDraftOperationResponse>;

export const previewTurnDraft = (
  sessionId: string,
  draftId: string,
  revision: number,
) =>
  postTurnWorkflow(sessionId, {
    action: "preview_draft",
    draft_id: draftId,
    revision,
  }) as Promise<TurnDraftPreviewResponse>;

export const cancelTurnDraft = (
  sessionId: string,
  draftId: string,
  revision: number,
) =>
  postTurnWorkflow(sessionId, {
    action: "cancel_turn",
    draft_id: draftId,
    revision,
  }) as Promise<TurnDraftOperationResponse>;

export const restartTurnDraft = (
  sessionId: string,
  draftId: string,
  revision: number,
) =>
  postTurnWorkflow(sessionId, {
    action: "restart_turn",
    draft_id: draftId,
    revision,
  }) as Promise<TurnDraftOperationResponse>;

export const commitTurnDraft = (
  sessionId: string,
  draftId: string,
  revision: number,
) =>
  postTurnWorkflow(sessionId, {
    action: "commit_turn",
    draft_id: draftId,
    revision,
  }) as Promise<TurnCommitResultResponse>;

export const startTurnDraft = startTurn;
export const updateDraft = updateTurnDraft;
export const previewDraft = previewTurnDraft;
export const cancelTurn = cancelTurnDraft;
export const restartTurn = restartTurnDraft;
export const commitTurn = commitTurnDraft;

export async function postTurn(
  sessionId: string,
  body: TurnDeclarationPayload,
  advance = false,
): Promise<TurnResult> {
  const url = `${getApiBaseUrl()}/api/v1/sessions/${encodeURIComponent(sessionId)}/turn${advance ? "?advance=true" : ""}`;
  const response = await fetch(url, {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify(body),
  });
  return parseJson<TurnResult>(response);
}

const catalogPageSize = 200;
const catalogPageKeys = [
  "dataset",
  "page",
  "page_size",
  "total",
  "next_page",
  "entries",
] as const;

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function hasOnlyCatalogPageKeys(value: Record<string, unknown>): boolean {
  const keys = Object.keys(value);
  return (
    keys.length === catalogPageKeys.length &&
    keys.every((key) =>
      catalogPageKeys.includes(key as (typeof catalogPageKeys)[number]),
    )
  );
}

function isIntegerAtLeast(value: unknown, minimum: number): value is number {
  return (
    typeof value === "number" && Number.isInteger(value) && value >= minimum
  );
}

function parseCatalogPage<T>(
  dataset: string,
  expectedPage: number,
  expectedTotal: number | null,
  collected: number,
  visitedPages: ReadonlySet<number>,
  payload: unknown,
): ReferenceCatalogPageResp<T> {
  const invalid = () => new Error(`Invalid ${dataset} catalog response`);
  if (!isRecord(payload) || !hasOnlyCatalogPageKeys(payload)) throw invalid();

  const {
    dataset: responseDataset,
    page,
    page_size: pageSize,
    total,
    next_page: nextPage,
    entries,
  } = payload;
  if (
    responseDataset !== dataset ||
    page !== expectedPage ||
    pageSize !== catalogPageSize ||
    !isIntegerAtLeast(total, 0) ||
    (expectedTotal !== null && total !== expectedTotal) ||
    !Array.isArray(entries) ||
    entries.length > pageSize ||
    collected + entries.length > total ||
    !(nextPage === null || isIntegerAtLeast(nextPage, 1))
  ) {
    throw invalid();
  }

  if (nextPage === null) {
    if (collected + entries.length !== total) throw invalid();
  } else if (
    nextPage !== page + 1 ||
    visitedPages.has(nextPage) ||
    entries.length !== pageSize ||
    collected + entries.length >= total
  ) {
    throw invalid();
  }

  return payload as unknown as ReferenceCatalogPageResp<T>;
}

async function fetchCatalogDataset<T>(
  dataset: string,
  isEntry?: (value: unknown) => value is T,
): Promise<T[]> {
  const entries: T[] = [];
  const visitedPages = new Set<number>();
  let page: number | null = 1;
  let total: number | null = null;

  while (page !== null) {
    if (visitedPages.has(page)) {
      throw new Error(`Invalid ${dataset} catalog response`);
    }
    visitedPages.add(page);
    const url = `${getApiBaseUrl()}/api/v1/reference/${encodeURIComponent(dataset)}?page=${page}&page_size=${catalogPageSize}`;
    const response = await fetch(url);
    const body = parseCatalogPage<T>(
      dataset,
      page,
      total,
      entries.length,
      visitedPages,
      await parseJson<unknown>(response),
    );
    if (isEntry && !body.entries.every(isEntry)) {
      throw new Error(
        dataset === "classes"
          ? "Invalid class catalog response"
          : `Invalid ${dataset} catalog response`,
      );
    }
    total = body.total;
    entries.push(...body.entries);
    page = body.next_page;
  }

  return entries;
}

export async function getSpecies(): Promise<Species[]> {
  return fetchCatalogDataset<Species>("species");
}

function isClassCatalogEntry(value: unknown): value is ClassCatalogEntry {
  if (!isRecord(value)) return false;
  return (
    typeof value.id === "string" &&
    value.id.length > 0 &&
    typeof value.name === "string" &&
    value.name.length > 0 &&
    typeof value.source_key === "string" &&
    value.source_key.length > 0 &&
    typeof value.document_key === "string" &&
    Array.isArray(value.features) &&
    (value.subclass_of === null ||
      (isRecord(value.subclass_of) &&
        typeof value.subclass_of.key === "string" &&
        typeof value.subclass_of.name === "string"))
  );
}

export async function getClasses(): Promise<ClassCatalogEntry[]> {
  return fetchCatalogDataset<ClassCatalogEntry>("classes", isClassCatalogEntry);
}

export async function getWeapons(): Promise<Weapon[]> {
  return fetchCatalogDataset<Weapon>("weapons");
}

export async function getBackgrounds(): Promise<Background[]> {
  return fetchCatalogDataset<Background>("backgrounds");
}

export async function getArmor(): Promise<Armor[]> {
  return fetchCatalogDataset<Armor>("armor");
}

export async function getConditions(): Promise<Condition[]> {
  return fetchCatalogDataset<Condition>("conditions");
}

export async function getFeats(): Promise<Feat[]> {
  return fetchCatalogDataset<Feat>("feats");
}

export async function getMagicItems(): Promise<MagicItem[]> {
  return fetchCatalogDataset<MagicItem>("magicitems");
}

export async function getSections(): Promise<Section[]> {
  return fetchCatalogDataset<Section>("sections");
}

export async function getCampaignNotes(
  sessionId: string,
): Promise<CampaignNote[]> {
  const url = `${getApiBaseUrl()}/api/v1/world/notes?session_id=${encodeURIComponent(sessionId)}`;
  const response = await fetch(url, { headers: authHeaders() });
  const body = await parseJson<CampaignNoteListResp>(response);
  return body.notes;
}

export async function listCampaignNotes(
  sessionId: string,
): Promise<CampaignNote[]> {
  return getCampaignNotes(sessionId);
}

export async function createCampaignNote(
  sessionId: string,
  payload: CampaignNoteCreateReq,
): Promise<CampaignNote> {
  const url = `${getApiBaseUrl()}/api/v1/world/notes?session_id=${encodeURIComponent(sessionId)}`;
  const response = await fetch(url, {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify(payload),
  });
  return parseJson<CampaignNote>(response);
}

export async function updateCampaignNote(
  noteId: string,
  changes: CampaignNoteUpdateReq,
): Promise<CampaignNote> {
  const url = `${getApiBaseUrl()}/api/v1/world/notes/${encodeURIComponent(noteId)}`;
  const response = await fetch(url, {
    method: "PATCH",
    headers: authHeaders(),
    body: JSON.stringify(changes),
  });
  return parseJson<CampaignNote>(response);
}

export async function deleteCampaignNote(noteId: string): Promise<void> {
  const url = `${getApiBaseUrl()}/api/v1/world/notes/${encodeURIComponent(noteId)}`;
  const response = await fetch(url, {
    method: "DELETE",
    headers: { Authorization: `Bearer ${getApiToken()}` },
  });
  if (!response.ok) await parseJson(response);
}

export async function getRules(): Promise<Rule[]> {
  return fetchCatalogDataset<Rule>("rules");
}

export async function getCreatures(): Promise<Creature[]> {
  return fetchCatalogDataset<Creature>("creatures");
}

export async function getSpells(): Promise<Spell[]> {
  return fetchCatalogDataset<Spell>("spells");
}

function isStringArray(value: unknown): value is string[] {
  return (
    Array.isArray(value) && value.every((entry) => typeof entry === "string")
  );
}

function isCreatureNarrativeAudit(
  value: unknown,
): value is CreatureNarrativeAudit {
  return (
    isRecord(value) &&
    isStringArray(value.forbidden_hits) &&
    isStringArray(value.mechanics_leaks) &&
    isStringArray(value.second_person_hits)
  );
}

function hasCreatureNarrativeBase(value: Record<string, unknown>): boolean {
  return (
    typeof value.debug_enabled === "boolean" &&
    (typeof value.document_key === "string" || value.document_key === null) &&
    (typeof value.document_version === "string" ||
      value.document_version === null) &&
    typeof value.id === "string" &&
    value.id.length > 0 &&
    typeof value.name === "string" &&
    value.name.length > 0 &&
    (typeof value.publisher === "string" || value.publisher === null) &&
    (typeof value.source === "string" || value.source === null) &&
    (value.source_file === undefined ||
      typeof value.source_file === "string" ||
      value.source_file === null) &&
    typeof value.source_key === "string" &&
    value.source_key.length > 0
  );
}

function isCreatureNarrativeResp(
  value: unknown,
): value is CreatureNarrativeResp {
  if (!isRecord(value) || !hasCreatureNarrativeBase(value)) return false;

  if (value.state === "clean") {
    return (
      isCreatureNarrativeAudit(value.audit) &&
      typeof value.model === "string" &&
      Array.isArray(value.messages) &&
      value.messages.every(
        (message) =>
          isRecord(message) &&
          typeof message.role === "string" &&
          typeof message.content === "string",
      ) &&
      typeof value.narrative === "string" &&
      typeof value.source_file === "string" &&
      typeof value.template === "string"
    );
  }

  if (value.state === "needs_review") {
    return (
      isCreatureNarrativeAudit(value.evidence) &&
      typeof value.model === "string" &&
      typeof value.reason === "string" &&
      typeof value.source_file === "string" &&
      typeof value.template === "string"
    );
  }

  return (
    value.state === "unavailable" &&
    isRecord(value.evidence) &&
    typeof value.reason === "string"
  );
}

export async function getCreatureNarrative(
  creatureId: string,
): Promise<CreatureNarrativeResp> {
  const url = `${getApiBaseUrl()}/api/v1/reference/creatures/${encodeURIComponent(creatureId)}/narrative`;
  const body = await parseJson<unknown>(await fetch(url));
  if (!isCreatureNarrativeResp(body) || body.id !== creatureId) {
    throw new Error("Invalid creature narrative response");
  }
  return body;
}

export async function getTools(): Promise<ToolInfo[]> {
  const url = `${getApiBaseUrl()}/api/v1/intel/tools`;
  const response = await fetch(url, { headers: authHeaders() });
  const body = await parseJson<ToolListResp>(response);
  return body.tools;
}

const encounterUrl = (sessionId: string) =>
  `${getApiBaseUrl()}/api/v1/sessions/${encodeURIComponent(sessionId)}/encounter`;

export async function getEncounter(
  sessionId: string,
): Promise<Encounter | null> {
  const response = await fetch(encounterUrl(sessionId), {
    headers: authHeaders(),
  });
  if (response.status === 404) return null;
  return parseJson<Encounter>(response);
}

export async function startEncounter(
  sessionId: string,
  participants: EncounterParticipantCreate[],
): Promise<Encounter> {
  const response = await fetch(encounterUrl(sessionId), {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify({ participants }),
  });
  return parseJson<Encounter>(response);
}

export async function addEncounterParticipant(
  sessionId: string,
  participant: EncounterParticipantCreate,
): Promise<Encounter> {
  const response = await fetch(`${encounterUrl(sessionId)}/participants`, {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify(participant),
  });
  return parseJson<Encounter>(response);
}

export async function updateEncounterParticipant(
  sessionId: string,
  participantId: string,
  changes: { hp_current?: number; conditions?: string[] },
): Promise<Encounter> {
  const response = await fetch(
    `${encounterUrl(sessionId)}/participants/${encodeURIComponent(participantId)}`,
    {
      method: "PATCH",
      headers: authHeaders(),
      body: JSON.stringify(changes),
    },
  );
  return parseJson<Encounter>(response);
}

export async function removeEncounterParticipant(
  sessionId: string,
  participantId: string,
): Promise<Encounter | null> {
  const response = await fetch(
    `${encounterUrl(sessionId)}/participants/${encodeURIComponent(participantId)}`,
    { method: "DELETE", headers: authHeaders() },
  );
  return parseJson<Encounter | null>(response);
}

export async function advanceEncounter(sessionId: string): Promise<Encounter> {
  const response = await fetch(`${encounterUrl(sessionId)}/advance`, {
    method: "POST",
    headers: authHeaders(),
  });
  return parseJson<Encounter>(response);
}

export async function endEncounter(sessionId: string): Promise<void> {
  const response = await fetch(encounterUrl(sessionId), {
    method: "DELETE",
    headers: { Authorization: `Bearer ${getApiToken()}` },
  });
  if (!response.ok) {
    await parseJson(response);
  }
}


export interface TurnInterviewRequest {
  draft_id: string;
  revision: number;
  request_id: string;
  message: string;
}

export interface TurnInterviewResponse {
  draft_id: string;
  revision: number;
  message_id: string;
  reply_id: string;
  reply: string;
  authoritative: false;
}

export interface TurnInterviewMessage {
  role: "user" | "assistant";
  content: string;
}

export interface TurnInterviewHistoryResponse {
  draft_id: string;
  revision: number;
  messages: TurnInterviewMessage[];
}

function turnInterviewUrl(sessionId: string): string {
  return (
    `${getApiBaseUrl()}/api/v1/sessions/` +
    `${encodeURIComponent(sessionId)}/turn-workflow/interview`
  );
}

export async function submitTurnInterview(
  sessionId: string,
  request: TurnInterviewRequest,
): Promise<TurnInterviewResponse> {
  const response = await fetch(turnInterviewUrl(sessionId), {
    method: "POST",
    headers: authHeaders(),
    body: JSON.stringify(request),
  });

  return parseJson<TurnInterviewResponse>(response);
}

export async function getTurnInterviewHistory(
  sessionId: string,
  draftId: string,
  revision: number,
): Promise<TurnInterviewHistoryResponse> {
  const params = new URLSearchParams({
    draft_id: draftId,
    revision: String(revision),
  });

  const response = await fetch(
    `${turnInterviewUrl(sessionId)}?${params.toString()}`,
    {
      method: "GET",
      headers: authHeaders(),
    },
  );

  return parseJson<TurnInterviewHistoryResponse>(response);
}
