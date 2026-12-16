import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { getCampaignNotes } from "../../shared/lib/api";
import type { CampaignNote, WorldEntity } from "../../types";
import {
  buildCampaignExplorerNodes,
  buildCampaignNoteNodes,
  searchCampaignExplorerNodes,
  searchCampaignNotes,
} from "./campaignBrowserLogic";

export function useCampaignExplorer({
  entities,
  sessionIdProp,
  onEntitySelect,
}: {
  entities: WorldEntity[];
  sessionIdProp?: string;
  onEntitySelect: (entityId: string | null) => void;
}) {
  const [searchQuery, setSearchQuery] = useState("");
  const [includeRejected, setIncludeRejected] = useState(false);
  const [expanded, setExpanded] = useState<Set<string>>(() => new Set());
  const [notes, setNotes] = useState<CampaignNote[]>([]);
  const [notesLoading, setNotesLoading] = useState(false);
  const [notesError, setNotesError] = useState("");
  const [selectedNoteId, setSelectedNoteId] = useState<string | null>(null);
  const [creatingNote, setCreatingNote] = useState(false);
  const [referenceCatalog, setReferenceCatalog] = useState<
    "rules" | "creatures" | null
  >(null);
  const notesRequestId = useRef(0);

  const sessionId =
    sessionIdProp ||
    (typeof window !== "undefined"
      ? (window.localStorage.getItem("vox.session_id") ?? "")
      : "");

  const reloadNotes = useCallback(() => {
    const requestId = ++notesRequestId.current;
    if (!sessionId) {
      setNotes([]);
      setSelectedNoteId(null);
      setCreatingNote(false);
      setNotesLoading(false);
      return;
    }
    setNotesLoading(true);
    setNotesError("");
    getCampaignNotes(sessionId)
      .then((loaded) => {
        if (requestId !== notesRequestId.current) return;
        setNotes(loaded);
        setSelectedNoteId((current) =>
          current && loaded.some((note) => note.id === current)
            ? current
            : null,
        );
      })
      .catch((caught) => {
        if (requestId !== notesRequestId.current) return;
        setNotesError(
          caught instanceof Error ? caught.message : "Failed to load notes",
        );
      })
      .finally(() => {
        if (requestId === notesRequestId.current) setNotesLoading(false);
      });
  }, [sessionId]);

  useEffect(() => {
    setNotes([]);
    setSelectedNoteId(null);
    setCreatingNote(false);
    setReferenceCatalog(null);
    reloadNotes();
  }, [reloadNotes]);

  const toggleSection = useCallback((key: string) => {
    setExpanded((current) => {
      const next = new Set(current);
      if (next.has(key)) next.delete(key);
      else next.add(key);
      return next;
    });
  }, []);

  const nodes = useMemo(
    () => buildCampaignExplorerNodes(entities, includeRejected),
    [entities, includeRejected],
  );
  const visibleNodes = useMemo(
    () => searchCampaignExplorerNodes(nodes, searchQuery),
    [nodes, searchQuery],
  );
  const visibleNotes = useMemo(
    () => searchCampaignNotes(notes, searchQuery),
    [notes, searchQuery],
  );
  const noteNodes = useMemo(
    () => buildCampaignNoteNodes(visibleNotes),
    [visibleNotes],
  );

  const selectEntity = useCallback(
    (entityId: string) => {
      setSelectedNoteId(null);
      setCreatingNote(false);
      setReferenceCatalog(null);
      onEntitySelect(entityId);
    },
    [onEntitySelect],
  );

  const startNewNote = useCallback(() => {
    setCreatingNote(true);
    setSelectedNoteId(null);
    setReferenceCatalog(null);
    onEntitySelect(null);
  }, [onEntitySelect]);

  const selectNote = useCallback(
    (noteId: string) => {
      setSelectedNoteId(noteId);
      setCreatingNote(false);
      setReferenceCatalog(null);
      onEntitySelect(null);
    },
    [onEntitySelect],
  );

  const selectReference = useCallback(
    (catalog: "rules" | "creatures") => {
      setReferenceCatalog(catalog);
      setCreatingNote(false);
      setSelectedNoteId(null);
      onEntitySelect(null);
    },
    [onEntitySelect],
  );

  const handleNoteSaved = useCallback((saved: CampaignNote) => {
    setNotes((current) => {
      const exists = current.some((note) => note.id === saved.id);
      return exists
        ? current.map((note) => (note.id === saved.id ? saved : note))
        : [saved, ...current];
    });
    setSelectedNoteId(saved.id);
    setCreatingNote(false);
  }, []);

  const handleNoteDeleted = useCallback((noteId: string) => {
    setNotes((current) => current.filter((note) => note.id !== noteId));
    setSelectedNoteId(null);
    setCreatingNote(false);
  }, []);

  const closeNoteEditor = useCallback(() => {
    setSelectedNoteId(null);
    setCreatingNote(false);
  }, []);

  return {
    sessionId,
    searchQuery,
    setSearchQuery,
    includeRejected,
    setIncludeRejected,
    expanded,
    toggleSection,
    visibleNodes,
    notes,
    notesLoading,
    notesError,
    noteNodes,
    selectedNoteId,
    creatingNote,
    referenceCatalog,
    setReferenceCatalog,
    reloadNotes,
    selectEntity,
    startNewNote,
    selectNote,
    selectReference,
    handleNoteSaved,
    handleNoteDeleted,
    closeNoteEditor,
  };
}
