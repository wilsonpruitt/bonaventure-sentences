# Vol VIII — Opusc. XXIV *Legenda minor* WORK-CLOSE GATE (pp. 565–579; rulings 680–694), one session, 2026-12-12

**STATUS: RUN (Sonnet, one session, no forks, nothing pushed or deployed). The DOCKET 695–707 AWAITS WILSON.** The gate FINDS and RECORDS. No chunk text was changed. The only edits are the gate-only registry rows (step 5): the `VOL8_WORKS` row and one `authorities.tsv` row. Plates p-565…p-580 are still on disk (deletion is docket item 704).

**How to answer.** "Approve all" takes every ⭐ item (695–705). Items 706 (apply session: model + go) and 707 (push) carry no ⭐: each needs its own word. Item 704 (plate deletion) is destructive and needs your explicit OK even inside "approve all".

## Verdicts

| # | check | result |
|---|---|---|
| 1 | Second footer read (ruling 694), all 158 notes, pp. 565–579, at 2.6–8× | **0 discrepancies** (Pass 2) |
| 2 | Open items named by the builders | 2 restorations proposed (`derolionis`, `Cumqne`); the rest decided "keep" (Pass 3) |
| 3 | Mechanical suite | **all clean** (Pass 1) |
| 4 | Anchor parity, note `en` fidelity | PASS (158 anchors, both sides equal; 48 notes spot-read) |
| 5 | English register across the four chunks | **4 small inconsistencies** (item 702); *speciosum* = "beautiful" in both sites (692 holds) |
| 6 | Registry rows | applied (Pass 5) |

## PASS 1 — suite

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **120 chunks, 5,788 apparatus entries, all checks passed** |
| `check-vol5-census.py` | vol8 120 on disk / in ledger; "Rosters agree" |
| `validate-chunk.py` on the four chunks | each "1 checked, 0 failed" |
| `check-live-flags.py vol8` | only the printed `[?]` of p. 419 n. 11 (`bon-exreg-c5-6`, not ours) |
| `polish-style-scan.py --volume 8` | CLEAN, 120 files |
| `rule-concordance.py check` (four chunks) | 0 FAIL / 0 fragments; NONRULE 3 · 3 · 3 · 1 |
| `check-legm-register.py` | exit 0; 18 + 18 + 18 + 9 lessons; flags 0 |
| `check-legm-reuse.py` (pointer check ON, the default) | **flags: 0** |
| `node site/scripts/build-content.mjs` | 45 books, 2,580 questions, 2,580 translated (run before and after the registry rows) |
| `cd site && npx tsc --noEmit` | clean |
| anchor parity (Latin `[^…]` = English `[^…]`, every chunk) | t1-2 43/43 · t3-4 49/49 · t5-6 42/42 · t7 24/24 = **158**, order identical, every anchor has a defined note with `La.` and `En.` |
| ledger three-step (`build-citations` → `build-authorities` → `build-index-json`) | slips 114 annotated / 0 stale; backlinks 12,191; `authorities.tsv` +1 row |
| `build-progress.mjs` | Tome VIII **574 / 676 pp.** (559 + 15), no unknown-slug warning |

## PASS 2 — the second footer read (ruling 694)

**Scope.** Every footer note on pp. 565–579: **158 notes** (565 = 7 · 566 = 10 · 567 = 11 · 568 = 10 · 569 = 12 (5 + 7) · 570 = 10 · 571 = 12 · 572 = 12 · 573 = 10 (8 + 2) · 574 = 11 · 575 = 10 · 576 = 12 · 577 = 13 (7 + 6) · 578 = 11 · 579 = 7). Shared pages checked by anchor: 569 nn. 1–5 chunk 1 / nn. 6–12 chunk 2; 573 nn. 1–8 chunk 2 / nn. 9–10 chunk 3; 577 nn. 1–7 chunk 3 / nn. 8–13 chunk 4. Method: footer block of each leaf cut from `raw/vision/vol8/p-NNN.png` (300 dpi) into left/right blocks, each split in two overlapping halves and upscaled to 2.6× (every digit and every `et`/`ct` in view), compared line by line with the chunk's Latin apparatus; the contested glyphs (p. 571 n. 5, p. 577 n. 4) re-cut at 7–8×. The Latin of each note was dumped from the four chunks (`La.`) and compared word for word, digit for digit.

