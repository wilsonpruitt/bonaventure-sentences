# Vol VIII — Opusc. XVI *Expositio super Regulam Fratrum Minorum* WORK-CLOSE GATE (pp. 391–437; rulings 489–500) — DOCKET 501–516 AWAITS WILSON

**STATUS: RUN 2026-12-07 (Sonnet, read-only; rulings 489, 500).** Nothing was applied: no chunk, Notes, registry row, tool, ledger file, plate, `VOL8_WORKS` flag, push, deploy, stash, deletion or memory file. The three-step ledger WAS re-run and **it changes git**: `index/authorities.tsv` gains **+176 rows, all `bon-exreg-*`, none removed, no other work moved** (the per-chunk pair never writes `authorities.tsv`; ruling 282). To keep the gate read-only the file was restored with `git checkout -- index/authorities.tsv` after the diff was saved (scratch copy `/private/tmp/claude-501/s/868124263538/scratchpad/authorities-exreg.patch`); committing it is item 503. `citations.tsv`, the QA report, `works.tsv` and the runover ledger did not move. **Scope:** the ten chunks `vol8/bon-exreg-c1`, `c2-n1-12`, `c2-n13-26`, `c3`, `c4-n1-11`, `c4-n12-22`, `c5-6`, `c7-9`, `c10`, `c11-12` (pp. 391–437, 498 Quaracchi apparatus entries, zero `[?]` of ours; one printed `[?]`, see 509).

