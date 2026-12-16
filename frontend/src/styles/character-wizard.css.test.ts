// @vitest-environment node
/// <reference types="node" />

import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'

const css = () => readFileSync(
  new URL('modules/CharacterWizardModal.module.css', import.meta.url),
  'utf8',
)
const component = () => readFileSync(
  new URL('../features/character-builder/editor/CharacterEditor.tsx', import.meta.url),
  'utf8',
)

describe('character wizard presentation', () => {
  it('owns wizard chrome, sheet grids and collections', () => {
    const source = css()

    for (const selector of [
      '.character-wizard',
      '.wizard-steps',
      '.wizard-step-fields',
      '.wizard-collection',
      '.wizard-collection-item',
      '.wizard-list',
      '.wizard-map',
    ]) {
      expect(source).toContain(selector)
    }
    expect(source).toMatch(/\.wizard-step-fields[\s\S]*grid-template-columns:/)
    expect(source).toMatch(/\.wizard-collection-item[\s\S]*min-width:\s*0/)
  })

  it('supports step-specific hooks, wrapping and local overflow', () => {
    const source = css()

    expect(component()).toContain('data-step={stepIndex}')
    expect(source).toContain('[data-step=')
    expect(source).toMatch(/overflow-wrap:\s*anywhere/)
    expect(source).toMatch(/overflow-x:\s*auto/)
    expect(source).not.toMatch(/style=/)
  })

  it('keeps wizard focus, disabled and reduced-motion presentation scoped', () => {
    const source = css()

    expect(source).toContain('[aria-current="step"]')
    expect(source).toContain(':global(.wizard-step-heading):focus-visible')
    expect(source).toContain(':disabled')
    expect(source).toContain('prefers-reduced-motion: reduce')
    expect(source).not.toContain('.consequence-tile')
  })

  it('reflows wizard and modal chrome without fixed-width overflow', () => {
    const source = css()

    expect(source).toMatch(/@media \(max-width: 760px\)[\s\S]*\.wizard-step-fields[\s\S]*grid-template-columns:\s*minmax\(0,\s*1fr\)/)
    expect(source).toMatch(/@media \(max-width: 760px\)[\s\S]*\.wizard-collection-item[\s\S]*grid-template-columns:\s*minmax\(0,\s*1fr\)/)
    expect(source).toMatch(/@media \(max-width: 520px\)[\s\S]*\.wizard-footer-actions/)
    expect(source).not.toMatch(
      /(?:^|\n)\s*\.(?:button|modal|form-field)(?:\s|[{,])/,
    )
    expect(source).not.toMatch(/!important/)
    expect(source).not.toContain('@import')
  })
})
