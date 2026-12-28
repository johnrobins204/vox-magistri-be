export interface AboutMetadata {
  application_name: string;
  application_version: string;
  ollama_active_model: string;
  ollama_verifier_model: string;
  python_version: string | null;
  fastapi_version: string | null;
  pydantic_version: string | null;
  react_version: string | null;
  vite_version: string | null;
}

export type MessageStatus =
  | "queued"
  | "running"
  | "completed"
  | "error"
  | "cancelled";

export type CharacterItemRarity =
  | "common"
  | "uncommon"
  | "rare"
  | "very_rare"
  | "legendary"
  | "artifact"
  | "unique";

export type CharacterEquipSlot =
  | "main_hand"
  | "off_hand"
  | "two_hand"
  | "armor"
  | "shield"
  | "head"
  | "neck"
  | "cloak"
  | "hands"
  | "ring_1"
  | "ring_2"
  | "waist"
  | "feet"
  | "none";

export interface CharacterIdentity {
  updated_at: string;
  species_slug: string;
  subspecies_slug: string;
  background_slug: string;
  alignment: string | null;
  pronouns: string;
  name: string;
  age: string;
  height: string;
  weight: string;
  eyes: string;
  skin: string;
  hair: string;
  appearance: string;
  personality_traits: string[];
  ideals: string[];
  bonds: string[];
  flaws: string[];
  backstory: string;
}

export interface CharacterProficiencies {
  updated_at: string;
  saving_throws: string[];
  half_skills: string[];
  skills: string[];
  expertise: string[];
  armor: string[];
  weapons: string[];
  tools: string[];
  languages: string[];
}

export interface CharacterHitPoints {
  updated_at: string;
  current: number;
  maximum: number;
  temporary: number;
  hit_dice_current: Record<string, number>;
  hit_dice_max: Record<string, number>;
  death_successes: number;
  death_failures: number;
}

export interface CharacterAbilityScores {
  updated_at: string;
  strength: number;
  dexterity: number;
  constitution: number;
  intelligence: number;
  wisdom: number;
  charisma: number;
}

export interface CharacterCurrencyPurse {
  updated_at: string;
  cp: number;
  sp: number;
  ep: number;
  gp: number;
  pp: number;
}

export interface CharacterValuablesEntry {
  updated_at: string;
  name: string;
  category: "gem" | "art_object" | "trade_good" | "bullion" | "other";
  unit_value_gp: number | string;
  quantity: number;
  unit_weight_lb: number | string;
  appraised: boolean;
  notes: string;
  location: string;
}

export interface CharacterTreasure {
  updated_at: string;
  purse: CharacterCurrencyPurse;
  valuables: CharacterValuablesEntry[];
  coin_weight_divisor: number;
}

export interface CharacterInventoryItemBase {
  updated_at: string;
  id: string;
  item_slug: string;
  name: string;
  quantity: number;
  unit_weight_lb: number;
  unit_value_gp: number;
  rarity: CharacterItemRarity;
  magical: boolean;
  requires_attunement: boolean;
  attuned: boolean;
  container_id: string | null;
  notes: string;
}

export interface CharacterWeaponItem extends CharacterInventoryItemBase {
  weapon_slug: string;
  equipped_slot: CharacterEquipSlot;
  damage_dice: string;
  damage_type: string;
  versatile_dice: string;
  weapon_properties: string[];
  range_normal: number;
  range_long: number;
  attack_bonus: number;
  damage_bonus: number;
}

export interface CharacterArmorItem extends CharacterInventoryItemBase {
  armor_slug: string;
  armor_category: "light" | "medium" | "heavy" | "shield";
  equipped: boolean;
  base_ac: number;
  ac_bonus: number;
  min_strength: number;
  stealth_disadvantage: boolean;
}

export interface CharacterWondrousItem extends CharacterInventoryItemBase {
  equipped_slot: CharacterEquipSlot;
  max_charges: number | null;
  charges_remaining: number | null;
  recharge_formula: string;
  ac_bonus: number;
}

export interface CharacterEquipmentLoadout {
  updated_at: string;
  weapons: CharacterWeaponItem[];
  armor: CharacterArmorItem[];
  wondrous_items: CharacterWondrousItem[];
  max_attuned_items: number;
}

