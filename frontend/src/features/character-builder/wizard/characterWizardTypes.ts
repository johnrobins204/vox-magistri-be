import { createElement, type ReactNode } from 'react'
import { setCharacterPath, type Character, type CharacterPath, type CharacterPathValue } from '../../../shared/lib/character'
export { setCharacterPath }

export interface CharacterWizardStepProps {
  draft: Character
  onPatch: <P extends CharacterPath>(path: P, value: CharacterPathValue<P>) => void
}

export const STEP_HEADINGS = [
  'Identity & Origin',
  'Class & Progression',
  'Abilities & Proficiencies',
  'Combat & Resources',
  'Equipment & Treasure',
  'Spellcasting',
  'Story',
  'Assets',
  'Record',
] as const

const ownership: Array<{ heading: (typeof STEP_HEADINGS)[number], paths: string[] }> = [
  {
    heading: STEP_HEADINGS[0],
    paths: [
      'identity.updated_at', 'identity.species_slug', 'identity.subspecies_slug',
      'identity.background_slug', 'identity.alignment', 'identity.pronouns', 'identity.name',
      'identity.age', 'identity.height', 'identity.weight', 'identity.eyes', 'identity.skin',
      'identity.hair', 'identity.appearance',
    ],
  },
  {
    heading: STEP_HEADINGS[1],
    paths: [
      'progression.updated_at', 'progression.xp', 'progression.milestone_leveling',
      'progression.feats[]', 'progression.classes[].updated_at',
      'progression.classes[].class_slug', 'progression.classes[].subclass_slug',
      'progression.classes[].level', 'progression.classes[].hit_die_sides',
      'progression.classes[].hit_dice_used',
    ],
  },
  {
    heading: STEP_HEADINGS[2],
    paths: [
      'abilities.updated_at', 'abilities.strength', 'abilities.dexterity',
      'abilities.constitution', 'abilities.intelligence', 'abilities.wisdom',
      'abilities.charisma', 'proficiencies.updated_at', 'proficiencies.saving_throws[]',
      'proficiencies.half_skills[]', 'proficiencies.skills[]', 'proficiencies.expertise[]',
      'proficiencies.armor[]', 'proficiencies.weapons[]', 'proficiencies.tools[]',
      'proficiencies.languages[]', 'skills.updated_at', 'skills.misc_skill_bonuses{}',
      'skills.misc_save_bonuses{}', 'skills.passive_bonuses{}',
    ],
  },
  {
    heading: STEP_HEADINGS[3],
    paths: [
      'ac', 'conditions[]', 'hit_points.updated_at', 'hit_points.current',
      'hit_points.maximum', 'hit_points.temporary', 'hit_points.hit_dice_current{}',
      'hit_points.hit_dice_max{}', 'hit_points.death_successes', 'hit_points.death_failures',
      'economy_profile.updated_at', 'economy_profile.combat_stats.updated_at',
      'economy_profile.combat_stats.speed_walk', 'economy_profile.combat_stats.speed_fly',
      'economy_profile.combat_stats.speed_swim', 'economy_profile.combat_stats.speed_climb',
      'economy_profile.combat_stats.speed_burrow', 'economy_profile.combat_stats.armor_class',
      'economy_profile.combat_stats.initiative_bonus',
      'economy_profile.combat_stats.passive_perception',
      'economy_profile.combat_stats.passive_investigation',
      'economy_profile.combat_stats.passive_insight', 'economy_profile.resources.updated_at',
      'economy_profile.resources.features{}.updated_at',
      'economy_profile.resources.features{}.remaining',
      'economy_profile.resources.features{}.maximum',
      'economy_profile.resources.features{}.recharge_on',
      'economy_profile.resources.inventory_charges{}.updated_at',
      'economy_profile.resources.inventory_charges{}.remaining',
      'economy_profile.resources.inventory_charges{}.maximum',
      'economy_profile.resources.inventory_charges{}.recharge_on',
    ],
  },
  {
    heading: STEP_HEADINGS[4],
    paths: [
      'treasure.updated_at', 'treasure.purse.updated_at', 'treasure.purse.cp',
      'treasure.purse.sp', 'treasure.purse.ep', 'treasure.purse.gp', 'treasure.purse.pp',
      'treasure.valuables[].updated_at', 'treasure.valuables[].name',
      'treasure.valuables[].category', 'treasure.valuables[].unit_value_gp',
      'treasure.valuables[].quantity', 'treasure.valuables[].unit_weight_lb',
      'treasure.valuables[].appraised', 'treasure.valuables[].notes',
      'treasure.valuables[].location', 'treasure.coin_weight_divisor',
      'inventory.updated_at', 'inventory.equipment.updated_at',
      'inventory.equipment.max_attuned_items',
      ...[
        'updated_at', 'id', 'item_slug', 'name', 'quantity', 'unit_weight_lb',
        'unit_value_gp', 'rarity', 'magical', 'requires_attunement', 'attuned',
        'container_id', 'notes',
      ].flatMap((leaf) => [
        `inventory.equipment.weapons[].${leaf}`,
        `inventory.equipment.armor[].${leaf}`,
        `inventory.equipment.wondrous_items[].${leaf}`,
        `inventory.consumables[].${leaf}`,
        `inventory.general_items[].${leaf}`,
        `inventory.quest_items[].${leaf}`,
      ]),
      'inventory.equipment.weapons[].weapon_slug',
      'inventory.equipment.weapons[].equipped_slot',
      'inventory.equipment.weapons[].damage_dice',
      'inventory.equipment.weapons[].damage_type',
      'inventory.equipment.weapons[].versatile_dice',
      'inventory.equipment.weapons[].weapon_properties[]',
      'inventory.equipment.weapons[].range_normal',
      'inventory.equipment.weapons[].range_long',
      'inventory.equipment.weapons[].attack_bonus',
      'inventory.equipment.weapons[].damage_bonus',
      'inventory.equipment.armor[].armor_slug',
      'inventory.equipment.armor[].armor_category',
      'inventory.equipment.armor[].equipped',
      'inventory.equipment.armor[].base_ac',
      'inventory.equipment.armor[].ac_bonus',
      'inventory.equipment.armor[].min_strength',
      'inventory.equipment.armor[].stealth_disadvantage',
      'inventory.equipment.wondrous_items[].equipped_slot',
      'inventory.equipment.wondrous_items[].max_charges',
      'inventory.equipment.wondrous_items[].charges_remaining',
      'inventory.equipment.wondrous_items[].recharge_formula',
      'inventory.equipment.wondrous_items[].ac_bonus',
      'inventory.consumables[].consumable_category',
      'inventory.consumables[].effect_summary', 'inventory.consumables[].heal_dice',
      'inventory.consumables[].spell_slug', 'inventory.quest_items[].quest_slug',
      'inventory.quest_items[].origin_location', 'inventory.quest_items[].is_key_item',
      'inventory.quest_items[].revealed_lore[]', 'inventory.quest_items[].handed_over_to',
      'inventory.containers[].updated_at', 'inventory.containers[].id',
      'inventory.containers[].item_slug', 'inventory.containers[].name',
      'inventory.containers[].tare_weight_lb', 'inventory.containers[].capacity_lb',
      'inventory.containers[].weight_reduction_factor', 'inventory.containers[].notes',
    ],
  },
  {
    heading: STEP_HEADINGS[5],
    paths: [
      'spellcasting.updated_at', 'spellcasting.spellcasting_ability',
      'spellcasting.slots{}.updated_at', 'spellcasting.slots{}.slot_level',
      'spellcasting.slots{}.max_slots', 'spellcasting.slots{}.used_slots',
      'spellcasting.pact_slots.updated_at', 'spellcasting.pact_slots.slot_level',
      'spellcasting.pact_slots.max_slots', 'spellcasting.pact_slots.used_slots',
      'spellcasting.spells[].updated_at', 'spellcasting.spells[].spell_slug',
      'spellcasting.spells[].prepared', 'spellcasting.spells[].always_prepared',
      'spellcasting.dc_bonus', 'spellcasting.attack_bonus',
    ],
  },
  {
    heading: STEP_HEADINGS[6],
    paths: [
      'identity.personality_traits[]', 'identity.ideals[]', 'identity.bonds[]',
      'identity.flaws[]', 'identity.backstory', 'notes',
    ],
  },
  {
    heading: STEP_HEADINGS[7],
    paths: [
      'mounts_and_vehicles[].updated_at', 'mounts_and_vehicles[].id',
      'mounts_and_vehicles[].name', 'mounts_and_vehicles[].kind',
      'mounts_and_vehicles[].creature_slug', 'mounts_and_vehicles[].armor_class',
      'mounts_and_vehicles[].max_hp', 'mounts_and_vehicles[].current_hp',
      'mounts_and_vehicles[].speed_ft', 'mounts_and_vehicles[].carrying_capacity_lb',
      'mounts_and_vehicles[].crew_required', 'mounts_and_vehicles[].passenger_capacity',
      'mounts_and_vehicles[].stabled_location', 'mounts_and_vehicles[].notes',
      'strongholds[].updated_at', 'strongholds[].id', 'strongholds[].name',
      'strongholds[].asset_type', 'strongholds[].location', 'strongholds[].treasury.updated_at',
      'strongholds[].treasury.purse.updated_at', 'strongholds[].treasury.purse.cp',
      'strongholds[].treasury.purse.sp', 'strongholds[].treasury.purse.ep',
      'strongholds[].treasury.purse.gp', 'strongholds[].treasury.purse.pp',
      'strongholds[].treasury.valuables[].updated_at',
      'strongholds[].treasury.valuables[].name',
      'strongholds[].treasury.valuables[].category',
      'strongholds[].treasury.valuables[].unit_value_gp',
      'strongholds[].treasury.valuables[].quantity',
      'strongholds[].treasury.valuables[].unit_weight_lb',
      'strongholds[].treasury.valuables[].appraised',
      'strongholds[].treasury.valuables[].notes',
      'strongholds[].treasury.valuables[].location',
      'strongholds[].treasury.coin_weight_divisor', 'strongholds[].upkeep_gp_per_tenday',
      'strongholds[].facilities[].updated_at', 'strongholds[].facilities[].id',
      'strongholds[].facilities[].name', 'strongholds[].facilities[].facility_type',
      'strongholds[].facilities[].tier', 'strongholds[].facilities[].operational',
      'strongholds[].facilities[].notes', 'strongholds[].retainers[].updated_at',
      'strongholds[].retainers[].id', 'strongholds[].retainers[].name',
      'strongholds[].retainers[].role', 'strongholds[].retainers[].wage_gp_per_day',
      'strongholds[].retainers[].loyalty', 'strongholds[].retainers[].notes',
      'strongholds[].notes',
    ],
  },
  { heading: STEP_HEADINGS[8], paths: ['updated_at', 'id', 'ruleset'] },
]

