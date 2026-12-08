# Vol VIII — Opusc. XIX *Epistolae officiales* WORK-CLOSE GATE (pp. 468–474; rulings 572–580) — DOCKET 581–596 AWAITS WILSON

**STATUS: RUN 2026-12-08 (Sonnet, read-only; ruling 572).** Nothing was applied: no chunk, Notes, registry row, tool, ledger file, plate, `VOL8_WORKS` flag, push, deploy, stash, deletion or memory file. The three-step ledger WAS re-run and **it DOES change git**: it writes one row to `index/works.tsv` (`bon-epoff  epistolae-officiales  40  8  Epistolae officiales`) that the builder's commit lacks (the chunk's Notes say the row was added). **Restored to HEAD** (`git checkout -- index/works.tsv`; `git status` clean afterwards); committing it is item 584. Gitignored build output (`site/src/data/*`) was regenerated in place; nothing built into `site/out`, nothing deployed. **Scope:** `vol8/bon-epoff` (pp. 468–474, Letters I–VII, 64 apparatus entries).

**How to answer.** "Approve all" takes every ⭐ (items 595 and 596, Opusc. XX model + go and the push, carry no ⭐: each is Wilson's own OK, separately; there is no deploy item, ruling 488 holds deploys to the Vol VIII close; the site is NOT git-connected, so a push never deploys). Otherwise give the item number and the option letter. Vol VIII rulings run to 580, so this docket is numbered **581–596**. This gate proposes no J-item.

## Verdicts

| # | check | result |
|---|---|---|
| 1 | Build, structure, titles | PASS (book 40 "Official Letters", chunk title "Opusculum" / *Epistolae officiales*, `### Epistola I.`–`VII.`, tsc 0) |
| 2 | Plate spot-checks, all seven leaves, footers weighted | Latin agrees on every apparatus entry read (64 / 64, both columns, both runover leaves); **no Latin defect** |
| 3 | Worn type under 501: `snmtuosa`, `perpetnam` | both **CONFIRMED as printed** (item 586) |
| 4 | Apparatus, census, ledger totals | PASS (98 chunks, 4,767 entries; census 98 / 98; 295 runovers) |
| 5 | Register (551/567/577) | `check-narb-register.py` exit 0, `check-epoff-register.py` exit 0; Narbonne rows held except **D2** (*salutarem* "saving" vs def's "salutary"); new rows judged (587) |
| 6 | Dates (578) | all six Roman dates and the arithmetic CORRECT; **D3** one missing equivalent (*pridie Idus Iunii* 1299) |
| 7 | Slips recorded | p. 473 n. 2, Letter I 1277, Letter IV (?), p. 474 n. 5 *prudentum* CONFIRMED on the plate; **D1: the Prolegomena "568-471" is NOT a printed slip** (plate prints 468-471) |
| 8 | `CROSSREF_SLIPS` | 11 rows live, 0 stale (slips 87 annotated); **no live false edge** beyond one page-multi (591) |
| 9 | Rule fragment (580) | CONFIRMED (VARIANT of c. 6, NONRULE, 0 FAIL; English lifts the block's sub-runs) |
| 10 | One translation, one home; open corpus | PASS |
| 11 | Ledger three-step | **changes git** (`index/works.tsv` +1 row); restored; item 584 |
| 12 | `VOL8_WORKS` row | ABSENT (build-progress warns); proposed (592) |
| 13 | Plates | pp. 468–474 deletable (7 files); keep p-475 and p-476 (593) |
| 14 | style scan | 1 V5NOTES hit in `bon-epoff` Notes (**D5**) |

## PASS 1 — build and structure

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **98 chunks, 4,767 entries, all checks passed**; `bon-epoff` p. 468 **9** · 469 **11** · 470 **12** · 471 **9** · 472 **6** · 473 **8** · 474 **9** = 64 |
| `check-vol5-census.py` | vol8 **98 on disk, 98 in ledger; 295 runovers (260 gutter, 35 page)** (+4 over the Narbonne gate's 291 / 257 / 34: three gutter, one page, the work's `p.468 n.2:gutter, p.470 n.5:gutter, p.472 n.6:page, p.473 n.3:gutter`); "Rosters agree" |
| `validate-chunk.py vol8/bon-epoff.md` | 1 checked, 0 failed |
| `check-live-flags.py vol8` | 2 hits, both the printed `[?]` of p. 419 n. 11 (J-46), none ours |
| `polish-style-scan.py --volume 8` | **1 issue, ours: V5NOTES, a literal `[^` token in Notes prose (the Headings paragraph, `` `### Epistolae officiales[^p468-1]` ``)**: D5 |
| `node site/scripts/build-content.mjs` | **40 books**, 2,558 questions, 2,558 translated (+1 / +1) |
| `cd site && npx tsc --noEmit` | exit 0 |
| `build-progress.mjs` | Tome VIII **469 / 676 pp.**; prints "WORK SLUG NOT IN THE VOL V/VI MAP: epistolae-officiales" (item 592) |

**Built `content.json` (book index 39, id 40, `/epistolae-officiales`, pp. 468–474, genre Letters, unit letter / letters, divisionLabel "Opusculum", classis II, no `countLabel`).** The chunk's `title` "Opusculum", `titleLa` *Epistolae officiales*, `titleEn` "Official Letters", `path` `/epistolae-officiales/text`; the Latin body opens `### Opusculum XIX.` / `### Epistolae officiales[^p468-1]` / `### Epistola I.` and the seven letters follow in order (as `bon-sand`). **Not run this gate:** the scratch `next build` and `build-export` (nothing in this work touches a code path they exercise; the page `<title>` is the `bon-sand` branch, unchanged).

## PASS 2 — plate spot-checks (300 dpi leaves; crops 0.7–6×; helper `crop.py` in the session scratchpad)

The builder re-read the footers at a second crop offset on p. 468 only; this gate read **the footers of all seven leaves in both columns at a fresh offset** (each line against the chunk's Latin), plus the body sites below.

| plate | read | result |
|---|---|---|
| p. 468 footers L / R, marginalia *Rationes confidendi.* | n. 1 (*Chronologia pag. 29*, Wadding *II. pag. 159 … pag. 290*), n. 2 runover L → R (*Bonaventu- | rae; F Epistola ad totum Ordinem*), nn. 3–9 incl. n. 4 *importabilis (E importabile)*, n. 9 italic *ovide* | agrees |
| p. 469 footers L / R; body ¶ 2, ¶ 5 | nn. 1–11; n. 10 `Datum Parisiis anno Domini 1277 (pro 1257)`; n. 11 `1262 pro 1257 … 23 Aprilis`; body `Datum Parisius anno Domini 1257` | agrees; **slip (c) CONFIRMED** (the plate prints 1277 in n. 10; the body prints 1257) |
| p. 470 footers L / R (full width) | nn. 1–12 incl. n. 5 runover, n. 8 *Quartus, qui mortuus est 1268 … scil. 1266*, worn n. 9 numeral `⁶`-like | agrees |
| p. 471 footers L / R | nn. 1–9; n. 6 Wadding's *1266 in die S. Georgii (id est 23 Aprilis)*; Letter III Datum `XVII. Kalendas Iunii anno Domini MCCLXXII` | agrees |
| p. 472 footers L / R | nn. 1–6; Letter IV Datum `III. Non. Octobris anno Domini MCCLXIV. Pontificatus domini Urbani IV. anno III (?)`; n. 6 ends at the foot (page runover) | agrees; **slip (e) `(?)` CONFIRMED as printed** |
| p. 473 footers L / R | the n. 6 head (*littore Brixiano … possent »*), nn. 1–8; n. 2 prints `Opusculum XVII. … Definitiones, pag. 465. col. 1. Quaelibet domus.`; n. 3 Ministers General; Letter VI Datum `XIII. Kalendas Aprilis … MCCLXXIII`; the signature `S. Bonav. — Tom. VIII.` and the numeral `60` | agrees; **slip (a) CONFIRMED** |
| p. 474 footers (top and body) | nn. 1–9; **n. 5 prints `fatuarum et prudentum virginum`**; n. 9 prints `Anno 1259`; ornamental rule below the footers; body line 5 `« nihil aliud sub caelo in perpetuum habere velitis »` | agrees; **slip (f) CONFIRMED** |
| **Prolegomena p. LXXIV** (PDF p. 76, rendered to the scratchpad only) | `praesertim in Epistolis officialibus infra pag. 468-471 relatis probet aedificiorum *constructionem sumtuosam et curiosam*` | **D1: the plate prints 468-471.** The recorded "*568-471* misprint" is the djvu text layer's misreading; there is no printed slip |

Not read this gate: the English apparatus entry by entry (only its alignment with the Latin entries was seen), the marginalia beyond the sites above, the body at ≤ 2× beyond the worn-type and Rule sites. The builder's second pass covers them.

## PASS 3 — worn type under ruling 501: the two named sites

**The test (501/528):** a letter the plate prints as another so that the word is a non-word **at ≤ 2×** is kept as printed and listed "(so printed)"; a site undecidable at 2× is read sound. The text layer reads `snmtuosa` and `perpetnam` sound; the layer is a prediction only and no check on this class (Notes).

- **`snmtuosa`** (p. 469 L, ¶ 2, *constructio snmtuosa et curiosa*). Cropped at 2.8× and 6× with the word's own `u` (*-tuosa*) in the same crop: the second glyph has the closed arch and open foot of an *n*; the *u* of *tuosa* has the open top and closed foot. **A non-word at ≤ 2×; the builder's "(so printed)" is RIGHT.** The text layer is wrong here.
- **`perpetnam`** (p. 473 R, Letter VI, *pacificationem perpetnam*). At 2× the glyph after *t* reads *n*; at 6× it is two stems with neither arch nor bowl (a worn *n* or *u*, undecidable by shape alone). **The weaker of the two, but at ≤ 2× it reads *n* and is a non-word: "(so printed)" stands.** If Wilson wants a stricter test, this is the one site that would go sound; the other twelve forms are unaffected.

The remaining forms (*ovide*, *qnam* ×2, *cnius*, *sumtnosa*, *cnrsuum*, *simulqne*, *Fratibus*, *inxta*, *Capitnli*, *Wesensis*, *atqne*) were not re-cropped: the text layer reads none of them sound, and the builder's Notes list each. *Fratibus* (p. 472) and *Wesensis* are printed words, not wear, as the Notes say; *prudentum* (p. 474 n. 5) confirmed above.

## PASS 4 — apparatus, census, ledger totals

As Pass 1: 64 entries, per-page counts exact; the four runovers match the leaves (n. 2 p. 468 gutter, n. 5 p. 470 gutter, n. 6 p. 472 **page**, n. 3 p. 473 gutter). Greek: none. The sigla `A B C D E F`, `Vat.`, `ed. 1`, `Wadd.`, `edd.` as printed.

## PASS 5 — register (rulings 551/567/577)

`python3 tools/check-narb-register.py` exit 0 (the Narbonne rows held in its six chunks, unchanged); `python3 tools/check-epoff-register.py` exit 0 on `bon-epoff`. Held: *Discreti* "Discreets", *Definitores* "Definitors", *Visitatores* "Visitors", *Vicarius* "Vicar", *Custos / Guardianus* "Custodian / Guardian" capitalised as offices, *provincia* "province" and *conventus* "convent" lower-case, *Capitulum generale* "general chapter", general / provincial Minister, *volo* "I will" (as *volumus* "we will"), *inhibeas* "forbid", *prohibetur* "prohibited", *iubendo* "bidding" (*iubet* "bids"), *mandes* "charge" (*mandat*), *statuuntur* "decreed". **New rows judged:** *Occurrit* "There occurs" (ten, Letter I ¶ 2) **ratify**; *mando … et iniungo* "I charge … and enjoin" and *mandamus* "we charge" **ratify** (consistent with *mandat* "charges" and *iniungimus* "we enjoin"); *concedo* "I grant" **ratify**; Poor Ladies / Sisters / Ladies **ratify** (Narbonne c7-9); *Religio* by sense **ratify**; *sumtuosa et curiosa* "sumptuous and curious" **ratify**.

**D2 — one departure from the Narbonne rendering.** *per obedientiam salutarem* / *in meritum obedientiae salutaris* is "**saving** obedience" in Letters IV and V (body, two sites; Notes register paragraph) but "**salutary** obedience" in `bon-narb-def` (*per obedientiam salutarem*). The same formula, one work apart, two English words. The Narbonne chunk is ratified; fix the Letters (item 582).

## PASS 6 — dates (ruling 578), arithmetic checked

| Latin as printed | Notes' equivalent | check |
|---|---|---|
| Letter I *in festo Georgii Martyris* | 23 Apr 1257 | right (n. 11 says 23 Aprilis) |
| Letter II (no Datum; n. 1: after Pentecost 1266) | 16 May 1266 Julian | Julian Easter 1266 = 28 March, Pentecost = **16 May** (computed) |
| Letter III *XVII. Kalendas Iunii … MCCLXXII* | 16 May 1272 | 31 + 2 − 17 = **16** ✓ |
| Letter IV *III. Non. Octobris … MCCLXIV* | 5 Oct 1264 | Nones of October the 7th: 7 + 1 − 3 = **5** ✓ |
| Letter V *sexto Kalendas Iunii* 1266 | 27 May 1266 | 31 + 2 − 6 = **27** ✓ (after Pentecost, consistent with II) |
| Letter VI *XIII. Kalendas Aprilis … MCCLXXIII* | 20 Mar 1273 | 31 + 2 − 13 = **20** ✓ |
| Letter VII (no date; n. 9) | about Oct 1259 | as printed |
| p. 473 n. 3 | *pridie Idus Iunii 1299*, *VII. die Septembris 1344*, *XV. Octobris 1389*, *XXIII. Februarii 1454* | the last three are ordinary day numbers (7 Sept, 15 Oct, 23 Feb); **D3: *pridie Idus Iunii* is a Roman-calendar date (Ides of June = 13th, so the day before = 12 June 1299) and the Notes say none needs an equivalent.** Add it (item 583) |

## PASS 7 — the slips recorded, shape confirmed

(a) p. 473 n. 2 *Opusculum XVII* for XVIII: printed, ledger bound to `bon-narb-def` (citation row `pag. 465` → `bon-narb-def`, right). (c) p. 469 n. 10 `1277 (pro 1257)`: printed, the editors' own correction, as recorded. (d) Letter I's Datum is the editors' supplement (n. 11), as recorded. (e) Letter IV `(?)`: printed, the editors' query, as recorded. (f) p. 474 n. 5 *prudentum*: printed, a real if rare genitive, kept. (g) p. 474 n. 9 prints **1259**. **(b) the Prolegomena "568-471": NOT a slip (D1)**; it is the only recorded slip that is outside the chunk (Notes only), but it is wrong on the record and the same sentence stands in the scouting sheet (line 226, decision 8) and the resume item 4. Correction: delete (b) from the Notes' slips paragraph and the "(b)" cross-reference in the Left-for-the-gate paragraph (the Notes' own gate-list names "the dates and slips"); record in this gate and the sheet's Errata that the text layer's `568` is an OCR misreading of `468`.

## PASS 8 — `CROSSREF_SLIPS`: outside-work page numbers misread as this edition's pages

The 11 rows (`tools/build-citations.py`, lines 1706–1727; slips **87 annotated, 0 stale**, backlinks 12,128) retire: p. 468 n. 1 `pag. 29` (*Chronologia*), `pag. 159`, `pag. 290` (Wadding); p. 470 n. 1 `pag. 39` (Ehrle); p. 472 n. 1 `pag. 329`, n. 2 `pag. 330` (*Analecta Franc.* III); p. 473 n. 1 `loc. cit.`; p. 471 n. 7 `ibid.` and `loc. cit.` (Bonelli columns); p. 472 n. 5 `loc. cit.`; the body `ibid` (*ibidem*, the adverb). **Every one is now `unresolvable`; no live edge to a wrong page.** The 45 `bon-epoff` rows in `index/citations.tsv` were read: 36 Scripture rows (right; `Cor. 2, 2` → 1 Cor 2:2 and `Cor. 2, 15` → 2 Cor 2:15 follow the printed *Epist. I. / II. ad Cor.*), `p471-6` `supra pag. 470` → `bon-epoff` (right, this chunk's p. 470 n. 1), `p473-2` `pag. 465` → `bon-narb-def` (right, p. 465 col. 1 *Quaelibet domus* is the Definitiones). **One page-multi, not false but ambiguous:** `p472-1` `pag. 369` files to `bon-det-p2-q10-16 + bon-det-p2-q17-22` where the note says *p. II. q. 17*, so the q10-16 edge is the wrong half (item 591). Not edges at all: p. 469 nn. 7 and 9 (*Opusc. XVIII … Rubr. 1 / 3*) and p. 474 n. 9 (*Prolog. Itinerarii n. 2*) produce no row (the scanner does not read these), as the Notes say.

## PASS 9 — the Rule fragment (580)

`rule-concordance.py check vol8/bon-epoff.md --verbose`: SUMMARY 0 PASS, **0 FAIL**, 0 VARIANT, **2 NONRULE** (the Letter IV instrument form and `nihil aliud sub caelo in perpetuum habere velitis`). `lookup`: "NOT a substring", nearest `bon-exreg-c5-6` Rule block 2 at 0.33 (*nihil aliud pro nomine Domini nostri Iesu Christi in perpetuum sub caelo habere velitis*). English `« you may wish to have nothing else under heaven for ever »`: the sub-runs "you may wish to have nothing else", "under heaven", "for ever" are the block's, word for word, in the letter's own order. n. 1 *Sequuntur verba ex c. 6. Regulae Minorum* read on the plate. Judgement: the letter's text is a variant (it drops *pro nomine … Christi* and inverts *sub caelo in perpetuum*), so no `LISTED_EXCEPTIONS` entry; the Notes state it.

## PASS 10 — one translation, one home; open corpus

`~/open-corpus` and `~/patrologia/translate`: no other host of *Epistolae officiales*. The only address is `bonaventure.wrootpress.com/epistolae-officiales/…`; `robots.txt` generic; nothing to change.

## PASS 11 — ledger three-step (ruling 282), re-run

`python3.11 tools/build-citations.py` → `build-authorities.py` → `build-index-json.py`: "printed slips: **87** annotated, 0 stale"; 2,032 chunks cited, 12,128 backlinks. **`git status`: `index/works.tsv` modified (+1 row, `bon-epoff`)**; `index/authorities.tsv`, `citations.tsv` and the QA report did not move (the builder's commit already holds them; the chunk cites no authority). Restored with `git checkout -- index/works.tsv`; committing the row is item 584.

## DOCKET: items 581–596 (each answerable in one word; ⭐ = recommendation)

### A. Defects (581–585)

**581. D1: the Prolegomena "568-471" is not a printed slip (Pass 2, 7).** Notes' slips paragraph: delete (b); the resume item 4 and the scouting sheet's lines 226 and 244 (decision 8): add a two-line Errata (plate prints 468-471; the djvu text layer reads `568`). *Options:* (a) correct; (b) leave. ⭐ **(a).**

**582. D2: *obedientiam salutarem* "saving" → "salutary" (Pass 5).** Two body sites (Letter IV, "we charge you by salutary obedience"; Letter V, "in the merit of salutary obedience") and the Notes register paragraph. *Options:* (a) fix; (b) rule "saving" in both works (touches `bon-narb-def`). ⭐ **(a).**

**583. D3: add the modern equivalent of *pridie Idus Iunii* 1299 = 12 June 1299 to the Notes Dates paragraph (578).** *Options:* (a) add; (b) leave. ⭐ **(a).**

**584. D4: commit the `index/works.tsv` row `bon-epoff` the three-step writes (Pass 11).** `git add index/works.tsv`, one line. *Options:* (a) commit; (b) leave. ⭐ **(a).**

**585. D5: the literal `[^` token in the Headings paragraph of the Notes (`polish-style-scan` V5NOTES).** Quote the label without the bracket-caret, as c1-3 / c4-6 of Narbonne did. *Options:* (a) fix; (b) leave. ⭐ **(a).**

### B. Ratifications and records (586–591)

**586. Worn type: `snmtuosa` and `perpetnam` kept as printed "(so printed)" (Pass 3).** `snmtuosa` clear, `perpetnam` weaker but a non-word at 2×; the text layer's sound reading is no check. *Options:* (a) ratify both; (b) `perpetnam` sound (the stricter test). ⭐ **(a).**

**587. Register ratified (Pass 5, as amended by 582):** the new rows *Occurrit* "There occurs", *mando … iniungo* "I charge … and enjoin", *mandamus* "we charge", *concedo* "I grant", Poor Ladies / Sisters, *Religio* by sense, *sumtuosa et curiosa* "sumptuous and curious"; binding on Opusc. XX–XXIV. *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

**588. Dates ratified (578; Pass 6), with 583.** *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

**589. Source slips ratified (579; Pass 7) as (a), (c)–(g); (b) struck (581).** *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

**590. The Rule fragment (580) ratified (Pass 9):** a variant, NONRULE, 0 FAIL, English by the block's sub-runs, no `LISTED_EXCEPTIONS` entry. *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

**591. `CROSSREF_SLIPS`: record that the 11 rows are live and 0 stale (Pass 8); the one page-multi (`p472-1` `pag. 369` to q10-16 and q17-22) left as the scanner's class, not a slip row.** *Options:* (a) record, leave the page-multi; (b) add a `CROSSREF_SLIPS` row that retires the wrong q10-16 half (needs a tool path for a half, probably none). ⭐ **(a).**

### C. Registry, plates, close (592–594)

**592. `VOL8_WORKS`: add `{ slug: "epistolae-officiales", title: "Official Letters", first: 468, last: 474, complete: true, classis: CLASSIS_II }`,** after the `constitutiones-narbonenses` row in `site/scripts/build-progress.mjs`; then `node scripts/build-progress.mjs` (warning gone, Tome VIII 469 / 676). *Options:* (a) `complete: true`; (b) `complete: false`. ⭐ **(a).**

**593. Plate cleanup: delete exactly the SEVEN leaves p-468 … p-474; KEEP p-475 and p-476.** 7 files, **14,631,196 bytes (≈ 13.95 MiB)**, gitignored and regenerable (`extract-pages.py`, PDF = printed + 132): `raw/vision/vol8/p-468.png` (1,874,583) · `p-469` (2,208,676) · `p-470` (2,373,919) · `p-471` (2,252,815) · `p-472` (2,357,409) · `p-473` (2,058,240) · `p-474` (1,505,554). **Keep `p-475.png` (1,692,216; Opusc. XX opens there) and `p-476.png` (2,198,868; Opusc. XX's second leaf, already extracted).** Nothing else is touched (p-579 … p-583, p-678 / 679, p-755, p-758, p-330 and the unrelated early plates stay). Wilson runs it by hand **after 581–585 are applied** (nothing in the apply needs the plates, but the Notes edits of 581 / 583 are better made while they exist):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-4{68..74}.png 2>&1 | wc -l   # expect 7
rm ~/bonaventure-sentences/raw/vision/vol8/p-4{68..74}.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-47{5,6}.png                   # expect 2
```
*Options:* (a) delete after the apply; (b) keep all. ⭐ **(a).**

**594. Close Opusc. XIX on the record.** The apply: Notes 581 / 583 / 585 and English 582 (`bon-epoff` only); `index/works.tsv` 584; `VOL8_WORKS` 592; the Errata 581; plates 593; then the suite (apparatus, census, `validate-chunk`, `check-live-flags`, `polish-style-scan` (expect CLEAN for `bon-epoff`), `build-content`, `tsc`, `build-progress`, the register checks, `rule-concordance check`, the three-step: expect no tracked change after 584 is committed). *Options:* (a) close after the apply; (b) hold. ⭐ **(a).**

### D. Next work and push (595–596: Wilson's own OK each, no ⭐)

**595. Opusc. XX (*Regula novitiorum*, pp. 475–490): which model, and go?** No ⭐. 16 leaves (p-475 and p-476 on disk; pp. 477–490 to extract), about 14.7K words, Prologus? + Cap. I–XVI per the setup table (a Rule-derived novitiate manual: the 494/521 Rule-quotation rule and the 567/587 register bind it); a **mini-pilot (scouting) first**, before any chunk. Rough burn on the XVIII / XIX curve (≈ 0.10–0.12M a page for scouting + chunks + gate + apply): **≈ 1.4–1.9M**, to be restated in the scouting sheet (hard stop 6: state the figure and ask). *Options:* Sonnet scouting go / Opus / hold.

**596. ⛔ READY TO PUSH: Wilson's own OK, no ⭐.** Branch `master`; `git rev-list --count origin/master..master` = **29 unpushed commits** before this gate's two (**31 after them**). Merging is not deploying and a push never deploys this site (ruling 488 holds deploys to the Vol VIII close). `git push origin master` is a protected action; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* push / not yet.

---

## MECHANICAL FIXES MADE BY THIS GATE

None to chunks, registry, tools, ledger or plates. Added: this file only. The ledger trio wrote `index/works.tsv` (+1 row, restored to HEAD) and `build-content` / `build-citations` regenerated gitignored `site/src/data/*`.

## SCRIPTS

`python3 tools/check-narb-register.py`, `python3 tools/check-epoff-register.py` (both exit 0; re-run after the apply and expect *salutary* in Letters IV and V); `check-vol5-apparatus.py --volume vol8`, `check-vol5-census.py`, `validate-chunk.py`, `check-live-flags.py vol8`, `polish-style-scan.py --volume 8`, `rule-concordance.py check … --verbose` and `lookup`, the three-step (`python3.11 tools/build-citations.py`, `build-authorities.py`, `build-index-json.py`), `node site/scripts/build-content.mjs`, `build-progress.mjs`. Scratch only: `crop.py <page> x0 y0 x1 y1 scale out.png` (grey crop, LANCZOS) and `pdftoppm -f 76 -l 76 -r 300` of the Prolegomena leaf (PDF p. 76; `pdftotext -bbox` located the word). Page geometry at 300 dpi (2130 × 3317): footers from y ≈ 1650 (p. 474 footers y ≈ 1400–1800, rule at ≈ 2423); gutters verso ≈ 1150–1165, recto ≈ 960–980.

## SUITE AT THE GATE (2026-12-08)

Apparatus vol8 98 chunks / 4,767 entries · census 98 / 98, 295 runovers (260 gutter, 35 page), "Rosters agree" · `validate-chunk` 1 / 0 failed · live `[?]` 2 lines (p. 419 n. 11, not ours) · polish-style 1 V5NOTES issue (`bon-epoff` Notes; D5) · `build-content` 40 books, 2,558 / 2,558 · `tsc` 0 · `build-progress` Tome VIII 469 / 676, one warning (the absent row) · register checks exit 0 / 0 · rule concordance 0 FAIL (2 NONRULE) · ledger three-step: slips 87 / 0 stale, 12,128 backlinks, one tracked file moved (`index/works.tsv`, restored).

## APPLIED STATUS (2026-12-08, after Wilson's "approve all" = items 581-592 and 594 as their star recommendations)

| Item | Status |
|---|---|
| 581 D1 | APPLIED: Prolegomena "568-471" struck (plate prints 468-471); Notes (b) struck; Errata in the scouting sheet |
| 582 D2 | APPLIED: "salutary obedience" in Letters IV and V and the Notes; `check-narb-register.py` and `check-epoff-register.py` exit 0 |
| 583 D3 | APPLIED: *pridie Idus Iunii* 1299 = 12 June 1299 in the Notes |
| 584 D4 | APPLIED: `index/works.tsv` row committed; three-step re-run, slips 87 / 0 stale |
| 585 D5 | APPLIED: literal `[^` token removed; polish-style CLEAN |
| 586-591 | RATIFIED / RECORDED (`pag. 369` page-multi left as is) |
| 592 | APPLIED: `VOL8_WORKS` row `epistolae-officiales`, `complete: true`, Classis II |
| 593 plates | APPROVED; deletion carried out separately by the coordinator |
| 594 close | CLOSED 2026-12-08 |
| 595 Opusc. XX model / go | NOT approved, unanswered |
| 596 push | NOT approved, unanswered |