export interface CharacterConsumableItem extends CharacterInventoryItemBase {
  consumable_category:
    | "potion"
    | "scroll"
    | "ammunition"
    | "ration"
    | "poison"
    | "kit_supply"
    | "other";
  effect_summary: string;
  heal_dice: string;
  spell_slug: string;
}

export interface CharacterQuestItem extends CharacterInventoryItemBase {
  quest_slug: string;
  origin_location: string;
  is_key_item: boolean;
  revealed_lore: string[];
  handed_over_to: string;
}

export interface CharacterContainerItem {
  updated_at: string;
  id: string;
  item_slug: string;
  name: string;
  tare_weight_lb: number;
  capacity_lb: number;
  weight_reduction_factor: number;
  notes: string;
}

export interface CharacterInventoryLedger {
  updated_at: string;
  equipment: CharacterEquipmentLoadout;
  consumables: CharacterConsumableItem[];
  general_items: CharacterInventoryItemBase[];
  quest_items: CharacterQuestItem[];
  containers: CharacterContainerItem[];
}

export interface CharacterMountOrVehicle {
  updated_at: string;
  id: string;
  name: string;
  kind: "mount" | "land_vehicle" | "water_vehicle" | "air_vehicle";
  creature_slug: string;
  armor_class: number;
  max_hp: number;
  current_hp: number;
  speed_ft: number;
  carrying_capacity_lb: number;
  crew_required: number;
  passenger_capacity: number;
  stabled_location: string;
  notes: string;
}

export interface CharacterStrongholdFacility {
  updated_at: string;
  id: string;
  name: string;
  facility_type: string;
  tier: number;
  operational: boolean;
  notes: string;
}

export interface CharacterHirelingRetainer {
  updated_at: string;
  id: string;
  name: string;
  role: string;
  wage_gp_per_day: number;
  loyalty: number;
  notes: string;
}

export interface CharacterStrongholdAsset {
  updated_at: string;
  id: string;
  name: string;
  asset_type: string;
  location: string;
  treasury: CharacterTreasure;
  upkeep_gp_per_tenday: number;
  facilities: CharacterStrongholdFacility[];
  retainers: CharacterHirelingRetainer[];
  notes: string;
}

export interface CharacterEconomyCombatStats {
  updated_at: string;
  speed_walk: number;
  speed_fly: number;
  speed_swim: number;
  speed_climb: number;
  speed_burrow: number;
  armor_class: number;
  initiative_bonus: number;
  passive_perception: number;
  passive_investigation: number;
  passive_insight: number;
}

export interface CharacterPersistentResource {
  updated_at: string;
  remaining: number;
  maximum: number;
  recharge_on: "none" | "turn" | "dawn" | "short_rest" | "long_rest";
}

export interface CharacterPersistentResourceState {
  updated_at: string;
  features: Record<string, CharacterPersistentResource>;
  inventory_charges: Record<string, CharacterPersistentResource>;
}

export interface CharacterEconomyProfile {
  updated_at: string;
  combat_stats: CharacterEconomyCombatStats;
  resources: CharacterPersistentResourceState;
}

export interface CharacterKnownSpell {
  updated_at: string;
  spell_slug: string;
  prepared: boolean;
  always_prepared: boolean;
}

export interface CharacterSpellSlotPool {
  updated_at: string;
  slot_level: number;
  max_slots: number;
  used_slots: number;
}

export interface CharacterSpellcastingProfile {
  updated_at: string;
  spellcasting_ability: string | null;
  slots: Record<string, CharacterSpellSlotPool>;
  pact_slots: CharacterSpellSlotPool | null;
  spells: CharacterKnownSpell[];
  dc_bonus: number;
  attack_bonus: number;
}

export interface CharacterClassLevel {
  updated_at: string;
  class_slug: string;
  subclass_slug: string;
  level: number;
  hit_die_sides: number;
  hit_dice_used: number;
}

export interface CharacterProgression {
  updated_at: string;
  classes: CharacterClassLevel[];
  xp: number;
  milestone_leveling: boolean;
  feats: string[];
}

export interface CharacterSkills {
  updated_at: string;
  misc_skill_bonuses: Record<string, number>;
  misc_save_bonuses: Record<string, number>;
  passive_bonuses: Record<string, number>;
}

