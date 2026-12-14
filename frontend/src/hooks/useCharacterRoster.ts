import { useCallback, useEffect, useMemo, useState } from "react";
import type { CharacterResp } from "../types";

export interface UseCharacterRosterOptions {
  rosterStorageKey?: string;
  activeIdStorageKey?: string;
  initialCharacters?: CharacterResp[];
}

export interface UseCharacterRosterResult {
  characters: CharacterResp[];
  activeCharacterId: string | null;
  activeCharacter: CharacterResp | null;
  selectCharacter: (id: string | null) => void;
  upsertCharacter: (character: CharacterResp) => void;
  removeCharacter: (id: string) => void;
  replaceRoster: (
    nextCharacters: CharacterResp[],
    nextActiveId?: string | null,
  ) => void;
}

const DEFAULT_ROSTER_KEY = "playboard.characterRoster.v1";
const DEFAULT_ACTIVE_ID_KEY = "playboard.activeCharacterId.v1";

function readStorageJson<T>(key: string, fallback: T): T {
  if (typeof window === "undefined" || !window.localStorage) {
    return fallback;
  }
  try {
    const raw = window.localStorage.getItem(key);
    return raw ? (JSON.parse(raw) as T) : fallback;
  } catch {
    return fallback;
  }
}

function writeStorageJson<T>(key: string, value: T): void {
  if (typeof window === "undefined" || !window.localStorage) {
    return;
  }
  try {
    if (value === null || value === undefined) {
      window.localStorage.removeItem(key);
    } else {
      window.localStorage.setItem(key, JSON.stringify(value));
    }
  } catch {
    // Ignore storage quota or private-mode errors
  }
}

export function useCharacterRoster({
  rosterStorageKey = DEFAULT_ROSTER_KEY,
  activeIdStorageKey = DEFAULT_ACTIVE_ID_KEY,
  initialCharacters = [],
}: UseCharacterRosterOptions = {}): UseCharacterRosterResult {
  const [characters, setCharacters] = useState<CharacterResp[]>(() =>
    readStorageJson<CharacterResp[]>(rosterStorageKey, initialCharacters),
  );

  const [activeCharacterId, setActiveCharacterId] = useState<string | null>(
    () => {
      const storedId = readStorageJson<string | null>(activeIdStorageKey, null);
      if (storedId && characters.some((c) => c.id === storedId)) {
        return storedId;
      }
      return characters[0]?.id ?? null;
    },
  );

  useEffect(() => {
    writeStorageJson(rosterStorageKey, characters);
  }, [rosterStorageKey, characters]);

  useEffect(() => {
    writeStorageJson(activeIdStorageKey, activeCharacterId);
  }, [activeIdStorageKey, activeCharacterId]);

  const activeCharacter = useMemo(
    () => characters.find((c) => c.id === activeCharacterId) ?? null,
    [characters, activeCharacterId],
  );

  const selectCharacter = useCallback((id: string | null) => {
    setActiveCharacterId(id);
  }, []);

  const upsertCharacter = useCallback((character: CharacterResp) => {
    setCharacters((prev) => {
      const index = prev.findIndex((c) => c.id === character.id);
      if (index === -1) {
        return [...prev, character];
      }
      const next = [...prev];
      next[index] = character;
      return next;
    });
    setActiveCharacterId((prevId) => prevId ?? character.id);
  }, []);

  const removeCharacter = useCallback((id: string) => {
    setCharacters((prev) => {
      const next = prev.filter((c) => c.id !== id);
      setActiveCharacterId((currentId) => {
        if (currentId !== id) {
          return currentId;
        }
        return next[0]?.id ?? null;
      });
      return next;
    });
  }, []);

  const replaceRoster = useCallback(
    (nextCharacters: CharacterResp[], nextActiveId?: string | null) => {
      setCharacters(nextCharacters);
      setActiveCharacterId((prevId) => {
        if (nextActiveId !== undefined) {
          return nextActiveId;
        }
        if (prevId && nextCharacters.some((c) => c.id === prevId)) {
          return prevId;
        }
        return nextCharacters[0]?.id ?? null;
      });
    },
    [],
  );

  return {
    characters,
    activeCharacterId,
    activeCharacter,
    selectCharacter,
    upsertCharacter,
    removeCharacter,
    replaceRoster,
  };
}
