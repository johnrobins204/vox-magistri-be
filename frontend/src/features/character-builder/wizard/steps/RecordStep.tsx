import { SelectField, TextField, type CharacterWizardStepProps } from '../characterWizardTypes'

export function RecordStep({ draft, onPatch }: CharacterWizardStepProps) {
  return (
    <div className="wizard-step-fields">
      <TextField path="updated_at" label="Record updated at" value={draft.updated_at} onPatch={onPatch} />
      <TextField path="id" label="Character id" value={draft.id} onPatch={onPatch} maxLength={64} />
      <SelectField path="ruleset" label="Ruleset" value={draft.ruleset} options={['5.5e']} onPatch={onPatch} />
    </div>
  )
}
