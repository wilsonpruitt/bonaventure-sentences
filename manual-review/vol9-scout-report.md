# Vol. IX (Sermones): scouting report

Source: `raw/doctorisseraphic09bona_djvu.txt` and the same item's `djvu.xml` (the same OCR, with leaf breaks and coordinates).
Unit list: `manual-review/vol9-scout-sermons.tsv` (462 rows).
Scouting only. Nothing was translated, transcribed or committed.

## Totals

| Section | Pages | Sermons | Other index units | Latin body words | Apparatus words |
|---|---|---|---|---|---|
| Introductio | 3-7 | | 1 | 4.5K | 0.1K |
| Ars praedicandi | 8-21 | | 1 | 12.9K | 0.6K |
| de Tempore | 23-461 | 331 | schemata, collationes etc. | 304K | 50K |
| de Sanctis | 463-631 | 68 | | 124K | 20K |
| de B. Virgine | 633-721 | 24 | | 66K | 10K |
| de Diversis | 723-731 | 3 | 2 prothemata | 6K | 1K |
| **All** | 3-731 | **426** | 460 rows in the four sections | **≈ 518K** | **≈ 82K** |

- The text block is pp. 3-731, about 721 printed pages of text. The index is pp. 733-746.
- Praefatio and Prolegomena (roman pages) are not counted.
- Body is about 86% of the words and apparatus about 14%.
- Footnotes are roughly 8,000-12,000. That extrapolates from 8 to 20 notes on each of five pages I looked at, so it is very rough.
- Schemata: 16. Collationes: 14. Prothemata: 66 inside sermons (noted in the flags column) and 2 standalone in de Diversis.
- There are 96 liturgical days. Median day ≈ 3.2K words, largest ≈ 22K.
- Sermon length by word count: about 140 under 300 words, 115 at 300-900, 135 at 900-3,000 and 35 over 3,000. These include the 34 non-sermon units. The TSV labels `outline / short / full / long` are word-count bands, not the editors' judgement. Only `schema` is the editors' own label.

## What is verified and what is not

**Read on page images**
- The whole Index sermonum (pp. 733-746): every unit's number, start page, Scripture reference, day heading, and whether it is a Prothema, Schema or Collatio. I typed the TSV from the images, not from the OCR. It was not proofread a second time.
- The rows for the Introductio and Ars praedicandi: page ranges come from the index.

**Checked by script on that transcription**
- Sermon numbers run without gaps within every day.
- Start pages never go backwards.

**Rests on OCR alone**
- Word counts, end pages and the body/apparatus split. The split is a line-height heuristic.
- Boundaries within a shared page. These come from matching headings or thema openings in the OCR. About 57 units are flagged `boundary-estimated`, and 12 more `word-count-unreliable`. Page totals are sound; the division between neighbouring short sermons may not be.
- The `weak-OCR` flags.

**Not done**
- The index was not compared heading by heading with the body pages.
- No index page number was checked against its body page, apart from a few incidental ones.

## Page offset

**Leaf = printed page + 27** (`page/n<leaf>.jpg`). Running-head numbers agree with this in every 50-leaf band from leaf 30 to leaf 790; the exceptions are digit misreads. I confirmed it visually at pp. 32, 33, 166, 432, 458 and on the index leaves.

## Scan and OCR quality

- **I found no mirrored or damaged leaf.** The OCR-anomaly test showed no page with near-total failure inside the text. I looked at only a handful of the weak pages, so this is not a leaf-by-leaf inspection.
- Pages 22, 462, 632, 722 and 732 are empty. p. 462 (leaf 489) was checked: it is a blank page with show-through. The others are presumed blank.
- **The recurring fault is faint inking, above all of the italic type**, which carries the Scripture quotations. pp. 32, 432 and 458 are legible on the image but badly garbled in OCR. About 80 pages score clearly below the volume median; the TSV flags the affected units. The worst are pp. 458, 496, 32, 432, 164, 434, 490, 4, 220 and 426.
- The OCR also drops some small-caps `SERMO N.` headings altogether (p. 48 is an example), so headings cannot be taken from the text file alone.
- Doubled or repeated sermon numbers in the OCR are misreads. The index numbering is consistent.
- "SERMO X. ET XI." and the like are running heads covering two sermons on one page. The index has no grouped numbers, and no row is one.
- The index has few or no thema references for some units (a bare "Prothema", "De modo vivendi"). Those show `-`.

