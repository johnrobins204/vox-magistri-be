// @vitest-environment node
/// <reference types="node" />

import { readFileSync, readdirSync } from 'node:fs'
import { dirname, join, relative, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { describe, expect, it } from 'vitest'

const stylesRoot = fileURLToPath(new URL('.', import.meta.url))
const sourceRoot = fileURLToPath(new URL('../', import.meta.url))
const indexCss = readFileSync(new URL('../index.css', import.meta.url), 'utf8')

function filesUnder(root: string, extension: string): string[] {
  return readdirSync(root, { withFileTypes: true }).flatMap((entry) => {
    const path = join(root, entry.name)
    return entry.isDirectory()
      ? filesUnder(path, extension)
      : entry.isFile() && entry.name.endsWith(extension)
        ? [path]
        : []
  })
}

function sourcePath(path: string): string {
  return relative(sourceRoot, path).replaceAll('\\', '/')
}

function css(path: string): string {
  return readFileSync(path, 'utf8')
}

function indexImports(): { path: string; layer: string | null }[] {
  return [...indexCss.matchAll(
    /@import\s+(?:url\(\s*)?["']([^"']+\.css)["']\s*\)?\s*(?:layer\(([^)]+)\))?\s*;/g,
  )]
    .map((match) => ({
      path: match[1].replace(/^\.\//, ''),
      layer: match[2]?.trim() ?? null,
    }))
}

function customPropertyReferences(source: string): string[] {
  return [...source.matchAll(/var\(\s*(--[\w-]+)/g)].map((match) => match[1])
}

function staticCssImportOwners(stylesheet: string): string[] {
  const expectedPath = resolve(stylesheet)

  return filesUnder(sourceRoot, '.ts')
    .concat(filesUnder(sourceRoot, '.tsx'))
    .filter((path) => {
      const source = readFileSync(path, 'utf8')
      const imports = source.matchAll(
        /(?:^|\n)\s*import\s+(?:[^'";\n]+\s+from\s+)?["']([^"']+\.module\.css)["']/g,
      )
      return [...imports].some((match) =>
        resolve(dirname(path), match[1]) === expectedPath,
      )
    })
    .map(sourcePath)
    .sort()
}

const globalStylesheets = [
  ...filesUnder(join(stylesRoot, 'base'), '.css'),
  ...filesUnder(join(stylesRoot, 'components'), '.css'),
]
const moduleStylesheets = filesUnder(join(stylesRoot, 'modules'), '.module.css')

describe('four-layer CSS architecture', () => {
  it('CSS-LAY-01 declares and imports the exact ordered global layers', () => {
    const declarations = [...indexCss.matchAll(/@layer\s+([^;]+);/g)]
      .map((match) => match[1].split(',').map((layer) => layer.trim()))
    const imports = indexImports()
    const expectedOwners = Object.fromEntries(globalStylesheets.map((path) => {
      const relativePath = `styles/${relative(stylesRoot, path).replaceAll('\\', '/')}`
      const owner = path.endsWith('/base/primitive.css')
        ? 'primitives'
        : path.endsWith('/base/semantic.css')
          ? 'semantics'
          : 'components'
      return [relativePath, owner]
    }))

    expect(declarations).toEqual([['primitives', 'semantics', 'components', 'modules']])
    expect(imports.map(({ path }) => path).sort()).toEqual(Object.keys(expectedOwners).sort())
    expect.soft(imports
      .map(({ path, layer }) => ({
        path,
        actualLayer: layer,
        expectedLayer: expectedOwners[path],
      }))
      .sort(({ path: left }, { path: right }) => left.localeCompare(right)))
      .toEqual(Object.entries(expectedOwners)
        .sort(([left], [right]) => left.localeCompare(right))
      .map(([path, expectedLayer]) => ({
        path,
        actualLayer: expectedLayer,
        expectedLayer,
      })))
    expect.soft(imports.filter(({ path }) => path.includes('.module.css'))).toEqual([])
  })

  it('CSS-DEP-01 permits leftward custom-property dependencies only', () => {
    const primitiveCss = css(join(stylesRoot, 'base/primitive.css'))
    const semanticCss = css(join(stylesRoot, 'base/semantic.css'))
    const consumersOutsideFoundation = globalStylesheets
      .concat(moduleStylesheets)
      .filter((path) =>
        !path.endsWith('/base/primitive.css') && !path.endsWith('/base/semantic.css'),
      )
    const directPrimitiveConsumers = consumersOutsideFoundation.flatMap((path) =>
      customPropertyReferences(css(path))
        .filter((property) => property.startsWith('--primitive-'))
        .map((property) => `${sourcePath(path)}: ${property}`),
    )
    const nonPrimitiveSemanticDependencies = customPropertyReferences(semanticCss)
      .filter((property) => !property.startsWith('--primitive-'))

    expect(customPropertyReferences(primitiveCss)).toEqual([])
    expect.soft(nonPrimitiveSemanticDependencies).toEqual([])
    expect.soft(directPrimitiveConsumers).toEqual([])
  })

  it('CSS-OWN-01 gives components and modules one explicit owner', () => {
    const componentImports = indexImports()
      .filter(({ path }) => path.startsWith('styles/components/'))
    const componentFiles = filesUnder(join(stylesRoot, 'components'), '.css')
      .map((path) => `styles/${relative(stylesRoot, path).replaceAll('\\', '/')}`)
      .sort()
    const unwrappedModules = moduleStylesheets.filter((path) => {
      const source = css(path)
        .replace(/\/\*[\s\S]*?\*\//g, '')
        .trim()
      return !source.startsWith('@layer modules {')
        || !source.endsWith('}')
        || (source.match(/@layer\s+modules\s*\{/g) ?? []).length !== 1
    }).map(sourcePath)
    const moduleOwners = Object.fromEntries(moduleStylesheets.map((path) => [
      sourcePath(path),
      staticCssImportOwners(path),
    ]))
    const orphanedModules = Object.entries(moduleOwners)
      .filter(([, owners]) => owners.length !== 1)
      .map(([path, owners]) => `${path}: ${JSON.stringify(owners)}`)

    expect.soft(componentImports.map(({ layer }) => layer)).toEqual(
      componentFiles.map(() => 'components'),
    )
    expect.soft(unwrappedModules).toEqual([])
    expect.soft(orphanedModules).toEqual([])
    expect.soft(indexImports().filter(({ path }) => path.startsWith('styles/modules/'))).toEqual([])
  })

  it('CSS-OWN-02 keeps receipt diagnostics local to AdminCard', () => {
    const receiptPath = join(stylesRoot, 'modules/ReceiptDiagnostic.module.css')
    const globalReceiptSelectors = globalStylesheets.flatMap((path) => {
      const source = css(path)
      return source.match(/\.receipt-(?:summary|diagnostic|evidence)\b/g)
        ?.map((selector) => `${sourcePath(path)}: ${selector}`) ?? []
    })

    expect(staticCssImportOwners(receiptPath)).toEqual([
      'features/admin-card/AdminCard.tsx',
    ])
    expect.soft(globalReceiptSelectors).toEqual([])
  })

  it('COMP-CSS-04 keeps the compendium module out of the global owner', () => {
    const compendiumPath = join(
      stylesRoot,
      'modules/Compendium.module.css',
    )

    expect(moduleStylesheets).toContain(compendiumPath)
    expect(staticCssImportOwners(compendiumPath)).toEqual([
      'features/compendium-browser/Compendium.tsx',
    ])
    expect(indexImports()
      .filter(({ path }) => path.includes('Compendium'))
    ).toEqual([])
  })
})
