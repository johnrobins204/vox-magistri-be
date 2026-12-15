import { useEffect, useRef, useState } from "react";
import type { FormEvent, KeyboardEvent } from "react";
import {
  getTools,
  type TurnDraftPlan,
  type TurnDraftPlanStep,
  type TurnPlanAbility,
} from "../../shared/lib/api";
import { applyToolSelection, filterTools, slashQuery } from "../../shared/lib/slash";
import type { ToolInfo } from "../../types";
import { SlashPicker } from "./SlashPicker";

export interface ComposerProps {
  mode: "chat" | "turn";
  draft: string;
  onDraftChange: (value: string) => void;
  onSubmit?: () => void;
  onPreview?: () => void;
  onCommit?: () => void;
  onCancel?: () => void;
  onRestart?: () => void;
  onStart?: () => void;
  canSend?: boolean;
  inFlight?: boolean;
  commitLocked?: boolean;
  errorText?: string;
  preview?: unknown;
  plan?: TurnDraftPlan;
  onPlanChange?: (plan: TurnDraftPlan) => void;
  draftSaving?: boolean;
  saveError?: boolean;
  onRetrySave?: () => void;
  validation?: unknown;
}

const STEP_KINDS: TurnDraftPlanStep["kind"][] = [
  "action",
  "bonus",
  "reaction",
  "move",
  "check",
  "save",
  "cast",
  "resource",
  "end-turn",
];

const ABILITIES: TurnPlanAbility[] = [
  "strength",
  "dexterity",
  "constitution",
  "intelligence",
  "wisdom",
  "charisma",
];

function replaceStepKind(
  step: TurnDraftPlanStep,
  kind: TurnDraftPlanStep["kind"],
  ruleset: "5.5e",
): TurnDraftPlanStep {
  const common = {
    ruleset,
    ...(step.tool ? { tool: step.tool } : {}),
    ...(step.args ? { args: step.args } : {}),
    ...(step.target_id ? { target_id: step.target_id } : {}),
    ...(step.target_ids?.length ? { target_ids: step.target_ids } : {}),
  };
  switch (kind) {
    case "move":
      return { ...common, kind, distance_feet: 0 };
    case "action":
    case "bonus":
    case "reaction":
      return { ...common, kind, action_id: "attack" };
    case "check":
      return { ...common, kind, ability: "strength", dc: 10 };
    case "save":
      return { ...common, kind, ability: "dexterity", dc: 10 };
    case "cast":
      return {
        ...common,
        kind,
        spell_id: "magic-missile",
        target_ids: step.target_ids ?? [],
      };
    case "resource":
      return { ...common, kind, resource_id: "action-surge" };
    case "end-turn":
      return { ...common, kind };
  }
}