**Result: 0 discrepancies.** No dropped or added word, no wrong number, no misplaced note number on any of the 15 leaves; the block assignment (left/right, runovers: p. 578 n. 5 over the gutter, p. 577 n. 4 flush right, p. 569 n. 11 into n. 12's line) agrees with the chunks. Page folios and the signature marks (`S. Bonav. — Tom. VIII.` pp. 569, 577; sheet numbers `72`, `73`) are not notes and are not in the chunks.

**The worn `1`.** The risk named in the chunks' Notes is real: in this printing a worn `1` prints as a thin stem with a flag and reads like a `4`, while a true `4` is wider with a bold crossbar. Every `c. N. n. M.` pointer was decided by that glyph weight (true 4 beside worn 1 on the same line is the control: p. 566 n. 2 `Matth. 16` / `44-46`; p. 568 n. 6 `c. 4. n. 4.` against n. 3 `n. 1. 2. 3. 5.`; p. 572 n. 2 `n. 4. et c. 11. n. 1. 3.`; p. 576 n. 4 `n. 4. 5.`; p. 578 n. 3 `lect. 4.`, n. 7 `Cap. 13, 1.`; p. 579 n. 6 `Ps. 141, 6`, `c. 1, 2. et 3, 1`), and each agrees with the XXIII paragraph the pointer names (the reuse checker's pointer check, 0 flags). Specific calibrations confirmed: p. 570 n. 7 `c. 9. n. 1. et c. 8. n. 6.` (closing `n. 6.` present, as the chunk-2 correction has it); p. 572 n. 6 `c. 4. n. 10. et c. 11. n. 14.`; p. 574 nn. 3, 4, 10 (`n. 12.`, `c. 12. n. 6.`, `c. 12. n. 3.`); p. 576 n. 4; p. 577 n. 7 `n. 1. et c. 13. n. 3. 8. 10.`; p. 579 n. 3 `c. 12. n. 12. et … § 10. n. 9.`; p. 573 nn. 1, 3, 4, 7 (`c. 11. n. 6` · `Num. 28, 8. 23.` · `n. 5` · `n. 4`).

**Two forms looked at because they could have been discrepancies, both cleared.**
- p. 577 n. 4, italic `Rogerius`: the descender prints with an open tail; the same italic `g` prints identically in `languori` (p. 578 n. 3) and `respergebat` (p. 576 n. 3). `g`, not `y`. Chunk right.
- p. 573 n. 10 `ct dein` (the `e` closed to a `c`): printed so; the chunk restores it as printed (worn form, apparatus). Chunk right.

**Not a discrepancy, but noted.** p. 571 n. 5 prints `derolionis` in the italic (item 696).

## PASS 3 — open items named by the builders

