# Vol VIII — Opusc. XVII *Sermo super Regulam Fratrum Minorum* WORK-CLOSE GATE (pp. 438–448; rulings 517–527) — DOCKET 528–541 ANSWERED ("approve all": 528–537, 539 APPLIED; 538 coordinator; 540–541 NOT approved)

**STATUS: RUN 2026-12-07 (Sonnet, read-only; rulings 517, 527).** Nothing was applied: no chunk, Notes, registry row, tool, ledger file, plate, `VOL8_WORKS` flag, push, deploy, stash, deletion or memory file. The three-step ledger WAS re-run and **it changes git**: `index/authorities.tsv` gains **+41 rows, all `bon-sermo-*` (20 chunk 1, 21 chunk 2), none removed, no other work moved** (the per-chunk pair never writes `authorities.tsv`; ruling 282). To keep the gate read-only the file was restored with `git checkout -- index/authorities.tsv` after the diff was saved (scratch copy `/private/tmp/claude-501/s/868124263538/scratchpad/authorities-sermo.patch`); committing it is item 533. `citations.tsv` (153 `bon-sermo` rows already committed), the QA report, `works.tsv` and the runover ledger did not move. **Scope:** `vol8/bon-sermo-n1-22` (pp. 438–443, 61 apparatus entries) and `vol8/bon-sermo-n23-41` (pp. 443–448, 38 entries + `tr-corrigenda-p446`); zero `[?]`.

