import type { TurnDraftPlan, TurnDraftPlanStep } from "../../../shared/lib/api";
import {
  extractValidationErrors,
  filterErrorsForStep,
  formatPlanStepLabel,
  replaceStepKind,
} from "../sessionLogic";
import { PlanStepFields } from "./PlanStepFields";

export function PlanEditor({
  plan,
  onChange,
  disabled,
  validation,
}: {
  plan: TurnDraftPlan;
  onChange: (plan: TurnDraftPlan) => void;
  disabled: boolean;
  validation?: unknown;
}) {
  const ruleset = plan.ruleset ?? "5.5e";
  const steps = plan.steps ?? [];
  const changeSteps = (next: TurnDraftPlanStep[]) =>
    onChange({ ...plan, ruleset, steps: next });
  const updateStep = (index: number, patch: Partial<TurnDraftPlanStep>) => {
    changeSteps(
      steps.map((step, i) => (i === index ? { ...step, ...patch } : step)),
    );
  };
  const replace = (index: number, kind: TurnDraftPlanStep["kind"]) => {
    changeSteps(
      steps.map((step, i) =>
        i === index ? replaceStepKind(step, kind, ruleset) : step,
      ),
    );
  };
  const move = (index: number, delta: number) => {
    const destination = index + delta;
    if (destination < 0 || destination >= steps.length) return;
    const next = [...steps];
    const [step] = next.splice(index, 1);
    next.splice(destination, 0, step);
    changeSteps(next);
  };
  const validationErrors = extractValidationErrors(validation);

  return (
    <details className="plan-editor" open>
      <summary>
        Ordered plan ({steps.length} {steps.length === 1 ? "step" : "steps"})
      </summary>
      <div className="plan-editor-body">
        {validationErrors.map((error) => (
          <p
            className="composer-error"
            role="alert"
            key={`validation-${error}`}
          >
            {error}
          </p>
        ))}
        <p className="plan-editor-help">
          Add mechanical steps for movement, attacks, spells, and other actions.
          These steps are validated by the server. Use Move up and Move down to
          reorder.
        </p>
        <ol className="plan-steps">
          {steps.map((step, index) => (
            <li
              key={`${step.kind}-${index}`}
              id={`turn-plan-step-${index + 1}`}
              className="plan-step"
            >
              <div className="plan-step-heading">
                <strong>Step {index + 1}</strong>
                <span>{formatPlanStepLabel(step)}</span>
                <button
                  type="button"
                  className="ghost"
                  aria-label={`Move step ${index + 1} up`}
                  disabled={disabled || index === 0}
                  onClick={() => move(index, -1)}
                >
                  ↑ Move up
                </button>
                <button
                  type="button"
                  className="ghost"
                  aria-label={`Move step ${index + 1} down`}
                  disabled={disabled || index === steps.length - 1}
                  onClick={() => move(index, 1)}
                >
                  ↓ Move down
                </button>
                <button
                  type="button"
                  className="ghost"
                  aria-label={`Remove step ${index + 1}`}
                  disabled={disabled}
                  onClick={() =>
                    changeSteps(steps.filter((_, i) => i !== index))
                  }
                >
                  Remove
                </button>
              </div>
              {filterErrorsForStep(validationErrors, index).map((error) => (
                <p className="composer-error" role="alert" key={error}>
                  {error}
                </p>
              ))}
              <PlanStepFields
                step={step}
                index={index}
                disabled={disabled}
                onReplaceKind={(kind) => replace(index, kind)}
                onUpdateStep={(patch) => updateStep(index, patch)}
              />
            </li>
          ))}
        </ol>
        <button
          type="button"
          className="button"
          disabled={disabled || steps.length >= 20}
          onClick={() =>
            changeSteps([
              ...steps,
              replaceStepKind(
                { kind: "action", action_id: "attack" },
                "action",
                ruleset,
              ),
            ])
          }
        >
          Add step
        </button>
      </div>
    </details>
  );
}
