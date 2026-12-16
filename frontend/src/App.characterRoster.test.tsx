// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { newCharacter, type Character } from './shared/lib/character'
import type { CharacterResp } from './types'
import App from './App'
import {
  commitTurnDraft,
  createSession,
  listCharacters,
  listMessages,
  openSession,
  startTurnDraft,
  updateMessage,
} from './shared/lib/api'
import { openSessionSocket } from './shared/lib/ws'

vi.mock('./shared/lib/api', () => ({
  createSession: vi.fn(),
  generateCampaignPrompt: vi.fn(),
  getIntelStatus: vi.fn(async () => ({
    model_loaded: true,
    queue_position: null,
    estimated_wait_seconds: null,
  })),
  getWorldEntities: vi.fn(async () => ({ entities: [] })),
  listCharacters: vi.fn(),
  listMessages: vi.fn(async () => ({ messages: [] })),
  openSession: vi.fn(),
  updateMessage: vi.fn(),
  startTurnDraft: vi.fn(),
  updateTurnDraft: vi.fn(),
  previewTurnDraft: vi.fn(),
  cancelTurnDraft: vi.fn(),
  restartTurnDraft: vi.fn(),
  commitTurnDraft: vi.fn(),
}))

vi.mock('./shared/lib/ws', () => ({
  openSessionSocket: vi.fn(() => ({
    close: vi.fn(),
    sendUserMessage: vi.fn(),
    sendRegenerate: vi.fn(),
    sendStatus: vi.fn(),
    sendCancel: vi.fn(),
  })),
}))

vi.mock('./features/character-builder/CharacterCreator', () => ({
  CharacterCreator: ({ open }: { open: boolean }) => (
    open ? <div role="dialog" aria-label="Character Builder">Builder</div> : null
  ),
}))
vi.mock('./features/combat', () => ({
  CombatTracker: ({
    onCharacterUpdate,
  }: {
    onCharacterUpdate: (hp: number, conditions: string[]) => void
  }) => (
    <button
      type="button"
      data-combat-tracker
      onClick={() => onCharacterUpdate(7, ['Prone'])}
    >
      Patch combat
    </button>
  ),
}))
vi.mock('./features/campaign-browser/CampaignExplorer', () => ({
  CampaignExplorer: ({ onCombatOpen }: { onCombatOpen: () => void }) => (
    <button type="button" onClick={onCombatOpen}>Open combat</button>
  ),
}))
vi.mock('./features/session', async () => {
  const actual = await vi.importActual<typeof import('./features/session')>('./features/session')
  return { ...actual, NarrativeLog: () => <div />, Composer: () => <div /> }
})
vi.mock('./features/diary-browser', () => ({ DiaryModal: () => null }))
vi.mock('./shared/shell/FeatureModal', () => ({ FeatureModal: () => null }))
vi.mock('./features/world-builder', () => ({ WorldBuilderModal: () => null }))
vi.mock('./shared/shell/AboutModal', () => ({ default: () => null, AboutModal: () => null }))
vi.mock('./features/campaign-browser/NewCampaignModal', () => ({
  NewCampaignModal: ({ open }: { open: boolean }) => (
    open ? <div data-new-campaign-open /> : null
  ),
}))

const activeHero: Character = {
  ...newCharacter(),
  id: 'active-hero',
  identity: {
    ...newCharacter().identity,
    name: 'Mira the Steady',
    species_slug: 'wood-elf',
  },
  progression: {
    ...newCharacter().progression,
    classes: [{
      updated_at: '2026-12-13T12:00:00Z',
      class_slug: 'ranger',
      subclass_slug: 'hunter',
      level: 4,
      hit_die_sides: 10,
      hit_dice_used: 1,
    }],
  },
  hit_points: { ...newCharacter().hit_points, current: 21, maximum: 28 },
  ac: 16,
  abilities: {
    ...newCharacter().abilities,
    strength: 12,
    dexterity: 18,
    constitution: 14,
    intelligence: 11,
    wisdom: 16,
    charisma: 10,
  },
  conditions: ['Blessed'],
}

