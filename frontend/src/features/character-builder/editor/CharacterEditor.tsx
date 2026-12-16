import type { CharacterPath, CharacterPathValue } from '../../../shared/lib/character'
import { useEffect, useRef, useState } from 'react'
import '../../../styles/modules/CharacterWizardModal.module.css'
import { normalizeCharacter, type Character } from '../../../shared/lib/character'
import {
  STEP_HEADINGS,
  setCharacterPath,
} from '../wizard/characterWizardTypes'
import { IdentityOriginStep } from '../wizard/steps/IdentityOriginStep'
import { ProgressionStep } from '../wizard/steps/ProgressionStep'
import { AbilitiesProficienciesStep } from '../wizard/steps/AbilitiesProficienciesStep'
import { CombatResourcesStep } from '../wizard/steps/CombatResourcesStep'
import { EquipmentTreasureStep } from '../wizard/steps/EquipmentTreasureStep'
import { SpellcastingStep } from '../wizard/steps/SpellcastingStep'
import { StoryStep } from '../wizard/steps/StoryStep'
import { AssetsStep } from '../wizard/steps/AssetsStep'
import { RecordStep } from '../wizard/steps/RecordStep'
import { validationErrors } from './characterValidation'

export interface CharacterEditorProps {
  initialCharacter: Character
  existing?: boolean
  onSave: (character: Character) => void
  onCancel: () => void
}

const STEPS = [
  IdentityOriginStep,
  ProgressionStep,
  AbilitiesProficienciesStep,
  CombatResourcesStep,
  EquipmentTreasureStep,
  SpellcastingStep,
  StoryStep,
  AssetsStep,
  RecordStep,
]

export function CharacterEditor({
  initialCharacter,
  existing = false,
  onSave,
  onCancel,
}: CharacterEditorProps) {
  const [draft, setDraft] = useState(() => structuredClone(initialCharacter))
  const [stepIndex, setStepIndex] = useState(0)
  const [error, setError] = useState('')
  const headingRef = useRef<HTMLHeadingElement>(null)

  useEffect(() => {
    void stepIndex
    headingRef.current?.focus()
  }, [stepIndex])

  useEffect(() => {
    const cancel = (event: KeyboardEvent) => {
      if (event.key === 'Escape') onCancel()
    }
    document.addEventListener('keydown', cancel)
    return () => document.removeEventListener('keydown', cancel)
  }, [onCancel])

  const patch = <P extends CharacterPath>(path: P, value: CharacterPathValue<P>) => {
    setDraft((current) => setCharacterPath(current, path, value))
    setError('')
  }
  const validate = () => {
    const errors = validationErrors(draft)
    if (errors.length > 0) {
      setError(errors[0])
      return false
    }
    setError('')
    return true
  }
  const Step = STEPS[stepIndex]

  return (
    <section
      className="character-wizard"
      data-step={stepIndex}
      aria-label={existing ? 'Edit character' : 'Create character'}
    >
      <nav className="wizard-nav" aria-label="Character sheet steps">
        <ol className="wizard-steps">
          {STEP_HEADINGS.map((heading, index) => (
            <li
              key={heading}
              className="wizard-step"
              data-step-label
              aria-current={index === stepIndex ? 'step' : undefined}
            >
              {heading}
            </li>
          ))}
        </ol>
      </nav>
      <h2
        ref={headingRef}
        className="wizard-step-heading"
        tabIndex={-1}
        data-wizard-heading
      >
        {STEP_HEADINGS[stepIndex]}
      </h2>
      {error ? <p role="alert">{error}</p> : null}
      <div className="wizard-step-body">
        <Step draft={draft} onPatch={patch} />
      </div>
      <footer className="modal-actions wizard-footer-actions">
        <button type="button" className="ghost" onClick={onCancel}>Cancel</button>
        <button
          type="button"
          className="ghost"
          disabled={stepIndex === 0}
          onClick={() => {
            setError('')
            setStepIndex((current) => Math.max(0, current - 1))
          }}
        >
          Previous
        </button>
        {stepIndex < STEPS.length - 1 ? (
          <button
            type="button"
            className="button"
            onClick={() => {
              if (validate()) setStepIndex((current) => current + 1)
            }}
          >
            Next
          </button>
        ) : (
          <button
            type="button"
            className="button"
            onClick={() => {
              if (validate()) onSave(normalizeCharacter(draft))
            }}
          >
            Save character
          </button>
        )}
      </footer>
    </section>
  )
}
