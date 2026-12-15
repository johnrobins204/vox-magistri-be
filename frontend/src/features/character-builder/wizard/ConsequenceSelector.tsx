import { useEffect, useState } from 'react'
import { ConsequenceTile, type ConsequenceTileOption } from './ConsequenceTile'
import '../../../styles/modules/ConsequenceTiles.module.css'

interface ConsequenceSelectorProps {
  label: string
  selectedId: string
  onSelect: (id: string) => void
  load?: (parentId: string | null) => Promise<ConsequenceChoice[]>
  filter?: 'classes' | 'subclasses'
  parentId?: string
}

type ConsequenceChoice = ConsequenceTileOption & { parentId?: string | null }

type CatalogState =
  | { kind: 'loading'; options?: ConsequenceChoice[] }
  | { kind: 'success'; options: ConsequenceChoice[] }
  | { kind: 'empty' }
  | { kind: 'error'; options?: ConsequenceChoice[] }
  | { kind: 'unavailable' }
  | { kind: 'no-parent' }

export function ConsequenceSelector({
  label,
  selectedId,
  onSelect,
  load,
  filter,
  parentId,
}: ConsequenceSelectorProps) {
  const [attempt, setAttempt] = useState(0)
  const [state, setState] = useState<CatalogState>(
    !load
      ? { kind: 'unavailable' }
      : filter === 'subclasses' && !parentId
        ? { kind: 'no-parent' }
        : { kind: 'loading' },
  )

  useEffect(() => {
    void attempt
    if (filter === 'subclasses' && !parentId) {
      setState({ kind: 'no-parent' })
      return
    }
    if (!load) {
      setState({ kind: 'unavailable' })
      return
    }
    let active = true
    setState((current) => ({
      kind: 'loading',
      options: current.kind === 'success' || current.kind === 'loading'
        ? current.options
        : current.kind === 'error'
          ? current.options
          : undefined,
    }))
    load(parentId ?? null).then(
      (options) => {
        if (!active) return
        setState(options.length ? { kind: 'success', options } : { kind: 'empty' })
      },
      () => {
        if (active) {
          setState((current) => ({
            kind: 'error',
            options: current.kind === 'loading' ? current.options : undefined,
          }))
        }
      },
    )
    return () => {
      active = false
    }
  }, [attempt, filter, load, parentId])

  const catalogOptions = state.kind === 'success' || state.kind === 'loading' || state.kind === 'error'
    ? state.options
    : undefined
  const visibleOptions = catalogOptions
    ? catalogOptions.filter((option) => {
      if (filter === 'classes') return option.parentId === null
      if (filter === 'subclasses') return option.parentId === parentId
      return true
    })
    : []
  const noMatchingOptions = state.kind === 'success' && visibleOptions.length === 0
  const subclassMismatch = filter === 'subclasses' && Boolean(selectedId) && (
    state.kind === 'no-parent' ||
    catalogOptions !== undefined && !visibleOptions.some((option) => option.id === selectedId)
  )

  return (
    <section className="consequence-selector" aria-label={`${label} catalog`}>
      <h3>{label} catalog</h3>
      {state.kind === 'loading' ? (
        <p role="status" data-catalog-state="loading">Loading {label} catalog choices…</p>
      ) : null}
      {state.kind === 'error' ? (
        <div role="alert" data-catalog-state="error">
          <p>{label} catalog could not be loaded.</p>
          <button type="button" onClick={() => setAttempt((value) => value + 1)}>
            Retry {label} catalog
          </button>
        </div>
      ) : null}
      {state.kind === 'empty' ? (
        <p role="status" data-catalog-state="empty">
          No {label} catalog choices are available. The raw canonical fields remain editable.
        </p>
      ) : null}
      {state.kind === 'no-parent' ? (
        <p role="status" data-catalog-state="no-parent">
          Choose a class to see subclass choices. Any saved subclass slug remains unchanged.
        </p>
      ) : null}
      {noMatchingOptions ? (
        <p role="status" data-catalog-state="no-matching">
          No {label.toLowerCase()} choices are available for this class. Any saved slug remains unchanged.
        </p>
      ) : null}
      {state.kind === 'unavailable' ? (
        <p role="note" data-catalog-state="unavailable">
          The {label} backend domain is not represented yet. This is tracked as catalog
          backlog; the raw canonical fields remain editable, with no inferred consequences.
        </p>
      ) : null}
      {subclassMismatch ? (
        <p role="status" data-catalog-state="mismatch" aria-live="polite">
          Saved subclass slug “{selectedId}” is not among this class’s choices. It is unchanged;
          choose a matching subclass or clear it explicitly.
        </p>
      ) : null}
      {filter === 'subclasses' && selectedId ? (
        <button
          type="button"
          data-clear-selection
          aria-label={`Clear subclass selection for ${label}`}
          onClick={() => onSelect('')}
        >
          Clear subclass selection
        </button>
      ) : null}
      {state.kind === 'success' && visibleOptions.length > 0 ? (
        <div role="group" aria-label={`${label} choices`} data-catalog-state="success">
          {visibleOptions.map((option) => (
            <ConsequenceTile
              key={option.id}
              {...option}
              selected={option.id === selectedId}
              onSelect={onSelect}
            />
          ))}
        </div>
      ) : null}
    </section>
  )
}
