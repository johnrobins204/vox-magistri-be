import type { CharacterPath, CharacterPathValue } from '../../../shared/lib/character'
import { useEffect, useRef, useState } from 'react'
import '../../../styles/modules/CharacterWizardModal.module.css'
import { normalizeCharacter, type Character } from '../../../shared/lib/character'
import {
  STEP_HEADINGS,
  setCharacterPath,
} from '../wizard/characterWizardTypes'
import { IdentityOriginStep } from '../wizard/steps/IdentityOriginStep'
import { ProgressionStep } from '../wizard/steps/ProgressionStep'
import { AbilitiesProficienciesStep } from '../wizard/steps/AbilitiesProficienciesStep'
import { CombatResourcesStep } from '../wizard/steps/CombatResourcesStep'
import { EquipmentTreasureStep } from '../wizard/steps/EquipmentTreasureStep'
import { SpellcastingStep } from '../wizard/steps/SpellcastingStep'
import { StoryStep } from '../wizard/steps/StoryStep'
import { AssetsStep } from '../wizard/steps/AssetsStep'
import { RecordStep } from '../wizard/steps/RecordStep'

export interface CharacterEditorProps {
  initialCharacter: Character
  existing?: boolean
  onSave: (character: Character) => void
  onCancel: () => void
}

const STEPS = [
  IdentityOriginStep,
  ProgressionStep,
  AbilitiesProficienciesStep,
  CombatResourcesStep,
  EquipmentTreasureStep,
  SpellcastingStep,
  StoryStep,
  AssetsStep,
  RecordStep,
]

const slug = /^(?:|[a-z0-9]+(?:-[a-z0-9]+)*)$/
const spellSlug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/
const alignments = new Set([
  'lawful_good', 'neutral_good', 'chaotic_good', 'lawful_neutral',
  'true_neutral', 'chaotic_neutral', 'lawful_evil', 'neutral_evil',
  'chaotic_evil', 'unaligned',
])
const rarities = new Set([
  'common', 'uncommon', 'rare', 'very_rare', 'legendary', 'artifact', 'unique',
])
const slots = new Set([
  'main_hand', 'off_hand', 'two_hand', 'armor', 'shield', 'head', 'neck',
  'cloak', 'hands', 'ring_1', 'ring_2', 'waist', 'feet', 'none',
])
const recharge = new Set(['none', 'turn', 'dawn', 'short_rest', 'long_rest'])
const valuableCategories = new Set(['gem', 'art_object', 'trade_good', 'bullion', 'other'])
const armorCategories = new Set(['light', 'medium', 'heavy', 'shield'])
const consumableCategories = new Set([
  'potion', 'scroll', 'ammunition', 'ration', 'poison', 'kit_supply', 'other',
])
const transportKinds = new Set(['mount', 'land_vehicle', 'water_vehicle', 'air_vehicle'])
const spellAbilities = new Set([
  'strength', 'dexterity', 'constitution', 'intelligence', 'wisdom', 'charisma',
])
const skillNames = new Set([
  'acrobatics', 'animal_handling', 'arcana', 'athletics', 'deception',
  'history', 'insight', 'intimidation', 'investigation', 'medicine',
  'nature', 'perception', 'performance', 'persuasion', 'religion',
  'sleight_of_hand', 'stealth', 'survival',
])

