import type {
  TurnDraftPlanStep,
  TurnPlanAbility,
} from "../../shared/lib/api";
import type { Message } from "../../types";

export const VISIBLE_TURNS = 6;

export function toClock(value: string): string {
  const date = new Date(value);
  if (Number.isNaN(date.valueOf())) {
    return value;
  }
  return date.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}

export function rollMeta(
  message: Message,
): { expression: string; total: number } | null {
  const meta = message.meta as {
    tool?: string;
    expression?: string;
    total?: number;
  } | null;
  if (meta && meta.tool === "roll" && typeof meta.total === "number") {
    return { expression: meta.expression ?? "", total: meta.total };
  }
  return null;
}

export function hasTool(message: Message | undefined): boolean {
  return typeof message?.meta?.tool === "string";
}

export const STEP_KINDS: TurnDraftPlanStep["kind"][] = [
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

export const ABILITIES: TurnPlanAbility[] = [
  "strength",
  "dexterity",
  "constitution",
  "intelligence",
  "wisdom",
  "charisma",
];

export function replaceStepKind(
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

export function formatPlanStepLabel(step: TurnDraftPlanStep): string {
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
}

export function extractValidationErrors(validation: unknown): string[] {
  const record =
    validation && typeof validation === "object"
      ? (validation as { errors?: unknown[] })
      : null;
  return Array.isArray(record?.errors)
    ? record.errors.filter((entry): entry is string => typeof entry === "string")
    : [];
}

export function filterErrorsForStep(
  validationErrors: string[],
  index: number,
): string[] {
  const pattern = new RegExp(
    `(^|\s)(step\s*${index + 1}|${index + 1}(?:st|nd|rd|th)?\s*(?:step)?)(\b|:)`,
    "i",
  );
  return validationErrors.filter((error) => pattern.test(error));
}

export function extractPreviewData(preview: unknown, validation: unknown) {
  const previewRecord =
    preview && typeof preview === "object"
      ? (preview as {
          validation?: unknown;
          guidance?: unknown[];
          samples?: unknown[];
        })
      : null;
  const mergedValidation = previewRecord?.validation ?? validation;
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
  return { mergedValidation, guidance, sampleItems };
}