export const FIELD_OWNERSHIP = ownership

interface BaseFieldProps {
  path: string
  label: string
  onPatch: CharacterWizardStepProps['onPatch']
}

export function TextField({
  path, label, value, onPatch, multiline = false, maxLength, nullable = false,
}: BaseFieldProps & {
  value: string | null
  multiline?: boolean
  maxLength?: number
  nullable?: boolean
}) {
  return createElement('label', { className: 'form-field' },
    createElement('span', null, label),
    createElement(multiline ? 'textarea' : 'input', {
      'data-character-path': path,
      value: value ?? '',
      maxLength,
      rows: multiline ? 4 : undefined,
      onChange: (event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) =>
        onPatch(path as CharacterPath, (nullable && event.target.value === '' ? null : event.target.value) as never),
    }))
}

export function NumberField({
  path, label, value, onPatch, min, max, step = 1, nullable = false,
}: BaseFieldProps & {
  value: number | null
  min?: number
  max?: number
  step?: number
  nullable?: boolean
}) {
  return createElement('label', { className: 'form-field' },
    createElement('span', null, label),
    createElement('input', {
      type: 'number',
      'data-character-path': path,
      value: value ?? '',
      min,
      max,
      step,
      onChange: (event: React.ChangeEvent<HTMLInputElement>) =>
        onPatch(path as CharacterPath, (nullable && event.target.value === '' ? null : Number(event.target.value)) as never),
    }))
}