## Structure that matters for chunking and the site

1. **Hierarchy:** section → liturgical day (with calendar date for saints) → sermon number → parts. The number is not unique without the day.
2. **Parts of a sermon:**
   - *Prothema*: its own thema verse, then a prayer, then the main thema. It belongs inside the sermon.
   - *Collatio*: the evening continuation on the same thema, often pages long.
   - *Schema*: an outline version following the full sermon.
   - Also one *Continuatio* (p. 53) and one "Idem sermo in forma magis diffusa" (p. 79).
3. **Reportatio headnotes** in small type give preacher, place, audience and occasion ("Item, sermo fratris Bonaventurae apud Montem Pessulanum in Capitulo Fratrum..."). They deserve a metadata field (`headnote_la/en`). Not every sermon has one.
4. **Thema** should be a structured field: reference plus quoted text. The same verse recurs across several sermons of one day.
5. **Divisions** (Pars I, II, III) and marginal rubrics (Divisio, Notandum, Pars II) run down the outer margins. The OCR mixes marginalia into body lines; they need removing or keeping deliberately.
6. **Many sermons share a page**, and footnote numbering is per page. A chunk boundary inside a page has to split that page's notes. Per the project rule, every note keeps its number and its marker in the prose.
7. **Editorial apparatus** is mostly short Scripture locations ("Vers. 2.") plus codex notes naming the source manuscript for each sermon.

## Proposed chunking

- The unit is the liturgical day. Split at sermon boundaries when a day exceeds about 5,500 words, and merge neighbouring small days within a section. This gives **about 120-125 chunks** (152 if small days are not merged).
- Never separate a sermon from its Prothema, Collatio or Schema.
- Ars praedicandi: 3 chunks. Introductio: 1.
- Suggested ids: `bon-serm-{temp|sanct|bmv|div}-<day-slug>[-a|-b]`, with sermon number as a sub-anchor so each sermon has its own address.

**Precedent to reuse:** Vol. V's *Sermones selecti* (pp. 535-579) is already translated, one chunk per sermon. Its conventions are in `CLAUDE.md` and `manual-review/sermones-selecti-pilot-scouting.md`. I did not compare it with Vol. IX. Its register rulings should be reviewed before the pilot, and its token cost, if recorded, would be a closer analogue than the rate used below.

## Pilot candidates

| | Unit | Pages | Words | What it tests |
|---|---|---|---|---|
| A | Dom. I Adventus, Sermones V-VIII | 30-34 | ≈ 2.0K | four short sermons on shared pages, reportatio headnotes, the faint italic of p. 32, note splitting |
| B | Nativitas S. Ioannis Baptistae, Sermo I + Collatio | 538-543 | ≈ 4.0K | prothema, collatio, de Sanctis |
| C | Dom. II post Epiphaniam, Sermo I + Schema | 179-182 | ≈ 2.1K | a sermon beside its outline, and whether to translate both in full |

Together they are about 8K words. Measure tokens per word on the pilot before approving the run.

## Token estimate for the full translation

**About 55M tokens all-in; plausible range 40-75M.** The earlier figure was about 50M.

**Standard assumed:** translate from OCR text; check page images for every footnote and number, page and column breaks, and doubtful words; fix plainly worn type silently.

**Rule proposed for silent fixes:** correct a letter without comment only when the image shows that the type is worn or faint, the intended Latin word is the only possible one, and no number, proper name, reference or negation is involved. Anything else is flagged.

**Basis**
- `manual-review/apologia-pauperum-pilot-scouting.md` records Vol. VIII at about 105-130 tokens per word all-in (40-50M for about 382K words), and Vitis mystica at about 86. I did not re-measure these.
- At 86-130 tokens per word on 518K body words this gives 45-67M. If the Vol. VIII word count included notes, apply it to about 600K, which gives 52-78M.
- Set against that, the sermon apparatus is light, the text is formulaic and the standard is lighter than a full gated build. So the centre is about 55M.

**How well founded:** weak to moderate. The rate is a real one from this project but from different works. It is not known whether its word basis matches mine. Faint pages and many short units per page could raise the cost, mostly in image checking.

**Not included:** site and data-model work, a separate work-close gate beyond what the Vol. VIII rate already carried, and any repass.

**Assumptions:** cached re-reads count as tokens, one agent per chunk, and no second full pass.
