# Vol VIII — Opusc. XXIII *Legenda maior* WORK-CLOSE GATE (pp. 504–564; rulings 659–669) — PART 1 (pp. 504–534, chunks 1–5)

**STATUS: SESSION 1 OF 2 RUN 2026-12-11 (Sonnet, read-only; ruling 659's go covers the gate, ruling 668 sets its shape). DOCKET 670– IS PROVISIONAL; SESSION 2 APPENDS PART 2 (pp. 535–564) AND RENUMBERS IF NEEDED. NOTHING WAS APPLIED:** no chunk, Notes, registry row, ledger file, plate, push or deploy. Added by the gate: this sheet (and the top block of `next-session-resume.md`). The ledger three-step WAS re-run: it changed one tracked file, `index/authorities.tsv` (**+16 rows, all `bon-leg-*`**, see Pass 8), and the file was **restored to HEAD** (`git checkout index/authorities.tsv`, tree clean); committing it is **item 675**, for session 2 to carry.

**How to answer.** "Approve all" takes every ⭐. Item numbers run from **670** (Vol VIII rulings run to 669). Items for the close, the next work (Opusc. XXIV, model + go, no ⭐) and the push (no ⭐) are session 2's.

**How this part was read.** Three below-standard stretches re-read in full at 2.2× (half-column strips, every strip compared line by line with the chunk Latin, contested glyphs re-cut at 4–12×): Cap. V (pp. 516–519), Cap. VII (pp. 523–526 down to the Cap. VIII heading), pp. 526–528. All 136 + 153 footer entries of pp. 504–533 were read word by word at 1.5–1.8× under the narrowed digit rule (ruling 668; it was **never reversed**: no mismatch of builder / second read / resolver arose). Worked as four forks of this session plus the main session's own checks.

## Verdicts

| # | check | result |
|---|---|---|
| 1 | Structure, titles, order, ¶ numbers, page markers (both languages), seams | **PASS** (one mechanical marker, M1, p. 525 ¶ 8) |
| 2 | Footers pp. 504–533, every entry | **PASS on the Latin**; one defect in session 2's chunk (**D3**, p. 533 n. 9); two records (p. 515 n. 6, p. 507 n. 3); builders' flagged digits CONFIRMED (Pass 2) |
| 3 | Below-standard stretches at ≥ 2× | body text **agrees word for word** on Cap. V, Cap. VII and pp. 526–528 (no dropped word, no misnumbered ¶, no wrong punctuation); **D1**: worn-type misses |
| 4 | Worn-type uniformity across the ten sessions | **FAIL: D1** (three different thresholds; Pass 4) |
| 5 | Register (script, `--titles`, *pietas*, *comes*, *Religio*, *Terra Laboris*) | scripts exit 0; PASS; *Terra Laboris* is not in pp. 504–533 (it is chunks 6–8's); docket 674 |
| 6 | Ruling 662 deviation (Prologus ¶ 5 list) | docket 673, ratify as printed |
| 7 | Corrigenda 509, 525 n. 6, 526 n. 2; authenticity Notes (663) | **PASS** (Pass 6) |
| 8 | Suite; ledger three-step | all clean; `authorities.tsv` +16 → restored (item 675) |

## PASS 1 — suite (re-run at the gate)

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **116 chunks, 5,630 entries, all checks passed** |
| `check-vol5-census.py` | vol8 116 on disk / in ledger; 342 runovers; "Rosters agree" |
| `python3.11 tools/validate-chunk.py` on the five chunks | each "1 checked, 0 failed" |
| `check-live-flags.py vol8` | only the printed `[?]` of p. 419 n. 11 (not ours) |
| `polish-style-scan.py --volume 8` | CLEAN, 116 files |
| `rule-concordance.py check` (five chunks) | 0 FAIL / 0 fragments; NONRULE 4 · 14 · 20 · 35 · 22 |
| `check-leg-register.py` and `--titles` | both exit 0 (Pass 5) |
| `node site/scripts/build-content.mjs` | 44 books, 2,576 questions, 2,576 translated |
| `npx tsc --noEmit` (site) | clean |
| `node site/scripts/build-progress.mjs` | Tome VIII 559 / 676 pp.; warning "WORK SLUG NOT IN THE VOL V/VI MAP: legenda-maior" (the `VOL8_WORKS` row, session 2) |
| ledger three-step | slips 107 / 0 stale, 12,186 backlinks; `authorities.tsv` +16 → restored (675) |

## PASS 2 — footers and digits (ruling 668, narrowed)

Entries per leaf, all agreeing with the chunks (plate = chunk): 504 = 10 · 505 = 6 · 506 = 9 · 507 = 8 (nn. 1–7 chunk 1, n. 8 chunk 2) · 508 = 11 · 509 = 7 · 510 = 12 · 511 = 10 · 512 = 8 · 513 = 7 · 514 = 12 · 515 = 9 · 516 = 10 · 517 = 7 · 518 = 10 · 519 = 11 (8 + 3) · 520 = 9 · 521 = 10 · 522 = 11 · 523 = 12 · 524 = 10 · 525 = 12 · 526 = 10 (4 + 6) · 527 = 9 · 528 = 9 · 529 = 8 · 530 = 12 (n. 12 runs on to p. 531) · 531 = 9 (+ the n. 12 tail) · 532 = 12 · 533 = 9 (nn. 1–3 chunk 5, nn. 4–9 chunk 6); p. 534 opens a clean register. Sigla runs (Roman I against the flagged Arabic 1 of `ed. 1`), `seq.`/`seqq.`/`loc. cit.`/`cfr.` and capitals agree; the XXI-D3 species (lower-case initial, silent expansion, dropped clause) was looked for and not found.

**Narrowed digit rule: counts.** About 84 `ad an.`/`Anno` years (pp. 504–518 ≈ 34; pp. 519–533 ≈ 50, about 20 of them cut at 6–12× on the reader's own doubt) and about 157 Scripture references (≈ 105 + ≈ 52) were confirmed three ways (builder, second read at 1.5–1.8×, resolver: the `verse` rows of `citations.tsv`, all confidence A; the resolver holds no `ad an.` rows, every Wadding `loc. cit.` is unresolvable by design, so years rest on two reads plus sequence). Other digits (`pag.`, `n.`, `c.`, `nota`) read once at 1.5×. **No leaf needed the reversal.**

**Builders' flagged digits, re-read at 5×:** p. 521 n. 5 `1217, n. 10` and `1219, n. 1`, n. 6 `1212, n. 10`: the digit before the 0 is a stem with a top-left flag and no crossbar (a **1**); `n. 10` stands. p. 522 n. 3 `1211`: bar with no triangle, the following `14` shows a true 4 (a **1**); `1211` stands. p. 526 n. 2 `Cap. 9. n. 4.`: a closed-triangle 4 with crossbar: the printed digit is 4. p. 525 n. 6: printed `Sa-`/`thianum` (the glyph after the hyphen is shorter than the *h* ascender: a *t*, no *r*). p. 511 n. 6 `Marc. 3, 14` (round 3, flagged 1, true 4): the printed slip stands as logged. **p. 533 n. 9: see D3.**

**D3. ⭐ p. 533 n. 9, lone `1`: it is the Roman siglum I, not `ed. 1` (chunk 6's file, `vol8/bon-leg-c10-11.md`).** The glyph after `*prae devotione*` is a plain stem, flat top and foot, no flag: the same shape as the Roman I of `Vita I.` three lines later in the same block; the Arabic 1 of `Cant. 3, 1` carries a small top-left tick. A bare siglum with no `ed.` is a codex, as in `I M substituunt` on p. 531 n. 9. Confirmed on the tile by the gate (my own re-cut of the reader's 5× tile agrees), confidence moderate-to-good. **Fix:** La `*prae devotione* 1 substituit` → `*prae devotione* I substituit`; En `the first edition (printed 1, without *ed.*) substitutes` → `codex I substitutes`; amend chunk 6's digit-calibration Notes line. Docket 671.

**Records (no fix needed):**
- **p. 515 n. 6 `Psalm. 77, 54`** is printed so (a "5" with a speck above, then a clear 4, at 8×), and the chunk matches the plate; but the words quoted (*et sorte divisit eis terram …*) are Ps. 77, 55 in the Clementine Vulgate: a probable Quaracchi slip of the `Marc. 3, 14` kind. Log it the same way (English "(so printed)" and one Notes line); docket 676.
- **p. 507 n. 3 `Rom. 8, 26`:** the plate prints `llom.`; the builder read `Rom.` by content (a printed sigla settled by the quoted text) while `Ilaec` was kept as printed: a policy inconsistency, harmless. **Recommend leave** (stated in the chunk Notes).
- p. 507 n. 6 `putavimus eum`: a worn `e` that looks like `c`, `cum` is a real word, sense settles it (Isa. 53, 3). Leave.

## PASS 3 — structure and seams

- **Order and headings:** display block (`OPUSCULUM XXIII.` / `LEGENDA SANCTI FRANCISCI.`, anchor n. 1) · `PROLOGUS.` ¶¶ 1–5 (the capitula list of ¶ 5 as 15 + 1 separate paragraphs, see 673) · `EXPLICIT PROLOGUS.` · `INCIPIT VITA BEATI FRANCISCI.` · Cap. I ¶¶ 1–6 · II ¶¶ 1–8 · III ¶¶ 1–10 · IV ¶¶ 1–11 · V ¶¶ 1–12 · VI ¶¶ 1–11 · VII ¶¶ 1–13 · VIII ¶¶ 1–11 · IX ¶¶ 1–9 (restart at 1 per chapter, as printed). Latin and English skeletons are identical in all five chunks (checked by script).
- **Page markers 504–533:** present in BOTH languages for every leaf (each chunk carries each of its markers exactly twice). **M1** (mechanical): p. 525's marker sits after the number (`8. <!-- page 525 --> Nonnunquam`, Latin L68 and English L126 of `bon-leg-c6-7.md`); the plate opens p. 525 with `8. Nonnunquam`, so the marker belongs above the number on its own line (the p. 522 convention); end the p. 524 text at `concesso ».`.
- **Seams:** 507 (c1/c2 on a shared leaf, Cap. II heading at ≈ 0.65; nn. 1–7 chunk 1, n. 8 chunk 2; chunk 1 ends at `nondum habitu vel convictu sequestratus a mundo.`): agrees. 513 (clean leaf boundary; no runover from p. 512): agrees. 519 (shared, Cap. VI at ≈ 0.57; nn. 1–8 chunk 3, nn. 9–11 chunk 4, n. 9 on the title): agrees. 526 (shared, Cap. VIII at ≈ 0.30; nn. 1–4 chunk 4, nn. 5–10 chunk 5): agrees; the p. 526 n. 6 gutter tail is chunk 5's, present. 533 (nn. 1–3 chunk 5, 4–9 chunk 6; chunk 5 ends the leaf in Cap. IX): agrees.

## PASS 4 — worn type across the ten sessions (**D1**)

**Method.** The same criterion as every builder states (501/607/628): kept as printed iff the glyph is unmistakably another letter and the word then a non-word. Screen: Tesseract (`lat`) on each leaf; every OCR word that is a non-word in the whole of vol8 and differs from the chunk's (sound) Latin by a u/n swap was counted; 5× tile sheets cut at about 60 of the sites on pp. 529–533 and a sample on the other leaves; and the three forks' 2.2× reads of Cap. V, Cap. VII, pp. 526–528 with 4–12× tiles.

**Finding.** The sessions applied the criterion at three different thresholds. Kept-forms density against the OCR band (OCR non-word hits where the chunk reads sound, per leaf; kept = non-word u/n forms in the chunk Latin, by script, so approximate):

| session (chunk / pages) | kept per leaf | OCR sound-read hits per leaf |
|---|---|---|
| 1 `prol-c1` 504–507 | 0–1 | 2 · 8 · 7 · 11 |
| 2/3 `c2-3` 508–512 | 0 (3 in Notes) | 1 · 7 · 6 · 11 · 2 |
| 4 Cap. IV 513–516 | 0–6 (3 · 0 · 6) | 9 · 9 · 9 · 4 |
| 5 Cap. V 516–519 | 0–7 (0 · 7 · 0 · 1) | 4 · 6 · 2 · 3 |
| 6 Cap. VI 519–522 | 0–4 | 2 · 5 · 5 |
| 7 Cap. VII 523–526 | 0–5 | 5 · 1 · 1 · 2 |
| 8/9 `c8-9` 526–533 | **0** (two `Ilaec` only) | 2 · 3 · 4 · **11** · 3 · **9** · 3 · **13** |

Sessions 4–7 keep about 4 forms a leaf on leaves with 4–9 OCR hits; sessions 1–3 keep about one on leaves with 7–11; **session 8/9 keeps none on leaves with 9–13** and states "no unmistakable non-word in the body of pp. 526–533" at a "tapering stem, tops not joined" test. The 5× tiles contradict it on pp. 529–533: forms such as `excitabatnr`, `qnorum` (p. 530), `qnem`, `nantis`, `germannm`, `nnllo` (p. 531), `igitnr`, `inqnit`, `perfectnm` (p. 532), `nnllatenus`, `spiritnm`, `circnitu`, `mansionnm`, `sensnm`, `ipsnm`, `virtnte`, `sustinnit`, `impetebatnr` (p. 533), `tno`, `snae`, `landa`, `pnlsabat`, `consnmebat`, `sentiendnm` (p. 529) print the arched, top-joined glyph with free feet and a non-word result, **as clearly as the forms sessions 4–7 kept** (`hnmiliter`, `signnm`, `cnm`, `nxor`). The same holds, less starkly, for pp. 505–507 and 509–511 (sessions 1–3) in the table.

**By stretch (the three forks, 2.2× full read; the text itself agrees, only worn type differs):**
- **Cap. V, `bon-leg-c4-5.md`, Latin, MISSED (plate prints the non-word; English unchanged; each to be printed "(so printed)"):** p. 516 ¶ 1 `Cum igitur cerneret` → `Cnm`; p. 517 ¶ 3 `ut et domesticum` → `nt`; p. 517 ¶ 4 `quatuor istae` → `quatnor` (second u arched), `sollicitudo` → `sollicitndo`; p. 517 ¶ 5 `sollicitius` → `sollicitins`; p. 518 ¶ 8 `fluentis` → `flnentis`; p. 519 ¶ 10 `protinus` → `protinns`, `poculum` → `pocnlum` (a notch less sure); p. 519 ¶ 11 `Cum enim` → `Cnm`, `adimplendum` → `adimplendnm`; p. 519 ¶ 12 `multis` → `mnltis`. OVER-KEPT: none. BORDERLINE (same look as the kept forms, no pixel line; the builder's own "residual band", p. 517 first): `iuxta`, `fortius`, `studio`, `aliquid`, `quod`, `Quam`, `matutinalem`, `ut deinceps`, `omnes` (printed `oumes`, an m broken into u+n), p. 518 `austeram`, `subiunxit`. Marginalia pp. 517–519 (`Notandom.`, `sensunm.`, `Notandnm.`, `Foga otii.`, `sileutio`, `illumioalio`) match the Notes letter for letter.
- **Cap. VII, `bon-leg-c6-7.md`, Latin, MISSED:** p. 523 ¶ 1 `matremque` → `matremqne`, `universa` → `nniversa`; p. 523 ¶ 3 `sanctus` → `sanctns` (in `vir sanctus audisset`); p. 523 `fundamentum, cui` → `cni`; p. 525 ¶ 10 `Sicque` → `Sicqne`; p. 525 ¶ 11 `Huius` → `Iluius` (the H lost its crossbar: the `Ilaec`/`Ilis` species); p. 525 ¶ 8 `nempe` → `neinpe` (the m as `in`; the `curain` species, borderline-to-missed). **OVER-KEPT (borderline):** p. 525 ¶ 8 italic `Quamdin` (and n. 1): the final glyph matches the italic `u` of `uni` on the same line, probably `Quamdiu`: restore `Quamdiu`. The other kept forms are confirmed non-words (`cnpidus`, `nllus`, `mnsca`, `nt electi`, `nbi`, `apparnit`, `curain` at 4×; the rest at 2.2× only). `refociller` is plainly printed `er` (a printed non-word; the builder's reading stands); `dura eum increpatione`: the plate prints `dura` (the chunk is right). Marginalia of p. 523 right agree with the Notes.
- **pp. 526–528, `bon-leg-c8-9.md`, Latin, MISSED:** p. 527 ¶ 2 `homuncio` → `bomuncio` (the h printed with a closed bowl: the cleanest; the `bortum` class); borderline-to-missed, arched with free feet (`n`, not a cupped u; 4–12× tiles): p. 527 `antem` (¶ 3), `pntaret`, `fnisset`, `affectnm`, `agnicnli`, `dictn`, `Plnries`, `egenns`, `occnrrenti-`; p. 526 `nt` (¶ 1), `elingnem`; p. 528 `nt` (¶ 7), `cnm` (¶ 8). Sound (cupped): `cunctis`, `penuriae`, `unus`, `laudem`, `multitudinem`, `Senensem`; `euntes` undecidable. p. 527 right marginale `Pietas erga / omnes crea- / turas.` prints a boxy `u`/`n` shape (12×) where the first letter of `omnes` stands: `umnes` or `oumes`, so printed (as the builders flagged). Left clipped margins of pp. 523/525/527/528 were not re-tiled.

**Recommendation.** The gate cannot make the band objective (as at XXI, XXII). The proportionate, uniform fix: **(a)** restore the **named clear sites** above in the three stretches (about 34 Latin edits in `c4-5`, `c6-7`, `c8-9`, each "(so printed)", English unchanged), restore the **~20 clearest sites of pp. 529–533** from the tile sheets the apply cuts (the forms listed in the Finding paragraph are the candidates; a ~0.1M tile pass), add one 607 sentence to each chunk's Notes stating the session's threshold and the residual band, and one line in the volume Notes that the sessions' kept-form densities differ and the band is recorded, not repaired. Cost ≈ 0.15M Sonnet, no API. Options in 670.

## PASS 5 — register (665 and its rows)

`check-leg-register.py` exit 0, `--titles` exit 0. *conversatio* "manner of life" / *conversio* "conversion"; *pietas* by object (compassion toward a creature, piety toward God; the lone off-table "devotion" at c6-7 ¶ 21 is *virtutis et devotionis* for *devotio*, not *pietas*; `vacua pietate` "empty piety", `largiflua pietate` rendered "charity/devotion" by sense, **see 677**); *comes* `liberalem comitem` "generous count" (Apulian lord, p. 506; `comitatus` "company"; `comitatu Spoletano` etc. as districts); *Religio* "the Religion" capitalised for the Order in all 14 sites (`Religiosus`/`religiosa` "religious" lower case): consistent; *signaculum* "seal"; *Frater* "friar"/"Brother" as ruled; *virtus* by sense. The *Terra Laboris* sites are in chunks 6–8 (session 2); the usual English/Italian name is **Terra di Lavoro** (the Campanian province of the Kingdom of Naples; "Land of Labour" is a calque nobody uses). Place names flagged in the Notes (*Sarthianum/Sathianum*, *Pophis* "Pofi", *Raho*, *Thamarit*, *Vico Albo*) are as built; not re-resolved.

**One register point for the docket (677):** in c6-7 the `pietas`/*pius* sites are `vacua pietate` "empty piety", `largiflua pietate` (see the English of p. 525 ¶ 10) and `pium eius obsequium` "his devoted service"; the last departs from the 665 *pius* "pious" rows by sense. Recommend leaving it (docket 677, record only).

## PASS 6 — corrigenda, authenticity, forward references

- **Corrigenda:** 509 col. I lin. 40: the plate prints `atiuls` (read at 4.5×; the OCR `aliuls` is wrong); the Latin keeps it, the English reads "more widely", `tr-corrigenda-p509` states printed and corrected (as `bon-det-p1-q1-6`): correct. 525 n. 6: the plate prints `Sa-`/`thianum` at 5×; Latin keeps `Sathianum`, `tr-corrigenda-p525` states both: correct. 526 n. 2: the plate prints `Cap. 9. n. 4.` (true 4 at 6×); Latin keeps `n. 4.`, English and `tr-corrigenda-p526` give n. 5; the target (Cap. IX ¶ 5, the sailors) is right: correct.
- **Authenticity (663):** chunk 1 Notes carry the Prologus's self-identification (Narbonne 1260, *a mortis faucibus erutus*, c. 3 n. 4, c. 13 n. 8), the Venetian doubt and Bonelli's reply, no `attribution`; chunk 2's Notes the Hieronymus addition (p. 512 n. 2) rendered in full both languages; `ed. 1`/`Vat.`/codex sigla treated in the chunks. **A separate A–M sigla table is not in the five chunks' Notes** (the sheet's 663 line asked for one): docket 672 (record as satisfied by the per-note sigla, or add one line to chunk 1 Notes).
- Forward references from XXII (c. 6, c. 7, c. 10): c. 6 = Cap. VI (humility), c. 7 = Cap. VII (poverty), c. 10 = Cap. X (study of Scripture): matches XXII n. 4's *bona* sense; no ledger edge; leave.

## PASS 7 — ruling 662 deviation (docket 673)

Chunk 1 printed Prologus ¶ 5's list of the fifteen capitula (plus *Postremo de miraculis*) as 16 separate indented line-paragraphs, as the plate prints them, against 662's "one paragraph". **Recommend ratify as printed** (the sheet's "one paragraph" was a prediction; fidelity is ruling 125's spirit; the register checker pairs La/En by paragraph and finds them aligned; no list markup). Amend the 662 wording to "as printed".

## PASS 8 — ledger three-step

`python3.11 tools/build-citations.py && build-authorities.py && build-index-json.py` → `index/authorities.tsv` +16 rows, all `bon-leg-*`: c2-3 (jerome p509-2, hilary p511-7), c4-5 (gregory-of-tours p515-8, bernard p518-6 ×4), c6-7 (bernard p519-10), c8-9 (glossa p531-2), prol-c1 (thomas-aquinas p505-2, augustine p507-3) = 10 in this part's chunks, plus 6 in chunks 6–11 (isidore p544-11, gregory ×2 p546-6/p548-5, thomas-aquinas p547-4, augustine p555-1). **Restored to HEAD**; commit with session 2's tail (item 675).

## DOCKET (provisional; items 670–677, each answerable in one word; ⭐ = recommendation)

**670. ⭐ D1: worn-type uniformity (Pass 4).** *Options:* (a) as the Recommendation in Pass 4: restore the named clear sites (Cap. V 11, Cap. VII 8 and `Quamdiu`, pp. 526–528 about 12, pp. 529–533 about 20 from tiles) "(so printed)", English unchanged, Notes sentences, then `validate-chunk`, apparatus, census, `build-content`, `tsc`, `polish-style-scan`, `check-leg-register`; ≈ 0.15M; (b) restore only the clearest per stretch (`Cnm`, `nt`, `bomuncio`, `Iluius`, the p. 530–533 list; ≈ 0.06M), record the rest; (c) restore band and all (≈ 0.4M, one uniform sweep of all ten sessions; not recommended: no pixel line exists); (d) record only (not recommended: `bomuncio`, `Iluius` and p. 533's list fail the builders' own test). ⭐ **(a).**

**671. ⭐ Mechanical and chunk-6 fixes (apply together with 670):** M1 p. 525 marker (`bon-leg-c6-7.md` L68/L126); **D3** p. 533 n. 9 `1` → `I`, English "codex I" (`bon-leg-c10-11.md` L141/L143, Notes line). *Options:* (a) apply; (b) rule otherwise. ⭐ **(a).**

**672. ⭐ Record as built:** structure, 289 footer entries agree (Pass 2), flagged digits confirmed, Corrigenda 509 / 525 n. 6 / 526 n. 2 correct, seams agree, authenticity Notes present, sigla A–M table not separate (record that the per-note sigla stand in for it, or add one line to chunk 1 Notes). ⭐ **(a) record, no extra table.**

**673. ⭐ Ruling 662 deviation:** ratify the 16 separate capitula paragraphs as printed; amend 662 to "as printed". ⭐ **(a).**

**674. ⭐ *Terra Laboris*:** render **"Terra di Lavoro"** (the historical province; "Campania" in a gloss), not "Land of Labor"; sites in chunks 6–8, so session 2 lists them and the apply changes them (≈ 6 sites plus the register row). *Options:* (a) "Terra di Lavoro"; (b) keep "Land of Labor". ⭐ **(a).**

**675. ⭐ Ledger:** commit `index/authorities.tsv` (+16 `bon-leg-*` rows) once, after 670–671 and 674 are applied and the three-step re-run. ⭐ **(a).**

**676. ⭐ Log the p. 515 n. 6 `Psalm. 77, 54` printed slip** (English "(so printed)" and one Notes line; the Latin stays). ⭐ **(a).**

**677. ⭐ p. 525 ¶ 11 `pium eius obsequium`** is "his devoted service" (by sense; the 665 *pius* rows say "pious"): record as a by-sense exception, no change. *Options:* (a) record; (b) "pious service". ⭐ **(a).**

---

## SESSION 2 START HERE

**Session 2 = pp. 535–564, chunks 6–11 (`bon-leg-c10-11`, `c12-13`, `c14-15`, `m1-3`, `m4-8`, `m9-10`).** It must: (1) run the same checks (structure, footers under the narrowed digit rule, never reversed so far; below-standard stretches **Cap. XIV–XV (pp. 545–549) and Miracula §§ VI–VIII (pp. 557–561) at ≥ 2× in full**, using half-column strips (`strips.py`-style: 480 px halves × 620 px strips at 2.2×); register; worn type on the Pass-4 table and the Pass-4 criterion); (2) apply **D3** (p. 533 n. 9, chunk 6) as an item of this docket; (3) record the **1276 letter** (663) as NOT in pp. 561–564 / p. 560 n. 1; the βροῦχος p. 563 n. 6; the place-name flags in chunk 11's Notes; (4) list every *Terra Laboris* site for 674; (5) append PART 2 here and renumber the docket (670 onward) as needed. **Session 2 items to append:** the `VOL8_WORKS` row (`legenda-maior`, 504–564, `complete: true`, `CLASSIS_II`; build-progress warns until it exists); plate cleanup (delete `p-504`…`p-564` after the apply, KEEP `p-565`; plates 504–534 were extracted and read; their sizes to be summed by session 2); close Opusc. XXIII; **next work Opusc. XXIV *Legenda minor* (model + go, no ⭐; scouting sheet first)**; **push (no ⭐): protected action; `git push origin master`**; the ledger commit (675).

## MECHANICAL FIXES MADE BY THIS PART

None to chunks, registry, ledger or plates (read-only). Proposed, not made: M1 (docket 671). Added: this file; the top block of `next-session-resume.md`.

## SCRIPTS AND LIMITS

- Existing tools used: the suite above, `check-leg-register.py`, `build-citations/authorities/index-json`, `rule-concordance.py`. Scratch only (session scratchpad, not in the repo): `crop.py`, `strips.py` (half-column strips at 2.2×), `pagetext.py` (per-page Latin/English/apparatus from the chunks), Tesseract `lat` TSV per leaf, a tile-sheet cutter.
- **Limits.** The u/n read cannot be made objective from the pixels; the OCR screen finds only candidates, and each leaf has well over a hundred u/n sites, so further arched forms beyond the named ones may remain (recorded as the band, 670). Footer English was checked for numbers, sigla, years and quoted Latin only, not for style. The Cap. V, Cap. VII and pp. 526–528 marginalia were re-read letter by letter only where listed; the clipped left margins of pp. 523, 525, 527, 528 and the p. 524/526 margins were not. Place-name identifications were not re-resolved. Pass 5's *pietas* row was computed by paragraph; a single-sentence mismatch cannot be excluded.
