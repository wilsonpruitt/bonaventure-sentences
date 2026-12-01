# Vol VIII — Opusc. VIII *De sex alis Seraphim* WORK-CLOSE GATE (ruling 218) — CLOSED (ruling 255)

**STATUS: CLOSED 2026-11-30 under ruling 255 — Wilson "Approve all"; rulings 233–255 applied (§ RULINGS APPLIED at the end).** Gate record: the gate changed nothing: no chunk text, no Notes, no tool, no site file, no scouting sheet. It re-ran the mandatory ledger pair, and the output is byte-identical. It found **two mechanical defects**, which are listed and not fixed: a convention gap (`bon-alis-c5-6` renders a same-sentence *suavis / dulcedo* pair "suave" but carries no `tr-suavitas`, item 243) and a false sentence in `bon-alis-c5-6`'s own `## Notes` (item 247). Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the 5 chunks of pp. 131–151.** `bon-alis-c1-2` (131–136: display stack, unanchored `PROLOGUS.`, Capp. I–II; `406e51d`) · `bon-alis-c3-4` (136–140, Capp. III–IV; `8f6fac5`) · `bon-alis-c5-6` (140–147, Capp. V–VI; `f580744`) · `bon-alis-c7` (147–151, Cap. VII, `paragraphs: "1-15"`; `0f2176b`) · `bon-alis-add` (151, the *tabula*, `attribution: tabula`; `ae80c46`). That is **183 numbered apparatus entries (44 + 41 + 59 + 32 + 7) + 2 translator's notes** (`tr-headings` in c1-2, `tr-vacare` in c5-6), zero `[?]`. Also in scope: the registry wiring (`WORKS["sex-alis-seraphim"]` divisions 1–5, `UNNUMBERED_ADDITAMENTUM`, `KNOWN_TOTALS_VOL8` 131–151), the new `tabula` attribution value, and the `VOL8_WORKS` row the work still owes (item 253).

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–232 (`vol8-pilot-setup.md`), so this docket is numbered **233–255**. The J-list runs to J-28, so new resolver cases are numbered from **J-29**.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **36 chunks, 1,409 entries, all checks passed**. This work: c1-2 44 · c3-4 41 · c5-6 59 · c7 32 · add 7 = **183**, La = En in each, matching `KNOWN_TOTALS_VOL8` 131–151 and the scouting's plate count |
| `check-vol5-census.py` | vol8 **36 / 36 in ledger; 96 runovers (84 gutter, 12 page); 33 positive / 3 negative; "Rosters agree"**. This work's share is **5 gutter runovers + 1 negative line**: `p.131 n.3` (c1-2) · `p.137 n.10`, `p.140 n.5` (c3-4) · `p.146 n.5` (c5-6) · c7 `-` · `p.151 n.1` (add) = `vol8-runover-ledger.tsv` lines 54–58, matching each chunk's Notes |
| `validate-chunk.py vol8/bon-alis-*.md` (each) | **5 checked, 0 failed** |
| `check-live-flags.py vol8` | 36 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN** (36 files) |
| `cd site && npx tsc --noEmit` | **clean** (exit 0) |

### Marker pairing, ¶ sequences, display lines (gate script, every chunk)

- **Each numbered def has exactly one Latin marker and one English marker, and the order is the same in both languages and the same as the defs: c1-2 44 = 44, c3-4 41 = 41, c5-6 59 = 59, c7 32 = 32, add 7 = 7.** No duplicate, orphan or undefined marker. Every numbered def carries `**La.**` and `**En.**`. The two `tr-` notes stand in the English only (c1-2 `tr-headings` on "Chapter I.", c5-6 `tr-vacare` at Cap. V ¶ 2), each with one marker and one def.
- **¶ numerals, Latin = English:** Prologus unnumbered · Cap. I **1–4** · II **1–17** (c1-2) · III **1–9** · IV **1–10** (c3-4) · V **1–9** · VI **1–20** (c5-6) · VII **1–15** (c7, as `paragraphs: "1-15"` declares). No `paragraphs:` field on the three two-run chunks, correctly (ruling 112's form; J-18 / J-27 queued). The *tabula* is unnumbered: **42 list items in each language** (L 22 / R 20 on the plate, the builder's re-count).
- **Paragraph blocks Latin = English** (25 · 22 · 29 · 17 · 2 = 95 / 95). **Headings Latin = English (12 / 12):** the display stack ×2 (`Opusculum VIII.` / "On the Six Wings of the Seraph"), `Prologus.` → "Prologue.", seven `Capitulum N. *subtitle.*` → "Chapter N. *subtitle.*", `Additamentum[^p151-1].` (anchored) and `Explicit opusculum cum tabula.` → "Here ends the little work, with the table." (ruling 221 verbatim).
- **Page comments are identical in both languages and equal to `printed_pages:`** in every chunk (131–136 · 136–140 · 140–147 · 147–151 · 151).

### Per-page note runs (built files): every run contiguous, no id in two chunks

c1-2: 131 1–6 · 132 1–12 · 133 1–7 · 134 1–8 · 135 1–8 · **136 1–3** · c3-4: **136 4–7** · 137 1–14 · 138 1–6 · 139 1–11 · **140 1–6** · c5-6: **140 7–9** · 141 1–9 · 142 1–9 · 143 1–7 · 144 1–9 · 145 1–9 · 146 1–7 · **147 1–6** · c7: **147 7–8** · 148 1–12 · 149 1–10 · 150 1–8 · **151 none** · add: **151 1–7**.

### The seams, re-derived by anchor in the built files (marker order against the in-column headings)

