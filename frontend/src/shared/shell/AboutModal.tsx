import React, { useEffect, useState } from "react";
import "../../styles/modules/AboutModal.module.css";
import { getAboutMetadata } from "../lib/api";
import type { AboutMetadata } from "../../types";

export interface AboutModalProps {
  open: boolean;
  onClose: () => void;
}

export const AboutModal: React.FC<AboutModalProps> = ({ open, onClose }) => {
  const [metadata, setMetadata] = useState<AboutMetadata | null>(null);
  const [loading, setLoading] = useState(false);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    if (!open) return;

    let active = true;
    setMetadata(null);
    setLoading(true);
    setFailed(false);

    getAboutMetadata()
      .then((value) => {
        if (!active) return;
        if (
          !value ||
          typeof value.application_name !== "string" ||
          typeof value.application_version !== "string" ||
          typeof value.ollama_active_model !== "string" ||
          value.ollama_active_model.trim() === "" ||
          typeof value.ollama_verifier_model !== "string" ||
          value.ollama_verifier_model.trim() === "" ||
          "ollama_model" in value ||
          ![value.python_version, value.fastapi_version, value.pydantic_version,
            value.react_version, value.vite_version].every(
              (item) => item === undefined || item === null || typeof item === "string",
            )
        ) {
          setFailed(true);
          setMetadata(null);
          return;
        }
        setMetadata(value);
        setFailed(false);
      })
      .catch(() => {
        if (!active) return;
        setFailed(true);
        setMetadata(null);
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, [open]);

  if (!open) return null;

  const valueOrUnavailable = (value: string | null | undefined) =>
    value == null || value === "" ? "Unavailable" : value;

  const metadataStatus = loading
    ? "Loading metadata…"
    : failed
      ? "Metadata unavailable"
      : null;

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      aria-labelledby="about-title"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="modal panel about-modal">
        <div className="modal-header">
          <button
            type="button"
            className="ghost"
            onClick={onClose}
            aria-label="Close About Dialog"
          >
            ✕
          </button>
        </div>

        <div className="modal-scroll scroll-area about-body">
          <div className="about-hero">
            <div className="about-logo-wrapper">
              <img
                src="/src/assets/seal.png"
                alt="Vox Magistri Seal"
                className="about-logo"
              />
            </div>

            <div className="about-hero-text">
              <h1 className="about-heading">Vox Magistri</h1>

              <p className="about-tagline">
                The arbiter of fate and foolish decisions.
              </p>

              <p className="about-lore">
                An ancient office entrusted with the governance of imagined
                worlds.
              </p>
            </div>
          </div>

          <div className="about-divider" />

          <p>
            Vox Magistri is a locally inferred Dungeon Master designed to
            remember your world, adjudicate your choices, and help weave the
            tale that emerges.
          </p>

          <div className="about-divider" />

          {metadataStatus && (
            <p className="about-version">{metadataStatus}</p>
          )}

          {metadata && (
            <dl className="about-footer">
              <div className="about-author">
                <dt>Application</dt>
                <dd>{valueOrUnavailable(metadata.application_name)}</dd>
              </div>
              <div className="about-version">
                <dt>Application version</dt>
                <dd>{valueOrUnavailable(metadata.application_version)}</dd>
              </div>
              <div>
                <dt>Active model</dt>
                <dd>{valueOrUnavailable(metadata.ollama_active_model)}</dd>
              </div>
              <div>
                <dt>Verifier model</dt>
                <dd>{valueOrUnavailable(metadata.ollama_verifier_model)}</dd>
              </div>
              <div>
                <dt>Python</dt>
                <dd>{valueOrUnavailable(metadata.python_version)}</dd>
              </div>
              <div>
                <dt>FastAPI</dt>
                <dd>{valueOrUnavailable(metadata.fastapi_version)}</dd>
              </div>
              <div>
                <dt>Pydantic</dt>
                <dd>{valueOrUnavailable(metadata.pydantic_version)}</dd>
              </div>
              <div>
                <dt>React</dt>
                <dd>{valueOrUnavailable(metadata.react_version)}</dd>
              </div>
              <div>
                <dt>Vite</dt>
                <dd>{valueOrUnavailable(metadata.vite_version)}</dd>
              </div>
            </dl>
          )}

          {failed && (
            <dl className="about-footer" aria-label="Unavailable metadata">
              <div className="about-version">
                <dt>Application version</dt>
                <dd>Unavailable</dd>
              </div>
              <div><dt>Active model</dt><dd>Unavailable</dd></div>
              <div><dt>Verifier model</dt><dd>Unavailable</dd></div>
              <div><dt>Python</dt><dd>Unavailable</dd></div>
              <div><dt>FastAPI</dt><dd>Unavailable</dd></div>
              <div><dt>Pydantic</dt><dd>Unavailable</dd></div>
              <div><dt>React</dt><dd>Unavailable</dd></div>
              <div><dt>Vite</dt><dd>Unavailable</dd></div>
            </dl>
          )}

          <div className="about-footer">
            <div className="about-author">Created by John Robins</div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default AboutModal;
