import { useEffect, useState } from 'react'
import { ConsequenceTile, type ConsequenceTileOption } from './ConsequenceTile'

interface ConsequenceSelectorProps {
  label: string
  selectedId: string
  onSelect: (id: string) => void
  load?: () => Promise<ConsequenceTileOption[]>
}

type CatalogState =
  | { kind: 'loading' }
  | { kind: 'success'; options: ConsequenceTileOption[] }
  | { kind: 'empty' }
  | { kind: 'error' }
  | { kind: 'unavailable' }

export function ConsequenceSelector({
  label,
  selectedId,
  onSelect,
  load,
}: ConsequenceSelectorProps) {
  const [attempt, setAttempt] = useState(0)
  const [state, setState] = useState<CatalogState>(
    load ? { kind: 'loading' } : { kind: 'unavailable' },
  )

  useEffect(() => {
    if (!load) {
      setState({ kind: 'unavailable' })
      return
    }
    let active = true
    setState({ kind: 'loading' })
    load().then(
      (options) => {
        if (!active) return
        setState(options.length ? { kind: 'success', options } : { kind: 'empty' })
      },
      () => {
        if (active) setState({ kind: 'error' })
      },
    )
    return () => {
      active = false
    }
  }, [attempt, load])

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
      {state.kind === 'unavailable' ? (
        <p role="note" data-catalog-state="unavailable">
          The {label} backend domain is not represented yet. This is tracked as catalog
          backlog; the raw canonical fields remain editable, with no inferred consequences.
        </p>
      ) : null}
      {state.kind === 'success' ? (
        <div role="group" aria-label={`${label} choices`} data-catalog-state="success">
          {state.options.map((option) => (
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