function PlanEditor({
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
  const stepLabel = (step: TurnDraftPlanStep) => {
    switch (step.kind) {
      case "action":
        return `Action — ${step.action_id || "unspecified"}`;
      case "bonus":
        return `Bonus action — ${step.action_id || "unspecified"}`;
      case "reaction":
        return `Reaction — ${step.action_id || "unspecified"}`;
      case "move":
        return `Movement — ${step.distance_feet ?? 0} feet`;
      case "check":
        return `Check — ${step.ability || "ability"} (DC ${step.dc ?? 10})`;
      case "save":
        return `Saving throw — ${step.ability || "ability"} (DC ${step.dc ?? 10})`;
      case "cast":
        return `Cast — ${step.spell_id || "spell"}`;
      case "resource":
        return `Resource — ${step.resource_id || "unspecified"}`;
      case "end-turn":
        return "End turn";
    }
  };
  const validationRecord =
    validation && typeof validation === "object"
      ? (validation as {
          valid?: boolean;
          errors?: unknown[];
          guidance?: unknown[];
        })
      : null;
  const validationErrors = Array.isArray(validationRecord?.errors)
    ? validationRecord.errors.filter(
        (entry): entry is string => typeof entry === "string",
      )
    : [];
  const errorsForStep = (index: number) =>
    validationErrors.filter((error) =>
      new RegExp(
        `(^|\\s)(step\\s*${index + 1}|${index + 1}(?:st|nd|rd|th)?\\s*(?:step)?)(\\b|:)`,
        "i",
      ).test(error),
    );

  return (
    <details className="plan-editor">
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
          Optional structured steps are saved with the prompt. Use Move up and
          Move down to reorder.
        </p>
        <ol className="plan-steps">
          {steps.map((step, index) => (
            <li key={`${step.kind}-${index}`} className="plan-step">
              <div className="plan-step-heading">
                <strong>Step {index + 1}</strong>
                <span>{stepLabel(step)}</span>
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
              {errorsForStep(index).map((error) => (
                <p className="composer-error" role="alert" key={error}>
                  {error}
                </p>
              ))}
              <div className="plan-fields">
                <label>
                  Replace kind
                  <select
                    aria-label={`Replace step ${index + 1} kind`}
                    value={step.kind}
                    disabled={disabled}
                    onChange={(event) =>
                      replace(
                        index,
                        event.target.value as TurnDraftPlanStep["kind"],
                      )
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
                      updateStep(index, {
                        tool: event.target.value || undefined,
                      })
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
                      updateStep(index, {
                        args: event.target.value || undefined,
                      })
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
                      updateStep(index, {
                        target_id: event.target.value || undefined,
                      })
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
                      updateStep(index, {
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
                        updateStep(index, {
                          distance_feet: Number(event.target.value),
                        })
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
                        updateStep(index, { action_id: event.target.value })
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
                        updateStep(index, {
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
                        updateStep(index, {
                          skill: event.target.value || undefined,
                        })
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
                        updateStep(index, { dc: Number(event.target.value) })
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
                        updateStep(index, { spell_id: event.target.value })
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
                        updateStep(index, { resource_id: event.target.value })
                      }
                    />
                  </label>
                ) : null}
              </div>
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

export function Composer({
  mode,
  draft,
  onDraftChange,
  onSubmit,
  onPreview,
  onCommit,
  onCancel,
  onRestart,
  onStart,
  canSend = true,
  inFlight = false,
  commitLocked = false,
  errorText,
  preview,
  plan = { steps: [] },
  onPlanChange = () => {},
  draftSaving = false,
  saveError = false,
  onRetrySave,
  validation,
}: ComposerProps) {
  const [tools, setTools] = useState<ToolInfo[] | null>(null);
  const [activeIndex, setActiveIndex] = useState(0);
  const [dismissedFor, setDismissedFor] = useState<string | null>(null);
  const toolsRequested = useRef(false);
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const caretDraft = useRef<string | null>(null);

  const query = slashQuery(draft);
  const matches = tools && query !== null ? filterTools(tools, query) : [];
  const open =
    mode === "chat" &&
    query !== null &&
    matches.length > 0 &&
    dismissedFor !== draft;

  useEffect(() => {
    if (mode !== "chat") return;
    if (query === null || tools !== null || toolsRequested.current) return;
    toolsRequested.current = true;
    getTools()
      .then(setTools)
      .catch(() => {})
      .finally(() => {
        toolsRequested.current = false;
      });
  }, [mode, query, tools]);

  useEffect(() => {
    void query;
    setActiveIndex(0);
  }, [query]);
  useEffect(() => {
    if (dismissedFor !== null && draft !== dismissedFor) setDismissedFor(null);
  }, [draft, dismissedFor]);

  useEffect(() => {
    if (caretDraft.current !== draft) return;
    const textarea = textareaRef.current;
    if (!textarea) return;
    textarea.focus();
    textarea.setSelectionRange(draft.length, draft.length);
    caretDraft.current = null;
  }, [draft]);

  const select = (tool: ToolInfo) => {
    const nextDraft = applyToolSelection(tool, draft);
    caretDraft.current = nextDraft;
    onDraftChange(nextDraft);
  };

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (mode !== "chat") return;
    onSubmit?.();
  };

  const handleKeyDown = (event: KeyboardEvent<HTMLTextAreaElement>) => {
    if (mode !== "chat") return;
    if (open) {
      if (event.key === "ArrowDown") {
        event.preventDefault();
        setActiveIndex((i) => (i + 1) % matches.length);
        return;
      }
      if (event.key === "ArrowUp") {
        event.preventDefault();
        setActiveIndex((i) => (i - 1 + matches.length) % matches.length);
        return;
      }
      if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        select(matches[activeIndex]);
        return;
      }
      if (event.key === " ") {
        event.preventDefault();
        const activeMatch = matches[activeIndex];
        if (activeMatch) select(activeMatch);
        return;
      }
      if (event.key === "Escape") {
        event.preventDefault();
        setDismissedFor(draft);
        return;
      }
    }
  };

  const previewRecord =
    preview && typeof preview === "object"
      ? (preview as {
          validation?: unknown;
          guidance?: unknown[];
          samples?: unknown[];
        })
      : null;
  const previewValidation = previewRecord?.validation;
  const mergedValidation = previewValidation ?? validation;
  const previewGuidance = Array.isArray(previewRecord?.guidance)
    ? previewRecord.guidance.filter(
        (entry): entry is string => typeof entry === "string",
      )
    : [];
  const validationGuidance =
    mergedValidation && typeof mergedValidation === "object"
      ? (mergedValidation as { guidance?: unknown }).guidance
      : undefined;
  const guidance =
    previewGuidance.length > 0
      ? previewGuidance
      : Array.isArray(validationGuidance)
        ? validationGuidance.filter(
            (entry): entry is string => typeof entry === "string",
          )
        : [];
  const sampleItems =
    previewRecord?.samples ??
    (previewRecord ? undefined : Array.isArray(preview) ? preview : undefined);

  return (
    <form className="composer panel" onSubmit={handleSubmit}>
      <label htmlFor="prompt">What do you do?</label>
      {mode === "chat" && open && (
        <SlashPicker
          tools={matches}
          activeIndex={activeIndex}
          onSelect={select}
          onHover={setActiveIndex}
        />
      )}
      <textarea
        ref={textareaRef}
        id="prompt"
        aria-label="Prompt"
        value={draft}
        onChange={(event) => onDraftChange(event.target.value)}
        onKeyDown={handleKeyDown}
        maxLength={4096}
        placeholder="Describe what you do…"
        aria-controls={open ? "slash-picker" : undefined}
        aria-expanded={open}
        disabled={commitLocked}
      />
      {mode === "turn" ? (
        <PlanEditor
          plan={plan}
          onChange={onPlanChange}
          disabled={commitLocked}
          validation={mergedValidation}
        />
      ) : null}
      <div className="composer-row">
        <span>{draft.length}/4096</span>
        {mode === "chat" ? (
          <>
            {onSubmit ? (
              <button
                type="submit"
                className="button"
                disabled={!canSend || inFlight}
              >
                Send
              </button>
            ) : null}
            {onStart ? (
              <button
                type="button"
                className="button"
                onClick={onStart}
                disabled={inFlight}
              >
                Start turn
              </button>
            ) : null}
          </>
        ) : (
          <>
            {draftSaving ? <span role="status">Saving draft…</span> : null}
            {saveError && onRetrySave ? (
              <button
                type="button"
                className="ghost"
                onClick={onRetrySave}
                disabled={draftSaving || inFlight}
              >
                Retry save
              </button>
            ) : null}
            {onPreview ? (
              <button
                type="button"
                className="button"
                onClick={onPreview}
                disabled={!canSend || inFlight}
              >
                Preview
              </button>
            ) : null}
            {onCommit ? (
              <button
                type="button"
                className="button"
                onClick={onCommit}
                disabled={!canSend || inFlight || commitLocked}
              >
                Commit
              </button>
            ) : null}
            {onCancel ? (
              <button
                type="button"
                className="button"
                onClick={onCancel}
                disabled={inFlight || commitLocked}
              >
                Cancel
              </button>
            ) : null}
            {onRestart ? (
              <button
                type="button"
                className="button"
                onClick={onRestart}
                disabled={inFlight}
              >
                Restart
              </button>
            ) : null}
          </>
        )}
      </div>
      {mode === "turn" && preview !== undefined ? (
        <details className="turn-preview">
          <summary>Disposable preview samples</summary>
          {guidance.length > 0 ? (
            <div className="turn-preview-guidance">
              {guidance.map((entry) => (
                <p key={entry}>{entry}</p>
              ))}
            </div>
          ) : null}
          {Array.isArray(sampleItems) && sampleItems.length > 0 ? (
            <pre>{JSON.stringify(sampleItems, null, 2)}</pre>
          ) : null}
        </details>
      ) : null}
      {errorText ? (
        <p className="composer-error" role="alert">
          {errorText}
        </p>
      ) : null}
    </form>
  );
}
