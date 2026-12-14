import type { CharacterWeaponItem, Species, Weapon } from '../../../types'
import type { ConsequenceTileOption } from './ConsequenceTile'

function speciesProvenance(species: Species): string | undefined {
  return [species.source, species.publisher, species.edition].filter(Boolean).join(' · ') || undefined
}

export function toSpeciesConsequenceTile(species: Species): ConsequenceTileOption {
  return {
    id: species.id,
    label: species.name,
    summary: species.description,
    consequences: species.character_creation_implications
      ? [species.character_creation_implications]
      : [],
    provenance: speciesProvenance(species),
  }
}

export function toSpeciesConsequenceTiles(species: Species[]): ConsequenceTileOption[] {
  return species
    .map(toSpeciesConsequenceTile)
    .filter((option) => option.consequences.length > 0)
}

function weaponProvenance(weapon: Weapon): string | undefined {
  return [weapon.edition, weapon.third_party ? 'Third-party' : null]
    .filter(Boolean)
    .join(' · ') || undefined
}

export function toWeaponConsequenceTile(weapon: Weapon): ConsequenceTileOption {
  const rangedWeapon = weapon as Weapon & {
    range?: number
    long_range?: number
    distance_unit?: string | null
  }
  const damage = [weapon.damage_dice, weapon.damage_type].filter(Boolean).join(' ')
  const range = typeof rangedWeapon.range === 'number'
    ? `${rangedWeapon.range}${typeof rangedWeapon.long_range === 'number' ? `/${rangedWeapon.long_range}` : ''}${rangedWeapon.distance_unit ? ` ${rangedWeapon.distance_unit}` : ''}`
    : ''
  const consequences = [
    damage ? `Damage: ${damage}` : '',
    range ? `Range: ${range}` : '',
    weapon.properties.length ? `Properties: ${weapon.properties.join(', ')}` : '',
  ].filter(Boolean)

  return {
    id: weapon.id,
    label: weapon.name,
    summary: weapon.edition ? `${weapon.edition} catalog weapon` : 'Catalog weapon',
    consequences,
    provenance: weaponProvenance(weapon),
  }
}

export function toWeaponConsequenceTiles(weapons: Weapon[]): ConsequenceTileOption[] {
  return weapons
    .map(toWeaponConsequenceTile)
    .filter((option) => option.consequences.length > 0)
}

export function applyWeaponToItem(
  item: CharacterWeaponItem,
  weapon: Weapon,
): CharacterWeaponItem {
  const rangedWeapon = weapon as Weapon & {
    range?: number
    long_range?: number
  }
  return {
    ...item,
    weapon_slug: weapon.id,
    item_slug: weapon.id,
    name: weapon.name,
    damage_dice: weapon.damage_dice ?? item.damage_dice,
    damage_type: weapon.damage_type ?? item.damage_type,
    weapon_properties: [...weapon.properties],
    range_normal: rangedWeapon.range ?? item.range_normal,
    range_long: rangedWeapon.long_range ?? item.range_long,
  }
}

export const adaptSpecies = toSpeciesConsequenceTiles
export const adaptWeapons = toWeaponConsequenceTiles
