// @vitest-environment node
/// <reference types="node" />

import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'

const css = () => readFileSync(
  new URL('modules/Compendium.module.css', import.meta.url),
  'utf8',
)
const component = () => readFileSync(
  new URL('../features/compendium-browser/Compendium.tsx', import.meta.url),
  'utf8',
)

describe('compendium presentation', () => {
  it('COMP-CSS-01 gives Compendium one owner module', () => {
    const source = css()
    const owner = component()

    expect(source.trim().startsWith('@layer modules {')).toBe(true)
    expect(source.trim().endsWith('}')).toBe(true)
    expect(source.match(/@layer\s+modules\s*\{/g)).toHaveLength(1)
    expect(owner.match(
      /import\s+styles\s+from\s+["'][^"']*Compendium\.module\.css["']/g,
    )).toHaveLength(1)
    expect([...owner.matchAll(/["'][^"']+\.module\.css["']/g)]).toHaveLength(1)
  })

  it('COMP-CSS-02 uses only leftward dependencies', () => {
    const source = css()
    const customProperties = [...source.matchAll(/var\(\s*(--[\w-]+)/g)]
      .map((match) => match[1])

    expect(customProperties.length).toBeGreaterThan(0)
    expect(customProperties.filter((property) =>
      property.startsWith('--primitive-'),
    )).toEqual([])
    expect(source).not.toContain('@import')
    expect(source).not.toMatch(/\.module\.css/)
  })

  it('COMP-CSS-03 keeps responsive controls and visible states reachable', () => {
    const source = css()
    const owner = component()

    for (const hook of [
      'compendium',
      'compendiumHeader',
      'compendiumDomains',
      'compendiumDomain',
      'compendiumSearch',
      'compendiumResults',
      'compendiumLoadingState',
      'compendiumErrorState',
    ]) {
      expect(owner).toContain(`styles.${hook}`)
    }

    expect(source).toContain('.compendium')
    expect(source).toMatch(/\.compendiumDomains[\s\S]*flex-wrap:\s*wrap/)
    expect(source).toMatch(/\.compendiumResults[\s\S]*min-width:\s*0/)
    expect(source).toMatch(
      /\.compendiumResults[\s\S]*overflow-wrap:\s*anywhere/,
    )
    expect(source).toContain(
      '.compendiumDomain[aria-pressed="true"]',
    )
    expect(source).toContain('.compendiumDomain:focus-visible')
    expect(source).toContain('.compendiumSearch:focus-visible')
    expect(source).toContain('.compendiumLoadingState')
    expect(source).toContain('.compendiumErrorState')
    expect(source).toMatch(/@media \(max-width: 640px\)/)
    expect(source).toMatch(/prefers-reduced-motion:\s*reduce/)
  })
})
