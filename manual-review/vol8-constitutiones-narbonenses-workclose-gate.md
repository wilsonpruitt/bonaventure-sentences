# Vol VIII — Opusc. XVIII *Constitutiones generales Narbonenses* WORK-CLOSE GATE (pp. 449–467; rulings 542–554) — DOCKET 555–571 AWAITS WILSON

**STATUS: RUN 2026-12-08 (Sonnet, read-only; rulings 542, 553, 554).** Nothing was applied: no chunk, Notes, registry row, tool, ledger file, plate, `VOL8_WORKS` flag, push, deploy, stash, deletion or memory file. The three-step ledger WAS re-run and **it does NOT change git** (no `bon-narb` row is written to `index/authorities.tsv`, the six chunks cite no authority; `citations.tsv`, the QA report, `works.tsv`, the runover ledger did not move; slips 65 annotated / 0 stale). Gitignored build output was regenerated in place (`site/src/data/*`, repo-root `export/`); a scratch copy of the site was built under the session scratch directory (nothing in `site/out`, nothing deployed). **Scope:** `vol8/bon-narb-c1-3` (pp. 449–453, 23 apparatus entries), `c4-6` (453–457, 35), `c7-9` (457–461, 18), `c10-12` (461–464, 13), `def` (464–467, 22), `add` (467, 4): **115 entries, the scouting sheet's count.**

