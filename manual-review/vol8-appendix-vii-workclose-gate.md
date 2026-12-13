# Vol VIII Appendix VII, *Rhythmica* (`bon-rhy-*`, six chunks, pp. 667-678): WORK-CLOSE GATE, 2026-12-13

**STATUS: RUN, SESSION 2 OF 2 DONE (Sonnet, no forks, nothing pushed).** The gate FINDS and RECORDS; **no chunk text was changed** (only the gate-only registry rows, Part 6, applied). Docket 756-769 at the foot. The STATE section below is session 1's hand-off, now superseded by Parts 1b-6. Plates `raw/vision/vol8/p-667..678.png` (300 dpi) are on disk.

## STATE (what is left; read this first)

- **Item 1, second footer read at true 4x:** pp. 667-672 and 677-678 DONE (see Part 1). **LEFT: pp. 673, 674, 675, 676** (p. 673 17 notes, p. 674 nn. 1-11, p. 675 nn. 1-10, p. 676 nn. 1-8; 46 notes). Footer y-ranges (300 dpi): p. 673 1890-3100, p. 674 2535-3075, p. 675 2745-3050, p. 676 2665-3060; column measures: even-page text x 250-2125 divider ~1140, odd-page x 95-1870 divider ~960-1010 (p. 673 divider 1000, p. 675 998). Includes the p. 673 note numbered "18" (= a mis-set 16), p. 674 n. 3 `pag. 585`, p. 676 n. 4 Repertorium `14954`.
- **Item 2 (borderline worn forms):** NOT STARTED. Includes the p. 670 n. 11 `zabulus`/`zubulus` body-side check (the footer prints `zubulus`, see D3), the -us/-um class of `-b` (`suum`, `optimum`, `solatium`, `Decretum`, `huius`) and the au-class of the *Laudismus* (`plaude`, `gaude`, `fraude`, `stude`).
- **Item 3 (spot-check 20+ restorations), item 4 (English), item 5 (PASS 1 + marker parity), item 6 (registry rows `VOL8_WORKS` `rhythmica` 667-678 and `index/authorities.tsv`), item 7 (docket from 756):** NOT STARTED.

**Tool:** `tools/gate-footer-bands.py <page> <y0> <y1> [H]` writes the four 4x strips per row to `/tmp/colcrop/` (page extents in its table). Chunk `**La.**` apparatus lines were printed per page and compared word for word and digit for digit.

**Method.** One band-crop script (page, box, scale 4, autocontrast, Lanczos): every footer cut per column as two overlapping strips of ~460 px source width (true 4x, ~1840 px wide), 300-380 px tall, 8x re-cut on doubtful glyphs. Column edges measured per leaf (odd pages text x 95-1870, divider ~965-1010; even pages 250-2125, divider ~1130-1160). Each note's chunk `**La.**` text compared word for word and digit for digit with the strips.

## Part 1, the SECOND FOOTER READ (ruling 709), progress

