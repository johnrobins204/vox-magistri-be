/// <reference types="node" />

import { readFileSync } from 'node:fs'
import { describe, expect, it } from 'vitest'

function css(relativePath: string): string {
  return readFileSync(new URL(relativePath, import.meta.url), 'utf8')
}

function expectBefore(source: string, first: string, second: string): void {
  expect(source.indexOf(first), `${first} should remain before ${second}`).toBeGreaterThan(-1)
  expect(source.indexOf(second)).toBeGreaterThan(source.indexOf(first))
}

describe('confirmed CSS cascade repairs', () => {
  it('keeps lower-specificity selectors and state overrides in deterministic order', () => {
    const baseCss = css('base.css')
    const responsiveCss = css('responsive.css')
    const primitivesCss = css('primitives.css')
    const playboardCss = css('playboard.css')
    const combatCss = css('components/combat.css')
    const menuCss = css('components/menu.css')
    const bubbleCss = css('components/narrative-log.bubble.css')
    const rosterCss = css('components/roster.css')

    expect(baseCss).toContain(':where(#root)')
    expect(responsiveCss).toContain(':where(#root)')
    expect(primitivesCss).toContain('.ghost:hover:enabled')
    expect(playboardCss).toContain('.game-tabs :where([role="tab"])::after')
    expect(playboardCss).toContain(
      '.game-tabs :where([role="tab"][aria-selected="true"])::after',
    )
    expectBefore(primitivesCss, '.button:disabled,', '.button:hover:enabled,')
    expectBefore(combatCss, '.combat-setup-row > input', '.combat-tracker li input')
    expectBefore(menuCss, '.menu-label {', '.menu-item:where(.danger) .menu-label')
    expectBefore(bubbleCss, '.bubble p {', '.bubble.dm p')
    expectBefore(
      rosterCss,
      '.roster-main {',
      '.roster-row:where(.active) .roster-main',
    )
  })

  it('retains visible hover, selected, disabled and responsive state hooks', () => {
    const primitivesCss = css('primitives.css')
    const playboardCss = css('playboard.css')
    const combatCss = css('components/combat.css')
    const menuCss = css('components/menu.css')
    const rosterCss = css('components/roster.css')
    const responsiveCss = css('responsive.css')

    expect(primitivesCss).toMatch(
      /\.button:disabled,\s+:where\(button\):disabled\s+\{[^}]*opacity: 0\.45/,
    )
    expect(primitivesCss).toContain('.button--danger:hover:enabled')
    expect(playboardCss).toContain('[aria-selected="true"]')
    expect(combatCss).toContain('.combat-order li:where(.active)')
    expect(menuCss).toContain('.menu-item:where(.danger):hover:enabled')
    expect(rosterCss).toContain('.roster-row:where(.active) .roster-main')
    expect(responsiveCss).toMatch(/@media \(max-width: 1080px\)[\s\S]*\.board-grid/)
    expect(responsiveCss).toMatch(
      /\.playboard :where\(\[hidden\]\)[\s\S]*display: none/,
    )
  })

  it('limits important declarations to named reduced-motion exceptions', () => {
    const ownedCss = [
      'base.css',
      'motion.css',
      'playboard.css',
      'primitives.css',
      'responsive.css',
      'components/combat.css',
      'components/menu.css',
      'components/narrative-log.bubble.css',
      'components/roster.css',
    ].map((path) => [path, css(path)] as const)
    const importantDeclarations = ownedCss.flatMap(([path, source]) =>
      [...source.matchAll(/!important/g)].map(() => path),
    )

    expect(importantDeclarations).toEqual([
      'motion.css',
      'motion.css',
      'motion.css',
      'motion.css',
    ])
    expect(
      css('motion.css').match(
        /stylelint-disable-next-line declaration-no-important -- accessibility override/g,
      ),
    ).toHaveLength(4)
  })

  it('keeps creator polish in the existing component owners and cascade order', () => {
    const indexCss = css('../index.css')
    const rosterCss = css('components/roster.css')
    const creatorCss = css('character-creator.css')
    const speciesCss = css('species-browser.css')
    const responsiveCss = css('responsive.css')

    for (const path of [
      './styles/components/roster.css',
      './styles/character-creator.css',
      './styles/species-browser.css',
      './styles/responsive.css',
    ]) {
      expect(indexCss.match(new RegExp(path.replaceAll('.', '\\.'), 'g'))).toHaveLength(1)
    }
    expectBefore(indexCss, './styles/modal.css', './styles/character-creator.css')
    expectBefore(indexCss, './styles/character-creator.css', './styles/responsive.css')
    expectBefore(indexCss, './styles/species-browser.css', './styles/responsive.css')

    for (const source of [rosterCss, creatorCss, speciesCss, responsiveCss]) {
      expect(source).not.toContain('@import')
      expect(source).not.toMatch(/!important/)
    }
    expect(creatorCss).not.toMatch(/(?:^|\n)\s*\.button\s*[{,]/)
    expect(speciesCss).not.toMatch(/(?:^|\n)\s*\.button\s*[{,]/)
  })

  it('owns creator and catalog narrow-width reflow in feature styles', () => {
    const creatorCss = css('character-creator.css')
    const rosterCss = css('components/roster.css')
    const speciesCss = css('species-browser.css')
    const responsiveCss = css('responsive.css')

    expect(creatorCss).toMatch(
      /@media \(max-width: 640px\)[\s\S]*\.creator-grid\s*\{[^}]*grid-template-columns:\s*1fr/,
    )
    expect(creatorCss).toMatch(
      /@media \(max-width: 640px\)[\s\S]*\.creator-abilities\s*\{[^}]*grid-template-columns:\s*1fr/,
    )
    expect(creatorCss).toMatch(
      /@media \(max-width: 640px\)[\s\S]*\.modal-actions\s*\{[^}]*flex-wrap:\s*wrap/,
    )
    expect(rosterCss).toMatch(
      /@media \(max-width: 640px\)[\s\S]*\.roster-row/,
    )
    expect(speciesCss).toMatch(
      /@media \(max-width: 640px\)[\s\S]*\.species-cards/,
    )
    expect(responsiveCss).not.toMatch(
      /\.(?:creator-grid|creator-abilities|roster-row|species-cards)/,
    )
  })

  it('imports wizard styling once as a component after modal ownership', () => {
    const indexCss = css('../index.css')
    const wizardCss = css('character-wizard.css')

    expect(indexCss.match(/\.\/styles\/character-wizard\.css/g)).toHaveLength(1)
    expectBefore(indexCss, './styles/modal.css', './styles/character-wizard.css')
    expectBefore(indexCss, './styles/character-wizard.css', './styles/responsive.css')
    expect(wizardCss).not.toContain('@import')
    expect(wizardCss).not.toMatch(/!important/)
    expect(wizardCss).not.toMatch(
      /(?:^|\n)\s*\.(?:button|form-field|modal)(?:\s|[{,])/,
    )
  })

  it('imports consequence tiles once after wizard chrome and before responsive rules', () => {
    const indexCss = css('../index.css')
    const wizardCss = css('character-wizard.css')
    const tileCss = css('consequence-tiles.css')
    const speciesCss = css('species-browser.css')
    const primitivesCss = css('primitives.css')

    expect(indexCss.match(/\.\/styles\/consequence-tiles\.css/g)).toHaveLength(1)
    expectBefore(
      indexCss,
      './styles/character-wizard.css',
      './styles/consequence-tiles.css',
    )
    expectBefore(indexCss, './styles/consequence-tiles.css', './styles/responsive.css')
    expect(tileCss).not.toContain('@import')
    expect(tileCss).not.toMatch(/!important/)
    expect(wizardCss).not.toMatch(/\.consequence-(?:selector|tile)/)
    expect(speciesCss).not.toMatch(/\.consequence-(?:selector|tile)/)
    expect(primitivesCss).not.toMatch(/\.consequence-(?:selector|tile)/)
  })
})
