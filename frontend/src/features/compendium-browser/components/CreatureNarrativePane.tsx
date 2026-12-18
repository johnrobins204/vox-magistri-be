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

interface NarrativeSection {
  title: string | null;
  body: string;
}

const SECTION_HEADING_RE =
  /^(?:#{1,4}\s+|\*\*)?(Appearance\s*&\s*Behavior|In Combat|The Encounter|Roleplaying Tips|Tactics)(?:\*\*)?:?\s*$/i;

function parseNarrativeSections(raw: string): NarrativeSection[] {
  const lines = raw.replace(/\r\n/g, "\n").split("\n");
  const sections: NarrativeSection[] = [];
  let currentTitle: string | null = null;
  let buffer: string[] = [];

  const flush = () => {
    const body = buffer.join("\n").trim();
    if (body) {
      sections.push({ title: currentTitle, body });
    }
    buffer = [];
  };

  for (const line of lines) {
    const trimmed = line.trim();
    const match = trimmed.match(SECTION_HEADING_RE);
    if (match) {
      flush();
      currentTitle = match[1].trim();
      continue;
    }
    if (
      sections.length === 0 &&
      currentTitle === null &&
      buffer.length === 0 &&
      /^\*\*[^*]+\*\*$/.test(trimmed)
    ) {
      continue;
    }
    buffer.push(line);
  }
  flush();
  return sections;
}

function formatUnavailableReason(reason: string): string {
  switch (reason) {
    case "missing_narrative_source":
      return "No AI narrative has been generated for this source yet. Entries from Monstrous Menagerie (A5E) include generated narratives.";
    case "audit_hits":
      return "This narrative was flagged during automated review and is awaiting cleanup.";
    default:
      return reason.replaceAll("_", " ");
  }
}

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
  const [copied, setCopied] = useState(false);
  const promptId = useId();

  const retry = useCallback(() => setReload((current) => current + 1), []);

  const handleCopyHook = useCallback((text: string) => {
    navigator.clipboard?.writeText(text).then(() => {
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    });
  }, []);

  useEffect(() => {
    let current = true;
    setLoad({ creatureId, status: "loading", data: null, error: "" });
    setCopied(false);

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
        <p className={classes.narrativeState} role="status">{formatUnavailableReason(narrative.reason)}</p>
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

  const sections = parseNarrativeSections(narrative.narrative);
  const openingHook =
    sections.length > 0 && sections[0].title === null ? sections[0] : null;
  const bodySections = openingHook ? sections.slice(1) : sections;

  return (
    <section className={classes.narrativePane} aria-label="Creature narrative">
      <div className={classes.narrativeTopBar}>
        <span className={classes.narrativeBadge}>AI-generated narrative</span>
        {openingHook ? (
          <button
            type="button"
            className={`button ${classes.narrativeCopyBtn}`}
            onClick={() => handleCopyHook(openingHook.body)}
          >
            {copied ? "Copied" : "Copy read-aloud"}
          </button>
        ) : null}
      </div>

      {openingHook ? (
        <blockquote className={classes.narrativeReadAloud}>
          <CompendiumRichText
            text={openingHook.body}
            className={classes.narrativeReadAloudText}
          />
        </blockquote>
      ) : null}

      <div className={classes.narrativeSections}>
        {bodySections.map((section, idx) => (
          <section
            key={`${section.title ?? "section"}-${idx}`}
            className={classes.calloutBlock}
            aria-label={section.title ?? "Narrative section"}
          >
            {section.title ? (
              <h4 className={classes.sectionHeading}>{section.title}</h4>
            ) : null}
            <CompendiumRichText
              text={section.body}
              className={classes.narrativeProse}
            />
          </section>
        ))}
      </div>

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
