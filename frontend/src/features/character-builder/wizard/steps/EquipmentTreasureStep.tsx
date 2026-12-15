import type {
  CharacterArmorItem,
  CharacterConsumableItem,
  CharacterContainerItem,
  CharacterInventoryItemBase,
  CharacterQuestItem,
  CharacterValuablesEntry,
  CharacterWeaponItem,
  CharacterWondrousItem,
} from '../../../../types'
import { useCallback, useRef } from 'react'
import { getWeapons } from '../../../../shared/lib/api'
import {
  BooleanField,
  CollectionEditor,
  NumberField,
  SelectField,
  StringListField,
  TextField,
  type CharacterWizardStepProps,
} from '../characterWizardTypes'
import { applyWeaponToItem, toWeaponConsequenceTiles } from '../catalogAdapters'
import { ConsequenceSelector } from '../ConsequenceSelector'

const RARITIES = ['common', 'uncommon', 'rare', 'very_rare', 'legendary', 'artifact', 'unique']
const SLOTS = [
  'main_hand', 'off_hand', 'two_hand', 'armor', 'shield', 'head', 'neck',
  'cloak', 'hands', 'ring_1', 'ring_2', 'waist', 'feet', 'none',
]
const VALUABLE_CATEGORIES = ['gem', 'art_object', 'trade_good', 'bullion', 'other']
const CONSUMABLE_CATEGORIES = [
  'potion', 'scroll', 'ammunition', 'ration', 'poison', 'kit_supply', 'other',
]

const baseItem = (): CharacterInventoryItemBase => ({
  updated_at: new Date().toISOString(),
  id: crypto.randomUUID(),
  item_slug: '',
  name: 'New item',
  quantity: 1,
  unit_weight_lb: 0,
  unit_value_gp: 0,
  rarity: 'common',
  magical: false,
  requires_attunement: false,
  attuned: false,
  container_id: null,
  notes: '',
})

function ItemFields({
  path,
  item,
  onPatch,
}: {
  path: string
  item: CharacterInventoryItemBase
  onPatch: CharacterWizardStepProps['onPatch']
}) {
  return (
    <>
      <TextField path={`${path}.updated_at`} label="Item updated at" value={item.updated_at} onPatch={onPatch} />
      <TextField path={`${path}.id`} label="Item id" value={item.id} onPatch={onPatch} />
      <TextField path={`${path}.item_slug`} label="Item slug" value={item.item_slug} onPatch={onPatch} />
      <TextField path={`${path}.name`} label="Item name" value={item.name} onPatch={onPatch} />
      <NumberField path={`${path}.quantity`} label="Quantity" value={item.quantity} min={0} onPatch={onPatch} />
      <NumberField path={`${path}.unit_weight_lb`} label="Unit weight (lb)" value={item.unit_weight_lb} min={0} step={0.1} onPatch={onPatch} />
      <NumberField path={`${path}.unit_value_gp`} label="Unit value (gp)" value={item.unit_value_gp} min={0} step={0.1} onPatch={onPatch} />
      <SelectField path={`${path}.rarity`} label="Rarity" value={item.rarity} options={RARITIES} onPatch={onPatch} />
      <BooleanField path={`${path}.magical`} label="Magical" value={item.magical} onPatch={onPatch} />
      <BooleanField path={`${path}.requires_attunement`} label="Requires attunement" value={item.requires_attunement} onPatch={onPatch} />
      <BooleanField path={`${path}.attuned`} label="Attuned" value={item.attuned} onPatch={onPatch} />
      <TextField path={`${path}.container_id`} label="Container id" value={item.container_id} onPatch={onPatch} nullable />
      <TextField path={`${path}.notes`} label="Item notes" value={item.notes} onPatch={onPatch} multiline />
    </>
  )
}

function ValuableFields({
  path,
  entry,
  onPatch,
}: {
  path: string
  entry: CharacterValuablesEntry
  onPatch: CharacterWizardStepProps['onPatch']
}) {
  return (
    <>
      <TextField path={`${path}.updated_at`} label="Valuable updated at" value={entry.updated_at} onPatch={onPatch} />
      <TextField path={`${path}.name`} label="Valuable name" value={entry.name} onPatch={onPatch} maxLength={120} />
      <SelectField path={`${path}.category`} label="Valuable category" value={entry.category} options={VALUABLE_CATEGORIES} onPatch={onPatch} />
      <NumberField path={`${path}.unit_value_gp`} label="Unit value (gp)" value={Number(entry.unit_value_gp)} min={0} step={0.1} onPatch={onPatch} />
      <NumberField path={`${path}.quantity`} label="Valuable quantity" value={entry.quantity} min={1} onPatch={onPatch} />
      <NumberField path={`${path}.unit_weight_lb`} label="Unit weight (lb)" value={Number(entry.unit_weight_lb)} min={0} step={0.1} onPatch={onPatch} />
      <BooleanField path={`${path}.appraised`} label="Appraised" value={entry.appraised} onPatch={onPatch} />
      <TextField path={`${path}.notes`} label="Valuable notes" value={entry.notes} onPatch={onPatch} multiline />
      <TextField path={`${path}.location`} label="Location" value={entry.location} onPatch={onPatch} />
    </>
  )
}

