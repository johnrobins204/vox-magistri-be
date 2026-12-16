import { useCallback, useEffect, useRef, useState, type FormEvent } from "react";
import {
  CAMPAIGN_PROMPT_MAX,
  CAMPAIGN_SELECTION_MAX,
  summarizeCampaignCharacter,
} from "./campaignBrowserLogic";
import type { NewCampaignModalProps } from "./types";

export function useNewCampaignModal({
  open,
  character,
  entities,
  pendingSessionId,
  onClose,
  onGenerate,
  onStart,
}: NewCampaignModalProps) {
  const { summary: characterSummary, initialBrief } =
    summarizeCampaignCharacter(character);
  const [prompt, setPrompt] = useState(initialBrief);
  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [generating, setGenerating] = useState(false);
  const [starting, setStarting] = useState(false);
  const [status, setStatus] = useState("");
  const [error, setError] = useState("");
  const openRef = useRef(open);
  const generationRef = useRef(0);

  useEffect(() => {
    openRef.current = open;
  }, [open]);

  const closeModal = useCallback(() => {
    openRef.current = false;
    generationRef.current += 1;
    setGenerating(false);
    setStatus("");
    onClose();
  }, [onClose]);

  useEffect(() => {
    if (!open) return;
    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") closeModal();
    };
    document.addEventListener("keydown", handleKeyDown);
    return () => document.removeEventListener("keydown", handleKeyDown);
  }, [open, closeModal]);

  const canonEntities = entities.filter((entity) => entity.status === "canon");
  const locked = pendingSessionId !== null;

  const toggleEntity = useCallback(
    (id: string) => {
      if (locked) return;
      setSelectedIds((current) => {
        if (current.includes(id))
          return current.filter((selectedId) => selectedId !== id);
        if (current.length >= CAMPAIGN_SELECTION_MAX) return current;
        return [...current, id];
      });
    },
    [locked],
  );

  const handleGenerate = useCallback(async () => {
    if (generating || starting || locked) return;
    const brief = prompt;
    const requestIds = [...selectedIds];
    const request = ++generationRef.current;
    setError("");
    setStatus("Generating prompt…");
    setGenerating(true);
    try {
      const suggestion = await onGenerate(brief, requestIds);
      if (request === generationRef.current && openRef.current) {
        setPrompt(suggestion);
        setStatus("Prompt generated.");
      }
    } catch (err) {
      if (request === generationRef.current && openRef.current) {
        setError(
          err instanceof Error ? err.message : "Failed to generate prompt.",
        );
        setStatus("");
      }
    } finally {
      if (request === generationRef.current && openRef.current)
        setGenerating(false);
    }
  }, [generating, starting, locked, prompt, selectedIds, onGenerate]);

  const handleStart = useCallback(
    async (event: FormEvent) => {
      event.preventDefault();
      if (starting || generating || !prompt.trim()) {
        if (!prompt.trim()) setError("A campaign prompt is required.");
        return;
      }
      if (prompt.length > CAMPAIGN_PROMPT_MAX) {
        setError(
          `Campaign prompt must be ${CAMPAIGN_PROMPT_MAX.toLocaleString()} characters or fewer.`,
        );
        return;
      }
      setError("");
      setStatus(pendingSessionId ? "Retrying opening…" : "Starting campaign…");
      setStarting(true);
      try {
        await onStart({
          prompt,
          selected_entity_ids: [...selectedIds],
        });
        setStatus(pendingSessionId ? "Opening retained." : "Campaign ready.");
      } catch (err) {
        setError(
          err instanceof Error ? err.message : "Failed to start campaign.",
        );
        setStatus("");
      } finally {
        setStarting(false);
      }
    },
    [starting, generating, prompt, pendingSessionId, onStart, selectedIds],
  );

  return {
    characterSummary,
    prompt,
    setPrompt,
    selectedIds,
    generating,
    starting,
    status,
    error,
    setError,
    canonEntities,
    locked,
    closeModal,
    toggleEntity,
    handleGenerate,
    handleStart,
  };
}
