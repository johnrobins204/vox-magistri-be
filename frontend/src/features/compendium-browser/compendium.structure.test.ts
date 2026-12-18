import { readdirSync, readFileSync } from "node:fs";
import { relative, resolve } from "node:path";
import { describe, expect, it } from "vitest";

const root = resolve(import.meta.dirname, "..");
const featureRoot = resolve(root, "compendium-browser");

function featureSourceFiles(directory: string): string[] {
  return readdirSync(directory, { withFileTypes: true }).flatMap((entry) => {
    const path = resolve(directory, entry.name);
    if (entry.isDirectory()) return featureSourceFiles(path);
    return entry.isFile() && /\.(?:ts|tsx)$/.test(entry.name) ? [path] : [];
  });
}

describe("compendium public barrel boundary", () => {
  it("composes the application shell modal through the feature barrel only", () => {
    const app = readFileSync(resolve(root, "..", "App.tsx"), "utf8");
    const explorer = readFileSync(
      resolve(root, "campaign-browser/CampaignExplorer.tsx"),
      "utf8",
    );
    expect(app).toMatch(
      /import\s+\{\s*CompendiumModal\s*\}\s+from\s+["']\.\/features\/compendium-browser["']/,
    );
    expect(app).toContain("<CompendiumModal");
    expect(app).toContain("open={shell.compendiumOpen}");
    expect(app).toContain("onClose={shell.closeCompendium}");
    expect(explorer).not.toContain("compendium-browser");
    expect(explorer).not.toMatch(/from ["'][^"']*compendium-browser\//);
  });

  it("exports the composition and intended public controller vocabulary", () => {
    const barrel = readFileSync(resolve(featureRoot, "index.ts"), "utf8");
    const exports = [
      ...barrel.matchAll(
        /export(?:\s+type)?\s+\{([^}]+)\}\s+from\s+["'][^"']+["'];/g,
      ),
    ]
      .flatMap((match) => match[1].split(","))
      .map((name) => name.trim().replace(/^type\s+/, "").split(/\s+as\s+/).at(-1)!)
      .filter(Boolean)
      .sort();

    expect(exports).toEqual(
      [
        "Compendium",
        "CompendiumDomain",
        "CompendiumEntry",
        "CompendiumModal",
        "CompendiumProps",
        "ReferenceBrowser",
        "ReferenceBrowserProps",
        "SpeciesBrowser",
        "SpeciesBrowserProps",
        "SpeciesCard",
        "SpeciesCardProps",
        "SpeciesEditionFilter",
        "SpeciesGroup",
        "SpeciesGroupKey",
        "useCompendiumBrowser",
        "useReferenceBrowser",
        "useSpeciesBrowser",
      ].sort(),
    );
  });

  it("keeps neighboring feature imports out of compendium internals", () => {
    const neighboringFiles = featureSourceFiles(root).filter(
      (file) => !file.startsWith(`${featureRoot}/`),
    );

    for (const file of neighboringFiles) {
      const source = readFileSync(file, "utf8");
      const internalImports = [
        ...source.matchAll(
          /(?:from\s+|import\s*(?:\(\s*)?)["']([^"']*compendium-browser\/(?!index(?:\.[jt]sx?)?["'])[^"']*)["']/g,
        ),
      ].map((match) => match[1]);
      expect(
        internalImports,
        `${relative(root, file)} must import only the compendium feature barrel`,
      ).toEqual([]);
    }
  });
});

describe("NAV-STRUCT-01 private navigator structure", () => {
  it("keeps navigator and detail private and owns its one CSS module import", () => {
    const barrel = readFileSync(resolve(featureRoot, "index.ts"), "utf8");
    const compendium = readFileSync(resolve(featureRoot, "Compendium.tsx"), "utf8");
    const files = featureSourceFiles(featureRoot);
    const cssImports = files.flatMap((file) =>
      [...readFileSync(file, "utf8").matchAll(/from\s+["'][^"']*Compendium\.module\.css["']/g)].map(
        () => relative(featureRoot, file),
      ),
    );

    expect(barrel).not.toMatch(/CompendiumNavigator|CompendiumDetail/);
    expect(compendium).not.toContain("reference-browser");
    expect(cssImports).toEqual(["Compendium.tsx"]);
  });

  it("keeps creature narrative state private and registers only the canonical catalogs", () => {
    const barrel = readFileSync(resolve(featureRoot, "index.ts"), "utf8");
    const registry = readFileSync(resolve(featureRoot, "domainRegistry.ts"), "utf8");
    const detail = readFileSync(
      resolve(featureRoot, "components/CompendiumDetail.tsx"),
      "utf8",
    );

    expect(barrel).not.toContain("CreatureNarrativePane");
    expect(detail).toContain("CreatureNarrativePane");
    expect(registry).not.toContain("getCreatureNarrative");
    expect([...registry.matchAll(/\bkey:\s+"([^"]+)"/g)].map((match) => match[1]))
      .toEqual([
        "species",
        "classes",
        "weapons",
        "rules",
        "creatures",
        "backgrounds",
        "armor",
        "conditions",
        "feats",
        "magicitems",
        "sections",
        "spells",
      ]);
    expect(registry).not.toMatch(
      /\b(?:inventory|reconciliation|source[_-]?snapshot|narrative|internal)\b/i,
    );
  });

  it("passes the narrative pane CSS-module hook contract through detail", () => {
    const types = readFileSync(resolve(featureRoot, "types.ts"), "utf8");
    const detail = readFileSync(
      resolve(featureRoot, "components/CompendiumDetail.tsx"),
      "utf8",
    );
    const pane = readFileSync(
      resolve(featureRoot, "components/CreatureNarrativePane.tsx"),
      "utf8",
    );
    const hooks = [
      "narrativePane",
      "narrativeState",
      "narrativeHeading",
      "narrativeProse",
      "narrativeMeta",
      "narrativeEvidence",
      "narrativePrompt",
      "narrativePromptMessages",
      "narrativePromptMessage",
    ];

    expect(detail).toMatch(
      /<CreatureNarrativePane\s+creatureId=\{narrativeCreatureId\}\s+classes=\{classes\}\s*\/>/,
    );
    for (const hook of hooks) {
      expect(types).toMatch(new RegExp(`\\b${hook}:\\s*string`));
      expect(pane).toContain(`classes.${hook}`);
    }
  });

  it("keeps logical projection and edition switching private to the feature", () => {
    const barrel = readFileSync(resolve(featureRoot, "index.ts"), "utf8");
    const compendium = readFileSync(resolve(featureRoot, "Compendium.tsx"), "utf8");
    const navigator = readFileSync(
      resolve(featureRoot, "components/CompendiumNavigator.tsx"),
      "utf8",
    );
    const detail = readFileSync(
      resolve(featureRoot, "components/CompendiumDetail.tsx"),
      "utf8",
    );

    expect(barrel).not.toMatch(/NavigatorItem|EditionToggle|CompendiumEdition/);
    expect(compendium).toContain("buildNavigatorGroups");
    expect(navigator).toContain("entry.key");
    expect(detail).toContain('aria-label="Edition"');
    expect(detail).toContain("onSelectVariant");
  });
});
