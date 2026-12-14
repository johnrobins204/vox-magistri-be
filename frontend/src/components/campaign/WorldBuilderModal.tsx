import React, { useEffect, useMemo, useState } from "react";
import {
  createWorldEntity,
  deleteWorldEntity,
  getWorldEntities,
  updateWorldEntity,
} from "../../lib/api";
import type { EntityKind, EntityStatus, WorldEntity } from "../../types";
import "../styles/modules/WorldBuilderModal.module.css";

export interface WorldBuilderModalProps {
  open: boolean;
  sessionId: string | null;
  entities: WorldEntity[];
  focusEntityId?: string | null;
  onFocusCleared?: () => void;
  onClose: () => void;
  onEntitiesChange: React.Dispatch<React.SetStateAction<WorldEntity[]>>;
}

type ActiveTab = "discoveries" | "canon";

type FormState =
  | { mode: "create" }
  | { mode: "edit"; entity: WorldEntity; presetStatus?: EntityStatus };

const KIND_OPTIONS: { value: EntityKind; label: string }[] = [
  { value: "npc", label: "NPC" },
  { value: "place", label: "Place" },
  { value: "faction", label: "Faction" },
  { value: "quest", label: "Quest" },
  { value: "item", label: "Item" },
  { value: "other", label: "Other" },
];

const KIND_LABELS: Record<EntityKind, string> = {
  npc: "NPC",
  place: "Place",
  faction: "Faction",
  quest: "Quest",
  item: "Item",
  other: "Other",
};

const NAME_MAX = 120;
const ALIASES_MAX = 20;
const ALIAS_MAX = 60;
const NOTES_MAX = 1000;

function parseAliases(raw: string): {
  aliases: string[];
  error: string | null;
} {
  const parts = raw
    .split(",")
    .map((part) => part.trim())
    .filter(Boolean);

  const seen = new Set<string>();
  const deduped: string[] = [];

  for (const item of parts) {
    if (item.length > ALIAS_MAX) {
      return {
        aliases: [],
        error: `Alias "${item.slice(0, 24)}…" exceeds ${ALIAS_MAX} characters.`,
      };
    }
    const key = item.toLowerCase();
    if (!seen.has(key)) {
      seen.add(key);
      deduped.push(item);
    }
  }

  if (deduped.length > ALIASES_MAX) {
    return {
      aliases: [],
      error: `Maximum of ${ALIASES_MAX} aliases allowed per entry.`,
    };
  }

  return { aliases: deduped, error: null };
}

