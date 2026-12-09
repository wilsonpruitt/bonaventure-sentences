# Vol VIII — Opusc. XXI *Epistola continens viginti quinque memorialia* WORK-CLOSE GATE (pp. 491–498; rulings 618–627) — DOCKET 628–638 AWAITS WILSON

**STATUS: RUN 2026-12-09 (Sonnet, read-only; ruling 618).** Nothing was applied: no chunk, Notes, registry row, ledger file, plate, `VOL8_WORKS` flag, push, deploy or deletion. Added by the gate: this sheet only (no new check script; `tools/check-memor-register.py` already exists). The ledger three-step WAS re-run and **changed no tracked file** (`git status` clean afterwards; nothing to restore, nothing to commit: item 633). Gitignored build output (`site/src/data/*`) was regenerated in place. **Scope:** `vol8/bon-memor-prol` (pp. 491–493, 28 entries) and `vol8/bon-memor-spec` (pp. 493–498, 57 entries): **85 entries**.

**How to answer.** "Approve all" takes every ⭐ (item 637, Opusc. XXII model + go, and item 638, the push, carry no ⭐: each is Wilson's own OK, separately; there is no deploy item, ruling 488 holds deploys to the Vol VIII close; the site is NOT git-connected, so a push never deploys). Otherwise give the item number and the option letter. Vol VIII rulings run to 627, so this docket is numbered **628–638**. This gate proposes no J-item.

## Verdicts

| # | check | result |
|---|---|---|
| 1 | Titles, order, rubrics (ruling 621) | PASS: Prologue / `Explicit Prologus` / General / Special 1–25 / Conclusion / closing ¶ / Explicit in order; all 25 rubrics match the plate (1–4, 7–24 read on the plate; 5, 6, 25 not separately viewed, builders' reading stands); **D2** (English lacks the p. 497 page marker) |
| 2 | Footers, 85 entries against the plate (every digit) | all 85 read at 1.5–1.7×, every digit agrees; **D3**: three Latin discrepancies (p. 492 n. 12, p. 493 n. 7, p. 497 n. 3); ledger lines confirmed |
| 3 | Seams | chunk boundary p. 493 and session seam memorial 20/21 p. 495: both agree, nothing dropped or duplicated |
| 4 | Worn type, 501 as unified by 607, three sessions | **D1**: 2 clear forms to restore, 7 borderline, 4 doubtful over-kept; p. 494–495 body re-read whole: no further non-word |
| 5 | Register across both chunks | script run; *servitude* off-table (**D4**), *quies* "rest" / *quietus* "quiet" are consistent as parts of speech (**D4**) |
| 6 | Marginalia, n. 7 gloss, 622/623 lines, `tr-vacare`, cross-references | PASS (item 632) |
| 7 | Suite | all clean (below) |
| 8 | `VOL8_WORKS`, plates, next work | row absent, proposed (634); plates 8 files (635); 637 |

## PASS 1 — suite (all re-run at the gate)

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **104 chunks, 4,998 entries, all checks passed**; per page 491 = 10 · 492 = 14 · 493 = 13 · 494 = 10 · 495 = 11 · 496 = 12 · 497 = 10 · 498 = 5 = **85** |
| `check-vol5-census.py` | 104 on disk / in ledger; 312 runovers (276 gutter, 36 page); "Rosters agree"; ledger lines `bon-memor-prol p.491 n.4:gutter`, `bon-memor-spec p.493 n.7, p.494 n.5, p.497 n.5:gutter` present and each seen crossing the gutter on the plate |
| `validate-chunk.py` ×2 | each "1 checked, 0 failed" |
| `check-live-flags.py vol8` | only the printed `[?]` of p. 419 n. 11 (not ours); zero in the two chunks |
| `polish-style-scan.py --volume 8` | CLEAN, 104 files |
| `node site/scripts/build-content.mjs` | 42 books, 2,564 questions, 2,564 translated |
| `tsc --noEmit` (site) | clean |
| `build-progress.mjs` | Tome VIII 493 / 676 pp.; warning "WORK SLUG NOT IN THE VOL V/VI MAP: viginti-quinque-memorialia" (item 634) |
| `rule-concordance.py check` ×2 | prol 0 fragments; spec 1 NONRULE (`quae ducit ad mortem`, the Prov./Eccli. phrase, not the Rule); 0 FAIL |
| `check-memor-register.py` | run; see Pass 5 |
| ledger three-step | slips 87 / 0 stale, 12,143 backlinks (+2 over the Regula gate: the new work's resolved cross-references); **`git status` clean, no tracked diff** |

## PASS 2 — footers and digits (85 entries, plate at 1.5–1.7×)

Every apparatus block of pp. 491–498 was cropped left and right and read entry by entry against the chunk's Latin; every cross-reference digit agrees (Eph. 4, 22 / Col. 3, 9; Prov. 25, 22; Rom. 12, 20; II Cor. 12, 11; I Cor. 3, 18; Isai. 58, 6; II Tim. 2, 4; Phil. 4, 7; Matth. 11, 28; Isai. 66, 8; Hebr. 4, 12; Matth. 11, 29; Ps. 44, 8; Hebr. 1, 9; Ps. 113, 5; Isai. 5, 20; Psalm. 102, 14; I Cor. 1, 30; Ier. 3, 2; Psalm. 129, 1; Isai. 59, 1 and 50, 2; Hebr. 10, 35 / 4, 16; I Petr. 1, 9; Iob 5, 9; Ier. 51, 50; Gal. 4, 26; pag. 62, nota 6; Ps. 70, 16; Gen. 24, 27; Ps. 118, 32 and 20; Gen. 49, 26; Sap. 1, 3; Gal. 1, 15; Rom. 8, 21; Phil. 2, 6; Psalm. 38, 2; Ps. 140, 3; pag. 476, nota 3; Mich. 7, 14; Eccli. 4, 25; Ps. 67, 23; II Reg. 1, 26; Matth. 25, 40; Prov. 7, 2; Deut. 32, 10; Thren. 3, 28; Isai. 21, 8; Hab. 2, 1; II Cor. 11, 14; Psalm. 120, 4; Gen. 32, 27; Soliloq. c. 1 n. 42; Col. 1, 10; I Tim. 6, 14; Matth. 5, 29 / 18, 9; Marc. 9, 46; Gennadius c. 24 (alias 54); IV Sent. d. 15 p. II a. 1 q. 1; Luc. 17, 10; Prov. 8, 31; Matth. 16, 24 / 7, 7; Eccli. 27, 4; Hebr. 12, 11; Rom. 16, 27; I Petr. 4, 11). Footer numerals sequential on every leaf. **Three Latin discrepancies (D3):**
- **p. 492 n. 12:** the plate prints `Ps. 70, 16: introibo in potentias Domini` with a lower-case *i* (read at 5×); the chunk Latin has `Introibo`.
- **p. 493 n. 7:** the plate prints `Epist. I. Cor. 5, 7. seq., et dein Rom. 6, 4` (one *q*, read at 4×); the chunk Latin has `seqq.` (the English "5, 7 ff." would then read "5, 7 f.").
- **p. 497 n. 3:** the plate prints `(inter opera August.)` abbreviated (read at 3×); the chunk Latin expands it silently to `Augustini` (the English "among the works of Augustine" stands).

Runover entries: p. 491 n. 4, p. 493 n. 7, p. 494 n. 5, p. 497 n. 5 each seen continuing from the left block to the head of the right block; p. 495, 496, 498 have none. p. 497's foot prints the sheet signature `S. Bonav. — Tom. VIII.` and folio `63` (layout, not notes), as the chunk says.

## PASS 3 — seams

| seam | plate | result |
|---|---|---|
| p. 493 chunk boundary | left column: `… exercere, ex quibus certa memorialia subscribuntur.` / centred `MEMORIALIA SPECIALIA.` / `1. De concupiscentiis mortificandis ⁵.` / `Primum ergo oportet ante omnia, te concupien-` | agrees; prol ends at *subscribuntur*, spec opens at the heading; nn. 1–4 / 5–13 split by anchor (n. 4 `memoriatia`, n. 5 the rubric anchor) |
| p. 495 session seam (memorial 20 / 21) | `… per alium, causa vel occasio fias ¹⁰.` / rubric `21. Quod consolationes et tribulationes occulte teneas.` / `Vigesimum primum, ut virtutes vel gratias spirituales … divina misericordia ¹¹` | agrees; footnote 11 `Codd. E F G divina largitio.` is the leaf's last; continuous at the p. 496 head (`operari dignatur`) |

## PASS 4 — worn type under 501 as unified by 607 (**D1**)

**Method.** Tesseract (`lat`) on each 300 dpi leaf as a screen; every OCR word that differs from the chunk by a u/n swap (43 sites) cut to a 2× tile; the builders' kept lists and undecidable / "read sound" lists cut to 2× tiles; doubtful sites re-cut at 4.5–5×; **p. 494 and p. 495 body read whole at 1.4–1.5× in 8 strips** (the hand-off's unread region).

**p. 494–495 body (session A, never re-read).** Read whole: **no non-word beyond the already-kept `nbique`** (memorial 14, 5× shows an arched *n* in the *u* slot, confirmed). The OCR-flagged sites there (`omni`, `mendo` = *timendo*, `minum` = *Dominum*, `mini` = *Domini*, `lens` = *volens*, `ligens` = *eligens*, `moris`) read sound; the margin `[…]ndum.` p. 495 L reads as recorded.

**Kept forms confirmed as non-words at 2×:** `huinsmodi`, `gaudinm`, `tribnatur`, `antem`, `tamdin`, `crescamns`, `dnbio` (p. 491–493), `nbique` (494), `nimiumqne`, `eins` (496), `inbilo`, `indnbitanter` (497), `fnturo` (498): **13 confirmed**. Read at 2× but **doubtful**, and kept by the builders: `Tn` and `nbi` (p. 492), `abstnlit` (p. 492), `effectn` (p. 493); `subsequentibns` (p. 493) is mushy: **4 doubtful over-kept + 1 mushy**. Not individually re-viewed (kept lists as the builders state them): `gandens` (493) and the apparatus forms `omitlit`, `mirabite`, `cuslodiam`, `substiluunt`, `omiltunt`, `praefigil`, `etige`, `el pro` (494), `etargiri` (495), `diqne` (497, seen as printed in the footer read), `omillit` ×2, `reguta`, `cardinatis` (498), `memoriatia` (493 n. 4, seen): **17 of the 35 kept forms (13 prol+spec body, 22 spec) not tile-checked beyond the footer read.** The footer reads showed each as printed.

**Read sound by the builders, non-word or borderline at the gate.**
- **Clear (restore, 2):** **`coniunctae` p. 497** (memorial 24; prints `coninnctae` at 2× and 5×, the *u* an arched *n*) and **`Ponuntur` p. 493** (`Ponuntur antem` memorial 1 / General: prints `Ponnntur` at 2×, beside the kept `antem`).
- **Borderline (n-arch visible at 4.5–5×, word readable at 2×; 7):** `rennensque` (p. 493, memorial 3 right column), `paucis` (p. 493 n. 12 apparatus, `pancis`), `eum` (p. 496, `enm`), `summa` (p. 497, `snmma`), `vultus` (p. 497, `vultns`), `adiacentium` (p. 497, `adiacentinm`), and the italic lemma `habens` (p. 493 n. 6 / n. 12, `habeus` at 4.5×; the italic *a* / *u* of this forme gives me both readings in the same note).
- **Read sound confirmed at 2× / 5× (≈ 40 sites):** the ≈ 25 OCR-flagged u/n sites of pp. 491–497 (`Quare`, `inscribunt`, `appetimus`, `quasi`, `memorialium`, `tunc`, `consolationibus`, `omnibus`, `ipsum`, `ambules`, `Tertium`, `reputans`, `omni`, `sensibus`, `deus`/`videns`, `teneritudinem`, `observandum`, `quas`, `culpam`, `videantur`, `dignetur`, `aut`, `sensuum`) and from the builders' lists `occultissima`, `sollicitudine`, `tractans`, `excusationis`, `tenueris` (5×: *u* with its cup), `ut` (memorial 21).
- **Margin sites:** p. 497 L `[…]a sunt` reads `snnt` (bold, 4.5×); the kept precedent `Oraudum.` (printed so) shows margin forms are carried as printed when decisive, so `snnt` is a candidate on the same footing; clipped, not completed.

**Finding.** There is **no line at ≤ 2× that separates the "kept" from the "read sound" sets**: four kept forms (`Tn`, `nbi`, `abstnlit`, `effectn`) look no more n-like to me than the borderline seven, and the two clear sites (`coniunctae`, `Ponuntur`) look more n-like than those four. This is the Regula novitiorum gate's finding again ("a mixed-confidence 2× reading"); the three builder sessions applied one sentence three ways (session A 1.7× + 4–6×, session B 3.5–6×, chunk 1 4–6×). The honest residual is a boundary band of about a dozen sites in the 85-entry, 8-leaf work; the judgement cannot be made objective from the pixels (a column-fill test on the 300 dpi glyphs was tried and does not separate *u* from *n* at 20 px x-height).

## PASS 5 — register across both chunks (rulings 624, 603, 611; **D4**)

`python3 tools/check-memor-register.py` (exit 0): one English word per ruled term: *memorialia* "memorials" ×3; *colligatio* "bond(s)"; *custodia* "guard / guarding" (verb *custodire* "guard", noun "guarding"); *accidia* "accidie"; *singulares* "particular"; *iuvenes imberbes* "beardless youths"; *servire* "serve" ×2; *servitium* "service(s)"; *obedientia* "obedience / obey"; *praelatus* "prelates"; *maiores* "superiors"; *vacare* "free for" ×2; *accusatio* "accusation" ×3; *defectus* "defects"; *viscera* "bowels" ×3; *reputatio* "reckon / reckoning"; *servus inutilis* "useless servant"; *pro posse* "as far as you can / as much as you can" (three different Latin phrases, *pro / iuxta / toto posse*: not an inconsistency); *Frater* "brother" (the *confrater* "fellow-friar" is a different word). Builder flags:
- ***servitude* (prol ¶ 9, *Aegyptiaca servitute*), off-table.** It renders *servitus*, a different Latin word from *servitium* "service(s)" (Regula novitiorum gate: "the one miss is *servitus* 'servitude of the devil', a different word"). Proposal: add *servitus* "servitude" as a row.
- ***quietus* "rest" (prol ¶ 3) vs "quiet" (spec).** The two English words render two Latin forms: *quietem* (noun *quies*, prol ¶ 3 *pacatae mentis gratam interrumpit quietem*) is "rest"; *quietus* (adjective, memorial 12) is "quiet". The `tr-vacare` note already says "*quies* and *requies* take that word [rest]". **Not an inconsistency as built**; proposal: ratify *quies* "rest" (noun) / *quietus* "quiet" (adjective) as the row.

## PASS 6 — the remaining checks (item 632)

- **Marginalia (ruling 125):** every margin the chunk records is present in bracket form where clipped; seen on the plate and agreeing: p. 494 L `Exemplum / Christi imi- / tandum ex / amore.`; p. 494 R `Nota[…]` (memorial 13); p. 495 L `[…]ndum.`; p. 495 R `Singulares / amicitiae fu- / giendae.`; p. 496 L `Notandum.`; p. 496 R `Septi[…] / mir[…] / consc[…]` (clipped at the trim edge). The p. 497 L clipped glosses (five) and p. 497 R `Oraudum.` were not re-viewed individually; p. 497 `snnt` noted under D1. None carried in the body; none completed.
- **p. 496 n. 7 gloss** (*nunc te ruentem, nunc Deum te timentem, sublevantem, retinentem et attrahentem, nunc Deum te ingratum per omnia concernentem considerans, ineffabilibus etc.*): the English parses *Deum* as the subject of the participles ("now God, you fearing, lifting, holding and drawing you"); the Latin is a text-critical variant of the editors and its syntax is genuinely obscure; the entry says so ("the syntax of this variant is obscure, and the gloss is literal"). Not an error that the plate settles; proposal: leave, as flagged.
- **622 authenticity line:** present in the prol Notes (the Prolegomena sentence *Omnem autem dubitationem tollunt …*, quoted once, nowhere in the text; no attribution label). **623 title line:** present (title, running head *Epistola de XXV memorialibus*, p. 491 n. 1, one home).
- **`tr-vacare`:** the English-only note covers both sites that render *vacare* "be free for" in the body (memorial 17, p. 495, marker; memorial 21, p. 496, named in the note) and the p. 496 n. 1 apparatus *vacare* (rendered "to be free for"); no *vaca-* word is rendered "rest"; the one other *vaca-* string is *lavacrum*. PASS.
- **Cross-references (ruling 625):** `bon-sol-c4-n9-19` (p. 492 n. 12, *supra pag. 62 nota 6*), `bon-regnov-c1-2` (p. 494 n. 7, *pag. 476 nota 3*), `bon-sol-c1-n29-46` (p. 496 n. 7, *Soliloq. c. 1 n. 42*), `bon-sent-IV-d15-p2-a1-q1` (p. 497 n. 3) all resolve; the ledger three-step honoured them (12,143 backlinks).
- **Page markers:** Latin has 491–493 / 493–498; English has 491–493 / 493, 494, 495, 496, **498 — no 497 (D2)**.

## PASS 7 — registry, plates, next work

**`VOL8_WORKS` (`site/scripts/build-progress.mjs`).** Absent (the warning above). The existing rows, through `regula-novitiorum`, 475–490, all carry `classis: CLASSIS_II` ("Classis II. Opuscula ad Ordinem spectantia"; Classis I closes with `vitis-mystica`), so Opusc. XXI is Classis II. Proposed line after the `regula-novitiorum` row: `{ slug: "viginti-quinque-memorialia", title: "Epistle Containing Twenty-Five Memorials", first: 491, last: 498, complete: true, classis: CLASSIS_II }, // Vol VIII rulings 618-627; complete: true at the work-close gate (item 634, 2026-12-09)`.

**Plates, pp. 491–498: 8 files, 15,479,764 bytes (≈ 14.76 MiB)**, gitignored and regenerable (`extract-pages.py`, PDF = printed + 132). **Keep `p-499.png`** (1,658,530 bytes; Opusc. XXII's display leaf).

**Opusc. XXII.** *Epistola de imitatione Christi*, setup table pp. 499–503 (5 leaves, 4.6K words, one letter, PDF 631ff (+132)); a work of about 8 pp or less is ONE chunk (setup §), so one chunk, no session split; p-499 kept, pp. 500–503 to extract.

## DOCKET: items 628–638 (each answerable in one word; ⭐ = recommendation)

### A. Defects (628–631)

**628. ⭐ D1: worn type, restore the clear sites and record the boundary band (Pass 4).** Restore AS PRINTED, listed "(so printed)", English unchanged: **`coniunctae` p. 497 → `coninnctae`** (memorial 24) and **`Ponuntur` p. 493 → `Ponnntur`** (memorial 1 / General). Record the band, change nothing: the seven borderline (`rennensque`, `pancis` n. 12, `eum` p. 496, `summa`, `vultus`, `adiacentium`, `habens`), the four doubtful over-kept forms (`Tn`, `nbi`, `abstnlit`, `effectn`) and the margin `snnt` p. 497 L; replace the chunk-2 Notes sentence "The work-close gate should run one uniform worn-type pass" and `bon-memor-prol`'s per-chunk lists by one 607 sentence stating the residual. Then `validate-chunk` ×2, apparatus, census, `build-content`, `tsc`. Cost ≈ 0.03–0.05M Sonnet, no API. *Options:* (a) as above; (b) restore the clear two AND the seven borderline, and un-keep the four doubtful (≈ 0.08M; moves 13 sites on a band the gate cannot decide); (c) leave (not recommended: `coniunctae` is a non-word at 2× and was read sound). ⭐ **(a).**

**629. ⭐ D2: English page marker (Pass 6).** Add `<!-- page 497 -->` to the English of `bon-memor-spec` at the Latin's break: Latin `considerans et discutiens <!-- page 497 --> attentissime`; English `considering and examining <!-- page 497 --> most attentively` (memorial 24, p. 496 foot). Then `validate-chunk`, `build-content`. Mechanical, ≈ 0.01M. *Options:* (a) fix; (b) leave. ⭐ **(a).**

**630. ⭐ D3: three footer Latin readings to the plate (Pass 2).** (i) p. 492 n. 12: `Introibo` → `introibo` (Latin; English stays "I will enter"); (ii) p. 493 n. 7: `seqq.` → `seq.` and the English "5, 7 ff." → "5, 7 f."; (iii) p. 497 n. 3: `Augustini` → `August.` in the Latin (English "among the works of Augustine" stays; expansion belongs in the English only). *Options:* (a) fix the three; (b) leave. ⭐ **(a).**

**631. ⭐ D4: register rows (Pass 5).** Add *servitus* "servitude" (prol ¶ 9; a different word from *servitium* "service(s)") and ratify *quies* "rest" (noun) / *quietus* "quiet" (adjective) as built (prol ¶ 3 / memorial 12); both binding on Opusc. XXII–XXIV; the chunk Notes' "off-table" remark becomes the row. *Options:* (a) as above; (b) rule otherwise. ⭐ **(a).**

### B. Records (632–633)

**632. ⭐ Record as built (Pass 6):** marginalia per ruling 125 (clipped ones in bracket form, none completed); the p. 496 n. 7 gloss left literal and flagged obscure; 622 and 623 lines present; `tr-vacare` covers both *vacare* sites; four cross-references resolved; the 25 rubrics ratified as applied (624); 0 Rule fragments, 0 Corrigenda rows (625). *Options:* (a) record; (b) rule otherwise. ⭐ **(a).**

**633. ⭐ Ledger three-step: no commit (Pass 1).** `python3.11 tools/build-citations.py && python3.11 tools/build-authorities.py && python3.11 tools/build-index-json.py` changes **no tracked file** this time (unlike the Regula novitiorum gate's 74 `authorities.tsv` rows: the chunk commits already wrote this work's rows). Nothing to commit. *Options:* (a) record; (b) rule otherwise. ⭐ **(a).**

### C. Registry, plates, close (634–636)

**634. ⭐ `VOL8_WORKS`: add the `viginti-quinque-memorialia` row, `complete: true`, pp. 491–498, Classis II** (line in Pass 7). *Options:* (a) add with `complete: true`; (b) `complete: false`. ⭐ **(a).**

**635. ⭐ Plate cleanup: delete pp. 491–498, KEEP p-499.** Exactly **8 files, 15,479,764 bytes (≈ 14.76 MiB)**, gitignored and regenerable. Wilson runs it by hand, **after item 628 is applied** (its re-read needs the plates):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-49{1..8}.png 2>&1 | wc -l   # expect 8
rm ~/bonaventure-sentences/raw/vision/vol8/p-49{1..8}.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-499.png                     # expect 1
```
(zsh brace ranges; p-330, p-579–583, p-678/679, p-755, p-758 and `plate-lignum-vitae.png` are not touched.) *Options:* (a) delete after the apply; (b) keep all. ⭐ **(a).**

**636. ⭐ Close Opusc. XXI on the record.** The apply: chunks 628–631 (Latin, English, Notes, markers, register); registry 634; plates 635; then the suite (apparatus, census, `validate-chunk` ×2, `check-live-flags` (the printed p. 419 `[?]` lines only), `polish-style-scan` (expect CLEAN), `build-content`, `tsc`, `build-progress` (no warning), `python3 tools/check-memor-register.py` again, `rule-concordance.py check` ×2 (expect 0 FAIL)). *Options:* (a) close after the apply; (b) hold. ⭐ **(a).**

### D. Next work and push (637–638: Wilson's own OK each, no ⭐)

**637. Opusc. XXII (*Epistola de imitatione Christi*, pp. 499–503): which model, and go?** No ⭐. 5 leaves, about 4.6K words (setup table), one letter: **one chunk** (a work of about 8 pp or less is one chunk), no session split, no sub-units to number; p-499 kept (display leaf), pp. 500–503 to extract. A short scouting sheet first (manifest, codices, apparatus, authenticity line, title, decisions), then the chunk, the gate and the apply. Rough burn on the Opusc. XIX–XXI curve (Opusc. XXI cost ≈ 0.1–0.14M a leaf all-in over 8 leaves, ≈ 1.1M approved): **≈ 0.5–0.7M** for 5 leaves, one builder session instead of three, so nearer the low end; to be restated in the scouting sheet (hard stop 6: state the figure and ask). Binding on it: the 603 / 611 / 631 register and the 501 worn-type rule as unified by 607 and 628.

**638. ⛔ READY TO PUSH: Wilson's own OK, no ⭐.** Branch `master`; `git rev-list --count origin/master..master` = **9 unpushed commits** before this gate's two (**11 after them**). Merging is not deploying and a push never deploys this site (ruling 488 holds deploys to the Vol VIII close). `git push origin master` is a protected action; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* push / not yet.

---

## MECHANICAL FIXES MADE BY THIS GATE

None to chunks, registry, ledger or plates. Added: this file. The ledger three-step changed no tracked file. `site/src/data/*` (gitignored) regenerated in place.

## SCRIPTS AND LIMITS

- Existing tools used: `check-vol5-apparatus.py --volume vol8`, `check-vol5-census.py`, `validate-chunk.py`, `check-live-flags.py vol8`, `polish-style-scan.py --volume 8`, `rule-concordance.py check`, `check-memor-register.py`, the three-step ledger, `node site/scripts/build-content.mjs`, `build-progress.mjs`, `tsc --noEmit`.
- Scratch only (session scratchpad, not in the repo): tesseract `lat` TSV per leaf; a tile-sheet cutter (OCR word → 560 px line crop at 2×), a strip cutter (body strips at 1.4–1.5×, footer blocks at 1.5–1.7×), a zoom cutter (4.5–5×).
- **Limits of this read.** Judgments are by eye on 2× tiles; p. 496–498 body was read only at the flagged sites and the rubrics and margins above (not whole); rubrics 5, 6, 25 and the p. 497 margins were not separately viewed. The 17 kept forms not tile-checked were seen as printed in the footer reads only.

## APPLIED STATUS (2026-12-09, after Wilson's "approve all" = items 628-636 as their star recommendations)

| Item | Status |
|---|---|
| 628 D1 | APPLIED: `coninnctae` p. 497 and `Ponnntur` p. 493 restored AS PRINTED, "(so printed)", English unchanged, each verified on the plate; borderline band (7 + 4 doubtful + margin `snnt`) recorded only in the chunk-2 Notes (607 residual sentence replacing "the gate should run one uniform pass"); chunk-1 Notes list updated (16 forms) |
| 629 D2 | APPLIED: English `<!-- page 497 -->` in `bon-memor-spec` (memorial 24, "considering and weighing <!-- page 497 --> most attentively"; the gate sheet's "examining" was a slip, the English reads "weighing") |
| 630 D3 | APPLIED: p. 492 n. 12 `introibo`; p. 493 n. 7 `seq.` (English "5, 7 f."); p. 497 n. 3 `August.`, each verified on the plate |
| 631 D4 | APPLIED: *servitus* "servitude" row in `tools/check-memor-register.py` (and *servitium* regex narrowed so *servitude* is no longer off-table there); *quies* "rest" / *quietus* "quiet" ratified; recorded in the chunk-2 Notes |
| 632 | RECORDED as built |
| 633 | RECORDED: the gate's three-step changed no tracked file; re-run after the apply it changed `index/authorities.tsv` by one line only (the p497-3 `August.` text from 630), committed with the apply |
| 634 | APPLIED: `VOL8_WORKS` row, 491-498, `complete: true`, Classis II; `build-progress` warning gone |
| 635 plates | APPROVED; carried out by the coordinator, NOT by this apply (p-491...p-498 delete, keep p-499) |
| 636 close | CLOSED 2026-12-09 |
| 637 Opusc. XXII model / go | unanswered |
| 638 push | unanswered |
