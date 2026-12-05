import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { createSession, getIntelStatus, getWorldEntities, listMessages, updateMessage } from './lib/api'
import { openSessionSocket, type SessionSocket } from './lib/ws'
import { appendToken } from './lib/streaming'
import { isCanon } from './lib/corrections'
import { CharacterCreator } from './components/CharacterCreator'
import { CharacterPanel } from './components/CharacterPanel'
import { Composer } from './components/Composer'
import { CombatTracker } from './components/CombatTracker'
import { CampaignExplorer } from './components/CampaignExplorer'
import { DiaryModal } from './components/DiaryModal'
import { FeatureModal, type FeatureKey } from './components/FeatureModal'
import { WorldBuilderModal } from './components/WorldBuilderModal';
import { NarrativeLog } from './components/NarrativeLog'
import { SceneBar } from './components/SceneBar'
import { loadActiveId, loadRoster, removeCharacter, resolveActive, saveActiveId, saveRoster, sendableHero, upsertCharacter } from './lib/roster'
import { loadNarrativeOnly, saveNarrativeOnly } from './lib/preferences'
import type { Character } from './lib/character'
import type { MenuAction } from './components/Menu'
import type { Message, WsEvent, WorldEntity } from './types'
import { submitManualWorldPin, type ManualWorldPinDraft } from './lib/manualWorldPin'

const SESSION_STORAGE_KEY = 'vox.session_id'

function byNewest(messages: Message[]): Message[] {
  return [...messages].sort((a, b) => a.created_at.localeCompare(b.created_at))
}

function upsertMessage(messages: Message[], nextMessage: Message): Message[] {
  const index = messages.findIndex((entry) => entry.id === nextMessage.id)
  if (index === -1) {
    return byNewest([...messages, nextMessage])
  }
  const clone = [...messages]
  clone[index] = nextMessage
  return byNewest(clone)
}