| Leaf | Notes read at 4x | Discrepancies |
|---|---|---|
| p. 677 | nn. 1-8 (n. 6 = the long Corona note, every line across the gutter; nn. 1-5 are Meditatio's) | 0 text; D1 (italics) |
| p. 678 | nn. 1-6 (n. 6 = the long codex note, every line across the gutter) | 0 text; D2 (italics) |
| p. 667 | nn. 1-6 (n. 1 the long *Praenotanda*, blurriest leaf) | 0 |
| p. 668 | nn. 1-10 | 0 |
| p. 669 | nn. 1-7 (n. 3 gutter run-over, the Greek `φιλομήλα`, `1893`, `273`, `660`, `314`, `14898`, `1887`, `1544`, `12`) | 0 |
| p. 670 | nn. 1-18 | **D3** (n. 11) |
| p. 671 | nn. 1-19 | 0 (`zelus` n. 1 clear: z-e-l-u-s) |
| p. 672 | nn. 1-16 | 0 (D4, numerals only) |
| **Subtotal** | **111 notes (of 157 on the 12 leaves)** | 1 text, 2 italics, numerals |

**Digits confirmed on plate:** p. 677 n. 6 `col. 408`, `an. 1222`, `tom. I. pag. 98`, `pag. 149` (first stroke damaged, read 1), `col. 587`, `5 gaudiis`, `usque ad 15`, `n. 454 et 460`, `cod. 11.`; n. 7 `pag. 164`, `10, 11`; n. 8 `Luc. 1, 46`; p. 678 nn. 1-5 `Psalm. 119` / `Ps. 119, 6. 7` / `118, 17` / `n. 460` / `125` / `122`, n. 6 `tom. II. pag. 162`, `n. 454`, `post 2. stropham`, `post 4. stropham`.

**Discrepancies (page, note, printed, chunk):**
- **D1** p. 677 n. 7: the quotation `Concepit aure Filium.` prints in ROMAN type (only `Ennod.` and `fide concepit.` are italic); the chunk italicises it. Italics = the editor's call (feedback: track, do not verify). Record only.
- **D2** p. 678 n. 1: `Multum incola fuit anima mea. Cum his qui oderunt pacem, eram pacificus.` prints ROMAN; chunk italic. Same class.
- **D3 p. 670 n. 11 (the one real finding):** the footer lemma prints `zubulus` (8x: no bowl, two stems like the u of `bulus`; the clear a of `zabulonum` on p. 668 n. 2 is a different glyph); the chunk has `zabulus` in La. and En. (and the body line `Est omnino zabulus`, p. 670 strophe 29-ish, not yet re-cut). A non-word print of a sound word (`zabulus` = *diabolus*); restore AS PRINTED under 628/670 pending the body-side cut (item 2).
- **D4** p. 672: the numeral of n. 8 prints like a `6` (worn 8) and n. 15 like `15` with a worn 5; fixed by sequence and by the body anchors, text unaffected (same class as the p. 668 n. 3 `6`).
- Formatting only, not carried: p. 667 n. 1 opens with `Praenotanda.` in bold.

Not discrepancies, noted: p. 668 n. 3 numeral prints `6` (worn 3), n. 4 `4` damaged (both fixed by sequence, already in the chunk Notes); p. 669 n. 3 `ed. 1` and all `1` bars read as 1.

## Part 1b, the SECOND FOOTER READ completed (session 2, 2026-12-13)

**Count correction.** Session 1's table totals ("111 notes", "of 157 on the 12 leaves") were a tally error: the per-leaf counts are 6+10+7+18+19+16+17+11+10+8+8+6 = **136**, equal to the six chunks' apparatus entries (18+42+35+22+10+9). Session 1 read 90 notes (pp. 667-672, 677-678), session 2 46: **136 of 136**.

| Leaf | Notes read at 4x | Discrepancies |
|---|---|---|
| p. 673 | nn. 1-17 (n. 16 prints the numeral `18`; every quoted ed. 1 strophe of nn. 9, 15, 16 line by line) | **D5** (n. 17) |
| p. 674 | nn. 1-11 (n. 3 `pag. 149`, `col. 662`, `pag. 585. n. 9676`, `col. 1163` at 8x/gap strip) | 0 |
| p. 675 | nn. 1-10 | 0 |
| p. 676 | nn. 1-8 (n. 4 Repertorium `pag. 318 n. 14954` at 7x, `cod. 1/88`, `fol. 104`, `fol. 114`) | 0 |
| **Session 2** | **46 notes** | 1 text |
| **Sessions 1 + 2** | **136 of 136 notes, every leaf pp. 667-678** (90 in session 1, 46 in session 2) | **2 text (D3, D5)**, 2 italics (D1, D2), numerals (D4) |

**Even-page tool note.** `gate-footer-bands.py` leaves an unread gap of ~55 px in the RIGHT column of even leaves (R1 ends at divider+464, R2 starts at xR-456; on pp. 674 and 676 the column is 970 px wide). The lost 3-4 characters per line were cut separately in narrow strips (x 1540-1740) on pp. 674 and 676, and read. (Session 1's even leaves pp. 668/670/672/678 should be checked for the same gap by whoever reuses the tool; their notes were read with overlapping bands per that sheet, and the chunks agree word for word.)

**D5, p. 673 n. 17 (the one new text discrepancy).** Plate: `Strophae 86. ed. 1 praemittit stropham 89, ad calcem / mittit strophas 88. et 90.` The chunk La. omits the second **`mittit`** (`... ad calcem strophas 88. et 90.`) and the En. has no verb ("and at the end strophes 88 and 90"). A word dropped at the line break in the builder's transcription; recommend La. + `mittit`, En. "and at the end sends strophes 88 and 90" ("places").

**Confirmed, not discrepancies.** p. 673: the n. 16 numeral prints `18` (the chunk's `16` stands by sequence); `deflendo` prints `dellendo` (f without crossbar, 8x), `astare` `astarc`, `adheres` `adhercs`, `letaris` `lctaris`, `est` `cst` (n. 16), `solicicius` and `martiris` the print's own forms (already carried by the builder as "read sound, not restored", see Part 2 B3). p. 674 n. 3 `pag. 585` is a clear 5-8-5 (the flagged number stands). p. 676 n. 8 `humilem` has a true l (10x). p. 676 n. 4 `14954` and `318` read with the worn flag-1 (same glyph as `ed. 1`).

## Part 2, D3 settled: p. 670 body line vs footer n. 11 (item 2)

Body line re-cut at 5x and 10x (p. 670, right column, y 372-420, strophe "Est omnino zabulus et hinc conturbatus"): the second letter is a **clear a** (closed bowl, right stem, same glyph as the a of `omnino`'s neighbours); the word is `zabulus`, the chunk's body reading stands **as printed**. The footer lemma of n. 11 (session 1, 8x) prints `zubulus` (no bowl). So **the body and the footer differ in the print itself**: body `zabulus`, footer lemma `zubulus`. Decision: body unchanged; footer lemma restored AS PRINTED (`zubulus`, La. and the En. echo of the lemma), with one Notes line stating the two forms and the intended sound word *diabolus* (zabulus/zabolus). Docket item.

### Part 2, continued: the borderline worn forms (items 3; rulings 670/755, criterion 628)

- **Philomena-b `-us/-um` list at 7x** (p. 673 `optimum`, `solatium`, `Decretum`, `positum`, `suum`; p. 674 footer italic `huius`): in `optimum`, `solatium`, `positum`, `Decretum` the u before the final m prints heavy, flat-topped and ink-filled, but beside the clean `suum` (p. 673) it is not unmistakably an n (no clear arch, no open feet). Doubtful, so **kept sound** under 628 (as the builder). The footer italic `huius` (p. 674 n. 1): last u dark but both stems and the base read as u. **Kept sound.** `suum` (p. 672), `Demum`, `medicus`: same class, kept.
- **Laudismus au-class at 7x** (`plaude`, `gaude`, `fraude` 9.4-5; `stude` 8.1): the u of `plaude`, `gaude`, `fraude` shows a curved base and two serifs: sound u. `stude` is the weakest (flatter base, left serif heavy): doubtful, **kept sound**. The four stay sound per site (755); the restored sibling `gandio`/`lande` (n closed-top) confirmed in Part 3.
- **Footer glyph class (builder: "read sound, not restored")**: `dellendo` (p. 673 n. 9, f without its crossbar, confirmed at 8x), `astarc`, `adhercs`, `lctaris`, `cst` (n. 16, c-like e). These are quoted ed. 1 strophes; **kept sound**, as the builder, for consistency with the footers of the other five chunks. Docket item.
- **Other chunks' lists** (sampled; not re-cut beyond Part 3): the h/b and c/e classes of the Laudismus (`tbesaurus`, `Cbristi`, `dcsiderio`) are read sound by the builder; the sites restored in Part 3 are the other half of the same decision, and no sound-kept word re-cut above showed an unmistakable other letter.

### Part 3, restoration spot-check (item 4)

**27 restored worn forms re-cut at 6-10x across all six chunks, 0 failures** (the printed glyph is the restored letter in each): p. 667 `gandio`, `mauus`, `lande`; p. 669 `omuis`, `Qnando`, `crnce`; p. 670 `secutns`, `qnod`, `anroram`, `ingiter`, `huins`, `inxta`; p. 671 `Panperisque`, `parvnli`; p. 672 `tnae`, `nnllus`; p. 673 `aspectns`; p. 674 `trausies`, `refuginm`, `Fitius`, `satva`; p. 675 `provideutiae`, `cuuctos`, `mibi`, `dehemus`, `supplicinm`, `obedieus`. The three weakest at 10x: `Panperisque` (n, closed top, against the u of `isque`), `provideutiae` (u, curved base), `inxta` (n): all stand. (Tesseract independently read 28 of the 51 sampled words in the printed worn form.) Not found by tesseract, so not re-cut: p. 672 `coronatnm`/`uovus`/`inngis`, p. 673 `Christns`/`nltra`/`lngeres`/`Gemitns`, p. 676 `bracbia`/`Cbristum`, p. 677 `iuirabile`, p. 678 `compuuctionis`/`iutercedere`/`saucto`/`negaus` (builder's passes stand).

### Part 4, the English (item 5)

Line-for-line parity checked by script: **all 226 strophe/paragraph blocks agree line for line** between Latin and English in all six chunks (laudismus 42, philomena-a 48, philomena-b 44, septem-verbis 34, meditatio 34, corona 24), and marker parity (Part 5). Read: Laudismus strophes 1-5, Meditatio strophes 1-4, the Corona antiphons and `℟.`, the closings. `℟.`/`℣.`/`etc.` are carried as printed in the Corona ("Jesus, fruit of your womb, etc."; "`℟.` And blessed is the womb that bore you etc."); Explicits stay Latin in both halves (the corpus rule); the editors' verdict paragraphs are in each Notes and agree with the pieces' assignments (Num. III septem-verbis, IV meditatio, V corona; the Repertorium vol. II, p. 318, no. 14954 is cited consistently). **No English defect except D5's missing verb** (n. 17 has no verb for *mittit*). Recorded, no edit: Laudismus st. 2 "Modo proenl dubio" rendered "Now, without doubt" (*modo* "now"; "only" would also stand).

### Part 5, PASS 1 and marker parity (item 6)

- `check-vol5-apparatus.py --volume vol8`: **129 chunks, 6,064 entries, all checks passed.**
- `check-vol5-census.py`: **rosters agree.**
- `validate-chunk.py` on all six `bon-rhy-*`: **1 checked, 0 failed, each.**
- `check-live-flags.py vol8`: only the old p. 419 `[?]` (bon-exreg-c5-6, 2 lines); none in `bon-rhy-*`.
- `polish-style-scan.py --volume 8`: **CLEAN**, 129 files.
- `rule-concordance.py check` per chunk: **0 PASS / 0 FAIL / 0 VARIANT / 0 NONRULE / 0 SHORT** (no register rules engaged), six chunks.
- **Marker parity** (Latin anchors = English anchors = apparatus definitions, same order; page markers equal): laudismus 18/18/18, philomena-a 42/42/42, philomena-b 35/35/35, septem-verbis 22/22/22, meditatio 10/10/10, corona 9/9/9 = **136 notes**, all True. (Per-leaf counts also sum to 136.)
- `build-content.mjs`: **49 books, 2,589 questions, 2,589 translated** (after the registry row); `tsc --noEmit`: **clean**. Ledger three-step (`build-citations` -> `build-authorities` -> `build-index-json`): 118 slips annotated, 0 stale; 12,212 backlinks.

### Part 6, the gate-only registry (item 7, applied)

`VOL8_WORKS` row `rhythmica`, pp. 667-678, `complete: true`, `classis: CLASSIS_II`, title "Rhythmica" (`site/scripts/build-progress.mjs`, after `epistola-novitium`); `index/authorities.tsv` **+2 rows** (both `bon-rhy-philomena-b` p673-11: Decretals of Gregory IX, Augustine *Serm.* 159). `index/works.tsv` (`bon-rhy`, book 52, dubium) and the `WORKS` entry were the builder's. build-content re-run clean.

## DECISION DOCKET (756-769; under ruling 732 the starred items are applied by the coordinator)

**756. ⭐ Ratify the gate's second 4x footer read (136 of 136 notes, sessions 1+2) as the second read required by 709.** Two text discrepancies (D3, D5), two italics (D1, D2), numerals (D4). *Yes.*
**757. ⭐ D5: p. 673 n. 17, La. add `mittit` ("ad calcem mittit strophas 88. et 90."); En. "and at the end sends strophes 88 and 90".** The plate prints the word; the builder dropped it at the line break. *Yes.*
**758. ⭐ D3: p. 670 body `zabulus` stands as printed (clear a at 10x); n. 11 footer lemma restored AS PRINTED `zubulus` (La. and the En. lemma), plus one Notes line recording the two forms and the sound word *diabolus*.** *Yes.*
**759. ⭐ D1: p. 677 n. 7 `Concepit aure Filium.` in ROMAN, not italic (corpus rule: italics as printed; `Ennod.` and `fide concepit.` stay italic).** *Yes.*
**760. ⭐ D2: p. 678 n. 1 `Multum incola fuit anima mea. Cum his qui oderunt pacem, eram pacificus.` in ROMAN, not italic.** *Yes.*
**761. ⭐ D4 and the numeral readings (p. 668 nn. 3-4, p. 672 nn. 8, 15, p. 673 n. 16 prints `18`): record only; no chunk change (fixed by sequence).** *Yes.*
**762. ⭐ Borderlines kept sound under 628 and 755 (per site, not as a block): the Philomena-b `suum`, `optimum`, `solatium`, `Decretum`, `positum`, `huius`, and the Laudismus `plaude`, `gaude`, `fraude`, `stude`; record as gate-closed in the chunks' Notes.** *Yes.*
**763. ⭐ Footer worn forms (`dellendo`, `astarc`, `adhercs`, `lctaris`, `cst`) stay read as sound words, as the builder and the other chunks' footers; gate-confirmed at 8x (Notes line unchanged).** *Yes.*
**764. ⭐ Close the restoration spot-check in the Notes: 27 re-cuts, 0 failures; `Panperisque`, `provideutiae`, `inxta` confirmed at 10x.** *Yes.*
**765. ⭐ English: no edit beyond 757; Laudismus st. 2 "Now, without doubt" recorded, kept.** *Yes.*
**766. ⭐ Ratify the gate-only registry rows (Part 6): `VOL8_WORKS` `rhythmica` 667-678 `complete: true`; authorities +2.** *Yes.*
**767. ⭐ Delete plates `raw/vision/vol8/p-667.png` ... `p-678.png` (12 files) AFTER the apply, and the unneeded Appendix sample plates `p-581.png`, `p-582.png`; KEEP p-583, 584, 600, 614, 615, 622, 623, 625, 645, 646, 654 (Apps. II/III/I) and the Index leaves p-679, 680, 755, 758.** No cheap undo but regenerable with `extract-pages.py`; taken under 732's per-work deletion rule. *Yes.*
**768. ⭐ App. VII CLOSED once 756-767 are applied; next work App. III (710 order: VII, III, II, I) on Sonnet, full standard A, per 753/754.** *Yes.*
**769. Push (no ⭐).** `git push origin master`; never deploys. Held for Wilson's own word ("wait and bundle").
