import type { CharacterClassLevel } from '../../../../types'
import {
  BooleanField,
  CollectionEditor,
  NumberField,
  StringListField,
  TextField,
  type CharacterWizardStepProps,
} from '../characterWizardTypes'
import { getClasses } from '../../../../shared/lib/api'
import { toClassConsequenceTiles } from '../catalogAdapters'
import { ConsequenceSelector } from '../ConsequenceSelector'

const loadClassCatalog = async () => toClassConsequenceTiles(await getClasses())

export function ProgressionStep({ draft, onPatch }: CharacterWizardStepProps) {
  const now = new Date().toISOString()
  return (
    <div className="wizard-step-fields">
      <TextField path="progression.updated_at" label="Progression updated at" value={draft.progression.updated_at} onPatch={onPatch} />
      <NumberField path="progression.xp" label="Experience points" value={draft.progression.xp} min={0} onPatch={onPatch} />
      <BooleanField path="progression.milestone_leveling" label="Milestone leveling" value={draft.progression.milestone_leveling} onPatch={onPatch} />
      <ConsequenceSelector label="Feat" selectedId="" onSelect={() => undefined} />
      <StringListField path="progression.feats" label="Feat" values={draft.progression.feats} onPatch={onPatch} />
      <CollectionEditor
        path="progression.classes"
        label="Class"
        values={draft.progression.classes}
        onPatch={onPatch}
        createValue={(): CharacterClassLevel => ({
          updated_at: now,
          class_slug: '',
          subclass_slug: '',
          level: 1,
          hit_die_sides: 8,
          hit_dice_used: 0,
        })}
        renderItem={(entry, index) => (
          <>
            <TextField path={`progression.classes.${index}.updated_at`} label="Class updated at" value={entry.updated_at} onPatch={onPatch} />
            <TextField path={`progression.classes.${index}.class_slug`} label="Class slug" value={entry.class_slug} onPatch={onPatch} />
            <ConsequenceSelector
              label={`Class track ${index + 1}`}
              selectedId={entry.class_slug}
              load={loadClassCatalog}
              filter="classes"
              onSelect={(id) => onPatch(`progression.classes.${index}.class_slug`, id)}
            />
            <TextField path={`progression.classes.${index}.subclass_slug`} label="Subclass slug" value={entry.subclass_slug} onPatch={onPatch} />
            <ConsequenceSelector
              label={`Subclass track ${index + 1}`}
              selectedId={entry.subclass_slug}
              parentId={entry.class_slug || undefined}
              load={loadClassCatalog}
              filter="subclasses"
              onSelect={(id) => onPatch(`progression.classes.${index}.subclass_slug`, id)}
            />
            <NumberField path={`progression.classes.${index}.level`} label="Level" value={entry.level} min={1} max={20} onPatch={onPatch} />
            <NumberField path={`progression.classes.${index}.hit_die_sides`} label="Hit die sides" value={entry.hit_die_sides} min={4} max={12} onPatch={onPatch} />
            <NumberField path={`progression.classes.${index}.hit_dice_used`} label="Hit dice used" value={entry.hit_dice_used} min={0} onPatch={onPatch} />
          </>
        )}
      />
    </div>
  )
}
