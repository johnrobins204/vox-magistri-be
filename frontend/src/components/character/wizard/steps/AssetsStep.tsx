import type {
  CharacterMountOrVehicle,
  CharacterStrongholdAsset,
  CharacterStrongholdFacility,
  CharacterHirelingRetainer,
  CharacterTreasure,
  CharacterValuablesEntry,
} from '../../../../types'
import {
  BooleanField,
  CollectionEditor,
  NumberField,
  SelectField,
  TextField,
  type CharacterWizardStepProps,
} from '../characterWizardTypes'
import { ConsequenceSelector } from '../ConsequenceSelector'

const TRANSPORT_KINDS = ['mount', 'land_vehicle', 'water_vehicle', 'air_vehicle']
const VALUABLE_CATEGORIES = ['gem', 'art_object', 'trade_good', 'bullion', 'other']

function AssetTreasure({
  path,
  value,
  onPatch,
}: {
  path: string
  value: CharacterTreasure
  onPatch: CharacterWizardStepProps['onPatch']
}) {
  return (
    <>
      <TextField path={`${path}.updated_at`} label="Treasury updated at" value={value.updated_at} onPatch={onPatch} />
      <TextField path={`${path}.purse.updated_at`} label="Treasury purse updated at" value={value.purse.updated_at} onPatch={onPatch} />
      {(['cp', 'sp', 'ep', 'gp', 'pp'] as const).map((currency) => (
        <NumberField key={currency} path={`${path}.purse.${currency}`} label={`Treasury ${currency.toUpperCase()}`} value={value.purse[currency]} min={0} onPatch={onPatch} />
      ))}
      <CollectionEditor
        path={`${path}.valuables`}
        label="Treasury valuable"
        values={value.valuables}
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
          <>
            <TextField path={`${path}.valuables.${index}.updated_at`} label="Valuable updated at" value={entry.updated_at} onPatch={onPatch} />
            <TextField path={`${path}.valuables.${index}.name`} label="Valuable name" value={entry.name} onPatch={onPatch} maxLength={120} />
            <SelectField path={`${path}.valuables.${index}.category`} label="Valuable category" value={entry.category} options={VALUABLE_CATEGORIES} onPatch={onPatch} />
            <NumberField path={`${path}.valuables.${index}.unit_value_gp`} label="Unit value (gp)" value={Number(entry.unit_value_gp)} min={0} step={0.1} onPatch={onPatch} />
            <NumberField path={`${path}.valuables.${index}.quantity`} label="Valuable quantity" value={entry.quantity} min={1} onPatch={onPatch} />
            <NumberField path={`${path}.valuables.${index}.unit_weight_lb`} label="Unit weight (lb)" value={Number(entry.unit_weight_lb)} min={0} step={0.1} onPatch={onPatch} />
            <BooleanField path={`${path}.valuables.${index}.appraised`} label="Appraised" value={entry.appraised} onPatch={onPatch} />
            <TextField path={`${path}.valuables.${index}.notes`} label="Valuable notes" value={entry.notes} onPatch={onPatch} multiline />
            <TextField path={`${path}.valuables.${index}.location`} label="Valuable location" value={entry.location} onPatch={onPatch} />
          </>
        )}
      />
      <NumberField path={`${path}.coin_weight_divisor`} label="Treasury coin weight divisor" value={value.coin_weight_divisor} min={1} onPatch={onPatch} />
    </>
  )
}

