// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, describe, expect, it, vi } from 'vitest'
import type { Background, ClassCatalogEntry, Creature, Rule, Species, Weapon } from '../../types'
import { Compendium } from './Compendium'
import { COMPENDIUM_DOMAINS } from './domainRegistry'

const api = vi.hoisted(() => ({
  getSpecies: vi.fn(),
  getClasses: vi.fn(),
  getWeapons: vi.fn(),
  getRules: vi.fn(),
  getCreatures: vi.fn(),
  getBackgrounds: vi.fn(),
}))

vi.mock('../../shared/lib/api', () => api)

const species: Species = {
  id: 'elf',
  name: 'Elf',
  edition: '5.5e',
  source: 'SRD',
  publisher: 'Publisher',
  third_party: false,
  creature_type: 'humanoid',
  description: 'A long-lived people.',
  character_creation_implications: 'Choose Fey Ancestry.',
}
const classEntry: ClassCatalogEntry = {
  id: 'fighter',
  name: 'Fighter',
  edition: '5.5e',
  source: 'SRD',
  publisher: 'Publisher',
  third_party: false,
  source_key: 'fighter',
  parent_id: null,
  facts: [{ kind: 'hit_die', value: 'D10', level: null }],
}
const weapon: Weapon = {
  id: 'longsword',
  name: 'Longsword',
  edition: '5.5e',
  third_party: false,
  damage_dice: '1d8',
  damage_type: 'slashing',
  properties: ['versatile'],
}
const rule: Rule = {
  id: 'grappled',
  name: 'Grappled',
  edition: '5.5e',
  source: 'SRD',
  publisher: 'Publisher',
  third_party: false,
  source_key: 'grappled',
  description: 'A grappled creature has speed zero.',
  vector: [],
}
const creature: Creature = {
  id: 'goblin',
  name: 'Goblin',
  edition: '5.5e',
  source: 'SRD',
  publisher: 'Publisher',
  third_party: false,
  source_key: 'goblin',
  size: 'Small',
  type: 'humanoid',
  alignment: 'neutral evil',
  armor_class: 15,
  armor_detail: 'leather armor',
  hit_points: 7,
  hit_dice: '2d6',
  speed: { walk: 30 },
  ability_scores: {
    strength: 8,
    dexterity: 14,
    constitution: 10,
    intelligence: 10,
    wisdom: 8,
    charisma: 8,
  },
  saving_throws: {},
  skill_bonuses: {},
  damage_vulnerabilities: '',
  damage_resistances: '',
  damage_immunities: '',
  condition_immunities: '',
  passive_perception: 9,
  senses: { darkvision: 60 },
  languages: 'Common, Goblin',
  cr: 0.25,
  experience_points: 50,
  traits: [],
  actions: [],
  bonus_actions: [],
  reactions: [],
  legendary_actions: [],
}
const background: Background = {
  id: 'temple-acolyte',
  source_key: 'acolyte',
  name: 'Acolyte',
  edition: '5.5e',
  source: 'SRD',
  publisher: 'Publisher',
  third_party: false,
  description: 'A temple attendant.',
  benefits: [{ name: 'Shelter', description: 'Find sanctuary.', type: 'feature' }],
}

afterEach(() => {
  cleanup()
  vi.clearAllMocks()
})

describe('compendium registry and lazy selection', () => {
  it('registers exactly six domains and loads only the selected catalog', async () => {
    expect(COMPENDIUM_DOMAINS.map(({ key }) => key)).toEqual([
      'species',
      'classes',
      'weapons',
      'rules',
      'creatures',
      'backgrounds',
    ])
    api.getWeapons.mockResolvedValue([weapon])

    render(<Compendium initialDomain="weapons" />)

    await screen.findByRole('heading', { name: 'Longsword' })
    expect(screen.getByText('Weapons')).toBeTruthy()
    expect(api.getWeapons).toHaveBeenCalledTimes(1)
    expect(api.getSpecies).not.toHaveBeenCalled()
    expect(api.getClasses).not.toHaveBeenCalled()
    expect(api.getRules).not.toHaveBeenCalled()
    expect(api.getCreatures).not.toHaveBeenCalled()
    expect(api.getBackgrounds).not.toHaveBeenCalled()
  })
})

