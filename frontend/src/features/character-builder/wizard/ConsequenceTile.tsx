export interface ConsequenceTileOption {
  id: string
  label: string
  summary: string
  consequences: readonly string[]
  provenance?: string
}

interface ConsequenceTileProps extends ConsequenceTileOption {
  selected: boolean
  onSelect: (id: string) => void
}

export function ConsequenceTile({
  id,
  label,
  summary,
  consequences,
  provenance,
  selected,
  onSelect,
}: ConsequenceTileProps) {
  return (
    <button
      type="button"
      className="consequence-tile"
      data-consequence-id={id}
      aria-pressed={selected}
      onClick={() => onSelect(id)}
    >
      <span className="consequence-tile-label">{label}</span>
      {summary ? <span className="consequence-tile-summary">{summary}</span> : null}
      <span className="consequence-tile-facts">
        <span className="consequence-tile-facts-label">Consequences</span>
        <span>
          {consequences.map((fact) => (
            <span key={fact} className="consequence-tile-fact">{fact}</span>
          ))}
        </span>
      </span>
      {provenance ? (
        <span className="consequence-tile-provenance">Source: {provenance}</span>
      ) : null}
    </button>
  )
}
