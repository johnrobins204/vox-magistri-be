// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { newCharacter, type Character } from '../../../shared/lib/character'
import { CharacterWizard } from './CharacterWizard'
import { FIELD_OWNERSHIP, STEP_HEADINGS } from './characterWizardTypes'

function syntheticCharacter(): Character {
  const character = newCharacter()
  character.identity.personality_traits = ['Curious']
  character.progression.classes.push({
    updated_at: character.updated_at,
    class_slug: 'wizard',
    subclass_slug: 'evoker',
    level: 3,
    hit_die_sides: 6,
    hit_dice_used: 1,
  })
  character.hit_points.hit_dice_current = { d6: 2 }
  character.hit_points.hit_dice_max = { d6: 3 }
  character.skills.misc_skill_bonuses = { arcana: 1 }
  character.skills.misc_save_bonuses = { intelligence: 2 }
  character.skills.passive_bonuses = { perception: 3 }
  character.economy_profile.resources.features = {
    arcane_recovery: {
      updated_at: character.updated_at,
      remaining: 1,
      maximum: 1,
      recharge_on: 'long_rest',
    },
  }
  character.economy_profile.resources.inventory_charges = {
    wand: {
      updated_at: character.updated_at,
      remaining: 2,
      maximum: 4,
      recharge_on: 'dawn',
    },
  }
  character.treasure.valuables.push({
    updated_at: character.updated_at,
    name: 'Ruby',
    category: 'gem',
    unit_value_gp: 10,
    quantity: 1,
    unit_weight_lb: 0.1,
    appraised: true,
    notes: 'Bright',
    location: 'pouch',
  })
  character.inventory.equipment.weapons.push({
    updated_at: character.updated_at,
    id: 'weapon',
    item_slug: 'staff',
    name: 'Staff',
    quantity: 1,
    unit_weight_lb: 4,
    unit_value_gp: 2,
    rarity: 'common',
    magical: false,
    requires_attunement: false,
    attuned: false,
    container_id: null,
    notes: '',
    weapon_slug: 'quarterstaff',
    equipped_slot: 'main_hand',
    damage_dice: '1d6',
    damage_type: 'bludgeoning',
    versatile_dice: '1d8',
    weapon_properties: ['versatile'],
    range_normal: 5,
    range_long: 5,
    attack_bonus: 0,
    damage_bonus: 0,
  })
  character.inventory.equipment.armor.push({
    updated_at: character.updated_at,
    id: 'armor',
    item_slug: 'robes',
    name: 'Robes',
    quantity: 1,
    unit_weight_lb: 3,
    unit_value_gp: 1,
    rarity: 'common',
    magical: false,
    requires_attunement: false,
    attuned: false,
    container_id: null,
    notes: '',
    armor_slug: 'robes',
    armor_category: 'light',
    equipped: true,
    base_ac: 11,
    ac_bonus: 0,
    min_strength: 0,
    stealth_disadvantage: false,
  })
  character.inventory.equipment.wondrous_items.push({
    updated_at: character.updated_at,
    id: 'wondrous',
    item_slug: 'ring',
    name: 'Ring',
    quantity: 1,
    unit_weight_lb: 0,
    unit_value_gp: 5,
    rarity: 'rare',
    magical: true,
    requires_attunement: true,
    attuned: true,
    container_id: null,
    notes: '',
    equipped_slot: 'ring_1',
    max_charges: 3,
    charges_remaining: 2,
    recharge_formula: '1d3 dawn',
    ac_bonus: 0,
  })
  character.inventory.general_items.push({
    updated_at: character.updated_at,
    id: 'general',
    item_slug: 'rope',
    name: 'Rope',
    quantity: 1,
    unit_weight_lb: 5,
    unit_value_gp: 1,
    rarity: 'common',
    magical: false,
    requires_attunement: false,
    attuned: false,
    container_id: null,
    notes: '',
  })
  character.inventory.consumables.push({
    ...character.inventory.general_items[0],
    id: 'potion',
    consumable_category: 'potion',
    effect_summary: 'Healing',
    heal_dice: '2d4+2',
    spell_slug: '',
  })
  character.inventory.quest_items.push({
    ...character.inventory.general_items[0],
    id: 'quest',
    quest_slug: 'sigil',
    origin_location: 'tower',
    is_key_item: true,
    revealed_lore: ['A clue'],
    handed_over_to: '',
  })
  character.inventory.containers.push({
    updated_at: character.updated_at,
    id: 'bag',
    item_slug: 'backpack',
    name: 'Backpack',
    tare_weight_lb: 5,
    capacity_lb: 30,
    weight_reduction_factor: 1,
    notes: '',
  })
  character.spellcasting.slots = {
    2: {
      updated_at: character.updated_at,
      slot_level: 2,
      max_slots: 2,
      used_slots: 1,
    },
  }
  character.spellcasting.pact_slots = {
    updated_at: character.updated_at,
    slot_level: 3,
    max_slots: 2,
    used_slots: 0,
  }
  character.spellcasting.spells.push({
    updated_at: character.updated_at,
    spell_slug: 'mage-hand',
    prepared: true,
    always_prepared: false,
  })
  character.mounts_and_vehicles.push({
    updated_at: character.updated_at,
    id: 'mount',
    name: 'Juniper',
    kind: 'mount',
    creature_slug: 'horse',
    armor_class: 11,
    max_hp: 19,
    current_hp: 15,
    speed_ft: 60,
    carrying_capacity_lb: 540,
    crew_required: 0,
    passenger_capacity: 1,
    stabled_location: 'inn',
    notes: '',
  })
  character.strongholds.push({
    updated_at: character.updated_at,
    id: 'hold',
    name: 'Tower',
    asset_type: 'bastion',
    location: 'hill',
    treasury: {
      updated_at: character.updated_at,
      purse: {
        updated_at: character.updated_at,
        cp: 1,
        sp: 2,
        ep: 3,
        gp: 4,
        pp: 5,
      },
      valuables: [],
      coin_weight_divisor: 50,
    },
    upkeep_gp_per_tenday: 10,
    facilities: [{
      updated_at: character.updated_at,
      id: 'facility',
      name: 'Library',
      facility_type: 'library',
      tier: 2,
      operational: true,
      notes: '',
    }],
    retainers: [{
      updated_at: character.updated_at,
      id: 'retainer',
      name: 'Ari',
      role: 'steward',
      wage_gp_per_day: 0.5,
      loyalty: 12,
      notes: '',
    }],
    notes: '',
  })
  return character
}