| seam | outgoing / incoming (by body anchor) | finding |
|---|---|---|
| **p. 136** (Cap. II → III; c1-2 → c3-4) | c1-2 nn. 1–3 (Cap. II ¶¶ 16–17, above `Capitulum III.`) / c3-4 nn. 4–7 (Cap. III ¶¶ 1–4) | ✓ **3 / 4**. The running head `CAP. III.` stands over Cap. II ¶¶ 16–17; the split follows the in-column heading |
| **p. 140** (Cap. IV → V; c3-4 → c5-6) | c3-4 nn. 1–6 (Cap. IV ¶¶ 8–10) / c5-6 nn. 7–9 (Cap. V ¶¶ 1–2) | ✓ **6 / 3**. `KNOWN_TOTALS_VOL8[140]` = 9, entered whole. n. 5 runs over the gutter (c3-4's) |
| **p. 142** (Cap. V → VI, inside c5-6) | Latin order: `Capitulum V` … nn. 1–5 · `Capitulum VI` · nn. 6–9 | ✓ **5 / 4** inside one chunk; nothing turns on it |
| **p. 147** (Cap. VI → VII; c5-6 → c7) | c5-6 nn. 1–6 (Cap. VI ¶¶ 18–20) / c7 nn. 7–8 (Cap. VII ¶¶ 1–2) | ✓ **6 / 2**. n. 6 (*cum inscriptio capitulorum in originali defuerit*) rendered in full in c5-6 |
| **p. 151** (Cap. VII → Additamentum; c7 → add) | c7: Cap. VII ¶ 15's last four lines per column carry **no superscript** / add nn. 1–7 (n. 1 on `ADDITAMENTUM¹`) | ✓ **0 / 7** (p. 124's case). p. 151 sits in c7's `printed_pages` with no entry |
| p. 131, 133, 138 (inside chunks) | 131 Prologus 2 / Cap. I 4 · 133 Cap. I 2 / Cap. II 5 · 138 Cap. III 0 / Cap. IV 6 | ✓ as each builder recorded |
| p. 151 → 152 | `EXPLICIT OPUSCULUM CUM TABULA.`; p. 152 opens `OPUSCULUM IX.` / `OFFICIUM DE PASSIONE DOMINI¹` | ✓ The work closes at p. 151 |

## PASS 2 — register census across all five chunks: **COUNTED, NOT SAMPLED** (items 233–243)

Method: a session script (not committed) counted each row over the Latin body plus each def's **La.** against the English body plus each **En.**, markers stripped and line-end hyphens joined, per chunk. Every mismatch was located and read. Figures are body + apparatus.

**Ruling 231's provisional rows (item 233): every one counted, in every chunk.**