export function BooleanField({
  path, label, value, onPatch,
}: BaseFieldProps & { value: boolean }) {
  return createElement('label', { className: 'form-field' },
    createElement('input', {
      type: 'checkbox',
      'data-character-path': path,
      checked: value,
      onChange: (event: React.ChangeEvent<HTMLInputElement>) =>
        onPatch(path as CharacterPath, (event.target.checked) as never),
    }),
    createElement('span', null, label))
}

export type SelectOption = string | { value: string; label: string }

export function SelectField({
  path, label, value, options, onPatch, nullable = false,
}: BaseFieldProps & {
  value: string
  options: readonly SelectOption[]
  nullable?: boolean
}) {
  return createElement('label', { className: 'form-field' },
    createElement('span', null, label),
    createElement('select', {
      'data-character-path': path,
      value,
      onChange: (event: React.ChangeEvent<HTMLSelectElement>) =>
        onPatch(path as CharacterPath, (nullable && event.target.value === '' ? null : event.target.value) as never),
    },
    nullable ? createElement('option', { value: '' }, '—') : null,
    ...options.map((option) => { const v = typeof option === 'string' ? option : option.value; const l = typeof option === 'string' ? option : option.label; return createElement('option', { key: v, value: v }, l); })))
}

export function StringListField({
  path, label, values, onPatch, maxItems,
}: BaseFieldProps & { values: string[], maxItems?: number }) {
  return createElement('fieldset', { className: 'wizard-list' },
    createElement('legend', null, label),
    ...values.map((value, index) => createElement('div', { key: `${path}-${index}` },
      TextField({
        path: `${path}.${index}`,
        label: `${label} ${index + 1}`,
        value,
        onPatch,
      }),
      createElement('button', {
        type: 'button',
        onClick: () => onPatch(path as CharacterPath, (values.filter((_, candidate) => candidate !== index)) as never),
      }, `Remove ${label} ${index + 1}`))),
    createElement('button', {
      type: 'button',
      disabled: maxItems !== undefined && values.length >= maxItems,
      onClick: () => onPatch(path as CharacterPath, ([...values, '']) as never),
    }, `Add ${label}`))
}

