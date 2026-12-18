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
  new URL(
    '../features/compendium-browser/components/CreatureNarrativePane.tsx',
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

  it('keeps the modal at full height with internal pane scrolling', () => {
    const source = css()

    expect(source).toMatch(
      /:global\(\.compendium-modal\)\s*\{[^}]*height:\s*calc\(100dvh/s,
    )
    expect(source).toMatch(
      /:global\(\.compendium-modal\)\s*\{[^}]*max-height:\s*calc\(100dvh/s,
    )
    expect(source).toMatch(
      /\.compendium\s*\{[^}]*display:\s*flex[^}]*height:\s*100%/s,
    )
    expect(source).toMatch(
      /\.compendiumLayout\s*\{[^}]*flex:\s*1[^}]*min-height:\s*0/s,
    )
    expect(source).toMatch(
      /@container\s+compendium\s+\(min-width:\s*40rem\)[\s\S]*\.compendiumNavigator[\s\S]*height:\s*100%[\s\S]*overflow-y:\s*auto/,
    )
    expect(source).toMatch(
      /@container\s+compendium\s+\(min-width:\s*40rem\)[\s\S]*\.compendiumDetail[\s\S]*overflow-y:\s*auto/,
    )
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

  it('EDITION-CSS-01 scopes the supplied semantic edition hooks locally', () => {
    const source = css()
    const owner = components()

    expect(source.trim().startsWith('@layer modules {')).toBe(true)
    expect(source.match(/@layer\s+modules\s*\{/g)).toHaveLength(1)
    expect(source).not.toContain('@import')
    expect(source).not.toMatch(/--[\w-]+\s*:/)
    expect(source).not.toContain('--primitive-')
    expect(owner).toContain('aria-label="Edition"')
    expect(owner).toContain('type="radio"')
    expect(source).toMatch(
      /\.compendiumDetail\s+fieldset\[aria-label=["']Edition["']\]/,
    )
    expect(source).toMatch(
      /\.compendiumDetail\s+fieldset\[aria-label=["']Edition["']\]\s+label/,
    )
  })

  it('EDITION-CSS-02 wraps edition targets with visible focus and selection', () => {
    const source = css()
    const control =
      String.raw`\.compendiumDetail\s+fieldset\[aria-label=["']Edition["']\]`

    expect(source).toMatch(
      new RegExp(
        `${control}\\s*\\{[^}]*min-inline-size:\\s*0[^}]*flex-wrap:\\s*wrap`,
        's',
      ),
    )
    expect(source).toMatch(
      new RegExp(`${control}\\s+label\\s*\\{[^}]*min-height:\\s*1\\.5rem`, 's'),
    )
    expect(source).toMatch(
      new RegExp(
        `${control}\\s+label:has\\(input:checked\\)\\s*\\{[^}]*` +
          'font-weight:\\s*var\\(--font-weight-(?:heading|strong)\\)',
        's',
      ),
    )
    expect(source).toMatch(
      new RegExp(
        `${control}\\s+label:has\\(input:checked\\)\\s*\\{[^}]*` +
          'border-(?:width|inline-start-width):',
        's',
      ),
    )
    expect(source).toMatch(
      new RegExp(
        `${control}\\s+label:has\\(input:focus-visible\\)\\s*\\{[^}]*outline:`,
        's',
      ),
    )
    expect(source).toMatch(
      /prefers-reduced-motion:\s*reduce[\s\S]*fieldset\[aria-label=["']Edition["']\]\s+label[\s\S]*transition:\s*none/,
    )
  })

  it('EDITION-CSS-03 preserves detail flow and overflow contracts', () => {
    const source = css()

    expect(source).toMatch(
      /\.compendiumDetail\s+fieldset\[aria-label=["']Edition["']\]\s*\{[^}]*position:\s*relative/,
    )
    expect(source).not.toMatch(
      /\.compendiumDetail\s+fieldset\[aria-label=["']Edition["']\]\s*\{[^}]*position:\s*(?:absolute|fixed)/s,
    )
    expect(source).toMatch(
      /\.compendiumDetail\s+fieldset\[aria-label=["']Edition["']\]\s*\{[^}]*max-width:\s*100%/,
    )
    expect(source).toMatch(/\.compendiumDetail\s*\{[^}]*overflow-y:\s*auto/s)
    expect(source).toMatch(
      /@container\s+compendium\s+\(min-width:\s*40rem\)[\s\S]*\.compendiumDetail[\s\S]*overflow-y:\s*auto/,
    )
    expect(source).toMatch(
      /@container\s+compendium\s+\(max-width:\s*39\.99rem\)/,
    )
  })

  it('NAR-CSS-01 keeps narrative styling in the creature module contract', () => {
    const source = css()
    const owner = components()
    const hooks = [
      'narrativePane',
      'narrativeState',
      'narrativeHeading',
      'narrativeProse',
      'narrativeMeta',
      'narrativeEvidence',
      'narrativePrompt',
      'narrativePromptMessages',
      'narrativePromptMessage',
    ]

    for (const hook of hooks) {
      expect(source).toContain(`.${hook}`)
      expect(owner).toMatch(
        new RegExp(`classes\\.${hook}\\b`),
      )
    }

    expect(source).not.toContain('@import')
    expect(source).not.toMatch(/--[\w-]+\s*:/)
    expect(source).not.toContain('--primitive-')
  })

  it('NAR-CSS-02 contains prose, evidence, provenance and prompts locally', () => {
    const source = css()

    for (const hook of [
      'narrativePane',
      'narrativeProse',
      'narrativeMeta',
      'narrativeEvidence',
      'narrativePromptMessages',
      'narrativePromptMessage',
    ]) {
      expect(source).toMatch(
        new RegExp(`\\.${hook}\\b[^}]*\\{[\\s\\S]*?\\b(?:overflow-wrap|word-break):`, 's'),
      )
    }

    expect(source).toMatch(
      /\.narrativeProse\s*\{[^}]*white-space:\s*pre-wrap[^}]*\}/s,
    )
    expect(source).toMatch(
      /\.narrativeEvidence\s*\{[^}]*overflow:\s*auto[^}]*white-space:\s*pre-wrap[^}]*\}/s,
    )
    expect(source).toMatch(
      /\.narrativePromptMessages\s*\{[^}]*max-height:[^}]*overflow:\s*auto[^}]*\}/s,
    )
    expect(source).toMatch(
      /@container\s+compendium[\s\S]*\.narrativeMeta[\s\S]*grid-template-columns/,
    )
  })

  it('NAR-CSS-03 distinguishes controls and live states without write styling', () => {
    const source = css()

    expect(source).toMatch(
      /\.narrativeHeading\s+strong\s*\{[^}]*border-radius:\s*var\(--radius-pill\)[^}]*\}/s,
    )
    expect(source).toMatch(
      /\.narrativeState\[role=["']status["']\]/,
    )
    expect(source).toMatch(
      /\.narrativeState\[role=["']alert["']\]/,
    )
    expect(source).toMatch(
      /\.narrativePrompt:focus-visible/,
    )
    expect(source).toMatch(
      /\.narrativePrompt\[aria-expanded=["']true["']\][^{]*::before/,
    )
    expect(source).toMatch(
      /prefers-reduced-motion:\s*reduce[\s\S]*\.narrativePrompt::before[\s\S]*transition:\s*none/,
    )
    expect(source).not.toMatch(
      /\.narrativePrompt\s*\{[^}]*\b(?:width|min-width):\s*100%/s,
    )
  })
})