function validationErrors(character: Character): string[] {
  const errors: string[] = []
  const required = (path: string, value: string, max?: number) => {
    if (!value.trim()) errors.push(`${path} is required`)
    else if (max !== undefined && value.length > max) errors.push(`${path} is too long`)
  }
  const number = (path: string, value: number, min = -Infinity, max = Infinity) => {
    if (!Number.isFinite(value) || value < min || value > max) {
      errors.push(`${path} must be between ${min} and ${max}`)
    }
  }
  const timestamp = (path: string, value: string) => {
    if (!value || Number.isNaN(Date.parse(value))) errors.push(`${path} must be a timestamp`)
  }
  const checkSlug = (path: string, value: string, allowEmpty = true) => {
    if ((!allowEmpty && !value) || !slug.test(value)) errors.push(`${path} must be a slug`)
  }
  const item = (path: string, value: Character['inventory']['general_items'][number]) => {
    timestamp(`${path}.updated_at`, value.updated_at)
    required(`${path}.id`, value.id)
    required(`${path}.name`, value.name)
    number(`${path}.quantity`, value.quantity, 0)
    number(`${path}.unit_weight_lb`, value.unit_weight_lb, 0)
    number(`${path}.unit_value_gp`, value.unit_value_gp, 0)
    if (!rarities.has(value.rarity)) errors.push(`${path}.rarity has an invalid value`)
  }
  const treasure = (path: string, value: Character['treasure']) => {
    timestamp(`${path}.updated_at`, value.updated_at)
    timestamp(`${path}.purse.updated_at`, value.purse.updated_at)
    for (const key of ['cp', 'sp', 'ep', 'gp', 'pp'] as const) {
      number(`${path}.purse.${key}`, value.purse[key], 0)
    }
    number(`${path}.coin_weight_divisor`, value.coin_weight_divisor, 1)
    value.valuables.forEach((entry, index) => {
      const valuablePath = `${path}.valuables.${index}`
      timestamp(`${valuablePath}.updated_at`, entry.updated_at)
      required(`${valuablePath}.name`, entry.name, 120)
      if (!valuableCategories.has(entry.category)) {
        errors.push(`${valuablePath}.category has an invalid value`)
      }
      number(`${valuablePath}.quantity`, entry.quantity, 1)
      number(`${valuablePath}.unit_value_gp`, Number(entry.unit_value_gp), 0)
      number(`${valuablePath}.unit_weight_lb`, Number(entry.unit_weight_lb), 0)
    })
  }

  timestamp('updated_at', character.updated_at)
  required('id', character.id, 64)
  if (character.ruleset !== '5.5e') errors.push('ruleset must be 5.5e')
  timestamp('identity.updated_at', character.identity.updated_at)
  required('identity.name', character.identity.name, 60)
  ;['species_slug', 'subspecies_slug', 'background_slug'].forEach((key) =>
    checkSlug(`identity.${key}`, character.identity[key as 'species_slug']))
  if (character.identity.alignment !== null && !alignments.has(character.identity.alignment)) {
    errors.push('identity.alignment has an invalid value')
  }
  ;([
    ['pronouns', 80], ['age', 80], ['height', 40], ['weight', 40],
    ['eyes', 80], ['skin', 80], ['hair', 80], ['appearance', 2000],
  ] as const).forEach(([key, max]) => {
    if (character.identity[key].length > max) errors.push(`identity.${key} is too long`)
  })
  if (character.identity.personality_traits.length > 10 ||
      character.identity.ideals.length > 10 ||
      character.identity.bonds.length > 10 ||
      character.identity.flaws.length > 10) {
    errors.push('identity story lists may contain at most 10 entries')
  }
  for (const key of ['personality_traits', 'ideals', 'bonds', 'flaws'] as const) {
    character.identity[key].forEach((value, index) => {
      required(`identity.${key}.${index}`, value, 300)
    })
  }
  if (character.notes.length > 4000) errors.push('notes is too long')
  if (character.identity.backstory.length > 10000) errors.push('identity.backstory is too long')

  timestamp('progression.updated_at', character.progression.updated_at)
  number('progression.xp', character.progression.xp, 0)
  character.progression.classes.forEach((entry, index) => {
    const path = `progression.classes.${index}`
    timestamp(`${path}.updated_at`, entry.updated_at)
    required(`${path}.class_slug`, entry.class_slug)
    number(`${path}.level`, entry.level, 1, 20)
    number(`${path}.hit_die_sides`, entry.hit_die_sides, 4, 12)
    number(`${path}.hit_dice_used`, entry.hit_dice_used, 0)
  })

  timestamp('abilities.updated_at', character.abilities.updated_at)
  for (const key of ['strength', 'dexterity', 'constitution', 'intelligence', 'wisdom', 'charisma'] as const) {
    number(`abilities.${key}`, character.abilities[key], 0, 30)
  }
  timestamp('proficiencies.updated_at', character.proficiencies.updated_at)
  timestamp('skills.updated_at', character.skills.updated_at)
  for (const key of ['saving_throws'] as const) {
    character.proficiencies[key].forEach((value, index) => {
      if (!spellAbilities.has(value)) {
        errors.push(`proficiencies.${key}.${index} has an invalid value`)
      }
    })
  }
  for (const key of ['half_skills', 'skills', 'expertise'] as const) {
    character.proficiencies[key].forEach((value, index) => {
      if (!skillNames.has(value)) errors.push(`proficiencies.${key}.${index} has an invalid value`)
    })
  }
  for (const key of ['misc_skill_bonuses', 'passive_bonuses'] as const) {
    for (const mapKey of Object.keys(character.skills[key])) {
      if (!skillNames.has(mapKey)) errors.push(`skills.${key}.${mapKey} has an invalid key`)
    }
  }
  for (const mapKey of Object.keys(character.skills.misc_save_bonuses)) {
    if (!spellAbilities.has(mapKey)) {
      errors.push(`skills.misc_save_bonuses.${mapKey} has an invalid key`)
    }
  }

  number('ac', character.ac, 0, 30)
  if (character.conditions.length > 8) errors.push('conditions may contain at most 8 entries')
  character.conditions.forEach((condition, index) => required(`conditions.${index}`, condition, 40))
  timestamp('hit_points.updated_at', character.hit_points.updated_at)
  number('hit_points.current', character.hit_points.current, 0, 999)
  number('hit_points.maximum', character.hit_points.maximum, 1, 999)
  number('hit_points.temporary', character.hit_points.temporary, 0, 999)
  number('hit_points.death_successes', character.hit_points.death_successes, 0, 3)
  number('hit_points.death_failures', character.hit_points.death_failures, 0, 3)
  timestamp('economy_profile.updated_at', character.economy_profile.updated_at)
  timestamp('economy_profile.combat_stats.updated_at', character.economy_profile.combat_stats.updated_at)
  const combat = character.economy_profile.combat_stats
  for (const key of ['speed_walk', 'speed_fly', 'speed_swim', 'speed_climb', 'speed_burrow'] as const) {
    number(`economy_profile.combat_stats.${key}`, combat[key], 0)
  }
  number('economy_profile.combat_stats.armor_class', combat.armor_class, 0, 30)
  timestamp('economy_profile.resources.updated_at', character.economy_profile.resources.updated_at)
  for (const collection of ['features', 'inventory_charges'] as const) {
    Object.entries(character.economy_profile.resources[collection]).forEach(([key, rawResource]) => {
      const path = `economy_profile.resources.${collection}.${key}`
      if (!key) errors.push(`${path} has an empty key`)
      const resource = (rawResource ?? {}) as Record<string, unknown>
      const updatedAt = typeof resource.updated_at === 'string' ? resource.updated_at : ''
      const remaining = typeof resource.remaining === 'number' ? resource.remaining : 0
      const maximum = typeof resource.maximum === 'number' ? resource.maximum : 0
      timestamp(`${path}.updated_at`, updatedAt)
      number(`${path}.remaining`, remaining, 0)
      number(`${path}.maximum`, maximum, 0)
      if (remaining > maximum) errors.push(`${path}.remaining exceeds maximum`)
      if (!recharge.has(String(resource.recharge_on ?? ''))) errors.push(`${path}.recharge_on has an invalid value`)
    })
  }

  treasure('treasure', character.treasure)
  timestamp('inventory.updated_at', character.inventory.updated_at)
  timestamp('inventory.equipment.updated_at', character.inventory.equipment.updated_at)
  number('inventory.equipment.max_attuned_items', character.inventory.equipment.max_attuned_items, 1, 6)
  character.inventory.equipment.weapons.forEach((entry, index) => {
    const path = `inventory.equipment.weapons.${index}`
    item(path, entry)
    if (!slots.has(entry.equipped_slot)) errors.push(`${path}.equipped_slot has an invalid value`)
    number(`${path}.range_normal`, entry.range_normal, 0)
    number(`${path}.range_long`, entry.range_long, 0)
  })
  character.inventory.equipment.armor.forEach((entry, index) => {
    const path = `inventory.equipment.armor.${index}`
    item(path, entry)
    if (!armorCategories.has(entry.armor_category)) {
      errors.push(`${path}.armor_category has an invalid value`)
    }
    number(`${path}.base_ac`, entry.base_ac, 0)
    number(`${path}.min_strength`, entry.min_strength, 0)
  })
  character.inventory.equipment.wondrous_items.forEach((entry, index) => {
    const path = `inventory.equipment.wondrous_items.${index}`
    item(path, entry)
    if (entry.max_charges !== null) number(`${path}.max_charges`, entry.max_charges, 0)
    if (entry.charges_remaining !== null) number(`${path}.charges_remaining`, entry.charges_remaining, 0)
  })
  character.inventory.consumables.forEach((entry, index) => {
    const path = `inventory.consumables.${index}`
    item(path, entry)
    if (!consumableCategories.has(entry.consumable_category)) {
      errors.push(`${path}.consumable_category has an invalid value`)
    }
  })
  character.inventory.general_items.forEach((entry, index) => item(`inventory.general_items.${index}`, entry))
  character.inventory.quest_items.forEach((entry, index) => item(`inventory.quest_items.${index}`, entry))
  character.inventory.containers.forEach((entry, index) => {
    const path = `inventory.containers.${index}`
    timestamp(`${path}.updated_at`, entry.updated_at)
    required(`${path}.id`, entry.id)
    required(`${path}.name`, entry.name)
    number(`${path}.tare_weight_lb`, entry.tare_weight_lb, 0)
    number(`${path}.capacity_lb`, entry.capacity_lb, 0)
    number(`${path}.weight_reduction_factor`, entry.weight_reduction_factor, 0, 1)
  })

  timestamp('spellcasting.updated_at', character.spellcasting.updated_at)
  if (
    character.spellcasting.spellcasting_ability !== null &&
    !spellAbilities.has(character.spellcasting.spellcasting_ability)
  ) {
    errors.push('spellcasting.spellcasting_ability has an invalid value')
  }
  const pools = Object.entries(character.spellcasting.slots)
  const slotPools = character.spellcasting.pact_slots
    ? [...pools, ['pact_slots', character.spellcasting.pact_slots] as const]
    : pools
  slotPools.forEach(([key, pool]) => {
    const path = key === 'pact_slots' ? 'spellcasting.pact_slots' : `spellcasting.slots.${key}`
    timestamp(`${path}.updated_at`, pool.updated_at)
    number(`${path}.slot_level`, pool.slot_level, 1, 9)
    if (key !== 'pact_slots' && key !== String(pool.slot_level)) errors.push(`${path}.slot_level must match its map key`)
    number(`${path}.max_slots`, pool.max_slots, 0, 10)
    number(`${path}.used_slots`, pool.used_slots, 0, 10)
    if (pool.used_slots > pool.max_slots) errors.push(`${path}.used_slots exceeds maximum`)
  })
  character.spellcasting.spells.forEach((entry, index) => {
    const path = `spellcasting.spells.${index}`
    timestamp(`${path}.updated_at`, entry.updated_at)
    if (!spellSlug.test(entry.spell_slug)) errors.push(`${path}.spell_slug must be a slug`)
  })

  character.mounts_and_vehicles.forEach((entry, index) => {
    const path = `mounts_and_vehicles.${index}`
    timestamp(`${path}.updated_at`, entry.updated_at)
    required(`${path}.id`, entry.id)
    required(`${path}.name`, entry.name)
    if (!transportKinds.has(entry.kind)) errors.push(`${path}.kind has an invalid value`)
    number(`${path}.armor_class`, entry.armor_class, 0)
    number(`${path}.max_hp`, entry.max_hp, 1)
    number(`${path}.current_hp`, entry.current_hp, 0)
  })
  character.strongholds.forEach((entry, index) => {
    const path = `strongholds.${index}`
    timestamp(`${path}.updated_at`, entry.updated_at)
    required(`${path}.id`, entry.id)
    required(`${path}.name`, entry.name)
    treasure(`${path}.treasury`, entry.treasury)
    number(`${path}.upkeep_gp_per_tenday`, entry.upkeep_gp_per_tenday, 0)
    entry.facilities.forEach((facility, facilityIndex) => {
      const facilityPath = `${path}.facilities.${facilityIndex}`
      timestamp(`${facilityPath}.updated_at`, facility.updated_at)
      required(`${facilityPath}.id`, facility.id)
      required(`${facilityPath}.name`, facility.name)
      number(`${facilityPath}.tier`, facility.tier, 1, 5)
    })
    entry.retainers.forEach((retainer, retainerIndex) => {
      const retainerPath = `${path}.retainers.${retainerIndex}`
      timestamp(`${retainerPath}.updated_at`, retainer.updated_at)
      required(`${retainerPath}.id`, retainer.id)
      required(`${retainerPath}.name`, retainer.name)
      number(`${retainerPath}.wage_gp_per_day`, retainer.wage_gp_per_day, 0)
      number(`${retainerPath}.loyalty`, retainer.loyalty, 0, 20)
    })
  })
  return errors
}

