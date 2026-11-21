# Vol VII *Lucam* p. 604 WORK-CLOSE gate: passes 1-4 DRAFT (read-only agent, 2026-11-21)

Phase 1 only. No chunk, tool, manifest row, ruling, resume note or plate was edited or deleted. Nothing was pushed or deployed; no `git stash`. Scratch scripts and the two `build-citations.py` outputs live in the agent's scratchpad (`g604/`), not the repo. The questions for Wilson belong to the evidence sheet (`vol7-lucam-p604-gate-evidence-sheet.md`); the findings here are cross-referenced to its item numbers (131–159). Model: `vol7-lucam-p540-gate-passes-draft.md`.

**Scope.** The work is whole: **132 chunks, pp. 3-604, 7,413 numbered apparatus entries + 104 `tr-` notes.** The new ground is the 13 chunks `bon-luc-c22-v1-13` → `bon-luc-c24-v44-53`, pp. 540-604 (manifest stage 7; XXII 5 · XXIII 4 · XXIV 4). They hold **891 entries** (6,522 + 891 = 7,413) + **11** `tr-` notes (93 + 11 = 104). Because this is ruling 14's last gate, pass 3 has a second half run over **all 132 chunks**.

Entries per chunk: c22-v1-13 65 · c22-v14-23 73 · c22-v24-38 78 · c22-v39-46 39 · c22-v47-71 99 · c23-v1-12 57 · c23-v13-31 78 · c23-v32-43 84 · c23-v44-56 84 · c24-v1-12 59 · c24-v13-32 82 · c24-v33-43 45 · c24-v44-53 48.

**No plate was looked at in this run.** Every finding below is from the built files, the rulings and the tools.

## PASS 1: live flags. AS EXPECTED (one `[?]`, recorded)

`check-live-flags.py vol7` scanned 132 chunks. **LIVE [?] FLAGS: 2 occurrences, which is one flag counted in La and En:** `bon-luc-c5-v12-16` l. 279 (`[^p122-11]` **La.** … *A C G E [?]*) and l. 281 (**En.**). This is the one live `[?]` of rulings 59, 73, 90, 102, 124.

**Its status at the work close.** Ruling 59 fixed the terms: "not a deploy blocker; settled only by a second copy of Tom. VII (F or H), never by a guess." Nothing in pp. 540-604 bears on it and no second copy is on disk (`raw/` holds one Vol VII PDF). **No grounds were found to close it.** Options, for sheet item 152: (a) it stays open and the work-close record names it as the work's one open reading (recommended); (b) one bounded check against a second digitisation of Tom. VII, if Wilson has or can reach one, before the deploy; (c) nothing else: a guess is ruled out by ruling 59.

No `[?]` stands in any body or apparatus of the 13 new chunks.

**Every `[so printed]` in the 13 chunks (rendered region; 2, as the resume says):**
- `c22-v14-23` l. 240 (p. 546 n. 11 **En.**): `[so printed: the parenthesis is not opened]`.
- `c22-v24-38` l. 216 (p. 551 n. 6 **En.**): `[so printed: the chapter numeral is wanting]` (*Eccli. , 7*).

