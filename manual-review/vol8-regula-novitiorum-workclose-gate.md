# Vol VIII — Opusc. XX *Regula novitiorum* WORK-CLOSE GATE (pp. 475–490; rulings 597–606) — DOCKET 607–617 AWAITS WILSON

**STATUS: RUN 2026-12-08 (Sonnet, read-only; rulings 597, 606).** Nothing was applied: no chunk, Notes, registry row, ledger file, plate, `VOL8_WORKS` flag, push, deploy, stash, deletion or memory file. The one new file besides this sheet is `tools/check-regnov-register.py` (the register script, § Scripts). The three-step ledger WAS re-run and **it DOES change git**: `index/authorities.tsv` gains **74 `bon-regnov-*` rows** (c1-2 19, c3-6 18, c7-12 16, c13-16 21) that no chunk commit wrote; it was restored to HEAD (`git checkout -- index/authorities.tsv`) and committing it is item 612. Gitignored build output (`site/src/data/*`) was regenerated in place by `build-content` / `build-progress`. **Scope:** `vol8/bon-regnov-c1-2` (pp. 475–479, 40 entries), `c3-6` (479–483, 42), `c7-12` (483–487, 32), `c13-16` (487–490, 32): **146 entries**, the scouting sheet's count.

**How to answer.** "Approve all" takes every ⭐ (items 616 and 617, Opusc. XXI model + go and the push, carry no ⭐: each is Wilson's own OK, separately; there is no deploy item, ruling 488 holds deploys to the Vol VIII close; the site is NOT git-connected, so a push never deploys). Otherwise give the item number and the option letter. Vol VIII rulings run to 606, so this docket is numbered **607–617**. This gate proposes no J-item.

## Verdicts

| # | check | result |
|---|---|---|
| 1 | Seams, chunk boundaries, flagged sites (plate) | every seam and boundary read agrees with the chunks; **D2** (c1-2 has no page-477 / page-478 markers); clipped margins pp. 483 L, 484 R, 488 L/R agree |
| 2 | Worn type under 501, four chunks | **D1**: 22 kept forms sampled at 2× all decisive (no over-keeping); but 3 of ~14 "read sound" sites read as non-words at ≤ 2× (`primus` p. 482, `humiliter` p. 479, `humilis` p. 487) and c7-12 reports zero worn forms on pp. 486–487 |
| 3 | Register across four chunks | scripted; **one English word per term**, no inconsistency; chapter titles and the seven new rows hold |
| 4 | Totals, titles, Preface, Cap. III ¶, Explicit | PASS (146; "Cap. 1–2" … "Cap. 13–16", in order; Preface, unnumbered Cap. III ¶, Explicit all rendered); **D3** (stale "TWENTY-ONE" heading, form count) |
| 5 | Notes lines 601 / 602 | PASS (additamentum rendered in full and one Notes line; one-home line in c1-2, cross-referenced in the others) |
| 6 | Corrigenda | all three applied; **no other row** for pp. 475–490 on p-758 (plate read at full size) |
| 7 | Rule fragments | 52 guillemet fragments checked, **0 FAIL**, 1 PASS, 1 VARIANT, 50 NONRULE; **D4** (c7-12 Cap. VIII ¶ 2 is NONRULE 0.54, builders and resume call it a variant) |
| 8 | Ledger three-step | **changes git** (74 rows, `authorities.tsv`); restored; item 612 |
| 9 | `VOL8_WORKS`, plates, next work | row absent, proposed (613); plates 16 files (614); 616, 617 |

## PASS 1 — build and structure

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **102 chunks, 4,913 entries, all checks passed**; per page 475 = 5 · 476 = 10 · 477 = 10 · 478 = 11 · 479 = 8 · 480 = 11 · 481 = 10 · 482 = 10 · 483 = 11 · 484 = 8 · 485 = 9 · 486 = 7 · 487 = 9 · 488 = 12 · 489 = 9 · 490 = 6 = **146**; by chunk 40 / 42 / 32 / 32 |
| `check-vol5-census.py` | 102 on disk, 102 in ledger; 308 runovers (272 gutter, 36 page); "Rosters agree"; the work's 13 lines are in `manual-review/vol8-runover-ledger.tsv` (c1-2 4, c3-6 3, c7-12 3, c13-16 3), as the scouting sheet predicted |
| `validate-chunk.py` ×4 | each "1 checked, 0 failed" |
| `check-live-flags.py vol8` | only the printed `[?]` of p. 419 n. 11 (not ours); zero in the four chunks |
| `polish-style-scan.py --volume 8` | CLEAN, 102 files |
| `node site/scripts/build-content.mjs` | **41 books**, 2,562 questions, 2,562 translated |
| `build-progress.mjs` | Tome VIII 485 / 676 pp.; prints "WORK SLUG NOT IN THE VOL V/VI MAP: regula-novitiorum" (item 613) |

**Titles and order (built `content.json`, book 41, `/regula-novitiorum`, pp. 475–490, genre Manual, unit "chapter", classis II, countLabel "a preface and 16 chapters").** Groups in order: division 1 "Preface and Chapters I–II" → **"Cap. 1–2"**; 3 → **"Cap. 3–6"**; 7 → **"Cap. 7–12"**; 13 → **"Cap. 13–16"**. Page ranges [475, 479] [479, 483] [483, 487] [487, 490].

## PASS 2 — plate spot-checks (300 dpi leaves, tiles at 2×, helper in § Scripts)

**Seams (all agree with the chunks; each tile read at 2×).**

| seam | what the plate shows | result |
|---|---|---|
| p. 478 / 479 (c1-2, Cap. II ¶ 8) | `… de inferni pelago liberaret et in cae-` ends p. 478's left… ; p. 479 opens `Et tu ingratus beneficia` | agrees; the break is mid-paragraph, `Et tu …` is unindented ¶ 8 |
| p. 479 boundary (c1-2 / c3-6) | `… sed miserentis est Dei.` closes Cap. II; centred `De confessione.` follows | agrees, nothing dropped or duplicated; nn. 1–4 / 5–8 split by anchor |
| p. 480 / 481 (c3-6) | `… quietem mentis eligere; dies` / `enim *requietionis est* ¹, et` | agrees |
| p. 481 / 482 (c3-6) | `… vinum moderate propina, ita ut,` / `cum comederis, nec pan…` | agrees |
| p. 483 boundary (c3-6 / c7-12) | `… quoniam ipsi saturabuntur in futuro` / centred `De dormitione.` | agrees; nn. 1–7 / 8–11 continuous |
| p. 485 / 486 (c7-12) | `… pulverem ante ventum portat ».` / `De tentationibus, et qua…` | agrees |
| p. 487 boundary (c7-12 / c13-16) | `… sapientior Salomone ⁴ ».` / `… ad iudicandum vel ad …` (Cap. XIII body) | agrees; nn. 1–4 / 5–9 continuous |
| p. 488 / 489 (c13-16) | `… exterius perficiat vo-` / `De silentio.` | agrees |
| p. 489 / 490 mid-sentence (c13-16 Cap. XVI ¶ 1) | `… quanto inferius` (end of p. 489) / `delectatur »; ergo per locum …` | agrees; joined as one sentence, no gap, no duplicate |

**Page markers (D2).** c1-2 carries three Latin and four English `<!-- page -->` markers for five leaves: **p. 477 has none in either language** (the leaf opens `… in oratione, quam ascensus intellectus ad | Deum ¹`, so the break sits between *ad* and *Deum*) and **p. 478 has none in the Latin** (the break sits between *pro nobis inimicis suis* and *mortuus est*; the English has its p. 478 marker). Every other Vol VIII chunk checked (the six Narbonne chunks, `bon-epoff`) has one marker per printed page. c13-16's Latin p. 487 marker also carries a long parenthetical, `<!-- page 487 (from the centred heading; …) -->`, where the English reads plain `<!-- page 487 -->`; harmless to the checks, but not the house form.

**Flagged-not-fully-checked sites.** p. 483 L margin (c7-12): plate shows `…e ser- / …e pro / …o tione.` behind a smudge, chunk `…ie ser- / …ie pro / …lo tione.`; clipped as the chunk says, nothing completed: **agrees**. p. 484 R margin: `De ⟨trim edge⟩ vi… / hun ⟨gap⟩ b…` = the chunk: **agrees**. p. 488 L `Laus obe- / dientiae.` **agrees**; p. 488 R first gloss `Malu… / priae … / tatis.` **agrees** (the clipped glyph after `Malu` is a stub; the chunk's "nothing completed" holds; the other two p. 488 R glosses, `Chr… / exemp…` and `Perf… / obedi… / descr…`, were NOT re-viewed, they are clipped, nothing completed in the chunk). p. 479 L margin glosses (c3-6's "not recoverable" statement) not re-viewed.

## PASS 3 — the worn-type rule across the four chunks (**D1**; rulings 478, 496, 501, 528, 555)

**What each chunk states.** All four state the 501 test as "at 2× or less" (c1-2 "2x or less", c3-6 "2x or less", c7-12 "at 2x or less", c13-16 "at 2x"). No "2–3×" / "3–8×" drift of the Narbonne kind appears. Kept forms: c1-2 17 stated (the list itself runs to about 20), c3-6 35, c7-12 12, c13-16 13: **77 on 16 leaves, 4.8 a leaf** (Narbonne 3.0–3.4; Opusc. XVI's 110 forms on 32 leaves).

**Sample A: 22 kept forms, each cropped at 2× (K1–K3 sheets).** c1-2: `nbique` p. 475, `quamdin` p. 476, `crnciari` and `damnatns` p. 477, `qnoniam` p. 478, `nltimum` and `trinmpho` p. 479; c3-6: `Qnia` p. 479, `solnm`, `snadere`, `larginntur` p. 481, `subrnatur` p. 482; c7-12: `qna`, `quandocnmque`, `cnm` (maxime cnm iuvenibus) p. 485; c13-16: `ocnlo`, `potins` p. 487, `plns` p. 488, `ntilitate`, `niinima`, `silucrunt`, `talibns` p. 489. **All 22 read as non-words at 2×: the kept forms are uniform and none is over-kept.** (Not matched on the plate by the helper, so not counted: c7-12 `congrne`, c3-6 `tnpero`.)

**Sample B: 14 "read sound" sites at 2×.** Sound and correctly so: `officium` (p. 476), `communem`, `quoniam` (italic) p. 483, `mortuus`, `loquantur` p. 486, `mulieribus`, `hominum` (italic) p. 487, `obedientiam` p. 488, `nunquam` p. 483 and p. 490, `mentis` p. 486. **Reading as non-words at 2× but left sound (D1):**
- p. 482 `primus` (c3-6, "the m crowded into ri-nus at 4×, a clear m at 1.7×") prints **`priinus`**: the same class as c13-16's kept `niinima` (p. 489, m as ni), read the other way;
- p. 479 `humiliter` (c1-2, listed undecidable, "`hnmiliter` at 1.5×") prints **`hnmiliter`** at 2×: the u-as-n class (`cnm`, `tnam`) kept elsewhere;
- p. 487 `humilis` (c7-12, which reports **zero worn forms on pp. 486–487**) prints **`hnmilis`** at 2×;
- borderline: p. 489 `unusquisque` (`unusquis-`, c13-16's own "borderline NOT kept" list).
A builder who varied zoom level between chunks left these sound; at the same zoom they would have been kept. This is the uniformity defect the resume forecast, small in count (three or four sites in the 14 sampled, so the undecidable lists of the four chunks, about 90 sites, are the population to re-test) and mostly in c1-2 and c7-12.

**Treatment (item 607).** The 555 method, bounded: a ≤ 2× re-read of the **undecidable / "read sound" lists of all four chunks and of c7-12 pp. 486–487 whole** (the leaf pair with zero forms), restoring decisive non-words as printed with "(so printed)" and the sound reading; English unchanged; the c13-16 "remain a gate item" sentence replaced by the uniform 501 sentence. Cost ≈ 0.08–0.12M Sonnet, no API.

## PASS 4 — apparatus, census, ledger totals

As Pass 1: **146 entries**, per-page counts exact, `KNOWN_TOTALS_VOL8` 475–490 filled, shared leaves p. 479 (4 + 4), p. 483 (7 + 4), p. 487 (4 + 5) continuous and every label `p<page>-<n>` present once. 13 runover lines (12 gutter, 1 page), no page-crossing note other than p. 477 n. 10. The three printed worn footer numerals (p. 483 n. 6 `⁰`, p. 489 n. 8 `⁶`, and the closed `⁸`-like numerals of c7-12) are labelled by anchor and sequence. **D3:** c1-2's Notes heading reads "**TWENTY-ONE** APPARATUS ENTRIES IN THIS CHUNK" while its own per-page map sums to **40** (and says "That is 40 entries"); the Notes' "17 forms" is also short of the forms the paragraph lists (about 20). Wording only.

**Preface, unnumbered paragraph, Explicit (600).** Latin `### Praefatiuncula.` / English `### Preface`; Cap. III's closing paragraph (*Et sit confessio tua frequens …*, p. 480) stands unnumbered in both languages, Cap. III–VI numbers restart at 1; Latin `### Explicit Regula novitiorum.` / English `### Here ends the Rule for Novices.` The three title anchors (Cap. VIII n. 1, XIV n. 1, XVI n. 7) sit on the headings in both languages.

## PASS 5 — register across the four chunks (rulings 603, 505, 551/567/577/582, 430)

**Method.** `python3 tools/check-regnov-register.py` (new): Latin and English body paragraphs aligned per chunk (13/13, 13/13, 13/13, 11/11 after ignoring page markers), per-term English renderings, plus `--titles` for the chapter-title pairs and `--ctx "<label>"` for sentences.

**Result: one English word per term, no inconsistency.** *honestas / honestus / honeste*: "seemliness" / "seemly" (14 paragraphs, no "honour" / "honest"; Cap. X "On Keeping Seemliness"); *servitium*: "service(s)" (Cap. VIII title "On Services"; the one miss is *servitus* "servitude of the devil", a different word); *servire*: "serve"; *comestio / comedere*: "eating" / "eat" (Cap. V "On Eating"); *paropsides*: "dishes" ×2; *appodiare*: "lean"; *Religio / Religiosi*: by sense ("the religious life", "a religious", "all religious"; "this religious order" nowhere; no "religion"); *obedientia*: "obedience" / "obey"; *praelatus*: "prelate(s)"; *subditus*: "subject(s)"; *saeculares*: "seculars"; *Fratres*: "Friars" (capital, all nine; the two "brother" are "Pray, brother" and the *festuca fratris* verse); *Regula*: "the Rule"; *Missa*: "Mass"; *Completorium*: "Compline"; *Matutinum*: "Matins"; *cella*: "cell"; *refectorium*: "refectory"; *chorus*: "choir"; *collegium*: "company"; *Ordo noster*: "our Order". The Narbonne terms *Discreti*, *Guardianus*, *Vicarius* do not occur in the work. **Chapter titles** match the scouting sheet's table in all sixteen, Latin and English, and the frontmatter `title_en` of each chunk; "Preface", "Rule for Novices", the Explicit as ruling 600. Nothing proposed; item 611 records it.

## PASS 6 — Notes lines 601 and 602

**601 (c13-16 Notes, "THE VATICAN ADDITAMENTUM"):** the editors' verdict (*ab aliena manu conscriptum*, *manifeste non ab auctore libelli*, in none of their codices) is stated, the narrative is rendered in full, Latin and English (about 330 words), as the second and third paragraphs of n. 6 (p. 490), no attribution label on the work. **602 (c1-2 Notes, "One home"):** not David of Augsburg's *De institutione novitiorum*; never title this "Institution"; *Regula* here a manual of conduct for novices; c3-6, c7-12 and c13-16 carry "Attribution and one home (rulings 601, 602)" lines pointing back. No second host for the work found in the repo; address `bonaventure.wrootpress.com/regula-novitiorum/…`. PASS.

## PASS 7 — Corrigenda (ruling 604; 420 shape)

All applied and recorded: **p. 483 n. 4** (c3-6: `[Corrigenda: …]` in the Latin and English of the note, translator's note `tr-corrigenda-p483` quoting the printed ending), **p. 483 n. 9** (c7-12: same, `tr-corrigenda-p483-n9`), **p. 484 comma** (c7-12: Latin `ac in caelis, a cella`, marker `tr-corrigenda-p484` on the English, the printed reading quoted). **p-758 read at full size** (rows between p. 446 and p. 509, 1× crop): `446 nota 4`, `483 nota 4`, `483 nota 9`, `484 col. II lin. penultima`, `509 col. I lin. 40`, `525 nota 6`: **no other row for pp. 475–490**, and none for the Prolegomena rows' effect here (the Sbaralea line *Nunc de singulorum …* is not quoted in any Notes line). c13-16's note that "the text-layer list stands" is now confirmed on the plate.

## PASS 8 — Rule fragments (rulings 494/521/604, 596 table)

`python3 tools/rule-concordance.py check vol8/bon-regnov-<chunk>.md --verbose`, four runs, **exit 0 all, no FAIL.** c1-2 **12** (12 NONRULE); c3-6 **10** (1 VARIANT, 9 NONRULE); c7-12 **13** (13 NONRULE); c13-16 **17** (1 PASS, 16 NONRULE). **Together 52: 1 PASS, 0 FAIL, 1 VARIANT, 50 NONRULE.** The three Rule lifts compared by hand against `bon-exreg-c5-6`: **Cap. XVI ¶ 1** (« Let the Friars appropriate nothing to themselves, neither house nor place nor any thing ») word for word with Rule block 2 (PASS); **Cap. VI ¶ 2** (VARIANT 0.56, « befits a servant of God and a follower of most holy poverty », singular for the Rule's "servants … followers", as the Notes say); **Cap. VIII ¶ 2** (« the Friars ought to serve them, as they would wish to be served ») word for word with Rule block 3 apart from plural *eis* for *ei* and the dropped *alii* / "the other". **D4:** the c7-12 fragment scores 0.54, under the checker's 0.55 cut, so it reports NONRULE where the resume and the scouting sheet say VARIANT; c7-12's own Notes already say so and no `LISTED_EXCEPTIONS` entry is needed. Record only.

## PASS 9 — ledger three-step (ruling 282), re-run

`python3.11 tools/build-citations.py` → `build-authorities.py` → `build-index-json.py`: "printed slips (r.57 C2): 87 annotated, 0 stale"; 2,034 chunks cited, 12,141 backlinks. **`git status`: `index/authorities.tsv` +74 rows, all `bon-regnov-*` (`bon-regnov-c1-2 8 p475-4 bernard sermones … Bernardi … Serm. 25.` and so on).** `index/citations.tsv` and `index/works.tsv` did not move (the `bon-regnov` row and the citation rows are already committed). The file was restored to HEAD; item 612 commits the re-run (diff `authorities.tsv` only, then commit). No `CROSSREF_SLIPS` entry is proposed: the chunks' own check found every cross-reference resolved, and the printed `supra pag. 44 / 48 / 432 / 480` pointers (p. 489 n. 9, p. 490 n. 1, p. 488 n. 9, p. 490 n. 4) cite this edition's own pages and resolve (c13-16 Notes), unlike the Narbonne Ehrle / Salimbene page numbers.

## PASS 10 — registry, plates, next work

**`VOL8_WORKS` (`site/scripts/build-progress.mjs`).** Absent (the warning above). Proposed line, after the `epistolae-officiales` row: `{ slug: "regula-novitiorum", title: "Rule for Novices", first: 475, last: 490, complete: true, classis: CLASSIS_II }, // Vol VIII rulings 597-606; complete: true at the work-close gate (item 613, 2026-12-08)`.

**Plates, pp. 475–490: 16 files, 33,102,767 bytes (≈ 31.6 MiB)**, gitignored and regenerable (`extract-pages.py`, PDF = printed + 132): `raw/vision/vol8/p-475.png` through `p-490.png`, every page, none skipped. **Keep `p-491.png`** (1,655,750 bytes; Opusc. XXI starts there; pp. 492–498 are not extracted yet). p-758 is not touched.

**Opusc. XXI.** *Epistola continens viginti quinque memorialia*, setup table pp. 491–498 (8 leaves, 6.2K words; Prologus + 25 numbered *memorialia*), PDF 623ff (+132). p-491 is the display leaf (`OPUSCULUM XXI.` / `EPISTOLA CONTINENS` / `VIGINTI QUINQUE MEMORIALIA ¹`, `PROLOGUS.` at ≈ 0.34 per the XX sheet).

## DOCKET: items 607–617 (each answerable in one word; ⭐ = recommendation)

### A. Defects (607–610)

**607. ⭐ D1: one worn-type rule, 501 uniform (Pass 3).** Bounded ≤ 2× re-read of the undecidable / "read sound" lists of all four chunks (about 90 sites) and of c7-12 pp. 486–487 whole; restore decisive non-words as printed, listed "(so printed)" (known: `primus` p. 482 `priinus`, `humiliter` p. 479 `hnmiliter`, `humilis` p. 487 `hnmilis`; `unusquisque` p. 489 borderline); replace c13-16's "remain a gate item" sentence by the 501 sentence; English unchanged. Then `validate-chunk` ×4, apparatus and census, `build-content`, `tsc`, `rule-concordance check`. Cost ≈ 0.08–0.12M Sonnet, no API; 614 waits. *Options:* (a) as above; (b) all 16 leaves at ≤ 2× (≈ 0.2–0.3M); (c) leave (not recommended: the same word class is kept in one chunk and read sound in another). ⭐ **(a).**

**608. ⭐ D2: page markers in c1-2 (Pass 2).** Add `<!-- page 477 -->` to the Latin and English (between *ad* | *Deum¹* / *to* | *God¹*) and `<!-- page 478 -->` to the Latin (between *pro nobis inimicis suis* | *mortuus est*); normalise the c13-16 Latin p. 487 marker to `<!-- page 487 -->`. Then `validate-chunk` and `build-content`. Mechanical, ≈ 0.01M. *Options:* (a) fix; (b) leave. ⭐ **(a).**

**609. ⭐ D3: c1-2 Notes wording.** "TWENTY-ONE APPARATUS ENTRIES" → "FORTY" and the "17 forms" count to the number the paragraph lists. *Options:* (a) fix; (b) leave. ⭐ **(a).**

**610. ⭐ D4: Rule-fragment record.** c7-12 Cap. VIII ¶ 2 is NONRULE (0.54) under the checker, a variant in substance (plural *eis*, dropped *alii*), already so stated in c7-12's Notes; no `LISTED_EXCEPTIONS` entry; 52 fragments, 0 FAIL. *Options:* (a) record; (b) rule otherwise. ⭐ **(a).**

### B. Ratifications and records (611–612)

**611. ⭐ Register recorded as built (Pass 5)**: one word per term across the four chunks, the seven new rows (*Praefatiuncula* "Preface", *Regula novitiorum* "Rule for Novices", *honestas* "seemliness", *servitium* "service(s)", *comestio* "eating", *paropsides* "dishes", *appodiare* "lean") and the sixteen titles ratified as applied (603); binding on Opusc. XXI–XXIV. *Options:* (a) record; (b) rule otherwise. ⭐ **(a).**

**612. ⭐ Commit the three-step ledger (Pass 9).** `python3.11 tools/build-citations.py && python3.11 tools/build-authorities.py && python3.11 tools/build-index-json.py`; the diff must be `index/authorities.tsv` only (+74 `bon-regnov-*` rows); commit it. *Options:* (a) as above; (b) leave out. ⭐ **(a).**

### C. Registry, plates, close (613–615)

**613. ⭐ `VOL8_WORKS`: add the `regula-novitiorum` row, `complete: true`, pp. 475–490, Classis II** (line in Pass 10). *Options:* (a) add with `complete: true`; (b) `complete: false`. ⭐ **(a).**

**614. ⭐ Plate cleanup: delete pp. 475–490, KEEP p-491.** Exactly **16 files, 33,102,767 bytes (≈ 31.6 MiB)**, gitignored and regenerable. Wilson runs it by hand, **after item 607 is applied** (its re-read needs the plates):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-4{75..90}.png 2>&1 | wc -l   # expect 16
rm ~/bonaventure-sentences/raw/vision/vol8/p-4{75..90}.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-491.png                      # expect 1
```
(zsh brace ranges; p-330, p-579–583, p-678/679, p-755, p-758 and `plate-lignum-vitae.png` are not touched.) *Options:* (a) delete after the apply; (b) keep all. ⭐ **(a).**

**615. ⭐ Close Opusc. XX on the record.** The apply: chunks 607–609 (Latin, English, Notes, markers); registry 613; ledger 612 → diff → commit; plates 614; then the suite (apparatus, census, `validate-chunk` ×4, `check-live-flags` (the two printed `[?]` lines only), `polish-style-scan` (expect CLEAN), `build-content`, `tsc`, `build-progress` (no warning), `python3 tools/check-regnov-register.py` again) and `rule-concordance.py check` ×4 (expect 0 FAIL, 52 fragments). Corrigenda: all three applied, none further on p-758. *Options:* (a) close after the apply; (b) hold. ⭐ **(a).**

### D. Next work and push (616–617: Wilson's own OK each, no ⭐)

**616. Opusc. XXI (*Epistola continens viginti quinque memorialia*, pp. 491–498): which model, and go?** No ⭐. 8 leaves, about 6.2K words (setup table), Prologus + 25 numbered *memorialia*; p-491 kept (display leaf), pp. 492–498 to extract; short numbered units, so probably a mini-pilot first (scouting sheet: manifest, codices, apparatus, chunk plan, decisions) before any chunk. Rough burn on the Opusc. XVIII–XX curve (≈ 0.10–0.20M a page with the split-session overhead, scouting + chunks + gate + apply): **≈ 0.8–1.2M**, to be restated in the scouting sheet (hard stop 6: state the figure and ask). Binding on it: the 603 / 611 register and the 501 worn-type rule (as unified by 607).

**617. ⛔ READY TO PUSH: Wilson's own OK, no ⭐.** Branch `master`; `git rev-list --count origin/master..master` = **48 unpushed commits** before this gate's two (**50 after them**). Merging is not deploying and a push never deploys this site (ruling 488 holds deploys to the Vol VIII close). `git push origin master` is a protected action; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* push / not yet.

---

## MECHANICAL FIXES MADE BY THIS GATE

None to chunks, registry, ledger or plates. Added: this file and `tools/check-regnov-register.py`. `index/authorities.tsv` was regenerated by the three-step and restored to HEAD (item 612). `site/src/data/*` (gitignored) regenerated in place.

## SCRIPTS

- **`python3 tools/check-regnov-register.py`** (new, read-only; adapted from `check-narb-register.py`): per-term English renderings in the aligned paragraphs of the four chunks (24 terms: the seven new rows, Religio, obedience, offices, Offices-hours, cell / refectory / choir / company); `--paras` prints paragraph counts; `--titles` prints the Latin / English heading pairs and each chunk's `title_en`; `--ctx "<label>"` prints the sentences (labels as the `TERMS` keys, e.g. `"honestas/honestus (seemliness/seemly)"`). **Re-run after the apply** and compare with Pass 5.
- Existing tools used: `check-vol5-apparatus.py --volume vol8`, `check-vol5-census.py`, `validate-chunk.py`, `check-live-flags.py vol8`, `polish-style-scan.py --volume 8`, `rule-concordance.py check … --verbose`, the three-step ledger, `node site/scripts/build-content.mjs`, `build-progress.mjs`.
- Scratch only (not in the repo; session scratchpad): `sheet.py <out.png> <page>:<token> …` (tesseract TSV of the 300 dpi leaf at 2×, fuzzy match of the token to a word box, 460 px of the line cropped and upscaled 2× into a contact sheet, the OCR reading printed on each tile); margin strips cropped by hand at 1.6×.
- Page geometry at 300 dpi (2130 × 3317): gutters verso ≈ 1146–1183, recto ≈ 939–999.

## SUITE AT THE GATE (2026-12-08)

Apparatus vol8 102 chunks / 4,913 entries · census 102 / 102, 308 runovers (272 gutter, 36 page), "Rosters agree" · `validate-chunk` 4 × 1 / 0 failed · live `[?]` only p. 419 n. 11 · polish-style CLEAN · `build-content` 41 books, 2,562 / 2,562 · `build-progress` Tome VIII 485 / 676, one warning (the absent row) · ledger three-step: slips 87 / 0 stale, 12,141 backlinks, **`authorities.tsv` +74 (restored)** · rule concordance 52 fragments: 1 PASS / 0 FAIL / 1 VARIANT / 50 NONRULE · register script exit 0.

## APPLIED STATUS (2026-12-08, after Wilson's "approve all" = items 607-613 and 615 as their star recommendations)

| Item | Status |
|---|---|
| 607 D1 | APPLIED: uniform 501 re-read at <= 2x of the undecidable / "read sound" lists, one pass (not repeated); **10 forms restored AS PRINTED**: c1-2 3 (`nnmero`, `consnmmationem` p. 478; `hnmiliter` p. 479), c3-6 2 (`Matutinnm` p. 481; `priinus` p. 482), c7-12 2 (`fneris` p. 486; `hnmilis` p. 487), c13-16 3 (`Snperius`, `snbdidit` p. 488; `rebns` p. 489); English unchanged; the c13-16 "remain a gate item" sentence and c7-12's "zero worn forms on pp. 486-487" superseded in the Notes. The re-read is by the builder's eye on 2x tiles plus the one-letter-swap screen: a mixed-confidence, 2x-only reading (sites not restored read sound at 2x) |
| 608 D2 | APPLIED: `<!-- page 477 -->` (Latin and English), `<!-- page 478 -->` (Latin) in c1-2; c13-16 Latin p. 487 marker normalised |
| 609 D3 | APPLIED: c1-2 Notes "FORTY APPARATUS ENTRIES"; lay-stack line 40; forms 20 (9 body, 9 apparatus, 2 marginalia) before 607's 3 |
| 610 D4 | RECORDED: c7-12 Cap. VIII para 2 NONRULE 0.54 (variant in substance); no `LISTED_EXCEPTIONS` entry; 52 fragments, 0 FAIL |
| 611 | RECORDED: register as built, `tools/check-regnov-register.py` exit 0 after the apply; binding on Opusc. XXI-XXIV |
| 612 | APPLIED: three-step re-run; diff = `index/authorities.tsv` +74 `bon-regnov-*` rows only; committed |
| 613 | APPLIED: `VOL8_WORKS` row `regula-novitiorum`, pp. 475-490, `complete: true`, Classis II; `build-progress` no warning |
| 614 plates | APPROVED; carried out separately by the coordinator, after this apply (p-475...p-490 delete, keep p-491) |
| 615 close | CLOSED 2026-12-08 |
| 616 Opusc. XXI model / go | NOT approved, unanswered |
| 617 push | NOT approved, unanswered (50 unpushed + this apply's commits) |
