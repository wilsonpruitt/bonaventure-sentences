# Vol VIII Appendix VII, *Rhythmica* (`bon-rhy-*`, six chunks, pp. 667-678): WORK-CLOSE GATE, 2026-12-13

**STATUS: SESSION 1 OF 2 IN PROGRESS (Sonnet, no forks, nothing pushed).** The gate FINDS and RECORDS; **no chunk text is changed** (only the gate-only registry rows, item 6, still to do). Plates `raw/vision/vol8/p-667..678.png` (300 dpi) are on disk.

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
