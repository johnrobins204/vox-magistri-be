import type {
  CharacterWeaponItem,
  ClassCatalogEntry,
  Species,
  Weapon,
} from '../../../types'
import type { ConsequenceTileOption } from './ConsequenceTile'

export type ClassConsequenceTileOption = ConsequenceTileOption & {
  parentId: string | null
}

export function toClassConsequenceTiles(
  entries: ClassCatalogEntry[],
): ClassConsequenceTileOption[] {
  const idsBySourceKey = new Map(
    entries.map((entry) => [entry.source_key, entry.id]),
  )

  return entries.flatMap((entry) => {
    const consequences: string[] = []
    if (entry.hit_dice) {
      consequences.push(`Hit die: ${entry.hit_dice}`)
    }
    for (const feature of entry.features ?? []) {
      const name = feature.name?.trim()
      if (!name) continue
      const level = feature.gained_at?.[0]?.level
      const prefix = level != null ? `Reference feature at level ${level} (not granted)` : 'Reference feature (not granted)'
      consequences.push(`${prefix}: ${name}`)
    }
    if (consequences.length === 0) return []

    return [{
      id: entry.id,
      label: entry.name,
      summary: entry.description ?? '',
      consequences,
      provenance: [entry.source, entry.publisher, entry.edition].filter(Boolean).join(' · '),
      parentId: entry.subclass_of
        ? idsBySourceKey.get(entry.subclass_of.key) ?? entry.subclass_of.key
        : null,
    }]
  })
}

function speciesProvenance(species: Species): string | undefined {
  return [species.source, species.publisher, species.edition].filter(Boolean).join(' · ') || undefined
}

export function toSpeciesConsequenceTile(species: Species): ConsequenceTileOption {
  const summary = species.description?.trim() || species.residual?.desc?.trim() || ''
  const traits = species.residual?.traits ?? []
  const consequences = traits
    .map((trait) => (trait.name ? `${trait.name}: ${trait.desc}` : trait.desc))
    .filter((line) => line.trim().length > 0)

  return {
    id: species.id,
    label: species.name,
    summary,
    consequences,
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
  const damage = [weapon.damage_dice, weapon.damage_type].filter(Boolean).join(' ')
  const range = weapon.range > 0
    ? `${weapon.range}${weapon.long_range > 0 ? `/${weapon.long_range}` : ''}${weapon.distance_unit ? ` ${weapon.distance_unit}` : ''}`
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
  return {
    ...item,
    weapon_slug: weapon.id,
    item_slug: weapon.id,
    name: weapon.name,
    damage_dice: weapon.damage_dice ?? item.damage_dice,
    damage_type: weapon.damage_type ?? item.damage_type,
    weapon_properties: [...weapon.properties],
    range_normal: weapon.range || item.range_normal,
    range_long: weapon.long_range || item.range_long,
  }
}

export const adaptSpecies = toSpeciesConsequenceTiles
export const adaptWeapons = toWeaponConsequenceTiles