export function NumberMapField({
  path, label, value, onPatch,
}: BaseFieldProps & { value: Record<string, number> }) {
  const rename = (oldKey: string, newKey: string) => {
    if (newKey === oldKey) return
    const entries = Object.entries(value).filter(([key]) => key !== oldKey)
    onPatch(path as CharacterPath, Object.fromEntries([...entries, [newKey, value[oldKey]]]) as never)
  }
  return createElement('fieldset', { className: 'wizard-map' },
    createElement('legend', null, label),
    ...Object.entries(value).map(([key, number]) => createElement('div', { key },
      createElement('label', { className: 'form-field' },
        createElement('span', null, `${label} key`),
        createElement('input', {
          'data-character-path': `${path}.${key}.__key`,
          value: key,
          onChange: (event: React.ChangeEvent<HTMLInputElement>) =>
            rename(key, event.target.value),
        })),
      NumberField({
        path: `${path}.${key}`,
        label: `${key || label} bonus`,
        value: number,
        onPatch,
      }),
      createElement('button', {
        type: 'button',
        onClick: () => onPatch(
          path as CharacterPath,
          Object.fromEntries(Object.entries(value).filter(([candidate]) => candidate !== key)) as never,
        ),
      }, `Remove ${key || label}`))),
    createElement('button', {
      type: 'button',
      onClick: () => onPatch(path as CharacterPath, { ...value, [`new_${Object.keys(value).length + 1}`]: 0 } as never),
    }, `Add ${label}`))
}

export function CollectionEditor<T>({
  path, label, values, createValue, renderItem, onPatch,
}: {
  path: string
  label: string
  values: T[]
  createValue: () => T
  renderItem: (value: T, index: number) => ReactNode
  onPatch: CharacterWizardStepProps['onPatch']
}) {
  return createElement('fieldset', { className: 'wizard-collection' },
    createElement('legend', null, label),
    ...values.map((value, index) => createElement('div', {
      key: `${path}-${index}`,
      className: 'wizard-collection-item',
    },
    renderItem(value, index),
    createElement('button', {
      type: 'button',
      onClick: () => onPatch(path as CharacterPath, (values.filter((_, candidate) => candidate !== index)) as never),
    }, `Remove ${label} ${index + 1}`))),
    createElement('button', {
      type: 'button',
      onClick: () => onPatch(path as CharacterPath, ([...values, createValue()]) as never),
    }, `Add ${label}`))
}
