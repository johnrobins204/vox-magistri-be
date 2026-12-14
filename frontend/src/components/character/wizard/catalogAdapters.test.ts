import { describe, expect, it } from 'vitest'
import type { CharacterWeaponItem, Species, Weapon } from '../../../types'
import {
  applyWeaponToItem,
  toSpeciesConsequenceTile,
  toWeaponConsequenceTile,
} from './catalogAdapters'

describe('catalog adapters', () => {
  it('uses only species creation implications as consequence facts', () => {
    const species: Species = {
      id: 'elf',
      name: 'Elf',
      edition: '5.5e',
      source: 'SRD 5.2',
      publisher: 'Wizards of the Coast',
      third_party: false,
      creature_type: 'humanoid',
      description: 'A long-lived ancestry.',
      character_creation_implications: 'Choose an elven lineage.',
    }
    expect(toSpeciesConsequenceTile(species)).toEqual({
      id: 'elf',
      label: 'Elf',
      summary: 'A long-lived ancestry.',
      consequences: ['Choose an elven lineage.'],
      provenance: 'SRD 5.2 · Wizards of the Coast · 5.5e',
    })
  })

  it('derives weapon consequences only from response facts and preserves instance fields', () => {
    const weapon = {
      id: 'longsword',
      name: 'Longsword',
      edition: '5.5e',
      third_party: false,
      damage_dice: '1d8',
      damage_type: 'slashing',
      properties: ['versatile'],
      range: 5,
      long_range: 5,
      distance_unit: 'ft',
    } as Weapon
    const item = {
      id: 'instance-7',
      notes: 'Grandfather’s sword',
      attack_bonus: 2,
      damage_bonus: 1,
      quantity: 1,
      equipped_slot: 'main_hand',
      weapon_slug: '',
      item_slug: 'custom',
      name: 'Old sword',
      damage_dice: '1d6',
      damage_type: 'piercing',
      weapon_properties: ['finesse'],
      range_normal: 5,
      range_long: 5,
    } as CharacterWeaponItem

    expect(toWeaponConsequenceTile(weapon)).toMatchObject({
      id: 'longsword',
      label: 'Longsword',
      consequences: ['Damage: 1d8 slashing', 'Range: 5/5 ft', 'Properties: versatile'],
      provenance: '5.5e',
    })
    expect(applyWeaponToItem(item, weapon)).toEqual({
      ...item,
      weapon_slug: 'longsword',
      item_slug: 'longsword',
      name: 'Longsword',
      damage_dice: '1d8',
      damage_type: 'slashing',
      weapon_properties: ['versatile'],
      range_normal: 5,
      range_long: 5,
    })
  })
})
