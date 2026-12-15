import { ABILITY_KEYS } from '../../../../shared/lib/character'
import {
  NumberField,
  NumberMapField,
  StringListField,
  TextField,
  type CharacterWizardStepProps,
} from '../characterWizardTypes'
import { ConsequenceSelector } from '../ConsequenceSelector'

export function AbilitiesProficienciesStep({ draft, onPatch }: CharacterWizardStepProps) {
  return (
    <div className="wizard-step-fields">
      <TextField path="abilities.updated_at" label="Abilities updated at" value={draft.abilities.updated_at} onPatch={onPatch} />
      {ABILITY_KEYS.map((key) => (
        <NumberField key={key} path={`abilities.${key}`} label={key} value={draft.abilities[key]} min={0} max={30} onPatch={onPatch} />
      ))}
      <TextField path="proficiencies.updated_at" label="Proficiencies updated at" value={draft.proficiencies.updated_at} onPatch={onPatch} />
      <ConsequenceSelector label="Saving throw proficiency" selectedId="" onSelect={() => undefined} />
      <ConsequenceSelector label="Skill and expertise" selectedId="" onSelect={() => undefined} />
      <ConsequenceSelector label="Armor, weapon and tool proficiency" selectedId="" onSelect={() => undefined} />
      <ConsequenceSelector label="Language" selectedId="" onSelect={() => undefined} />
      {([
        'saving_throws', 'half_skills', 'skills', 'expertise',
        'armor', 'weapons', 'tools', 'languages',
      ] as const).map((key) => (
        <StringListField key={key} path={`proficiencies.${key}`} label={key.replaceAll('_', ' ')} values={draft.proficiencies[key]} onPatch={onPatch} />
      ))}
      <TextField path="skills.updated_at" label="Skills updated at" value={draft.skills.updated_at} onPatch={onPatch} />
      <NumberMapField path="skills.misc_skill_bonuses" label="Miscellaneous skill bonus" value={draft.skills.misc_skill_bonuses} onPatch={onPatch} />
      <NumberMapField path="skills.misc_save_bonuses" label="Miscellaneous save bonus" value={draft.skills.misc_save_bonuses} onPatch={onPatch} />
      <NumberMapField path="skills.passive_bonuses" label="Passive bonus" value={draft.skills.passive_bonuses} onPatch={onPatch} />
    </div>
  )
}
