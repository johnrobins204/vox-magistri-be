import type React from "react";
import { ReferenceBrowser } from "../compendium-browser";
import { REFERENCE_NODES } from "./campaignBrowserLogic";
import {
  CampaignEntitySections,
  CampaignNotesSection,
  CampaignReferenceSection,
} from "./components/CampaignExplorerSections";
import { CampaignNoteEditor } from "./components/CampaignNoteEditor";
import type { CampaignExplorerProps } from "./types";
import { useCampaignExplorer } from "./useCampaignExplorer";

export const CampaignExplorer: React.FC<CampaignExplorerProps> = ({
  entities,
  sessionId: sessionIdProp,
  selectedEntityId,
  onEntitySelect,
  onCombatOpen,
}) => {
  const explorer = useCampaignExplorer({
    entities,
    sessionIdProp,
    onEntitySelect,
  });

  const notesExpanded =
    explorer.searchQuery.trim() !== "" ||
    explorer.expanded.has("section:notes");
  const referenceExpanded =
    explorer.searchQuery.trim() !== "" ||
    explorer.expanded.has("section:reference");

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
        value={explorer.searchQuery}
        onChange={(event) => explorer.setSearchQuery(event.target.value)}
      />
      <label className="campaign-explorer-rejected">
        <input
          type="checkbox"
          checked={explorer.includeRejected}
          onChange={(event) =>
            explorer.setIncludeRejected(event.target.checked)
          }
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
        <CampaignEntitySections
          visibleNodes={explorer.visibleNodes}
          searchQuery={explorer.searchQuery}
          expanded={explorer.expanded}
          selectedEntityId={selectedEntityId}
          onToggleSection={explorer.toggleSection}
          onSelectEntity={explorer.selectEntity}
        />
        <CampaignNotesSection
          notesExpanded={notesExpanded}
          notesLoading={explorer.notesLoading}
          notesError={explorer.notesError}
          noteNodes={explorer.noteNodes}
          selectedNoteId={explorer.selectedNoteId}
          onToggle={() => explorer.toggleSection("section:notes")}
          onStartNewNote={explorer.startNewNote}
          onSelectNote={explorer.selectNote}
          onReloadNotes={explorer.reloadNotes}
        />
        <CampaignReferenceSection
          referenceExpanded={referenceExpanded}
          referenceNodes={REFERENCE_NODES}
          referenceCatalog={explorer.referenceCatalog}
          onToggle={() => explorer.toggleSection("section:reference")}
          onSelectReference={explorer.selectReference}
        />
      </div>
      {explorer.creatingNote || explorer.selectedNoteId ? (
        <CampaignNoteEditor
          sessionId={explorer.sessionId}
          note={
            explorer.creatingNote
              ? null
              : (explorer.notes.find(
                  (note) => note.id === explorer.selectedNoteId,
                ) ?? null)
          }
          onSaved={explorer.handleNoteSaved}
          onDeleted={explorer.handleNoteDeleted}
          onCancel={explorer.closeNoteEditor}
        />
      ) : null}
      {explorer.referenceCatalog ? (
        <ReferenceBrowser
          catalog={explorer.referenceCatalog}
          onClose={() => explorer.setReferenceCatalog(null)}
        />
      ) : null}
    </div>
  );
};
