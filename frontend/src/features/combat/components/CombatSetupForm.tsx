import type { CombatSide } from "../../../types";
import { COMBAT_SIDE_OPTIONS } from "../combatLogic";
import type { CombatSetupFormProps } from "../types";

export function CombatSetupForm({
  setup,
  name,
  side,
  initiative,
  hp,
  busy,
  hasCharacter,
  onNameChange,
  onSideChange,
  onInitiativeChange,
  onHpChange,
  onAddParticipant,
  onRemoveSetupIndex,
  onAddPlayer,
  onBegin,
}: CombatSetupFormProps) {
  return (
    <div className="combat-setup">
      <div className="combat-setup-row">
        <input
          aria-label="Participant name"
          placeholder="Participant"
          value={name}
          onChange={(event) => onNameChange(event.target.value)}
        />
        <select
          aria-label="Participant side"
          value={side}
          onChange={(event) => onSideChange(event.target.value as CombatSide)}
        >
          {COMBAT_SIDE_OPTIONS.map((value) => (
            <option key={value} value={value}>
              {value}
            </option>
          ))}
        </select>
      </div>
      <div className="combat-setup-row">
        <label>
          Init
          <input
            type="number"
            value={initiative}
            onChange={(event) => onInitiativeChange(Number(event.target.value))}
          />
        </label>
        <label>
          HP
          <input
            type="number"
            value={hp}
            onChange={(event) => onHpChange(Number(event.target.value))}
          />
        </label>
        <button type="button" className="ghost" onClick={onAddParticipant}>
          Add
        </button>
      </div>
      <div className="combat-setup-list">
        {setup.map((participant, index) => (
          <div key={`${participant.name}-${index}`}>
            <span>{participant.name}</span>
            <button
              type="button"
              aria-label={`Remove ${participant.name}`}
              onClick={() => onRemoveSetupIndex(index)}
            >
              ×
            </button>
          </div>
        ))}
      </div>
      <button
        type="button"
        className="ghost"
        onClick={onAddPlayer}
        disabled={!hasCharacter}
      >
        Add active hero
      </button>
      <button
        type="button"
        onClick={onBegin}
        disabled={busy || (!setup.length && !hasCharacter)}
      >
        Start encounter
      </button>
    </div>
  );
}