export const WorldBuilderModal: React.FC<WorldBuilderModalProps> = ({
  open,
  sessionId,
  entities,
  focusEntityId,
  onFocusCleared,
  onClose,
  onEntitiesChange,
}) => {
  const [activeTab, setActiveTab] = useState<ActiveTab>("canon");
  const [searchQuery, setSearchQuery] = useState("");
  const [kindFilter, setKindFilter] = useState<EntityKind | "all">("all");
  const [showRejected, setShowRejected] = useState(false);

  const [formState, setFormState] = useState<FormState | null>(null);
  const [formName, setFormName] = useState("");
  const [formKind, setFormKind] = useState<EntityKind>("npc");
  const [formAliases, setFormAliases] = useState("");
  const [formNotes, setFormNotes] = useState("");
  const [formStatus, setFormStatus] = useState<EntityStatus>("canon");
  const [formGlobal, setFormGlobal] = useState(false);

  const [busyId, setBusyId] = useState<string | null>(null);
  const [confirmDeleteId, setConfirmDeleteId] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  useEffect(() => {
    if (!open) return;

    const hasPending = entities.some((e) => e.status === "pending");
    setActiveTab(hasPending ? "discoveries" : "canon");
    setFormState(null);
    setConfirmDeleteId(null);
    setErrorMsg(null);

    let cancelled = false;
    getWorldEntities(sessionId ?? undefined)
      .then((res) => {
        if (cancelled) return;
        onEntitiesChange(res.entities);
        if (!hasPending && res.entities.some((e) => e.status === "pending")) {
          setActiveTab("discoveries");
        }
      })
      .catch(() => {
        // Retain cached entities in state if background sync fails
      });

    return () => {
      cancelled = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, sessionId]);

  useEffect(() => {
    if (!open) return;
    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      event.preventDefault();
      if (formState) {
        setFormState(null);
        setErrorMsg(null);
      } else {
        onClose();
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [open, formState, onClose]);

  useEffect(() => {
    if (!open || !focusEntityId) return;

    const matchingEntity = entities.find(
      (entity) => entity.id === focusEntityId,
    );
    if (matchingEntity) {
      setActiveTab(
        matchingEntity.status === "pending" ? "discoveries" : "canon",
      );
      openEditForm(matchingEntity);
    } else {
      setFormState(null);
      setActiveTab(
        entities.some((entity) => entity.status === "pending")
          ? "discoveries"
          : "canon",
      );
    }
    onFocusCleared?.();
  }, [open, focusEntityId]);

  const pendingEntities = useMemo(
    () => entities.filter((e) => e.status === "pending"),
    [entities],
  );

  const canonEntities = useMemo(
    () => entities.filter((e) => e.status === "canon"),
    [entities],
  );

  const rejectedEntities = useMemo(
    () => entities.filter((e) => e.status === "rejected"),
    [entities],
  );

  const filteredLore = useMemo(() => {
    const pool = showRejected
      ? [...canonEntities, ...rejectedEntities]
      : canonEntities;

    const q = searchQuery.trim().toLowerCase();
    return pool.filter((entity) => {
      if (kindFilter !== "all" && entity.kind !== kindFilter) return false;
      if (!q) return true;
      const haystack = [entity.name, ...entity.aliases, entity.notes]
        .join(" ")
        .toLowerCase();
      return haystack.includes(q);
    });
  }, [canonEntities, rejectedEntities, showRejected, kindFilter, searchQuery]);

  if (!open) return null;

  const openCreateForm = () => {
    setErrorMsg(null);
    setConfirmDeleteId(null);
    setFormName("");
    setFormKind("npc");
    setFormAliases("");
    setFormNotes("");
    setFormStatus("canon");
    setFormGlobal(!sessionId);
    setFormState({ mode: "create" });
  };

  const openEditForm = (entity: WorldEntity, presetStatus?: EntityStatus) => {
    setErrorMsg(null);
    setConfirmDeleteId(null);
    setFormName(entity.name);
    setFormKind(entity.kind);
    setFormAliases(entity.aliases.join(", "));
    setFormNotes(entity.notes);
    setFormStatus(presetStatus ?? entity.status);
    setFormGlobal(entity.session_id === null);
    setFormState({ mode: "edit", entity, presetStatus });
  };

  const handleQuickStatus = async (
    entity: WorldEntity,
    status: EntityStatus,
  ) => {
    setBusyId(entity.id);
    setErrorMsg(null);
    try {
      const updated = await updateWorldEntity(entity.id, { status });
      onEntitiesChange((prev) =>
        prev.map((item) => (item.id === updated.id ? updated : item)),
      );
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : "Failed to update entity.",
      );
    } finally {
      setBusyId(null);
    }
  };

  const handleDelete = async (entityId: string) => {
    setBusyId(entityId);
    setErrorMsg(null);
    try {
      await deleteWorldEntity(entityId);
      onEntitiesChange((prev) => prev.filter((item) => item.id !== entityId));
      setConfirmDeleteId(null);
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : "Failed to delete entity.",
      );
    } finally {
      setBusyId(null);
    }
  };

  const handleFormSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    setErrorMsg(null);

    const trimmedName = formName.trim();
    if (!trimmedName) {
      setErrorMsg("Name is required.");
      return;
    }
    if (trimmedName.length > NAME_MAX) {
      setErrorMsg(`Name must be ${NAME_MAX} characters or fewer.`);
      return;
    }

    const { aliases, error: aliasError } = parseAliases(formAliases);
    if (aliasError) {
      setErrorMsg(aliasError);
      return;
    }

    const trimmedNotes = formNotes.trim();
    if (trimmedNotes.length > NOTES_MAX) {
      setErrorMsg(`Notes must be ${NOTES_MAX} characters or fewer.`);
      return;
    }

    setSaving(true);
    try {
      if (formState?.mode === "create") {
        const created = await createWorldEntity({
          name: trimmedName,
          kind: formKind,
          aliases,
          notes: trimmedNotes,
          status: "canon",
          session_id: formGlobal || !sessionId ? null : sessionId,
        });
        onEntitiesChange((prev) => [created, ...prev]);
        setActiveTab("canon");
      } else if (formState?.mode === "edit") {
        const updated = await updateWorldEntity(formState.entity.id, {
          name: trimmedName,
          kind: formKind,
          aliases,
          notes: trimmedNotes,
          status: formStatus,
        });
        onEntitiesChange((prev) =>
          prev.map((item) => (item.id === updated.id ? updated : item)),
        );
        if (updated.status === "canon") {
          setActiveTab("canon");
        }
      }
      setFormState(null);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Failed to save entry.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      aria-labelledby="world-builder-title"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="modal panel world-builder">
        <div className="modal-header">
          <h2 id="world-builder-title">🗺 World Builder</h2>
          <button
            type="button"
            className="ghost"
            onClick={onClose}
            aria-label="Close World Builder"
          >
            ✕
          </button>
        </div>

        <div className="wb-tabs" role="tablist">
          <button
            type="button"
            role="tab"
            aria-selected={activeTab === "discoveries"}
            className={`wb-tab ${activeTab === "discoveries" ? "active" : ""}`}
            onClick={() => {
              setActiveTab("discoveries");
              setFormState(null);
            }}
          >
            Discoveries
            {pendingEntities.length > 0 && (
              <span className="wb-count-badge">{pendingEntities.length}</span>
            )}
          </button>

          <button
            type="button"
            role="tab"
            aria-selected={activeTab === "canon"}
            className={`wb-tab ${activeTab === "canon" ? "active" : ""}`}
            onClick={() => {
              setActiveTab("canon");
              setFormState(null);
            }}
          >
            Canon Lore
            <span className="wb-count-badge muted">{canonEntities.length}</span>
          </button>
        </div>

        {errorMsg && (
          <div className="wb-error" role="alert">
            {errorMsg}
          </div>
        )}

        <div className="modal-scroll scroll-area wb-body">
          {formState ? (
            <form className="wb-form" onSubmit={handleFormSubmit}>
              <div className="wb-form-header">
                <h3>
                  {formState.mode === "create"
                    ? "New Canon Entry"
                    : formState.presetStatus === "canon"
                      ? `Approve & Edit: ${formState.entity.name}`
                      : `Edit Entry: ${formState.entity.name}`}
                </h3>
              </div>

              <div className="wb-form-row">
                <label className="form-field wb-field-grow">
                  <span>Name *</span>
                  <input
                    type="text"
                    value={formName}
                    maxLength={NAME_MAX}
                    required
                    placeholder="e.g. Captain Vane, The Sunken Archive"
                    onChange={(e) => setFormName(e.target.value)}
                    autoFocus
                  />
                </label>

                <label className="form-field wb-field-kind">
                  <span>Kind</span>
                  <select
                    value={formKind}
                    onChange={(e) => setFormKind(e.target.value as EntityKind)}
                  >
                    {KIND_OPTIONS.map((opt) => (
                      <option key={opt.value} value={opt.value}>
                        {opt.label}
                      </option>
                    ))}
                  </select>
                </label>
              </div>

              <label className="form-field">
                <span>Aliases (comma-separated, up to 20)</span>
                <input
                  type="text"
                  value={formAliases}
                  placeholder="e.g. Vane, Old Ironhand"
                  onChange={(e) => setFormAliases(e.target.value)}
                />
              </label>

              <label className="form-field">
                <div className="wb-label-row">
                  <span>Lore Notes</span>
                  <span className="wb-char-count meta-text">
                    {formNotes.length}/{NOTES_MAX}
                  </span>
                </div>
                <textarea
                  rows={4}
                  value={formNotes}
                  maxLength={NOTES_MAX}
                  placeholder="Key facts injected into the Dungeon Master's memory..."
                  onChange={(e) => setFormNotes(e.target.value)}
                />
                {formNotes.length > 600 && (
                  <small className="wb-hint">
                    Tip: The narrator injects up to 1,500 characters of total
                    lore per turn—keep notes concise so more entities fit.
                  </small>
                )}
              </label>

              {formState.mode === "create" ? (
                <div className="wb-scope-picker">
                  <span className="wb-scope-label">Scope:</span>
                  <button
                    type="button"
                    className={`wb-pill filter-pill ${!formGlobal && sessionId ? "active" : ""}`}
                    disabled={!sessionId}
                    onClick={() => setFormGlobal(false)}
                  >
                    This tale
                  </button>
                  <button
                    type="button"
                    className={`wb-pill filter-pill ${formGlobal || !sessionId ? "active" : ""}`}
                    onClick={() => setFormGlobal(true)}
                  >
                    Global (all tales)
                  </button>
                </div>
              ) : (
                <label className="form-field wb-field-kind">
                  <span>Status</span>
                  <select
                    value={formStatus}
                    onChange={(e) =>
                      setFormStatus(e.target.value as EntityStatus)
                    }
                  >
                    <option value="canon">Canon (active in DM memory)</option>
                    <option value="pending">
                      Pending (unreviewed discovery)
                    </option>
                    <option value="rejected">
                      Rejected (ignored by miner)
                    </option>
                  </select>
                </label>
              )}

              <div className="modal-actions">
                <button
                  type="button"
                  className="ghost"
                  disabled={saving}
                  onClick={() => {
                    setFormState(null);
                    setErrorMsg(null);
                  }}
                >
                  Cancel
                </button>
                <button type="submit" className="button" disabled={saving}>
                  {saving
                    ? "Saving…"
                    : formState.mode === "edit" &&
                        formState.presetStatus === "canon"
                      ? "Approve & Save"
                      : "Save Entry"}
                </button>
              </div>
            </form>
          ) : activeTab === "discoveries" ? (
            <div className="wb-discoveries">
              {pendingEntities.length === 0 ? (
                <div className="wb-empty">
                  <p>No unreviewed discoveries right now.</p>
                  <p className="wb-empty-sub">
                    As you play, proper nouns and titles mentioned by the
                    Dungeon Master are automatically surfaced here for approval.
                  </p>
                </div>
              ) : (
                pendingEntities.map((entity) => {
                  const mentionCount =
                    entity.evidence?.message_ids?.length ?? 1;
                  const isBusy = busyId === entity.id;

                  return (
                    <article key={entity.id} className="discovery-card">
                      <div className="wb-card-top">
                        <div className="wb-card-title-group">
                          <strong className="wb-entity-name">
                            {entity.name}
                          </strong>
                          <span className="badge">
                            {KIND_LABELS[entity.kind]}
                          </span>
                          <span className="wb-mention-count meta-text">
                            {mentionCount}{" "}
                            {mentionCount === 1 ? "mention" : "mentions"}
                          </span>
                        </div>
                      </div>

                      {entity.evidence?.snippet && (
                        <blockquote className="discovery-snippet">
                          “{entity.evidence.snippet}”
                        </blockquote>
                      )}

                      <div className="wb-card-actions">
                        <button
                          type="button"
                          disabled={isBusy}
                          onClick={() => handleQuickStatus(entity, "canon")}
                          className="button"
                        >
                          Approve
                        </button>
                        <button
                          type="button"
                          className="ghost"
                          disabled={isBusy}
                          onClick={() => openEditForm(entity, "canon")}
                        >
                          Approve &amp; Edit
                        </button>
                        <button
                          type="button"
                          className="ghost wb-danger-ghost"
                          disabled={isBusy}
                          onClick={() => handleQuickStatus(entity, "rejected")}
                        >
                          Reject
                        </button>
                      </div>
                    </article>
                  );
                })
              )}
            </div>
          ) : (
            <div className="wb-canon">
              <div className="wb-toolbar">
                <input
                  type="search"
                  className="wb-search"
                  value={searchQuery}
                  placeholder="Search names, aliases, or notes…"
                  onChange={(e) => setSearchQuery(e.target.value)}
                />
                <button
                  type="button"
                  className="button"
                  onClick={openCreateForm}
                >
                  + New Entry
                </button>
              </div>

              <div className="wb-filter-bar">
                <div className="wb-filter-pills">
                  <button
                    type="button"
                    className={`wb-pill filter-pill ${kindFilter === "all" ? "active" : ""}`}
                    onClick={() => setKindFilter("all")}
                  >
                    All
                  </button>
                  {KIND_OPTIONS.map((opt) => (
                    <button
                      key={opt.value}
                      type="button"
                      className={`wb-pill filter-pill ${kindFilter === opt.value ? "active" : ""}`}
                      onClick={() => setKindFilter(opt.value)}
                    >
                      {opt.label}
                    </button>
                  ))}
                </div>

                {rejectedEntities.length > 0 && (
                  <button
                    type="button"
                    className={`wb-pill filter-pill wb-rejected-toggle ${showRejected ? "active" : ""}`}
                    onClick={() => setShowRejected((prev) => !prev)}
                  >
                    Rejected ({rejectedEntities.length})
                  </button>
                )}
              </div>

              {filteredLore.length === 0 ? (
                <div className="wb-empty">
                  <p>No lore entries match the current filters.</p>
                </div>
              ) : (
                <div className="wb-entity-list">
                  {filteredLore.map((entity) => {
                    const isBusy = busyId === entity.id;
                    const isConfirmingDelete = confirmDeleteId === entity.id;

                    return (
                      <article
                        key={entity.id}
                        className={`wb-entity-card ${entity.status === "rejected" ? "is-rejected" : ""}`}
                      >
                        <div className="wb-card-top">
                          <div className="wb-card-title-group">
                            <strong className="wb-entity-name">
                              {entity.name}
                            </strong>
                            <span className="badge">
                              {KIND_LABELS[entity.kind]}
                            </span>
                            <span
                              className={`wb-scope-badge ${entity.session_id === null ? "global" : "session"}`}
                            >
                              {entity.session_id === null
                                ? "Global"
                                : "This tale"}
                            </span>
                            {entity.status === "rejected" && (
                              <span className="wb-status-rejected">
                                Rejected
                              </span>
                            )}
                          </div>

                          <div className="wb-card-inline-actions">
                            {entity.status === "rejected" && (
                              <button
                                type="button"
                                className="ghost"
                                disabled={isBusy}
                                onClick={() =>
                                  handleQuickStatus(entity, "canon")
                                }
                              >
                                Restore
                              </button>
                            )}
                            <button
                              type="button"
                              className="ghost"
                              disabled={isBusy}
                              onClick={() => openEditForm(entity)}
                            >
                              Edit
                            </button>
                            {isConfirmingDelete ? (
                              <>
                                <button
                                  type="button"
                                  className="button button--danger wb-danger-btn"
                                  disabled={isBusy}
                                  onClick={() => handleDelete(entity.id)}
                                >
                                  Confirm
                                </button>
                                <button
                                  type="button"
                                  className="ghost"
                                  disabled={isBusy}
                                  onClick={() => setConfirmDeleteId(null)}
                                >
                                  Cancel
                                </button>
                              </>
                            ) : (
                              <button
                                type="button"
                                className="ghost wb-danger-ghost"
                                disabled={isBusy}
                                onClick={() => setConfirmDeleteId(entity.id)}
                              >
                                Delete
                              </button>
                            )}
                          </div>
                        </div>

                        {entity.aliases.length > 0 && (
                          <div className="wb-aliases">
                            <span className="meta-text">aka:</span>{" "}
                            {entity.aliases.join(", ")}
                          </div>
                        )}

                        {entity.notes && (
                          <p className="wb-notes">{entity.notes}</p>
                        )}
                      </article>
                    );
                  })}
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
