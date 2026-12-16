import React, {
  useCallback,
  useEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import {
  buildCampaignExplorerNodes,
  buildCampaignNoteNodes,
  REFERENCE_NODES,
  searchCampaignExplorerNodes,
  searchCampaignNotes,
} from "../../shared/lib/campaignExplorer";
import { getCampaignNotes } from "../../shared/lib/api";
import type { CampaignNote, WorldEntity } from "../../types";
import { CampaignNoteEditor } from "./CampaignNoteEditor";
import { ReferenceBrowser } from "../compendium-browser/ReferenceBrowser";

export interface CampaignExplorerProps {
  entities: WorldEntity[];
  sessionId?: string;
  selectedEntityId: string | null;
  onEntitySelect: (entityId: string | null) => void;
  onCombatOpen?: () => void;
}

export const CampaignExplorer: React.FC<CampaignExplorerProps> = ({
  entities,
  sessionId: sessionIdProp,
  selectedEntityId,
  onEntitySelect,
  onCombatOpen,
}) => {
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
  const notesExpanded =
    searchQuery.trim() !== "" || expanded.has("section:notes");
  const referenceExpanded =
    searchQuery.trim() !== "" || expanded.has("section:reference");

  return (
    <div id="campaign-explorer" className="campaign-explorer">
      <div className="campaign-explorer-heading">
        <span>Campaign</span>
      </div>
      <input
        className="campaign-explorer-search compact-control"
        type="search"
        aria-label="Search Campaign Explorer"
        placeholder="Search campaign"
        value={searchQuery}
        onChange={(event) => setSearchQuery(event.target.value)}
      />
      <label className="campaign-explorer-rejected">
        <input
          type="checkbox"
          checked={includeRejected}
          onChange={(event) => setIncludeRejected(event.target.checked)}
        />
        Show rejected
      </label>
      <div
        className="campaign-explorer-tree"
        role="tree"
        aria-label="Campaign entities"
      >
        {onCombatOpen ? (
          <div
            className="campaign-explorer-section"
            role="treeitem"
            key="section:combat"
          >
            <button
              type="button"
              role="treeitem"
              className="campaign-explorer-leaf campaign-explorer-combat"
              aria-label="Open Combat tracker"
              onClick={onCombatOpen}
            >
              <span className="campaign-explorer-name">
                <span>Combat</span>
              </span>
            </button>
          </div>
        ) : null}
        {visibleNodes.map((node) => {
          if (node.kind !== "section") return null;
          const isExpanded =
            searchQuery.trim() !== "" || expanded.has(node.key);
          return (
            <div
              className="campaign-explorer-section"
              role="treeitem"
              key={node.key}
            >
              <button
                type="button"
                className="campaign-explorer-section-button"
                aria-expanded={isExpanded}
                onClick={() =>
                  setExpanded((current) => {
                    const next = new Set(current);
                    if (next.has(node.key)) next.delete(node.key);
                    else next.add(node.key);
                    return next;
                  })
                }
              >
                <span aria-hidden="true">{isExpanded ? "▾" : "▸"}</span>
                {node.label}
              </button>
              {isExpanded ? (
                <div role="group" className="campaign-explorer-children">
                  {node.children.map((entity) => {
                    const selected = selectedEntityId === entity.entity.id;
                    return (
                      <button
                        type="button"
                        role="treeitem"
                        key={entity.key}
                        aria-selected={selected}
                        className={`campaign-explorer-leaf ${selected ? "selected" : ""}`}
                        onClick={() => {
                          setSelectedNoteId(null);
                          setCreatingNote(false);
                          setReferenceCatalog(null);
                          onEntitySelect(entity.entity.id);
                        }}
                      >
                        <span className="campaign-explorer-name">
                          {entity.entity.name}
                        </span>
                        <span className="campaign-explorer-status">
                          {entity.status}
                        </span>
                      </button>
                    );
                  })}
                </div>
              ) : null}
            </div>
          );
        })}
        <div
          className="campaign-explorer-section"
          role="treeitem"
          key="section:notes"
        >
          <button
            type="button"
            className="campaign-explorer-section-button"
            aria-expanded={notesExpanded}
            onClick={() =>
              setExpanded((current) => {
                const next = new Set(current);
                if (next.has("section:notes")) next.delete("section:notes");
                else next.add("section:notes");
                return next;
              })
            }
          >
            <span aria-hidden="true">{notesExpanded ? "▾" : "▸"}</span>
            Notes
          </button>
          {notesExpanded ? (
            <div role="group" className="campaign-explorer-children">
              {notesLoading ? (
                <p
                  className="campaign-explorer-status-text status-text"
                  role="status"
                >
                  Loading notes…
                </p>
              ) : null}
              {!notesLoading && !notesError && noteNodes.length === 0 ? (
                <p className="campaign-explorer-status-text status-text">
                  No notes
                </p>
              ) : null}
              <button
                type="button"
                role="treeitem"
                className="campaign-explorer-leaf"
                onClick={() => {
                  setCreatingNote(true);
                  setSelectedNoteId(null);
                  setReferenceCatalog(null);
                  onEntitySelect(null);
                }}
              >
                New note
              </button>
              {noteNodes.map((node) => (
                <button
                  type="button"
                  role="treeitem"
                  key={node.key}
                  aria-selected={selectedNoteId === node.note.id}
                  className={`campaign-explorer-leaf ${selectedNoteId === node.note.id ? "selected" : ""}`}
                  onClick={() => {
                    setSelectedNoteId(node.note.id);
                    setCreatingNote(false);
                    setReferenceCatalog(null);
                    onEntitySelect(null);
                  }}
                >
                  <span className="campaign-explorer-name">
                    {node.note.title}
                  </span>
                </button>
              ))}
              {notesError ? (
                <p role="alert">
                  {notesError}{" "}
                  <button
                    type="button"
                    className="button"
                    onClick={reloadNotes}
                  >
                    Retry
                  </button>
                </p>
              ) : null}
            </div>
          ) : null}
        </div>
        <div
          className="campaign-explorer-section"
          role="treeitem"
          key="section:reference"
        >
          <button
            type="button"
            className="campaign-explorer-section-button"
            aria-expanded={referenceExpanded}
            onClick={() =>
              setExpanded((current) => {
                const next = new Set(current);
                if (next.has("section:reference"))
                  next.delete("section:reference");
                else next.add("section:reference");
                return next;
              })
            }
          >
            <span aria-hidden="true">{referenceExpanded ? "▾" : "▸"}</span>
            Rules &amp; Reference
          </button>
          {referenceExpanded ? (
            <div role="group" className="campaign-explorer-children">
              {REFERENCE_NODES.map((node) => (
                <button
                  type="button"
                  role="treeitem"
                  key={node.key}
                  aria-selected={referenceCatalog === node.catalog}
                  className={`campaign-explorer-leaf ${referenceCatalog === node.catalog ? "selected" : ""}`}
                  onClick={() => {
                    setReferenceCatalog(node.catalog);
                    setCreatingNote(false);
                    setSelectedNoteId(null);
                    onEntitySelect(null);
                  }}
                >
                  {node.label}
                </button>
              ))}
            </div>
          ) : null}
        </div>
      </div>
      {creatingNote || selectedNoteId ? (
        <CampaignNoteEditor
          sessionId={sessionId}
          note={
            creatingNote
              ? null
              : (notes.find((note) => note.id === selectedNoteId) ?? null)
          }
          onSaved={(saved) => {
            setNotes((current) => {
              const exists = current.some((note) => note.id === saved.id);
              return exists
                ? current.map((note) => (note.id === saved.id ? saved : note))
                : [saved, ...current];
            });
            setSelectedNoteId(saved.id);
            setCreatingNote(false);
          }}
          onDeleted={(noteId) => {
            setNotes((current) => current.filter((note) => note.id !== noteId));
            setSelectedNoteId(null);
            setCreatingNote(false);
          }}
          onCancel={() => {
            setSelectedNoteId(null);
            setCreatingNote(false);
          }}
        />
      ) : null}
      {referenceCatalog ? (
        <ReferenceBrowser
          catalog={referenceCatalog}
          onClose={() => setReferenceCatalog(null)}
        />
      ) : null}
    </div>
  );
};
