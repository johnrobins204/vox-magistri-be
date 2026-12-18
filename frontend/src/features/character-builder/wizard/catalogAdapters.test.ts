import { describe, expect, it } from 'vitest'
import type {
  CharacterWeaponItem,
  ClassCatalogEntry,
  Species,
  Weapon,
} from '../../../types'
import {
  applyWeaponToItem,
  toClassConsequenceTiles,
  toSpeciesConsequenceTile,
  toWeaponConsequenceTile,
} from './catalogAdapters'

describe('catalog adapters', () => {
  it('uses species residual traits as consequence facts', () => {
    const species: Species = {
      id: 'elf',
      name: 'Elf',
      edition: '5.5e',
      source: 'SRD 5.2',
      publisher: 'Wizards of the Coast',
      third_party: false,
      source_key: 'srd-2024_elf',
      document_key: 'srd-2024',
      document_version: null,
      description: 'A long-lived ancestry.',
      residual: {
        traits: [
          { name: 'Elven Lineage', desc: 'Choose an elven lineage.' },
        ],
      },
    }
    expect(toSpeciesConsequenceTile(species)).toEqual({
      id: 'elf',
      label: 'Elf',
      summary: 'A long-lived ancestry.',
      consequences: ['Elven Lineage: Choose an elven lineage.'],
      provenance: 'SRD 5.2 · Wizards of the Coast · 5.5e',
    })
  })

  it('derives weapon consequences only from response facts and preserves instance fields', () => {
    const weapon: Weapon = {
      id: 'longsword',
      name: 'Longsword',
      edition: '5.5e',
      source: 'SRD 5.2',
      publisher: 'Wizards of the Coast',
      third_party: false,
      source_key: 'srd-2024_longsword',
      document_key: 'srd-2024',
      document_version: null,
      damage_dice: '1d8',
      damage_type: 'slashing',
      properties: ['versatile'],
      is_simple: false,
      is_improvised: false,
      range: 5,
      long_range: 5,
      distance_unit: 'ft',
    }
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

  it('adapts class and subclass catalog facts without granting features', () => {
    const entries: ClassCatalogEntry[] = [
      {
        id: 'fighter',
        name: 'Fighter',
        edition: '5.5e',
        source: 'Synthetic SRD',
        publisher: 'Synthetic Publisher',
        third_party: false,
        source_key: 'synthetic-fighter',
        document_key: 'synthetic',
        document_version: null,
        caster_type: 'NONE',
        description: '',
        hit_dice: 'D10',
        primary_abilities: [],
        saving_throws: [],
        subclass_of: null,
        features: [
          {
            key: 'synthetic-fighting-style',
            name: 'Synthetic Fighting Style',
            desc: 'Choose a fighting style.',
            feature_type: 'CLASS_LEVEL_FEATURE',
            gained_at: [{ level: 1, detail: null }],
          },
        ],
      },
      {
        id: 'champion',
        name: 'Champion',
        edition: '5.5e',
        source: 'Synthetic SRD',
        publisher: 'Synthetic Publisher',
        third_party: false,
        source_key: 'synthetic-champion',
        document_key: 'synthetic',
        document_version: null,
        caster_type: 'NONE',
        description: '',
        hit_dice: null,
        primary_abilities: [],
        saving_throws: [],
        subclass_of: { key: 'synthetic-fighter', name: 'Fighter' },
        features: [
          {
            key: 'synthetic-remarkable-athlete',
            name: 'Synthetic Remarkable Athlete',
            desc: 'Athletic bonus.',
            feature_type: 'CLASS_LEVEL_FEATURE',
            gained_at: [{ level: 3, detail: null }],
          },
        ],
      },
    ]

    expect(toClassConsequenceTiles(entries)).toEqual([
      {
        id: 'fighter',
        label: 'Fighter',
        summary: '',
        consequences: [
          'Hit die: D10',
          'Reference feature at level 1 (not granted): Synthetic Fighting Style',
        ],
        provenance: 'Synthetic SRD · Synthetic Publisher · 5.5e',
        parentId: null,
      },
      {
        id: 'champion',
        label: 'Champion',
        summary: '',
        consequences: [
          'Reference feature at level 3 (not granted): Synthetic Remarkable Athlete',
        ],
        provenance: 'Synthetic SRD · Synthetic Publisher · 5.5e',
        parentId: 'fighter',
      },
    ])
  })

  it('does not make a class selectable when its facts are unusable', () => {
    const entry: ClassCatalogEntry = {
      id: 'empty-class',
      name: 'Empty Class',
      edition: '5.5e',
      source: 'Synthetic SRD',
      publisher: 'Synthetic Publisher',
      third_party: false,
      source_key: 'synthetic-empty-class',
      document_key: 'synthetic',
      document_version: null,
      caster_type: 'NONE',
      description: '',
      hit_dice: null,
      primary_abilities: [],
      saving_throws: [],
      subclass_of: null,
      features: [
        {
          key: 'blank',
          name: '  ',
          desc: '',
          feature_type: 'CLASS_LEVEL_FEATURE',
          gained_at: [{ level: 1, detail: null }],
        },
      ],
    }

    expect(toClassConsequenceTiles([entry])).toEqual([])
  })
})