describe('compendium presentation and states', () => {
  it('matches by a distinct id and by name without inventing source facts', async () => {
    api.getBackgrounds.mockResolvedValue([background])
    render(<Compendium initialDomain="backgrounds" />)
    await screen.findByRole('heading', { name: 'Acolyte' })

    expect(screen.getByText('A temple attendant.')).toBeTruthy()
    expect(screen.getByText('Shelter')).toBeTruthy()
    fireEvent.change(screen.getByRole('searchbox', { name: 'Search backgrounds' }), {
      target: { value: 'ACOLYTE' },
    })
    expect(screen.getByRole('heading', { name: 'Acolyte' })).toBeTruthy()

    fireEvent.change(screen.getByRole('searchbox', { name: 'Search backgrounds' }), {
      target: { value: 'TEMPLE-ACOLYTE' },
    })
    expect(screen.getByRole('heading', { name: 'Acolyte' })).toBeTruthy()

    fireEvent.change(screen.getByRole('searchbox', { name: 'Search backgrounds' }), {
      target: { value: 'missing' },
    })
    expect(screen.getByText('No backgrounds match.')).toBeTruthy()
  })

  it('distinguishes an empty catalog from filtered no-match results', async () => {
    api.getSpecies.mockResolvedValue([])
    render(<Compendium initialDomain="species" />)

    expect(await screen.findByText('No species available.')).toBeTruthy()
    expect(screen.queryByText('No species match.')).toBeNull()
  })

  it('shows loading, retries failures, and ignores stale domain requests', async () => {
    let resolveSpecies!: (value: Species[]) => void
    const speciesRequest = new Promise<Species[]>((resolve) => { resolveSpecies = resolve })
    api.getSpecies
      .mockReturnValueOnce(speciesRequest)
      .mockRejectedValueOnce(new Error('Catalog unavailable'))
    api.getClasses.mockResolvedValue([classEntry])

    render(<Compendium initialDomain="species" />)
    expect(screen.getByRole('status').textContent).toContain('Loading species')

    fireEvent.click(screen.getByRole('button', { name: 'Classes' }))
    await screen.findByRole('heading', { name: 'Fighter' })
    resolveSpecies([species])
    await waitFor(() => expect(screen.queryByRole('heading', { name: 'Elf' })).toBeNull())

    fireEvent.click(screen.getByRole('button', { name: 'Species' }))
    expect((await screen.findByRole('alert')).textContent).toContain('Catalog unavailable')
    api.getSpecies.mockResolvedValueOnce([species])
    fireEvent.click(screen.getByRole('button', { name: 'Retry' }))
    expect(await screen.findByRole('heading', { name: 'Elf' })).toBeTruthy()
  })

  it('does not render the previous catalog while a new domain loads', async () => {
    let resolveClasses!: (value: ClassCatalogEntry[]) => void
    const classesRequest = new Promise<ClassCatalogEntry[]>((resolve) => {
      resolveClasses = resolve
    })
    api.getSpecies.mockResolvedValue([species])
    api.getClasses.mockReturnValue(classesRequest)

    render(<Compendium initialDomain="species" />)
    expect(await screen.findByRole('heading', { name: 'Elf' })).toBeTruthy()

    fireEvent.click(screen.getByRole('button', { name: 'Classes' }))

    expect(screen.getByRole('status').textContent).toContain('Loading classes')
    expect(screen.queryByRole('heading', { name: 'Elf' })).toBeNull()

    resolveClasses([classEntry])
    expect(await screen.findByRole('heading', { name: 'Fighter' })).toBeTruthy()
  })

  it.each([
    ['classes', [classEntry], 'D10'],
    ['weapons', [weapon], '1d8'],
    ['rules', [rule], 'A grappled creature has speed zero.'],
    ['creatures', [creature], 'CR 0.25'],
  ] as const)('presents truthful %s fields', async (domain, entries, fact) => {
    api[domain === 'classes' ? 'getClasses' : `get${domain[0].toUpperCase()}${domain.slice(1)}` as keyof typeof api]
      .mockResolvedValue(entries)
    render(<Compendium initialDomain={domain} />)
    expect(await screen.findByText(new RegExp(fact.replace('.', '\\.')))).toBeTruthy()
  })
})