export interface CharacterResp {
  updated_at: string;
  id: string;
  identity: CharacterIdentity;
  proficiencies: CharacterProficiencies;
  hit_points: CharacterHitPoints;
  ac: number;
  abilities: CharacterAbilityScores;
  conditions: string[];
  treasure: CharacterTreasure;
  notes: string;
  inventory: CharacterInventoryLedger;
  mounts_and_vehicles: CharacterMountOrVehicle[];
  strongholds: CharacterStrongholdAsset[];
  ruleset: "5.5e";
  economy_profile: CharacterEconomyProfile;
  spellcasting: CharacterSpellcastingProfile;
  progression: CharacterProgression;
  skills: CharacterSkills;
}

export interface CharacterListResp {
  characters: CharacterResp[];
}

export type Role = "user" | "assistant" | "system";

/** Server-owned classification in `meta.kind` (ADR-0015); absent means narrative. */
export type MessageKind = "narrative" | "admin";

export interface Message {
  id: string;
  client_message_id: string | null;
  role: Role | null;
  content: string | null;
  status: MessageStatus;
  canon: boolean;
  meta: Record<string, unknown> | null;
  created_at: string;
  updated_at: string;
}

/** Superseded content kept in `meta.revisions` (ADR-0011). */
export interface MessageRevision {
  content: string;
  replaced_at: string;
  reason: "edit" | "regenerate";
}

export interface SessionCreateResp {
  session_id: string;
  capabilities: Record<string, unknown>;
}

export interface CampaignSetup {
  prompt: string;
  selected_entity_ids: string[];
}

export interface CampaignPromptSuggestionReq {
  brief?: string | null;
  character?: CharacterResp | null;
  selected_entity_ids?: string[];
}

export interface CampaignPromptSuggestionResp {
  prompt: string;
}

export interface OpeningNarrationResp {
  id: string;
  role: string;
  content: string;
  status: string;
  meta: Record<string, unknown>;
}

export interface MessageListResp {
  messages: Message[];
  next_cursor?: string | null;
  total?: number | null;
}

export type EntityKind =
  | "npc"
  | "place"
  | "faction"
  | "quest"
  | "item"
  | "other";

export type EntityStatus = "canon" | "pending" | "rejected";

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
  entities: WorldEntity[];
}

export interface WorldEntityCreateReq {
  session_id?: string | null;
  kind: EntityKind;
  name: string;
  aliases?: string[];
  notes?: string;
  status?: EntityStatus;
}

export interface WorldEntityUpdateReq {
  kind?: EntityKind;
  name?: string;
  aliases?: string[];
  notes?: string;
  status?: EntityStatus;
}

export interface ReferenceRecordBase {
  id: string;
  name: string;
  edition: "5e" | "5.5e" | null;
  source: string;
  publisher: string | null;
  third_party: boolean;
  source_key: string;
  document_key?: string;
  document_version?: string | null;
  description?: string;
  residual?: Record<string, unknown>;
}

export interface ReferenceCatalogPageResp<T> {
  dataset: string;
  page: number;
  page_size: number;
  total: number;
  next_page: number | null;
  entries: T[];
}

export interface SpeciesTrait {
  name: string;
  desc: string;
  order?: number | null;
  type?: string | null;
}

export interface SpeciesResidual extends Record<string, unknown> {
  desc?: string;
  is_subspecies?: boolean;
  subspecies_of?: string | null;
  traits?: SpeciesTrait[];
}

export interface Species extends ReferenceRecordBase {
  creature_type?: string;
  character_creation_implications?: string;
  residual?: SpeciesResidual;
}

export interface SpeciesListResp {
  species: Species[];
}

export interface BackgroundBenefit {
  name: string;
  description: string;
  type: string;
}

export interface Background extends ReferenceRecordBase {
  description: string;
  benefits: BackgroundBenefit[] | null;
}

export interface BackgroundListResp {
  backgrounds: Background[];
}

export interface Armor extends ReferenceRecordBase {
  category: string;
  ac_base: number;
  ac_add_dexmod: boolean;
  ac_cap_dexmod: number | null;
  grants_stealth_disadvantage: boolean;
  strength_score_required: number | null;
}

export interface Condition extends ReferenceRecordBase {
  description: string;
}

export interface FeatBenefit {
  name: string | null;
  desc: string;
  type: string | null;
}

export interface Feat extends ReferenceRecordBase {
  type: string | null;
  prerequisite: string | null;
  description: string;
  benefits: FeatBenefit[];
}