export function AssetsStep({ draft, onPatch }: CharacterWizardStepProps) {
  return (
    <div className="wizard-step-fields">
      <ConsequenceSelector label="Mount and vehicle" selectedId="" onSelect={() => undefined} />
      <CollectionEditor
        path="mounts_and_vehicles"
        label="Mount or vehicle"
        values={draft.mounts_and_vehicles}
        onPatch={onPatch}
        createValue={(): CharacterMountOrVehicle => ({
          updated_at: new Date().toISOString(),
          id: crypto.randomUUID(),
          name: 'New mount',
          kind: 'mount',
          creature_slug: '',
          armor_class: 10,
          max_hp: 15,
          current_hp: 15,
          speed_ft: 60,
          carrying_capacity_lb: 480,
          crew_required: 0,
          passenger_capacity: 1,
          stabled_location: '',
          notes: '',
        })}
        renderItem={(entry, index) => (
          <>
            <TextField path={`mounts_and_vehicles.${index}.updated_at`} label="Mount updated at" value={entry.updated_at} onPatch={onPatch} />
            <TextField path={`mounts_and_vehicles.${index}.id`} label="Mount id" value={entry.id} onPatch={onPatch} />
            <TextField path={`mounts_and_vehicles.${index}.name`} label="Mount name" value={entry.name} onPatch={onPatch} />
            <SelectField path={`mounts_and_vehicles.${index}.kind`} label="Transport kind" value={entry.kind} options={TRANSPORT_KINDS} onPatch={onPatch} />
            <TextField path={`mounts_and_vehicles.${index}.creature_slug`} label="Creature slug" value={entry.creature_slug} onPatch={onPatch} />
            <NumberField path={`mounts_and_vehicles.${index}.armor_class`} label="Mount armor class" value={entry.armor_class} min={0} onPatch={onPatch} />
            <NumberField path={`mounts_and_vehicles.${index}.max_hp`} label="Mount maximum hit points" value={entry.max_hp} min={1} onPatch={onPatch} />
            <NumberField path={`mounts_and_vehicles.${index}.current_hp`} label="Mount current hit points" value={entry.current_hp} min={0} onPatch={onPatch} />
            <NumberField path={`mounts_and_vehicles.${index}.speed_ft`} label="Speed (ft)" value={entry.speed_ft} min={0} onPatch={onPatch} />
            <NumberField path={`mounts_and_vehicles.${index}.carrying_capacity_lb`} label="Carrying capacity (lb)" value={entry.carrying_capacity_lb} min={0} step={0.1} onPatch={onPatch} />
            <NumberField path={`mounts_and_vehicles.${index}.crew_required`} label="Crew required" value={entry.crew_required} min={0} onPatch={onPatch} />
            <NumberField path={`mounts_and_vehicles.${index}.passenger_capacity`} label="Passenger capacity" value={entry.passenger_capacity} min={0} onPatch={onPatch} />
            <TextField path={`mounts_and_vehicles.${index}.stabled_location`} label="Stabled location" value={entry.stabled_location} onPatch={onPatch} />
            <TextField path={`mounts_and_vehicles.${index}.notes`} label="Mount notes" value={entry.notes} onPatch={onPatch} multiline />
          </>
        )}
      />

      <ConsequenceSelector label="Stronghold and facility" selectedId="" onSelect={() => undefined} />
      <ConsequenceSelector label="Retainer" selectedId="" onSelect={() => undefined} />
      <CollectionEditor
        path="strongholds"
        label="Stronghold"
        values={draft.strongholds}
        onPatch={onPatch}
        createValue={(): CharacterStrongholdAsset => ({
          updated_at: new Date().toISOString(),
          id: crypto.randomUUID(),
          name: 'New stronghold',
          asset_type: 'bastion',
          location: '',
          treasury: {
            updated_at: new Date().toISOString(),
            purse: {
              updated_at: new Date().toISOString(),
              cp: 0, sp: 0, ep: 0, gp: 0, pp: 0,
            },
            valuables: [],
            coin_weight_divisor: 50,
          },
          upkeep_gp_per_tenday: 0,
          facilities: [],
          retainers: [],
          notes: '',
        })}
        renderItem={(stronghold, strongholdIndex) => (
          <>
            <TextField path={`strongholds.${strongholdIndex}.updated_at`} label="Stronghold updated at" value={stronghold.updated_at} onPatch={onPatch} />
            <TextField path={`strongholds.${strongholdIndex}.id`} label="Stronghold id" value={stronghold.id} onPatch={onPatch} />
            <TextField path={`strongholds.${strongholdIndex}.name`} label="Stronghold name" value={stronghold.name} onPatch={onPatch} />
            <TextField path={`strongholds.${strongholdIndex}.asset_type`} label="Asset type" value={stronghold.asset_type} onPatch={onPatch} />
            <TextField path={`strongholds.${strongholdIndex}.location`} label="Stronghold location" value={stronghold.location} onPatch={onPatch} />
            <AssetTreasure path={`strongholds.${strongholdIndex}.treasury`} value={stronghold.treasury} onPatch={onPatch} />
            <NumberField path={`strongholds.${strongholdIndex}.upkeep_gp_per_tenday`} label="Upkeep per tenday (gp)" value={stronghold.upkeep_gp_per_tenday} min={0} step={0.1} onPatch={onPatch} />
            <CollectionEditor
              path={`strongholds.${strongholdIndex}.facilities`}
              label="Facility"
              values={stronghold.facilities}
              onPatch={onPatch}
              createValue={(): CharacterStrongholdFacility => ({
                updated_at: new Date().toISOString(),
                id: crypto.randomUUID(),
                name: 'New facility',
                facility_type: '',
                tier: 1,
                operational: true,
                notes: '',
              })}
              renderItem={(facility, index) => (
                <>
                  <TextField path={`strongholds.${strongholdIndex}.facilities.${index}.updated_at`} label="Facility updated at" value={facility.updated_at} onPatch={onPatch} />
                  <TextField path={`strongholds.${strongholdIndex}.facilities.${index}.id`} label="Facility id" value={facility.id} onPatch={onPatch} />
                  <TextField path={`strongholds.${strongholdIndex}.facilities.${index}.name`} label="Facility name" value={facility.name} onPatch={onPatch} />
                  <TextField path={`strongholds.${strongholdIndex}.facilities.${index}.facility_type`} label="Facility type" value={facility.facility_type} onPatch={onPatch} />
                  <NumberField path={`strongholds.${strongholdIndex}.facilities.${index}.tier`} label="Facility tier" value={facility.tier} min={1} max={5} onPatch={onPatch} />
                  <BooleanField path={`strongholds.${strongholdIndex}.facilities.${index}.operational`} label="Operational" value={facility.operational} onPatch={onPatch} />
                  <TextField path={`strongholds.${strongholdIndex}.facilities.${index}.notes`} label="Facility notes" value={facility.notes} onPatch={onPatch} multiline />
                </>
              )}
            />
            <CollectionEditor
              path={`strongholds.${strongholdIndex}.retainers`}
              label="Retainer"
              values={stronghold.retainers}
              onPatch={onPatch}
              createValue={(): CharacterHirelingRetainer => ({
                updated_at: new Date().toISOString(),
                id: crypto.randomUUID(),
                name: 'New retainer',
                role: '',
                wage_gp_per_day: 0.2,
                loyalty: 10,
                notes: '',
              })}
              renderItem={(retainer, index) => (
                <>
                  <TextField path={`strongholds.${strongholdIndex}.retainers.${index}.updated_at`} label="Retainer updated at" value={retainer.updated_at} onPatch={onPatch} />
                  <TextField path={`strongholds.${strongholdIndex}.retainers.${index}.id`} label="Retainer id" value={retainer.id} onPatch={onPatch} />
                  <TextField path={`strongholds.${strongholdIndex}.retainers.${index}.name`} label="Retainer name" value={retainer.name} onPatch={onPatch} />
                  <TextField path={`strongholds.${strongholdIndex}.retainers.${index}.role`} label="Retainer role" value={retainer.role} onPatch={onPatch} />
                  <NumberField path={`strongholds.${strongholdIndex}.retainers.${index}.wage_gp_per_day`} label="Wage per day (gp)" value={retainer.wage_gp_per_day} min={0} step={0.1} onPatch={onPatch} />
                  <NumberField path={`strongholds.${strongholdIndex}.retainers.${index}.loyalty`} label="Loyalty" value={retainer.loyalty} min={0} max={20} onPatch={onPatch} />
                  <TextField path={`strongholds.${strongholdIndex}.retainers.${index}.notes`} label="Retainer notes" value={retainer.notes} onPatch={onPatch} multiline />
                </>
              )}
            />
            <TextField path={`strongholds.${strongholdIndex}.notes`} label="Stronghold notes" value={stronghold.notes} onPatch={onPatch} multiline />
          </>
        )}
      />
    </div>
  )
}
