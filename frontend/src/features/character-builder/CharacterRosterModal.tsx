import type { CharacterResp } from "../../types";
import { formatClassSummary, getTotalLevel } from "../../lib/character";
import { Modal } from "../../components/shared/ui/Modal";

export interface CharacterRosterModalProps {
  characters?: CharacterResp[];
  activeCharacterId?: string | null;
  onSelect?: (id: string) => void;
  onDelete?: (id: string) => void;
  onCreateNew?: () => void;
  onClose: () => void;
  open?: boolean;
}

export function CharacterRosterModal({
  characters = [],
  activeCharacterId = null,
  onSelect = () => {},
  onDelete = () => {},
  onCreateNew = () => {},
  onClose,
}: CharacterRosterModalProps) {
  return (
    <Modal
      title="Character Roster"
      size="md"
      className="character-roster-modal"
      headerActions={
        <button type="button" onClick={onCreateNew}>
          + New Character
        </button>
      }
      onClose={onClose}
    >
      {characters.length === 0 ? (
        <p>No saved characters yet. Create one to begin.</p>
      ) : (
        <ul className="character-roster-modal__list">
          {characters.map((character) => {
            const isActive = character.id === activeCharacterId;
            return (
              <li
                key={character.id}
                className={isActive ? "is-active" : undefined}
              >
                <div className="character-roster-modal__info">
                  <strong>{character.identity.name}</strong>
                  <span>
                    Level {getTotalLevel(character)} ·{" "}
                    {formatClassSummary(character)}
                  </span>
                </div>

                <div className="character-roster-modal__actions">
                  <button
                    type="button"
                    disabled={isActive}
                    onClick={() => {
                      onSelect(character.id);
                      onClose();
                    }}
                  >
                    {isActive ? "Active" : "Activate"}
                  </button>
                  <button
                    type="button"
                    aria-label={`Delete ${character.identity.name}`}
                    onClick={() => onDelete(character.id)}
                  >
                    Delete
                  </button>
                </div>
              </li>
            );
          })}
        </ul>
      )}
    </Modal>
  );
}

export default CharacterRosterModal;
