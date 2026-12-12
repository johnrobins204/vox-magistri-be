export type AbilityKey = 'STR' | 'DEX' | 'CON' | 'INT' | 'WIS' | 'CHA'

export interface AboutMetadata {
  application_name: string
  application_version: string
  ollama_model: string
  python_version: string | null
  fastapi_version: string | null
  pydantic_version: string | null
  react_version: string | null
  vite_version: string | null
}

export type MessageStatus = 'queued' | 'running' | 'completed' | 'error' | 'cancelled'

/** Snake_case wire shape of the character sent on session create (ADR-0008 D4). */
export interface CharacterIn {
  id: string
  name: string
  lineage: string
  species_id: string | null
  char_class: string
  level: number
  hp_current: number
  hp_max: number
  ac: number
  abilities: Record<AbilityKey, number>
  conditions: string[]
}

export type Role = 'user' | 'assistant' | 'system'

/** Server-owned classification in `meta.kind` (ADR-0015); absent means narrative. */
export type MessageKind = 'narrative' | 'admin'

export interface Message {
  id: string
  client_message_id: string | null
  role: Role | null
  content: string | null
  status: MessageStatus
  canon: boolean
  meta: Record<string, unknown> | null
  created_at: string
  updated_at: string
}

/** Superseded content kept in `meta.revisions` (ADR-0011). */
export interface MessageRevision {
  content: string
  replaced_at: string
  reason: 'edit' | 'regenerate'
}

export interface SessionCreateResp {
  session_id: string
  capabilities: Record<string, unknown>
}

export interface CampaignSetup {
  prompt: string
  selected_entity_ids: string[]
}

export interface CampaignPromptSuggestionReq {
  brief?: string | null
  character?: CharacterIn | null
  selected_entity_ids?: string[]
}

export interface CampaignPromptSuggestionResp {
  prompt: string
}

export interface OpeningNarrationResp {
  id: string
  role: string
  content: string
  status: string
  meta: Record<string, unknown>
}

export interface MessageListResp {
  messages: Message[]
}

export type EntityKind = 'npc' | 'place' | 'faction' | 'quest' | 'item' | 'other';

export type EntityStatus = 'canon' | 'pending' | 'rejected';

export interface EntityEvidence {
  detector?: string;
  session_id?: string;
  source_message_id?: string;
  snippet?: string;
  first_seen_at?: string;
  message_ids?: string[];
}

export interface WorldEntity {
        id: string;
        session_id: string | null;
        name: string;
        kind: EntityKind;
        aliases: string[];
        notes: string;
        status: EntityStatus;
        evidence: EntityEvidence | null;
        created_at: string;
        updated_at: string;
}

export interface WorldEntityListResp {
  entities: WorldEntity[]
}

export interface WorldEntityCreateReq {
  session_id?: string | null
  kind: EntityKind
  name: string
  aliases?: string[]
  notes?: string
  status?: EntityStatus
}

export interface WorldEntityUpdateReq {
  kind?: EntityKind
  name?: string
  aliases?: string[]
  notes?: string
  status?: EntityStatus
}

export interface Species {
  id: string
  name: string
  edition: '5e' | '5.5e' | null
  source: string
  publisher: string | null
  third_party: boolean
  creature_type: string
  description: string
  character_creation_implications: string
}

export interface SpeciesListResp {
  species: Species[]
}

export interface Weapon {
  id: string
  name: string
  edition: '5e' | '5.5e' | null
  third_party: boolean
  damage_dice: string | null
  damage_type: string | null
  properties: string[]
}

export interface WeaponListResp {
  weapons: Weapon[]
}

export interface CampaignNote {
  id: string
  session_id: string
  title: string
  content: string
  created_at: string
  updated_at: string
}

export interface CampaignNoteListResp {
  notes: CampaignNote[]
}

export interface CampaignNoteCreateReq {
  title: string
  content?: string
}

export interface CampaignNoteUpdateReq {
  title?: string
  content?: string
}

export interface Rule {
  id: string
  name: string
  edition: '5e' | '5.5e' | null
  source: string
  publisher: string | null
  third_party: boolean
  source_key: string
  description: string
  vector: number[]
}

export interface RuleListResp {
  rules: Rule[]
}

export interface StatEntry {
  name: string
  desc: string
  usage?: string | null
  cost?: number | null
}

export interface AbilityScores {
  strength: number
  dexterity: number
  constitution: number
  intelligence: number
  wisdom: number
  charisma: number
}

export interface Creature {
  id: string
  name: string
  edition: '5e' | '5.5e' | null
  source: string
  publisher: string | null
  third_party: boolean
  source_key: string
  size: string
  type: string
  alignment: string
  armor_class: number | null
  armor_detail: string
  hit_points: number | null
  hit_dice: string
  speed: Record<string, number>
  ability_scores: AbilityScores
  saving_throws: Record<string, number>
  skill_bonuses: Record<string, number>
  damage_vulnerabilities: string
  damage_resistances: string
  damage_immunities: string
  condition_immunities: string
  passive_perception: number | null
  senses: Record<string, number>
  languages: string
  cr: number
  experience_points: number | null
  traits: StatEntry[]
  actions: StatEntry[]
  bonus_actions: StatEntry[]
  reactions: StatEntry[]
  legendary_actions: StatEntry[]
}

export interface CreatureListResp {
  creatures: Creature[]
}

export interface ToolInfo {
  name: string
  module: string | null
  description: string
}

export interface ToolListResp {
  tools: ToolInfo[]
}

export type CombatSide = 'player' | 'ally' | 'hostile'

export interface EncounterParticipant {
  id: string
  name: string
  side: CombatSide
  initiative: number
  hp_current: number
  hp_max: number
  conditions: string[]
  character_link: boolean
  order: number
}

export interface Encounter {
  id: string
  active: boolean
  round: number
  active_participant_id: string | null
  participants: EncounterParticipant[]
}

export interface EncounterParticipantCreate {
  name: string
  side: CombatSide
  initiative: number
  hp_current: number
  hp_max: number
  conditions: string[]
  character_link: boolean
}

export interface WsSnapshotEvent {
  type: 'snapshot'
  session_id: string
  entries: Message[]
  snapshot_at: string
}

export interface WsEntryEvent {
  type: 'entry'
  entry: Message
}

export interface WsDoneEvent {
  type: 'done'
  message_id: string
  reply_id: string
}

export interface WsStatusEvent {
  type: 'status'
  queue_position: number | null
  estimated_wait_seconds: number | null
}

export interface WsErrorEvent {
  type: 'error'
  message: string
  message_id?: string
}

export interface WsTokenEvent {
  type: 'token'
  message_id: string
  content: string
}

export interface WsCancelledEvent {
  type: 'cancelled'
  message_id: string
}

export type WsEvent =
  | WsSnapshotEvent
  | WsEntryEvent
  | WsDoneEvent
  | WsStatusEvent
  | WsErrorEvent
  | WsTokenEvent
  | WsCancelledEvent