export interface MagicItem extends ReferenceRecordBase {
  type: string | null;
  rarity: string | null;
  requires_attunement: boolean;
  attunement_detail: string | null;
  description: string;
}

export interface Section extends ReferenceRecordBase {
  parent: string | null;
  description: string;
}

export interface Spell extends ReferenceRecordBase {
  level: number;
  school: string | null;
  classes: string[];
  casting_time: string;
  range: number | null;
  range_text: string;
  range_unit: string | null;
  duration: string;
  concentration: boolean;
  ritual: boolean;
  verbal: boolean;
  somatic: boolean;
  material: boolean;
  material_specified: string;
  saving_throw_ability: string | null;
  attack_roll: boolean;
  damage_roll: string;
  damage_types: string[];
  description: string;
  higher_level: string;
}

export interface WeaponPropertyDetail {
  detail: string | null;
  property: {
    name: string;
    desc: string;
    type: string | null;
  };
}

export interface WeaponResidual extends Record<string, unknown> {
  properties?: WeaponPropertyDetail[];
}

export interface Weapon extends ReferenceRecordBase {
  damage_dice: string | null;
  damage_type: string | null;
  distance_unit: string | null;
  is_improvised: boolean;
  is_simple: boolean;
  long_range: number;
  range: number;
  properties: string[];
  residual?: WeaponResidual;
}

export interface WeaponListResp {
  weapons: Weapon[];
}

export interface ClassFeatureGainedAt {
  level: number;
  detail: string | null;
}

export interface ClassNamedValue {
  name: string;
}

export interface ClassFeatureTableRow {
  level: number;
  column_value: string;
}

export interface ClassFeature {
  key: string;
  name: string;
  desc: string;
  feature_type: string;
  gained_at: ClassFeatureGainedAt[];
  data_for_class_table?: ClassFeatureTableRow[];
}

export interface ClassSubclassRef {
  key: string;
  name: string;
}

export interface ClassCatalogEntry extends ReferenceRecordBase {
  caster_type: string | null;
  description: string;
  features: ClassFeature[];
  hit_dice: string | null;
  primary_abilities: Array<string | ClassNamedValue>;
  saving_throws: Array<string | ClassNamedValue>;
  subclass_of: ClassSubclassRef | null;
}

export interface ClassCatalogListResp {
  classes: ClassCatalogEntry[];
}

export interface CampaignNote {
  id: string;
  session_id: string;
  title: string;
  content: string;
  created_at: string;
  updated_at: string;
}

export interface CampaignNoteListResp {
  notes: CampaignNote[];
}

export interface CampaignNoteCreateReq {
  title: string;
  content?: string;
}

export interface CampaignNoteUpdateReq {
  title?: string;
  content?: string;
}

export interface Rule extends ReferenceRecordBase {
  description: string;
  vector?: number[];
}

export interface RuleListResp {
  rules: Rule[];
}

export interface StatEntry {
  name: string;
  desc: string;
  usage?: string | null;
  cost?: number | null;
}

export interface CreatureNamedValue {
  key?: string;
  name: string;
}

export interface AbilityScores {
  strength: number;
  dexterity: number;
  constitution: number;
  intelligence: number;
  wisdom: number;
  charisma: number;
}

export type CreatureDamageType = string | CreatureNamedValue;

export interface CreatureActionAttack {
  name?: string | null;
  attack_type?: string | null;
  to_hit_mod?: number | null;
  reach?: number | null;
  range?: number | null;
  long_range?: number | null;
  distance_unit?: string | null;
  damage_die_count?: number | null;
  damage_die_type?: string | null;
  damage_type?: CreatureDamageType | null;
  damage_bonus?: number | null;
  extra_damage_die_count?: number | null;
  extra_damage_die_type?: string | null;
  extra_damage_type?: CreatureDamageType | null;
  extra_damage_bonus?: number | null;
  target_creature_only?: boolean | null;
}

export interface CreatureResidualAction {
  name?: string | null;
  attacks?: CreatureActionAttack[] | null;
}

export interface CreatureResidual extends Record<string, unknown> {
  initiative_bonus?: number | null;
  modifiers?: Partial<Record<keyof AbilityScores, number | null>>;
  category?: string | null;
  environments?: CreatureNamedValue[] | null;
  normal_sight_range?: number | null;
  blindsight_range?: number | null;
  darkvision_range?: number | null;
  tremorsense_range?: number | null;
  truesight_range?: number | null;
  actions?: CreatureResidualAction[] | null;
}

