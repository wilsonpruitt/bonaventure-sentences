# Vol VIII Appendix IV, *Collatio de contemptu saeculi* (bon-ccs, pp. 655-657): body pass 2 and WORK-CLOSE GATE, 2026-12-12

**STATUS: RUN (Sonnet, one session, no forks, nothing pushed).** The gate FINDS and RECORDS; no chunk text was changed. Edits: the gate-only registry rows, this sheet, the resume block. Docket 722-730 awaits Wilson. Plates p-655...p-657 are 300 dpi (checked), still on disk.

**Honest limits (read first).** (1) The body pass 2 was complete (all three leaves, both columns, 2x strips) but the Latin was compared against the chunk by eye, not by a diff tool. (2) **The second footer read is INCOMPLETE:** p. 655 nn. 1-12 and p. 656 nn. 1-5 were read at 4x; p. 656 nn. 6-14 and p. 657 nn. 1-9 (17 of 35 read, 18 not) were NOT read at 4x because the session reached its token stop. That read is docket item 724 and must be finished before the work is called closed. (3) The English was checked on paragraphs 1, 7, 8, 9, 11 and the verdict note, not all eleven.

## Part 1, body pass 2 (ruling 709, standard A)

Result: **no dropped, added or wrong word anywhere in the body; no wrong paragraph number, no wrong anchor position** (marker parity below). Every discrepancy is a **worn-type form where the chunk prints the sound word and the plate prints a non-word**, i.e. exactly the 670 class. The builder's wide net found none and listed seven borderlines; at 5-7x re-cut:

