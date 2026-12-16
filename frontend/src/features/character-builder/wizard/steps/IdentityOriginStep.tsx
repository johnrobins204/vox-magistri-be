import {
  SelectField,
  TextField,
  type CharacterWizardStepProps,
  type SelectOption,
} from '../characterWizardTypes'
import { formatSlugLabel } from '../../../../shared/lib/character'
import { getSpecies } from '../../../../shared/lib/api'
import { toSpeciesConsequenceTiles } from '../catalogAdapters'
import { ConsequenceSelector } from '../ConsequenceSelector'

const ALIGNMENT_SLUGS = [
  'lawful_good', 'neutral_good', 'chaotic_good', 'lawful_neutral',
  'true_neutral', 'chaotic_neutral', 'lawful_evil', 'neutral_evil',
  'chaotic_evil', 'unaligned',
] as const

const ALIGNMENT_OPTIONS: SelectOption[] = ALIGNMENT_SLUGS.map((slug) => ({
  value: slug,
  label: formatSlugLabel(slug),
}))

const SUBSPECIES_BY_SPECIES: Record<string, readonly SelectOption[]> = {
  dwarf: [
    { value: 'hill-dwarf', label: 'Hill Dwarf' },
    { value: 'mountain-dwarf', label: 'Mountain Dwarf' },
  ],
  elf: [
    { value: 'high-elf', label: 'High Elf' },
    { value: 'wood-elf', label: 'Wood Elf' },
    { value: 'drow', label: 'Drow' },
  ],
  gnome: [
    { value: 'forest-gnome', label: 'Forest Gnome' },
    { value: 'rock-gnome', label: 'Rock Gnome' },
  ],
  halfling: [
    { value: 'lightfoot-halfling', label: 'Lightfoot Halfling' },
    { value: 'stout-halfling', label: 'Stout Halfling' },
  ],
  tiefling: [
    { value: 'abyssal', label: 'Abyssal' },
    { value: 'chthonic', label: 'Chthonic' },
    { value: 'infernal', label: 'Infernal' },
  ],
}

const BACKGROUND_OPTIONS: readonly SelectOption[] = [
  { value: 'acolyte', label: 'Acolyte' },
  { value: 'artisan', label: 'Artisan' },
  { value: 'charlatan', label: 'Charlatan' },
  { value: 'criminal', label: 'Criminal' },
  { value: 'entertainer', label: 'Entertainer' },
  { value: 'farmer', label: 'Farmer' },
  { value: 'guard', label: 'Guard' },
  { value: 'guide', label: 'Guide' },
  { value: 'hermit', label: 'Hermit' },
  { value: 'merchant', label: 'Merchant' },
  { value: 'noble', label: 'Noble' },
  { value: 'sage', label: 'Sage' },
  { value: 'sailor', label: 'Sailor' },
  { value: 'scribe', label: 'Scribe' },
  { value: 'soldier', label: 'Soldier' },
  { value: 'wayfarer', label: 'Wayfarer' },
]

function withCurrentFallback(
  options: readonly SelectOption[],
  currentSlug: string,
): SelectOption[] {
  if (!currentSlug) return [...options]
  const exists = options.some((opt) =>
    typeof opt === 'string' ? opt === currentSlug : opt.value === currentSlug,
  )
  return exists
    ? [...options]
    : [{ value: currentSlug, label: formatSlugLabel(currentSlug) }, ...options]
}

const loadSpecies = async () => toSpeciesConsequenceTiles(await getSpecies())

export function IdentityOriginStep({ draft, onPatch }: CharacterWizardStepProps) {
  const subspeciesBase = SUBSPECIES_BY_SPECIES[draft.identity.species_slug] ?? []
  const subspeciesOptions = withCurrentFallback(
    subspeciesBase,
    draft.identity.subspecies_slug,
  )
  const backgroundOptions = withCurrentFallback(
    BACKGROUND_OPTIONS,
    draft.identity.background_slug,
  )

  const handleSpeciesSelect = (speciesSlug: string) => {
    onPatch('identity.species_slug', speciesSlug)
    const validSubspecies = SUBSPECIES_BY_SPECIES[speciesSlug] ?? []
    const stillValid = validSubspecies.some((opt) =>
      typeof opt === 'string'
        ? opt === draft.identity.subspecies_slug
        : opt.value === draft.identity.subspecies_slug,
    )
    if (!stillValid && draft.identity.subspecies_slug !== '') {
      onPatch('identity.subspecies_slug', '')
    }
  }

  return (
    <div className="wizard-step-fields">
      <input type="hidden" data-character-path="identity.updated_at" value={draft.identity.updated_at} readOnly />
      <TextField
        path="identity.name"
        label="Name"
        value={draft.identity.name}
        onPatch={onPatch}
        maxLength={60}
      />

      <ConsequenceSelector
        label="Species"
        selectedId={draft.identity.species_slug}
        load={loadSpecies}
        onSelect={handleSpeciesSelect}
      />

      {subspeciesOptions.length > 0 && (
        <SelectField
          path="identity.subspecies_slug"
          label="Lineage / Subspecies"
          value={draft.identity.subspecies_slug}
          options={subspeciesOptions}
          onPatch={onPatch}
          nullable
        />
      )}

      <SelectField
        path="identity.background_slug"
        label="Background"
        value={draft.identity.background_slug}
        options={backgroundOptions}
        onPatch={onPatch}
        nullable
      />

      <SelectField
        path="identity.alignment"
        label="Alignment"
        value={draft.identity.alignment ?? ''}
        options={ALIGNMENT_OPTIONS}
        onPatch={onPatch}
        nullable
      />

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
