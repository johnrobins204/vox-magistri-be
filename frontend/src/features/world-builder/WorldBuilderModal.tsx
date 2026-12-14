import type React from "react";
import "../../styles/modules/WorldBuilderModal.module.css";
import { CanonLoreTab } from "./components/CanonLoreTab";
import { DiscoveriesTab } from "./components/DiscoveriesTab";
import { EntityForm } from "./components/EntityForm";
import type { WorldBuilderModalProps } from "./types";
import { useWorldBuilder } from "./useWorldBuilder";

export const WorldBuilderModal: React.FC<WorldBuilderModalProps> = (props) => {
  const wb = useWorldBuilder(props);

  if (!props.open) return null;

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      aria-labelledby="world-builder-title"
      onClick={(e) => {
        if (e.target === e.currentTarget) props.onClose();
      }}
    >
      <div className="modal panel world-builder">
        <div className="modal-header">
          <h2 id="world-builder-title">🗺 World Builder</h2>
          <button
            type="button"
            className="ghost"
            onClick={props.onClose}
            aria-label="Close World Builder"
          >
            ✕
          </button>
        </div>

        <div className="wb-tabs" role="tablist">
          <button
            type="button"
            role="tab"
            aria-selected={wb.activeTab === "discoveries"}
            className={`wb-tab ${wb.activeTab === "discoveries" ? "active" : ""}`}
            onClick={() => wb.selectTab("discoveries")}
          >
            Discoveries
            {wb.pendingEntities.length > 0 && (
              <span className="wb-count-badge">
                {wb.pendingEntities.length}
              </span>
            )}
          </button>

          <button
            type="button"
            role="tab"
            aria-selected={wb.activeTab === "canon"}
            className={`wb-tab ${wb.activeTab === "canon" ? "active" : ""}`}
            onClick={() => wb.selectTab("canon")}
          >
            Canon Lore
            <span className="wb-count-badge muted">
              {wb.canonEntities.length}
            </span>
          </button>
        </div>

        {wb.errorMsg && (
          <div className="wb-error" role="alert">
            {wb.errorMsg}
          </div>
        )}

        <div className="modal-scroll scroll-area wb-body">
          {wb.formState ? (
            <EntityForm
              formState={wb.formState}
              draft={wb.draft}
              sessionId={props.sessionId}
              saving={wb.saving}
              onChangeDraft={wb.updateDraft}
              onCancel={wb.closeForm}
              onSubmit={wb.handleFormSubmit}
            />
          ) : wb.activeTab === "discoveries" ? (
            <DiscoveriesTab
              entities={wb.pendingEntities}
              busyId={wb.busyId}
              onApprove={(entity) => wb.handleQuickStatus(entity, "canon")}
              onApproveAndEdit={(entity) => wb.openEditForm(entity, "canon")}
              onReject={(entity) => wb.handleQuickStatus(entity, "rejected")}
            />
          ) : (
            <CanonLoreTab
              filteredLore={wb.filteredLore}
              rejectedCount={wb.rejectedEntities.length}
              searchQuery={wb.searchQuery}
              kindFilter={wb.kindFilter}
              showRejected={wb.showRejected}
              busyId={wb.busyId}
              confirmDeleteId={wb.confirmDeleteId}
              onSearchChange={wb.setSearchQuery}
              onKindFilterChange={wb.setKindFilter}
              onToggleRejected={wb.toggleRejected}
              onOpenCreate={wb.openCreateForm}
              onRestore={(entity) => wb.handleQuickStatus(entity, "canon")}
              onEdit={(entity) => wb.openEditForm(entity)}
              onRequestDelete={wb.setConfirmDeleteId}
              onConfirmDelete={wb.handleDelete}
              onCancelDelete={() => wb.setConfirmDeleteId(null)}
            />
          )}
        </div>
      </div>
    </div>
  );
};