function ValuableCollection({
  path,
  values,
  onPatch,
}: {
  path: string
  values: CharacterValuablesEntry[]
  onPatch: CharacterWizardStepProps['onPatch']
}) {
  return (
    <CollectionEditor
      path={path}
      label="Valuable"
      values={values}
      onPatch={onPatch}
      createValue={(): CharacterValuablesEntry => ({
        updated_at: new Date().toISOString(),
        name: 'New valuable',
        category: 'other',
        unit_value_gp: 0,
        quantity: 1,
        unit_weight_lb: 0,
        appraised: true,
        notes: '',
        location: 'carried',
      })}
      renderItem={(entry, index) => (
        <ValuableFields path={`${path}.${index}`} entry={entry} onPatch={onPatch} />
      )}
    />
  )
}

export function EquipmentTreasureStep({ draft, onPatch }: CharacterWizardStepProps) {
  const equipment = draft.inventory.equipment
  const weaponCatalog = useRef<ReturnType<typeof getWeapons> | null>(null)
  const loadWeaponCatalog = useCallback(() => {
    weaponCatalog.current ??= getWeapons()
    return weaponCatalog.current
  }, [])
  const loadWeapons = useCallback(
    () => loadWeaponCatalog().then(toWeaponConsequenceTiles),
    [loadWeaponCatalog],
  )
  const selectWeapon = (index: number, id: string) => {
    void loadWeaponCatalog().then((weapons) => {
      const weapon = weapons.find((candidate) => candidate.id === id)
      if (weapon) {
        onPatch(
          `inventory.equipment.weapons.${index}`,
          applyWeaponToItem(equipment.weapons[index], weapon),
        )
      }
    })
  }
  return (
    <div className="wizard-step-fields">
      <TextField path="treasure.updated_at" label="Treasure updated at" value={draft.treasure.updated_at} onPatch={onPatch} />
      <TextField path="treasure.purse.updated_at" label="Purse updated at" value={draft.treasure.purse.updated_at} onPatch={onPatch} />
      {(['cp', 'sp', 'ep', 'gp', 'pp'] as const).map((currency) => (
        <NumberField key={currency} path={`treasure.purse.${currency}`} label={currency.toUpperCase()} value={draft.treasure.purse[currency]} min={0} onPatch={onPatch} />
      ))}
      <ValuableCollection path="treasure.valuables" values={draft.treasure.valuables} onPatch={onPatch} />
      <NumberField path="treasure.coin_weight_divisor" label="Coin weight divisor" value={draft.treasure.coin_weight_divisor} min={1} onPatch={onPatch} />
      <TextField path="inventory.updated_at" label="Inventory updated at" value={draft.inventory.updated_at} onPatch={onPatch} />
      <TextField path="inventory.equipment.updated_at" label="Equipment updated at" value={equipment.updated_at} onPatch={onPatch} />
      <NumberField path="inventory.equipment.max_attuned_items" label="Maximum attuned items" value={equipment.max_attuned_items} min={1} max={6} onPatch={onPatch} />

      <CollectionEditor
        path="inventory.equipment.weapons"
        label="Weapon"
        values={equipment.weapons}
        onPatch={onPatch}
        createValue={(): CharacterWeaponItem => ({
          ...baseItem(),
          weapon_slug: '',
          equipped_slot: 'none',
          damage_dice: '1d4',
          damage_type: 'bludgeoning',
          versatile_dice: '',
          weapon_properties: [],
          range_normal: 5,
          range_long: 5,
          attack_bonus: 0,
          damage_bonus: 0,
        })}
        renderItem={(item, index) => (
          <>
            <ConsequenceSelector
              label={`Weapon ${index + 1}`}
              selectedId={item.weapon_slug}
              load={loadWeapons}
              onSelect={(id) => selectWeapon(index, id)}
            />
            <ItemFields path={`inventory.equipment.weapons.${index}`} item={item} onPatch={onPatch} />
            <TextField path={`inventory.equipment.weapons.${index}.weapon_slug`} label="Weapon slug" value={item.weapon_slug} onPatch={onPatch} />
            <SelectField path={`inventory.equipment.weapons.${index}.equipped_slot`} label="Equipped slot" value={item.equipped_slot} options={SLOTS} onPatch={onPatch} />
            <TextField path={`inventory.equipment.weapons.${index}.damage_dice`} label="Damage dice" value={item.damage_dice} onPatch={onPatch} />
            <TextField path={`inventory.equipment.weapons.${index}.damage_type`} label="Damage type" value={item.damage_type} onPatch={onPatch} />
            <TextField path={`inventory.equipment.weapons.${index}.versatile_dice`} label="Versatile dice" value={item.versatile_dice} onPatch={onPatch} />
            <StringListField path={`inventory.equipment.weapons.${index}.weapon_properties`} label="Weapon property" values={item.weapon_properties} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.weapons.${index}.range_normal`} label="Normal range" value={item.range_normal} min={0} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.weapons.${index}.range_long`} label="Long range" value={item.range_long} min={0} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.weapons.${index}.attack_bonus`} label="Attack bonus" value={item.attack_bonus} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.weapons.${index}.damage_bonus`} label="Damage bonus" value={item.damage_bonus} onPatch={onPatch} />
          </>
        )}
      />

      <ConsequenceSelector label="Armor" selectedId="" onSelect={() => undefined} />
      <CollectionEditor
        path="inventory.equipment.armor"
        label="Armor"
        values={equipment.armor}
        onPatch={onPatch}
        createValue={(): CharacterArmorItem => ({
          ...baseItem(),
          armor_slug: '',
          armor_category: 'light',
          equipped: false,
          base_ac: 11,
          ac_bonus: 0,
          min_strength: 0,
          stealth_disadvantage: false,
        })}
        renderItem={(item, index) => (
          <>
            <ItemFields path={`inventory.equipment.armor.${index}`} item={item} onPatch={onPatch} />
            <TextField path={`inventory.equipment.armor.${index}.armor_slug`} label="Armor slug" value={item.armor_slug} onPatch={onPatch} />
            <SelectField path={`inventory.equipment.armor.${index}.armor_category`} label="Armor category" value={item.armor_category} options={['light', 'medium', 'heavy', 'shield']} onPatch={onPatch} />
            <BooleanField path={`inventory.equipment.armor.${index}.equipped`} label="Equipped" value={item.equipped} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.armor.${index}.base_ac`} label="Base armor class" value={item.base_ac} min={0} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.armor.${index}.ac_bonus`} label="Armor class bonus" value={item.ac_bonus} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.armor.${index}.min_strength`} label="Minimum strength" value={item.min_strength} min={0} onPatch={onPatch} />
            <BooleanField path={`inventory.equipment.armor.${index}.stealth_disadvantage`} label="Stealth disadvantage" value={item.stealth_disadvantage} onPatch={onPatch} />
          </>
        )}
      />

      <ConsequenceSelector label="Wondrous item" selectedId="" onSelect={() => undefined} />
      <CollectionEditor
        path="inventory.equipment.wondrous_items"
        label="Wondrous item"
        values={equipment.wondrous_items}
        onPatch={onPatch}
        createValue={(): CharacterWondrousItem => ({
          ...baseItem(),
          equipped_slot: 'none',
          max_charges: null,
          charges_remaining: null,
          recharge_formula: '',
          ac_bonus: 0,
        })}
        renderItem={(item, index) => (
          <>
            <ItemFields path={`inventory.equipment.wondrous_items.${index}`} item={item} onPatch={onPatch} />
            <SelectField path={`inventory.equipment.wondrous_items.${index}.equipped_slot`} label="Equipped slot" value={item.equipped_slot} options={SLOTS} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.wondrous_items.${index}.max_charges`} label="Maximum charges" value={item.max_charges} min={0} nullable onPatch={onPatch} />
            <NumberField path={`inventory.equipment.wondrous_items.${index}.charges_remaining`} label="Charges remaining" value={item.charges_remaining} min={0} nullable onPatch={onPatch} />
            <TextField path={`inventory.equipment.wondrous_items.${index}.recharge_formula`} label="Recharge formula" value={item.recharge_formula} onPatch={onPatch} />
            <NumberField path={`inventory.equipment.wondrous_items.${index}.ac_bonus`} label="Armor class bonus" value={item.ac_bonus} onPatch={onPatch} />
          </>
        )}
      />

      <ConsequenceSelector label="Consumable item" selectedId="" onSelect={() => undefined} />
      <CollectionEditor
        path="inventory.consumables"
        label="Consumable"
        values={draft.inventory.consumables}
        onPatch={onPatch}
        createValue={(): CharacterConsumableItem => ({
          ...baseItem(),
          consumable_category: 'other',
          effect_summary: '',
          heal_dice: '',
          spell_slug: '',
        })}
        renderItem={(item, index) => (
          <>
            <ItemFields path={`inventory.consumables.${index}`} item={item} onPatch={onPatch} />
            <SelectField path={`inventory.consumables.${index}.consumable_category`} label="Consumable category" value={item.consumable_category} options={CONSUMABLE_CATEGORIES} onPatch={onPatch} />
            <TextField path={`inventory.consumables.${index}.effect_summary`} label="Effect summary" value={item.effect_summary} onPatch={onPatch} />
            <TextField path={`inventory.consumables.${index}.heal_dice`} label="Healing dice" value={item.heal_dice} onPatch={onPatch} />
            <TextField path={`inventory.consumables.${index}.spell_slug`} label="Spell slug" value={item.spell_slug} onPatch={onPatch} />
          </>
        )}
      />

      <ConsequenceSelector label="General and quest item" selectedId="" onSelect={() => undefined} />
      <CollectionEditor
        path="inventory.general_items"
        label="General item"
        values={draft.inventory.general_items}
        onPatch={onPatch}
        createValue={baseItem}
        renderItem={(item, index) => (
          <ItemFields path={`inventory.general_items.${index}`} item={item} onPatch={onPatch} />
        )}
      />

      <CollectionEditor
        path="inventory.quest_items"
        label="Quest item"
        values={draft.inventory.quest_items}
        onPatch={onPatch}
        createValue={(): CharacterQuestItem => ({
          ...baseItem(),
          quest_slug: '',
          origin_location: '',
          is_key_item: true,
          revealed_lore: [],
          handed_over_to: '',
        })}
        renderItem={(item, index) => (
          <>
            <ItemFields path={`inventory.quest_items.${index}`} item={item} onPatch={onPatch} />
            <TextField path={`inventory.quest_items.${index}.quest_slug`} label="Quest slug" value={item.quest_slug} onPatch={onPatch} />
            <TextField path={`inventory.quest_items.${index}.origin_location`} label="Origin location" value={item.origin_location} onPatch={onPatch} />
            <BooleanField path={`inventory.quest_items.${index}.is_key_item`} label="Key item" value={item.is_key_item} onPatch={onPatch} />
            <StringListField path={`inventory.quest_items.${index}.revealed_lore`} label="Revealed lore" values={item.revealed_lore} onPatch={onPatch} />
            <TextField path={`inventory.quest_items.${index}.handed_over_to`} label="Handed over to" value={item.handed_over_to} onPatch={onPatch} />
          </>
        )}
      />

      <CollectionEditor
        path="inventory.containers"
        label="Container"
        values={draft.inventory.containers}
        onPatch={onPatch}
        createValue={(): CharacterContainerItem => ({
          updated_at: new Date().toISOString(),
          id: crypto.randomUUID(),
          item_slug: '',
          name: 'New container',
          tare_weight_lb: 0,
          capacity_lb: 30,
          weight_reduction_factor: 1,
          notes: '',
        })}
        renderItem={(item, index) => (
          <>
            <TextField path={`inventory.containers.${index}.updated_at`} label="Container updated at" value={item.updated_at} onPatch={onPatch} />
            <TextField path={`inventory.containers.${index}.id`} label="Container id" value={item.id} onPatch={onPatch} />
            <TextField path={`inventory.containers.${index}.item_slug`} label="Container item slug" value={item.item_slug} onPatch={onPatch} />
            <TextField path={`inventory.containers.${index}.name`} label="Container name" value={item.name} onPatch={onPatch} />
            <NumberField path={`inventory.containers.${index}.tare_weight_lb`} label="Tare weight" value={item.tare_weight_lb} min={0} step={0.1} onPatch={onPatch} />
            <NumberField path={`inventory.containers.${index}.capacity_lb`} label="Capacity" value={item.capacity_lb} min={0} step={0.1} onPatch={onPatch} />
            <NumberField path={`inventory.containers.${index}.weight_reduction_factor`} label="Weight reduction factor" value={item.weight_reduction_factor} min={0} max={1} step={0.1} onPatch={onPatch} />
            <TextField path={`inventory.containers.${index}.notes`} label="Container notes" value={item.notes} onPatch={onPatch} multiline />
          </>
        )}
      />
    </div>
  )
}