function serverCharacter(id: string, name: string): CharacterResp {
  const timestamp = '2026-12-13T12:00:00Z'
  return {
    updated_at: timestamp,
    id,
    identity: {
      updated_at: timestamp,
      species_slug: 'elf',
      subspecies_slug: '',
      background_slug: 'sage',
      alignment: null,
      pronouns: 'they/them',
      name,
      age: '120',
      height: '',
      weight: '',
      eyes: 'silver',
      skin: '',
      hair: '',
      appearance: '',
      personality_traits: ['curious'],
      ideals: [],
      bonds: [],
      flaws: [],
      backstory: '',
    },
    proficiencies: {
      updated_at: timestamp,
      saving_throws: [],
      half_skills: [],
      skills: ['arcana'],
      expertise: [],
      armor: [],
      weapons: [],
      tools: [],
      languages: ['Common'],
    },
    hit_points: {
      updated_at: timestamp,
      current: 20,
      maximum: 24,
      temporary: 0,
      hit_dice_current: { d8: 2 },
      hit_dice_max: { d8: 4 },
      death_successes: 0,
      death_failures: 0,
    },
    ac: 15,
    abilities: {
      updated_at: timestamp,
      strength: 10,
      dexterity: 16,
      constitution: 14,
      intelligence: 13,
      wisdom: 12,
      charisma: 8,
    },
    conditions: [],
    treasure: {
      updated_at: timestamp,
      purse: { updated_at: timestamp, cp: 0, sp: 0, ep: 0, gp: 12, pp: 0 },
      valuables: [],
      coin_weight_divisor: 50,
    },
    notes: '',
    inventory: {
      updated_at: timestamp,
      equipment: {
        updated_at: timestamp,
        weapons: [],
        armor: [],
        wondrous_items: [],
        max_attuned_items: 3,
      },
      consumables: [],
      general_items: [],
      quest_items: [],
      containers: [],
    },
    mounts_and_vehicles: [],
    strongholds: [],
    ruleset: '5.5e',
    economy_profile: {
      updated_at: timestamp,
      combat_stats: {
        updated_at: timestamp,
        speed_walk: 30,
        speed_fly: 0,
        speed_swim: 0,
        speed_climb: 0,
        speed_burrow: 0,
        armor_class: 15,
        initiative_bonus: 0,
        passive_perception: 0,
        passive_investigation: 0,
        passive_insight: 0,
      },
      resources: { updated_at: timestamp, features: {}, inventory_charges: {} },
    },
    spellcasting: {
      updated_at: timestamp,
      spellcasting_ability: null,
      slots: {},
      pact_slots: null,
      spells: [],
      dc_bonus: 0,
      attack_bonus: 0,
    },
    progression: {
      updated_at: timestamp,
      classes: [],
      xp: 0,
      milestone_leveling: false,
      feats: [],
    },
    skills: {
      updated_at: timestamp,
      misc_skill_bonuses: {},
      misc_save_bonuses: {},
      passive_bonuses: {},
    },
  }
}

async function renderApp() {
  const container = document.createElement('div')
  document.body.appendChild(container)
  const root = createRoot(container)
  await act(async () => {
    root.render(<App />)
  })
  await act(async () => undefined)
  await act(async () => undefined)
  return { container, root }
}

async function chooseMenuItem(container: HTMLElement, label: string) {
  await act(async () => {
    container.querySelector<HTMLButtonElement>('.menu-trigger')?.click()
  })
  const item = Array.from(container.querySelectorAll<HTMLButtonElement>('[role="menuitem"]'))
    .find((button) => button.textContent?.includes(label))
  expect(item, `menu item ${label}`).toBeDefined()
  await act(async () => item!.click())
}