| item | decision on the plate | action |
|---|---|---|
| p. 571 n. 5 *derolionis* | Re-cut at 7×: the italic word is printed `derolionis` — third letter an `r` (stem, arm, no second diagonal), the letter before `ionis` an `l` (no crossbar). A non-word on two worn letters. The chunk has the sound `devotionis`. | **AS PRINTED** is the 670 criterion's answer (non-word, glyph unmistakably another letter) — item 696 |
| p. 572 L6, `ille` | Not a plate question (the Latin is plain). XXIII's parallel (`bon-leg-c10-11`, the Portiuncula chapter) reads `Et cum rogarem Deum pro Fratre, subito daemon confusus abscessit. Vade igitur et dic Fratri …`: it is the **saint himself** who prayed and who sends the message. So `ille` = the saint, speaking of himself in the third person through the messenger (XXIV's recomposition: `cum et ille hoc suggerat fieri, ad cuius precum instantiam daemon ille confusus abscessit`). | English may stay literal; add one Notes sentence citing XXIII — item 699 |
| p. 573 L1 `is qui cum unxerat` | Re-cut at 5×: the letter is a `c` with open bowl and no crossbar, identical to the `c` of `Francisco` two words earlier. **The plate prints `cum`.** Sense and XXIII want `eum`; the print is probably a worn `e`, but a worn `e` and a `c` are the same glyph without the bar. `cum` is a real word, so it fails the "non-word" limb of 670. | **Keep `cum` as printed** (the chunk already does); keep the English "him"; one Notes sentence stands — item 698 |
| p. 577 clipped marginale `[...]ecientia / [...]natum.` | Re-cut at 3×: the left edge of the leaf is shadowed and trimmed; the legible remainder is `ecientia` / `natum.`, the first letters of each line lost. Not recoverable. | Keep as recorded — item 700 |
| p. 576 worn-form count (4 vs 3) | Recount with a vocabulary screen (tesseract over the leaf against the vol. 1–8 vocabulary, each hit re-tiled at 5×): the restored sites are **three** (`similitndinem`, `frnctus`, `nt viderentur`), each confirmed (`u` printed as `n`). The leaf's "fourth" is not a fourth restoration: the candidate is `Erantque` (the `u` of `-que`, narrow, flat-topped; borderline) — see item 697. | Count = 3; the chunk's recount stands |
| borderline bands of the four chunks (about 200 entries) | **Re-tiled at 5–6× (contact sheets):** p. 571 `honore`, p. 569 `huiusmodi`, p. 579 `hoc`, p. 578 `hora`, `luctaretur`, p. 577 `hoste`, p. 574 `Cumque`, p. 570 `tanquam`, p. 572 `pudoratus`, p. 576 `cacuminum`: **all read sound** (an arch or join is present, or a narrow `u` with its bottom join; the chunks' judgement stands). **One exception: p. 577 `Cumque` (`bon-legm-t7`, Second Lesson, `Cumque duris corporis angeretur doloribus`; right column, about y 2208)**: the `u` of `-que` is arched like an `n` (and tesseract reads `Cumqne`), unlike p. 574's `Cumque`, whose `u` is open-topped. The comparable p. 576 `Erantque` is weaker (flat-topped, not arched). **Not re-tiled** (stated plainly): the remaining ≈ 180 band entries, chiefly `ut`/`cum`/`eum` in pp. 566–568, 572 and the footer `ct`/`et` pairs; no new evidence that any is unmistakable. | `Cumqne` proposed for restoration; the band otherwise closes under 628 — items 697, 701 |

## PASS 4 — notes: `en` against `la`

48 notes with substantive text read (La vs En side by side) across all four chunks (list: p. 565 n. 1, 566 n. 3, 567 nn. 4, 5, 568 nn. 4, 8, 9, 569 nn. 5, 11, 570 n. 4, 571 nn. 5, 6, 573 nn. 8, 9, 10, 574 n. 2, 575 nn. 5, 7, 8, 576 n. 11, 577 nn. 1, 7, 8, 12, 579 n. 6, and the rest of the random draw). **All faithful**: variants, sigla (`Cod. A`, `M`, `ed.`), cross-references (`Ibid. c. N. n. M.` → `Ibid. c. N, n. M.`), Scripture references and the glosses in parentheses agree with the Latin. Only the register points of item 702 surfaced.

## PASS 5 — registry rows (gate-only, APPLIED)

- `site/scripts/build-progress.mjs`: `VOL8_WORKS` + `{ slug: "legenda-minor", title: "The Minor Life of Saint Francis", first: 565, last: 579, complete: true, classis: CLASSIS_II }`, modelled on the `legenda-maior` row (commit `cc7af4da`). Tracker: Tome VIII 559 → **574 / 676 pp.**, no unknown-slug warning.
- `index/authorities.tsv`: the ledger three-step run once; it added **1 row**: `bon-legm-t3-4 · p570-4 · bernard · sermones · Bernard. Serm.` (the `Serm. in Octava Epiphaniae`, no locus key). No other XXIV note cites an author the tool can anchor (the rest are Scripture, codices, the Legenda maior itself, or `Bonav., Comment. in Luc.`, which the tool leaves). Re-run `build-content.mjs` after: 45 / 2,580 / 2,580.

## PASS 6 — English register across the four chunks, against XXIII

- *speciosum* "beautiful": held (`bon-legm-t1-2`, two sites, ruling 692; none in chunks 2–4).
- `Isaias` (XXIII 14×, `bon-legm-t3-4` 3×) against **`Isaiah`** in `bon-legm-t5-6` p. 575 n. 9 (`Cf. Isaiah 6, 2.`): XXIV's own two chunks disagree.
- `Ezechiel` (XXIII 4×) against `Ezekiel` (XXIII 2×; `bon-legm-t1-2` p. 569 n. 5 `Ezekiel 9, 4`): the Douay form is the XXIII majority.
- `Respicitur` / `Respiciuntur`: rendered "is regarded" / "are regarded" in chunks 1–2 (five sites), **"Reference is made to"** in chunk 3 (p. 573 n. 10), **"Cf."** in chunk 4 (p. 579 n. 6: `Cf. Exod. 14, 22 ff.; Josue 1, 2 and 3, 1 ff.; Ps. 141, 6.`). XXIII itself uses both "is in view" and "is regarded"; the majority within XXIV is "is regarded".
- The same p. 579 n. 6 abbreviates `Exod.` and `Ps.` in the English, where XXIII writes `Exodus` and `Psalm` in full (and `Psalm 141` at p. 547).
- `Fratres`: "Brothers" 12× and no "friars" in chunk 2 (the Portiuncula and Anthony-at-Chapter passages, which are XXIII c. 10–11 runs, where XXIII too says "Brothers" 30×); "friars" in chunks 1, 3, 4. The split mirrors XXIII's own split by passage and is reuse-driven, not an error.
- `Brother` for the single addressee (p. 572 L6): XXIII c. 10–11 "Brother": agrees.
- Free renderings noted by the builders (p. 575 n. 7 `quae etiam … ponit`, p. 577 L2 `parvulo Christi`, `poenales illas angustias`, `pro gloriatione iucunda et humili quasi Paulum`, p. 577 L9, p. 578 L3 `dieque obitus imminente`, L5 `carnis paries`, L7, p. 579 L9): read against the Latin and XXIII; all defensible; item 700.

## DECISION DOCKET (items 695–707; each answerable in one word; ⭐ = recommendation)

**695. ⭐ Record the footer re-read as the second read required by 694.** 158 notes, 15 leaves, 0 discrepancies; the worn-`1` calibrations above stand. *Yes.*

**696. ⭐ Restore p. 571 n. 5 `derolionis` AS PRINTED in the Latin of `bon-legm-t3-4`** (the italic `*devotionis*` → `*derolionis*`; English unchanged, `So M; the ed. has *devotionis* …`; Notes: add the site to the worn-form list as the 47th). This is ruling 670's criterion (non-word, glyphs unmistakably `r` and `l`) applied to an apparatus word, as `ct dein` (p. 573 n. 10) was. If yes, the apply session does it. *Yes.*

**697. ⭐ Restore p. 577 `Cumque` → `Cumqne` AS PRINTED** (`bon-legm-t7`, Second Lesson, `Cumque duris corporis angeretur doloribus`, p. 577 right column; the `u` of `-que` is arched as an `n`; plate re-cut by the apply session before the change). Record p. 576 `Erantque` as borderline (not restored). *Yes.*

**698. ⭐ Keep p. 573 `cum` AS PRINTED (the plate prints `cum`; sense and XXIII want `eum`); English keeps "him"; the existing Notes sentence is the record.** No change to the text. *Yes.*

**699. ⭐ p. 572 L6 `ille`: keep the literal English; add one Notes sentence that the antecedent is the saint himself speaking of himself in the third person (XXIII c. 10–11: `cum rogarem Deum pro Fratre`).** *Yes.*

**700. ⭐ Record, no change:** p. 576 worn forms = 3 (the chunk's recount is right); p. 577 clipped marginale `[...]ecientia / [...]natum.` unrecoverable (legible part confirmed); p. 577 n. 4 `Rogerius` is a `g`; the free renderings of Pass 6; p. 573 n. 10 `ct dein` as printed. *Yes.*

**701. ⭐ Close the borderline bands under 628 (no further pass).** The ten re-tiled words read sound; ≈ 180 entries were not re-tiled and carry no evidence. A fuller re-tile would cost a tile pass over every entry (XXIII's net found 435 sites in 61 pp. only because the thresholds had varied between sessions; XXIV's four chunks used one criterion and one net), and nothing seen here suggests a second `Cumqne`; recommend not spending it. *Yes.*

**702. ⭐ Four English normalisations in the apply session** (English only, no Latin change): (a) p. 575 n. 9 `Isaiah` → `Isaias`; (b) p. 569 n. 5 `Ezekiel` → `Ezechiel`; (c) p. 573 n. 10 "Reference is made to …" and p. 579 n. 6 "Cf. …" → "… is regarded" / "… are regarded" (matching chunks 1–2), and in p. 579 n. 6 write `Exodus`, `Josue`, `Psalm 141` in full; (d) nothing for `Fratres` (item 703). Register rows to `tools/check-legm-register.py` if wanted. *Yes.*

**703. ⭐ `Fratres`: leave "Brothers" in chunk 2 and "friars" elsewhere** (reuse-driven; XXIII splits the same way by passage). No change. *Yes.*

**704. ⭐ Delete the plates p-565…p-580 (ruling 691: 16 files, p-580 is the blank leaf; keep p-581, the Appendix half-title) after the apply (a destructive step, the coordinator's).** The footer and borderline re-reads are done; the apply needs the plate only for 696 and 697, so the deletion follows the apply. Needs your explicit OK even inside "approve all". *Yes (after the apply).*

**705. ⭐ Ratify the gate-only registry rows already applied:** `VOL8_WORKS` `legenda-minor`, 565–579, `complete: true`, Classis II (Tome VIII 574 / 676 pp.); `index/authorities.tsv` +1 row. Opusc. XXIV closes when the apply (696–702) is done. *Yes.*

**706. Apply session: model and go (no ⭐).** Scope: 696, 697, 699 (Notes), 702 (four English edits), Notes lines for 698/700/701, the ledger three-step, suite re-run, commit. Size: small (about six edits plus Notes, two plate re-cuts); estimated **≤ 0.15M tokens**; Sonnet is enough (routine, pattern-following). Say "Sonnet, go" or name another model. Not started.

**707. Push (no ⭐).** `git push origin master` (the gate commit and the apply, if any, would be unpushed; a push to this repo never deploys; deploys held to the Vol VIII close, ruling 488). Needs its own word.

**Next after the docket:** Appendix I–VII (p. 581 on).

## SCRIPTS AND LIMITS

Footer crops and the per-page `La.` dump were built in the session scratchpad (not committed): footer block from the rule-and-ink profile of each leaf, halves at 2.6×; vocabulary screen = tesseract `lat` over a 2× copy of each leaf against the vol. 1–8 vocabulary (chunks excluded). Limits, stated plainly: (1) the borderline bands were sampled (ten words re-tiled, ≈ 180 not); (2) the body text was not re-read in this gate (it was read twice by the builders; the gate's mandate was the footers, the named items and the suite); (3) the vocabulary screen was run on p. 576 only; (4) in a worn-`1` context a `1`/`4` call rests on glyph weight and the pointer check, not on the printed sense alone.