**How to answer.** "Approve all" takes every ⭐ (items 570 and 571, Opusc. XIX model + go and the push, carry no ⭐: each is Wilson's own OK, separately; there is no deploy item, ruling 488 holds deploys to the Vol VIII close; the site is NOT git-connected, so a push never deploys). Otherwise give the item number and the option letter. Vol VIII rulings run to 554, so this docket is numbered **555–571**. This gate proposes no J-item.

## Verdicts

| # | check | result |
|---|---|---|
| 1 | Build, structure, titles, order | PASS (titles, order, tsc, 39 books) |
| 2 | Plate spot-checks, six chunks | Latin agrees on every apparatus line read; **D1** (worn-type test non-uniform; decisive non-words left sound in c10-12), **D7** (one English slip, c4-6 n. 5; plus **D7b**, two style-scan hits) |
| 3 | Worn-type handling under 501, all six | **D1**: c1-3 / c4-6 / add state the ≤ 2× test; **c7-9 states "2–3×", c10-12 "the zoom used" and "3–8×"**; at ≤ 2× four decisive non-words read in c10-12's first sample |
| 4 | Apparatus, census, ledger totals | PASS (115 entries; 9 gutter runovers; census 97 / 97) |
| 5 | Register across six chunks (551) | scripted; 4 inconsistencies (**D2–D5**); add's departures judged; one table proposed (567) |
| 6 | `alius-capituli` (550) | **renders everywhere** (status line, tag, JSON-LD, Cite, export); **D6** wording attributes Ehrle's Lyons 1274 to the editors |
| 7 | Rule quotations (494/521) | 13 fragments, **0 FAIL**, no avoidable drift; all listed in Notes |
| 8 | Ledger three-step | **no change to git**; but **D8**: 11 wrong cross-reference edges (Ehrle / Salimbene / Analecta page numbers read as this edition's pages) |
| 9 | One translation, one home; open corpus | PASS |
| 10 | `author_note` (548) | Notes only; wiring proposed (563) |
| 11 | 1511-only tail; p. 465 n. 11 | CONFIRMED on the plate (564) |
| 12 | `VOL8_WORKS` row | ABSENT; proposed (565) |
| 13 | Plates | pp. 449–467 deletable AFTER 555 is applied; keep p-468 (568) |

## PASS 1 — build and structure

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **97 chunks, 4,703 entries, all checks passed**; narb: c1-3 23, c4-6 35, c7-9 18, c10-12 13, def 22, add 4 = **115**; per page 449 = 4 · 450 = 7 · 451 = 5 · 452 = 3 · 453 = 11 · 454 = 10 · 455 = 6 · 456 = 10 · 457 = 6 · 458 = 5 · 459 = 2 · 460 = 2 · 461 = 6 · 462 = 7 · 463 = 2 · 464 = 11 · 465 = 11 · 466 = 2 · 467 = 5 |
| `check-vol5-census.py` | vol8 **97 on disk, 97 in ledger; 291 runovers (257 gutter, 34 page)** (+9 gutter over the sermo gate's 282 / 248: the work's nine column-crossing notes p. 449 n. 1, 450 n. 4, 451 n. 3, 452 n. 1, 455 n. 5, 464 n. 4, 465 n. 7, 466 n. 2, 467 n. 2); "Rosters agree" |
| `validate-chunk.py` ×6 | each "1 checked, 0 failed" |
| `check-live-flags.py vol8` | 2 hits, both the printed `[?]` of p. 419 n. 11 (Opusc. XVI, J-46); none of ours |
| `polish-style-scan.py --volume 8` | **2 issues / 2 chunks, both ours (V5NOTES, a literal `[^` token in Notes prose): c1-3 Notes, the heading-form line (`Narbonenses[^p449-1]` in backticks) and c4-6 Notes, the p. 454 second-pass line (`[^p454-1]` and *Quolibet[^p454-1]*): D7b** |
| `node site/scripts/build-content.mjs` | **39 books**, 2,557 questions, 2,557 translated (+1 book, +6 questions) |
| `cd site && npx tsc --noEmit` | exit 0 |
| `build-progress.mjs` | Tome VIII **462 / 676 pp.** (443 + 19); prints "WORK SLUG NOT IN THE VOL V/VI MAP: constitutiones-narbonenses" (item 565) |
| `node site/scripts/build-export.mjs` | 2,557 chunks, ~4.86M words; README carries the `alius-capituli` clause (Pass 5) |
| scratch `next build` (copy of `site/`, cloned `node_modules`, 4 GB heap) | **exit 0**, 148 top-level entries; `constitutiones-narbonenses.html` + `c1-3` / `c4-6` / `c7-9` / `c10-12` / `def` / `add` rendered. Not run: `pagefind`, `build-siblings`, `build-page-stubs`, `build-redirects` (they read the repo root; none touches this work's labels) |

**Titles and order (built `content.json`, book 39, `/constitutiones-narbonenses`, pp. 449–467, genre Legislation, unit "rubric", classis II, countLabel "twelve rubrics, the Definitions and an additamentum").** Groups, in order: division 1 "Prologue and Rubrics I–III" → **"Rubr. 1–3"**; 4 → **"Rubr. 4–6"**; 7 → **"Rubr. 7–9"**; 10 → **"Rubr. 10–12"**; 13 → **"Definitions and Rubrics of the Breviary"**; 14 → **"Additamentum"** (`type: additamentum`, `attribution: alius-capituli`). No "Opusculum N" group label (the Opusc. XVI / XVII D5/D6 defect does not recur). Page `<title>`s on the scratch build: "Rubr. 1–3", "Rubr. 10–12", "Definitions and Rubrics of the Breviary", "Additamentum". Shared leaves split by body anchor, per-page counts `KNOWN_TOTALS_VOL8`-exact (no PENDING left).

## PASS 2 — plate spot-checks (300 dpi leaves, crops at 0.4–2.0×; helpers in § Scripts)

Weighting went to the sites the builders' own "not fully checked" statements name.

| plate | read | result |
|---|---|---|
| p. 465 whole leaf + n. 11 at 1.9× (def) | anchor `clementer¹¹` ends the Antiphon paragraph; the next paragraph `Item sollicite servetur constitutio generalis, quae dicit …` is the first of the 1511-only tail; n. 11 `… cum referantur sub cadem inscriptione, reputanda sunt csse Narbonenses` | **agrees** with the chunk: tail boundary, `reputanda` (not `reputandae`), `csse` and `cadem` as printed (item 564) |
| p. 464 whole leaf (c10-12 / def) | Rubr. XII ends in the right column at `… in officio decedente.`; the full-measure `DEFINITIONES.` heading follows at ≈ 0.31; n. 4 on `sint⁴`, its text runs over the gutter; n. 11 `Haec vox deficit in cod.` | agrees with the chunk boundary and the apparatus map |
| p. 467 whole leaf (def / add) | top three lines `… Gloria in excelsis etc.` close def; `ADDITAMENTUM ²` at ≈ 0.19; body begins `Praecipit generalis Minister …`; ends `… et in alia.`; n. 2 `… (Analecta Franc. II. pag. 86) cl. P. Ehrle S. I. (loc. cit. pag. 42 seqq.) putat, memoratum Capitulum fuisse Lugdunense an. 1274.` | agrees; **D6** (the subject of *putat* is Ehrle) and **D8** (pag. 86 / pag. 42 are Glassberger / Ehrle pages) |
| p. 455 footer, n. 5 (c4-6; "English checked once") | the seven Trier question-and-answer paragraphs read line by line against the chunk's Latin | Latin agrees throughout; English: **D7** (*accedat*: "the judgment of the prelates and Discreets approaching, consenting to their judgment, be added" has a stray "approaching") |
| p. 462 R column band, p. 462 / 461 / 463 / 453 / 459 OCR-screened sites at 2× (17 sites, sheets) | see Pass 3 | **D1** |
| p. 449 n. 1 digits (c1-3) | `pag. 405`, `1-86`, `87-138`, `84` read on the 0.4× leaf and in the chunk | agrees (the numerals themselves are right; the *edges* built from them are the defect, D8) |

Not read this gate: the Rubric title lines and marginalia of pp. 450–456 and 458–460, the p. 449 n. 1 second column in full, p. 466 apparatus, the c1-3 / c4-6 body at ≤ 2× beyond the OCR-screened sites. The builders' own second passes cover them; this gate adds none.

## PASS 3 — the worn-type rule across the six chunks (**D1**; rulings 478, 496, 501, 528)

**The rule (501/528):** a letter the plate prints as another so that the word is a non-word **at ≤ 2×** is transcribed as printed and listed "(so printed)" with its sound reading; pixel-marginal sites stay sound and listed; the printer's worn capital H is read H.

**What each chunk states and did.** c1-3: "2x or less", 15 forms. c4-6: "2x or less", 17 forms (mostly p. 456). **c7-9: "Non-words at 2-3x"**, 17 forms. **c10-12: "decisive at the zoom used" and "at 3-8x the glyph could not be decided … so the sound reading stands"**, 7 forms in 4 leaves (p. 461 `Cnstos`, p. 462 `Cnstodis`, p. 463 `usqnequo`, `Capitnlnm`, `Cnstodes`, `locnm`; the other chunks run 3–3.4 forms a leaf, this one under 2). def: apparatus forms listed and body forms per the resume (`ntatur`, `Gnardiani`, `coustitutionis`, `dnos`, `sicnt`, `Spiritn`, `cantn`). add: "decided at 2x", 5 body forms.

**What this gate saw at ≤ 2×** (an OCR screen proposed one-letter-swap candidates on pp. 453, 456, 459, 461, 462, 463 against the chunks' own Latin; the 17 sites with the clearest swap were cropped at 2×): **decisive non-words that c10-12 reads sound:** `dicimns` (p. 462, *dicimus*, "Et dicimns *librum notabilem*"), `omnibns` (p. 461, *omnibus loci*), `teneantnr` (p. 463, *teneantur*, "firmiter teneantnr. Itaque"), `examinentnr` (p. 461, *examinentur*), and `seorsnm` (p. 462, borderline-decisive). **Pixel-marginal at 2×, correctly read sound** (c1-3 / c4-6 / c7-9 sites): `istud`, `illud`, `socius`, `congruerit`, `fuerint`, `petierint`, `auferantur` (p. 453, the n-like second glyph; borderline). The pattern is the Opusc. XVI c7-9 / XVII D1 one: sort-selective wear that the 501 re-read restored form by form; c10-12 applied a stricter (3–8×) undecidability test and c7-9's sentence states 2–3×. The sample is a floor, not a count.

**Proposed treatment (item 555), the 501/528 method, bounded:** one Sonnet re-read at ≤ 2× of **pp. 457–464 (8 leaves: c7-9's and c10-12's, and the def/c10-12 shared leaf 464)**, Latin body, La apparatus and marginalia, starting from the sites above; decisive non-words restored as printed and listed "(so printed)"; the "2-3x" and "3-8x" sentences replaced by the 501 sentence in c7-9 and c10-12; the same ≤ 2× OCR-swap screen run on pp. 449–456 and 465–467 as a check (candidates only), a leaf re-read only if the screen shows a decisive site. English unchanged. Cost at the 501/528 rate (≈ 0.011–0.016M a leaf): **≈ 0.09–0.13M** plus ≈ 0.03M for the screen; no API; needs the plates, so 568 waits.

## PASS 4 — apparatus, census, ledger totals

As Pass 1: per-page counts exact; Greek and numerals as printed; `E` / `Fir.` / `cod. Trev.` sigla as printed; nine gutter runovers (the ledger line per chunk: c1-3 `p.449 n.1, p.450 n.4, p.451 n.3, p.452 n.1`, c4-6 `p.455 n.5`, def `p.464 n.4, p.465 n.7, p.466 n.2`, add `p.467 n.2`; c7-9 and c10-12 none). No note crosses a page; "Rosters agree".

## PASS 5 — register across the six chunks (ruling 551), scripted

**Method.** `python3 tools/check-narb-register.py` (new, § Scripts): it pairs the Latin and English body paragraphs of each chunk (29/29, 29/29, 34/34, 35/35, 42/42, 13/13 after skipping the printed Latin title lines; def 34 / 33), lists for every legislative / office / penalty verb the English words found in the aligned paragraph, and `--census` counts English verb stems per chunk; `--ctx <verb>` prints the sentences. Then every first-person verb was cross-counted: Latin *-mus* verbs against English "we …".

**Result.** The ladder holds exactly where the counts can be checked: *ordinamus* 26 = "we ordain" 26; *statuimus* 10 = "we decree" 10; *interdicimus* 2 = "we interdict" 2; *definimus* 1 = "we define"; *praecipimus* 1 = "we command"; *dicimus* 9 = "we say" 8 + "we call" (the convent definition, c7-9); *intelligimus* 2 = "we understand" 2; *volumus* / *velumus* = "we will"; *iniungimus / iniungit / iniungant* = "enjoin" throughout (c4-6, c7-9, add); *praecipit / praecipitur* = "commands / is commanded" (add) and *praeceptum* "precept" (c4-6, def, add); *inhibemus / inhibet / inhibeant* = "forbid" (c4-6, c7-9 ¶ 27, def, add); *prohibemus* = "prohibit" (c1-3 ¶ 23, c7-9 ¶¶ 11, 27); *Definitores* "Definitors", *Visitatores* "Visitors", *Vicarius* "Vicar", *Custodes* "Custodians", *Guardiani* "Guardians" (capitalised as offices in every chunk but the sites below), *Discreti* "Discreets" (adjective "discreet" lowercase), *conventus* "convent", *locus* "place", *in pane et aqua ieiunet* "fast on bread and water", *disciplinae* "disciplines", *carcer* "prison", *expellantur* "be expelled", *hebdomadarius* "the hebdomadary", *duplex maius* "greater double".

**Inconsistencies found (each one site or one family):**

| # | Latin | where | English | fix |
|---|---|---|---|---|
| **D2** | *prohibemus* (7 sites of the ladder: *inhibemus* "forbid" / *prohibemus* "prohibit") | c7-9 ¶ 9, "In virtute Spiritus sancti et obedientiae prohibemus districte, ne quis causam depositionis Ministri …" | "we **forbid** strictly" (collides with *inhibemus*, which c7-9 ¶ 27 renders "we forbid strictly, by obedience") | "we **prohibit** strictly" |
| **D3** | *nolumus* | c4-6 ¶ 2 "nomine *debilium* nolumns intelligi hospites" vs c10-12 ¶ 6 "nolumus prolungari" | c4-6 "we do not wish to be understood"; c10-12 "we will that this scrutiny not be prolonged" (the ladder: *volumus* "we will") | one rendering: *nolumus* "we will that … not": c4-6 → "we will that guests going within … not be understood" |
| **D4** | *altaria quaestuaria seu cippi* | c1-3 Rubr. I-III "let no **money-collecting altars or alms-boxes** …" vs add ¶ 3 "the **boxes** (*cippi*) and the **altars of gain**" | two renderings of one Latin phrase in one work | *cippi* "alms-boxes", *altaria quaestuaria* "altars of gain" in both; c1-3 gains a Notes gloss ("altars set up to take offerings") |
| **D5** | office / territory case | add "the **guardians**" (¶ 9, the *velumus* paragraph, *Guardiani*) vs "Guardians" everywhere else; c4-6 "**vicar**" (¶ with "any Guardian, or vicar") vs "Vicar"; **"Provinces" / "Province" capitalised** in add (2) and def (6) vs lowercase "province" in c4-6, c7-9, c10-12 (the c7-9 register states lowercase) | 10 sites | lowercase *province(s)* in add and def; "Guardians" and "Vicar" capitalised |

**The `add` chunk's departures (judged).** *mandat* "charges" (add ¶ 1: "He also charges that the Friars beware of all scandal of clerics"): **keep**. The scouting sheet's row (*mandat / mandamus* "he enjoins") collides with *iniungimus* "we enjoin"; "charge" is the standard English for *mandare* "to charge someone to do", and no other verb in the six chunks uses it (census: "charge" ×1, here). *iubet* "bids" (add ¶ 2, "the Minister also bids that the Friars take no place …"): **keep**; one site, no collision ("bid" occurs nowhere else), the nearest alternative "orders" is the sense of *praecipit*. *vult* "wills" (add, def): keep. *cippi* "boxes" → **change** (D4). *altaria quaestuaria* "altars of gain" → **keep** the add's form and bring c1-3 to it (D4). The new terms in c7-9 and def stand as built: c7-9 *Disquisitores* "Scrutators", *Dominae pauperes* "the Poor Ladies", *compromittere* "to compromise upon", *transmontanus / cismontanus*, *actus legitimus* "legitimate act", *poena taxata* "fixed penalty", *maceratio in carcere* "maceration in prison"; def *studia generalia* "general houses of study", *hebdomadarius* "the hebdomadary", *officium duplex maius* "greater double office", *semiduplex*, *Responsorium*, *Antiphona*, *versiculus*, *Missa peculiaris* "special Mass", *Quatuor Tempora* "the Ember Days", *cereus paschalis* "paschal candle", *pulpitum* "lectern", *capitula prima* "chapters" (the work's own word for sections of the Constitutions, kept literal). One caution recorded, no change: *capitulum* has three English words by sense (assembly "chapter", the Office's little chapter "chapter", the Constitutions' sections "chapters", *Rubrica* "Rubric"): the context decides, as def's Notes say.

**Proposed harmonised table (item 567; binding on Opusc. XIX–XXIV):**

| Latin | English | Latin | English |
|---|---|---|---|
| *statuimus* | we decree | *iniungimus / iniungit* | we enjoin / is enjoined |
| *ordinamus* | we ordain | *volumus / velumus*, *vult* | we will / wills |
| *definimus* | we define | *nolumus* | we will that … not |
| *praecipimus / praecipit* | we command / commands | *inhibemus / inhibet* | we forbid / forbids |
| *praeceptum*, *sub praecepto* | precept, under precept | *prohibemus* | we prohibit |
| *interdicimus* | we interdict | *iubet* | bids |
| *mandat* | charges | *obsecrat / revocat* | beseeches / revokes |
| *sollicitent* | let them urge | *dicimus / intelligimus* | we say (we call) / we understand |
| *Discreti* | the Discreets | *Definitores / Visitatores* | the Definitors / the Visitors |
| *Vicarius* | the Vicar | *Custos / Guardianus* | Custodian / Guardian (capitalised as offices) |
| *Minister generalis / provincialis* | general Minister / provincial Minister | *Capitulum generale / provinciale* | general / provincial chapter (lowercase) |
| *Generalis* alone | the General | *Procurator Ordinis* | the Procurator of the Order |
| *conventus*, *locus*, *domus* | convent, place, house | *provincia* | province (lowercase; the Rubric title "Visitations of the Provinces" is title case) |
| *altaria quaestuaria*, *cippi* | altars of gain, alms-boxes | *Rubrica* | Rubric (cite `Rubr. N`) |
| *in pane et aqua ieiunet* | let him fast on bread and water | *disciplinae*, *carcer* | disciplines, prison |
| *probationis caputium puniantur* | be punished with the hood of probation | *principales … expellantur* | let the ringleaders be expelled from the places without recall |

## PASS 6 — the new label `alius-capituli` (ruling 550)

**Rendering (scratch `next build`, exit 0):** `/constitutiones-narbonenses/add`: **status line** "An additamentum: the Quaracchi editors print this after the work; they hold these decrees to belong not to the Narbonne Chapter but, probably, to a later one (Lyons 1274), and so probably of another author (p. 467 n. 2)." (present, ×2 in the page including the RSC payload); **tag** "later chapter" (×2 on the page; ×1 on the work index page, `/constitutiones-narbonenses`); **JSON-LD** `disambiguatingDescription` = "Printed by the Quaracchi editors after Constitutiones generales Narbonenses as an additamentum: …"; **Cite** "*Constitutiones generales Narbonenses*, Additamentum (decrees the editors attribute probably to a later chapter (Lyons 1274) and another author, not to Narbonne), in S. Bonaventurae *Opera Omnia* (Quaracchi, 1898), tom. VIII, p. 467." The five body chunks and def carry no status line and no tag (0 hits). **Export** (`build-export.mjs`): the `bon-narb-add` JSONL record has `attribution: "alius-capituli"`, `author` null (key absent from the record's author), and `author_note` "Printed by the Quaracchi editors after Constitutiones generales Narbonenses as an additamentum: they hold these decrees … (p. 467 n. 2)."; the five other records have no `attribution` / `author_note` and carry `author`; `export/README.md` lists `alius-capituli` among the chunk-level verdicts and describes the Additamentum. `tsc` 0. **Wording defect D6:** all four strings say "the editors … hold … a later one (Lyons 1274)"; p. 467 n. 2 gives the Lyons 1274 identification as **Ehrle's** inference from Glassberger's chronicle ("Auctoritate Chronicorum Nicolai Glassberger … cl. P. Ehrle S. I. (loc. cit. pag. 42 seqq.) **putat**, memoratum Capitulum fuisse Lugdunense an. 1274"), while the editors' own judgement is "attribuenda videntur non Narbonensi, sed posteriori alicui Capitulo … utpote probabiliter alius auctoris". The label's claim is the editors'; the year is Ehrle's. **Fix (item 560):** drop the year from the editors' clause and give it to Ehrle in all four places (`attribution-status.tsx` ×3, `reading-layer.mjs` ×1), e.g. "they hold these decrees to belong not to the Narbonne Chapter but, probably, to a later one, and so probably of another author; Ehrle identifies it with the Chapter of Lyons, 1274 (p. 467 n. 2)"; the Cite parenthesis "decrees the editors attribute probably to a later chapter and another author, not to Narbonne".

## PASS 7 — the work-level `author_note` (ruling 548): proposal

The text is in c1-3's Notes (line 311) and nowhere in code: "Compiled and promulgated by Bonaventure as general Minister under the authority of the general chapter of Narbonne (1260); the text rests on a single codex, Vat. 7339, and the Quaracchi editors hold it genuine and authentic (Prolegomena c. II § 8; p. 449 n. 1). The Trier question-and-answer explanations printed in the apparatus are of doubtful attribution to Bonaventure (p. 450 n. 4)." **Wiring (item 563, option a):** add a `WORK_AUTHOR_NOTES` map to `site/scripts/lib/reading-layer.mjs` (`{ "constitutiones-narbonenses": "<the sentence>" }`) and in the record builder emit `author_note` for every chunk of the work **while `author` stays the Work default** (548: "the export / JSON-LD `author` stays the Work default"); one clause in `build-export.mjs`'s README ("`author_note` also appears, with an author, where the work itself carries a note on its authorship; today only the *Constitutiones Narbonenses*"); no JSON-LD change (the page already names the author). Cost ≈ 10 lines, no content change. *Options:* (a) wire; (b) record in Notes only (as now) and add one README sentence saying the work-level note lives in the chunk Notes; (c) wire as a distinct key `work_note` (cleaner contract: `author_note` then keeps its existing meaning "author null + why", at the price of a second key). ⭐ **(a)**, with the README clause; (c) is the stricter schema if Wilson prefers.

## PASS 8 — Rule quotations: ruling 494/521

`python3 tools/rule-concordance.py check vol8/bon-narb-<chunk>.md --verbose`, six runs, **exit 0 all, no FAIL.** c1-3: **7** (1 PASS, 6 NONRULE); c4-6: **3** (1 VARIANT, 2 NONRULE); c7-9: **2** (1 VARIANT, 1 NONRULE); c10-12: **1** (NONRULE); def 0; add 0. **Together 13: 1 PASS, 0 FAIL, 2 VARIANT, 10 NONRULE.** Every NONRULE and VARIANT was compared by hand (`rule-concordance.py lookup`) with the nearest Opusc. XVI block clause: the three Rule-block lifts are word for word (c4-6 « the Friars ought not to ride, unless by manifest necessity or by infirmity they be compelled » = Cap. III block "they ought not to ride, unless by manifest necessity or by infirmity they be compelled", with the Rubric's subject; c7-9 « The Friars who are Ministers and servants of the other Friars, let them visit and let them admonish their Friars, and charitably let them correct them » = Cap. X block with *humiliter et* omitted as the Latin omits it; c4-6 « the Friars, to whom the Lord has given the grace of working, let them work faithfully and devoutly » = Cap. V block). The other NONRULE are the Rubrics' own paraphrases (c1-3 five, c10-12 one) or the Order's formulae (the profession formula p. 451, the election formula p. 460); each is listed in its chunk's Notes with the nearest block clause and the departure. **No avoidable drift; no unlisted exception.** The chunks' wording (the Rule's English reused, never re-translated) holds 494.

## PASS 9 — one translation, one home; open corpus

Grep of `~/open-corpus` and `~/patrologia` for *Constitutiones (generales) Narbonenses*: no other host. The only address is `bonaventure.wrootpress.com/constitutiones-narbonenses/…`. `robots.txt` generic and welcoming; the export manifest regenerated with the build and lists the six chunks; the Rule quotations link to the Opusc. XVI chunks by reuse of their English. Nothing to change.

## PASS 10 — ledger three-step (ruling 282), re-run, and the wrong edges (**D8**)

`python3.11 tools/build-citations.py` → `build-authorities.py` → `build-index-json.py`: "printed slips (r.57 C2): **65** annotated, 0 stale" (64 + def's `pag. 37`); 2,033 chunks cited, **12,136 backlinks** (+12). **`git status` unchanged: no tracked file moved.** `index/authorities.tsv` has no `bon-narb` row (the chunks cite no authority), `index/citations.tsv` already holds the 23 `bon-narb` rows from the per-chunk builds.

**The 23 rows read against the plate:** 12 are right (the four Scripture rows p. 449 n. 3 *Eccli. 36, 27*, p. 450 nn. 1–3, p. 455 n. 6 *2 Thess. 3, 6*, p. 458 n. 4; p. 467 n. 1 `supra pag. 464` → `bon-narb-c10-12 + bon-narb-def`, page-multi, correct, Rubr. XII stands on p. 464; def p. 466 n. 2 `pag. 37` already a slip; four Latin-body `ibid` rows = the standing unresolvable class). **11 are wrong edges**, page numbers of *outside* works read as this edition's printed pages:

| chunk, section | raw | built target | what it really cites |
|---|---|---|---|
| c1-3 `apparatus:p449-1` | `pag. 405` | `bon-exreg-c2-n13-26` | Salimbene, *Chronicon*, ed. Parm. |
| c1-3 `apparatus:p449-1` | `loc. cit.` (anaphor) | `bon-exreg-c2-n13-26` | Salimbene, same |
| c1-3 `apparatus:p449-1` | `pag. 72` | `bon-lv-m1` | Ehrle, *Archiv* VI, p. 72 |
| c1-3 `apparatus:p449-1` | `pag. 76` | `bon-lv-m2` | Ehrle, *Archiv* VI, p. 76 |
| c1-3 `apparatus:p449-1` | `pag. 84` | `bon-lv-m3` | Ehrle, *Archiv* VI, p. 84 seqq. |
| c1-3 `apparatus:p449-1` | `ibid` (anaphor) | `bon-lv-m3` | Ehrle, same |
| c1-3 `apparatus:p449-1` | `pag. 87` | `bon-eccl-c10-v12-20 + bon-eccl-c11-v1-10` | Ehrle, *Archiv* VI, p. 87 (the text, pp. 87–138) |
| c1-3 `apparatus:p449-1` | `pag. 1` | dangling | Ehrle, *Archiv* VI, pp. 1–86 |
| c1-3 `apparatus:p453-3` | `pag. 95` | `bon-fest-add1 + bon-fest-c1` | "conferatur E pag. 95" = Ehrle's edition |
| add `apparatus:p467-2` | `pag. 86` | `bon-lv-add + bon-lv-m3` | Glassberger, *Analecta Franc.* II, p. 86 |
| add `apparatus:p467-2` | `pag. 42` | `bon-sol-c1-n29-46` | Ehrle, *loc. cit.* p. 42 seqq. |

Each is a backlink on a Lignum vitae, Expositio, Ecclesiastes or Festivals page that has nothing to do with it (the same class as the c2b p402-9 / `bon-apol-prol` Chartularium rows). Not printed slips: *wrong `chunk` edges retired*. The chunks' Notes say "no cross-reference was found wrong; `CROSSREF_SLIPS` unchanged" (c1-3, c4-6, c7-9, c10-12, add); that is true of the printed text and false of the ledger's reading. **Fix (item 562):** 11 `CROSSREF_SLIPS` rows in `tools/build-citations.py` (one per row above, the annotation naming the outside work, as the `bon-apol-prol` rows do); then the three-step; the diff should be `citations.tsv` −11 resolved rows / +11 unresolvable (and the QA report's slip count 65 → 76); amend the c1-3 and add Notes sentence. Four Latin-body `ibid` rows (c1-3, c4-6, c7-9, c10-12) and p. 449's `pag. 1` stay in the standing unresolvable class; no tool change.

## PASS 11 — the 1511-only *Definitiones* tail and p. 465 n. 11 (ruling 549)

**Confirmed on the plate** (Pass 2): n. 11's anchor sits on *est clementer¹¹* at the end of the Antiphon paragraph (p. 465 right column), and the **tail begins at the next paragraph, *Item sollicite servetur constitutio generalis …***, not at the scouting sheet's *Fiat officium duplex maius*. n. 11 prints **`reputanda sunt csse Narbonenses`** (neuter *reputanda*; `csse` the worn *esse*, kept as printed), not the sheet's *reputandae*. Both are in def's Notes (line 270, "The editors' words") and its Slips paragraph (line 290). **Propose (item 564):** record as built; add a two-line **Errata** to `manual-review/constitutiones-narbonenses-pilot-scouting.md` (the two sheet statements superseded by the plate, the scouting sheet stays otherwise as written); nothing in the chunk changes.

## PASS 12 — registry (`VOL8_WORKS`)

`site/scripts/build-progress.mjs` ends at the `sermo-super-regulam` row; **no `constitutiones-narbonenses` row** (the build prints the warning, Pass 1). Proposed row (item 565): `{ slug: "constitutiones-narbonenses", title: "General Constitutions of Narbonne", first: 449, last: 467, complete: true, classis: CLASSIS_II }, // Vol VIII rulings 542-554; complete: true at the work-close gate (item 565, 2026-12-08)`; then `node scripts/build-progress.mjs` (warning gone, Tome VIII 462 / 676). Classis II stays incomplete.

## DOCKET: items 555–571 (each answerable in one word; ⭐ = recommendation)

### A. Defects (555–562)

**555. D1: one worn-type rule, 501 uniform (Pass 3).** Bounded ≤ 2× re-read of pp. 457–464 (8 leaves: c7-9, c10-12): restore decisive non-words as printed, listed "(so printed)" (known: `dicimns` p. 462, `omnibns` p. 461, `teneantnr` p. 463, `examinentnr` p. 461, `seorsnm` p. 462); replace c7-9's "2-3x" and c10-12's "3-8x" sentences by the 501 sentence; ≤ 2× OCR-swap screen on pp. 449–456 and 465–467 (candidates only, re-read a leaf if a decisive site shows); English unchanged. Then `validate-chunk`, apparatus and census checks, `build-content`, `tsc`, `rule-concordance check`. Cost ≈ 0.12–0.16M Sonnet, no API; 568 waits. *Options:* (a) as above; (b) all 19 leaves re-read (≈ 0.21–0.30M); (c) leave as built (not recommended: two chunks carry a stricter test than 501 and four decisive non-words were found in nine sites). ⭐ **(a).**

**556. D2: c7-9 ¶ 9 *prohibemus districte* "we forbid strictly" → "we prohibit strictly".** One word (Pass 5); Notes register line unchanged. *Options:* (a) fix; (b) leave. ⭐ **(a).**

**557. D3: *nolumus* one rendering.** c4-6 ¶ 2 "we do not wish to be understood guests …" → "we will that guests going within … not be understood" (the c10-12 form; the ladder's *volumus* "we will"); c4-6 Notes register line amended. *Options:* (a) as above; (b) rule "we do not wish" in both c4-6 and c10-12 (touches c10-12; *volumus* "we will" then pairs with *nolumus* "we do not wish"). ⭐ **(a).**

**558. D4: *cippi* "alms-boxes", *altaria quaestuaria* "altars of gain" in both c1-3 and add.** c1-3 "money-collecting altars or alms-boxes" → "altars of gain or alms-boxes"; add "the boxes (*cippi*)" → "the alms-boxes (*cippi*)"; c1-3 Notes gain a gloss line. *Options:* (a) as above; (b) "boxes" and "money-collecting altars" as the two chunks have them (not recommended: one Latin phrase, two English). ⭐ **(a).**

**559. D5: office and territory case.** add "guardians" → "Guardians"; c4-6 "vicar" → "Vicar"; "Provinces" / "Province" → lowercase at the 8 sites in add (2) and def (6) (the c7-9 register states lowercase *province*; the Rubric title "Visitations of the Provinces" stays title case). English only. *Options:* (a) fix; (b) leave. ⭐ **(a).**

**560. D6: the `alius-capituli` wording (Pass 6).** Give Lyons 1274 to Ehrle, not the editors, in the status line, JSON-LD description, Cite parenthesis (`attribution-status.tsx`) and `chunkAuthorNote` (`reading-layer.mjs`); the export README clause unchanged. Four strings; re-run `build-content`, `build-export`, `tsc`, and read the add page of a scratch `next build` again. *Options:* (a) fix as proposed; (b) keep as built (the year attributed to "the editors" through their note's report of Ehrle). ⭐ **(a).**

**561. D7 / D7b: c4-6 p. 455 n. 5 English, and the two style-scan hits.** (D7) "unless afterwards the judgment of the prelates and Discreets approaching, consenting to their judgment, be added" → "unless afterwards the judgment of the prelates and Discreets, consenting to their judgment, be added" (*accedat* is the subjunctive "be added"; "approaching" is stray); one word, the other paragraphs of the note read correct against the Latin. (D7b) the literal `[^` tokens in Notes prose: c1-3 (heading-form line) and c4-6 (p. 454 second-pass line) quote the label without the bracket-caret, as `polish-style-scan` asks. *Options:* (a) fix; (b) leave. ⭐ **(a).**

**562. D8: 11 wrong cross-reference edges (Pass 10).** Add 11 `CROSSREF_SLIPS` rows to `tools/build-citations.py` (table in Pass 10); amend the "no cross-reference found wrong; `CROSSREF_SLIPS` unchanged" sentence in c1-3 and add Notes (the printed text has no slip, the ledger had 11 wrong edges; c4-6, c7-9, c10-12 keep theirs, they are true of those chunks); re-run the three-step; the diff must be `index/citations.tsv` and the QA report only (slips 65 → 76); commit it. *Options:* (a) as above; (b) leave the edges (not recommended: eleven false backlinks on unrelated pages); (c) fix the tool's `pag.` reading to skip pages following *loc. cit.* / *Archiv* / *Analecta* / *Chronicon* (a tool change touching every volume; out of scope). ⭐ **(a).**

### B. Ratifications and records (563–567)

**563. `author_note` (548): wire or record (Pass 7).** *Options:* (a) wire in `reading-layer.mjs` (`WORK_AUTHOR_NOTES`, author stays) + one README clause; (b) record only; (c) a distinct key `work_note`. ⭐ **(a).**

**564. The 1511-only tail boundary and p. 465 n. 11 *reputanda sunt csse*, confirmed on the plate; record as built** and add the two-line Errata to the scouting sheet (Pass 11). *Options:* (a) record; (b) rule otherwise. ⭐ **(a).**

**565. `VOL8_WORKS`: add the `constitutiones-narbonenses` row, `complete: true`, pp. 449–467, Classis II (stays incomplete).** The line is in Pass 12. *Options:* (a) add with `complete: true`; (b) `complete: false`. ⭐ **(a).**

**566. Rule quotations (494/521) recorded:** 13 fragments, 0 FAIL, all listed in the chunks' Notes (Pass 8); no `LISTED_EXCEPTIONS` entry needed (every non-PASS clause is a Rubric paraphrase with Latin that differs from the Rule). *Options:* (a) record; (b) rule otherwise. ⭐ **(a).**

**567. Harmonised register table ratified** (Pass 5, as amended by 556–559), including the add's *mandat* "charges" and *iubet* "bids" and the correction of the scouting sheet's *mandat / mandamus* "he enjoins" row; **binding on Opusc. XIX–XXIV.** *Options:* (a) ratify; (b) rule otherwise (e.g. *mandat* "commands", merging it with *praecipit*, loses the Latin distinction the text makes; not recommended). ⭐ **(a).**

### C. Plates, close (568–569)

**568. Plate cleanup: delete pp. 449–467, KEEP p-468.** Exactly **19 files, 40,657,915 bytes (≈ 38.8 MiB)**, gitignored and regenerable (`extract-pages.py`, PDF = printed + 132): `raw/vision/vol8/p-449.png` through `p-467.png`, every page, none skipped. **Keep `p-468.png`** (1,874,583 bytes; Opusc. XIX starts there; `p-469` … `p-474` are not extracted yet). Wilson runs it by hand, **after item 555 is applied** (its re-read needs the plates, pp. 457–464 at least):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-4{49..67}.png 2>&1 | wc -l   # expect 19
rm ~/bonaventure-sentences/raw/vision/vol8/p-4{49..67}.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-468.png                      # expect 1
```
(zsh brace ranges; p-330, p-580–583, p-678/679, p-755, p-758 and `plate-lignum-vitae.png` are not touched.) *Options:* (a) delete after the apply; (b) keep all. ⭐ **(a).**

**569. Close Opusc. XVIII on the record.** The apply: chunks 555–559, 561 (Latin, English, Notes); site code 560 and 563; registry 565; tool rows 562 and the three-step → diff (`citations.tsv` and the QA report only) → commit; plates 568; the Errata 564; then the suite (apparatus, census, `validate-chunk` ×6, `check-live-flags` (the two printed `[?]` lines only), `polish-style-scan` (expect CLEAN for `bon-narb-*`), `build-content`, `tsc`, `build-progress`, `build-export`, the scratch `next build` and the add-page read, `python3 tools/check-narb-register.py` again) and `rule-concordance.py check` ×4 (expect 0 FAIL, 13 fragments). *Options:* (a) close after the apply; (b) hold. ⭐ **(a).**

### D. Next work and push (570–571: Wilson's own OK each, no ⭐)

**570. Opusc. XIX (*Epistolae officiales*, pp. 468–474): which model, and go?** No ⭐. 7 leaves (p-468 kept, the display leaf: `OPUSCULUM XIX.` / `EPISTOLAE OFFICIALES¹`, `EPISTOLA I.` at ≈ 0.33; pp. 469–474 to extract); letters, so one chunk per letter or small group, probably per-epistola numbering, its own apparatus (a *Vat.* siglum of its own, p. 468 n. 1), so a mini-pilot first (scouting sheet: manifest, codices, letter list, apparatus, chunk plan, decisions) before any chunk. Rough burn on the Opusc. XVIII curve (≈ 0.10M a page, scouting + chunks + gate + apply): **≈ 0.7–0.9M**, to be restated in the scouting sheet (hard stop 6: state the figure and ask). Binding on it: the 505/526/567 register, the **501 worn-type rule at ≤ 2× from the first leaf, with the 501 sentence in every chunk's Notes (the lesson of D1 twice over)**, one-translation-one-home, the ledger's outside-page trap (D8: *pag. N* of Ehrle, Wadding, the Analecta are not this edition's pages; check the first chunk's `citations.tsv` rows before the gate). *Options:* Sonnet go / hold / other model.

**571. ⛔ READY TO PUSH: Wilson's own OK, no ⭐.** Branch `master`; `git rev-list --count origin/master..master` = **19 unpushed commits** before this gate's two (**21 after them**). Merging is not deploying and a push never deploys this site (ruling 488 holds deploys to the Vol VIII close). `git push origin master` is a protected action; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* push / not yet.

---

## MECHANICAL FIXES MADE BY THIS GATE

None to chunks, registry, tools, ledger or plates. Added: this file and `tools/check-narb-register.py` (the register script). The ledger trio and `build-export` changed nothing tracked; `site/src/data/*` and `export/` (gitignored) were regenerated in place.

## SCRIPTS

- **`python3 tools/check-narb-register.py`** (new, read-only): per-verb English renderings in the aligned paragraphs of the six chunks; `--paras` prints the paragraph counts; `--ctx "<verb label>"` prints the Latin / English sentences (labels: `statuimus/statuit`, `ordinamus/ordinat`, `praecipimus/praecipit`, `iniungimus/iniungit`, `inhibemus`, `prohibemus`, `interdicimus`, `mandat/mandamus`, `iubet/iubemus`, `volumus`, `cippi`, `quaestuaria`, `Discreti`, …); `--census` counts English verb stems per chunk. **Re-run after the apply** and compare with Pass 5 (expect *prohibemus* → "prohibit" at every site, *nolumus* one form, "alms-boxes" ×2, no lowercase "guardians").
- Existing tools used: `check-vol5-apparatus.py --volume vol8`, `check-vol5-census.py`, `validate-chunk.py`, `check-live-flags.py vol8`, `polish-style-scan.py --volume 8`, `rule-concordance.py check … --verbose` and `lookup`, the three-step ledger (`python3.11 tools/build-citations.py`, `build-authorities.py`, `build-index-json.py`), `node site/scripts/build-content.mjs`, `build-progress.mjs`, `build-export.mjs`.
- Scratch only (not in the repo): `crop.py <page> x0 y0 x1 y1 scale name` (open `raw/vision/vol8/p-<page>.png`, grey, crop, LANCZOS resize); `screen.py <pages…>` (tesseract one-letter-swap candidates against the six chunks' Latin and the vol1–8 Latin vocabulary); `sheet.py page:token …` (tesseract TSV box → contact sheet at 2×). The scratch `next build` copy is `…/scratchpad/sitebuild` (rsync of `site/` without `node_modules`/`out`/`.next`, `cp -cR` of `node_modules`; a symlinked `node_modules` fails under Turbopack: "points out of the filesystem root").
- Page geometry at 300 dpi (2130 × 3317): body top rows ~150–1750, footer ~1750–3250; gutters verso ≈ 1118–1170, recto ≈ 939–999.

## SUITE AT THE GATE (2026-12-08)

Apparatus vol8 97 chunks / 4,703 entries · census 97 / 97, 291 runovers (257 gutter, 34 page), "Rosters agree" · `validate-chunk` 6 × 1 / 0 failed · live `[?]` 2 lines (p. 419 n. 11, not ours) · polish-style 2 V5NOTES issues (c1-3, c4-6 Notes; D7b) · `build-content` 39 books, 2,557 / 2,557 · `tsc` 0 · `build-progress` Tome VIII 462 / 676, one warning (the absent row) · `build-export` 2,557 chunks · scratch `next build` exit 0 · ledger three-step: slips 65 / 0 stale, 12,136 backlinks, **no tracked file moved** · rule concordance 13 fragments: 1 PASS / 0 FAIL / 2 VARIANT / 10 NONRULE.

## APPLIED STATUS (2026-12-08, after Wilson's "approve all" = items 555-567 and 569 as their star recommendations)

| Item | Status |
|---|---|
| 555 D1 | APPLIED: pp. 457-464 re-read at <= 2x; c10-12 +9 forms as printed, c7-9 / def nothing further; "2-3x" / "3-8x" sentences replaced by 501's; English unchanged |
| 556 D2 | APPLIED: c7-9 "we prohibit strictly" |
| 557 D3 | APPLIED: c4-6 *nolumus* "we will that ... not be understood" |
| 558 D4 | APPLIED: "altars of gain" / "alms-boxes" in c1-3 and add |
| 559 D5 | APPLIED: Guardians, Vicar capitalised; province lowercase (8 sites); `check-narb-register.py` exit 0, prohibit x3 / alms-boxes x2 / gain x2 |
| 560 D6 | APPLIED: Lyons 1274 given to Ehrle in 4 strings + 2 comments |
| 561 D7/D7b | APPLIED: "approaching" removed; `[^` tokens reworded; polish-style CLEAN |
| 562 D8 | APPLIED: 11 `CROSSREF_SLIPS` rows; slips 76 / 0 stale; `citations.tsv` and QA report only |
| 563 | APPLIED: `WORK_AUTHOR_NOTES` wired; export records carry note + author; README clause |
| 564 | RECORDED: Errata in the scouting sheet |
| 565 | APPLIED: `VOL8_WORKS` row, `complete: true` |
| 566-567 | RECORDED / RATIFIED |
| 568 plates | APPROVED; deletion carried out separately by the coordinator (after 555) |
| 569 close | CLOSED 2026-12-08 |
| 570 Opusc. XIX model / go | NOT approved, unanswered |
| 571 push | NOT approved, unanswered |
