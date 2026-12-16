import { parseConditionsInput } from "../combatLogic";
import type { CombatParticipantRowProps } from "../types";

export function CombatParticipantRow({
  participant,
  isActive,
  onUpdateHp,
  onUpdateConditions,
  onRemove,
  onError,
}: CombatParticipantRowProps) {
  return (
    <li className={isActive ? "active" : ""}>
      <div>
        <strong>{participant.name}</strong>
        <span>
          {participant.initiative} · {participant.side}
        </span>
      </div>
      <label>
        HP
        <input
          type="number"
          min={0}
          max={participant.hp_max}
          defaultValue={participant.hp_current}
          onBlur={(event) => {
            const text = event.target.value.trim();
            const next = Number(text);
            if (!text || !Number.isFinite(next)) {
              event.target.value = String(participant.hp_current);
              onError("HP must be a number");
              return;
            }
            void onUpdateHp(participant.id, next).then((success) => {
              if (!success) event.target.value = String(participant.hp_current);
            });
          }}
        />
        /{participant.hp_max}
      </label>
      <input
        className="combat-conditions"
        aria-label={`${participant.name} conditions`}
        defaultValue={participant.conditions.join(", ")}
        placeholder="Conditions"
        onBlur={(event) => {
          const original = participant.conditions.join(", ");
          const parsed = parseConditionsInput(event.target.value);
          void onUpdateConditions(participant.id, parsed).then((success) => {
            if (!success) event.target.value = original;
          });
        }}
      />
      <button
        type="button"
        className="combat-remove"
        onClick={() => onRemove(participant.id)}
        aria-label={`Remove ${participant.name}`}
      >
        ×
      </button>
    </li>
  );
}
