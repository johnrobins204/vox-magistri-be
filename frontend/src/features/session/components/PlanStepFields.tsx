import type {
  TurnDraftPlanStep,
  TurnPlanAbility,
} from "../../../shared/lib/api";
import { ABILITIES, STEP_KINDS } from "../sessionLogic";

export function PlanStepFields({
  step,
  index,
  disabled,
  onReplaceKind,
  onUpdateStep,
}: {
  step: TurnDraftPlanStep;
  index: number;
  disabled: boolean;
  onReplaceKind: (kind: TurnDraftPlanStep["kind"]) => void;
  onUpdateStep: (patch: Partial<TurnDraftPlanStep>) => void;
}) {
  return (
    <div className="plan-fields">
      <label>
        Replace kind
        <select
          aria-label={`Replace step ${index + 1} kind`}
          value={step.kind}
          disabled={disabled}
          onChange={(event) =>
            onReplaceKind(event.target.value as TurnDraftPlanStep["kind"])
          }
        >
          {STEP_KINDS.map((kind) => (
            <option key={kind} value={kind}>
              {kind}
            </option>
          ))}
        </select>
      </label>
      <label>
        Tool
        <input
          aria-label={`Step ${index + 1} tool`}
          value={step.tool ?? ""}
          disabled={disabled}
          onChange={(event) =>
            onUpdateStep({ tool: event.target.value || undefined })
          }
        />
      </label>
      <label>
        Args
        <input
          aria-label={`Step ${index + 1} args`}
          value={step.args ?? ""}
          disabled={disabled}
          onChange={(event) =>
            onUpdateStep({ args: event.target.value || undefined })
          }
        />
      </label>
      <label>
        Target
        <input
          aria-label={`Step ${index + 1} target`}
          value={step.target_id ?? ""}
          disabled={disabled}
          onChange={(event) =>
            onUpdateStep({ target_id: event.target.value || undefined })
          }
        />
      </label>
      <label>
        Targets
        <input
          aria-label={`Step ${index + 1} targets`}
          value={(step.target_ids ?? []).join(", ")}
          disabled={disabled}
          placeholder="id-1, id-2"
          onChange={(event) =>
            onUpdateStep({
              target_ids: event.target.value
                .split(",")
                .map((value) => value.trim())
                .filter(Boolean),
            })
          }
        />
      </label>
      {"distance_feet" in step ? (
        <label>
          Distance (feet)
          <input
            aria-label={`Step ${index + 1} distance in feet`}
            type="number"
            min={0}
            max={300}
            value={step.distance_feet ?? 0}
            disabled={disabled}
            onChange={(event) =>
              onUpdateStep({ distance_feet: Number(event.target.value) })
            }
          />
        </label>
      ) : null}
      {"action_id" in step ? (
        <label>
          Action id
          <input
            aria-label={`Step ${index + 1} action id`}
            value={step.action_id ?? ""}
            disabled={disabled}
            onChange={(event) =>
              onUpdateStep({ action_id: event.target.value })
            }
          />
        </label>
      ) : null}
      {"ability" in step ? (
        <label>
          Ability
          <select
            aria-label={`Step ${index + 1} ability`}
            value={step.ability}
            disabled={disabled}
            onChange={(event) =>
              onUpdateStep({
                ability: event.target.value as TurnPlanAbility,
              })
            }
          >
            {ABILITIES.map((ability) => (
              <option key={ability}>{ability}</option>
            ))}
          </select>
        </label>
      ) : null}
      {"skill" in step ? (
        <label>
          Skill
          <input
            aria-label={`Step ${index + 1} skill`}
            value={step.skill ?? ""}
            disabled={disabled}
            onChange={(event) =>
              onUpdateStep({ skill: event.target.value || undefined })
            }
          />
        </label>
      ) : null}
      {"dc" in step ? (
        <label>
          DC
          <input
            aria-label={`Step ${index + 1} DC`}
            type="number"
            min={1}
            max={30}
            value={step.dc ?? 10}
            disabled={disabled}
            onChange={(event) =>
              onUpdateStep({ dc: Number(event.target.value) })
            }
          />
        </label>
      ) : null}
      {"spell_id" in step ? (
        <label>
          Spell id
          <input
            aria-label={`Step ${index + 1} spell id`}
            value={step.spell_id ?? ""}
            disabled={disabled}
            onChange={(event) =>
              onUpdateStep({ spell_id: event.target.value })
            }
          />
        </label>
      ) : null}
      {"resource_id" in step ? (
        <label>
          Resource id
          <input
            aria-label={`Step ${index + 1} resource id`}
            value={step.resource_id ?? ""}
            disabled={disabled}
            onChange={(event) =>
              onUpdateStep({ resource_id: event.target.value })
            }
          />
        </label>
      ) : null}
    </div>
  );
}