**How to answer.** "Approve all" takes every ⭐ (items 540 and 541, Opusc. XVIII model + go and the push, carry no ⭐: each is Wilson's own OK, separately; there is no deploy item, ruling 488 holds deploys to the Vol VIII close; the site is NOT git-connected, so a push never deploys). Otherwise give the item number and the option letter. Vol VIII rulings run to 527, so this docket is numbered **528–541**. This gate proposes no J-item.

## Verdicts

| # | check | result |
|---|---|---|
| 1 | Build, structure, titles, order | PASS; one site-config defect (**D5**, group label "Opusculum 2") |
| 2 | Plate spot-checks, both chunks | agrees on every Latin apparatus line read; **DEFECT D1** (worn u/n non-words left sound that read as non-words at ≤ 2×, both chunks, and a marginalia inconsistency) |
| 3 | Worn-type handling vs Opusc. XVI after 501 | **D1**: the 501 test is ≤ 2× decisive; chunk 2 states a 3–5× test and both chunks list as "left sound" forms that are non-words at ≤ 2× |
| 4 | Apparatus, census, ledger totals | PASS |
| 5 | Rule quotations (494/521) | 0 FAIL; **1 avoidable drift (D2)**, 1 judgment (**D3**, ¶ 34); 4 exceptions unlisted in Notes (**D4**) |
| 6 | Register vs 430 / 505 / 526 | PASS |
| 7 | One translation, one home; open corpus | PASS |
| 8 | Ledger three-step | **CHANGES GIT** (+41 `authorities.tsv` rows, 533) |
| 9 | p. 446 n. 4 corrigendum; p. 438 n. 1 slip | PASS, shapes right (534) |
| 10 | Unresolved QA row | keep (535) |
| 11 | `VOL8_WORKS` row | ABSENT; proposed (536) |
| 12 | Plates | pp. 438–448 deletable AFTER 528 is applied; keep p-449 (538) |

## PASS 1 — build and structure

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **91 chunks, 4,588 entries, all checks passed**; sermo: n1-22 **61**, n23-41 **38** (La = En); per page 438 = 7 · 439 = 10 · 440 = 13 · 441 = 11 · 442 = 11 · 443 = 10 (9 + n. 10) · 444 = 11 · 445 = 5 · 446 = 9 · 447 = 6 · 448 = 6 |
| `check-vol5-census.py` | vol8 **91 on disk, 91 in ledger; 282 runovers (248 gutter, 34 page); "Rosters agree"**; the sermo ledger line `p.438 n.4:gutter, p.438 n.7:page, p.439 n.5:gutter, p.443 n.6:gutter` + `p.444 n.7, p.445 n.3, p.446 n.4, p.447 n.5, p.448 n.4: gutter` |
| `validate-chunk.py` (both) | 2 × "1 checked, 0 failed" |
| `check-live-flags.py vol8` | 2 hits, both the printed `[?]` of p. 419 n. 11 (Opusc. XVI, J-46 ratified); none of ours |
| `polish-style-scan.py --volume 8` | CLEAN (91 files) |
| `node site/scripts/build-content.mjs` | **38 books**, 2,551 questions, 2,551 translated |
| `cd site && npx tsc --noEmit` | exit 0 |
| `build-progress.mjs` | Tome VIII **443 / 676 pp.**; prints "WORK SLUG NOT IN THE VOL V/VI MAP: sermo-super-regulam" (item 536) |

**Titles and order.** `content.json` book 38 (`/sermo-super-regulam`, pp. 438–448): question titles `nn. 1–22` then `nn. 23–41`; `titleLa` / `titleEn` "…, nn. 1–22" / "…, nn. 23–41"; book 37 (Expositio) precedes it. Chunk 1 `division: 1`, chunk 2 `division: 2`; the shared leaf p. 443 splits by body anchor (nn. 1–9 | n. 10), per-page counts add to `KNOWN_TOTALS_VOL8` (443 = 10, no PENDING left). **D5:** `divisions` in `site/scripts/build-content.mjs` (`sermo-super-regulam`, l. 2405) has only `1: "Sermo super Regulam Fratrum Minorum"`; the built tree carries the groups **"Sermo super Regulam Fratrum Minorum"** and **"Opusculum 2"** (the default), the label defect Opusc. XVI had (its D6).

## PASS 2 — plate spot-checks (300 dpi leaves, crops at 0.6–3×; helper in § Scripts)

| plate | read | result |
|---|---|---|
| p. 438 footer (c1) | nn. 1–7: n. 1 `De hoc vide Prolegomena c. I. § 17`; n. 2 `supra pag. 391, nota 4`; n. 3 `Isai. 38, 17`; n. 5 `Honorio`; n. 6 `supra pag. 397`; n. 7 `Matth.` runover | agrees with the chunk |
| p. 440 body L (c1) | ¶ 8 `Attendant` at 2.2×: the n reads o-like | agrees (`Attendaot` as printed); **but** ¶ 7 line `viginti quatnor Pater noster` at 2×: the second u reads n | **D1**: chunk reads `quatuor` and lists it among the pixel-marginal sound forms |
| p. 443 footer (c1 nn. 1–9, c2 n. 10) | n. 6 `con-` / `vncet`; n. 8 `Ita [sicut tuba …`; n. 10 `Cap. 11, 37`; body `Ilebraeos` | agrees (`convncet` as printed; H read per 478) |
| p. 445 body (c2) | ¶ 27 `legem dlivinam` / `Viileo` at 1.6×; ¶ 28 `In snbdito enim` at 1.8× (n-like second glyph beside a clear `subditi` four lines down); R col. line 1 `secnndae` at 1.6× | `ilivinam`, `Viileo` agree; **D1**: `snbdito` borderline, **`secnndae` (¶ 27 end, "dicitur secnndae ad Corinthios") a non-word not in either list**, chunk reads `secundae` |
| p. 445 `Ilonorio` (¶ 28, just above ¶ 29), p. 446 `Ilaec` (¶ 30) | the printer's worn capital H, read H | agrees with 478 and with Opusc. XVI c4's Notes; the "¶ 29 `Il` reads" are sound |
| p. 446 body R + footer (c2) | ¶ 33 `argnunt`; nn. 1–9: n. 4 `v. 11` printed; n. 5 `Communicabitis`; n. 6 `constituent`; n. 7 `Serm. 315`, `c. 6. n. 9` | agrees (apparatus English re-compared on n. 4–6: matches) |
| p. 446 marginalia (c2) | L strips at 3×: `do doplex.` (twice), `tanguo-`, `Primnm.`, `Secando`/`conoscien-`-like faces | **D1 (marginalia)**: chunk 2 writes `duplex`, `Primum` sound; chunk 1 writes the same wear AS PRINTED (`doplex`, `Secuoda`, `do-`) |
| p. 447 body (c2) | ¶ 35 at 1.9×: `snnt sicut`, **`virtntibus`** (clear n), `commendationibns`-like, `Fratribus` sound | **D1**: `virtntibus` and `snnt` read as non-words at ≤ 2×; the chunk lists `snnt`, `virtntibus` under "left sound" |
| p. 447 `septics`, `Subuuctoritatem` | as printed | agrees |
| p. 448 foot (c2) | Explicit in small caps at ~0.37 of the page height; nn. 1–6 | agrees; n. 6 `cfr su-pra`: at 0.7× no stop is visible after `cfr` where the chunk has `cfr.` (trivial, not decisive; fold into 528) |

Weighting went to the three flagged families. **Marginalia (u/n/o):** the margin face is pixel-marginal at 3×; the two chunks rule it differently (above). **¶ 29 `Il`:** sound. **Apparatus English drafted before the second pass:** p. 438, p. 443, p. 446 and p. 448 footers read against the plate: the Latin agrees line by line; the English follows; no drift found. Page 445 and 447 footers were not read this gate (they were re-read by the builder on fresh crops).

## PASS 3 — the worn-type rule across the two chunks (**D1**; rulings 478, 496, 501)

**The rule ruled (501):** a letter the plate prints as another so that the word is a non-word **at ≤ 2×** is transcribed as printed and listed "(so printed)" with its sound reading; pixel-marginal sites stay sound and listed; the printer's worn capital H/I is read H/I.

**What the chunks did.** Chunk 1 applied it as stated (4 restored: `Attendaot`, `intelligentiac`, `nt cognoscant`, `convncet`; the pixel-marginal list reads `quatuor`, `diminutus`, `dabit`, `iucunditas`, `qui`, `mittuntur`, `adiungit`) and kept the marginal non-words as printed (`doplici-`, `Secuoda`, `ooad`, `Taugnotor`, …). Chunk 2 states a **3–5×** undecidability test (not 501's ≤ 2×), restored 7 forms (`ilivinam`, `Viileo`, `udio`, `argnunt`, `septics`, `Subuuctoritatem`, `constituent` as a real word printed) and lists as "left sound" the u/n wear of `snbdito`, `euim`, `alicnius` (¶ 28), `snnt`, `virtntibus`, `commendationibns` (¶ 35), `Fratribns` (¶ 36), `ininngi` (¶ 38) and the marginal u/o/n wear.

**What this gate saw at ≤ 2×:** `quatnor` (p. 440), `secnndae` (p. 445, in no list), `snbdito` (p. 445), `snnt` and `virtntibus` (p. 447). The wear is sort-selective (`subditi`, `quatuor` print sound a line away), exactly the Opusc. XVI c7-9 / c10 pattern 501 restored (110 forms; `qnibns`, `contradictnm`). The sample was five leaves and is a floor, not a count. Chunk 2's marginalia then differ from chunk 1's (`duplex` for printed `doplex`; `Primum` for `Primnm`).

**Proposed treatment (item 528), the 501 method, bounded:** one Sonnet re-read of pp. 438–448 (11 leaves) at ≤ 2×, Latin body, La apparatus and marginalia, starting from the two "left sound" lists as the candidate sites; decisive non-words restored as printed with the sound reading in each Notes "(so printed)" list; the 3–5× sentence in chunk 2 replaced by the 501 sentence; marginalia on one rule in both chunks (non-word at ≤ 2× as printed, else sound and listed); chunk 1's Notes gain the worn-H sentence chunk 2 has. English unchanged. Cost at the 501 rate (≈ 0.011–0.016M a leaf): **≈ 0.12–0.17M**, no API; needs the plates, so 538 waits.

## PASS 4 — apparatus, census, ledger totals

As Pass 1: per-page counts `KNOWN_TOTALS_VOL8`-exact; Greek (`πράξειν`, p. 443 n. 7 `ageret`) kept as printed; the folio numerals and running heads read; **gutters** and runovers as in the Notes (9 runovers: 8 gutter, 1 page: p. 438 n. 7). The footnote numerals whose worn `3` prints `6`/`8` (p. 443 nn. 3 and 6 read `⁸`; p. 445 n. 3; p. 446 n. 3; p. 448 n. 3) are read by sequence and anchor, as the chunks state.

## PASS 5 — ruling 494/521: Rule quotations

**Method.** `python3 tools/rule-concordance.py check vol8/bon-sermo-n1-22.md --verbose` and `… bon-sermo-n23-41.md --verbose` (exit 0 both; no FAIL). Then every NON-RULE fragment that quotes the Rule or the Bull in guillemets was taken by hand to `rule-concordance.py lookup` and its English compared with the nearest block clause.

**Result.** Chunk 1: **72 fragments, 33 PASS, 0 FAIL, 8 VARIANT, 31 NON-RULE, 0 SHORT.** Chunk 2: **81, 58 PASS, 0 FAIL, 5 VARIANT, 17 NON-RULE, 1 SHORT.** Together **153: 91 PASS, 0 FAIL, 13 VARIANT, 48 NON-RULE, 1 SHORT.** Of the 48 NON-RULE, **10 (chunk 1) and 13 (chunk 2) are the Rule or the Bull with different Latin** (the "~7" the chunk-1 builder counted was low), the other 25 are Scripture, the Fathers, the Gloss, Aristotle, Averroes, the sermon's own formulae.

| # | chunk, ¶ | English as built | block / Bull English | Latin | class / judgment |
|---|---|---|---|---|---|
| 1 | c1 ¶ 2 | *we confirm by apostolic authority* | Bull: *we confirm by apostolic authority, and fortify…* | sermon omits *vobis* (*auctoritate apostolica confirmamus*) | V, keep; **not in Notes** (D4) |
| 2 | c1 ¶ 2 | *Finished the year of probation … promising always to observe this life and the Rule* | *… promising always this life and the Rule to observe*-order | *vitam istam et Regulam semper* vs *vitam istam semper et Regulam* | V, keep (in Notes) |
| 3 | c1 ¶ 4 | *I admonish and exhort all my Friars in the Lord Jesus Christ, that they beware of all pride* | c10: *But I admonish and exhort in the Lord Jesus Christ, that the Friars beware of all pride* | *Admoneo … omnes Fratres meos* | V, keep (in Notes) |
| 4 | c1 ¶ 7 | *And let them pray for the dead* | — | *Et orent* | V, keep (in Notes) |
| 5 | c1 ¶ 8 | *Let them attend, that above all things they ought to desire to have the Spirit of the Lord* | identical (lemma and block) | the script's NON-RULE is the worn `Attendaot` | **PASS in substance**; **not in Notes** (D4) |
| 6 | c1 ¶ 9 | *I counsel, admonish and exhort my Friars in the Lord Jesus Christ that, when they go through the world, they do not quarrel, but let them be mild …* | *But I counsel, admonish and exhort …* | *Consulo, moneo*, no *vero*; *sed sint mites* | V, keep (in Notes) |
| 7 | c1 ¶ 11 | *Let them ask leave for it from their own **provincial** Ministers* | *… from the provincial Ministers* | *a suis Ministris* (no *provincialibus*) | **D2: avoidable drift** (below) |
| 8 | c1 ¶ 12 | *that to none, by rash daring, let it be lawful to contravene this Rule* | Bull: *To none … let it be lawful to … contravene it by rash daring* | reordered Bull, *huic Regulae* | V, keep (in Notes) |
| 9 | c1 ¶ 15 | *The Rule and life of the Friars Minor is this, namely to observe the holy Gospel of our Lord Jesus Christ* | block with *is this, namely* | split by a page marker; *Regula* | V (script artefact of the p. 442 marker), keep (in Notes) |
| 10 | c1 ¶ 16 | *by themselves or by an interposed person* | identical | NON-RULE by the comma | **PASS in substance**; not in Notes (D4) |
| 11 | c1 ¶ 17 | *But as pilgrims and strangers …* / *Nor ought they to be ashamed …* / *But let them go for alms with confidence* | block clauses with *But* / *Nor* | *Sed tanquam*, *Non oportet*, *se pauperem fecit* | V, keep (first two in Notes; **`Sed vadant` not**, D4) |
| 12 | c1 ¶ 18 | *Whom they shall have seen clothed in soft and coloured clothing* | *whom they see clothed …* | *viderint* | V, keep (in Notes) |
| 13 | c1 ¶ 18 | *This is that loftiness of most high poverty, which has established you, most dear Friars* | block | *quae, vos carissimos Fratres* | V, keep (in Notes) |
| 14 | c1 ¶ 18 | *But let each one judge and despise himself* | *but rather let each …* | no *magis* | V, keep (in Notes) |
| 15 | c1 ¶ 21 | *I admonish and exhort that in the preaching, which the Friars make, let their words be chaste and examined* | c7-9: *I admonish also and exhort the same Friars that in the preaching which they make let their words be examined and chaste* | sermon's order, no *quoque* | V, keep (in Notes); the English reorders as the Latin does |
| 16 | c1 ¶ 22 | *to the utility and to the edification of the people* | *to the utility and edification of the people* | *ad … ad* | V, keep (in Notes) |
| 17–29 | c2 ¶¶ 23, 24, 25 ×4, 26, 27 ×3, 29 ×2, 32, 33, 36 ×2, 38 ×2 | each lifts the block's runs around the sermon's changed word (*eis*, *Domini*, *voluntarie*, *debent*, *non sint*, *his soul*, *Nor*) | blocks of Capp. II, III, V, X, VIII, IV | genuine differences | V, keep; **all are in the chunk-2 Notes list** |
| 30 | c2 ¶ 34 | *admonish and exhort my Friars in the Lord Jesus Christ* | c3: *But I counsel, admonish and exhort my Friars in the Lord Jesus Christ* | *Moneo et exhortor fratres meos in Domino Iesu Christo* | PASSES the script; **D3** (below) |

**Exceptions to list: 13 VARIANT + the 23 Rule-bearing NON-RULE = every row above except PASS-in-substance rows 5, 10 and the PASS row of ¶ 34; no FAIL.** Avoidable drift: **1 (D2)**; judgment: **1 (D3)**; 4 sites missing from chunk 1's Notes list (D4: ¶ 2 *auctoritate apostolica*, ¶ 8, ¶ 16, ¶ 17 *Sed vadant*). Chunk 2's statement "No guillemeted Rule quotation escapes the script" holds.

**D2 — c1 ¶ 11.** The Latin is *Petant inde licentiam a suis Ministris*; the English adds *provincial*, which the block has (*a Ministris provincialibus*) but the sermon's Latin does not. That is an over-lift: the register (505) already gives bare *Ministri* as "Ministers" in the next quotation of the same ¶ (*Ministri vero nullis eundi licentiam tribuant* → "But let the Ministers grant to none leave of going"). Fix: *from their own Ministers* (one word out; the rest of the run is the block's).

**D3 — c2 ¶ 34 *Moneo et exhortor* (rendered without "I").** Facts: the block (Cap. III) reads *Consulo vero, moneo et exhortor Fratres meos …* = "But I counsel, admonish and exhort my Friars in the Lord Jesus Christ"; the sermon quotes from *moneo*; the built English « admonish and exhort my Friars in the Lord Jesus Christ » is a substring of the block English (the "I" and "counsel," fall outside it), which is why the script passes it. **Is it grammatical?** Yes, as a bare predicate after "there:" (the next quotation, « when they go through the world, they do not quarrel … », is a clause fragment in the same way). **Is it the right call?** No. (1) It is the only site in the work that drops the subject: chunk 1 renders the identical *Moneo et exhortor* three times with "I" (¶ 4 *Admoneo et exhortor*, ¶ 19 « I admonish and exhort », ¶ 21 « I admonish and exhort that in the preaching… »), and ¶ 19's is the c10 block's own "I admonish and exhort". (2) The Latin verbs are first-person; "I" is the block's own word and the sermon's. (3) The rule (494) is one translation, not the longest substring: a quotation that begins mid-clause borrows the sub-runs. Recommended: « I admonish and exhort my Friars in the Lord Jesus Christ », listed in Notes as a lifted-with-ellipsis exception (block: "I counsel, admonish and exhort"; *counsel* dropped because the quotation begins at *moneo*). The script will then print one VARIANT-like row for it (the English is no longer a block substring); the Notes sentence of chunk 2 about dropping "I" is rewritten. (b) keep as built. ⭐ **(a)** (item 530).

## PASS 6 — register: rulings 430, 505, 526

*Religio* → "this religious order" / "the Order" (c2 ¶ 36; c1 echoes of Cap. VIII), *Ministri provinciales* "provincial Ministers", *Minister generalis* "general Minister", *Custodes* "Custodians", *Guardiani* "Guardians", *Capitulum generale* "general Chapter", "convents of nuns", "Friars Minor"; grep of both English sections finds no "Religion", "Provincial Ministers", "Minister General" and no sandal / Chapter-of-Pentecost term out of line with the 499 rows (430 *Religio* by sense holds). The 526 provisional rows read as built (*communicabilitas* "ability to share", *pronitas* "readiness"/"proneness", *infatigabilitas* "unwearying constancy", *auctoritas/subauctoritas*, *poenitudo* "remorse", *amoris plenitudo*, *lex fomitis*, *Philosophus*, *asinare*): sound and used consistently in the two chunks. Item 537 ratifies them.

## PASS 7 — one translation, one home; open corpus

Grep of `~/open-corpus` and `~/patrologia` for *Sermo super Regulam*: no other host. The only address will be `bonaventure.wrootpress.com/sermo-super-regulam/…`. The Rule quotations lift the Opusc. XVI block English (494: link to the chunk, never re-translate a chapter; no chapter is re-translated here). `robots.txt` generic; no attribution label (520). The export manifest regenerates with the build. Nothing to change.

## PASS 8 — ledger three-step (ruling 282), re-run

`build-citations.py` (python3.11) → `build-authorities.py` → `build-index-json.py`: "printed slips (r.57 C2): 64 annotated, 0 stale"; 2,028 chunks cited, **12,124 backlinks** (+20). **`git status`: `M index/authorities.tsv` only** (+41, 0 removed; all `bon-sermo-*`: Augustine *de Trinitate*, *de Civitate Dei*, *Retractationes*; Gregory *Moralia*, *Homiliae in Ezechielem*; Bernard; Aristotle *Topica*/*Ethica*/*de Anima*; the Glosses; Averroes *in Physicam*; Peter Comestor; Origen; Rabanus; Peter Lombard). Six sampled rows against body and note (p438-4 Augustine *de Trin.* from *Augustinus duodecimo de Trinitate*; p440-10 Jerome *same-passage*; p442-2 Origen; p443-8 Lombard; p439-10; p441-7): all read correctly; no J-item. Restored; the patch is in scratch. `citations.tsv` did not move. **Scripture and Rule cross-references:** `bon-sermo` rows: chunk 1 A 44 / B 10 / C 8, chunk 2 A 45 / B 11 / C 3; no false edges seen, **no new `CROSSREF_SLIPS`**; p. 438 n. 1 `Prolegomena c. I. § 17` binds to nothing (no Prolegomena chunk).

## PASS 9 — the corrigendum (p. 446 n. 4) and the slip (p. 438 n. 1): shapes (rulings 420, 507, 523)

**p. 446 n. 4.** Plate (right block, line 3): `Vide ibid. v. 11.` (read at 0.75× and by the builder). Corrigenda t. VIII p. 758: `446 nota 4. pro ibid. V. 11. lege ibid. V. 22.` Built: the Latin carries `v. 22`, the English `See ibid. v. 22[^tr-corrigenda-p446]`, and `[^tr-corrigenda-p446]` is "Translator's note: Printed (p. 446 n. 4, the right block, line 3): *Vide ibid. v. 11.* The Corrigenda … read … The Latin carries the corrected *v. 22*; the printed *v. 11* stands in the third line of the right block." That is word for word the shape of `tr-corrigenda-p338` (ruling 420) and the rewrite of `tr-corrigenda-p432` (507): token replaced, printed reading recorded, marker in the English. **PASS.** (Exod. 18:22 is the verse the note's parenthesis says it is.)

**p. 438 n. 1.** Plate `De hoc vide Prolegomena c. I. § 17.` as built in Latin and English; the Notes record the slip (the matter is in c. II § 7, p. LXXIII, scouting sheet § Decisions 7) and do not emend. No corrigendum row exists for p. 438 (p. 758 prints none for XVII), so there is no `tr-` note and none is wanted: the 420 class "slips kept as printed and recorded" (Notes only, as the p. 419 `[?]` and the p. 338 n. 12 `3, 11` printed reading). The ledger does not bind it. **PASS.** Item 534 ratifies both.

## PASS 10 — the unresolved QA row

`citation-qa-report.md` lists `bon-sermo-n23-41 | latin_body | ibid` (and `bon-sermo-n1-22 | apparatus:p442-1 | ibid.`) among the standing unresolvable `ibid.` / `loc. cit.` rows (about 220 rows across the corpus). The chunk-2 row is the Latin adverb *ibidem* of the sermon's formula "in the same chapter of the Rule" (¶¶ 23–25, 37) or the back-reference to a Scripture book that has no target (¶ 35 *Ibidem dicitur, quod Salomon …*, the resolved neighbour binds to 3 Reg. 6); neither is a false edge. Retiring through `CROSSREF_SLIPS` is for false edges (the c2b p402-9 / c4b p417-3 class), not for an honest "no target". **Propose KEEP** (535). (The chunk-1 row, `cfr. ibid. c. 1. n. 3`, points at the preceding Opusc. XVI c. 1 n. 3; resolving it is a tool matter, out of scope.)

## PASS 11 — registry

**`VOL8_WORKS` (`site/scripts/build-progress.mjs`, ends at the `expositio-regulae` row, l. 229): no `sermo-super-regulam` row** (build prints the warning). Proposed row (item 536): `{ slug: "sermo-super-regulam", title: "Sermon on the Rule of the Friars Minor", first: 438, last: 448, complete: true, classis: CLASSIS_II }, // Vol VIII rulings 517-527; complete: true at the work-close gate (item 536, 2026-12-07)`; then `node scripts/build-progress.mjs` (warning gone, Tome VIII 443 / 676). Classis II stays incomplete.

## DOCKET: items 528–541 (each answerable in one word; ⭐ = recommendation)

### A. Defects (528–533)

**528. D1: one worn-type rule, 501 uniform (Pass 3).** Bounded ≤ 2× re-read of pp. 438–448 (11 leaves): Latin body, La apparatus, marginalia; start from the two "left sound" lists; restore decisive non-words as printed, listed "(so printed)" with the sound reading (known candidates: `quatnor` p. 440, `secnndae` and `snbdito` p. 445, `snnt` and `virtntibus` p. 447, p. 446 margin `doplex` / `Primnm`, p. 448 n. 6 `cfr`); replace chunk 2's 3–5× sentence by the 501 sentence; one marginalia rule in both chunks; chunk 1's Notes gain the worn-H sentence; English unchanged. Then `validate-chunk` ×2, apparatus and census checks, `build-content`, `tsc`, `rule-concordance.py check` ×2. Cost ≈ 0.12–0.17M Sonnet, no API; 538 waits. *Options:* (a) as above; (b) leave as built (the chunks' own listed "sound" readings stand; not recommended: the two chunks differ in the marginalia and chunk 2 carries a stricter test than 501); (c) restore only the five sites named here, no re-read. ⭐ **(a).**

**529. D2: c1 ¶ 11 English *their own provincial Ministers* → *their own Ministers*.** One word; La unchanged; chunk 1 Notes line for ¶ 11 amended ("*Ministris* without *provincialibus*; the English does not add it"). *Options:* (a) as above; (b) leave. ⭐ **(a).**

**530. D3: c2 ¶ 34 English → « I admonish and exhort my Friars in the Lord Jesus Christ ».** Listed as an exception (block "I counsel, admonish and exhort"); chunk 2's Notes decision sentence rewritten. *Options:* (a) restore "I"; (b) keep as built. ⭐ **(a).**

**531. D4: Notes exception lists completed.** Chunk 1 gains ¶ 2 *auctoritate apostolica confirmamus* (*vobis* omitted), ¶ 8 (NON-RULE only because of the worn *Attendaot*; English = block), ¶ 16 *per se vel per interpositam personam* and ¶ 17 *Sed vadant …* (English = block / lemma, the script's NON-RULE a comma and a *Sed*); the "7" count is corrected to 10; chunk 2's ¶ 34 line per 530. No English change beyond 529–530. *Options:* (a) as above; (b) leave. ⭐ **(a).**

**532. D5: site config `divisions` for `sermo-super-regulam`.** Add `2:` so the built tree no longer says "Opusculum 2": `1: "Nn. 1–22", 2: "Nn. 23–41"` (the chunk titles repeat the numerals; the group labels name the two halves of one sermon). A full `site/out` build is checked before the Vol VIII close. *Options:* (a) as above; (b) set chunk 2 `division: 1` so one group holds both (touches a chunk; not recommended); (c) leave. ⭐ **(a).**

**533. Commit `index/authorities.tsv` (+41 `bon-sermo-*` rows).** The per-chunk pair never writes it (ruling 282). Commit after 528's re-run (a restoration may change a few rows' text; the gate counted before it). *Options:* (a) commit; (b) leave out. ⭐ **(a).**

### B. Ratifications and records (534–537)

**534. The p. 446 n. 4 corrigendum (`v. 11` → `v. 22`, applied, `tr-corrigenda-p446`) and the p. 438 n. 1 slip (recorded, not emended) ratified as built**, shapes of rulings 420 / 507 / 523. *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

**535. The unresolved QA row (`bon-sermo-n23-41 | latin_body | ibid`).** (a) keep, a standing unresolvable class, no tool change; (b) retire via a `CROSSREF_SLIPS` entry (slips 64 → 65). ⭐ **(a).**

**536. `VOL8_WORKS`: add the `sermo-super-regulam` row, `complete: true`, pp. 438–448, Classis II (stays incomplete).** The line is in Pass 11. *Options:* (a) add with `complete: true`; (b) `complete: false`. ⭐ **(a).**

**537. Register rows of 526 ratified as built** (Pass 6), binding on Opusc. XVIII–XXIV. *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

### C. Plates, close (538–539)

**538. Plate cleanup: delete pp. 438–448, KEEP p-449.** Exactly **11 files, 23.6 MB** (23,600,902 bytes), gitignored and regenerable (`extract-pages.py`, PDF = printed + 132): `raw/vision/vol8/p-438.png` through `p-448.png`, every page, none skipped. **Keep `p-449.png`** (1.7 MB; Opusc. XVIII starts there). Wilson runs it by hand, **after item 528 is applied** (its re-read needs the plates):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-4{38..48}.png 2>&1 | wc -l   # expect 11
rm ~/bonaventure-sentences/raw/vision/vol8/p-4{38..48}.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-449.png                      # expect 1
```
(zsh brace ranges; p-330, p-580–583, p-678/679, p-758 and `plate-lignum-vitae.png` are not touched.) *Options:* (a) delete after the apply; (b) keep all. ⭐ **(a).**

**539. Close Opusc. XVII on the record.** The apply: chunks 528 / 529 / 530 / 531 (Latin, English, Notes); site config 532 and registry 536; ledger three-step → diff (only `authorities.tsv` should move) → commit 533; plates 538; then the suite (apparatus, census, `validate-chunk` ×2, `check-live-flags` (the two printed `[?]` lines only), `polish-style-scan`, `build-content`, `tsc`, `build-progress`) and `rule-concordance.py check` ×2 (expect 0 FAIL; ¶ 11 and ¶ 34 as listed). *Options:* (a) close after the apply; (b) hold. ⭐ **(a).**

### D. Next work and push (540–541: Wilson's own OK each, no ⭐)

**540. Opusc. XVIII (*Constitutiones generales Narbonenses*, pp. 449–467): which model, and go?** No ⭐. 19 pp. (449 is a fresh leaf, `p-449.png` kept); a legislative text with its own apparatus, an editor's introductory note and probably per-rubric numbering, so a mini-pilot first: a scouting sheet (manifest, codices, rubric structure, the apparatus, the chunk plan and its decisions) before any chunk. Rough burn on the Opusc. XVII curve (≈ 1.15M for 11 pp. = 0.10M a page, scouting + chunks + gate + apply): **≈ 1.7–2.1M for the whole work, to be restated in the scouting sheet** (hard stop 6: a volume run; state the figure and ask). Binding on it: the 505/526 register, the 501 worn-type rule at ≤ 2× from the first leaf (the lesson of D1: the builder's own "pixel-marginal" test must be ≤ 2×), one-translation-one-home (it quotes the Rule: link to the Opusc. XVI chunk, never re-translate a chapter; `tools/rule-concordance.py` exists), the ruling 494 concordance at the gate. *Options:* Sonnet go / hold / other model.

**541. ⛔ READY TO PUSH: Wilson's own OK, no ⭐.** Branch `master`; `git rev-list --count origin/master..master` = **42 unpushed commits** before this gate's two (**44 after them**), Opusc. XV's close through this gate. Merging is not deploying and a push never deploys this site (ruling 488 holds deploys to the Vol VIII close). `git push origin master` is a protected action; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* push / not yet.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. The defects are listed, not fixed. The ledger trio moved `index/authorities.tsv` (+41 rows); restored to HEAD (item 533 commits it). `site/src/data/*` (gitignored) was regenerated in place (38 books).

## SCRIPTS

No gate script was added to `tools/`. The checks are the existing tools: `python3 tools/rule-concordance.py check vol8/<chunk>.md --verbose` (and `lookup "<Latin>"`), `check-vol5-apparatus.py --volume vol8`, `check-vol5-census.py`, `validate-chunk.py`, `check-live-flags.py vol8`, `polish-style-scan.py --volume 8`, the three-step ledger. The plate crop helper (scratch only, `/private/tmp/claude-501/s/868124263538/scratchpad/crop.py`) is eight lines: `python3 crop.py <page> x0 y0 x1 y1 scale name` = open `raw/vision/vol8/p-<page>.png`, grey, crop, LANCZOS resize, save to the scratch directory (nothing added to `raw/vision/`). Page geometry at 300 dpi (2130 x 3317): body top rows ~150–1750, footer ~1750–3250, gutter 954–1172 by leaf.

## SUITE AT THE GATE (2026-12-07)

Apparatus vol8 91 chunks / 4,588 entries (sermo 61 + 38) · census 91 / 91, 282 runovers, "Rosters agree" · `validate-chunk` 2 × 1 / 0 failed · live `[?]` 2 lines (the printed `[?]` of p. 419 n. 11) · polish-style CLEAN (91) · `build-content` 38 books, 2,551 / 2,551 · `tsc` 0 · `build-progress` warns only for the absent row (Tome VIII 443 / 676) · ledger three-step: slips 64 / 0 stale, 12,124 backlinks, `authorities.tsv` +41 (restored) · rule concordance 153 fragments: 91 PASS / 0 FAIL / 13 VARIANT / 48 NON-RULE / 1 SHORT.


## APPLIED STATUS (2026-12-07, after Wilson's "approve all" = items 528-537 and 539 as their star recommendations)

| Item | Status |
|---|---|
| 528 D1 | APPLIED: pp. 438-448 re-read at <= 2x; chunk 1 +11 and chunk 2 +15 body forms restored as printed (plus 5 marginal readings, p. 446 L); chunk 2's 3-5x test replaced by 501's; marginalia on one rule; worn-H sentence in chunk 1; marginal sites listed sound; English unchanged |
| 529 D2 | APPLIED: c1 ¶ 11 "their own Ministers"; Notes line amended |
| 530 D3 | APPLIED: c2 ¶ 34 "I admonish and exhort my Friars ..."; listed exception; `LISTED_EXCEPTIONS` in `tools/rule-concordance.py` |
| 531 D4 | APPLIED: chunk 1 Notes list complete (¶¶ 2, 8, 16, 17; "ten" not "about seven"); concordance c1 72 = 33 PASS / 0 FAIL / 8 VARIANT / 31 NON-RULE, c2 81 = 57 / 0 / 6 / 17 / 1 SHORT |
| 532 D5 | APPLIED: `divisions` 1 "Nn. 1-22", 2 "Nn. 23-41"; no "Opusculum 2" in the built tree |
| 533 authorities | APPLIED: `index/authorities.tsv` +41 `bon-sermo` rows committed (`citations.tsv`, QA report unchanged) |
| 534 | RATIFIED: corrigendum p. 446 n. 4 and slip p. 438 n. 1 |
| 535 | RECORDED: the QA `ibid` row kept |
| 536 | APPLIED: `VOL8_WORKS` row, `complete: true`; build-progress warning gone (Tome VIII 443 / 676) |
| 537 | RATIFIED: register rows of 526 |
| 538 plates | APPROVED; deletion carried out separately by the coordinator (after 528) |
| 539 close | CLOSED 2026-12-07 |
| 540 Opusc. XVIII model / go | NOT approved, unanswered |
| 541 push | NOT approved, unanswered |

Suite after the apply: apparatus vol8 91 chunks / 4,588 entries · census 91 / 91, 282 runovers, "Rosters agree" · `validate-chunk` 2 x 1 / 0 failed · `check-live-flags` 2 lines (the printed `[?]` of p. 419 n. 11) · polish-style CLEAN (91) · `build-content` 38 books, 2,551 / 2,551 · `tsc` 0 · `build-progress` Tome VIII 443 / 676, no warning · ledger: slips 64 / 0 stale, 12,124 backlinks.
