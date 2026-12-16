// @vitest-environment node
/// <reference types="node" />

import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'

const css = () => readFileSync(
  new URL('modules/ConsequenceTiles.module.css', import.meta.url),
  'utf8',
)

describe('consequence tile presentation', () => {
  it('owns responsive factual tile and catalog grids', () => {
    const source = css()

    expect(source).toContain('.consequence-selector')
    expect(source).toContain('[data-catalog-state="success"]')
    expect(source).toMatch(
      /grid-template-columns:\s*repeat\(auto-fit,\s*minmax\(min\(100%,\s*14rem\),\s*1fr\)\)/,
    )
    expect(source).toMatch(/@media \(max-width: 520px\)[\s\S]*grid-template-columns:\s*minmax\(0,\s*1fr\)/)
    expect(source).toContain('min-width: 0')
    expect(source).toContain('overflow-wrap: anywhere')
  })

  it('distinguishes selected, hover, focus, disabled and loading states', () => {
    const source = css()

    expect(source).toContain(':global(.consequence-tile)[aria-pressed="true"]')
    expect(source).toMatch(
      /:global\(\.consequence-tile\)\[aria-pressed="true"\]::(?:before|after)[\s\S]*content:\s*["']/
    )
    expect(source).toContain(':global(.consequence-tile):hover:enabled')
    expect(source).toContain(':global(.consequence-tile):focus-visible')
    expect(source).toContain(':global(.consequence-tile):disabled')
    expect(source).toContain('[data-catalog-state="loading"]')
    expect(source).toContain('prefers-reduced-motion: reduce')
  })

  it('keeps fact, summary and provenance hierarchy readable', () => {
    const source = css()

    for (const selector of [
      '.consequence-tile-label',
      '.consequence-tile-summary',
      '.consequence-tile-facts',
      '.consequence-tile-facts-label',
      '.consequence-tile-fact',
      '.consequence-tile-provenance',
    ]) {
      expect(source).toContain(selector)
    }
    expect(source).toMatch(/\.consequence-tile-label[\s\S]*font-family:\s*var\(--font-heading\)/)
    expect(source).toMatch(/\.consequence-tile-summary[\s\S]*line-height:/)
    expect(source).toMatch(/\.consequence-tile-provenance[\s\S]*font-family:\s*var\(--font-data\)/)
  })

  it('styles non-actionable empty, error and unavailable states explicitly', () => {
    const source = css()

    expect(source).toContain('[data-catalog-state="empty"]')
    expect(source).toContain('[data-catalog-state="error"]')
    expect(source).toContain('[data-catalog-state="unavailable"]')
    expect(source).toMatch(
      /\[data-catalog-state="unavailable"\][^{]*\{[^}]*border-style:\s*dashed/,
    )
    expect(source).not.toContain('!important')
    expect(source).not.toContain('@import')
  })

  it('preserves a concise summary hierarchy when printed', () => {
    const source = css()

    expect(source).toMatch(/@media print/)
    expect(source).toMatch(
      /@media print[\s\S]*\.consequence-selector[\s\S]*grid-template-columns:/,
    )
    expect(source).toMatch(
      /@media print[\s\S]*\.consequence-tile-provenance[\s\S]*display:\s*none/,
    )
  })
})
