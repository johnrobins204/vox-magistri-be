import { useCallback, useEffect, useId, useState } from "react";
import { getCreatureNarrative } from "../../../shared/lib/api";
import type {
  CreatureNarrativeMessage,
  CreatureNarrativeResp,
} from "../../../types";
import type { CompendiumModuleClasses } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface CreatureNarrativePaneProps {
  creatureId: string;
  classes: CompendiumModuleClasses;
}

type NarrativeLoad =
  | { creatureId: string; status: "loading"; data: null; error: "" }
  | {
      creatureId: string;
      status: "success";
      data: CreatureNarrativeResp;
      error: "";
    }
  | { creatureId: string; status: "error"; data: null; error: string };

function formatEvidence(evidence: unknown): string {
  return JSON.stringify(evidence, null, 2);
}

export function CreatureNarrativePane({
  creatureId,
  classes,
}: CreatureNarrativePaneProps) {
  const [load, setLoad] = useState<NarrativeLoad>({
    creatureId,
    status: "loading",
    data: null,
    error: "",
  });
  const [reload, setReload] = useState(0);
  const promptId = useId();

  const retry = useCallback(() => setReload((current) => current + 1), []);

  useEffect(() => {
    let current = true;
    setLoad({ creatureId, status: "loading", data: null, error: "" });

    getCreatureNarrative(creatureId)
      .then((data) => {
        if (current) {
          setLoad({ creatureId, status: "success", data, error: "" });
        }
      })
      .catch((caught) => {
        if (!current) return;
        setLoad({
          creatureId,
          status: "error",
          data: null,
          error:
            caught instanceof Error
              ? caught.message
              : "Creature narrative unavailable",
        });
      });

    return () => {
      current = false;
    };
  }, [creatureId, reload]);

  if (load.status === "loading" || load.creatureId !== creatureId) {
    return (
      <section className={classes.narrativePane} aria-label="Creature narrative">
        <p className={classes.narrativeState} role="status">
          Loading narrative…
        </p>
      </section>
    );
  }

  if (load.status === "error") {
    return (
      <section className={classes.narrativePane} aria-label="Creature narrative">
        <p className={classes.narrativeState} role="alert">
          {load.error}{" "}
          <button type="button" className="button" onClick={retry}>
            Retry
          </button>
        </p>
      </section>
    );
  }

  const narrative = load.data;
  if (narrative.state !== "clean") {
    return (
      <section className={classes.narrativePane} aria-label="Creature narrative">
        <h3 className={classes.narrativeHeading}>
          {narrative.state === "needs_review"
            ? "Needs review"
            : "Narrative unavailable"}
        </h3>
        <p className={classes.narrativeProse}>{narrative.reason}</p>
        {narrative.debug_enabled ? (
          <>
            <h4 className={classes.narrativeHeading}>Evidence</h4>
            <pre className={classes.narrativeEvidence}>
              {formatEvidence(narrative.evidence)}
            </pre>
          </>
        ) : null}
      </section>
    );
  }

  return (
    <section className={classes.narrativePane} aria-label="Creature narrative">
      <h3 className={classes.narrativeHeading}>
        <strong>AI-generated narrative</strong>
      </h3>
      <CompendiumRichText
        text={narrative.narrative}
        className={classes.narrativeProse}
      />
      {narrative.debug_enabled ? (
        <>
          <dl className={classes.narrativeMeta} aria-label="Narrative provenance">
            <dt>Model</dt>
            <dd>{narrative.model}</dd>
            <dt>Template</dt>
            <dd>{narrative.template}</dd>
            {narrative.source ? (
              <>
                <dt>Source</dt>
                <dd>{narrative.source}</dd>
              </>
            ) : null}
            {narrative.publisher ? (
              <>
                <dt>Publisher</dt>
                <dd>{narrative.publisher}</dd>
              </>
            ) : null}
            <dt>Source file</dt>
            <dd>{narrative.source_file}</dd>
          </dl>
          <h4 className={classes.narrativeHeading}>Audit</h4>
          <dl className={classes.narrativeMeta} aria-label="Narrative audit">
            <dt>Forbidden hits</dt>
            <dd>{narrative.audit.forbidden_hits.join(", ") || "None"}</dd>
            <dt>Mechanics leaks</dt>
            <dd>{narrative.audit.mechanics_leaks.join(", ") || "None"}</dd>
            <dt>Second-person hits</dt>
            <dd>{narrative.audit.second_person_hits.join(", ") || "None"}</dd>
          </dl>
          <PromptDisclosure
            id={promptId}
            messages={narrative.messages}
            classes={classes}
          />
        </>
      ) : null}
    </section>
  );
}

function PromptDisclosure({
  id,
  messages,
  classes,
}: {
  id: string;
  messages: CreatureNarrativeMessage[];
  classes: CompendiumModuleClasses;
}) {
  const [expanded, setExpanded] = useState(false);

  return (
    <>
      <button
        type="button"
        className={`button ${classes.narrativePrompt}`}
        aria-expanded={expanded}
        aria-controls={id}
        onClick={() => setExpanded((current) => !current)}
      >
        Prompt
      </button>
      {expanded ? (
        <dl
          id={id}
          className={classes.narrativePromptMessages}
          aria-label="Stored prompt messages"
        >
          {messages.map((message, index) => (
            <div
              key={`${message.role}-${index}`}
              className={classes.narrativePromptMessage}
            >
              <dt>{message.role}</dt>
              <dd>{message.content}</dd>
            </div>
          ))}
        </dl>
      ) : null}
    </>
  );
}
