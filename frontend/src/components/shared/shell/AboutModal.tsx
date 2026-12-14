import type { AboutMetadata } from "../../types";
import "../../styles/modules/AboutModal.module.css";
import { Modal } from "../shared/ui/Modal";

export interface AboutModalProps {
  metadata?: AboutMetadata | null;
  onClose: () => void;
  open?: boolean;
}

export function AboutModal({ metadata, onClose }: AboutModalProps) {
  return (
    <Modal title="About" size="sm" className="about-modal" onClose={onClose}>
      {metadata ? (
        <dl className="about-modal__grid">
          <dt>Application</dt>
          <dd>
            {metadata.application_name} v{metadata.application_version}
          </dd>
          <dt>Model</dt>
          <dd>{metadata.ollama_model}</dd>
          {metadata.python_version && (
            <>
              <dt>Python</dt>
              <dd>{metadata.python_version}</dd>
            </>
          )}
          {metadata.fastapi_version && (
            <>
              <dt>FastAPI</dt>
              <dd>{metadata.fastapi_version}</dd>
            </>
          )}
          {metadata.react_version && (
            <>
              <dt>React</dt>
              <dd>{metadata.react_version}</dd>
            </>
          )}
        </dl>
      ) : (
        <p>Loading application metadata…</p>
      )}
    </Modal>
  );
}

export default AboutModal;
