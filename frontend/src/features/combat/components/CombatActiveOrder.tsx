import type { CombatActiveOrderProps } from "../types";
import { CombatParticipantRow } from "./CombatParticipantRow";

export function CombatActiveOrder({
  encounter,
  busy,
  onUpdateHp,
  onUpdateConditions,
  onRemoveParticipant,
  onAdvanceTurn,
  onEndCombat,
  onError,
}: CombatActiveOrderProps) {
  return (
    <div className="combat-active">
      <ol className="combat-order">
        {encounter.participants.map((participant) => (
          <CombatParticipantRow
            key={participant.id}
            participant={participant}
            isActive={participant.id === encounter.active_participant_id}
            onUpdateHp={onUpdateHp}
            onUpdateConditions={onUpdateConditions}
            onRemove={onRemoveParticipant}
            onError={onError}
          />
        ))}
      </ol>
      <div className="combat-actions">
        <button type="button" onClick={onAdvanceTurn} disabled={busy}>
          Next turn
        </button>
        <button
          type="button"
          className="ghost"
          onClick={onEndCombat}
          disabled={busy}
        >
          End
        </button>
      </div>
    </div>
  );
}
