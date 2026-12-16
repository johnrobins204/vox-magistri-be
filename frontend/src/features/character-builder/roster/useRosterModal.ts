import { useCallback, useEffect, useRef, useState } from 'react'
import {
  createCharacter,
  deleteCharacter,
  listCharacters,
  updateCharacter,
} from '../../../shared/lib/api'
import { isCharacter, newCharacter, type Character } from '../../../shared/lib/character'
import type { CharacterResp } from '../../../types'

interface UseRosterModalOptions {
  open: boolean
  onClose: () => void
  onCharacterSaved?: (character: Character) => void
  onCharacterDeleted?: (characterId: string) => void
  canManage: boolean
  initialCreate: boolean
}

export function useRosterModal({
  open,
  onClose,
  onCharacterSaved,
  onCharacterDeleted,
  canManage,
  initialCreate,
}: UseRosterModalOptions) {
  const [characters, setCharacters] = useState<CharacterResp[] | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [mutationError, setMutationError] = useState<string | null>(null)
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const [editing, setEditing] = useState<{ character: Character; existing: boolean } | null>(null)

  const requestId = useRef(0)
  const openRef = useRef(open)
  const loadedForOpen = useRef(false)
  const rowRefs = useRef(new Map<string, HTMLButtonElement>())
  const focusAfterInspection = useRef<string | null>(null)
  openRef.current = open

  const loadRoster = useCallback(async () => {
    const currentRequest = ++requestId.current
    setLoading(true)
    setError(null)
    setCharacters(null)
    setSelectedId(null)

    try {
      const response = await listCharacters()
      if (openRef.current && currentRequest === requestId.current) {
        setCharacters(response.characters)
        setLoading(false)
      }
    } catch (cause) {
      if (openRef.current && currentRequest === requestId.current) {
        setError(cause instanceof Error ? cause.message : 'Unable to load character roster')
        setLoading(false)
      }
    }
  }, [])

  useEffect(() => {
    if (!open) {
      loadedForOpen.current = false
      requestId.current += 1
      setCharacters(null)
      setLoading(false)
      setError(null)
      setMutationError(null)
      setSelectedId(null)
      setEditing(null)
      focusAfterInspection.current = null
      return
    }

    if (loadedForOpen.current) return
    loadedForOpen.current = true
    if (initialCreate && canManage) {
      setEditing({ character: newCharacter(), existing: false })
    }
    void loadRoster()
  }, [open, loadRoster, initialCreate, canManage])

  useEffect(() => {
    if (!open || editing !== null) return
    const onEscape = (event: KeyboardEvent) => {
      if (event.key !== 'Escape') return
      if (selectedId !== null) {
        focusAfterInspection.current = selectedId
        setSelectedId(null)
      } else {
        onClose()
      }
    }
    document.addEventListener('keydown', onEscape)
    return () => document.removeEventListener('keydown', onEscape)
  }, [open, selectedId, editing, onClose])

  useEffect(() => {
    if (selectedId !== null || focusAfterInspection.current === null) return
    rowRefs.current.get(focusAfterInspection.current)?.focus()
    focusAfterInspection.current = null
  }, [selectedId])

  const backToRoster = useCallback((id?: string) => {
    if (id) focusAfterInspection.current = id
    setSelectedId(null)
  }, [])

  const handlePersistCharacter = useCallback(async (draft: Character) => {
    if (!editing) return
    setMutationError(null)
    try {
      const saved = editing.existing
        ? await updateCharacter(draft.id, draft)
        : await createCharacter(draft)
      setCharacters((current) => {
        const list = current ?? []
        const exists = list.some((item) => item.id === saved.id)
        return exists
          ? list.map((item) => (item.id === saved.id ? saved : item))
          : [...list, saved].sort((a, b) => a.id.localeCompare(b.id))
      })
      setEditing(null)
      if (isCharacter(saved)) {
        onCharacterSaved?.(saved)
      }
    } catch (cause) {
      setMutationError(cause instanceof Error ? cause.message : 'Unable to save character')
    }
  }, [editing, onCharacterSaved])

  const handleRemoveCharacter = useCallback(async (candidate: CharacterResp) => {
    setMutationError(null)
    try {
      await deleteCharacter(candidate.id)
      setCharacters((current) =>
        current ? current.filter((item) => item.id !== candidate.id) : current,
      )
      if (selectedId === candidate.id) {
        setSelectedId(null)
      }
      onCharacterDeleted?.(candidate.id)
    } catch (cause) {
      setMutationError(cause instanceof Error ? cause.message : 'Unable to delete character')
    }
  }, [selectedId, onCharacterDeleted])

  return {
    characters,
    loading,
    error,
    mutationError,
    setMutationError,
    selectedId,
    setSelectedId,
    editing,
    setEditing,
    rowRefs,
    loadRoster,
    backToRoster,
    handlePersistCharacter,
    handleRemoveCharacter,
  }
}