export function CharacterEditor({
  initialCharacter,
  existing = false,
  onSave,
  onCancel,
}: CharacterEditorProps) {
  const [draft, setDraft] = useState(() => structuredClone(initialCharacter))
  const [stepIndex, setStepIndex] = useState(0)
  const [error, setError] = useState('')
  const headingRef = useRef<HTMLHeadingElement>(null)

  useEffect(() => {
    void stepIndex
    headingRef.current?.focus()
  }, [stepIndex])

  useEffect(() => {
    const cancel = (event: KeyboardEvent) => {
      if (event.key === 'Escape') onCancel()
    }
    document.addEventListener('keydown', cancel)
    return () => document.removeEventListener('keydown', cancel)
  }, [onCancel])

  const patch = <P extends CharacterPath>(path: P, value: CharacterPathValue<P>) => {
    setDraft((current) => setCharacterPath(current, path, value))
    setError('')
  }
  const validate = () => {
    const errors = validationErrors(draft)
    if (errors.length > 0) {
      setError(errors[0])
      return false
    }
    setError('')
    return true
  }
  const Step = STEPS[stepIndex]

  return (
    <section
      className="character-wizard"
      data-step={stepIndex}
      aria-label={existing ? 'Edit character' : 'Create character'}
    >
      <nav className="wizard-nav" aria-label="Character sheet steps">
        <ol className="wizard-steps">
          {STEP_HEADINGS.map((heading, index) => (
            <li
              key={heading}
              className="wizard-step"
              data-step-label
              aria-current={index === stepIndex ? 'step' : undefined}
            >
              {heading}
            </li>
          ))}
        </ol>
      </nav>
      <h2
        ref={headingRef}
        className="wizard-step-heading"
        tabIndex={-1}
        data-wizard-heading
      >
        {STEP_HEADINGS[stepIndex]}
      </h2>
      {error ? <p role="alert">{error}</p> : null}
      <div className="wizard-step-body">
        <Step draft={draft} onPatch={patch} />
      </div>
      <footer className="modal-actions wizard-footer-actions">
        <button type="button" className="ghost" onClick={onCancel}>Cancel</button>
        <button
          type="button"
          className="ghost"
          disabled={stepIndex === 0}
          onClick={() => {
            setError('')
            setStepIndex((current) => Math.max(0, current - 1))
          }}
        >
          Previous
        </button>
        {stepIndex < STEPS.length - 1 ? (
          <button
            type="button"
            className="button"
            onClick={() => {
              if (validate()) setStepIndex((current) => current + 1)
            }}
          >
            Next
          </button>
        ) : (
          <button
            type="button"
            className="button"
            onClick={() => {
              if (validate()) onSave(normalizeCharacter(draft))
            }}
          >
            Save character
          </button>
        )}
      </footer>
    </section>
  )
}
