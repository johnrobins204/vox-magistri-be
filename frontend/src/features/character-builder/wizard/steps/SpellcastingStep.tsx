import type { CharacterKnownSpell, CharacterSpellSlotPool } from '../../../../types'
import {
  BooleanField,
  CollectionEditor,
  NumberField,
  SelectField,
  TextField,
  type CharacterWizardStepProps,
} from '../characterWizardTypes'
import { ConsequenceSelector } from '../ConsequenceSelector'

const ABILITIES = ['strength', 'dexterity', 'constitution', 'intelligence', 'wisdom', 'charisma']

const newSlot = (): CharacterSpellSlotPool => ({
  updated_at: new Date().toISOString(),
  slot_level: 1,
  max_slots: 0,
  used_slots: 0,
})

function SlotFields({
  path,
  pool,
  onPatch,
}: {
  path: string
  pool: CharacterSpellSlotPool
  onPatch: CharacterWizardStepProps['onPatch']
}) {
  return (
    <>
      <TextField path={`${path}.updated_at`} label="Slot pool updated at" value={pool.updated_at} onPatch={onPatch} />
      <NumberField path={`${path}.slot_level`} label="Slot level" value={pool.slot_level} min={1} max={9} onPatch={onPatch} />
      <NumberField path={`${path}.max_slots`} label="Maximum slots" value={pool.max_slots} min={0} max={10} onPatch={onPatch} />
      <NumberField path={`${path}.used_slots`} label="Used slots" value={pool.used_slots} min={0} max={10} onPatch={onPatch} />
    </>
  )
}

export function SpellcastingStep({ draft, onPatch }: CharacterWizardStepProps) {
  const spellcasting = draft.spellcasting
  const renameSlot = (oldKey: string, newKey: string) => {
    const next = { ...spellcasting.slots, [newKey]: spellcasting.slots[oldKey] }
    if (oldKey !== newKey) delete next[oldKey]
    onPatch('spellcasting.slots', next)
  }
  return (
    <div className="wizard-step-fields">
      <TextField path="spellcasting.updated_at" label="Spellcasting updated at" value={spellcasting.updated_at} onPatch={onPatch} />
      <SelectField path="spellcasting.spellcasting_ability" label="Spellcasting ability" value={spellcasting.spellcasting_ability ?? ''} options={ABILITIES} onPatch={onPatch} nullable />
      <ConsequenceSelector label="Spell slot" selectedId="" onSelect={() => undefined} />
      <fieldset className="wizard-map">
        <legend>Spell slot pools</legend>
        {Object.entries(spellcasting.slots).map(([key, pool]) => (
          <div key={key} className="wizard-collection-item">
            <TextField path={`spellcasting.slots.${key}.__key`} label="Spell slot key" value={key} onPatch={(nextPath, value) => {
              void nextPath
              renameSlot(key, String(value))
            }} />
            <SlotFields path={`spellcasting.slots.${key}`} pool={pool as CharacterSpellSlotPool} onPatch={onPatch} />
            <button
              type="button"
              onClick={() => onPatch('spellcasting.slots', Object.fromEntries(
                Object.entries(spellcasting.slots).filter(([candidate]) => candidate !== key),
              ))}
            >
              Remove spell slot pool {key}
            </button>
          </div>
        ))}
        <button
          type="button"
          onClick={() => onPatch('spellcasting.slots', {
            ...spellcasting.slots,
            [String(Math.max(0, ...Object.keys(spellcasting.slots).map(Number)) + 1)]: newSlot(),
          })}
        >
          Add spell slot pool
        </button>
      </fieldset>
      <fieldset className="wizard-collection-item">
        <legend>Pact slots</legend>
        {spellcasting.pact_slots ? (
          <>
            <SlotFields path="spellcasting.pact_slots" pool={spellcasting.pact_slots} onPatch={onPatch} />
            <button type="button" onClick={() => onPatch('spellcasting.pact_slots', null)}>Remove pact slots</button>
          </>
        ) : (
          <button type="button" onClick={() => onPatch('spellcasting.pact_slots', newSlot())}>Add pact slots</button>
        )}
      </fieldset>
      <ConsequenceSelector label="Spell and preparation" selectedId="" onSelect={() => undefined} />
      <CollectionEditor
        path="spellcasting.spells"
        label="Spell"
        values={spellcasting.spells}
        onPatch={onPatch}
        createValue={(): CharacterKnownSpell => ({
          updated_at: new Date().toISOString(),
          spell_slug: 'new-spell',
          prepared: false,
          always_prepared: false,
        })}
        renderItem={(spell, index) => (
          <>
            <TextField path={`spellcasting.spells.${index}.updated_at`} label="Spell updated at" value={spell.updated_at} onPatch={onPatch} />
            <TextField path={`spellcasting.spells.${index}.spell_slug`} label="Spell slug" value={spell.spell_slug} onPatch={onPatch} maxLength={64} />
            <BooleanField path={`spellcasting.spells.${index}.prepared`} label="Prepared" value={spell.prepared} onPatch={onPatch} />
            <BooleanField path={`spellcasting.spells.${index}.always_prepared`} label="Always prepared" value={spell.always_prepared} onPatch={onPatch} />
          </>
        )}
      />
      <NumberField path="spellcasting.dc_bonus" label="Spell save DC bonus" value={spellcasting.dc_bonus} onPatch={onPatch} />
      <NumberField path="spellcasting.attack_bonus" label="Spell attack bonus" value={spellcasting.attack_bonus} onPatch={onPatch} />
    </div>
  )
}
