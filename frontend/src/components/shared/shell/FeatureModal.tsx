import { Modal } from "../shared/ui/Modal";

export type FeatureKey = "campaign-builder" | "dice-log" | "settings";

export interface FeatureModalProps {
  feature: FeatureKey | null;
  onClose: () => void;
}

const FEATURES: Record<
  FeatureKey,
  { icon: string; title: string; body: string; roadmap: string }
> = {
  "campaign-builder": {
    icon: "📜",
    title: "Campaign Builder",
    body: "Weave quests, arcs, and consequences into a campaign spine. Track hooks, NPCs, and what the party has set in motion.",
    roadmap:
      "Quest guidance exists in the prompt pipeline (quest_guide.py); structured campaign state is part of REQ-0015.",
  },
  "dice-log": {
    icon: "⚄",
    title: "Dice Log",
    body: "Every roll this session, with full formula breakdowns. Roll cards already appear inline in the chronicle.",
    roadmap:
      "A filterable roll history view is planned once sessions gain richer metadata.",
  },
  settings: {
    icon: "⚙",
    title: "Settings",
    body: "Table preferences — DM voice and tone, narration verbosity, and connection details.",
    roadmap:
      "The backend already exposes prompt/voice settings (settings.json); a UI for them is a future increment.",
  },
};

export function FeatureModal({ feature, onClose }: FeatureModalProps) {
  if (!feature) return null;
  const content = FEATURES[feature];

  return (
    <Modal
      ariaLabel={content.title}
      size="sm"
      className="modal panel"
      title={
        <>
          <span className="modal-icon" aria-hidden="true">
            {content.icon}
          </span>
          <span>{content.title}</span>
        </>
      }
      onClose={onClose}
    >
      <p className="modal-body">{content.body}</p>
      <p className="modal-roadmap">{content.roadmap}</p>
    </Modal>
  );
}