describe('CharacterWizard canonical coverage', () => {
  let container: HTMLDivElement
  let root: Root

  beforeEach(() => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
  })

  afterEach(() => {
    act(() => root.unmount())
    container.remove()
  })

  it('has unique ownership for every declared backend path', () => {
    const paths = FIELD_OWNERSHIP.flatMap((step) => step.paths)
    expect(paths).toHaveLength(new Set(paths).size)
    expect(FIELD_OWNERSHIP.map((step) => step.heading)).toEqual(STEP_HEADINGS)
    expect(paths).toEqual(expect.arrayContaining([
      'identity.name',
      'progression.classes[].class_slug',
      'inventory.equipment.weapons[].weapon_slug',
      'economy_profile.resources.features{}.recharge_on',
      'spellcasting.slots{}.slot_level',
      'strongholds[].treasury.valuables[].category',
    ]))
  })

  it('renders the populated canonical collections and preserves the round trip', async () => {
    const original = syntheticCharacter()
    const onSave = vi.fn()
    await act(async () => root.render(
      <CharacterWizard
        initialCharacter={original}
        existing
        onSave={onSave}
        onCancel={vi.fn()}
      />,
    ))
    const seen = new Set<string>()
    for (let index = 0; index < STEP_HEADINGS.length; index += 1) {
      container.querySelectorAll<HTMLElement>('[data-character-path]').forEach((field) => {
        seen.add(field.dataset.characterPath!)
      })
      if (index < STEP_HEADINGS.length - 1) {
        await act(async () => {
          const next = Array.from(container.querySelectorAll('button')).find(
            (button) => button.textContent?.trim() === 'Next',
          )
          next?.click()
        })
      }
    }
    expect([...seen]).toEqual(expect.arrayContaining([
      'identity.updated_at',
      'progression.classes.0.class_slug',
      'inventory.equipment.weapons.0.weapon_slug',
      'economy_profile.resources.features.arcane_recovery.recharge_on',
      'spellcasting.slots.2.slot_level',
      'strongholds.0.treasury.coin_weight_divisor',
      'updated_at',
    ]))
    await act(async () => {
      Array.from(container.querySelectorAll('button')).find(
        (button) => button.textContent?.trim() === 'Save character',
      )?.click()
    })
    expect(onSave).toHaveBeenCalledWith(original)
  })
})
