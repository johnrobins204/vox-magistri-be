# REQ-0088 Class and Subclass Reference Audit

Audit date: 2026-12-13
Status: **VERIFIED FOR LIMITED FACTS**. Only the audited names, parent links, hit dice, and representative feature names and levels may be projected, with the required attribution. Descriptive prose remains blocked pending field-level review.
ADR-0060 and the narrow PAT-ARCH-006 exception are explicitly accepted by the human. The human authorized the read-only catalog and frontend selection, but not application of class mechanics.

**Census scope:** the 12 classes and 12 subclasses below are the entries in SRD 5.2.1, not a census of all class options in the 2024 Player’s Handbook or other 2024 products. The local 24-record `srd-2024` catalog is complete only against this SRD subset; it must not be described as complete 2024 product coverage. The SRD PDF contents page (PDF p. 2) is the census index. Page numbers below are 1-based PDF page indices in the linked PDF, not inferred web-page locations.

## Authoritative source and rights

- Primary authority: [System Reference Document 5.2.1](https://www.dndbeyond.com/srd), accessed 2026-12-13.
- Download reviewed: [SRD_CC_v5.2.1.pdf](https://media.dndbeyond.com/compendium-images/srd/5.2/SRD_CC_v5.2.1.pdf), version identified in the document and page 1 as 5.2.1.
- The PDF states that SRD 5.2.1 is provided under **Creative Commons Attribution 4.0 International (CC BY 4.0)** and requires this attribution in any work:
  > This work includes material from the System Reference Document 5.2.1 ("SRD 5.2.1") by Wizards of the Coast LLC, available at https://www.dndbeyond.com/srd. The SRD 5.2.1 is licensed under the Creative Commons Attribution 4.0 International License, available at https://creativecommons.org/licenses/by/4.0/legalcode.
- It also states: "Please do not include any other attribution to Wizards or its parent or affiliates other than that provided above." The license/legal page is [CC BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode), accessed 2026-12-13.
- For the committed catalog, retain the exact required attribution above alongside the catalog, identify/link the CC BY 4.0 license, and preserve applicable existing notices. The current `app/reference/ATTRIBUTION.md` contains that attribution and a modification notice. Do not substitute generic Open5e credit or add other Wizards/affiliate attribution.
- The modification notice must describe the actual projection and transformations: selected names, parent links, hit-die notation and representative feature names/levels; repo-owned slug mapping; and display normalization where it changes source spelling/case (for example `Lay On Hands` to `Lay on Hands` and `Hunter’s Lore` to `Hunter's Lore`). It must not imply that descriptive prose was copied. Update the notice if future catalog changes add fields or transformations. No rights for independent third-party material are asserted.
- The current notice explicitly names the field projection and repo-owned slugs; this audit records the capitalization/punctuation normalizations above so any future revision of the notice can include them explicitly.
- These notice conditions apply to distribution of the catalog as well as this evidence report. This report does not reproduce descriptive prose.

## Local evidence chain

The repository-local, gitignored scratch snapshot was fetched 2026-11-01:

- `dnd_data/_manifest.json`: classes endpoint `https://api.open5e.com/v2/classes/`, 151 records.
- `dnd_data/_documents.json`: 24 document records; the `srd-2024` record identifies publisher Wizards of the Coast and CC BY 4.0.
- `dnd_data/classes.json`: 151 class/subclass records.
- `app/reference/ATTRIBUTION.md`: generated attribution names `srd-2024` as 5e 2024 Rules, CC BY 4.0, with the D&D Beyond systems-reference permalink.

The local metadata is not itself a rights determination or an authoritative census. The official PDF above was used for every class/subclass and fact conclusion in this report.

## 2024 SRD 5.2.1 authoritative census

The official SRD contents page (PDF p. 2) lists 12 parent classes and one included subclass for each. The following page locators identify the actual audited display facts in the official PDF. Parent locators cover the class Hit Point Die and the representative level-1 feature; subclass locators cover the named level-3 feature. These are source page references, not page numbers inferred from Open5e metadata.

| Parent | Official hit-die fact | Official level-labelled feature | Local source key | Proposed stable slug | Official PDF location for audited facts |
|---|---|---|---|---|---|
| Barbarian | D12 per Barbarian level | Rage, level 1 | `srd-2024_barbarian` | `barbarian` | PDF p. 28 |
| Bard | D8 per Bard level | Bardic Inspiration, level 1 | `srd-2024_bard` | `bard` | PDF p. 31 |
| Cleric | D8 per Cleric level | Divine Order, level 1 | `srd-2024_cleric` | `cleric` | PDF pp. 36–37 |
| Druid | D8 per Druid level | Druidic, level 1 | `srd-2024_druid` | `druid` | PDF p. 41 |
| Fighter | D10 per Fighter level | Fighting Style, level 1 | `srd-2024_fighter` | `fighter` | PDF p. 47 |
| Monk | D8 per Monk level | Martial Arts, level 1 | `srd-2024_monk` | `monk` | PDF p. 50 |
| Paladin | D10 per Paladin level | Lay on Hands, level 1 | `srd-2024_paladin` | `paladin` | PDF p. 53 |
| Ranger | D10 per Ranger level | Favored Enemy, level 1 | `srd-2024_ranger` | `ranger` | PDF pp. 57–58 |
| Rogue | D8 per Rogue level | Sneak Attack, level 1 | `srd-2024_rogue` | `rogue` | PDF p. 61 |
| Sorcerer | D6 per Sorcerer level | Innate Sorcery, level 1 | `srd-2024_sorcerer` | `sorcerer` | PDF pp. 64–65 |
| Warlock | D8 per Warlock level | Pact Magic, level 1 | `srd-2024_warlock` | `warlock` | PDF pp. 70–71 |
| Wizard | D6 per Wizard level | Arcane Recovery, level 1 | `srd-2024_wizard` | `wizard` | PDF pp. 77–78 |

| Subclass | Parent | Official level-labelled feature | Local source key | Proposed stable slug | Official PDF location for audited fact |
|---|---|---|---|---|---|
| Path of the Berserker | Barbarian | Frenzy, level 3 | `srd-2024_path-of-the-berserker` | `path-of-the-berserker` | PDF p. 30 |
| College of Lore | Bard | Bonus Proficiencies, level 3 | `srd-2024_college-of-lore` | `college-of-lore` | PDF p. 35 |
| Life Domain | Cleric | Disciple of Life, level 3 | `srd-2024_life-domain` | `life-domain` | PDF p. 40 |
| Circle of the Land | Druid | Circle of the Land Spells, level 3 | `srd-2024_circle-of-the-land` | `circle-of-the-land` | PDF p. 46 |
| Champion | Fighter | Improved Critical, level 3 | `srd-2024_champion` | `champion` | PDF p. 49 |
| Warrior of the Open Hand | Monk | Open Hand Technique, level 3 | `srd-2024_warrior-of-the-open-hand` | `warrior-of-the-open-hand` | PDF p. 52 |
| Oath of Devotion | Paladin | Oath of Devotion Spells, level 3 | `srd-2024_oath-of-devotion` | `oath-of-devotion` | PDF p. 56 |
| Hunter | Ranger | Hunter's Lore, level 3 | `srd-2024_hunter` | `hunter` | PDF p. 61 |
| Thief | Rogue | Fast Hands, level 3 | `srd-2024_thief` | `thief` | PDF p. 64 |
| Draconic Sorcery | Sorcerer | Draconic Resilience, level 3 | `srd-2024_draconic-sorcery` | `draconic-sorcery` | PDF p. 69 |
| Fiend Patron | Warlock | Fiend Spells, level 3 | `srd-2024_fiend-patron` | `fiend-patron` | PDF p. 76 |
| Evoker | Wizard | Evocation Savant, level 3 | `srd-2024_evoker` | `evoker` | PDF p. 82 |

## Census comparison

- Local `srd-2024` parent records: 12; expected official parents: 12.
- Local `srd-2024` subclass records: 12; expected official subclasses: 12.
- Missing parent records: none.
- Missing subclass records: none.
- Extra `srd-2024` records: none.
- Orphaned `srd-2024` subclasses: none; every subclass's `subclass_of.key` points to a local 2024 parent in the same census.
- Local 2014 parent/subclass records: 24; excluded, as required.
- Local third-party/non-SRD parent/subclass records: 127 outside `srd-2024`, excluded from the 2024 census and not used as substitutions.

## Field-level provenance and mapping

| Proposed normalized field | Local source field | Official evidence | Decision |
|---|---|---|---|
| `id` | `key` | Official name plus local stable-key review | The committed catalog uses repo-owned slugs; upstream keys remain provenance |
| `name` | `name` | Official SRD class/subclass heading and per-record PDF pages above | Verified for all 24 records; display casing/punctuation is normalized where noted |
| `edition` | `document.key == srd-2024` | Official SRD 5.2.1 | The committed catalog labels this subset `5.5e`; this does not assert complete product coverage |
| `publisher` | `document.publisher` | PDF is Wizards of the Coast LLC | Wizards of the Coast |
| `third_party` | document/record metadata | `srd-2024` record | false for this census |
| `parent_id` | `subclass_of.key` | Official contents page (PDF p. 2) and per-subclass pages above | 12 valid parent links |
| `hit_die` | `hit_dice` | Official “Hit Point Die” statement on each parent page above | Verified D12/D10/D8/D6; subclasses have no hit-die fact in this catalog |
| `feature.name` | `features[].name` | Official named feature heading on each record’s page above | 12 parent and 12 subclass representative facts verified; longer descriptions not copied |
| `feature.level` | `features[].gained_at[].level` | Official level-labelled entry on each record’s page above | Verified at level 1 for parents and level 3 for subclasses |

Observed upstream transformation risks:

- The committed `D12`, `D10`, `D8`, and `D6` strings were checked against the individual official Hit Point Die statements cited above.
- The committed display normalizes the source feature spelling/case for `Lay On Hands` and `Hunter’s Lore`; the forms shown in the catalog are `Lay on Hands` and `Hunter's Lore`. The required modification notice must cover these normalizations.
- `features[].gained_at` is an upstream array; it is suitable for a field-level level check but not a substitute for official verification of feature descriptions or mechanics.
- `features[].desc` is not an approved publication field by this audit. It is not used or reproduced, and any future use requires line-by-line provenance and rights review.
- The 24 committed repo-owned slugs map one-to-one to the listed source keys; every subclass slug maps to the listed parent slug.

## Minimum usable-fact gate

For publication, a parent must have a hit-die fact and at least one named feature with level; a subclass must have at least one named feature with level.

- Parents: 12/12 have an official hit-die fact and a verified level-labelled name.
- Subclasses: 12/12 have a verified level-labelled name.
- Local record coverage: 24/24 correspond to an official 2024 parent/subclass record.
- Verdict: **coverage gate passes** for the audited census and minimum fact set, subject to the implementation requirements below.

## Rights and attribution gate

CC BY 4.0 applicability:

- The official 5.2.1 PDF explicitly licenses the document under CC BY 4.0.
- The local `srd-2024` record, `_documents.json`, and generated `ATTRIBUTION.md` agree on the 2024 document and CC BY 4.0 metadata.
- The official PDF requires the exact attribution statement quoted above and no other Wizards/affiliate attribution.
- CC BY 4.0 requires source, license, modification, and existing-notice handling. The committed catalog is accompanied by the exact source/license attribution and a modification statement; retain both with any distribution and keep the statement accurate if fields or transformations change.

## Scope limits and implementation requirements

1. **Descriptions excluded:** The upstream snapshot's `features[].desc` prose has not been independently reviewed and is not approved for publication.
2. **Ingest and attribution required:** The committed catalog and generated attribution file are present and covered by `tests/test_ingest_classes.py`. Keep the exact attribution and a truthful notice of field projection, repo-owned slugs, and display normalization together with the catalog on distribution.
3. **Third-party prose excluded:** Absence of a third-party flag does not establish rights for transformed descriptions. The catalog is limited to the verified SRD names, levels, parent links, and hit-die facts.
4. **Mechanics excluded:** Selection and display must not grant or apply features, HP, proficiencies, or other class mechanics.

The committed catalog passes the minimum-fact and SRD-subset census gates described here. This does not approve mechanics, establish coverage of all 2024 products, or authorize descriptive prose; those require separate approval and field-level provenance and rights review.