function App() {
  const [sessionId, setSessionId] = useState<string>('')
  const [messages, setMessages] = useState<Message[]>([])
  const [entities, setEntities] = useState<WorldEntity[]>([])
  const [draft, setDraft] = useState<string>('')
  const [socketStatus, setSocketStatus] = useState<'connecting' | 'open' | 'closed'>('connecting')
  const [queuePosition, setQueuePosition] = useState<number | null>(null)
  const [eta, setEta] = useState<number | null>(null)
  const [modelLoaded, setModelLoaded] = useState<boolean>(false)
  const [errorText, setErrorText] = useState<string>('')
  const [isSending, setIsSending] = useState<boolean>(false)
  const [activeFeature, setActiveFeature] = useState<FeatureKey | null>(null)
  const [worldBuilderOpen, setWorldBuilderOpen] = useState(false);
  const [focusEntityId, setFocusEntityId] = useState<string | null>(null)
  const [selectedEntityId, setSelectedEntityId] = useState<string | null>(null)
  const [diaryOpen, setDiaryOpen] = useState<boolean>(false)
  const [creatorOpen, setCreatorOpen] = useState<boolean>(false)
  const [roster, setRoster] = useState<Character[]>(() => loadRoster())
  const [activeCharacterId, setActiveCharacterId] = useState<string | null>(() => loadActiveId())
  const [narrativeOnly, setNarrativeOnly] = useState<boolean>(() => loadNarrativeOnly())
  const [activeMessageId, setActiveMessageId] = useState<string | null>(null)
  const [combatRequested, setCombatRequested] = useState(false)
  const [combatActive, setCombatActive] = useState(false)
  const combatActiveRef = useRef(false)
  const socketRef = useRef<SessionSocket | null>(null)
  const manualPinInFlightRef = useRef(false)

  const character = resolveActive(roster, activeCharacterId)
  const hasCharacter = sendableHero(roster, activeCharacterId) !== null
  const combatVisible = combatActive || combatRequested

  const handleCombatActive = useCallback((active: boolean) => {
    if (!active && combatActiveRef.current) {
      setCombatRequested(false)
    }
    combatActiveRef.current = active
    setCombatActive(active)
  }, [])

  const handleManualPin = useCallback(async (draft: ManualWorldPinDraft): Promise<void> => {
    if (!sessionId) throw new Error('Create or restore a session before pinning')
    if (manualPinInFlightRef.current) throw new Error('A world pin is already in progress')

    manualPinInFlightRef.current = true
    try {
      const created = await submitManualWorldPin({ ...draft, session_id: sessionId })
      setEntities((existing) => [created, ...existing])
    } catch (error) {
      throw error instanceof Error ? error : new Error('Failed to pin selected text')
    } finally {
      manualPinInFlightRef.current = false
    }
  }, [sessionId])

  const handleOpenEntityInWorldBuilder = useCallback((entityId: string) => {
    const matched = entities.find((entity) => entity.id === entityId)
    if (!matched || matched.status === 'rejected') return
    setSelectedEntityId(entityId)
    setFocusEntityId(entityId)
    setWorldBuilderOpen(true)
  }, [entities])

  const canSend = useMemo(
    () => socketStatus === 'open' && draft.trim().length > 0 && !isSending,
    [socketStatus, draft, isSending],
  )

  // Bootstrap: intel status, then restore the stored session or create a new one.
  useEffect(() => {
    let mounted = true

    const start = async () => {
      try {
        const intel = await getIntelStatus()
        if (!mounted) return
        setModelLoaded(intel.model_loaded)
        setQueuePosition(intel.queue_position)
        setEta(intel.estimated_wait_seconds)

        const storedId = localStorage.getItem(SESSION_STORAGE_KEY)
        if (storedId) {
          try {
            await listMessages(storedId) // 404 -> fall through to a new session
            if (!mounted) return
            setSessionId(storedId)
            return
          } catch {
            localStorage.removeItem(SESSION_STORAGE_KEY)
          }
        }

        const session = await createSession(sendableHero(roster, activeCharacterId))
        if (!mounted) return
        localStorage.setItem(SESSION_STORAGE_KEY, session.session_id)
        setSessionId(session.session_id)
      } catch (error) {
        if (!mounted) return
        setErrorText(error instanceof Error ? error.message : 'Failed to reach the backend')
        setSocketStatus('closed')
      }
    }

    void start()
    return () => {
      mounted = false
    }
  }, [])

  // Connect the socket and load history whenever the session changes.
  useEffect(() => {
    if (!sessionId) return
    let mounted = true
    setCombatRequested(false)
    combatActiveRef.current = false
    setCombatActive(false)
    setSocketStatus('connecting')
    setEntities([])

    const load = async () => {
      try {
        const messageList = await listMessages(sessionId)
        if (!mounted) return
        setMessages(byNewest(messageList.messages))
      } catch (error) {
        if (!mounted) return
        setErrorText(error instanceof Error ? error.message : 'Failed to load messages')
      }
    }
    // Entity marks are decoration: on failure keep the current list, no banner, no log.
    const loadEntities = async () => {
      try {
        const result = await getWorldEntities(sessionId)
        if (mounted) setEntities(result.entities)
      } catch {
        // Keep the current list; the log renders plain text for unknown names.
      }
    }
    void load()
    void loadEntities()

    const socket = openSessionSocket(sessionId, {
      onOpen: () => mounted && setSocketStatus('open'),
      onClose: () => {
        if (!mounted) return
        setSocketStatus('closed')
        setIsSending(false)
      },
      onError: (message) => {
        if (!mounted) return
        setErrorText(message)
        setIsSending(false)
      },
      onEvent: (event: WsEvent) => {
        if (!mounted) return
        if (event.type === 'snapshot') {
          setMessages(byNewest(event.entries))
        } else if (event.type === 'entry') {
          setMessages((existing) => upsertMessage(existing, event.entry))
          if (event.entry.role === 'user') setActiveMessageId(event.entry.id)
        } else if (event.type === 'token') {
          setMessages((existing) => {
            const pendingId = `pending:${event.message_id}`
            const pending = existing.find((entry) => entry.id === pendingId)
            const content = appendToken(
              { [event.message_id]: pending?.content ?? '' },
              event.message_id,
              event.content,
            )[event.message_id]
            const next: Message = pending
              ? { ...pending, content }
              : {
                  id: pendingId,
                  client_message_id: null,
                  role: 'assistant',
                  content,
                  status: 'running',
                  canon: true,
                  meta: { reply_to: event.message_id },
                  created_at: new Date().toISOString(),
                  updated_at: new Date().toISOString(),
                }
            return upsertMessage(existing, next)
          })
        } else if (event.type === 'status') {
          setQueuePosition(event.queue_position)
          setEta(event.estimated_wait_seconds)
        } else if (event.type === 'done') {
          setMessages((existing) =>
            existing.filter((entry) => entry.id !== `pending:${event.message_id}`),
          )
          // The server never pushes the user message's own status flip; apply it locally.
          setMessages((existing) =>
            existing.map((m) =>
              m.id === event.message_id ? { ...m, status: 'completed' } : m,
            ),
          )
          setIsSending(false)
          void loadEntities()
        } else if (event.type === 'error') {
          setErrorText(event.message)
          if (event.message_id) {
            setMessages((existing) =>
              existing.filter((entry) => entry.id !== `pending:${event.message_id}`),
            )
          }
          setIsSending(false)
        } else if (event.type === 'cancelled') {
          setMessages((existing) =>
            existing.filter((entry) => entry.id !== `pending:${event.message_id}`),
          )
          setIsSending(false)
        }
      },
    })
    socketRef.current = socket

    return () => {
      mounted = false
      socketRef.current = null
      socket.close()
    }
  }, [sessionId])

  const sendText = useCallback(
    (text: string) => {
      const trimmed = text.trim()
      if (!trimmed || !socketRef.current || socketStatus !== 'open' || isSending) return
      setErrorText('')
      setIsSending(true)
      socketRef.current.sendUserMessage(trimmed, crypto.randomUUID(), narrativeOnly)
    },
    [socketStatus, isSending, narrativeOnly],
  )

  const submitDraft = useCallback(() => {
    sendText(draft)
    setDraft('')
  }, [sendText, draft])

  const changeMessage = async (message: Message, changes: { content?: string; canon?: boolean }) => {
    if (!sessionId) return
    try {
      const updated = await updateMessage(sessionId, message.id, changes)
      setMessages((existing) => upsertMessage(existing, updated))
    } catch (error) {
      setErrorText(error instanceof Error ? error.message : 'Failed to update the message')
    }
  }

  const toggleCanon = (message: Message) => changeMessage(message, { canon: !isCanon(message) })

  const editMessage = (message: Message, text: string) => changeMessage(message, { content: text })

  const regenerate = (message: Message) => {
    if (!socketRef.current || socketStatus !== 'open') return
    setErrorText('')
    setIsSending(true)
    socketRef.current.sendRegenerate(message.id)
  }

  const startNewSession = async (hero: Character | null = sendableHero(roster, activeCharacterId)) => {
    try {
      setErrorText('')
      setMessages([])
      const session = await createSession(hero)
      localStorage.setItem(SESSION_STORAGE_KEY, session.session_id)
      setSessionId(session.session_id)
    } catch (error) {
      setErrorText(error instanceof Error ? error.message : 'Failed to create a session')
    }
  }

  const handleMenuAction = (action: MenuAction) => {
    if (action === 'new-tale') {
      void startNewSession()
      return
    }
    if (action === 'copy-session') {
      return // handled inside the menu itself
    }
    if (action === 'game-diary') {
      setDiaryOpen(true)
      return
    }
    if (action === 'character-builder') {
      setCreatorOpen(true)
      return
    }
    if (action === 'world-builder') {
      setWorldBuilderOpen(true)
      return
    }
    setActiveFeature(action)
  }

  // ADR-0008 D3: a hero change at the table starts a new tale, after a confirm.
  const handleSaveCharacter = (next: Character) => {
    const nextRoster = upsertCharacter(roster, next)
    saveRoster(nextRoster)
    setRoster(nextRoster)
    const saved = nextRoster.find((c) => c.id === next.id) ?? next
    if (saved.id === character.id) {
      saveActiveId(saved.id)
      setActiveCharacterId(saved.id)
      return
    }
    if (!window.confirm(`Start a new tale with ${saved.name}?`)) return
    saveActiveId(saved.id)
    setActiveCharacterId(saved.id)
    void startNewSession(saved)
  }

  const handleSelectCharacter = (id: string) => {
    if (id === character.id) return
    const target = roster.find((c) => c.id === id)
    if (!target || !window.confirm(`Start a new tale with ${target.name}?`)) return
    saveActiveId(id)
    setActiveCharacterId(id)
    void startNewSession(target)
  }

  const handleDeleteCharacter = (id: string) => {
    const nextRoster = removeCharacter(roster, id)
    if (id !== character.id) {
      saveRoster(nextRoster)
      setRoster(nextRoster)
      return
    }
    const question = 'Start a new tale without a hero?'
    if (!window.confirm(question)) return
    saveRoster(nextRoster)
    setRoster(nextRoster)
    saveActiveId(null)
    setActiveCharacterId(null)
    void startNewSession(null)
  }

  const askStatus = () => {
    if (socketStatus === 'open') socketRef.current?.sendStatus()
    void getIntelStatus()
      .then((intel) => {
        setModelLoaded(intel.model_loaded)
        setQueuePosition(intel.queue_position)
        setEta(intel.estimated_wait_seconds)
      })
      .catch(() => undefined)
  }

  const cancelActive = () => {
    if (activeMessageId && socketStatus === 'open') {
      socketRef.current?.sendCancel(activeMessageId)
    }
  }

  const updateCharacterFromCombat = (hpCurrent: number, conditions: string[]) => {
    setRoster((current) => {
      const next = current.map((entry) =>
        entry.id === character.id ? { ...entry, hpCurrent, conditions } : entry,
      )
      saveRoster(next)
      return next
    })
  }

  return (
    <main className="playboard">
      <SceneBar
        sessionId={sessionId}
        socketStatus={socketStatus}
        modelLoaded={modelLoaded}
        queuePosition={queuePosition}
        eta={eta}
        onMenuAction={handleMenuAction}
        onRefreshStatus={askStatus}
        onCancel={cancelActive}
      />

      <div className="board-grid">
        <section
          id="game-table"
          className="panel thread"
          aria-label="Game Table"
        >
          <h2>Game Table</h2>
          <label className="narrative-only-toggle">
            <input
              type="checkbox"
              checked={narrativeOnly}
              onChange={(event) => {
                const next = event.target.checked
                setNarrativeOnly(next)
                saveNarrativeOnly(next)
              }}
            />
            Narrative only
          </label>
          <NarrativeLog
            messages={messages}
            entities={entities}
            isSending={isSending}
            narrativeOnly={narrativeOnly}
            sessionId={sessionId}
            onManualPin={handleManualPin}
            onOpenEntityInWorldBuilder={handleOpenEntityInWorldBuilder}
            onToggleCanon={toggleCanon}
            onEdit={editMessage}
            onRegenerate={regenerate}
          />
        </section>

        <CharacterPanel character={character} />

        <aside
          id="game-tools"
          className="panel right-rail"
          aria-label="Game Tools"
        >
          <h2>Game Tools</h2>
          <div className="game-tools-workspace">
            <div
              id="campaign-explorer-controller"
              className="campaign-explorer-controller"
              hidden={combatVisible}
            >
              <CampaignExplorer
                entities={entities}
                sessionId={sessionId}
                selectedEntityId={selectedEntityId}
                onEntitySelect={(entityId) => {
                  setSelectedEntityId(entityId)
                  if (!entityId) return
                  setFocusEntityId(entityId)
                  setWorldBuilderOpen(true)
                }}
                onCombatOpen={() => {
                  if (!combatActive) setCombatRequested(true)
                }}
              />
            </div>
            <div className="combat-workspace" hidden={!combatVisible}>
              <nav className="combat-breadcrumb" aria-label="Workspace breadcrumb">
                <span>Campaign Explorer</span>
                <span aria-hidden="true"> / </span>
                <strong>Combat</strong>
                {combatRequested && !combatActive ? (
                  <button
                    type="button"
                    className="combat-back"
                    aria-label="Back to Campaign Explorer"
                    onClick={() => setCombatRequested(false)}
                  >
                    Back to Campaign Explorer
                  </button>
                ) : null}
              </nav>
              <CombatTracker
                sessionId={sessionId}
                character={character}
                hasCharacter={hasCharacter}
                onError={setErrorText}
                onCharacterUpdate={updateCharacterFromCombat}
                onActiveChange={handleCombatActive}
              />
            </div>
          </div>
        </aside>
      </div>

      {errorText ? <p className="error-banner">{errorText}</p> : null}

      <Composer draft={draft} onDraftChange={setDraft} onSubmit={submitDraft} canSend={canSend} />

      <FeatureModal
        feature={activeFeature}
        onClose={() => setActiveFeature(null)}
      />

      <DiaryModal
        open={diaryOpen}
        messages={messages}
        sessionId={sessionId}
        onClose={() => setDiaryOpen(false)}
      />
      <WorldBuilderModal
        open={worldBuilderOpen}
        sessionId={sessionId}
        entities={entities}
        focusEntityId={focusEntityId}
        onFocusCleared={() => setFocusEntityId(null)}
        onClose={() => setWorldBuilderOpen(false)}
        onEntitiesChange={setEntities}
      />
      <CharacterCreator
        open={creatorOpen}
        roster={roster}
        activeId={character.id}
        onSave={handleSaveCharacter}
        onSelect={handleSelectCharacter}
        onDelete={handleDeleteCharacter}
        onClose={() => setCreatorOpen(false)}
      />
    </main>
  )
}

export default App