| word | place | printed | decision (ruling 670) |
|---|---|---|---|
| `Hoc` | p. 655 L, verse 1 of ¶ 2 | `Iloc` (H's bar lost; two close stems) | AS PRINTED `Iloc` (same as XXIII `Ilic` for *Hic*, bon-leg-m1-3) |
| `sine` | p. 655 L, same line | `sinc` (e without bar = c) | AS PRINTED `sinc` |
| `sicut` | p. 655 R ¶ 4 line 4 | `sicnt` (arched u) | AS PRINTED |
| `sicut` | p. 656 L ¶ 5 ("homines fuerunt, sicut et tu") | `sicnt` | AS PRINTED |
| `ut` | p. 656 L ¶ 5 ("ut ipsam finaliter") | `nt` | AS PRINTED |
| `ut` | p. 657 R ¶ 11 ("ut in morte") | foot of the u visible | SOUND `ut` (borderline) |
| `dulcedinis` | p. 657 L ¶ 9 ("scintillam dulcedinis iste") | `dnlcedinis` | AS PRINTED |
| `quod` | p. 657 R ¶ 11 line 1 | `qnod` | AS PRINTED |
| `verum` | p. 657 R ¶ 11 ("hoc verum puto") | `vernm` | AS PRINTED |

So 8 of the builder's 9 borderline sites are restorations, 1 sound. **The same class was seen in passing and is not in the builder's list** (a sample, not a count): p. 655 L verse line 2 `cst`; p. 655 R and p. 656 italics `Sapcrcnt`, `scquuntur`, `ncque`, `ca` for `ea`; p. 656 L `dinque` (*diuque*), `vulueribus`, `nunquam`; p. 657 R `Prctiosa`, `Chaldacorum`, `notite`. Italic e prints c throughout; the roman worn u/n and e/c forms are frequent (my estimate: 25-40 sites in the three leaves). The builder's statement "every non-matching word was a real Latin word" held only for its tesseract net, not for the plate. A tile-pass worn net is needed (item 723).

Other pass-2 facts: the p. 655 verse and the p. 657 low-quote `‚laetissima ... invitata‘` read as carried; the Explicit reads as carried; the heading carries anchor 1; p. 657 not full (R col ends with the Explicit).

## Part 2, the gate

**(a) Second footer read.** p. 655, 12 notes at 4x: 0 discrepancies (n. 2 `pag. 210, notam 15`, n. 3 `pag. 45`, n. 4 `c. 23. n. 28 ... XXII. c. 16. n. 35`, n. 5 `c. 4. n. 7; pag. 46, nota 11`, n. 6 `c. 14. n. 37`, n. 7 `c. 30. n. 58`, n. 8 `Ps. 99, 2`, n. 9 `tr. 7. n. 1` (thin flag = worn 1, as the chunk decided; the `nota 4` beside it is a true wide 4), n. 10 `2, 17; tr. 2. n. 10`, n. 11 `c. 30. n. 45`, n. 12 `c. 27. n. 46; XV. c. 4. n. 5`). p. 656 nn. 1-5: 0 discrepancies (`Deut. 32, 29`, `Epist. 292. n. 2`, `Serm. 2`, `n. 7`; `Iob 1, 21` with worn 1; `c. 11. n. 19`; `c. 11. n. 18`, `Isai. 46, 8`, `Epist. 134`, `† 1200`, `Serm. 49/56/62`; `c. 2. n. 5. et 6.`, `Serm. 28`, `n. 6`, `c. 3. n. 9`). **Not read at 4x: p. 656 nn. 6-14, p. 657 nn. 1-9 (18 notes).**

**(b) English.** Faithful on the paragraphs read, including the verdict note and the landing text. Three small points: ¶ 7 `deificum est omne` rendered "god-making" (read: "deific", perhaps "is a thing of God-making" ... recommend "makes one godlike" or "deifying"); ¶ 9 `quam ita delectat lex Dei` "which the law of God so delights" (antecedent is the soul: "whom"); `servitium perdere` "to lose one's service" is defensible. No omission or addition seen.

**(c) Marker parity:** Latin body anchors = English body anchors = 35 = 35 definitions; same order (script).

**(d) PASS 1:** `check-vol5-apparatus --volume vol8`: 121 chunks, 5,823 entries, all passed. `check-vol5-census`: rosters agree. `validate-chunk`: 1 checked, 0 failed. `check-live-flags vol8`: only the old p. 419 `[?]` (bon-exreg-c5-6). `polish-style-scan --volume 8`: CLEAN, 121 files. `rule-concordance.py check`: 0 PASS/FAIL/VARIANT, NONRULE 24, SHORT 0 (no rule-shaped fragment failed). `build-content.mjs`: 46 books, 2,581 questions, 2,581 translated. `tsc --noEmit`: clean.

**(e) Registry rows (applied):** `VOL8_WORKS` `collatio-contemptu-saeculi` 655-657, `complete: true`, Classis II (Tome VIII 574 -> 577 / 676 pp.); `index/authorities.tsv` +26 rows from the ledger three-step (citations: 114 annotated, 0 stale; backlinks 12,193); `index/works.tsv` row (builder's) committed with it. build-content re-run clean.

**(f) Calibration (ruling 718).** Builder, measured by the harness: **0.136M** (no pass 2). This gate session, **my estimate (the harness will measure)**: ~0.40M, of which ~25% was waste (three crop-geometry redos: verso leaves are shifted ~150 px right) and the footer read is unfinished. A clean full-standard run: 0.136 + ~0.30 = **~0.44M for 3 leaves = ~0.145M/leaf** (11.7 notes/leaf; XXIV measured 0.20-0.23M/leaf at 10.5 notes/leaf, builder also doing a second pass there). Re-price at 0.145M/leaf, uniform: V 5 pp 0.73M, VI 4 pp 0.58M, III 9 pp 1.3M, VII 12 pp 1.7M, II 23 pp 3.3M, I 40 pp 5.8M = **93 leaves, ~13.4M** (scouting estimate was ~21M for the rest; the earlier 22M figure used XXIV's rate). Adjustments: VII verse (five pieces, short lines, many worn italics) +20% (~2.1M); I and II carry notes and long words per leaf that I could not measure from three leaves, so keep +/-30%: **total ~13.8M, band 10-19M**. Caveat: the builder-side figure excludes the apply session (~0.10M) and finishing the footer read (~0.05M per work).

## DECISION DOCKET (722-730; "approve all" = the starred items)

**722. ⭐ Restore AS PRINTED the eight worn sites in the table above** (`Iloc`, `sinc`, `sicnt` x2, `nt`, `dnlcedinis`, `qnod`, `vernm`), keep p. 657 R `ut` sound; Notes list them. English unchanged. *Yes.*
**723. ⭐ Run the worn-form net (tile pass of the three leaves, 670 criterion) in the apply session and restore every clear non-word as printed; record the borderline band; estimated 25-40 sites.** *Yes.*
**724. ⭐ Finish the second footer read in the apply session: p. 656 nn. 6-14 and p. 657 nn. 1-9 at 4x (18 notes); only then is the footer read complete.** *Yes.*
**725. ⭐ Three English edits:** ¶ 7 "god-making" -> a sound rendering of *deificum*; ¶ 9 "which" -> "whom"; nothing else. *Yes.*
**726. ⭐ Ratify the gate-only registry rows already applied (`VOL8_WORKS`, authorities +26, works.tsv).** *Yes.*
**727. ⭐ Adopt the calibration: ~0.145M/leaf at full standard A; remaining Appendix ~13.8M (band 10-19M); next checkpoint if a work overruns 1.3x its price.** *Yes.*
**728. Apply session: model and go (no ⭐).** Scope 722-725; est. <= 0.15M; Sonnet suffices.
**729. Ruling 718 checkpoint: go for App. V (5 pp, est. ~0.75M) (no ⭐).**
**730. Push (no ⭐).** `git push origin master`; never deploys.
