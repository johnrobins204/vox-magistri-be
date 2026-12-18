// @vitest-environment node
/// <reference types="node" />

import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";

const css = () =>
  readFileSync(new URL("modules/Compendium.module.css", import.meta.url), "utf8");
const indexCss = () =>
  readFileSync(new URL("../index.css", import.meta.url), "utf8");
const compendium = () =>
  readFileSync(
    new URL("../features/compendium-browser/Compendium.tsx", import.meta.url),
    "utf8",
  );
const detailSources = () =>
  [
    "ReferenceEntryCard",
    "SpeciesDetail",
    "ClassDetail",
    "WeaponDetail",
    "RuleDetail",
    "CreatureDetail",
    "BackgroundDetail",
  ]
    .map((component) =>
      readFileSync(
        new URL(
          `../features/compendium-browser/components/${component}.tsx`,
          import.meta.url,
        ),
        "utf8",
      ),
    )
    .join("\n");
const moduleClasses = () =>
  readFileSync(
    new URL("../features/compendium-browser/types.ts", import.meta.url),
    "utf8",
  );

describe("compendium semantic detail presentation", () => {
  it("CSS-DETAIL-01 keeps the detail stylesheet in its module owner", () => {
    const source = css();

    expect(source.trim().startsWith("@layer modules {")).toBe(true);
    expect(source.trim().endsWith("}")).toBe(true);
    expect(source.match(/@layer\s+modules\s*\{/g)).toHaveLength(1);
    expect(source).not.toContain("@import");
    expect(source).not.toMatch(/--[\w-]+\s*:/);
    expect(source).not.toContain("--primitive-");
    expect(indexCss()).not.toMatch(/Compendium\.module\.css/);
    expect(
      compendium().match(
        /import\s+styles\s+from\s+["'][^"']*Compendium\.module\.css["']/g,
      ),
    ).toHaveLength(1);
  });

  it("CSS-DETAIL-02 styles the existing semantic detail hook contract", () => {
    const source = css();
    const presenters = detailSources();
    const contract = moduleClasses();
    const hooks = [
      "entryCard",
      "entryCardHeader",
      "entryCardTitleGroup",
      "entryCardDomain",
      "entryCardTitle",
      "entryCardBadges",
      "publisherBadge",
      "editionBadge",
      "entryCardBody",
      "entryCardProse",
      "statGrid",
      "statTile",
      "statLabel",
      "statValue",
      "calloutBlock",
      "sectionHeading",
      "traitList",
      "traitItem",
      "traitName",
      "traitDetail",
      "detailPill",
      "factList",
      "factItem",
    ];

    for (const hook of hooks) {
      expect(contract).toMatch(new RegExp(`\\b${hook}:\\s*string`));
      expect(source).toMatch(new RegExp(`\\.${hook}\\b`));
      expect(presenters).toMatch(new RegExp(`classes\\.${hook}\\b`));
    }

    expect(source).not.toMatch(/\.(?:residual|json|raw)[\w-]*\b/i);
    expect(presenters).not.toMatch(/JSON\.stringify|classes\.(?:residual|json|raw)\b/);
  });

  it("CSS-DETAIL-03 contains rich prose, tables, facts, and actions locally", () => {
    const source = css();

    expect(source).toMatch(
      /\.entryCardBody\s*\{[^}]*min-width:\s*0[^}]*\}/s,
    );
    expect(source).toMatch(
      /\.entryCardProse\s*\{[^}]*max-width:\s*100%[^}]*min-width:\s*0[^}]*overflow-wrap:\s*anywhere[^}]*overflow-x:\s*auto[^}]*\}/s,
    );
    expect(source).toMatch(
      /\.entryCardProse table\s*\{[^}]*width:\s*100%[^}]*max-width:\s*100%[^}]*\}/s,
    );
    expect(source).toMatch(
      /\.statGrid\s*\{[^}]*grid-template-columns:\s*repeat\(\s*auto-fit,\s*minmax\(\s*min\(100%,\s*7\.5rem\),\s*1fr\s*\)\s*\)[^}]*min-width:\s*0[^}]*\}/s,
    );
    expect(source).toMatch(
      /\.factItem\s+dt,\s*\.factItem\s+dd\s*\{[^}]*min-width:\s*0[^}]*overflow-wrap:\s*anywhere[^}]*\}/s,
    );
    expect(source).toMatch(
      /\.traitItem\s*>\s*\*\s*\{[^}]*min-width:\s*0[^}]*max-width:\s*100%[^}]*\}/s,
    );
    expect(source).toMatch(
      /\.traitDetail\s*\{[^}]*min-width:\s*0[^}]*max-width:\s*100%[^}]*overflow-wrap:\s*anywhere[^}]*\}/s,
    );
    expect(source).toMatch(
      /\.calloutBlock,\s*\.traitList,\s*\.factList\s*\{[^}]*min-width:\s*0[^}]*max-width:\s*100%[^}]*\}/s,
    );
  });

  it("CSS-DETAIL-04 preserves interaction behavior without detail animation", () => {
    const source = css();

    expect(source).toContain(".entryCardTitle:focus-visible");
    expect(source).toMatch(/\.compendiumEntry\[aria-current=["']true["']\]/);
    expect(source).toMatch(/@container\s+compendium[\s\S]*\.compendiumLayout/);
    expect(source).toMatch(/prefers-reduced-motion:\s*reduce/);
    expect(source).not.toMatch(
      /\.(?:entryCard|entryCardProse|calloutBlock|traitItem|factItem)[^{]*\{[^}]*\b(?:animation|transition):/s,
    );
  });
});
