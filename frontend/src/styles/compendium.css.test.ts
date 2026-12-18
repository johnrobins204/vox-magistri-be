// @vitest-environment node
/// <reference types="node" />

import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'

const css = () => readFileSync(
  new URL('modules/Compendium.module.css', import.meta.url),
  'utf8',
)
const components = () => [
  new URL('../features/compendium-browser/Compendium.tsx', import.meta.url),
  new URL(
    '../features/compendium-browser/components/CompendiumNavigator.tsx',
    import.meta.url,
  ),
  new URL(
    '../features/compendium-browser/components/CompendiumDetail.tsx',
    import.meta.url,
  ),
].map((path) => readFileSync(path, 'utf8'))
  .join('\n')
  .replace(/\/\/.*$/gm, '')

describe('compendium navigator presentation', () => {
  it('CSS-NAV-01 keeps ownership in the modules layer', () => {
    const source = css()

    expect(source.trim().startsWith('@layer modules {')).toBe(true)
    expect(source.trim().endsWith('}')).toBe(true)
    expect(source.match(/@layer\s+modules\s*\{/g)).toHaveLength(1)
    expect(source).not.toContain('@import')
    expect(source).not.toMatch(/--[\w-]+\s*:/)
    expect(source).not.toContain('--primitive-')
    expect(source).not.toContain('.reference-browser')
  })

  it('CSS-NAV-02 defines and applies every navigator contract hook', () => {
    const source = css()
    const owner = components()
    const hooks = [
      'compendium',
      'compendiumHeader',
      'compendiumDomains',
      'compendiumDomain',
      'compendiumSearch',
      'compendiumStatus',
      'compendiumLayout',
      'compendiumNavigator',
      'compendiumGroup',
      'compendiumGroupToggle',
      'compendiumEntryList',
      'compendiumEntry',
      'compendiumEntrySummary',
      'compendiumDetail',
      'compendiumDetailPlaceholder',
      'compendiumDetailBack',
      'compendiumLoadingState',
      'compendiumErrorState',
    ]

    for (const hook of hooks) {
      expect(source).toContain(`.${hook}`)
      expect(owner).toMatch(
        new RegExp(`(?:styles|classes)\\.${hook}\\b`),
      )
    }

    expect(source).not.toContain('.compendiumResults')
    expect(owner).not.toContain('styles.compendiumResults')
  })

  it('CSS-NAV-03 provides container-query navigator and detail panes', () => {
    const source = css()

    expect(source).toMatch(
      /\.compendium\s*\{[^}]*container:\s*compendium\s*\/\s*inline-size/,
    )
    expect(source).toMatch(
      /\.compendium\s*\{[^}]*max-height:\s*(?:none|100%)/,
    )
    expect(source).toMatch(
      /@container\s+compendium\s+\(min-width:\s*40rem\)[\s\S]*\.compendiumLayout[\s\S]*grid-template-columns:\s*minmax\(14rem,\s*18rem\)\s+minmax\(0,\s*1fr\)/,
    )
    expect(source).toMatch(
      /@container\s+compendium\s+\(min-width:\s*40rem\)[\s\S]*\.compendiumNavigator[\s\S]*overflow-y:\s*auto/,
    )
    expect(source).toMatch(
      /@supports\s+\(container-type:\s*inline-size\)\s*\{[\s\S]*@container\s+compendium\s+\(max-width:\s*39\.99rem\)/,
    )
    expect(source).toMatch(
      /\.compendiumLayout\[data-pane=["']list["']\]\s*>\s*:last-child[\s\S]*display:\s*none/,
    )
    expect(source).toMatch(
      /\.compendiumLayout\[data-pane=["']detail["']\]\s*>\s*:first-child[\s\S]*display:\s*none/,
    )
    expect(source).toMatch(
      /\.compendiumDetailBack\s*\{[^}]*display:\s*none/,
    )
    expect(source).toMatch(
      /@container\s+compendium\s+\(max-width:\s*39\.99rem\)[\s\S]*\.compendiumDetailBack[\s\S]*display:\s*(?:inline-flex|flex)/,
    )
    expect(source).toMatch(/min-width:\s*0/)
    expect(source).toMatch(/overflow-wrap:\s*anywhere/)
  })

  it('CSS-NAV-04 exposes selection, expansion, focus and target states', () => {
    const source = css()

    expect(source).toMatch(
      /\.compendiumEntry\[aria-current=["']true["']\]\s*\{[^}]*border-inline-start:/s,
    )
    expect(source).toMatch(
      /\.compendiumEntry\[aria-current=["']true["']\]\s*\{[^}]*font-weight:\s*var\(--font-weight-(?:heading|strong)\)/s,
    )
    expect(source).toMatch(
      /\.compendiumGroupToggle\[aria-expanded\][\s\S]*::before/,
    )
    expect(source).toMatch(
      /\.compendiumGroupToggle\[aria-expanded=["']true["']\][\s\S]*::before/,
    )
    for (const hook of [
      'compendiumGroupToggle',
      'compendiumEntry',
      'compendiumDetailBack',
      'compendiumSearch',
    ]) {
      expect(source).toContain(`.${hook}:focus-visible`)
      expect(source).toMatch(
        new RegExp(`\\.${hook}[^{]*\\{[^}]*min-height:\\s*1\\.(?:5|75)rem`, 's'),
      )
    }
    expect(source).toMatch(/prefers-reduced-motion:\s*reduce/)
    expect(source).toMatch(
      /prefers-reduced-motion:\s*reduce[\s\S]*transition:\s*none/,
    )
  })
})
