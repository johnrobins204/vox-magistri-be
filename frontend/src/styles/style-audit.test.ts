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
})