describe('App character roster integration', () => {
  let container: HTMLDivElement
  let root: Root

  beforeEach(() => {
    localStorage.clear()
    localStorage.setItem('vox.session_id', 'restored-session')
    localStorage.setItem('vox.characters', JSON.stringify([activeHero]))
    localStorage.setItem('vox.active_character', activeHero.id)
    vi.clearAllMocks()
    vi.mocked(listMessages).mockResolvedValue({ messages: [] })
    vi.mocked(listCharacters).mockResolvedValue({
      characters: [serverCharacter('arbitrary-hero', 'Nera')],
    })
  })

  afterEach(() => {
    act(() => root.unmount())
    container.remove()
    vi.restoreAllMocks()
  })

  it('opens and closes an independent read-only roster without changing restored play state', async () => {
    ;({ container, root } = await renderApp())
    await act(async () => {
      Array.from(container.querySelectorAll<HTMLButtonElement>('button'))
        .find((button) => button.textContent === 'Open combat')!
        .click()
    })

    const zonesBefore = Array.from(container.querySelectorAll('#game-table, #hero-party, #game-tools'))
      .map((element) => element.id)
    const combatBefore = container.querySelector<HTMLElement>('.combat-workspace')?.hidden
    const explorerBefore = container.querySelector<HTMLElement>('.campaign-explorer-controller')?.hidden

    await chooseMenuItem(container, 'Character Roster')

    expect(container.querySelectorAll('[role="dialog"]')).toHaveLength(1)
    expect(container.querySelector('[aria-label="Character Roster"]')).not.toBeNull()
    expect(container.querySelector('[aria-label="Character Builder"]')).toBeNull()
    expect(container.querySelector('#hero-party')?.textContent).toContain(activeHero.identity.name)
    expect(localStorage.getItem('vox.active_character')).toBe(activeHero.id)
    expect(Array.from(container.querySelectorAll('#game-table, #hero-party, #game-tools'))
      .map((element) => element.id)).toEqual(zonesBefore)
    expect(container.querySelector<HTMLElement>('.combat-workspace')?.hidden).toBe(combatBefore)
    expect(container.querySelector<HTMLElement>('.campaign-explorer-controller')?.hidden).toBe(explorerBefore)

    await act(async () => container.querySelector<HTMLButtonElement>('[aria-label="Close"]')!.click())
    expect(container.querySelector('[aria-label="Character Roster"]')).toBeNull()
    expect(container.querySelector('#hero-party')?.textContent).toContain(activeHero.identity.name)

    await chooseMenuItem(container, 'Character Builder')
    expect(container.querySelector('[aria-label="Character Builder"]')).not.toBeNull()
  })

  it('uses only list reads while selecting, retrying, returning, and closing', async () => {
    vi.mocked(listCharacters)
      .mockRejectedValueOnce(new Error('Roster unavailable'))
      .mockResolvedValueOnce({ characters: [
        serverCharacter('arbitrary-hero', 'Nera'),
        serverCharacter('other-hero', 'Tarin'),
      ] })
    ;({ container, root } = await renderApp())

    const storageGet = vi.spyOn(Storage.prototype, 'getItem')
    const storageSet = vi.spyOn(Storage.prototype, 'setItem')
    const storageRemove = vi.spyOn(Storage.prototype, 'removeItem')
    const confirm = vi.spyOn(window, 'confirm')
    const baselineMessages = vi.mocked(listMessages).mock.calls.length
    const baselineSockets = vi.mocked(openSessionSocket).mock.calls.length
    const socket = vi.mocked(openSessionSocket).mock.results[0]?.value

    await chooseMenuItem(container, 'Character Roster')
    expect(container.querySelector('[role="alert"]')?.textContent).toContain('Roster unavailable')
    await act(async () => {
      Array.from(container.querySelectorAll<HTMLButtonElement>('button'))
        .find((button) => button.textContent === 'Retry')!
        .click()
    })

    await act(async () => {
      container.querySelector<HTMLButtonElement>('[aria-label="Inspect Nera (arbitrary-hero)"]')!.click()
    })
    expect(container.querySelector('[data-character-details]')?.textContent).toContain('arbitrary-hero')
    await act(async () => {
      Array.from(container.querySelectorAll<HTMLButtonElement>('button'))
        .find((button) => button.textContent === 'Back to roster')!
        .click()
    })
    await act(async () => container.querySelector<HTMLButtonElement>('[aria-label="Close"]')!.click())

    expect(listCharacters).toHaveBeenCalledTimes(2)
    for (const call of vi.mocked(listCharacters).mock.calls) {
      expect(call).toEqual([])
    }
    expect(vi.mocked(listMessages)).toHaveBeenCalledTimes(baselineMessages)
    expect(vi.mocked(openSessionSocket)).toHaveBeenCalledTimes(baselineSockets)
    expect(createSession).not.toHaveBeenCalled()
    expect(openSession).not.toHaveBeenCalled()
    expect(updateMessage).not.toHaveBeenCalled()
    expect(startTurnDraft).not.toHaveBeenCalled()
    expect(commitTurnDraft).not.toHaveBeenCalled()
    expect(socket.sendUserMessage).not.toHaveBeenCalled()
    expect(socket.sendRegenerate).not.toHaveBeenCalled()
    expect(socket.sendCancel).not.toHaveBeenCalled()
    expect(storageGet).not.toHaveBeenCalled()
    expect(storageSet).not.toHaveBeenCalled()
    expect(storageRemove).not.toHaveBeenCalled()
    expect(confirm).not.toHaveBeenCalled()
    expect(container.querySelector('[data-new-campaign-open]')).toBeNull()
    expect(container.querySelector('[aria-label="Character Builder"]')).toBeNull()
    expect(container.querySelector('#hero-party')?.textContent).toContain(activeHero.identity.name)
  })

  it('patches only nested combat HP and conditions while retaining the canonical record', async () => {
    ;({ container, root } = await renderApp())

    await act(async () => {
      container.querySelector<HTMLButtonElement>('[data-combat-tracker]')?.click()
    })

    const stored = JSON.parse(localStorage.getItem('vox.characters')!)
    expect(stored).toHaveLength(1)
    expect(stored[0].hit_points).toEqual({ ...activeHero.hit_points, current: 7 })
    expect(stored[0].conditions).toEqual(['Prone'])
    expect(stored[0].identity).toEqual(activeHero.identity)
    expect(stored[0].progression).toEqual(activeHero.progression)
  })
})
