import type { CharacterPersistentResource } from '../../../../types'
import {
  NumberField,
  NumberMapField,
  SelectField,
  StringListField,
  TextField,
  type CharacterWizardStepProps,
} from '../characterWizardTypes'
import { ConsequenceSelector } from '../ConsequenceSelector'

const RECHARGE = ['none', 'turn', 'dawn', 'short_rest', 'long_rest']

function ResourceMap({
  path,
  label,
  values,
  onPatch,
}: {
  path: string
  label: string
  values: Record<string, CharacterPersistentResource>
  onPatch: CharacterWizardStepProps['onPatch']
}) {
  const rename = (oldKey: string, newKey: string) => {
    const next = { ...values, [newKey]: values[oldKey] }
    if (newKey !== oldKey) delete next[oldKey]
    onPatch(path, next)
  }
  return (
    <fieldset className="wizard-map">
      <legend>{label}</legend>
      {Object.entries(values).map(([key, resource]) => (
        <div key={key} className="wizard-collection-item">
          <label className="form-field">
            <span>{label} key</span>
            <input
              data-character-path={`${path}.${key}.__key`}
              value={key}
              onChange={(event) => rename(key, event.target.value)}
            />
          </label>
          <TextField path={`${path}.${key}.updated_at`} label="Resource updated at" value={resource.updated_at} onPatch={onPatch} />
          <NumberField path={`${path}.${key}.remaining`} label="Remaining" value={resource.remaining} min={0} onPatch={onPatch} />
          <NumberField path={`${path}.${key}.maximum`} label="Maximum" value={resource.maximum} min={0} onPatch={onPatch} />
          <SelectField path={`${path}.${key}.recharge_on`} label="Recharge on" value={resource.recharge_on} options={RECHARGE} onPatch={onPatch} />
          <button
            type="button"
            onClick={() => onPatch(path, Object.fromEntries(
              Object.entries(values).filter(([candidate]) => candidate !== key),
            ))}
          >
            Remove {key}
          </button>
        </div>
      ))}
      <button
        type="button"
        onClick={() => onPatch(path, {
          ...values,
          [`new_resource_${Object.keys(values).length + 1}`]: {
            updated_at: new Date().toISOString(),
            remaining: 0,
            maximum: 0,
            recharge_on: 'none',
          } satisfies CharacterPersistentResource,
        })}
      >
        Add {label}
      </button>
    </fieldset>
  )
}

export function CombatResourcesStep({ draft, onPatch }: CharacterWizardStepProps) {
  const combat = draft.economy_profile.combat_stats
  return (
    <div className="wizard-step-fields">
      <ConsequenceSelector label="Limited resource" selectedId="" onSelect={() => undefined} />
      <NumberField path="ac" label="Armor class" value={draft.ac} min={0} max={30} onPatch={onPatch} />
      <StringListField path="conditions" label="Condition" values={draft.conditions} maxItems={8} onPatch={onPatch} />
      <TextField path="hit_points.updated_at" label="Hit points updated at" value={draft.hit_points.updated_at} onPatch={onPatch} />
      <NumberField path="hit_points.current" label="Current hit points" value={draft.hit_points.current} min={0} max={999} onPatch={onPatch} />
      <NumberField path="hit_points.maximum" label="Maximum hit points" value={draft.hit_points.maximum} min={1} max={999} onPatch={onPatch} />
      <NumberField path="hit_points.temporary" label="Temporary hit points" value={draft.hit_points.temporary} min={0} max={999} onPatch={onPatch} />
      <NumberMapField path="hit_points.hit_dice_current" label="Current hit die" value={draft.hit_points.hit_dice_current} onPatch={onPatch} />
      <NumberMapField path="hit_points.hit_dice_max" label="Maximum hit die" value={draft.hit_points.hit_dice_max} onPatch={onPatch} />
      <NumberField path="hit_points.death_successes" label="Death save successes" value={draft.hit_points.death_successes} min={0} max={3} onPatch={onPatch} />
      <NumberField path="hit_points.death_failures" label="Death save failures" value={draft.hit_points.death_failures} min={0} max={3} onPatch={onPatch} />
      <TextField path="economy_profile.updated_at" label="Economy updated at" value={draft.economy_profile.updated_at} onPatch={onPatch} />
      <TextField path="economy_profile.combat_stats.updated_at" label="Combat stats updated at" value={combat.updated_at} onPatch={onPatch} />
      {([
        'speed_walk', 'speed_fly', 'speed_swim', 'speed_climb', 'speed_burrow',
      ] as const).map((key) => (
        <NumberField key={key} path={`economy_profile.combat_stats.${key}`} label={key.replaceAll('_', ' ')} value={combat[key]} min={0} onPatch={onPatch} />
      ))}
      <NumberField path="economy_profile.combat_stats.armor_class" label="Combat armor class" value={combat.armor_class} min={0} max={30} onPatch={onPatch} />
      <NumberField path="economy_profile.combat_stats.initiative_bonus" label="Initiative bonus" value={combat.initiative_bonus} onPatch={onPatch} />
      <NumberField path="economy_profile.combat_stats.passive_perception" label="Passive perception" value={combat.passive_perception} onPatch={onPatch} />
      <NumberField path="economy_profile.combat_stats.passive_investigation" label="Passive investigation" value={combat.passive_investigation} onPatch={onPatch} />
      <NumberField path="economy_profile.combat_stats.passive_insight" label="Passive insight" value={combat.passive_insight} onPatch={onPatch} />
      <TextField path="economy_profile.resources.updated_at" label="Resources updated at" value={draft.economy_profile.resources.updated_at} onPatch={onPatch} />
      <ResourceMap path="economy_profile.resources.features" label="Feature resource" values={draft.economy_profile.resources.features} onPatch={onPatch} />
      <ResourceMap path="economy_profile.resources.inventory_charges" label="Inventory charge" values={draft.economy_profile.resources.inventory_charges} onPatch={onPatch} />
    </div>
  )
}
