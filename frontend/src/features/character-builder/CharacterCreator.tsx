import { useEffect, useState } from "react";
import {
  createCharacter,
  deleteCharacter,
  updateCharacter,
} from "../../shared/lib/api";
import { isCharacter, newCharacter, type Character } from "../../shared/lib/character";
import { CharacterEditor } from "./editor/CharacterEditor";
import "../../styles/modules/CharacterCreatorModal.module.css";

interface CharacterCreatorProps {
  open: boolean;
  roster: Character[];
  activeId: string | null;
  onSave: (character: Character) => void;
  onSelect: (id: string) => void;
  onDelete: (id: string) => void;
  onClose: () => void;
  onBrowseAll?: () => void;
  persistToApi?: boolean;
}

const readableSlug = (slug: string) =>
  slug
    .split("-")
    .filter(Boolean)
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join(" ");

export function CharacterCreator({
  open,
  roster,
  activeId,
  onSave,
  onSelect,
  onDelete,
  onClose,
  persistToApi = false,
}: CharacterCreatorProps) {
  const [editing, setEditing] = useState<Character | null>(null);
  const [saveError, setSaveError] = useState<string | null>(null);

  useEffect(() => {
    if (open) {
      setEditing(null);
      setSaveError(null);
    }
  }, [open]);

  useEffect(() => {
    if (!open || editing) return;
    const onEscape = (event: KeyboardEvent) => {
      if (event.key === "Escape") onClose();
    };
    document.addEventListener("keydown", onEscape);
    return () => document.removeEventListener("keydown", onEscape);
  }, [open, editing, onClose]);

  if (!open) return null;

  const validRoster = roster.filter(isCharacter);
  const isExisting =
    editing !== null &&
    validRoster.some((character) => character.id === editing.id);
  const startEdit = (character: Character) => {
    setSaveError(null);
    setEditing(character);
  };

  const handleSave = async (character: Character) => {
    setSaveError(null);
    if (persistToApi) {
      try {
        const saved = isExisting
          ? await updateCharacter(character.id, character)
          : await createCharacter(character);
        onSave(isCharacter(saved) ? saved : character);
        setEditing(null);
      } catch (cause) {
        setSaveError(cause instanceof Error ? cause.message : "Unable to save character");
      }
      return;
    }
    onSave(character);
    setEditing(null);
  };

  const handleDelete = async (id: string) => {
    if (persistToApi) {
      try {
        await deleteCharacter(id);
      } catch (cause) {
        setSaveError(cause instanceof Error ? cause.message : "Unable to delete character");
        return;
      }
    }
    onDelete(id);
  };

  return (
    <div
      className="modal-backdrop"
      onClick={() => {
        if (!editing) onClose();
      }}
    >
      <div
        className="modal panel creator"
        role="dialog"
        aria-modal="true"
        aria-label="Character Builder"
        onClick={(event) => event.stopPropagation()}
      >
        <header className="modal-header">
          <span className="modal-icon" aria-hidden="true">
            ⚔
          </span>
          <h2>
            {editing ? (isExisting ? "Edit Hero" : "New Hero") : "Your Heroes"}
          </h2>
          <button
            type="button"
            className="ghost modal-close"
            onClick={onClose}
            aria-label="Close"
          >
            ✕
          </button>
        </header>

        {saveError ? (
          <p className="empty-state" role="alert">{saveError}</p>
        ) : null}

        {editing === null ? (
          <>
            <div className="modal-scroll scroll-area">
              {validRoster.length === 0 ? (
                <p className="empty-state">No heroes yet — forge your first.</p>
              ) : (
                <ul className="roster-list">
                  {validRoster.map((character) => {
                    const levels = character.progression.classes.reduce(
                      (total, entry) => total + entry.level,
                      0,
                    );
                    const classes = character.progression.classes
                      .map((entry) => readableSlug(entry.class_slug))
                      .join(" / ");
                    return (
                      <li
                        key={character.id}
                        className={`roster-row ${character.id === activeId ? "active" : ""}`}
                      >
                        <button
                          type="button"
                          className="roster-main"
                          onClick={() => onSelect(character.id)}
                          title={
                            character.id === activeId
                              ? "At the table"
                              : "Bring to the table"
                          }
                        >
                          <span className="roster-initial">
                            {character.identity.name.charAt(0).toUpperCase() ||
                              "?"}
                          </span>
                          <span className="roster-text">
                            <span className="roster-name">
                              {character.identity.name}
                            </span>
                            <span className="roster-sub">
                              Level {levels} ·{" "}
                              {readableSlug(character.identity.species_slug)}{" "}
                              {classes}
                            </span>
                          </span>
                          {character.id === activeId ? (
                            <span className="roster-active-tag">
                              At the table
                            </span>
                          ) : null}
                        </button>
                        <button
                          type="button"
                          className="ghost"
                          onClick={() => startEdit(character)}
                          title="Edit"
                        >
                          ✎
                        </button>
                        <button
                          type="button"
                          className="ghost roster-delete"
                          onClick={() => void handleDelete(character.id)}
                          title="Retire this hero"
                        >
                          🗑
                        </button>
                      </li>
                    );
                  })}
                </ul>
              )}
            </div>
            <footer className="modal-actions">
              <span className="roster-count">
                {validRoster.length}{" "}
                {validRoster.length === 1 ? "hero" : "heroes"}
              </span>
              <button
                type="button"
                className="button"
                onClick={() => startEdit(newCharacter())}
              >
                Forge New Hero
              </button>
            </footer>
          </>
        ) : (
          <div className="modal-scroll scroll-area">
            <CharacterEditor
              initialCharacter={editing}
              existing={isExisting}
              onCancel={() => setEditing(null)}
              onSave={(character) => {
                void handleSave(character);
              }}
            />
          </div>
        )}
      </div>
    </div>
  );
}