**How to answer.** "Approve all" takes every ⭐ (items 515 and 516, Opusc. XVII model + go and the push, carry no ⭐: each is Wilson's own OK, separately; there is no deploy item, ruling 488 holds deploys to the Vol VIII close; the site is NOT git-connected, so a push never deploys). Otherwise give the item number and the option letter. Vol VIII rulings run 1–500 (`vol8-pilot-setup.md`), so this docket is numbered **501–516**. The J-list runs to J-45; this gate proposes J-46 (item 509).

**Result in one paragraph.** Mechanically green and structurally exact: 498 entries (La = En in every chunk), page markers identical in both languages in all ten chunks, paragraph numerals identical in order, anchors La = En (63, 47, 59, 50, 49, 36, 77, 55, 37, 25), chunk order in `content.json` correct, titles as built. Plate spot-checks (14 sites, all ten chunks) agree on every digit, siglum, Greek and cross-reference read. **Defects: (D1) the worn-type rule is NOT one rule across the ten chunks and contradicts rulings 478/496 from c3 onward: c1 and c2 keep non-words visible at ≤ 2× (`qnibns`, `Ilonorius`), c3–c5-6 and c10 apply a stricter "arch AND independent OCR at 5–7×" test, and c7-9 / c11-12 read doubtful sites sound; at least a dozen decisive non-words at ≤ 2.2× were read sound on pp. 413, 425, 427, 435, including inside the Rule blocks of Capp. V–XII; (D2) six false cross-reference edges (Sbaralea's *Bullarium* pages and one Latin *ibidem* read as pages of this edition); (D3) the `[?]` printed at p. 419 n. 11 trips `check-live-flags.py`; (D4) one avoidable lemma drift (c1 n. 3 "this is" for the block's "is this") and twenty genuine Latin-variant exceptions that the Notes document unevenly; (D5) *Religio* is "religious order" in Capp. I–III and "Religion" in Cap. VIII and its echoes (c7-9, c10, c11-12), and the Rule blocks capitalise "Provincial Ministers" in Cap. II but not in VII–XII; (D6) the site's `divisions` map names only chapters 1–2 ("Caput I/II"), the rest fall back to "Chapter N" and the multi-chapter chunks sit under the first chapter's number; c10's `paragraphs` is `X.1-11` where c1–c4 use `1-11`; (D7) two misfiled authority rows; (D8) the p. 432 n. 7 corrigendum was recorded, not applied (ruling 496 says "applied"); (D9) `VOL8_WORKS` row absent.** The lemma = Rule-block check itself is clean: 237 segments pass; 21 exceptions, 1 drift, 20 keep.

## Verdicts

| # | Pass | Verdict |
|---|---|---|
| 1 | Build / structure / suite | PASS (suite green; `check-live-flags` reports the one printed `[?]`, D3) |
| 2 | Plate spot-checks (14 sites, all ten chunks) | PASS on digits / sigla / Greek / cross-refs; **DEFECT D1** on worn type |
| 3 | Worn-type handling across chunks (478 / 496) | **DEFECT D1**; one rule proposed (501) |
| 4 | Apparatus, census, ledger totals, seams | PASS |
| 5 | Chunk order, titles, site config | PASS on order and titles; **DEFECT D6** on divisions / `paragraphs` |
| 6 | Register: 430, 474, 482, 499 | **DEFECT D5** (*Religio*, capitals); rest PASS |
| 7 | Ruling 494: lemma = Rule-block word for word | PASS with 21 exceptions: 1 drift (D4), 20 keep |
| 8 | The Rule blocks themselves (twelve + two bulls) | PASS; harmonisation proposed in 505 |
| 9 | Ruling 494 one-translation-one-home; open corpus | PASS; one earlier-work conflict (508) |
| 10 | Ledger three-step (ruling 282) | **CHANGES GIT** (+176 authorities rows, 503); edges **D2**; authorities **D7** |
| 11 | p. 432 n. 7 corrigendum | **D8**; one treatment proposed (507) |
| 12 | Scouting counts the plates corrected | RECORDED (511) |
| 13 | `VOL8_WORKS` row | ABSENT; proposed (512) |
| 14 | Plates | pp. 391–437 deletable AFTER 501 is applied; keep p-438 (513) |

## PASS 1 — build and structure

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **89 chunks, 4,489 entries, all checks passed**; exreg per chunk: c1 **63**, c2-n1-12 **47**, c2-n13-26 **59**, c3 **50**, c4-n1-11 **49**, c4-n12-22 **36**, c5-6 **77**, c7-9 **55**, c10 **37**, c11-12 **25** = **498**; every chunk La = En |
| `check-vol5-census.py` | vol8 **89 on disk, 89 in ledger; 273 runovers (240 gutter, 33 page; 81 chunks positive / 8 negative); "Rosters agree"**. Opusc. XVI alone: **37 runovers (31 gutter, 6 page: p. 393 n. 10, 403 n. 13, 404 n. 10, 429 n. 14, 433 n. 10, 435 n. 10)** against the scouting PRED of about 25 (band 18–32) and 2–4 page-crossings |
| `validate-chunk.py` (ten chunks) | 10 × "1 checked, 0 failed" |
| `check-live-flags.py vol8` | **2 hits, both the printed `[?]` of p. 419 n. 11** (La + En), Quaracchi's own query; recorded in the c5-6 Notes (D3, item 509). No flag of ours |
| `polish-style-scan.py --volume 8` | CLEAN (89 files) |
| `node site/scripts/build-content.mjs` | 37 books, 2,549 questions, 2,549 translated |
| `cd site && npx tsc --noEmit` | exit 0 |
| `build-progress.mjs` | Tome VIII **432 / 676 pp.**; prints "WORK SLUG NOT IN THE VOL V/VI MAP: expositio-regulae" (item 512) |

**Own script (page markers, numerals, anchors).** For each chunk: Latin and English `<!-- page N -->` lists identical and equal to `printed_pages`; the sequence of `N.` paragraph numerals and of the `###` unit headings identical in La and En; body anchors La = En. All ten pass. Seams: c1 396 | c2a 397 clean leaf; shared pages 401, 406, 411, 416, 419, 425, 431, 435 each split by body anchor (each chunk's first and last page marker is the shared page; per-page apparatus counts add to the `KNOWN_TOTALS_VOL8` figures). The only page-crossing note across a seam is p. 435 n. 10 (c10 | c11-12), ledgered. `content.json` order for book 37: c1, c2-n1-12, c2-n13-26, c3, c4-n1-11, c4-n12-22, c5-6, c7-9, c10, c11-12 (correct, the chunk-order defect of the XIII gate does not recur). Built titles: `Cap. 1`, `Cap. 2, nn. 1–12`, `Cap. 2, nn. 13–26`, `Cap. 3`, `Cap. 4, nn. 1–11`, `Cap. 4, nn. 12–22`, `Capp. 5–6`, `Capp. 7–9`, `Cap. 10`, `Capp. 11–12`. Site apparatus counts: 499 (c10 shows 38 = 37 + the translator's note `tr-corrigenda-p432`, the XIII precedent).

## PASS 2 — plate spot-checks (300 dpi leaves, crops at 1–2.2×)

| plate | read | result |
|---|---|---|
| p. 392 footer (c1) | n. 5 `supra pag. 121, nota 7`; n. 8 `Enchirid. c. 2. n. 1`, Greek `θεοσέβειαν`; n. 10 `supra pag. 307, notam 5`; n. 12 the editors' convention note | agrees |
| p. 397 footer (c2-n1-12) | n. 2 Greek `τελεσιουργούς`, `τελουμένους`; `supra pag. 393, nota 3`; n. 3 `II. Sent. d. 9`, `IV. Sent. d. 18` | agrees (the scouting sheet's `τελεστουργοί` was a misread) |
| p. 404 footer (c2-n13-26) | nn. 5–8, 10: `pag. 306, nota 12`, Opusc. XV `n. 13`, `n. 14. seq.`, `pag. 403, nota 8`, Greek `συναίρεσιν … συναλοιφήν` | agrees |
| p. 409 footer (c3) | n. 2 `Ed. 1 cum textu originali omittit horarum`; n. 4 `tom. VI. pag. 400, nota 6`; n. 5 `tom. VII. pag. 87, notam 2` | agrees |
| p. 413 left column, line 15 (c4-n1-11) | italic *`deelaratio` virtutis*; `nudos et `**`discaleeatos?`** | chunk reads sound `declaratio`, `discalceatos` (**D1**); the corrigenda guillemet is applied |
| p. 419 footer (c4-n12-22 nn. 1–6; c5-6 nn. 7–12) | n. 2 `Cap. 8, ubi dicitur`; n. 4 `Libr. I. c. 1, 11`, `Comment. in Luc. 14, 33. n. 66`; n. 11 `Hieronymus ad Eustochium [?]` printed with square brackets | agrees; the `[?]` is printed (D3) |
| p. 425 left column + footer (c5-6) | body: italic *`feeit`*, *`perdueit`*, `Idcirco` (I for l); n. 8 `Cfr. supra pag. 255, nota 1` | chunk reads `fecit`, `perducit` sound (**D1**); n. 8 agrees (the scouting sheet's `nota 5` was the text layer's) |
| p. 427 right column (c7-9, Cap. IX Rule block) | `alicujus`, **`contradictnm`**, **`examinatns`**, **`officinm`**, **`concessnm`**, `Moneo`, **`nt`** in praedicatione, **`qnam`** | chunk reads all sound (**D1**); the block's Latin is therefore normalised here but kept as printed in Cap. II / IV |
| p. 432 footer (c10) | n. 7 `Regula ad servos Dei, n. 11` printed (digit 1 at 3×); n. 5 `supra pag. 431, nota 6` | agrees with the chunk; D8 |
| p. 435 left column (c11-12, Cap. XI Rule block) | **`cousortia`**, **`mnlierum`**, `scandalum` | chunk reads sound (**D1**) |
| p. 437 footer (c11-12) | nn. 1–10; n. 9 `Matth. 19, 28`; n. 10 `scriptus 1458 in Amberga`, `supra pag. 408, nota 5`, `supra pag. 391, nota 1` | agrees (`1458`, `19`, `Exivi` as built) |

Rendered to the scratch directory only (nothing added to `raw/vision/`). Weighting went to the chunks whose builders changed the rule (c4, c5-6, c7-9, c11-12): D1 was found there on the first three leaves read. The plate also confirms that chunk-level counts for p. 419 split correctly (nn. 1–6 to c4b, nn. 7–12 to c5-6).

## PASS 3 — the worn-type rule across the ten chunks (**D1**; rulings 478, 496)

**The rule ruled.** Ruling 496: "worn-type non-words kept as printed (ruling 478)". Ruling 478 (the Opusc. XV gate): a letter the plate prints as another letter so that the word is a non-word **at ≤ 2×** is transcribed as printed and listed in the Notes "(so printed)" with its intended reading, whatever the cause; a glyph that reads sound at ≤ 2× is read sound; no 6–9× hunt for pixel-marginal glyphs.

**What the chunks did (each Notes paragraph "Latin as printed"):**

| chunks | test applied | effect |
|---|---|---|
| c1, c2-n1-12 | 478 (≤ 2×, "kept as printed, the sound word the editor's") | `Ilonorius`, `qnibns`, `sna`, `cnm`, `nt`, `aplus`, `Nou`, `chlumyde` kept |
| c2-n13-26 | 478 plus marginalia as printed | `Solotio`, `Secnnda` kept |
| c3, c4-n1-11, c4-n12-22, c5-6, c10 | **"non-words kept only where the plate shows the arch AND an independent OCR agrees"** (5–14×) | a stricter test than 478 and a new one; sites that fail it are "read sound, listed" |
| c7-9, c11-12 | as above, and "**read sound when not decisive**" ("the zooms are not decisive for any single letter"); c7-9 lists about 60 sites read sound, c11-12 about 10 | decisive non-words normalised |

**Sites this gate confirmed on the plate at ≤ 2.2× that the chunks read sound:** p. 413 `deelaratio`, `discaleeatos` (c4a; also the corrigendum site); p. 425 `feeit`, `perdueit`, `prineipali` (c5-6, c7-9); p. 427 `contradictnm`, `examinatns`, `officinm`, `concessnm`, `qnam`, `nt` (c7-9, **inside the Cap. IX Rule block**); p. 435 `cousortia`, `mnlierum` (c11-12, **inside the Cap. XI Rule block**). **A dozen-plus on four leaves, a floor, not a count** (only the places the gate's crops crossed). The Rule blocks are therefore not one text: Capp. II and IV (and I) carry printed non-words (`qnibns`, `regnlam`, `persouam`), Capp. V–XII are normalised, and the Latin of a lemma that prints sound against a block that prints worn fails the Latin substring test for a reason that is not a variant (29 Latin-side flags in the lemma check, nearly all this).

**Why the stricter test does not hold.** (1) It is a new convention against 478/496 and against c1/c2 of the same work; (2) the OCR agreement it demands is not a property of the plate (tesseract normalises toward words, so "OCR agrees" is exactly where it is least independent); (3) the wear here is sort-selective: `nt in praedicatione, qnam faciunt` and `Moneo quoque` print on one line; (4) it hands the reader, and the Rule's home page, a Latin that no longer says what the plate says.

**Proposed treatment (item 501), the 478 rule uniform across the work:** (1) test: non-word at ≤ 2× is transcribed as printed and listed (so printed) with its sound reading; a glyph that reads sound at ≤ 2× stays sound; pixel-marginal sites stay "read sound, listed as undecidable" (the Opusc. XV precedent). (2) **One bounded Sonnet re-read of pp. 406–437 (c3 … c11-12; 32 leaves)**: Latin body and Rule blocks, every La note, marginalia, at ≤ 2×, against the chunks, starting from each chunk's own "read sound" list (they are the candidate sites); c1–c2 (pp. 391–406) already conform. Cost at the Opusc. XV rate (≈ 0.010–0.016M a leaf, five leaves ≈ 0.05–0.08M, no API): **≈ 0.35–0.5M**; needs the plates, so item 513 waits. (3) The Notes' stricter-test sentences replaced by the 478 sentence and the "(so printed)" lists; the c7-9 "read sound" list becomes the check list. (4) English unchanged; **but** where a Rule-block Latin non-word is restored, no English changes, and the lemma Latin follows the block only if the lemma prints it. Alternative (b): a declared "decisive-only" convention (not recommended: it is the XV gate's rejected alternative and it normalises ≈ 100 sites); (c) keep as built.

## PASS 4 — apparatus, census, ledger totals

Per-page counts, all `KNOWN_TOTALS_VOL8`-exact: p. 391 8 · 392 12 · 393 10 · 394 10 · 395 11 · 396 12 | 397 6 · 398 13 · 399 11 · 400 9 · 401 9 | 402 13 · 403 13 · 404 10 · 405 10 · 406 10 | 407 10 · 408 9 · 409 10 · 410 10 · 411 11 | 412 9 · 413 12 · 414 14 · 415 11 · 416 11 | 417 13 · 418 11 · 419 12 | 420 9 · 421 8 · 422 14 · 423 14 · 424 24… (as built, checker "all ok" for pp. 391–437; the per-page table is the checker's, not repeated by hand). **Greek** kept as printed (θεοσέβειαν, τελεσιουργούς, τελουμένους, συναίρεσιν, συναλοιφήν). **Gutters** and runovers as in Pass 1 (37). **Corrigenda** pp. 413, 416 applied in c4-n1-11 (closing guillemets), p. 432 see D8.

## PASS 5 — ruling 494: every lemma / *Sequitur* English a substring of its chapter's Rule-block English

**Method (scratch scripts, not committed).** For each chunk, each chapter's English block (blockquote under `### Chapter N.`; Cap. II and IV blocks are in the first chunk of the chapter and apply to the second; the bull paragraphs of c1 and c11-12 serve the *Expositio* of the Confirmatio; Conclusio checked against every block and both bulls). All italic segments of two or more words in the English exposition were taken, normalised (page markers, `*`, footnote anchors, case, spacing and the dash forms removed), split at `…`, `etc.` and sentence ends (the lemma is often followed by an italic gloss word), and tested as substrings. A segment that fails and shares a run of four or more words (≥ 50 %) with the block is an exception; failures with no such overlap are Scripture, Fathers or emphasis and are out of scope (305 in English). The Latin side was run the same way and used to classify each exception.

**Result.** **237 English segments are substrings of their block; 21 exceptions.** Classes: V = genuine Latin variant (the Latin lemma is not in the Latin block either); E = Latin elision or order the English cannot reproduce; G = gloss word inside the italic span (the Latin has the same); P = punctuation mirrored from the Latin; **D = avoidable drift**.

| # | chunk, ¶ | English lemma | block English | Latin | class / judgment |
|---|---|---|---|---|---|
| 1 | c1 n. 1 | *namely of our Lord Jesus.* | `… namely to observe the holy Gospel of our Lord Jesus Christ …` | lemma elides at *Iesu* | E, keep (Notes name it) |
| 2 | c1 n. 2 (cue) | *This is the Rule, namely to observe the holy Gospel* | `The Rule and life … is this, namely …` | *Ilaec Regula est, sanctum scilicet Evangelium observare* (the expositor's own recast) | V, keep; add to Notes |
| 3 | c1 n. 3 | *this is, namely to observe the holy Gospel of our Lord Jesus Christ* | `… is this, namely to observe …` | *haec est, scilicet … Evangelium observare*, a substring of the Latin block | **D, avoidable: "is this"** (fix, 504) |
| 4 | c1 n. 10 | *to observe the holy Gospel, living in obedience* | `… the holy Gospel of our Lord Jesus Christ, living …` | Latin lemma skips *Domini nostri Iesu Christi*, which precedes *sanctum Evangelium* in the Latin | E (Latin order puts the skipped words before; English after), keep; Notes |
| 5 | c2a n. 4 | *… concerning the Catholic faith and concerning* | `… and the ecclesiastical Sacraments` | lemma stops at *et de* | E, keep |
| 6 | c2a n. 6 | *… Gospel, that they go …* | `… Gospel; that they go …` | Latin lemma `Evangelii, quod`, block `Evangelii; quod` | P, keep (mirrors the Latin) |
| 7 | c3 n. 5 | *for each of these hours* | `for each of these seven` | *pro qualibet istarum horarum* (block omits *horarum*) | V, documented (fn 2: *Ed. 1 omittit horarum*) |
| 8 | c3 n. 8 | *let them not be bound at another time* | `at other times let them not be bound …` | *non teneantur alio tempore* vs *aliis … temporibus* | V, documented |
| 9 | c3 n. 15 | *let it be lawful to eat of all* | `of all foods … let it be lawful to eat` | *liceat de omnibus manducare* | V, documented |
| 10 | c5-6 V n. 1 | *those to whom the Lord has given the grace of working* | `Those Friars to whom …` | lemma drops *fratres* (`illi quibus`) | E, keep |
| 11 | c5-6 VI | *but as pilgrims and strangers in this world* | `and as pilgrims …` | *sed tanquam* vs *et tanquam* | V, keep |
| 12 | c7-9 VIII n. 1 | *All the Friars, one of the Friars of this Religion* | `Let all the Friars be bound always to have one of …` | lemma elides *teneantur semper habere* | E, keep (and see D5 for "Religion") |
| 13 | c7-9 IX n. 11 | *Let them be examined,* / *and chaste their words* | `let their words be examined and chaste` | *sint examinata* / *et casta eorum eloquia* | E (Latin split), keep; Notes (2 segments) |
| 14 | c7-9 IX n. 12 | *to the utility and edification of the people: utility* | `… of the people, announcing …` | *populi: utilitatem* (same gloss) | G, keep |
| 15 | c10 n. 2 | *… of the other Friars: ministers* | `… other Friars, let them visit` | same | G, keep |
| 16 | c10 n. 3 | *and are not contrary to his own soul* | `… to the soul and to our Rule` | *animae suae* vs *animae et regulae nostrae* | V, keep; **not in the c10 Notes** |
| 17 | c10 n. 5 | *… servants of all the Friars, servants* | `… servants of all the Friars. But I admonish` | same | G, keep |
| 18 | c10 n. 9 | *to pray always to God* | `to pray always to him` | *ad Deum* vs block *ad eum* | V, documented (apparatus p434-3) |
| 19 | c11-12 XII n. 2 | *… from their own provincial Ministers* | `from the provincial Ministers` | *a suis ministris* vs *a ministris* | V, keep |
| 20 | c11-12 XII n. 3 | *of this fraternity, that, always subject …* | `of this fraternity; that …` | `fraternitatis, ut` vs `;` | P, keep |
| 21 | c11-12 XII | *On those going among the Saracens …* | the chapter title line | Latin rubric | not an exception (title line, passes against the title) |

(Two further false positives were dropped: c5-6 VI n. 24 *to suffer reproach for the name of Jesus* is Acts, and the Conclusio quotes pass against Cap. VIII.) **So: 21 listed, 1 drift (row 3), 19 genuine Latin variants/elisions/glosses/punctuation to keep, 1 non-exception (row 21).** The chunk Notes document 15 of the 19 by a loose key search; **not documented: c1 n. 2, c2a n. 4, c10 n. 3 and the G rows**; c10's Notes say "four exceptions" (genitives, *iustitiae*, *semper orare*, *ad Deum*) and miss its own n. 3. Item 504 fixes row 3 and adds one Notes list per chunk.

**Concordance with earlier works.** The Cap. I block is word for word the Apologia c. 3 ¶ 6 rendering ("The Rule and life of the Friars Minor is this, namely to observe the holy Gospel of our Lord Jesus Christ, living in obedience, without property and in chastity"): no conflict. **One conflict:** Opusc. XV (`bon-sand` p. 389 n. 5) renders *possint portare calceamenta* "may **carry** shoes", the Cap. II block "may **wear** shoes" (Cap. II n. 21 then argues from *portare* as the act of carrying); a no-retrofit conflict, item 508.

## PASS 6 — register: rulings 430, 474, 482, 499

**Footwear (474 / 482), every site in the work (English):** *calceamenta* **shoes** (Cap. II block, n. 16 ff.: 36 + 3 in the apparatus), *sandalia* **sandals** (8 + 1), *discalceatus* **unshod** (1 + 3; p. 413 *nudos et discalceatos* "naked and unshod"), *calceatus* **shod** (4 + 2), *nuditas pedum* **barefoot / bare feet** (7). Zero mixing, zero "boots" (the work has *caligae* kept as the exposition turns on the word, n. 17, as built). Conforms.

**Counted rows (English body / apparatus):** custodians 8/0 (c4, c7-9, c11-12; **"Custodian(s)"** capital, *custody* lower, *Guardian* 2/4), **Chapter of Pentecost** 6/0 (c7-9) where the scouting row proposed "the Pentecost Chapter" (the built form is the literal *Capitulum Pentecostes*; ratify, 510), *Expositio quatuor Magistrorum* "the Exposition of the Four Masters" 0/21 (all ten chunks, always the same), *monasterium monacharum* "convent of nuns" 3/0 (c11-12) and *monasterium* "monastery" (Cap. II block), hood / cape / breeches / tunic / cord (c2a only, as the Rule's clothing list), *annus probationis* "year of probation", *proprietas* / *dominium* "ownership" / "dominion", *pecunia* "money" and *denarii* (Capp. IV–V, as 365–367), *otium* "idleness" at the vice sites (Cap. V) and "leisure" at XIII's site (as 406), **idleness 7/1**. All conform to 430 / 474 / 482 / 499 except the next.

**D5 — *Religio*.** The Cap. II block and every Cap. II lemma render *de ista Religione* "this religious order" (c2a's Notes: "*Religio* → religious order"); ruling 430 says by sense. **c7-9 renders *istius religionis* in the Cap. VIII block "this Religion" (capital) and its register row says "*Religio* → Religion"**; the capital then travels: c7-9 (block, lemma n. 1, n. 2, "nothing carnal or temporal accrues to the Religion", 6 sites), c10 (one apparatus quotation, "vicious poor coming from the world to Religion"), c11-12 (one echo of the Cap. VIII block). c4-n1-11 and c5-6 use lower-case *religion* for *simulata religio* "feigned religion" (sense, not the Order; keep). **Capitalisation of the office:** Cap. II block, c1 and c2a read "**Provincial** Ministers" (c1 once, c2a three times); the Rule blocks of Capp. VII, VIII, XII and c7-9 / c10 / c11-12 read "**provincial** Ministers" (10 + 1 + 2); and "Minister General" appears in c1, c4b and c11-12 (3 sites) beside "general Minister" in the Capp. VIII–IX blocks (14). Item 505.

**Rule-block style across the twelve chapters and the two bulls (read in full).** Consistent: first-person Rule voice kept; *Fratres* "Friars" / *fratres* "brothers" / *Frater* before a name "Brother"; *firmiter praecipio* "I firmly command" (IV, X, XI); *moneo et exhortor* "I admonish and exhort" (II, III, IX, X); "denarii or money"; "the Lord Jesus Christ"; Gospel quotations italic only where the Latin block italicises (II, X). Divergences to harmonise (505): the three above; "Catholic faith" / "ecclesiastical Sacraments" (capitals, Cap. II) against lower-case "holy Roman Church" / "holy Gospel" elsewhere is **the printed capitalisation of the Latin block (*catholica*, *Sacramentis*)**, so leave; the bulls match the Cap. I block in "Brother Francis" / "Friars Minor" and need no change.

## PASS 7 — one translation, one home; open corpus

Grep of `~/open-corpus` and `~/patrologia` for *Expositio super Regulam* / the English title: no other host (`~/franciscan-option*` is not on this machine; Wilson to say whether the Franciscan Option book or site carries a Rule translation). The only address will be `bonaventure.wrootpress.com/expositio-regulae/…`; this work is the Rule's home (ruling 494), and the twelve blocks are its only full text in the corpus. `robots.txt` is the generic all-crawlers file with the licence statement; the chunk records carry `license_source` Public Domain Mark 1.0 and CC BY-NC 4.0 for translation and apparatus; no `attribution` label (497), so the export record carries `author: "St. Bonaventure"` and no `author_note`. Nothing to change. For Opusc. XVII and later works that quote the Rule: link to the chunk, never re-translate a chapter (item 515).

## PASS 8 — ledger three-step (ruling 282), re-run

`build-citations.py` (python3.11) → `build-authorities.py` → `build-index-json.py`: "printed slips (r.57 C2): 58 annotated, 0 stale"; 2,025 chunks cited, 12,110 backlinks. **`git status`: `M index/authorities.tsv` only** (+176, per chunk 23 / 17 / 23 / 19 / 18 / 13 / 25 / 13 / 18 / 7 for c1, c2a, c2b, c3, c4a, c4b, c5-6, c7-9, c10, c11-12; 0 removed). `index/citations.tsv` did not move (476 exreg rows already committed). Restored; the patch is in scratch.

**D2 — six false cross-reference edges** (all in the J-44 class, outside-work page numbers read as pages of this edition, plus one Latin adverb), none yet in `CROSSREF_SLIPS`:

| note | printed | wrongly bound to |
|---|---|---|
| c2-n1-12 p. 401 n. 1 | `Sbaralea, Bullar. Franciscan. tom. I. n. 203. pag. 198` | `bon-sent-I-d10-a1-q2` + `q3` (page-multi) |
| c2-n1-12 p. 401 n. 3 | `… n. 5. pag. 6` | `bon-sent-I-proem-q1` + `proem` |
| c2-n1-12 p. 401 n. 3 | `loc. cit. n. 203. pag. 198` | `bon-sent-I-d10-a1-q2` + `q3` |
| c2-n1-12 p. 401 n. 3 | `n. 48. pag. 312` | `bon-sent-I-d17-p2-a1-q2` |
| c11-12 p. 435 n. 9 | `Sbaralea, Bullar. Franciscan. tom. I. n. 114. pag. 400` (*Ordinem vestrum*) | `bon-sent-I-d22-dubia` |
| c4-n12-22 p. 417 n. 3 | `ibid` inside the Vat. variant (*et subinde D omittit ibidem*) | `bon-apol-c7-a` |

The 11 slips already retired (`p402-1` ×3, `p402-9`, `p406-1`, `p408-4`, `p413-12`, `p418-3`, `p421-4`, `p421-7`, `p422-6`, `p428-10`, `p429-14` ×3 and the unresolved `ibid` / `loc. cit.` rows) are right. The one `page-multi` that is **correct** is c4a p. 413 n. 12 `supra pag. 406` (p. 406 is shared by c2b and c3). 111 `chunk` edges, 4 `lucam`, 2 `logical`; targets by weight: `bon-apol-c7-b` 20, `c7-a` 18, `c10` 10, `bon-sand` 8, `c12-a` 6, `bon-trib` 4; the self-references (`bon-exreg-c1` ×5, `c4-n1-11` ×4, `c3` ×3) bind right.

**D7 — two misfiled authority rows** (J-45 class): `bon-exreg-c1 p391-4 gregory-the-great/registrum` (the note is *Epist. II. Cor. 10, 13*; the body-join took *Gregorio* from the sentence) and `bon-exreg-c5-6 p421-4 augustine/de-moribus-ecclesiae` (the note is the pseudo-Seneca *de Moribus*, i.e. Martin of Braga's *Formula vitae honestae*, Basel 1529). The other 174 read correctly (Jerome epistles, Augustine *Enarr.*, *de Consensu*, Isidore, Dionysius, the Glosses, Gregory *Moralia* and *Homil.*, Justinian *Digesta*, Gregory IX *Decretales*, Bernard, Ambrose). Remedy is a J-item; nothing built.

## PASS 9 — the p. 432 n. 7 corrigendum (**D8**)

**Facts.** p. 758 (t. VIII): `432 nota 7. lectio plurium codd., qua Augustinus pro Gregorius substituitur praeferenda est; sententia enim allegata invenitur in Regula ad servos Dei, n. 10.` The plate prints `n. 11` (read at 3×, this gate and the builder). The body at the anchor reads *sicut dicit Gregorius* / "as Gregory says". `bon-exreg-c10` kept `n. 11` in La and En and recorded the row in `[^tr-corrigenda-p432]`, although ruling 496 says "applied".

**The three precedents.** **Ruling 420 (Opusc. XIII p. 338 n. 12):** `pro 3, 11 lege 3, 1`: the corrected digit **applied** in the Latin, the printed reading recorded in `tr-corrigenda-p338`. **Opusc. XVI pp. 413 / 416 (c4-n1-11):** the two `pro … lege … »` rows **applied** in the Latin and English (closing guillemets), recorded in the Notes (no `tr-` note). **p. 432 (c10):** recorded, not applied.

**Proposal (item 507), one treatment, the 420 form:** a corrigendum row that replaces a token (`pro X lege Y`) or adds a mark is applied in the La and En text and the printed reading is recorded in a `tr-corrigenda-p…` note; a row that states a text-critical preference stays as printed in the body and is recorded. So at p. 432 n. 7: **apply `n. 11` → `n. 10` in the Latin and English of the note** (the editors' own correction of their own citation, the 338 n. 12 class) and rewrite `tr-corrigenda-p432` to the 420 shape ("Printed: n. 11; the Corrigenda read n. 10; the Latin and English carry the corrected n. 10"), **and keep the body *Gregorius* / "Gregory"** (the printed apparatus already gives A B D F G and ed. 1 *Augustinus*; the Corrigenda's "praeferenda est" is a preference, which the note now states; changing the body would be a text-critical edit beyond the erratum list). The p. 413 / 416 rows stay as applied; add to the c4-n1-11 Notes the one sentence that the printed readings are `?` and `auferret.` (already there). *Options:* (a) as above; (b) apply the digit and also read *Augustinus* / "Augustine" in the body (changes the printed text); (c) leave as built. ⭐ **(a).**

## PASS 10 — the scouting sheet's counts that the plates corrected (record, item 511)

| item | scouting sheet | plate / built |
|---|---|---|
| c3 Cap. III paragraphs | nn. 1–14 | **nn. 1–15** |
| c3 notes | 47 | **50** (pp. 407–411 = 10 · 9 · 10 · 10 · 11) |
| c7-9 Cap. VIII paragraphs | nn. 1–4 | **nn. 1–5** (the text layer duplicates "3." for what the plate prints 4 and 5) |
| c7-9 notes | 50 | **55** |
| c1 / c2a / c2b notes | 52 / 42 / 50 | **63 / 47 / 59** |
| c4a / c4b notes | 40 / 36 | **49 / 36** |
| c5-6 notes | 54 | **77** |
| c10 / c11-12 notes | 42 / 38 | **37 / 25** |
| whole work, notes | ≈ 430 (band 380–480; table sum 451) | **498** |
| runovers | ≈ 25 (18–32), page-crossing 2–4 | **37 (31 gutter, 6 page)** |
| p. 425 n. 8 | `supra pag. 255, nota 5` (text layer) | **`nota 1`** (plate) |
| p. 397 n. 2 Greek | `τελεστουργοί` | **`τελεσιουργούς`** (plate) |
| Cap. VIII heading | `(CAPUT VIII.)` | confirmed (`### Caput VIII.`) |
| pre-gate marker (c3 p. 407 "14 vs 15") | n/a | the build counted on the plate, as the sheet itself warned |

## PASS 11 — site config and registry (**D6**, **D9**)

**D6.** `site/scripts/build-content.mjs` `"expositio-regulae"`: `divisions: { 1: "Caput I", 2: "Caput II" }` only. In `content.json` book 37 the groups read `Caput I`, `Caput II`, then **`Chapter 3`, `Chapter 4`, `Chapter 5`, `Chapter 7`, `Chapter 10`, `Chapter 11`** (the default), so the label form is mixed, and the grouped chunks sit under the first chapter's number: "Chapter 5" holds Capp. 5–6, "Chapter 7" holds Capp. 7–9, "Chapter 11" holds Capp. 11–12 with the Conclusio and the Confirmatio. Proposed map (item 506): `1: "Chapter I"` … `4: "Chapter IV"`, `5: "Chapters V–VI"`, `7: "Chapters VII–IX"`, `10: "Chapter X"`, `11: "Chapters XI–XII, Conclusion, Confirmation"`. And c10's frontmatter `paragraphs: "X.1-11"` (the roman-prefix form is for the multi-chapter chunks) parses to no `paragraphs` array while c1–c4 (`1-10` … `12-22`) parse; set c10 to `"1-11"` for consistency with the single-chapter chunks (the multi-chapter forms `V.1-4, VI.1-26`, `VII.1-4, VIII.1-5, IX.1-13`, `XI.1-3, …` stay, ruling 489–500 hand-off).

**D9.** `VOL8_WORKS` ends at the `sandaliis-apostolorum` row (l. 228); no `expositio-regulae` row (the build prints the warning). Item 512.

## DOCKET: items 501–516 (each answerable in one word; ⭐ = recommendation)

### A. Defects (501–507)

**501. D1: one worn-type rule, 478/496 uniform (Pass 3).** Re-read pp. 406–437 (c3 … c11-12) at ≤ 2× for decisive non-words (Latin body, Rule blocks, La notes, marginalia), apply them as printed with the sound reading in the Notes "(so printed)", replace the stricter "arch AND OCR" sentences, keep pixel-marginal sites sound and listed. English unchanged. Then `validate-chunk` (×7), the apparatus and census checks, `build-content`, `tsc`, and the lemma script again. Cost ≈ 0.35–0.5M Sonnet, no API; needs the plates, so 513 waits. *Options:* (a) as above; (b) a "decisive-only" convention (normalise, record the class; not recommended); (c) keep as built. ⭐ **(a).**

**502. D2: retire six false edges.** Add six `CROSSREF_SLIPS` entries to `tools/build-citations.py` keyed `(chunk, section, raw_text)`: `("bon-exreg-c2-n1-12","apparatus:p401-1","pag. 198", …)`, `("…","apparatus:p401-3","pag. 6", …)`, `("…","apparatus:p401-3","pag. 198", …)`, `("…","apparatus:p401-3","pag. 312", …)` (reason: cites Sbaralea's *Bullarium Franciscanum* tom. I, an outside work; the scanner read the page as a page of this edition), `("bon-exreg-c11-12","apparatus:p435-9","pag. 400", …)` (same), `("bon-exreg-c4-n12-22","apparatus:p417-3","ibid", …)` (the word *ibidem* in the Vat. variant, not a back-reference; the c2b p402-9 class). Then the three-step ledger; slips 58 → 64, 0 stale; commit `citations.tsv`, the QA report and (503) `authorities.tsv`. *Options:* (a) add; (b) leave. ⭐ **(a).**

**503. Commit `index/authorities.tsv` (+176 `bon-exreg-*` rows).** The per-chunk pair never writes it (ruling 282). After 502's re-run, commit it with `citations.tsv` and the QA report. *Options:* (a) commit; (b) leave out. ⭐ **(a).**

**504. D4: lemma drift and the Notes exception lists.** (1) c1 n. 3: English *this is, namely to observe …* → *is this, namely to observe the holy Gospel of our Lord Jesus Christ* (one segment, La unchanged; the sentence reads "Their Rule, therefore, *is this, namely …*"). (2) Each chunk's Notes gains a single "ruling 494 exceptions" sentence listing its rows from the table (c1 nn. 2, 10; c2a nn. 4, 6; c3 as it is; c5-6; c7-9 nn. 1, 11, 12; c10 nn. 3, 5, 9; c11-12 nn. 2, 3), c10's "four exceptions" corrected to include n. 3. No English other than row 3 changes. Then `validate-chunk`, `build-content`. *Options:* (a) as above; (b) fix row 3 only; (c) leave. ⭐ **(a).**

**505. D5: register harmonisation (Rule blocks and echoes).** (1) *Religio*: Cap. VIII block "this Religion" → "this religious order" (block, n. 1 and n. 2 lemmas, the c7-9 sentence "accrues to the Religion" → "the Order", c10 apparatus "to Religion" → "to the religious life", c11-12 echo of the Cap. VIII block); c7-9's register row corrected to c2a's. (2) "Provincial Ministers" → "provincial Ministers" in the Cap. II block, its lemmas and c1 (4 sites), the Rule blocks following the Capp. VII–XII form. (3) "Minister General" → "general Minister" (c1, c4b, c11-12, 3 sites), the Rule form. (4) No change to the bulls or to the Cap. II "Catholic / Sacraments" capitals (they follow the printed Latin). Then the lemma script again: the substring check must stay at 237 + 1. *Options:* (a) as above; (b) (1) only; (c) leave. ⭐ **(a).**

**506. D6: site config.** `divisions` map completed as in Pass 11; c10 `paragraphs: "1-11"`. A full build checked in `site/out/` before the Vol VIII close. *Options:* (a) as above; (b) leave. ⭐ **(a).**

**507. The p. 432 n. 7 corrigendum (Pass 9).** (a) Apply `n. 10` in the La and En of the note, rewrite `tr-corrigenda-p432` to the ruling 420 shape, keep *Gregorius* in the body; (b) also read *Augustinus* in the body; (c) leave as built. ⭐ **(a).**

### B. Ratifications and records (508–511)

**508. The *portare* conflict with Opusc. XV (Pass 5).** `bon-sand` p. 389 n. 5 "may **carry** shoes" against the Cap. II block "may **wear** shoes". (a) Leave Opusc. XV (no retrofit, the work is closed; the conflict is recorded here); (b) one-word change in `bon-sand`; (c) change the Cap. II block to "carry". ⭐ **(a).**

**509. J-46 recorded, nothing built.** Two test cases for the authority resolver (`bon-exreg-c1 p391-4`, `bon-exreg-c5-6 p421-4`) beside J-45 in `vol8-apologia-pauperum-gate.md`; and the printed `[?]` of p. 419 n. 11 (`Hieronymus ad Eustochium [?]`, Quaracchi's own query) ratified as printed and as recorded in the c5-6 Notes, with a line that `check-live-flags.py` will report it (the precedent `(?)` of `bon-eccl-c3` was round; here it is square). *Options:* (a) record, build nothing; (b) build an allowlist now. ⭐ **(a).**

**510. Register rows of 499 ratified as built (with 505).** *Expositio quatuor Magistrorum* "the Exposition of the Four Masters"; Custodian / custody / Guardian; **the Chapter of Pentecost** (not "the Pentecost Chapter" of the scouting sheet); hood / cape / breeches / tunic / cord; the year of probation; convent(s) of nuns. Binding on Opusc. XVII–XXIV. *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

**511. Scouting corrections recorded (Pass 10).** No edit; the table stays in this gate. *Options:* (a) record; (b) also correct the scouting sheet. ⭐ **(a).**

### C. Registry, plates, close (512–514)

**512. `VOL8_WORKS`: add the `expositio-regulae` row, `complete: true`; Classis II stays incomplete.** `site/scripts/build-progress.mjs` ends at the `sandaliis-apostolorum` row (l. 228): `{ slug: "expositio-regulae", title: "Exposition on the Rule of the Friars Minor", first: 391, last: 437, complete: true, classis: CLASSIS_II }, // Vol VIII rulings 489-500; complete: true at the work-close gate (item 512, 2026-12-07)`. Then `node scripts/build-progress.mjs` (warning gone, Tome VIII 432 / 676). *Options:* (a) add with `complete: true`; (b) `complete: false`. ⭐ **(a).**

**513. Plate cleanup: delete pp. 391–437, KEEP p-438.** Exactly **47 files, 104 MB**, gitignored and regenerable (`extract-pages.py`, PDF = printed + 132): `raw/vision/vol8/p-391.png` through `p-437.png`, every page, none skipped. **Keep `p-438.png`** (1.8 MB; Opusc. XVII starts there). Wilson runs it by hand, **after item 501 is applied** (its re-read needs the plates):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-39{1..9}.png ~/bonaventure-sentences/raw/vision/vol8/p-4{00..37}.png 2>&1 | wc -l   # expect 47
rm ~/bonaventure-sentences/raw/vision/vol8/p-39{1..9}.png ~/bonaventure-sentences/raw/vision/vol8/p-4{00..37}.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-438.png                                                                           # expect 1
```
(zsh brace ranges; p-330, p-580–583, p-678/679, p-758 and `plate-lignum-vitae.png` are not touched.) *Options:* (a) delete after the apply; (b) keep all. ⭐ **(a).**

**514. Close Opusc. XVI on the record.** ⭐ **Close once 501–513 are ruled and applied.** The apply: chunks 501 / 504 / 505 / 507 (Latin, English, Notes); tool 502 → three-step ledger → diff (only `citations.tsv`, the QA report and `authorities.tsv` should move); code 506 / 512 + a site build; plates 513; then the suite (apparatus, census, `validate-chunk` ×10, `check-live-flags` (the two `[?]` lines only), `build-content`, `tsc`, `build-progress`) and the lemma script. *Options:* (a) close after the apply; (b) hold. ⭐ **(a).**

### D. Next work and push (515–516: Wilson's own OK each, no ⭐)

**515. Opusc. XVII (*Sermo super Regulam Fratrum Minorum*, pp. 438–448): which model, and go?** No ⭐. One sermon, 11 pp., ≈ 10.5K words (the setup sheet), a fresh leaf at p. 438 (`OPUSCULUM XVII.` / `SERMO SUPER REGULAM FRATRUM MINORUM¹`, body from *1. Idem sapiamus et in eadem permaneamus regula²*), nothing shared with XVI, nothing inherited. It needs a mini-pilot first: a scouting sheet (Sonnet) with the manifest, the codices (Tabulae p. CXXI), the authorship line, the apparatus and the decisions before any chunk is built. Rough burn at the corpus rate of ≈ 0.075–0.09M per printed page: **≈ 0.8–1.0M for the whole work, to be restated in the scouting sheet** (hard stop 6: this is a volume run; state the figure and ask). Binding on it: the 505 register, one-translation-one-home (it quotes the Rule: **link to the Opusc. XVI chunk, never re-translate a chapter**), and the 501 worn-type rule from the first leaf (no stricter test). *Options:* Sonnet go / hold / other model.

**516. ⛔ READY TO PUSH: Wilson's own OK, no ⭐.** Branch `master`; `git rev-list --count origin/master..master` = **27 unpushed commits** before this gate's two (**29 after them**), Opusc. XV's close through this gate (the c1 … c11-12 chunk commits, the resume notes, this gate). Merging is not deploying and a push never deploys this site (ruling 488 holds deploys to the Vol VIII close). `git push origin master` is a protected action; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* push / not yet.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. The defects are listed, not fixed. The ledger trio moved `index/authorities.tsv` (+176 rows); the file was restored to HEAD to keep the gate read-only (item 503 commits it). `site/src/data/*` (gitignored) was regenerated in place.

## SUITE AT THE GATE (2026-12-07)

Apparatus vol8 89 chunks / 4,489 entries (exreg 498) · census 89 / 89, 273 runovers (exreg 37), "Rosters agree" · `validate-chunk` 10 × 1 / 0 failed · live `[?]` 2 lines, both the printed `[?]` of p. 419 n. 11 · polish-style CLEAN (89) · `build-content` 37 books, 2,549 / 2,549 · `tsc` 0 · `build-progress` warns only for the absent row (Tome VIII 432 / 676) · ledger three-step: slips 58 / 0 stale, 12,110 backlinks, `authorities.tsv` +176 (restored) · lemma check 237 pass / 21 exceptions / 1 drift.


## APPLIED STATUS (2026-12-07, after Wilson's "approve all" = items 501-512 and 514 as their star recommendations)

| Item | Status |
|---|---|
| 501 D1 | APPLIED: pp. 406-437 re-read at <= 2x; 110 worn-type non-words restored as printed (c3 21, c4a 14, c4b 2, c5-6 7, c7-9 38, c10 22, c11-12 6); Notes in each chunk rewritten (stricter test superseded, restored list, marginal sites listed sound); the printer's worn H read H; English unchanged; lemma check unchanged |
| 502 D2 | APPLIED: six `CROSSREF_SLIPS`; slips 58 -> 64 annotated, 0 stale |
| 503 authorities | APPLIED: `index/authorities.tsv` +175 `bon-exreg` rows committed (gate counted +176; 501 changed some Latin) |
| 504 D4 | APPLIED: c1 n. 3 lemma; exceptions paragraph per chunk; c10 count corrected |
| 505 D5 | APPLIED: Religio / provincial Ministers / general Minister harmonised; grep of the ten chunks leaves no stray "Religion", "Provincial Ministers" or "Minister General" outside the bulls |
| 506 D6 | APPLIED: `divisions` map; c10 `paragraphs: "1-11"` |
| 507 D8 | APPLIED (a): `n. 10` in La and En of p. 432 n. 7; `tr-corrigenda-p432` in the 420 shape |
| 508 | RATIFIED: portare vs Opusc. XV left |
| 509 | RECORDED: J-46; the p. 419 `[?]` ratified as printed |
| 510 | RATIFIED: register rows of 499 |
| 511 | RECORDED: scouting corrections |
| 512 D9 | APPLIED: `VOL8_WORKS` row, `complete: true` |
| 513 plates | APPROVED; deletion carried out separately by the coordinator (after 501) |
| 514 close | CLOSED 2026-12-07 |
| 515 Opusc. XVII model / go | NOT approved, unanswered |
| 516 push | NOT approved, unanswered (deploys held to the Vol VIII close, 488) |

Suite after the apply: apparatus vol8 89 chunks / 4,489 entries (exreg 498) · census 89 / 89, 273 runovers, "Rosters agree" · `validate-chunk` 10 x 1 / 0 failed · `check-live-flags` 2 lines (the printed `[?]` of p. 419 n. 11) · polish-style CLEAN (89) · `build-content` 37 books, 2,549 / 2,549 · `tsc` 0 · `build-progress` Tome VIII 432 / 676, no warning · ledger: slips 64 / 0 stale, 12,104 backlinks.
