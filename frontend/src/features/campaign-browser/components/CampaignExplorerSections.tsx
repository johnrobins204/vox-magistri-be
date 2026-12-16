import type {
  CampaignNoteExplorerNode,
  ExplorerNode,
  ReferenceExplorerNode,
} from "../types";

export function CampaignEntitySections({
  visibleNodes,
  searchQuery,
  expanded,
  selectedEntityId,
  onToggleSection,
  onSelectEntity,
}: {
  visibleNodes: ExplorerNode[];
  searchQuery: string;
  expanded: Set<string>;
  selectedEntityId: string | null;
  onToggleSection: (key: string) => void;
  onSelectEntity: (entityId: string) => void;
}) {
  return (
    <>
      {visibleNodes.map((node) => {
        if (node.kind !== "section") return null;
        const isExpanded = searchQuery.trim() !== "" || expanded.has(node.key);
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
              onClick={() => onToggleSection(node.key)}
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
                      onClick={() => onSelectEntity(entity.entity.id)}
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
    </>
  );
}

export function CampaignNotesSection({
  notesExpanded,
  notesLoading,
  notesError,
  noteNodes,
  selectedNoteId,
  onToggle,
  onStartNewNote,
  onSelectNote,
  onReloadNotes,
}: {
  notesExpanded: boolean;
  notesLoading: boolean;
  notesError: string;
  noteNodes: CampaignNoteExplorerNode[];
  selectedNoteId: string | null;
  onToggle: () => void;
  onStartNewNote: () => void;
  onSelectNote: (noteId: string) => void;
  onReloadNotes: () => void;
}) {
  return (
    <div
      className="campaign-explorer-section"
      role="treeitem"
      key="section:notes"
    >
      <button
        type="button"
        className="campaign-explorer-section-button"
        aria-expanded={notesExpanded}
        onClick={onToggle}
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
            onClick={onStartNewNote}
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
              onClick={() => onSelectNote(node.note.id)}
            >
              <span className="campaign-explorer-name">{node.note.title}</span>
            </button>
          ))}
          {notesError ? (
            <p role="alert">
              {notesError}{" "}
              <button type="button" className="button" onClick={onReloadNotes}>
                Retry
              </button>
            </p>
          ) : null}
        </div>
      ) : null}
    </div>
  );
}

export function CampaignReferenceSection({
  referenceExpanded,
  referenceNodes,
  referenceCatalog,
  onToggle,
  onSelectReference,
}: {
  referenceExpanded: boolean;
  referenceNodes: ReferenceExplorerNode[];
  referenceCatalog: "rules" | "creatures" | null;
  onToggle: () => void;
  onSelectReference: (catalog: "rules" | "creatures") => void;
}) {
  return (
    <div
      className="campaign-explorer-section"
      role="treeitem"
      key="section:reference"
    >
      <button
        type="button"
        className="campaign-explorer-section-button"
        aria-expanded={referenceExpanded}
        onClick={onToggle}
      >
        <span aria-hidden="true">{referenceExpanded ? "▾" : "▸"}</span>
        Rules &amp; Reference
      </button>
      {referenceExpanded ? (
        <div role="group" className="campaign-explorer-children">
          {referenceNodes.map((node) => (
            <button
              type="button"
              role="treeitem"
              key={node.key}
              aria-selected={referenceCatalog === node.catalog}
              className={`campaign-explorer-leaf ${referenceCatalog === node.catalog ? "selected" : ""}`}
              onClick={() => onSelectReference(node.catalog)}
            >
              {node.label}
            </button>
          ))}
        </div>
      ) : null}
    </div>
  );
}