| row | Latin (add · c1-2 · c3-4 · c5-6 · c7) | English | finding |
|---|---|---|---|
| ***rector* → "ruler"** (r. 226) | 1 · 2 · 5 · 17 · 1 = 26 | ruler 1 · 2 · 5 · 17 · 1 = 26 | conform at every site, incl. Ecclus. 32:1 *Rectorem te posuerunt?* "Have they made thee ruler?" and Ecclus. 10:2. *regere* "rule"; *gubernare / gubernatio* "govern / government" kept apart |
| ***regimen* → "governance"** | 0 · 4 · 0 · 3 · 1 | governance 0 · 4 · 0 · 3 · 1 | conform |
| ***subesse / coesse / praeesse*** (r. 227) | *praeesse* 1 · 8 · 0 · 3 · 2; *subesse* 3 · 2 · 0 · 2 · 0; *coesse* 1 | "to be over" / "over whom he is" / "are over souls" at all 14; "to be under" 7; "to be with" 1 | conform. c5-6's three (*eos quibus praeest* "those over whom he is", Gal. 4:17's gloss *non bono zelo praesunt vobis* "they are not over you", *propter alios, quibus praeest*) and c7's two (¶ 15) read. The table's rubric 1 *socialiter vivere* "to live sociably" is not *coesse* and is rendered for itself. **Wis. 6:6 *his qui praesunt*: item 235** |
| ***magisterium* → "mastership"** | 2 · 4 · 0 · 0 · 0 | 2 · 4 · 0 · 0 · 0 | conform |
| ***zelator* → "zealot"**; *zelus iustitiae* "zeal for justice" | 2 (c1-2) | 2 | conform |
| ***pontifex* → "pontiff"** (r. 230) | 0 · 1 · 1 · 3 · 0 | 0 · 1 · 1 · 3 · 0 (+ c7 p. 148 n. 6 *Commune Pont.* → "Common of Pontiffs", the Breviary's title) | conform. "the supreme Pontiff of all" (Cap. I ¶ 3); Exod. 28 "the pontiff" ×3 (c5-6). **Heb. 4:15 "a Pontiff" (c3-4): item 236** |
| ***vicarius Dei / Christi*** lowercase | 3 · 2 | vicar 3 · 2 | conform; capitals only sentence-initially |
| ***continentia*** (r. 228) | 0 · 1 · 0 · 2 · 0 | "bearing" 1 (¶ 8) + p. 144 n. 3; "continence" 2 | ¶ 8 conforms. **The two vow sites (c1-2 Cap. II ¶ 7, c5-6 Cap. VI ¶ 6) take "continence": item 238** |
| ***conversatio*** (rr. 116, 118) | 0 · 3 · 3 · 2 · 1 | conduct 3 · 3 · 4 · 1; converse 2 (c7) | conform; c5-6's +2 "conduct" are *conversando* and *se gerere*-type verbs ("so conduct himself"). 1 Tim. 3:15 and Deut. 1:13 take "conduct" (ruling 175's test, the scouting's row). **Wis. 8:16 "Her converse": item 239** |
| ***excessus*** two senses | 1 · 1 · 0 · 0 · 1 | "excesses" 2 (rubric 11, Cap. I ¶ 3) · "transports" 1 (Cap. VII ¶ 10) | conform |
| *Religio* capital / *religio* lowercase as printed | cap 3+1 · 8 · 0 · 5 · 0 / lc 0 · 1 · 2 · 0 · 3 | Religion 3+2 · 8 · 0 · 5 · 0 / religion 0 · 1 · 2 · 0 · 3 | conform (add's En. +1 is p. 151 n. 2 quoting the lemma) |
| *exemplaritas vitae* / *exemplaris* | c5-6, title | "exemplariness of life" / "exemplary" | conform |
| *rationale iudicii*, rows, stones, *palaestra*, *iubilus*, *absorptio spiritus*, *officium divinum*, *hora tertia*, *falsi fratres*, *Seraph ecclesiasticus* | as tabled | as tabled | conform at every site |
| the seven chapter titles | 7 | as Pass 1 | conform |
| builder-banked: *habilitatio profectus spiritualis* "fitting-out for spiritual progress" (c1-2 ¶¶ 7, 11 + p. 135 n. 2); *principes* "princes" (Deut. 1:13, Esther 16:6, c7) | 1 · 0 · 1 · 0+… · 1 | prince(s) | conform; Deut. 1:13 is item 237 |

**Governed rows and ratified corpus rules (item 234): all conform.** *pietas* → piety 10 / 10 (c3-4 6, c5-6 2+1, c7 2, c1-2 app. 1) · *honestas* → decency 5 / 5 (r. 200) · *observantia* → observance 14 / 15: the +1 is p. 134's ***obervantiae*** (so printed; the regex misses the misprint) · *caritas / dilectio* (r. 27) · *devotio* (r. 63) · *quies* "rest" (c1-2, c3-4; *quiete vivere* "living quietly") · *vacare* 2 / `tr-vacare` · ***lux* 5 → "light"; *lumen* 0** (ruling 86 not reached) · *ratio* "reason" / *rationem reddere* "render an account"; no exemplar *ratio* (r. 41 not reached) · I Cor. 11:31 *diiudicaremus* keeps the Douay "judge ourselves" (quoted as a verse; recorded by c5-6 as borderline; the body's *diiudicare* is "adjudge" at the other sites).

**Same-sentence *suav- / dulc-* pairs (rulings 58, 140, 174), counted by script over every Latin sentence: exactly two.** (i) c1-2 Cap. II ¶ 4, Judg. 9:11 *dulcedinem meam fructusque suavissimos* → Douay "my sweetness, and my delicious fruits" (**ruling 229**, applied). (ii) c5-6 Cap. V ¶ 6, *Ipse amor … suavior sentitur …; … dignationis dulcedo sapidius amatur; Psalmus: Dulcis et rectus Dominus …* (one period, semicolons only) → "felt as more **suave**" / "sweetness" (ruling 58 applied). **The chunk carries no `tr-suavitas`; item 243.** c7's Wis. 7:22–23 *Suavis* "Sweet" and Ecclus. 45:20 *odorem suavitatis* "odour of sweetness" are lone, quoted verses; c7 has no pair.

**The table's 42 rubrics against the body's English (item 241).** Every rubric was read against the body chunks' English for the same Latin: mastership (2, 3) · to be under / to be over (1–3) · "the zeal of the ruler" (8) · Religion capital (5, 7, 10) · "false brethren", "removed" (10) · "excesses" (11) · "the infirm in body / those infirm in mind" (12, 14) · "slow progress … slowness" (16) · "impetuosity" (18) · "exemplary of life", "maturity" (21, 23) · "is weighed" (*attenditur*, 22, 26) · "outward discipline", "outward business" (28, 30) · "keep the mean" (32) · "flatterers and detractors" (35) · "common, special and assiduous" devotion (37) · "the Divine Office" (38) · "the memory of God" (40) · "covers head and feet, or flies" (42, *volet* read at 4× by the builder). **All agree.** Rubrics 28 and 30 *se habere* "bear himself" is a verb and does not touch ruling 228's noun "bearing". **Rubric 19 is item 240.**

**The `tr-` notes (item 242).** `tr-headings` (c1-2, on "Chapter I.") states ruling 225 exactly: the division and titles are the editions'; the Munich codex and ed. 1 (Strasbourg **1495**) have no chapter division; the Vatican and later editions print eight inscriptions, which Quaracchi re-cut into seven by joining the Vatican's first two into Chapter I (p. 151 n. 1, read: *distinguunt enim minus apte nostrum primum capitulum … in duo brevia capitula*); p. 147 n. 6 quoted. It stands once, on c1-2 only, and no other chunk repeats it. `tr-vacare` (c5-6) covers **two** sites (Cap. V ¶ 2 "give himself over to", Cap. VI ¶ 13 "be free for"), names both, says never "rest", and follows the PE ruling's form; the scouting counted one site. No other `vaca-` word stands in the work (counted).

**Italics (tracked, not verified):** italics are the editor's call (the Opusc. III item 99 rule). There is no pass.

## PASS 3 — plate re-reads: **ALL SIX "SO PRINTED" SITES CONFIRMED**

These were read on `raw/vision/vol8/p-NNN.png` (300 dpi). Each site was located through the PDF text layer's word boxes (`pdftotext -bbox`, PDF page = printed + 132, scale 2130 / 511) and cropped (1–3×) in the session scratchpad. No full leaf was sent.

| site | plate | chunk |
|---|---|---|
| p. 131 n. 3 | **⁸ Vers. 13. 14. Vulgata: Haec tibi scribo, sperans, me ad …** ✓ (both *3* and *4* clean; the words quoted are 1 Tim. 3:14–15) | as printed, "Verses 13–14 (so printed; the verses quoted are 14–15)" ✓ → item 245 |
| p. 133 Cap. II ¶ 4, Judg. 9:11 | ***… fructusque suavissimos et irc, ut inter cetera ligna pro-*** ✓ (the *e* of the *et* before it has its eye; the *c* of *irc* has none) | as printed ✓ |
| p. 134 Cap. II ¶ 9 | **ut regulares obervantiae, maxime** ✓ (no *s*) | as printed ✓ |
| p. 138 Cap. III ¶ 9, Ezech. 34:4 | ***(im)perastis eis ct cum potentia.*** ✓ (2×: *eis* shows the eye; *ct* does not) | as printed ✓ |
| p. 143 n. 5 | **… — Locus seq. cst Matth. 18, 6.** ✓ | as printed ✓ |
| p. 145 Cap. VI ¶ 12, John 12:6 | ***et loculos habebat ct ca quae mit-*** — at 3× both letters are **full-weight *c* shapes**, not thinned *e*'s: the *e* of *habebat* and of *quae* in the same line, of the same weight, show closed eyes | as printed ✓ → the builder's doubt (faint inking) is answered: two eyeless sorts, item 244 |

**The two least-certain marginalia, p. 148 R (verso, clipped at the scan's right edge), re-read at 3×:** *Petend[…]* / *pro se t[…]* — the plate shows **Petend** + a clipped stroke, **pro se t** + a clipped stroke; ¶ 3 beside it asks three things for the ruler himself (*informetur … adiuvetur … conservetur*), then *Et pro s[ub]ditis*, so the sense gives ***Petend[a] pro se t[ria]***. *Officii d[ivi]ni institu[…]di 5 cau[s…]* — the plate's lines are **Officii d** | **ni institu** | **di 5 cau:** | **Prima.**; the line break falls after *institu*, so the word is ***institu[en]-|di*** and the last ***cau[sae]*** (¶ 5 *quinque de causis*; rubric 38 *Quinque causae*). Item 246.

## PASS 4 — ledger: `build-citations.py` → `build-index-json.py` (the mandatory pair)

| | result |
|---|---|
| ledger | **51,528 records**, of which **312 are this work's** (c1-2 52 · c3-4 66 · c5-6 105 · c7 89 · add 0). The re-run output is **byte-identical** to the committed `index/citations.tsv` (`git status` clean) |
| QA flags | **219**, of which **one is this work's**: `bon-alis-c5-6 apparatus:p145-9 II. Ioan. 8 — chapter 8 exceeds 2Ioan's 1` (item 250) |
| printed slips (r. 57 C2) | 24 annotated, 0 stale; anaphora unresolved 486; coordinate ibid. 530 / 418 / 112 |
| site data | crossref **1,969 chunks cited / 11,806 backlinks**; authorities 89 authors / 444 works / 20,712 citations; goto 2,496 chunks |

**Crossrefs read (4 rows):** p. 132 n. 12 *I. Sent. d. 2. q. 4.* → `bon-sent-I-d2-a1-q4` ✓ · p. 143 n. 2 *Hexaëm. collat. 14.* → `bon-hex-c14` ✓ · p. 146 n. 1 *Comment. in Lucam, c. 11. n. 72* → `bon-luc-c11-v33-41` ✓ · p. 133 n. 1 *Itinerar. mentis in Deum, prolog. n. 1. 2.* → `work:itinerarium` (J-25's class; the target is `bon-itin-prol`, item 251).

**Measured rows and absences (items 245, 248–251):**

| site | La. text | resolver | finding |
|---|---|---|---|
| c1-2 body Cap. I ¶ 1 + p. 131 n. 3 | *primae ad Timotheum tertio*⁸ / *Vers. 13. 14.* | `1Tim 3:13`, B, **no QA line, no slip annotation** | Quaracchi's slip (the verses quoted are 14–15), filed silently at 3:13. The `bon-sap-c5` slip pattern exactly (item 245) |
| p. 135 n. 2, p. 140 n. 3 | bare *Num. 7.* (= ¶ 7 above) | **no record** | ruling 151 / 232's watch holds; no false `Num 7` row (item 248) |
| p. 137 n. 2 | *Potius Matth. 25, 29 …; sed in **Luc. 19, 26.** et Matth. 13, 12. legitur …; Luc. 8, 18.* | `Matth 25:29`, `Matth 13:12`, `Luc 8:18` (A); ***Luc. 19, 26.* no record** | a missing link inside a note whose siblings bind (item 249) |
| p. 145 n. 9 | *sequitur II. Ioan. 8.* | `2Ioan 8`, C, **chapter-out-of-range (QA 219)** | 2 John v. 8, a one-chapter book; the print is right (item 250) |
| `bon-serm-s3` p. 561 n. 5 | *… in opusc. de Sex Alis Seraphim, c. 8* | only `Lev 6:12` (A); **no sex-alis record** | J-28's site makes no record, as the watch requires (item 251) |
| p. 149 n. 10 | *Num. 7, 89; 16, 43; 20, 6* | `Num 7:89` (A); the coordinates make no record | the coordinate-ibid class, as recorded at c7 |

---

## THE DOCKET: items 233–255 (each answerable in one word; ⭐ = recommendation)

### A. Register and translation (233–243)

**233. Ruling 231's provisional rows** (Pass 2, first table: *rector* "ruler" / *rector animarum* "ruler of souls" / *regere* "rule"; *regimen* "governance"; *subesse / coesse / praeesse* "to be under / to be with / to be over", *qui praesunt* "those who are over"; *magisterium* "mastership"; *zelator* "zealot"; *pastor / grex* shepherd / flock; *superior* "superior"; wing / feather; "the ecclesiastical Seraph"; the seven chapter titles; *exemplaritas vitae* "exemplariness of life"; *continentia* "bearing" (Cap. VI ¶ 8); *pontifex* "pontiff"; *vicarius* lowercase "vicar"; the rational of judgement / rows / stones; palaestra; jubilations / absorption of the spirit; the Divine Office / the third hour; dispense; false brethren; *excessus* "excesses" (fault) / "transports" (mental); the explicit), plus the builders' banked *habilitatio profectus spiritualis* "fitting-out for spiritual progress" and the table's *socialiter vivere* "to live sociably". Every row conforms at every site in all five chunks. ⭐ **Ratify all as the Opusc. VIII rows, binding the later Classis I works** (the ruling-89 / 116 / 145 / 171 / 200 form), with items 235–239 folded in as ruled.

**234. The governed rows and ratified corpus rules, and rulings 226–230 as applied** (Pass 2, second paragraph: piety 10 / 10, decency 5 / 5, observance (+1 = the misprint *obervantiae*), charity / dilection, devotion, rest, *vacare*, *lux* "light" with no *lumen*, *ratio*; the two same-sentence pairs, Judg. 9:11 under ruling 229 and Cap. V ¶ 6 "more suave" under ruling 58; I Cor. 11:31 *diiudicaremus* kept Douay). ⭐ **Record as checked; no edit.**

**235. Wis. 6:6 *iudicium durissimum his qui praesunt fiet*** (c1-2 Cap. II ¶ 16, p. 135–136) → "for those who are over" (Douay "them that bear rule"). Ruling 227 names Bernard's triad and "elsewhere"; this extends it to a verse quoted as a verse. The exemption test fails: Cap. II ¶ 16 is the prelate's threefold account (*Praelato negligenti triplex Deo reddenda ratio*), and the chapter's argument runs on *praeesse*. ⭐ **Ratify "those who are over".**

**236. Heb. 4:15 *Non habemus Pontificem, qui non possit compati infirmitatibus nostris*** (c3-4 Cap. III ¶ 6) → "We have not a Pontiff …" (Douay "a high priest"), capital as printed. It is not in the scouting's *pontifex* list (it counted five, all in Capp. I and VI). *For "high priest":* the verse is quoted as a verse, and Cap. III uses *pontifex* nowhere else. *For "Pontiff":* ruling 230 says "every site", and Cap. III is the chapter of piety and compassion, where Christ the Pontiff who suffers with us is the pattern the prelate, who is himself the work's pontiff (Cap. I ¶ 3, Cap. VI), must follow; one English word for the one Latin word across the work. ⭐ **Ratify "a Pontiff".**

**237. Deut. 1:13 *ut ponam eos vobis principes*** (c3-4 Cap. IV ¶ 2) → "your princes" (Douay "rulers"), to keep "ruler" for *rector* (24 sites). The other *principes* sites (Esther 16:6, c5-6; c7) are also "princes". ⭐ **Ratify "princes".**

**238. *continentia* at the vow sites.** Ruling 228 names Cap. VI ¶ 8 (*triplex continentia* "a threefold bearing", Du Cange *Contenance*). Two more sites are the vowed continence of religious: c5-6 Cap. VI ¶ 6 *praeter ea quae in voti emissione exprimuntur, ut continentia* (beside ¶ 5's *voluntaria paupertas, castitas*) and c1-2 Cap. II ¶ 7 *continentia religiosorum*. Both take "continence"; p. 144 n. 3 does not reach them. ⭐ **Ratify: *continentia* → "bearing" only where the Du Cange sense stands (¶ 8), "continence" for the vow** (the row amended so).

**239. Wis. 8:16 *non enim habet amaritudinem conversatio illius*** (c7 Cap. VII) → "Her converse" (Douay "her conversation"). The scouting's row is *conversatio* "conduct" (manner of life, ruling 116); ruling 118 set "converse" where the word means company and intercourse (Fest. I *societate et conversatione*). Wisdom's companionship is the second sense; no body prose leans on the word. ⭐ **Ratify "Her converse"; the row reads "conduct" for manner of life, "converse" for company (ruling 118).**

**240. Table rubric 19, *Secundo, quod sit patiens, ut non odiat laedentes; tertio⁴, quod non officium suum exsequatur*** → "third, that he not carry out his office". This is read so on the plate. As printed, the clause says the opposite of the body: Cap. IV ¶ 7 asks the prelate to be no less zealous *ad exsequenda ea quae officii sui sollicitudo requirit* under insult. n. 4 (*Scil. quando vituperatur, quod non etc.*) supplies only the condition. A reader of the English alone is misled. *Options:* (a) **keep the printed clause and add a `tr-` note** (English only, at "third"; suggested id `tr-rubrica`), saying that the rubric is elliptical, that n. 4 supplies the condition, and that Cap. IV ¶ 7 gives the sense, "that he not [cease to] carry out his office when reviled"; (b) a bracketed supplement in the rubric itself, "that he not [omit to] carry out his office"; (c) record as built. ⭐ **(a)**: it keeps the printed text intact (ruling 9) and costs one note in `bon-alis-add`.

**241. The table's 42 rubrics against the body's English** (Pass 2): all agree, and rubric 42's *volet* "or flies" follows Cap. VII ¶ 15. ⭐ **Record as checked.**

**242. The two `tr-` notes** (`tr-headings` on c1-2's Chapter I, ruling 225, once only; `tr-vacare` in c5-6, covering two sites, not the scouting's one). Each states its ruling and names only its own chunk's sites. ⭐ **Ratify as built.**

**243. Mechanical defect: `bon-alis-c5-6` renders its same-sentence pair "suave" with no `tr-suavitas`.** Every Vol VIII chunk that renders a pair "suave" carries a `tr-suavitas` naming its own sites (8 chunks: `bon-sol-c1-n10-28`, `-c1-n29-46`, `-c2-n13-20`, `-c4-n20-27`, `bon-fest-c1`, `bon-praep`, `bon-pvs-c5-6`, `bon-pvs-c7-8`; the convention ratified at ruling 173). c5-6's Notes say "no `tr-` note … the gate may want one". *Options:* (a) **add `tr-suavitas` to `bon-alis-c5-6`** at Cap. V ¶ 6 "more suave" (English only, on `bon-praep`'s model): one pair, *suavior … dulcedo*, with Ps. 24:8 *Dulcis* kept Douay; (b) record the absence. ⭐ **(a)**. c1-2's Judg. 9:11 pair is ruling 229's and needs no note (ruling 174 removed exception-disclosures).

### B. Printed text and Notes (244–247)

**244. The six "(so printed)" sites, all confirmed on the plate** (Pass 3): p. 131 n. 3 *Vers. 13. 14.*; p. 133 Judg. 9:11 *irc*; p. 134 *obervantiae*; p. 138 Ezech. 34:4 *ct*; p. 143 n. 5 *cst*; p. 145 John 12:6 *ct ca*. Each is transcribed as printed with a Notes "(so printed)" line (ruling 70's form). **p. 145 is decided:** at 3× both letters are full-weight *c* sorts beside eyed *e*'s of the same weight in the same line, so these are two wrong or broken sorts, not faint ink. ⭐ **Record all six as built.**

**245. p. 131 n. 3 *Vers. 13. 14.* binds the body silently to `1Tim 3:13`** (Pass 4). It is Quaracchi's own slip (the words quoted are 1 Tim. 3:14–15), and the ledger files it with no QA line and no annotation. This is the `bon-sap-c5` pattern (body *ad Corinthios duodecimo* + n. 3 *Vers. 30*). *Options:* (a) **one `PRINTED_SLIPS` row** in `tools/build-citations.py`: `("bon-alis-c1-2", "latin_body", "p131-3", "1Tim 3:13", "1Tim 3:14", "ruling 245 — body `ad Timotheum tertio` + n. 3 `Vers. 13. 14.`")`, then the ledger re-run: slips 24 → 25, filed target unchanged (the index never emends), the slip listed in `citation-qa-report.md`'s printed-slips section, and no other record moved (before/after byte comparison); (b) leave it unannotated. ⭐ **(a)**.

**246. Clipped marginalia** (all five chunks' Notes; the least certain are c1-2 p. 134 R / p. 135 L, c3-4 p. 136 R / 138 R / 140 R, c5-6 p. 143 L / 145 L / 146 R, and c7 p. 148 R). Supplied letters are bracketed and `[…]` marks what neither source preserves (ruling 125's form). The gate re-read p. 148 R (Pass 3): the sense supplies ***Petend[a] pro se t[ria]*** (¶ 3's three) and ***Officii d[ivi]ni institu[en]di 5 cau[sae]*** (the line break after *institu*; ¶ 5 *quinque de causis*). *Options:* (a) **amend those two glosses in `bon-alis-c7`'s Notes** (Notes only; the marginalia are not rendered) and record the rest as built; (b) record all as built. ⭐ **(a)**.

**247. Mechanical defect: `bon-alis-c5-6` `## Notes`, the *continentia* line**, says "The English 'bearing' is used nowhere else in the chunk". That is false: Cap. V ¶ 1 (p. 141) *si ducem suum secum cernit laborem certaminis tolerare* → "if he sees his captain **bearing** the labour of the combat with him". It is a verb and does not collide with ruling 228's noun, but the sentence is wrong (ruling 207's class). *Options:* (a) **Notes-only correction** to "The noun 'bearing' is used nowhere else in the chunk (Cap. V ¶ 1's 'bearing the labour' renders the verb *tolerare*)"; (b) also change the English to "enduring the labour". ⭐ **(a)**: there is no text change.

### C. Records, tools and code (248–253)

**248. J-29 (watch): the bare *Num. 7.* intra-work pointers.** p. 135 n. 2 (Cap. II ¶ 11 *ut dictum est*) and p. 140 n. 3 (Cap. IV ¶ 10), each "No. 7 [above]", make **no record** (measured). This is ruling 151's watch as extended by ruling 232. ⭐ **Record as J-29, a watch:** should a ledger run ever produce a `bon-alis-c1-2 apparatus:p135-2` or `bon-alis-c3-4 apparatus:p140-3` `Num 7` row, it is a defect to be ruled then. No barrier now.

**249. J-30: p. 137 n. 2's *Luc. 19, 26.* makes no record** while its sibling loci in the same note (*Matth. 25, 29*, *Matth. 13, 12*, *Luc. 8, 18*) bind at verse. The likely trigger is the *in* before the locus (*sed in Luc. 19, 26. et …*). ⭐ **Queue as J-30 in the J-list tool job.** Test case: p. 137 n. 2 → `Luc 19:26` (A). Before/after byte comparison. No chunk change.

**250. J-31: the one-chapter-book rule (QA 219).** p. 145 n. 9 *sequitur II. Ioan. 8.* is 2 John v. 8, exactly the body's Cap. VI ¶ 15 quotation. The resolver reads 8 as a chapter and flags it (C, chapter-out-of-range). The print is right, so no slip row is owed. ⭐ **Queue as J-31:** for the one-chapter books (*Abd.*, *Philem.*, *II. / III. Ioan.*, *Iudae*), a lone number is the verse (`2Ioan 1:8`). Test case: p. 145 n. 9 (QA 219 → 218). Controls: every existing `ch:v` citation of those books unchanged. Before/after byte comparison. No chunk change.

**251. J-27 / J-28 / J-25 test cases recorded.** **J-27** (*de Sex alis Seraphim, c. N. n. M* → `bon-alis-…`, Quaracchi numbering): the inbound Opusc. XIV *c. 6. n. 19* = Cap. VI ¶ 19 in `bon-alis-c5-6`; c7 resolves by its `paragraphs: "1-15"`; the three two-run chunks wait on J-18. **J-28** (watch): its one site, `bon-serm-s3` p. 561 n. 5 *c. 8*, is Quaracchi Cap. VII ¶ 7 (p. 149), confirmed on the plate by the c7 builder and recorded in c7's Notes; it makes no sex-alis record today (measured), as the watch requires. **J-25**: add p. 133 n. 1 *Itinerar. mentis in Deum, prolog. n. 1. 2.* → `bon-itin-prol` (today `work:itinerarium`) as a further test case. ⭐ **Record all; nothing owed at the close.**

**252. The `tabula` wiring's composed wordings** (ruling 222 ruled only the status line, which stands verbatim in `attribution-status.tsx`). The builder composed the rest on the `interpolatio` pattern:
- **tag** (work page chunk list): "table of contents" (ruling 222's word).
- **JSON-LD `disambiguatingDescription`** (`attribution-status.tsx` `chunkAttributionDescription`; no `author`): "Printed by the Quaracchi editors after De sex alis Seraphim as an additamentum: a table of the work’s principal sentences, transmitted after the Prologus in the collated Munich codex and the first edition (Strasbourg 1495); the editors do not name its author."
- **Cite parenthesis** (`chunkAttributionCite`): "a table of the work’s principal sentences; the editors do not name its author".
- **Export `author_note`** (`site/scripts/lib/reading-layer.mjs`; record `author: null`, `attribution: tabula`): the JSON-LD sentence, word for word.
- **Export README** (`build-export.mjs`): the verdict list gains "or a table of the work's principal sentences whose author the editors do not name", and the value list gains `tabula`.

Each agrees with p. 151 n. 1 (*Haec tabula, quae refert principales sententias praecedentis opusculi … in collato codice bibliothecae regiae Monachii et etiam in prima editione (Argentina an. 1495 …) … post brevem illum prologum*) and with ruling 222. ⭐ **Ratify all as built.**

**253. `VOL8_WORKS` owes its Opusc. VIII row.** `site/scripts/build-progress.mjs` currently ends at `regimine-animae` 128–130 (line 216). ⭐ **One code commit at the close:** `{ slug: "sex-alis-seraphim", title: "De sex alis Seraphim", first: 131, last: 151, complete: true, classis: CLASSIS_I }` (the ruling-184 / 215 form), then a full site build checked in `site/out/`. `/tome/8` should list eight works under *Opuscula mystica*, the eighth reading "a prologue, 7 capitula and an additamentum · Quaracchi pp. 131–151". `/progress` should show pp. 131–151 "21 / 21 pp. · Complete" and move Tome VIII to **149 / 676 pp.** (128 + 21).

### D. Plates and close (254–255)

**254. Plates.** `raw/vision/vol8/` holds 44 files. **pp. 132–151 = 20 files, 42 MB**, are this work's build plates and are used by no other chunk (gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). There are no `/tmp/colcrop/vol8-p13*…p15*` files, and this gate's crops are in the session scratchpad. **Keep p. 131** (the work's first leaf, the p. 68 / 88 / 99 / 107 / 128 precedent), **p. 152** (Opusc. IX's first leaf, for its mini-pilot), pp. 68, 88, 99, 107, 128, the reference set (pp. 1, 2, 28, 229–233, 579–583, 678, 679, 758) and `plate-lignum-vitae.png`. ⭐ **Delete pp. 132–151 after Wilson rules** (24 files kept). The command is Wilson's to OK; list first, then delete by an explicit loop:
```
ls raw/vision/vol8/p-1{32..51}.png | wc -l   # expect 20
for n in {132..151}; do rm raw/vision/vol8/p-$n.png; done
```

**255. The close.** ⭐ **Close Opusc. VIII on the record once 233–254 are ruled and applied.** Text: item 240 (one `tr-` note in `bon-alis-add`), item 243 (one `tr-suavitas` in `bon-alis-c5-6`). Notes: items 246 (c7, two glosses) and 247 (c5-6, one sentence). Tool data: item 245 (one `PRINTED_SLIPS` row plus the ledger re-run). Code: item 253 (the `VOL8_WORKS` row plus a site build). Plates: item 254. Everything else records or ratifies as built, and J-29–J-31 are queued with J-25 / J-27 / J-28's test cases. **No deploy:** ruling 11's next proposed deploy boundary is after Opusc. X. Push and deploy stay Wilson's separate OKs. **Opusc. IX *Officium de Passione Domini* (p. 152 on) needs its own mini-pilot and its own "which model, and go?"**, because ruling 218 approved nothing past Opusc. VIII.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. Two mechanical defects were found and listed, not fixed (items 243, 247). Nothing in any chunk, tool, site file or the scouting sheet was changed. The ledger pair was re-run and its output is byte-identical.

## SUITE AT THE GATE (2026-11-30)

| check | result |
|---|---|
| marker pairing, ¶ sequences, display lines, per-page runs | clean (Pass 1): 183 = 183 in order (44 · 41 · 59 · 32 · 7), ¶ runs equal in both languages, 42 / 42 rubrics, 12 / 12 headings, 95 / 95 blocks; seams 3 / 4, 6 / 3, 6 / 2, 0 / 7 (and 2 / 4, 2 / 5, 0 / 6, 5 / 4 inside chunks) |
| `validate-chunk.py vol8/bon-alis-*.md` | 5 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN (36 files) |
| `check-vol5-apparatus.py --volume vol8` | 36 chunks, 1,409 entries, all pass |
| `check-vol5-census.py` | vol8 36 / 36, 96 runovers (84 gutter / 12 page; 33 positive / 3 negative), rosters agree |
| `build-citations.py` → `build-index-json.py` | 51,528 records (byte-identical; 312 ours); QA 219 (1 ours); slips 24 |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`. Unpushed: 76 commits before this record.

## RULINGS APPLIED — CLOSED (2026-11-30)

Wilson approved docket 233–255 as recommended ("Approve all"); recorded as Vol VIII rulings 233–255 (`bf1ca2a`). Applied:

- **Ruling 240 (a)** (`4754829`): `vol8/bon-alis-add.md` gains `tr-rubrica` (English only), marker after rubric 19's "third[^p151-4]": the rubric is elliptical, n. 4 supplies the condition, Cap. IV ¶ 7 gives the sense, "that he not [cease to] carry out his office when reviled". The printed clause is unchanged; frontmatter status and the Notes' rubric-19 paragraph record the decision.
- **Ruling 243 (a)** (`4754829`): `vol8/bon-alis-c5-6.md` gains `tr-suavitas` (English only) at Cap. V ¶ 6 "more suave", on `bon-praep`'s model: one pair, *suavior … dulcedo*, Ps. 24:8 *Dulcis* kept Douay. Frontmatter status, the apparatus-count line and the *suavis / dulcis* Notes line updated to say so.
- **Ruling 246 (a)** (`4754829`): `vol8/bon-alis-c7.md` Notes, p. 148 R marginalia: *Petend[…] pro se t[…]* → *Petend[a] pro se t[ria]*; *Officii d[ivi]|ni institu[…]|di 5 cau[s…].* → *Officii d[ivi]|ni institu[en]|di 5 cau[sae].* Notes only; the marginalia are not rendered.
- **Ruling 247 (a)** (`4754829`): `vol8/bon-alis-c5-6.md` Notes, the *continentia* line: "The English 'bearing' is used nowhere else in the chunk" → "The noun 'bearing' is used nowhere else in the chunk (Cap. V ¶ 1's 'bearing the labour' renders the verb *tolerare*; …)". No text change.
- **Ruling 245 (a)** (`9e09434`): `tools/build-citations.py` `PRINTED_SLIPS` gains `("bon-alis-c1-2", "latin_body", "p131-3", "1Tim 3:13", "1Tim 3:14", "ruling 245 — …")`. Ledger re-run: **slips 24 → 25 annotated, 0 stale**; `index/citations.tsv` **byte-identical** to the pre-change copy (`cmp`), filed target unchanged; the only output change is the one new row in `citation-qa-report.md`'s printed-slips table. `build-index-json.py` re-run; no site-data file changed.
- **Ruling 253** (`4d3640f`): `VOL8_WORKS` row `sex-alis-seraphim` 131–151, `complete: true`, Classis I. Full site build passed (first run, no segfault; `next build` 3,330 static pages; pagefind 2,496 pages). `site/out/tome/8.html` lists *De sex alis Seraphim* "a prologue, 7 capitula and an additamentum · Quaracchi pp. 131–151" as the eighth work; `/progress` shows pp. 131–151 "21 / 21 pp. · Complete" and Tome VIII **149 / 676** pp.
- **Ruling 254:** `raw/vision/vol8/p-132.png` … `p-151.png` deleted (listed first: 20; directory 44 → 24). Kept: pp. 1, 2, 28, 68, 88, 99, 107, 128, 131, 152, 229–233, 579–583, 678, 679, 758, `plate-lignum-vitae.png`.
- **Rulings 248–251:** J-29 (bare *Num. 7.* watch), J-30 (p. 137 n. 2 *Luc. 19, 26.* → `Luc 19:26`), J-31 (one-chapter books, p. 145 n. 9 → `2Ioan 1:8`) queued, and the J-25 / J-27 / J-28 test cases recorded, all in the rulings record (`vol8-pilot-setup.md`, where J-23–J-28 stand). No tool run (the J-list job is its own approval).
- Rulings 233–239, 241, 242, 244, 252: record / ratify as built; no edit.

Suite after the edits: apparatus vol8 36 chunks / 1,409 entries, all pass · census vol8 36 / 36, 96 runovers (84 gutter / 12 page; 33 positive / 3 negative), rosters agree · style CLEAN (36 files) · `validate-chunk.py vol8/bon-alis-*.md` 5 / 5 · live flags none · citations 51,528 (byte-identical; 312 ours) / QA 219 / slips 25 / anaphora unresolved 486 / coordinate ibid. 530 / 418 / 112 · crossref 1,969 cited / 11,806 backlinks · authorities 89 / 444 / 20,712 · goto 2,496 · content 2,496 / 2,496, 29 books · `npm run build` passes (3,330 pages) · `tsc` clean.

**Opusc. VIII is closed** (ruling 255). No deploy (ruling 11's next boundary is after Opusc. X). Push and deploy stay Wilson's separate OKs. Opusc. IX *Officium de Passione Domini* (p. 152 on) needs its own mini-pilot and its own "which model, and go?".
