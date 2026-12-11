# Vol VIII — Opusc. XXII *Epistola de imitatione Christi* WORK-CLOSE GATE (pp. 499–503; rulings 639–648) — DOCKET 649–658 AWAITS WILSON

**STATUS: RUN 2026-12-10 (Sonnet, read-only; ruling 639: the go covers this gate, stop at its docket).** Nothing was applied: no chunk, Notes, registry row, ledger file, plate, `VOL8_WORKS` flag, push, deploy or deletion. Added by the gate: this sheet only (no new script). The ledger three-step WAS re-run and **changed one tracked file, `index/authorities.tsv` (+8 rows, all `bon-imit`)**; it was **restored to HEAD** (`git checkout index/authorities.tsv`, `git status` clean) and committing it is **item 653**. Gitignored build output (`site/src/data/*`) was regenerated in place. **Scope:** `vol8/bon-imit` (pp. 499–503, 45 apparatus entries, one chunk, two builder sessions).

**How to answer.** "Approve all" takes every ⭐ (item 657, Opusc. XXIII model + go, and item 658, the push, carry no ⭐: each is Wilson's own OK, separately; there is no deploy item, ruling 488 holds deploys to the Vol VIII close; the site is NOT git-connected, so a push never deploys). Otherwise give the item number and the option letter. Vol VIII rulings run to 648, so this docket is numbered **649–658**. This gate proposes no J-item.

## Verdicts

| # | check | result |
|---|---|---|
| 1 | Titles, order, structure | PASS: display block (`OPUSCULUM XXII.` / title, anchor n. 1) · ¶¶ 1–16 · the three unnumbered paragraphs (p. 500 *Per istam viam…*, ¶ 6 second, ¶ 15 second) · closing paragraph with marginale `Conclusio.` (bracket form, not a heading) · printed Explicit; page markers 499–503 present in BOTH languages |
| 2 | Footers, 45 entries against the plate (every digit) | all 45 read at 1.4–1.5× (digit sites at 4–8×); every digit agrees; **p. 502 n. 3 `n. 19` CONFIRMED as 19** (5×); **p. 499 n. 2 `Serm. 41` CONFIRMED as printed** (8×) |
| 3 | Seams | ¶ 11/12 (p. 502 lines 1–2) and p. 501 n. 10 `postu-`\|`labat`: both agree, nothing dropped or duplicated; the three ledger lines seen on the plate |
| 4 | Worn type, 501 as unified by 607/628 | **D1**: 2 sites B's own *sanctns* test restores (p. 503 `qniesce`, `loqnor`); a band of about 20 sites that look as n-like at 4× as the kept forms; the 11 kept forms are all real non-words, none over-kept |
| 5 | Register (603/611/624/631/645) | scripts clean (exit 0 ×3); **D2** (*confrater* row, "fellow-brother") |
| 6 | Attribution, marginalia, cross-references | PASS (item 652); **D3** (spurious `loc. cit.` edge, `CROSSREF_SLIPS`) |
| 7 | Suite | all clean (below); `authorities.tsv` +8 rows (item 653); build-progress warning for the work slug (item 654) |
| 8 | `VOL8_WORKS`, plates, next work | row absent, proposed (654); plates 5 files (655); 657 |

## PASS 1 — suite (all re-run at the gate)

| check | result |
|---|---|
| `python3 tools/check-vol5-apparatus.py --volume vol8` | **105 chunks, 5,043 entries, all checks passed**; p. 499 = 9 · 500 = 12 · 501 = 10 · 502 = 9 · 503 = 5 = **45** |
| `python3 tools/check-vol5-census.py` | vol8 105 on disk / in ledger; 315 runovers (277 gutter, 38 page); "Rosters agree"; ledger line `bon-imit p.500 n.12:page,p.501 n.10:page,p.502 n.4:gutter` present (`manual-review/vol8-runover-ledger.tsv` L127) and each of the three seen on the plate |
| `python3.11 tools/validate-chunk.py vol8/bon-imit.md` | OK, "1 checked, 0 failed" |
| `python3 tools/check-live-flags.py vol8` | only the printed `[?]` of p. 419 n. 11 (not ours); zero in `bon-imit` |
| `python3 tools/polish-style-scan.py --volume 8` | CLEAN, 105 files |
| `node site/scripts/build-content.mjs` | 43 books, 2,565 questions, 2,565 translated |
| `npx tsc --noEmit` (site) | clean |
| `node site/scripts/build-progress.mjs` | Tome VIII 498 / 676 pp. (measured); warning "WORK SLUG NOT IN THE VOL V/VI MAP: imitatione-christi" (item 654) |
| `python3 tools/rule-concordance.py check vol8/bon-imit.md` | 0 FAIL / 0 fragments; 9 NONRULE (the Vitis Patrum and Gregory quotations; none is the Rule) |
| `check-imit-register.py` / `check-memor-register.py` / `check-regnov-register.py` | all exit 0; see Pass 5 |
| ledger three-step (`python3.11 tools/build-citations.py && build-authorities.py && build-index-json.py`) | slips 87 / 0 stale, 12,146 backlinks; **`index/authorities.tsv` +8 rows → restored to HEAD, item 653** |

## PASS 2 — footers and digits (45 entries)

Every apparatus block of pp. 499–503 was cropped by column (gutters 953, 1173, 957, 1166, 953 from the builders' profiles) and read at 1.4–1.5×; every digit-bearing site was then re-read at 4–8× where it could be a 1/4 or 5/3 call. **Every digit agrees with the chunk:** col. 1132; c. 18; pag. 118, nota 6; homil. 9. n. 1; Ioan. 15, 16; Ps. 106, 7; Sap. 10, 10; Luc. 22, 29; Sap. 7, 26 (p. 499) · Epist. I. c. 2, 6; Ioan. 13, 4; Eccli. 3, 20, Matth. 23, 12; libello 15, n. 72, tom. 73; lib. 10. c. 59; IV. Sent. d. 45. a. 3. q. 1; Wadding ad an. 1272. n. 23; Thren. 3, 28; libell. 15. n. 82 (p. 500) · libell. 15. n. 77; Serm. 1, n. 5, Serm. 3, n. 1, c. 6. n. 15, pag. 113, nota 4. et 10, Apocalypsis 1, 17, c. 1. n. 84. nota c; c. 7; Ioan. 13, 35; n. 181, Matth. 24, 12, I. Ioan. 5, 19, libell. 17. n. 19, VII. c. 28. n. 4; I. Petr. 2, 23, Isai. 53, 7, Ier. 11, 19; n. 18 (p. 501) · Phil. 2, 8, 2, 9; libell. 14. n. 19, III. n. 141; XXXV. Moral. c. 14. n. 28, pag. 394, nota 7; c. 10; libell. 15. n. 9, pag. 117, nota 3, n. 18; III. n. 190, V. libell. 2. n. 3, V. libell. 15, n. 10 (p. 502) · V. libell. 2. n. 3, III. n. 190; V. libell. 4. n. 27 (p. 503). Footer numerals sequential on every leaf; **no Latin discrepancy of the XXI-D3 kind found** (the footers were read for digits, sigla and the kept forms; a word-by-word diff of every entry was not run, see Limits).

**p. 502 n. 3 `libell. 14. n. 19` (the flagged call), re-read at 5×.** The glyph before the 9 is a thick stem with a thin diagonal stub at the top left and no triangle and no crossbar; the `4` of `libell. 14` three characters earlier, same line, is a clear open triangle with a crossbar. **It is a 1: `n. 19` stands.** (`III. n. 141` in the same note shows its middle glyph as the 4, as logged.)

**p. 499 n. 2 `Serm. 41`, re-read at 8× beside the `1`s of `pag. 118`.** The first glyph carries a long diagonal from the top to a foot at the lower left and a stem with a crossbar stub, unlike the narrow stem-and-top-flag `1` of `118`. **A worn 4: `Serm. 41` as printed stands**, against `bon-pvs-c5-6` p. 118 n. 6 (`Serm. 51`): a probable Quaracchi digit slip, logged in the chunk Notes (ruling 644), non-blocking. The log line is present and correct.

## PASS 3 — seams and page crossings

| seam | plate | result |
|---|---|---|
| p. 502 session seam ¶ 11 / ¶ 12 | lines 1–2 of the left column: `reprehendaris ab aliquo, dicas: Est culpa mea, habeo voluntatem melius faciendi alia vice.` then `12. Quinto, fuit Dominus noster Iesus Christus …` (marginale `Quinto, de via obedientiae.`) | agrees; the page marker falls after `quando tu` (end of p. 501) in both languages; nothing dropped, nothing duplicated |
| p. 500 n. 12 → p. 501 | entry ends p. 500's right block at `… assumi debeant, et`; p. 501's left block opens unnumbered `ascribat se ipsum homo peccatorem …` above its own n. 1 | `:page` confirmed |
| p. 501 n. 10 → p. 502 | ends p. 501's right block `… qui prostratus in terram veniam postu-`; p. 502's left block opens `labat a fratre suo, non praevalui in eis…` above its own n. 1 | `:page` confirmed; the join *postulabat* is correct in Latin and English |
| p. 502 n. 4 gutter | left block ends `… propriam voluntatem, et`; right block opens `hoc est quod magis placet Deo quam aliud …` | `:gutter` confirmed |
| block vs anchor | p. 499 n. 6 (anchor *eum*⁶ in the left column, entry at the head of the right block) and p. 503 n. 3 (anchor *oratione*³ in the right column, entry in the left block) | both seen as the Notes state |

## PASS 4 — worn type under 501 as unified by 607 and 628 (**D1**)

**Method.** Tesseract (`lat`) on each 300 dpi leaf as a screen: every OCR word that differs from the chunk's Latin by a u/n swap (20 sites) cut to a 4× tile; the 11 kept forms and the apparatus italics tiled at 4–5×; `qniesce`, `loqnor`, `utrum` and the p. 502 `servitiorum` at 5×; the p. 499 n. 3 and n. 9 italics at 8×. The OCR screen's other, non-swap hits are noise (l/t, i/l confusions) and were skimmed only.

**Kept forms (11), all confirmed as real non-words and none over-kept:** A (8): body `Denm` (p. 499), `tntam`, `disposnit`, `mernit` (p. 500); apparatus, p. 500 n. 4 Ed. 1 variant, `tate`, `celta`, `arclissimam`, `oliqua` (italic; the 5× tiles show the printed non-word forms). B (3): `sanctns`, `servitiorun` (the final *m* has lost its last stem: re-read at 4×, it reads `servitiorun`), and `discordiom` in the p. 501 n. 10 tail. The criteria were applied consistently WITHIN each session, and the A/B lists use the same sentence.

**What the sessions did not apply the same way (D1).** At 4× the kept `tntam`, `mernit`, `sanctns` show the u as an arched, top-joined n. **So do about twenty "read sound" sites**, which the builders judged by the cup at 5×: p. 499 `spiritnalis`, `ingratitndo`, `officinm` (body), apparatus `Snperius`; p. 500 `qnod`, `douum` (*donum*, the reverse swap), `dens` (*deus*); p. 501 `nsque`, `acqnirere`, `iracnndiam`; p. 502 `illornm`, `qnam`, `aliqnod`, `qnod` (the *u*-for-*n* of the marginale `Qninto`, recorded by B); p. 503 `invenitnr`, `utrnm`, `qniesce`, `loqnor`. **There is no line at ≤ 4× that separates these from the kept three.** This is the Regula novitiorum and XXI gates' finding again (a mixed-confidence reading of a pixel-level distinction; a column-fill test was tried at XXI and does not separate *u* from *n* at this x-height). Two sites are the clearest by B's own `sanctns` test (an arched, top-joined *n* with no cup, and a sound cupped *u* in the same line as control): **`qniesce` and `loqnor`, p. 503** (the last leaf B built, listed by B under "read sound"). Further borderline italics, recorded only: p. 499 n. 3 `displicet` (the *l* reads like a *t* at 4×, an *l* at 8×: read sound), n. 9 `excellentissimae` (the *im* prints as a worn `hn`/`in` shape).

**No further word is a non-word on any reading of the plate beyond the sites above.** p. 500 `Minor` and the italic `dicens` (p. 503) read sound (the *n* is a true *n*).

## PASS 5 — register (rulings 603, 611, 624, 631, 645; **D2**)

`check-imit-register.py` (exit 0): *regratiari* "give thanks in return" ×2; *gratiae* "thanks" (¶ 1 only); *gratia* "grace" ×2; *officium* "office" ×2 / "lowliest service" / "menial tasks" (the three by sense; the pun not carried; disclosed); *humiliare* "humble"; *consolatio / utilitas* "consolation / advantage" ×7; *quiesce* "be at rest" (631, one site); *otium* "idle / idleness"; *speculum sine macula* "spotless mirror"; *Vitis Patrum* "Lives of the Fathers" (5 sites); *sanctus Pater* "holy Father" ×7; *Frater Minor* "Friar Minor"; *obedientia/obedire* "obedience/obey"; *servire/servitium* "serve/service(s)" (no *servitus* in the text, so the 631 row is not engaged); *studium* "eager/eagerness"; *Missa* "Masses"; *carissime* "dearest" ×7. `check-memor-register.py` and `check-regnov-register.py` also exit 0. **`vacare` / *vacatio* does not occur** (no `tr-vacare` note needed or present).

**The one open register question (D2).** *confratrem meum*, ¶ 5 (the recluse of the *Vitis Patrum* exemplum, p. 500 n. 6): the chunk renders "fellow-brother"; the script (`tools/check-imit-register.py` L41) still carries it as a "register question for the gate"; `bon-memor-prol` renders *confrater* "fellow-friar" (4 sites, a Friar Minor addressed in a Franciscan letter). The speaker here is a solitary of the desert, and the apparatus n. 6 variant is `fratrem meum`; "fellow-friar" would import the Order into a desert monk's mouth. **Recommend: ratify as built** ("fellow-brother" where the *confrater* is a monk or recluse of the *Vitis Patrum*; "fellow-friar" where the speaker and the *confrater* are Friars Minor), as a scoped row, and drop the "register question" comment from the script.

## PASS 6 — attribution, marginalia, cross-references (item 652)

- **Attribution.** `attribution: "minus-certum"` in the frontmatter; status line carries the editors' verdict (*ausi non sumus … expungere*; *ab aliena manu … mutata et transformata*); the Notes quote both decisive sentences once, name the four codices (A B C D), `ed. 1` and Bonelli, record that B stops at ¶ 5, note the Bernardino de Bustis quotation that is not in the work, and say plainly that this is **not** Thomas a Kempis. `CHUNK_ATTRIBUTIONS` already lists `minus-certum` (`site/scripts/build-content.mjs` L2571, comment at L2562 for this work). No label other than `minus-certum`; ruling 418 applied to a whole work (ruling 643, no precedent), recorded.
- **Marginalia (ruling 125).** 23 recorded (A 13, B 10), the plate count: p. 499 four, p. 500 four, p. 501 five, p. 502 eight (two left, six right), p. 503 two. Clipped ones in bracket form, none completed, none in the body; `Conclusio.` (p. 503 R, beside the closing paragraph) is a marginale, not a heading, as ruling 642; `Aliod` (p. 502 R) recorded as printed. The p. 502 right margin is the dense one, as predicted.
- **Cross-references (ruling 644).** Resolved: p. 499 n. 2 → `bon-pvs-c5-6` (the `Serm. 41`/`51` pair); p. 500 n. 9 → `bon-sent-IV-d45-a3-q1`; p. 501 n. 2 → `bon-pvs-c3-4`; p. 502 n. 4 → `bon-exreg-c1` (`p394-7`, Gregory *Moral.* XXXV c. 14 n. 28); p. 502 n. 7 → `bon-pvs-c3-4` (`p117-3`). **The three forward references to Opusc. XXIII** (p. 501 n. 3 *c. 7*; p. 502 n. 4 *c. 6*; p. 502 n. 6 *c. 10*): no ledger record is produced for any of them (verified in `index/citations.tsv`), so nothing is mis-bound and no exemption is needed; they are transcribed and rendered "Cf. below Opusc. XXIII, Legend of St Francis, c. N". **To re-check when XXIII is built** (the Legenda's c. 6, c. 7 and c. 10 are not asserted here to match).
- **The `loc. cit.` anaphor (D3).** p. 503 n. 1 prints `(loc. cit. III. n. 190.)`, which refers back to the *Vitis Patrum*, Libr. III n. 190, of p. 502 n. 9. `build-citations.py` filed it as `anaphor->page`, resolution `chunk` → `bon-pvs-c3-4` (`citations.tsv` L52157), the previous *crossref* in the chunk. **It is a wrong edge** (a spurious backlink from `bon-pvs-c3-4`), not a printed slip. The `CROSSREF_SLIPS` mechanism already holds the same species (`bon-apol-prol`, `bon-apol-c1`: "NOT a printed slip, a wrong edge retired"). **Recommend: a `CROSSREF_SLIPS` row**, keyed `("bon-imit", "apparatus:p503-1", "loc. cit.")`, retiring the edge to `unresolvable`; the record stays.
- **Corrigenda** none on pp. 499–503; **Rule fragments** 0.
- **Minor observation, no action.** p. 501 n. 10 En nests `*discordiam*` inside an italic span (`(so printed; sound *discordiam*)`); CommonMark nests it harmlessly (not checked in the rendered output).

## PASS 7 — registry, plates, next work

**`VOL8_WORKS` (`site/scripts/build-progress.mjs`).** Absent (the warning in Pass 1). The rows through `viginti-quinque-memorialia` (491–498) all carry `classis: CLASSIS_II`; the setup table lists Opusc. XI–XXIV as Classis II and XXII is in it, and `WORKS` in `build-content.mjs` already carries `classis: VOL8_CLASSIS_II` for this work (L2497). Proposed line after the `viginti-quinque-memorialia` row: `{ slug: "imitatione-christi", title: "Epistle on the Imitation of Christ", first: 499, last: 503, complete: true, classis: CLASSIS_II }, // Vol VIII rulings 639-648; complete: true at the work-close gate (item 654, 2026-12-10)`.

**Plates, pp. 499–503: 5 files, 9,673,907 bytes (≈ 9.23 MiB)** (499 = 1,658,530 · 500 = 2,396,304 · 501 = 2,290,715 · 502 = 2,369,336 · 503 = 959,022), gitignored and regenerable (`extract-pages.py`, PDF = printed + 132). **Keep `p-504.png`** (1,787,319 bytes; Opusc. XXIII's display leaf).

**Opusc. XXIII.** *Legenda sancti Francisci* (the *Legenda maior*), setup table **pp. 504–564, 61 pp, ≈ 53.3K words**; Prologus 504–505 · `INCIPIT VITA BEATI FRANCISCI` · Cap. I–XV to p. 549 · *Miracula post transitum* 549–564. p-504 kept; pp. 505–564 to extract.

## DOCKET: items 649–658 (each answerable in one word; ⭐ = recommendation)

### A. Defects (649–651)

**649. ⭐ D1: worn type, restore the two clear sites and record the band (Pass 4).** Restore AS PRINTED, listed "(so printed)", English unchanged: **`qniesce` and `loqnor`, p. 503** (the closing paragraph and the Arsenius quotation). Record, change nothing, the band of about twenty "read sound" sites above plus the two italics (`displicet`, `excellentissimae`), in the Notes' worn-type paragraph, one 607 sentence stating the residual (and say that the A and B kept lists are the builders' judgement of the cup at 5×, not a pixel line). Then `validate-chunk`, apparatus, census, `build-content`, `tsc`, `polish-style-scan`. Cost ≈ 0.03M Sonnet, no API. *Options:* (a) as above; (b) restore the two AND the twenty (≈ 0.08M; moves 22 sites on a band the gate cannot decide); (c) leave (not recommended: `qniesce`/`loqnor` fail B's own *sanctns* test). ⭐ **(a).**

**650. ⭐ D2: *confrater* row (Pass 5).** Ratify "fellow-brother" for the monk or recluse of the *Vitis Patrum*, keep "fellow-friar" for a Friar Minor's *confrater*; change the row in `tools/check-imit-register.py` from a "register question" to a scoped row; the chunk Notes' "open point for the gate" becomes the row. Binding on Opusc. XXIII–XXIV. *Options:* (a) as above; (b) "fellow-friar" throughout (changes one site in the chunk); (c) rule otherwise. ⭐ **(a).**

**651. ⭐ D3: retire the spurious `loc. cit.` edge (Pass 6).** Add the `CROSSREF_SLIPS` row for `("bon-imit", "apparatus:p503-1", "loc. cit.")` in `tools/build-citations.py`, then the ledger three-step (this is the one `build-citations.py` change this work needs; the derived index loses one backlink from `bon-pvs-c3-4`). Do it in the same pass as item 653 so `authorities.tsv` is committed once. *Options:* (a) `CROSSREF_SLIPS` row; (b) record only (leaves a wrong backlink). ⭐ **(a).**

### B. Records (652–653)

**652. ⭐ Record as built (Pass 2, 3, 6):** structure as printed (display block, ¶¶ 1–16, three unnumbered paragraphs, unnumbered closing paragraph with marginale `Conclusio.`, printed Explicit; page markers in both languages); all 45 footers agree digit for digit; `n. 19` (p. 502 n. 3) stands as 19; `Serm. 41` (p. 499 n. 2) stands as printed, logged as a probable Quaracchi slip; the three ledger lines and the ¶ 11/12 seam confirmed; 23 marginalia; `minus-certum` status line and Notes; five cross-references resolved; the three Opusc. XXIII forward references need no exemption and are to be re-checked when XXIII is built; 0 Rule fragments, 0 Corrigenda rows. *Options:* (a) record; (b) rule otherwise. ⭐ **(a).**

**653. ⭐ Ledger three-step: commit `index/authorities.tsv`.** `python3.11 tools/build-citations.py && python3.11 tools/build-authorities.py && python3.11 tools/build-index-json.py` adds **+8 rows, all `bon-imit`** (p499-2 ×2 [Augustine *Soliloquia*, Bernard `Serm. 41`], p499-4 Gregory *Hom. in Evang.*, p500-12, p501-1, p501-5, p501-10 *Vitae Patrum*, p502-4 Gregory *Moralia*); the gate restored the file to HEAD. Run the three-step again after 649 and 651, then commit the result once with the apply. *Options:* (a) commit with the apply; (b) rule otherwise. ⭐ **(a).**

### C. Registry, plates, close (654–656)

**654. ⭐ `VOL8_WORKS`: add the `imitatione-christi` row, `complete: true`, pp. 499–503, Classis II** (line in Pass 7). *Options:* (a) add with `complete: true`; (b) `complete: false`. ⭐ **(a).**

**655. ⭐ Plate cleanup: delete pp. 499–503, KEEP p-504.** Exactly **5 files, 9,673,907 bytes (≈ 9.23 MiB)**, gitignored and regenerable. Wilson (or the coordinator) runs it **after item 649 is applied** (its restore needs the plates):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-{499,500,501,502,503}.png 2>&1 | wc -l   # expect 5
rm ~/bonaventure-sentences/raw/vision/vol8/p-{499,500,501,502,503}.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-504.png                                  # expect 1
```
(zsh brace lists; p-330, p-579–583, p-678/679, p-755, p-758 and `plate-lignum-vitae.png` are not touched.) *Options:* (a) delete after the apply; (b) keep all. ⭐ **(a).**

**656. ⭐ Close Opusc. XXII on the record.** The apply: chunk 649 (Latin Notes and the two restored forms), register 650 (script row + Notes), `CROSSREF_SLIPS` 651, ledger and `authorities.tsv` 653, registry 654, plates 655; then the suite (apparatus, census, `validate-chunk`, `check-live-flags` (the printed p. 419 `[?]` lines only), `polish-style-scan` (expect CLEAN), `build-content`, `tsc`, `build-progress` (no warning), `check-imit-register.py` again, `rule-concordance.py check` (expect 0 FAIL)). *Options:* (a) close after the apply; (b) hold. ⭐ **(a).**

### D. Next work and push (657–658: Wilson's own OK each, no ⭐)

**657. Opusc. XXIII (*Legenda sancti Francisci*, pp. 504–564): which model, and go?** No ⭐. **61 pp, ≈ 53.3K words, the longest work since XVI**: Prologus 504–505, Cap. I–XV to p. 549, *Miracula* 549–564; p-504 kept, pp. 505–564 to extract; the three forward references from XXII (c. 6, c. 7, c. 10) re-resolve here. Chunking (probably one chunk per chapter, 15–19 chunks) and a shakedown gate would be fixed by a scouting sheet first. **Burn estimate**, calibrated on the Opusc. XXII actuals (scouting ≈ 0.23M, build A ≈ 0.33M, build B ≈ 0.30M, i.e. ≈ 0.126M per page for the build and ≈ 0.05M per page for the scouting; this gate ≈ 0.4M, an estimate not a measurement; XXII all-in to the docket ≈ 1.25M for 5 pp) and on the larger works' curve (XVI 47 pp ≈ 4.0M approved, ≈ 0.085M per page; XVIII 19 pp ≈ 1.8M; XX 16 pp ≈ 1.9M): **scouting ≈ 0.4M · build ≈ 5.2–7.7M · shakedown and work-close gates ≈ 0.6M · apply ≈ 0.1M = ≈ 6.3–8.8M, point estimate ≈ 7M**, so this is hard stop 6 on any reading (state it and ask). **Recommended path (no ⭐):** Sonnet throughout, one agent per step, sequential; approve the SCOUTING sheet alone first (≈ 0.4M), which will restate the build figure and chunk plan; checkpoint at 1.5M on the build. Binding on it: the 603 / 611 / 631 / 645 / 650 register and the 501 worn-type rule as unified by 607 and 649 (state the residual band up front).

**658. ⛔ READY TO PUSH: Wilson's own OK, no ⭐.** Branch `master`; `git rev-list --count origin/master..master` = **6 unpushed commits** before this gate's two (**8 after them**). Merging is not deploying and a push never deploys this site (ruling 488 holds deploys to the Vol VIII close). `git push origin master` is a protected action; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* push / not yet.

---

## MECHANICAL FIXES MADE BY THIS GATE

None to chunks, registry, ledger or plates. Added: this file. The ledger three-step changed `index/authorities.tsv` (+8 `bon-imit` rows), which was **restored to HEAD** (item 653). `site/src/data/*` (gitignored) regenerated in place.

## SCRIPTS AND LIMITS

- Existing tools used: `check-vol5-apparatus.py --volume vol8`, `check-vol5-census.py`, `validate-chunk.py`, `check-live-flags.py vol8`, `polish-style-scan.py --volume 8`, `rule-concordance.py check`, `check-imit-register.py`, `check-memor-register.py`, `check-regnov-register.py`, the three-step ledger, `node site/scripts/build-content.mjs`, `build-progress.mjs`, `tsc --noEmit`.
- Scratch only (session scratchpad, not in the repo): a column cropper (footer blocks at 1.4–1.5×), tile cutters (4–8×), tesseract `lat` TSV per leaf as the u/n screen, and a tile sheet of the kept forms.
- **Limits of this read.** Footers were read for every digit and sigla and the kept forms, not diffed word by word against the chunk Latin (the three XXI-D3 species, a lower-case initial, `seq.`/`seqq.` and an abbreviation silently expanded, were looked for and not found; they cannot be excluded for every entry). The body was read whole at 0.55–0.62× on pp. 499–501 and 503 (p. 502 at 0.5×) for structure and seams and at 4–5× only at the OCR-flagged and kept sites; worn-type judgements are by eye and, as at XXI, cannot be made objective from the pixels. The Prolegomena authenticity quotations were not re-read at the gate (the builders read them on the plate, PDF 91 and 92).

---

## APPLIED STATUS (2026-12-11, Wilson: approve all)

| item | status |
|---|---|
| 649 D1 | APPLIED: `qniesce`, `loqnor` (p. 503) restored as printed after plate check; band recorded in Notes |
| 650 D2 | APPLIED: scoped *confrater* row in `tools/check-imit-register.py`; Notes point ruled |
| 651 D3 | APPLIED: `CROSSREF_SLIPS` row for p503-1 `loc. cit.` |
| 652 | RECORDED |
| 653 | APPLIED: `index/authorities.tsv` +8 `bon-imit` rows committed |
| 654 | APPLIED: `VOL8_WORKS` row, `complete: true`, Classis II |
| 655 | COORDINATOR: plates not deleted by the apply |
| 656 | **Opusc. XXII CLOSED** |
| 657 | Opusc. XXIII scouting only approved; build not approved |
| 658 | pushed through `68db0e11` |

Suite after the apply: apparatus 105 / 5,043 all passed; census Rosters agree; validate-chunk 0 failed; live flags only p. 419 `[?]`; polish CLEAN; rule-concordance 0 FAIL; build-content 43 books; tsc clean; build-progress no warning; the three register scripts exit 0.