**Work-wide: 30 `[so printed]` occurrences at 28 sites** (two stand in both halves of one entry: `c5-v1-11` p. 114, `c5-v12-16` p. 122). **None is a Corrigenda entry:** the 16 Luke entries of the Corrigenda table (`vol7-pilot-setup.md` § CORRIGENDA, pp. 9, 16, 22, 23, 95, 114, 168, 252, 294, 300, 320, 333, 343, 346, 361, 533) are each carried by a `tr-corrigenda` (15) or `tr-corrigenda-2` (1, `c1-v26-38`, which owns pp. 22 and 23) in the chunk that owns the page: **16 of 16 applied, none left as `[so printed]`.** The Corrigenda has no Luke entry after p. 533; the next is p. 624 (the Threni, the Appendix's).

## PASS 2: mechanical suite. CLEAN: every resume START-HERE figure reproduced, no divergence

| tool | result | resume "Verification denominators at the work close" |
|---|---|---|
| `check-vol5-apparatus.py --volume=vol7` | **132 chunks, 7,413 entries**, every page 1..N, pp. 3-604; **no page PENDING**; **All checks passed** | 132 / 7,413 ✓ |
| `check-vol5-census.py --volume=vol7` | vol7 **132 on disk / 132 in ledger**; **323 runovers (280 gutter / 43 page)**; **125 positive, 7 negative**; "Rosters agree" | ✓ |
| `polish-style-scan.py --volume 7` | **CLEAN (vol7, 132 files)** | ✓ |
| `validate-chunk.py` on all 132 | **132 checked, 0 failed** | OK ✓ |
| `build-citations.py --out/--qa` to the scratchpad | 2,450 chunks scanned; **49,537 ledger records** (scripture 34,639 · crossref 13,731 · authority 1,167); **QA 213**; anaphora 2,379 within-chunk + 86 cross-chunk, **unresolved 452**; coordinate ibid. 495 (390 honoured / 105 unresolvable); printed slips (r.57 C2) 23 annotated, 0 stale. **Both outputs byte-identical (`cmp`) to the tracked `index/citations.tsv` and `manual-review/citation-qa-report.md`** | 49,537 / QA 213 / 452 ✓ |
| `site/scripts/build-content.mjs` → `build-index-json.py` → `build-content.mjs` | **19 books, 2,449 questions, 2,449 translated** (both runs); **crossref index 1,944 chunks cited, 11,661 backlinks**; goto 2,449 chunks / 5,589 printed pages; authorities 89 / 441 / 19,855 | 2,449/2,449; 1,944 / 11,661 ✓ |

`KNOWN_TOTALS_VOL7` holds **602 pages, pp. 3-604, none missing, none zero, sum 7,413** (read from `tools/check-vol5-apparatus.py`); the checker prints 602 `ok` page lines and no `PENDING`.

The interval's growth over the p. 540 figures:
- entries +891 (6,522 → 7,413); `tr-` notes +11 (93 → 104);
- runovers +38 (285 → 323): **33 gutter + 5 page**. The five page-crossings are **p. 541 n. 14 · 554 n. 16 · 556 n. 15 · 575 n. 11 · 595 n. 12**, as the resume's item 14 lists them;
- citations +1,316 (48,221 → 49,537); anaphora unresolved +10 (442 → 452); QA flat at 213;
- crossref +27 chunks cited / +128 backlinks; build +13 (2,436 → 2,449); goto +64 printed pages (pp. 541-604).

**Generated files.** `git status --short` before and after the whole suite: `?? .claude/settings.local.json` only. `build-citations.py` was pointed at the scratchpad. `build-index-json.py` and `build-content.mjs` write only gitignored files. Nothing tracked changed, so **no `git checkout` restore was needed or made.** `index/authorities.tsv` was not regenerated: it holds **0 rows for `bon-luc-c22…c24`** (75 for Cap. XXI), owed before the next deploy (sheet item 159). `vercel build` not run. No step was skipped.

## PASS 3a: read-through / consistency over the 13 interval chunks. SEVEN defects the builders did not record (N-1..N-7); the one recorded structural defect confirmed

Old ground (pp. 3-540, 119 chunks) is byte-unchanged since the p. 540 gate closed: `git diff --stat 38a5a75 HEAD -- vol7/` lists only the 13 interval files, all pure additions (6,055 insertions, 0 deletions).

**How pass 3 was run.** By script over the rendered region of every chunk (bodies ¶-aligned La/En; apparatus entry-aligned), not by a reader fleet: a fleet over the work's text is a six-figure token job and Wilson's standing rule asks for his own word before one. Every finding below was then read by eye at its site. What a script cannot see (a mistranslation that keeps the right words) is not covered beyond the register census; that is the pass's stated limit.

### Per-chunk La/En parity (the 13, computed from the files)
- **Anchors:** in all 13 the `[^pN-n]` sequence is identical La/En, unique, in page/note order, and the anchor set equals the def set (891 = 891). Every def has both a **La.** and an **En.** half. `pdf_pages` = printed + 26 in all 13.
- **Page markers:** identical La/En in all 13, and equal to `printed_pages`.
- **¶ numbers:** La = En in all 13, and each chunk's ¶s run exactly over its frontmatter `paragraphs` range with no gap.
- **`####` headings:** La = En in every chunk (4 · 0 · 1 · 1 · 5 · 1 · 3 · 1 · 1 · 5 · 4 · 1 · 1 = 28). Equal to the manifest's `headings` cell in 12 rows; **`c22-v47-71` has 5 against the cell's 4**: the 559L t3 *De comprehensione Christi dicuntur duo.* (l. 34) is in the chunk and missing from the cell, as its builder recorded [513]. Sheet item 143.
- **Guillemets:** « = » in 12 chunks, La and En alike. `c23-v32-43` Latin has 89 « / 88 » : ¶ 51's unclosed Ambrose quotation, transcribed as printed and recorded by the builder [539].
- **Verse tags:** the La and En `(Vers.` sequences agree in every ¶. No English `(V. N.)` body tag in any of the 132. Counts 12 · 10 · 13 · 8 · 24 · 12 · 19 · 11 · 12 · 11 · 20 · 10 · 9 (= 171). Every tag's number falls inside the chunk's `verses`.
- **Untranslated Latin in the English:** a screen for Latin function words standing outside italics in every English ¶ and every **En.** half returns **zero hits** in 891 entries + 13 bodies. No **En.** half repeats its **La.** half. Digit parity La/En per entry: four differences, all right (p. 562 n. 5's gloss repeats "John 18"; p. 573 n. 8 "the first Nocturn" for *I. Noct.*; p. 585 n. 1 "43:5 f." for *43, 5. 6.*; p. 603 n. 7 "*Sermon* 4" beside a bracketed supply).
- **Titles:** `title_la` equals the manifest's cell in all 13 (final point dropped) and occurs verbatim in the chunk's Latin.
- **⚠ Paragraph shape — N-6, N-7** (sheet items 146, 147):
  - **N-6. `c24-v1-12` Latin ll. 80/81: a hyphenated word left broken across a hard line with no page marker between:** *« Evangelista non privat mu-* ⏎ *lierem laude …* The site's data file carries it as `mu-\nlierem`, which a browser shows as **"mu- lierem"**. The page markers of the chunk stand at ll. 71 and 86, so this is a column break kept by mistake, not a page turn.
  - **N-7. Stray hard line breaks inside a Latin paragraph:** `c24-v1-12` ll. 53/54 (¶ 5); `c24-v44-53` ll. 45/46, 54/55, 63/64 (¶ 60's continuation, ¶ 63, ¶ 66). A soft break renders as a space, so nothing shows; the file shape is off (La 38 / En 36 lines; La 24 / En 21). `c23-v44-56` ll. 64/65 and 131/132 are the two lines of a distich in a blockquote and are right. `c24-v44-53` also has a blank line between `## English` and its first page marker (l. 69; harmless).

### Register census, pp. 540-604 (rendered region only)

| Latin | ruling | what the census found |
|---|---|---|
| *conficere* (the Sacrament) | unruled; item (489) set "confect" | **N-1: `c22-v1-13` ¶ 10 (l. 132) renders *confecit* "consecrated" twice** (*de azymo confecit*; *confecit de fermentato*), beside *sacravit* "consecrated" in the same paragraph. `c22-v14-23` ¶ 25 keeps the two apart in one sentence (*consecravit et … formam consecrandi* "consecrated" / *confecerit* "confected"). The chunk was built before (489) was set; its Notes do not disclose the site. Sheet item 131 |
| *incredulitas* | r. 55 "unbelief" (47 of 50 work-wide) | **N-2: `c24-v1-12` "incredulity" at ¶ 9 (l. 136), ¶ 14 (l. 154, Gregory) and p. 591 n. 1 (l. 374, ×2).** Its Notes list "*incredulitas* 'incredulity'" as a house word; ruling 55 says "unbelief". Sheet item 148 |
| *benignitas* | rr. 32 / 45 "kindness", into quotations too (63 of 66) | **N-3: `c23-v32-43` "the benignity of the Crucified" ×2 (ll. 88, 98).** Its Notes list "*benignitas* 'benignity'". Sheet item 149 |
| *infidelitas* | r. 71 "faithlessness" | **N-4: `c22-v24-38` p. 553 n. 7 (l. 328) *infidelitatis frigus* "the cold of infidelity"**, undisclosed. With it the four old-ground lines ruling 103 carried "for a later docket". Sheet item 150 |
| *informatio* | r. 12 "formation" (63 of 65) | **N-5: `c22-v39-46` ¶ 51 (l. 62) *informationem discipulorum* "the informing of the disciples."** Its builder's item [509] offers "informing" against *eruditio*; ruling 12 already has the word. Sheet item 151 |
| *comprehensio / comprehendere* (the arrest) | r. 32's row "lay hold of" | "apprehension / apprehend" at every site of `c22-v47-71` → `c23-v44-56` (23 La sites), the Douay's word at Luke 22:54; **`c22-v1-13` ¶ 2 (l. 108) "he was laid hold of" for the same arrest**. Sheet item 138 |
| *divulgatio / divulgare* | r. 32's row "spread abroad" | 23 of 28 La sites "spread abroad"; **`c24-v1-12` ¶ 1 (l. 102) "divulging"** [550] and, on old ground, `c2-v1-7` ¶ 1 (l. 101) "divulged" (undisclosed). Luke 1:65 "noised abroad" ×2 is the Douay. Sheet item 137 |
| *firmamentum* | unruled | "firmament" at `c24-v33-43` ¶ 42, p. 598 n. 4, `c24-v44-53` ¶ 56 and `title_en`; old ground: the sky ×2 (`c21-v25-27`), Wis. 4:3 "foundation" (the Douay), I Tim. 3:15, `c2-v21-24` ¶ 49 "firmament", and **`c16-v22-31` p. 424 n. 6 *fidei firmamentum* "the firm support of faith"**: the same phrase, another English. Sheet item 134 |
| *firmitas* | — | "firmness" 18 of 18 work-wide |
| *probabilis / probabilitas* | unruled | "provable / provability" at the 4 body sites + 2 glosses of Cap. XXIV; "probable / probably" at the work's 16 other sites (opinions). Sheet item 135 |
| *virtuosus* | r. 47 by extension | 20 La sites work-wide: "virtuous" 12, "powerful" 6 on old ground (`c13-v10-17` ×3, `c14-v1-6`, `c17-v11-19`) + `c23-v13-31` ¶ 36; `c23-v32-43` ¶ 48 "virtuous" (patience). The split by sense is older than the interval. Sheet item 139 |
| *poena* | r. 95 | "punishment" throughout; "pain" at `c23-v13-31` ¶ 30 (*cum murmure, poena et violentia*) [529] and Job 16:11 "pains" (`c22-v47-71` ¶ 75, the Douay). *punitio* "punishment" 9 of 9 work-wide. Sheet item 140 |
| *consecrare / sacrare* | unruled | "consecrate" at every verbal and nominal site work-wide (32 La forms); the adjectives *sacratissimus*, *sacratior* "most sacred", "more sacred". Sheet item 136 |
| *eucharistia* | unruled | 7 La sites work-wide (3 on old ground), "eucharist" lower case at all 7. Sheet item 131 |
| *pietas / pius* | rr. 12, 31, 86, 99 | 6 `tr-pietas` in the interval, 5 at the chunk's first divine site in the body, **1 inside an apparatus half** (`c24-v44-53` p. 602 n. 4), the work's only one so placed. Zero "godl-". Sheet item 141 |
| *lumen* | rr. 32, 50, 78-80 | 4 `tr-lumen`; Luke 22:56 *ad lumen* "light" (the verse, nothing leans) [516]; `c23-v44-56` ¶ 54 the eclipse, "lumen" + note [544] |
| *redarguere* | r. 56 "convict" | `c23-v32-43` ¶ 49 Eph. 5:11 "reprove" (the Douay's verse; nothing leans). 45 of 46 work-wide "convict" |
| *supplicium* | r. 94 "penalty" | at every interval site |

**Mechanically, in the 13 chunks' rendered English:** zero "Holy Ghost" · zero "proclaim" outside *praeconium* · zero "credulity" · zero "simulation" · zero "godl-" · zero bare "intellect".

### `tr-` note inventory, pp. 540-604: 11 notes, every def anchored exactly once, every anchor defined, NO new id
`c22-v1-13` pietas (¶ 7) · `c22-v39-46` pietas, lumen (¶ 58) · `c22-v47-71` pietas (¶ 64), lumen (¶ 66) · `c23-v13-31` pietas (¶ 22) · `c23-v32-43` pietas (¶ 41) · `c23-v44-56` lumen (¶ 54) · `c24-v44-53` lumen (¶¶ 56 / 58), pietas (p. 602 n. 4 **En.**), vacare (¶ 66). No `tr-` anchor in any Latin body.

### Frontmatter / manifest continuity, pp. 540-604: no gap, no overlap, no abutment
- **Every one of the 13 seams shares exactly its seam page:** pp. 540 (from `c21-v28-38`), 544, 549, 555, 558, 565, 569, 575, 581, 587, 591, 598, 601. p. 604 is the work's last page.
- `division` steps 22 → 23 → 24 once each; `section` runs XXII 1-5 · XXIII 1-4 · XXIV 1-4. `paragraphs` restart at 1 at each capitulum and are contiguous. **Last ¶ per capitulum: XXII 84 · XXIII 72 · XXIV 66.** Each capitulum closes on Luke's last verse (71 · 56 · 53).
- Every chunk's `verses`, `paragraphs`, first and last page equal its manifest row. **`confidence`: all 13 `high`**; five were drawn `low` and promoted by their builders under ruling 39 (sheet item 144). **No `low` row remains in the manifest.**

### Hand-offs at every shared page (file ownership derived from the defs)
| page | A nn. / B nn. | page | A nn. / B nn. |
|---|---|---|---|
| 540 | c21-v28-38 1 / c22-v1-13 2-10 | 575 | c23-v13-31 none / c23-v32-43 1-11 |
| 544 | c22-v1-13 1-14 / c22-v14-23 15-17 | 581 | c23-v32-43 none / c23-v44-56 1-13 |
| 549 | c22-v14-23 1-11 / c22-v24-38 12 | 587 | c23-v44-56 1-4 / c24-v1-12 5-12 |
| 555 | c22-v24-38 1-8 / c22-v39-46 9-12 | 591 | c24-v1-12 1-7 / c24-v13-32 8-11 |
| 558 | c22-v39-46 1-10 / c22-v47-71 11-13 | 598 | c24-v13-32 1-2 / c24-v33-43 3-16 |
| 565 | c22-v47-71 1-12 / c23-v1-12 13-14 | 601 | c24-v33-43 1 / c24-v44-53 2-12 |
| 569 | c23-v1-12 1-9 / c23-v13-31 10-13 | 604 | c24-v44-53 1-7 / the work ends |

On every page the two halves make one contiguous 1..N register, and the apparatus checker confirms N against `KNOWN_TOTALS_VOL7`. pp. 575 and 581 are the interval's two leaves where the outgoing chunk holds no note (the heading stands at ~0.11 of the leaf).

## PASS 3b: WORK-WIDE, all 132 chunks, scripted. THREE classes no gate has seen (W-1..W-3), two smaller ones (W-4, W-5); the structural checks all clean

### Structural checks (clean)
- **Seams:** 131 seams. 128 share exactly their seam page; three are leaf-edge seams where the next chunk opens at the head of the next page (`c6-v20-26` 152 / `c6-v27-31` 153; `c9-v10-17` 224 / `c9-v18-27` 225; `c14-v1-6` 361 / `c14-v7-11` 362), old ground, passed at the p. 188 / 288 / 381 gates. No page is owned twice and none is unowned (the apparatus checker's 602 page lines).
- **Paragraphs:** contiguous inside every capitulum, restart at 1 at each of the 24. **Last ¶ per capitulum, from the built files: I 144 · II 111 · III 63 · IV 98 · V 85 · VI 111 · VII 84 · VIII 99 · IX 111 · X 80 · XI 102 · XII 88 · XIII 76 · XIV 69 · XV 52 · XVI 61 · XVII 62 · XVIII 66 · XIX 75 · XX 56 · XXI 60 · XXII 84 · XXIII 72 · XXIV 66 = 1,975 numbered paragraphs** (the setup sheet predicted ≈ 1,950). Each figure agrees with the stage notes' measured value and with the gate rulings (41, 65, 89, 100-101, 123). **The setup table itself (`vol7-pilot-setup.md` ll. 55-68) still prints ten superseded cells** (VI 109, VIII 98, and eight `~` estimates): a records item, sheet item 153.
- **Registry:** `lucam.divisions` in `site/scripts/build-content.mjs` holds **0 "Prooemium" and 1-24 "Capitulum I … XXIV", complete.**
- **`KNOWN_TOTALS_VOL7`:** complete (pass 2).
- **`[so printed]` against the Corrigenda:** clean (pass 1).
- **Translator's notes:** 104 in the work: `tr-lumen` 29 · `tr-pietas` 28 · `tr-corrigenda` 15 + `tr-corrigenda-2` 1 · `tr-vacare` 12 · `tr-evangelizare` 8 · `tr-praeceptor` 7 · `tr-excessus` 2 · `tr-annuntiare` 2. **Every def is anchored exactly once in its chunk and every anchor is defined; no `tr-` anchor stands in a Latin half.** 92 are anchored in an English body, 12 in an **En.** apparatus half (lumen 6, corrigenda 5, pietas 1). The standing opening sentence is word-identical in all 29 `tr-lumen`, all 12 `tr-vacare`, and in `tr-pietas` in three licensed variants (23 plain · 3 with *pie* · 2 with *impietas*); the rest of each note is site-specific, as designed. An explicit divine *pietas* without a `tr-pietas` stands in one chunk only, `c16-v9-18` (*ad pietatem divinam*, kept without a note by ruling 99).

### W-1. The Scripture-citation form: three forms in the English bodies (sheet item 132)
`CLAUDE.md` l. 3501 (the scholastic-formulae table; Vol VI rulings 98, 106): *Isaiae vigesimo quarto* → "Isaias, the twenty-fourth chapter", **never the bare "the twenty-fourth"**. Vol VII ruling 11 carries the Vol VI register unchanged. Census of the 132 English bodies:

| form | sites | chunks |
|---|---|---|
| **A** "John, the sixth chapter" (the rule) | ≈ 6,700 | the form of the other 117 chunks |
| **B** cardinal, "John six", "Wisdom sixteen" | ≈ 426 on 134 lines | 7 whole chunks: `c9-v10-17` (48) · `c10-v4-16` (81) · `c10-v17-24` (55) · `c10-v25-37` (64) · `c10-v38-42` (44; and 3 of form A) · `c11-v1-4` (58) · `c11-v5-13` (76) |
| **C** bare ordinal, "Romans the sixth", "Matthew, the twelfth" | ≈ 237 on 81 lines | 3 whole chunks: `c9-v18-27` (58) · `c11-v14-26` (92) · `c11-v27-32` (45); mixed into form A in `c17-v1-4` (11) · `c17-v5-10` (12) · `c17-v11-19` (13); one each in `c9-v28-31` (l. 75), `c9-v46-56` (l. 96) |

**≈ 663 sites on 215 lines in 15 chunks, pp. 221-299 and 425-437.** The run Cap. IX ¶ 18 → Cap. XI ¶ 62 is ten consecutive chunks with not one rule-form citation. With form B goes "First Corinthians ten" for the work's "the first to the Corinthians, the tenth chapter" (33 "First / Second X" in 6 chunks against 871 of the house form). None of the p. 288, p. 381 or p. 472 gate papers mentions it (grep "cardinal", "bare ordinal": nothing). The figures are a regex census read by eye on samples (three false positives removed: `c3-v23-38` l. 82, `c22-v47-71` l. 156, `c24-v33-43` l. 85); the apply script's dry run fixes them.

### W-2. Translator's notes that cite the project's own rulings to the reader (sheet item 133)
A `tr-` note renders on the page in the translator's voice. **42 of the 104 notes, in 37 chunks, cite a ruling number**: all 28 `tr-pietas` ("(ruling 12: the six mercy nouns stay six words)"; five add "ruling 86", `c16-v1-8` "rulings 31, 86", `c24-v44-53` "ruling 31"), 7 `tr-lumen` ("ruling 50", "rulings 50, 79", "rulings 32, 50, 79"), 3 `tr-evangelizare`, 2 `tr-corrigenda`, `tr-vacare` at `c11-v14-26`, `tr-excessus` at `c21-v28-38`. Several also name a chunk id in code type ("the `c4-v38-44` precedent", "the `c9-v28-31` note") and 11 say "this chunk". A reader has no "ruling 12". Seven of the 42 are in the interval, in six chunks (`c22-v1-13`, `c22-v39-46`, `c22-v47-71`, `c23-v13-31`, `c23-v32-43`, and two in `c24-v44-53`). No gate has ruled on it; the notes for pp. 3-540 are live.

### W-3. Hyphenated words broken across a hard line with no page marker (sheet item 146)
Eighteen places in 13 chunks where a line ends on a hyphen and the next line carries the rest of the word, with no `<!-- page N -->` between (the page-turn hyphen, which the site rejoins, is a different shape and is not counted): Latin ×16 (`c1-v5-17` l. 80 · `c2-v36-39` l. 41 · `c5-v12-16` ll. 56, 71 · `c6-v39-49` l. 80 · `c8-v34-39` l. 51 · `c9-v1-9` l. 58 · `c10-v4-16` ll. 77, 90 · `c11-v27-32` l. 60 · `c11-v42-54` ll. 36, 49, 82 · `c12-v8-12` l. 41 · `c15-v11-20` l. 45 · **`c24-v1-12` l. 80**) and English ×2 (`c5-v12-16` l. 129 · `c12-v49-59` l. 105 "the twenty- ⏎ sixth chapter"). The built `content.json` carries them with the newline (`significa-\ntur`, `mu-\nlierem`), which shows as "significa- tur". At `c5-v12-16` ll. 71 / 129 the break also splits an italic span (`*mor-` ⏎ `*bum leprae;*`). `validate-chunk.py` and the style scan pass all eighteen. Not looked at in a browser (this machine's browser tools are out); the evidence is the data file.

### W-4. House words with more than one English rendering that no ruling licenses
Built from the rulings' register rows (rr. 12, 17-19, 30, 32, 44-57, 64, 67-68, 71, 82, 85, 93-97, 105-116) and the gate items; some forty rows run over all 132 chunks. **Clean at every site:** *timoratus* 5 / 5 · *largitas* 11 / 11 · *credulitas* 23 / 23 · *cautela* 26 / 26 · *firmitas* 18 / 18 · *punitio* 9 / 9 · *medicamentum* 10 / 10 · *supplicium* "penalty" at every site. **Off the row and not licensed** (each read at its site): *incredulitas* (N-2), *benignitas* (N-3), *infidelitas* (N-4 + ruling 103's four), *informatio* (N-5), *divulgare* (`c2-v1-7` ¶ 1 + `c24-v1-12` ¶ 1), *comprehendere* of the arrest (`c22-v1-13` ¶ 2), *conficere* (N-1), *fidei firmamentum* (`c16-v22-31` p. 424 n. 6). **Recorded, no edit asked:** *informativus* "informing" (`c11-v5-13` ¶¶ 18, 25) beside "forming" (`c16-v9-18` ¶ 25); *comprehendere* of a seizure "seize" at five old-ground sites (`c5-v17-26`, `c11-v42-54`, `c20-v19-26` n., `c20-v27-40` ¶ 46, `c21-v20-24` ¶ 31); *byssus* "fine linen" (the Douay, Luke 16:19) / "byssus" where *sindon* "fine linen" stands beside it (`c23-v44-56` ¶ 64). The rows whose off-row sites are Douay verses (*corripere*, *arguere*, *erudire*, *mirabilis*, *exsultare*, *dilectio*, *miseratio*, *clementia*, *poenitentia*, *verecundus*, *tradere*, *monumentum*, *peregrinus*, *pontifex*, *contentio*) were sampled, not exhausted: each sampled site is a verse the rulings leave on the Douay (rr. 32's preface, 43, 52, 87, 125). That sample is the pass's limit.

### W-5. The ordinal of a heading series (sheet item 154)
*Primo / Secundo / Tertio / Quarto, de …* in the 48 `####` headings that open so: "First," 17 · "Second," 11 / "Secondly," 10 · "Third," 2 / "Thirdly," 5 · "Fourth," 1 / "Fourthly," 2; *de* "of" 9 / "on" 15. One series can change form between its members: Pars IV's four t2s read "First, of the revelation" (`c24-v1-12`) · "Secondly, …" (`c24-v13-32`) · "Thirdly, on the certitude" (`c24-v33-43`) · "Fourthly, on the spreading abroad" (`c24-v44-53`). No ruling fixes the form.

## PASS 4: plate cleanup. REPORTED, NOTHING DELETED

`raw/vision/vol7/` (gitignored) holds **456 PNG plates, 1,781 MB**, named by printed page:

| range | files | size | status |
|---|---|---|---|
| pp. 88-471 | 384 | 1,517 MB | intervals closed at the p. 188 / 288 / 381 / 472 gates; each gate left the deletion to Wilson and none was made |
| **pp. 540-604** | 65 | ~245 MB | **this interval's**; deletable once the gate closes (every one regenerable with `python3.11 tools/extract-pages.py --volume vol7 --pages N --dpi 300`) |
| pp. 605-607 | 3 | ~12 MB | **keep:** the Appendix half-title, its blank verso and the first leaf of the *Expositio Threnorum*; the Appendix scouting sheet reads them |
| pp. 652, 655, 657, 858 | 4 | 6 MB | pilot / Corrigenda leaves (p. 858 is the Corrigenda leaf the `tr-corrigenda` notes cite; p. 652 opens the *Expositio Orationis Dominicae*); keep |

pp. 472-539 are gone (deleted after the p. 540 gate, ruling 130). No `/tmp/colcrop` directory exists. The agent's own scratch (`g604/`: scripts, two ledger copies) is in the session scratchpad. **Deletable on Wilson's word: 65 files / ~245 MB for this interval, or 449 files / ~1,762 MB if pp. 88-471 go with them.** Deleting files is a hard stop; nothing was deleted.

## Summary
- **Pass 1:** as expected. One live `[?]`, `c5-v12-16` p. 122 n. 11, La + En; no grounds found to close it. Two `[so printed]` in the interval, 28 sites work-wide, none a Corrigenda entry; 16 of 16 Luke Corrigenda entries applied.
- **Pass 2:** clean. Every resume figure reproduced: 132 / 7,413, no page PENDING; census 132/132, 323 runovers (280 / 43), 125 / 7; style CLEAN (132); validate 132 / 0 failed; citations 49,537, QA 213, both byte-identical to the tracked files; anaphora unresolved 452; crossref 1,944 / 11,661; build 2,449 / 2,449. No tracked file changed.
- **Pass 3a (the 13):** anchors, page markers, ¶ numbers, `####`, verse tags agree La/En in all 13; no untranslated Latin; titles = manifest; 13 shared seams, hand-offs contiguous; 11 `tr-` notes paired; old ground byte-unchanged since `38a5a75`.
  - **NEW, not recorded by any builder:** **N-1** *confecit* "consecrated" ×2, `c22-v1-13` l. 132 · **N-2** *incredulitas* "incredulity", `c24-v1-12` ll. 136, 154, 374 · **N-3** *benignitas* "benignity", `c23-v32-43` ll. 88, 98 · **N-4** *infidelitas* "infidelity", `c22-v24-38` l. 328 · **N-5** *informatio* "informing", `c22-v39-46` l. 62 · **N-6** `c24-v1-12` Latin *mu-* ⏎ *lierem* (ll. 80/81) · **N-7** four stray Latin line breaks (`c24-v1-12`, `c24-v44-53`). N-2, N-3 and N-5 stand in their chunks' Notes as house words; the rulings say otherwise.
  - **Recorded and confirmed:** the `c22-v47-71` `headings` cell lacks the 559L t3.
- **Pass 3b (all 132):** seams, paragraphs (1,975), registry 0-24, `KNOWN_TOTALS_VOL7`, Corrigenda and the `tr-` pairing all clean. **Found:** **W-1** the citation form, ≈ 663 sites off `CLAUDE.md` l. 3501 in 15 chunks of Cap. IX-XI and XVII · **W-2** 42 translator's notes in 37 chunks cite ruling numbers to the reader · **W-3** 18 hyphen-broken words in 13 chunks · **W-4** the unlicensed splits listed · **W-5** the heading ordinal. The setup table's ten stale last-¶ cells are a records item.
- **Pass 4:** 456 plates / 1.78 GB on disk; 65 (pp. 540-604, ~245 MB) are this interval's and deletable after the close; pp. 605-607 kept for the Appendix; nothing deleted.
