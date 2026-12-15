import { useEffect, useRef, useState } from "react";
import {
  advanceEncounter,
  endEncounter,
  getEncounter,
  removeEncounterParticipant,
  startEncounter,
  updateEncounterParticipant,
} from "../../shared/lib/api";
import type { Character } from "../../shared/lib/character";
import type {
  CombatSide,
  Encounter,
  EncounterParticipantCreate,
} from "../../types";

interface CombatTrackerProps {
  sessionId: string;
  character: Character;
  hasCharacter: boolean;
  onError: (message: string) => void;
  onCharacterUpdate: (hpCurrent: number, conditions: string[]) => void;
  onActiveChange?: (active: boolean) => void;
}

const sideOptions: CombatSide[] = ["hostile", "ally", "player"];

export function CombatTracker({
  sessionId,
  character,
  hasCharacter,
  onError,
  onCharacterUpdate,
  onActiveChange,
}: CombatTrackerProps) {
  const [encounter, setEncounter] = useState<Encounter | null>(null);
  const [setup, setSetup] = useState<EncounterParticipantCreate[]>([]);
  const [name, setName] = useState("");
  const [side, setSide] = useState<CombatSide>("hostile");
  const [initiative, setInitiative] = useState(10);
  const [hp, setHp] = useState(10);
  const [busy, setBusy] = useState(false);
  const [loadState, setLoadState] = useState<"pending" | "ready" | "error">(
    "pending",
  );
  const [loadError, setLoadError] = useState("");
  const [loadVersion, setLoadVersion] = useState(0);
  const onActiveChangeRef = useRef(onActiveChange);
  onActiveChangeRef.current = onActiveChange;

  useEffect(() => {
    void loadVersion;
    if (!sessionId) {
      onActiveChangeRef.current?.(false);
      return;
    }
    let mounted = true;
    setLoadState("pending");
    setLoadError("");
    setEncounter(null);
    setSetup([]);
    onActiveChangeRef.current?.(false);
    void getEncounter(sessionId)
      .then((value) => {
        if (mounted) {
          setEncounter(value);
          setLoadState("ready");
        }
      })
      .catch((error) => {
        if (mounted) {
          setEncounter(null);
          onActiveChangeRef.current?.(false);
          setLoadError(
            error instanceof Error ? error.message : "Failed to load encounter",
          );
          setLoadState("error");
        }
      });
    return () => {
      mounted = false;
    };
  }, [sessionId, loadVersion]);

  useEffect(() => {
    if (onActiveChange) onActiveChange(encounter !== null);
  }, [encounter, onActiveChange]);

  const run = async (
    action: () => Promise<Encounter | null>,
  ): Promise<boolean> => {
    setBusy(true);
    try {
      const next = await action();
      setEncounter(next);
      const linked = next?.participants.find(
        (participant) => participant.character_link,
      );
      if (linked) onCharacterUpdate(linked.hp_current, linked.conditions);
      return true;
    } catch (error) {
      onError(error instanceof Error ? error.message : "Combat action failed");
      return false;
    } finally {
      setBusy(false);
    }
  };

  const addSetupParticipant = () => {
    const trimmed = name.trim();
    if (!trimmed) return;
    setSetup((current) => [
      ...current,
      {
        name: trimmed,
        side,
        initiative,
        hp_current: hp,
        hp_max: hp,
        conditions: [],
        character_link: false,
      },
    ]);
    setName("");
  };

  const addPlayer = () => {
    if (!hasCharacter) return;
    setSetup((current) => {
      const withoutExisting = current.filter(
        (participant) => !participant.character_link,
      );
      return [
        {
          name: character.identity.name,
          side: "player",
          initiative: 10,
          hp_current: character.hit_points.current,
          hp_max: character.hit_points.maximum,
          conditions: character.conditions,
          character_link: true,
        },
        ...withoutExisting,
      ];
    });
  };

  const begin = () => {
    const participants = [...setup];
    if (
      hasCharacter &&
      !participants.some((participant) => participant.character_link)
    ) {
      participants.unshift({
        name: character.identity.name,
        side: "player",
        initiative: 10,
        hp_current: character.hit_points.current,
        hp_max: character.hit_points.maximum,
        conditions: character.conditions,
        character_link: true,
      });
    }
    if (participants.length === 0) return;
    void run(() => startEncounter(sessionId, participants)).then((success) => {
      if (success) setSetup([]);
    });
  };

  if (!sessionId) return null;

  return (
    <section className="panel combat-tracker" aria-label="Combat tracker">
      <div className="combat-heading">
        <h2>Combat</h2>
        {encounter ? (
          <span className="combat-round">Round {encounter.round}</span>
        ) : null}
      </div>

      {loadState === "pending" ? (
        <div className="combat-load-pending" role="status">
          Loading combat...
        </div>
      ) : loadState === "error" ? (
        <div className="combat-load-error" role="alert">
          <span>{loadError}</span>
          <button
            type="button"
            className="ghost"
            onClick={() => setLoadVersion((value) => value + 1)}
          >
            Retry
          </button>
        </div>
      ) : !encounter ? (
        <div className="combat-setup">
          <div className="combat-setup-row">
            <input
              aria-label="Participant name"
              placeholder="Participant"
              value={name}
              onChange={(event) => setName(event.target.value)}
            />
            <select
              aria-label="Participant side"
              value={side}
              onChange={(event) => setSide(event.target.value as CombatSide)}
            >
              {sideOptions.map((value) => (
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
                onChange={(event) => setInitiative(Number(event.target.value))}
              />
            </label>
            <label>
              HP
              <input
                type="number"
                value={hp}
                onChange={(event) => setHp(Number(event.target.value))}
              />
            </label>
            <button
              type="button"
              className="ghost"
              onClick={addSetupParticipant}
            >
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
                  onClick={() =>
                    setSetup((current) =>
                      current.filter((_, row) => row !== index),
                    )
                  }
                >
                  ×
                </button>
              </div>
            ))}
          </div>
          <button
            type="button"
            className="ghost"
            onClick={addPlayer}
            disabled={!hasCharacter}
          >
            Add active hero
          </button>
          <button
            type="button"
            onClick={begin}
            disabled={busy || (!setup.length && !hasCharacter)}
          >
            Start encounter
          </button>
        </div>
      ) : (
        <div className="combat-active">
          <ol className="combat-order">
            {encounter.participants.map((participant) => (
              <li
                key={participant.id}
                className={
                  participant.id === encounter.active_participant_id
                    ? "active"
                    : ""
                }
              >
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
                      void run(() =>
                        updateEncounterParticipant(sessionId, participant.id, {
                          hp_current: next,
                        }),
                      ).then((success) => {
                        if (!success)
                          event.target.value = String(participant.hp_current);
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
                    void run(() =>
                      updateEncounterParticipant(sessionId, participant.id, {
                        conditions: event.target.value
                          .split(",")
                          .map((value) => value.trim())
                          .filter(Boolean),
                      }),
                    ).then((success) => {
                      if (!success) event.target.value = original;
                    });
                  }}
                />
                <button
                  type="button"
                  className="combat-remove"
                  onClick={() =>
                    void run(() =>
                      removeEncounterParticipant(sessionId, participant.id),
                    )
                  }
                  aria-label={`Remove ${participant.name}`}
                >
                  ×
                </button>
              </li>
            ))}
          </ol>
          <div className="combat-actions">
            <button
              type="button"
              onClick={() => void run(() => advanceEncounter(sessionId))}
              disabled={busy}
            >
              Next turn
            </button>
            <button
              type="button"
              className="ghost"
              onClick={async () => {
                setBusy(true);
                try {
                  await endEncounter(sessionId);
                  setEncounter(null);
                  if (onActiveChange) onActiveChange(false);
                } catch (error) {
                  onError(
                    error instanceof Error
                      ? error.message
                      : "Failed to end combat",
                  );
                } finally {
                  setBusy(false);
                }
              }}
              disabled={busy}
            >
              End
            </button>
          </div>
        </div>
      )}
    </section>
  );
}
