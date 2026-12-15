import {
  SelectField,
  TextField,
  type CharacterWizardStepProps,
} from '../characterWizardTypes'
import { getSpecies } from '../../../../shared/lib/api'
import { toSpeciesConsequenceTiles } from '../catalogAdapters'
import { ConsequenceSelector } from '../ConsequenceSelector'

const ALIGNMENTS = [
  'lawful_good', 'neutral_good', 'chaotic_good', 'lawful_neutral',
  'true_neutral', 'chaotic_neutral', 'lawful_evil', 'neutral_evil',
  'chaotic_evil', 'unaligned',
]

const loadSpecies = async () => toSpeciesConsequenceTiles(await getSpecies())

export function IdentityOriginStep({ draft, onPatch }: CharacterWizardStepProps) {
  return (
    <div className="wizard-step-fields">
      <TextField path="identity.updated_at" label="Identity updated at" value={draft.identity.updated_at} onPatch={onPatch} />
      <TextField path="identity.name" label="Name" value={draft.identity.name} onPatch={onPatch} maxLength={60} />
      <ConsequenceSelector
        label="Species"
        selectedId={draft.identity.species_slug}
        load={loadSpecies}
        onSelect={(id) => onPatch('identity.species_slug', id)}
      />
      <TextField path="identity.species_slug" label="Species slug" value={draft.identity.species_slug} onPatch={onPatch} maxLength={64} />
      <ConsequenceSelector label="Lineage" selectedId="" onSelect={() => undefined} />
      <TextField path="identity.subspecies_slug" label="Subspecies slug" value={draft.identity.subspecies_slug} onPatch={onPatch} maxLength={64} />
      <ConsequenceSelector label="Background" selectedId="" onSelect={() => undefined} />
      <TextField path="identity.background_slug" label="Background slug" value={draft.identity.background_slug} onPatch={onPatch} maxLength={64} />
      <ConsequenceSelector label="Alignment" selectedId="" onSelect={() => undefined} />
      <SelectField path="identity.alignment" label="Alignment" value={draft.identity.alignment ?? ''} options={ALIGNMENTS} onPatch={onPatch} nullable />
      <TextField path="identity.pronouns" label="Pronouns" value={draft.identity.pronouns} onPatch={onPatch} maxLength={80} />
      <TextField path="identity.age" label="Age" value={draft.identity.age} onPatch={onPatch} maxLength={80} />
      <TextField path="identity.height" label="Height" value={draft.identity.height} onPatch={onPatch} maxLength={40} />
      <TextField path="identity.weight" label="Weight" value={draft.identity.weight} onPatch={onPatch} maxLength={40} />
      <TextField path="identity.eyes" label="Eyes" value={draft.identity.eyes} onPatch={onPatch} maxLength={80} />
      <TextField path="identity.skin" label="Skin" value={draft.identity.skin} onPatch={onPatch} maxLength={80} />
      <TextField path="identity.hair" label="Hair" value={draft.identity.hair} onPatch={onPatch} maxLength={80} />
      <TextField path="identity.appearance" label="Appearance" value={draft.identity.appearance} onPatch={onPatch} multiline maxLength={2000} />
    </div>
  )
}
