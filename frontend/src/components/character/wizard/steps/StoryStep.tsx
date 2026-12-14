import { StringListField, TextField, type CharacterWizardStepProps } from '../characterWizardTypes'

export function StoryStep({ draft, onPatch }: CharacterWizardStepProps) {
  return (
    <div className="wizard-step-fields">
      <StringListField path="identity.personality_traits" label="Personality trait" values={draft.identity.personality_traits} maxItems={10} onPatch={onPatch} />
      <StringListField path="identity.ideals" label="Ideal" values={draft.identity.ideals} maxItems={10} onPatch={onPatch} />
      <StringListField path="identity.bonds" label="Bond" values={draft.identity.bonds} maxItems={10} onPatch={onPatch} />
      <StringListField path="identity.flaws" label="Flaw" values={draft.identity.flaws} maxItems={10} onPatch={onPatch} />
      <TextField path="identity.backstory" label="Backstory" value={draft.identity.backstory} onPatch={onPatch} multiline maxLength={10000} />
      <TextField path="notes" label="Notes" value={draft.notes} onPatch={onPatch} multiline maxLength={4000} />
    </div>
  )
}
