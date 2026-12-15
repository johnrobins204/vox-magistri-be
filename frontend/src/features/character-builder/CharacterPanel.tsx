import { ABILITY_KEYS, modifier, type Character } from '../../shared/lib/character'

interface CharacterPanelProps {
  character: Character
}

export function CharacterPanel({ character }: CharacterPanelProps) {
  const hpPct = character.hit_points.maximum > 0
    ? Math.round((character.hit_points.current / character.hit_points.maximum) * 100)
    : 0
  const level = character.progression.classes.reduce((total, entry) => total + entry.level, 0)
  const primaryClass = character.progression.classes[0]?.class_slug ?? ''
  const summary = [
    `Level ${level}`,
    character.identity.species_slug,
    primaryClass,
  ].filter(Boolean).join(' · ')

  return (
    <aside
      id="hero-party"
      className="panel character-rail scroll-area"
      aria-label="Hero & Party"
    >
      <h2 className="zone-heading">Hero & Party</h2>
      <div className="portrait" aria-hidden="true">
        <span>{character.identity.name.charAt(0).toUpperCase() || '?'}</span>
      </div>
      <h2 className="char-name">{character.identity.name}</h2>
      <p className="char-lineage">{summary}</p>

      <div className="hp-block">
        <div className="hp-labels">
          <span>HP</span>
          <span>
            {character.hit_points.current} / {character.hit_points.maximum}
          </span>
        </div>
        <div className="hp-bar" role="meter" aria-valuenow={hpPct} aria-valuemin={0} aria-valuemax={100}>
          <div className="hp-fill" style={{ width: `${hpPct}%` }} />
        </div>
      </div>

      <div className="ac-chip">
        <span className="ac-value">{character.ac}</span>
        <span className="ac-label">Armor Class</span>
      </div>

      <div className="ability-grid">
        {ABILITY_KEYS.map((key) => (
          <div key={key} className="ability">
            <span className="ability-key">{key}</span>
            <span className="ability-score">{character.abilities[key]}</span>
            <span className="ability-mod">{modifier(character.abilities[key])}</span>
          </div>
        ))}
      </div>

      <div className="conditions">
        {character.conditions.map((condition) => (
          <span key={condition} className="condition-chip">
            {condition}
          </span>
        ))}
      </div>
    </aside>
  )
}
