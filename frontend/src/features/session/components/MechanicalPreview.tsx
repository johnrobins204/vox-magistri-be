import type { TurnMechanicalPreview } from "../../../shared/lib/api";

export function MechanicalPreview({
  mechanics,
  onEditStep,
}: {
  mechanics: TurnMechanicalPreview;
  onEditStep: (index: number) => void;
}) {
  return (
    <section className="mechanical-preview" aria-label="Mechanical preview">
      <h3>Mechanical preview</h3>
      <p>Server-validated, non-authoritative preview.</p>

      <ol>
        {mechanics.steps.map((step) => (
          <li key={step.index}>
            <strong>
              Step {step.index}: {step.definition_id}
            </strong>
            <span>
              {" "}
              ({step.activation.kind}; cost: {step.resource_cost.kind}{" "}
              {step.resource_cost.amount})
            </span>
            {step.target_ids.length > 0 ? (
              <span> Targets: {step.target_ids.join(", ")}</span>
            ) : null}
            <button
              type="button"
              className="ghost"
              onClick={() => onEditStep(step.index)}
            >
              Edit step {step.index}
            </button>
          </li>
        ))}
      </ol>

      <h4>Remaining after proposed actions</h4>
      <ul>
        <li>Movement: {mechanics.remaining.walk_feet} feet</li>
        <li>Actions: {mechanics.remaining.action}</li>
        <li>Bonus actions: {mechanics.remaining.bonus}</li>
        <li>Reactions: {mechanics.remaining.reaction}</li>
      </ul>
    </section>
  );
}
