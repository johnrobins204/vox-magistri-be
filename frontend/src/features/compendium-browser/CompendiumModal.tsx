import { Modal } from "../../shared/ui/Modal";
import { Compendium } from "./Compendium";

export interface CompendiumModalProps {
  open: boolean;
  onClose: () => void;
}

export function CompendiumModal({ open, onClose }: CompendiumModalProps) {
  if (!open) return null;

  return (
    <Modal
      title="Compendium"
      size="xl"
      className="panel compendium-modal"
      onClose={onClose}
    >
      <Compendium />
    </Modal>
  );
}
