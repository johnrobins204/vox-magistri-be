import { CombatActiveOrder } from "./components/CombatActiveOrder";
import { CombatSetupForm } from "./components/CombatSetupForm";
import type { CombatTrackerProps } from "./types";
import { useCombat } from "./useCombat";

export function CombatTracker(props: CombatTrackerProps) {
  const combat = useCombat(props);

  if (!props.sessionId) return null;

  return (
    <section className="panel combat-tracker" aria-label="Combat tracker">
      <div className="combat-heading">
        <h2>Combat</h2>
        {combat.encounter ? (
          <span className="combat-round">Round {combat.encounter.round}</span>
        ) : null}
      </div>

      {combat.loadState === "pending" ? (
        <div className="combat-load-pending" role="status">
          Loading combat...
        </div>
      ) : combat.loadState === "error" ? (
        <div className="combat-load-error" role="alert">
          <span>{combat.loadError}</span>
          <button type="button" className="ghost" onClick={combat.retryLoad}>
            Retry
          </button>
        </div>
      ) : !combat.encounter ? (
        <CombatSetupForm
          setup={combat.setup}
          name={combat.name}
          side={combat.side}
          initiative={combat.initiative}
          hp={combat.hp}
          busy={combat.busy}
          hasCharacter={props.hasCharacter}
          onNameChange={combat.setName}
          onSideChange={combat.setSide}
          onInitiativeChange={combat.setInitiative}
          onHpChange={combat.setHp}
          onAddParticipant={combat.addSetupParticipant}
          onRemoveSetupIndex={combat.removeSetupIndex}
          onAddPlayer={combat.addPlayer}
          onBegin={combat.begin}
        />
      ) : (
        <CombatActiveOrder
          encounter={combat.encounter}
          busy={combat.busy}
          onUpdateHp={combat.updateHp}
          onUpdateConditions={combat.updateConditions}
          onRemoveParticipant={combat.removeParticipant}
          onAdvanceTurn={combat.advanceTurn}
          onEndCombat={() => void combat.handleEndCombat()}
          onError={props.onError}
        />
      )}
    </section>
  );
}