export interface Creature extends ReferenceRecordBase {
  size: string;
  type: string;
  alignment: string;
  armor_class: number | null;
  armor_detail: string;
  hit_points: number | null;
  hit_dice: string;
  speed: Record<string, number>;
  ability_scores: AbilityScores;
  saving_throws: Record<string, number>;
  skill_bonuses: Record<string, number>;
  damage_vulnerabilities: string;
  damage_resistances: string;
  damage_immunities: string;
  condition_immunities: string;
  passive_perception: number | null;
  senses: Record<string, number>;
  languages: string;
  cr: number;
  experience_points: number | null;
  traits: StatEntry[];
  actions: StatEntry[];
  bonus_actions: StatEntry[];
  reactions: StatEntry[];
  legendary_actions: StatEntry[];
  residual?: CreatureResidual;
}

export interface CreatureListResp {
  creatures: Creature[];
}

export interface CreatureNarrativeAudit {
  forbidden_hits: string[];
  mechanics_leaks: string[];
  second_person_hits: string[];
}

export interface CreatureNarrativeMessage {
  role: string;
  content: string;
}

export interface CreatureNarrativeBase {
  debug_enabled: boolean;
  document_key: string | null;
  document_version: string | null;
  id: string;
  name: string;
  publisher: string | null;
  source: string | null;
  source_file?: string | null;
  source_key: string;
}

export interface CreatureNarrativeClean extends CreatureNarrativeBase {
  state: "clean";
  audit: CreatureNarrativeAudit;
  model: string;
  messages: CreatureNarrativeMessage[];
  narrative: string;
  source_file: string;
  template: string;
}

export interface CreatureNarrativeNeedsReview extends CreatureNarrativeBase {
  state: "needs_review";
  evidence: CreatureNarrativeAudit;
  model: string;
  reason: string;
  source_file: string;
  template: string;
}

export interface CreatureNarrativeUnavailable extends CreatureNarrativeBase {
  state: "unavailable";
  evidence: Record<string, unknown>;
  reason: string;
}

export type CreatureNarrativeResp =
  | CreatureNarrativeClean
  | CreatureNarrativeNeedsReview
  | CreatureNarrativeUnavailable;

export interface ToolInfo {
  name: string;
  module: string | null;
  description: string;
}

export interface ToolListResp {
  tools: ToolInfo[];
}

export type CombatSide = "player" | "ally" | "hostile";

export interface EncounterParticipant {
  id: string;
  name: string;
  side: CombatSide;
  initiative: number;
  hp_current: number;
  hp_max: number;
  conditions: string[];
  character_link: boolean;
  order: number;
}

export interface Encounter {
  id: string;
  active: boolean;
  round: number;
  active_participant_id: string | null;
  participants: EncounterParticipant[];
}

export interface EncounterParticipantCreate {
  name: string;
  side: CombatSide;
  initiative: number;
  hp_current: number;
  hp_max: number;
  conditions: string[];
  character_link: boolean;
}

export interface WsSnapshotEvent {
  type: "snapshot";
  session_id: string;
  entries: Message[];
  snapshot_at: string;
}

export interface WsEntryEvent {
  type: "entry";
  entry: Message;
}

export interface WsDoneEvent {
  type: "done";
  message_id: string;
  reply_id: string;
}

export interface WsStatusEvent {
  type: "status";
  queue_position: number | null;
  estimated_wait_seconds: number | null;
}

export interface WsErrorEvent {
  type: "error";
  message: string;
  message_id?: string;
}

export interface WsTokenEvent {
  type: "token";
  message_id: string;
  content: string;
}

export interface WsCancelledEvent {
  type: "cancelled";
  message_id: string;
}

export type WsEvent =
  | WsSnapshotEvent
  | WsEntryEvent
  | WsDoneEvent
  | WsStatusEvent
  | WsErrorEvent
  | WsTokenEvent
  | WsCancelledEvent;

export type ModalKind =
  | "about"
  | "diary"
  | "feature"
  | "worldBuilder"
  | "newCampaign"
  | "characterCreator"
  | "characterRoster"
  | "speciesBrowser";
