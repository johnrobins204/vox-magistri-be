import { readdirSync, readFileSync } from 'node:fs'
import { relative, resolve } from 'node:path'
import { describe, expect, it } from 'vitest'

const root = resolve(import.meta.dirname, '..')

function featureSourceFiles(directory: string): string[] {
  return readdirSync(directory, { withFileTypes: true }).flatMap((entry) => {
    const path = resolve(directory, entry.name)
    if (entry.isDirectory()) return featureSourceFiles(path)
    return entry.isFile() && /\.(?:ts|tsx)$/.test(entry.name) ? [path] : []
  })
}

describe('compendium public barrel boundary', () => {
  it('composes the application shell modal through the feature barrel only', () => {
    const app = readFileSync(resolve(root, '..', 'App.tsx'), 'utf8')
    const explorer = readFileSync(resolve(root, 'campaign-browser/CampaignExplorer.tsx'), 'utf8')
    expect(app).toMatch(
      /import\s+\{\s*CompendiumModal\s*\}\s+from\s+["']\.\/features\/compendium-browser["']/,
    )
    expect(app).toContain('<CompendiumModal')
    expect(app).toContain('open={shell.compendiumOpen}')
    expect(app).toContain('onClose={shell.closeCompendium}')
    expect(explorer).not.toContain('compendium-browser')
    expect(explorer).not.toMatch(/from ["'][^"']*compendium-browser\//)
  })

  it('exports the composition and intended public controller vocabulary', () => {
    const barrel = readFileSync(resolve(root, 'compendium-browser/index.ts'), 'utf8')
    const exports = [...barrel.matchAll(
      /export(?:\s+type)?\s+\{([^}]+)\}\s+from\s+["'][^"']+["'];/g,
    )]
      .flatMap((match) => match[1].split(','))
      .map((name) => name.trim().replace(/^type\s+/, '').split(/\s+as\s+/).at(-1)!)
      .filter(Boolean)
      .sort()

    expect(exports).toEqual([
      'Compendium',
      'CompendiumDomain',
      'CompendiumEntry',
      'CompendiumModal',
      'CompendiumProps',
      'ReferenceBrowser',
      'ReferenceBrowserProps',
      'SpeciesBrowser',
      'SpeciesBrowserProps',
      'SpeciesCard',
      'SpeciesCardProps',
      'SpeciesEditionFilter',
      'SpeciesGroup',
      'SpeciesGroupKey',
      'useCompendiumBrowser',
      'useReferenceBrowser',
      'useSpeciesBrowser',
    ].sort())
  })

  it('keeps neighboring feature imports out of compendium internals', () => {
    const compendiumRoot = resolve(root, 'compendium-browser')
    const neighboringFiles = featureSourceFiles(root).filter((file) => (
      !file.startsWith(`${compendiumRoot}/`)
    ))

    for (const file of neighboringFiles) {
      const source = readFileSync(file, 'utf8')
      const internalImports = [...source.matchAll(
        /(?:from\s+|import\s*(?:\(\s*)?)["']([^"']*compendium-browser\/(?!index(?:\.[jt]sx?)?["'])[^"']*)["']/g,
      )].map((match) => match[1])

      expect(
        internalImports,
        `${relative(root, file)} must import only the compendium feature barrel`,
      ).toEqual([])
    }
  })
})
