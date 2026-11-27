# Vol VIII — Opusc. II *Soliloquium* WORK-CLOSE GATE (ruling 46) — DOCKET OPEN FOR WILSON

**STATUS: PASSES 1–4 RUN 2026-11-26; DOCKET ITEMS 57–75 AWAIT WILSON.** Nothing in the text was changed on judgment. The gate made no mechanical edit to any chunk or tool (none was needed: § MECHANICAL FIXES); it regenerated the ledger files. Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the 10 chunks of pp. 28–67** — `bon-sol-prol` (28–29, ¶¶ 1–4) · `c1-n1-9` (29–33) · `c1-n10-28` (33–38) · `c1-n29-46` (38–44) · `c2-n1-12` (44–49) · `c2-n13-20` (49–52) · `c3` (52–56, ¶¶ 1–14) · `c4-n1-8` (56–59) · `c4-n9-19` (59–62) · `c4-n20-27` (62–67) — **373 numbered apparatus entries + 1 unanchored editors' note + 17 translator's notes**, zero `[?]`; and the registry / site code that shows them (`WORKS["soliloquium"]`, `parseApparatus`, `ApparatusBlock`).

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–56 (`vol8-pilot-setup.md`); this docket is numbered **57–75**.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `node site/scripts/build-content.mjs` | **23 books, 2,477 / 2,477 translated** |
| `validate-chunk.py vol8/bon-sol-*.md` | **10 checked, 0 failed** |
| `check-live-flags.py vol8` | 17 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN** (17 files) |
| `check-vol5-apparatus.py --volume vol8` | **17 chunks, 621 entries, all checks passed, nothing PENDING** (Opusc. I 248 + *Soliloquium* 373); every page 28–67 `ok` |
| `check-vol5-census.py` | vol8 **17 / 17 in ledger; 51 runovers (42 gutter, 9 page); 16 positive / 1 negative; "Rosters agree"** — the *Soliloquium*'s share: **32 (25 gutter + 7 page), all 10 chunks positive** |
| `cd site && npx tsc --noEmit` | **clean** (exit 0) |

### Marker pairing, ¶ sequences, turns (gate script, every chunk)

- **Every numbered def has exactly one Latin and one English marker, same order in both languages, no duplicate, no orphan; every def carries `**La.**` + `**En.**`.** `tr-` markers stand in the English only (or, for the `tr-corrigenda-*` notes, inside the corrected note's **En.**, the Vol VI precedent); every `tr-` def has its marker.
- **¶ numerals, Latin = English = frontmatter `paragraphs:`** — prol 1–4 · c1 1–9 / 10–28 / 29–46 · c2 1–12 / 13–20 · c3 1–14 · c4 1–8 / 9–19 / 20–27. Page comments identical in both languages and equal to `printed_pages:` in all ten.
- **Speaker labels and unnumbered turns, Latin = English in all ten** (bold *Homo.* / *Anima.* ↔ **Man.** / **Soul.**, numbered and unnumbered alike): labelled units 0 · 3 · 13 · 11 · 15 · 14 · 20 · 4 · 7 · 8; **unnumbered labelled turns 0 · 0 · 2 · 3 · 7 · 7 · 8 · 2 · 3 · 6 = 38**, each kept as its own paragraph outside the numbering. *Interrogatio animae.* → **The Soul's Question.** once (c1 ¶ 1). No label carries an anchor.

### Per-page note runs (built files) — every run contiguous, no id in two chunks

p. 28 1–7 · **29 1–7 (prol) + 8–9 (c1-n1-9)** · 30 1–9 · 31 1–13 · 32 1–9 · **33 1 (c1-n1-9) + 2–8 (c1-n10-28)** · 34 1–11 · 35 1–13 · 36 1–8 · 37 1–10 · **38 1–8 (c1-n10-28) + 9 (c1-n29-46)** · 39 1–12 · 40 1–10 · 41 1–7 · 42 1–5 · 43 1–7 · **44 1–5 (c1-n29-46) + 6–7 (c2-n1-12)** · 45 1–8 · 46 1–12 · 47 1–12 · 48 1–12 · **49 1–6 (c2-n1-12) + 7–10 (c2-n13-20)** · 50 1–5 · 51 1–12 · **52 1–2 (c2-n13-20) + 3–9 (c3)** · 53 1–13 · 54 1–9 · 55 1–12 · **56 1–8 (c3) + 9 (c4-n1-8)** · 57 1–9 · 58 1–10 · **59 1 (c4-n1-8) + 2–9 (c4-n9-19)** · 60 1–10 · 61 1–9 · **62 1–7 (c4-n9-19) + 8 (c4-n20-27)** · 63 1–9 · 64 1–8 · 65 1–10 · 66 1–10 · 67 1–4 (+ the unanchored editors' statement). **14 + 34 + 57 + 47 + 52 + 23 + 49 + 21 + 34 + 42 = 373.**

### Boundaries — both sides of every hand-off agree

| seam | outgoing / incoming (by body anchor) | both chunks' Notes |
|---|---|---|
| p. 29 | prol nn. 1–7 / c1-n1-9 nn. 8–9 (¶ 1 *Ambrosium*, ¶ 2 *Papam*) | ✓ 7/2 |
| p. 33 | c1-n1-9 n. 1 (¶ 9 *Moralibus*) / c1-n10-28 nn. 2–8 | ✓ 1/7 |
| p. 38 | c1-n10-28 nn. 1–8 / c1-n29-46 n. 9 (¶ 29 *contemplationis*) | ✓ 8/1 |
| p. 44 | c1-n29-46 nn. 1–5 / c2-n1-12 nn. 6–7 (Cap. II ¶ 1) | ✓ 5/2 — ⚠ c2 corrected c1's "no runover": **n. 7 runs over onto p. 45** (ledgered by c2, `p.44 n.7:page`; ownership unaffected) |
| p. 49 | c2-n1-12 nn. 1–6 / c2-n13-20 nn. 7–10 | ✓ 6/4 (n. 8 gutter, n. 10 page, both ledgered by the receiver) |
| p. 52 | c2-n13-20 nn. 1–2 / c3 nn. 3–9 | ✓ 2/7 — ⚠ c3 corrected c2's "no runover": **n. 5 runs over the gutter** (ledgered by c3) |
| p. 56 | c3 nn. 1–8 / c4-n1-8 n. 9 (¶ 1 *Domini*) | ✓ 8/1 (n. 8, the *capitulum tertium finiunt* note, anchors in Cap. III ¶ 14) |
| p. 59 | c4-n1-8 n. 1 / c4-n9-19 nn. 2–9 | ✓ 1/8 |
| p. 62 | c4-n9-19 nn. 1–7 / c4-n20-27 n. 8 (¶ 20 *remunerandum*) | ✓ 7/1 |
| p. 67 | work end; forwards nothing; p. 68 opens *Lignum vitae* fresh | ✓ |

**Nine of nine boundaries forward, as the scouting sheet mapped, every ratio re-derived on the plate by both builders.** The two in-flight corrections (p. 44 n. 7, p. 52 n. 5) are runovers, not ownership changes; both are in the ledger once, on the right row.

### Runover ledger rows = the chunks' Notes, row for row

`bon-sol-prol` p.28 n.4:gutter · `c1-n1-9` p.30 n.4, p.32 n.6 (gutter) · `c1-n10-28` p.34 n.7, p.36 n.4, p.37 n.6, p.38 n.6 (gutter) · `c1-n29-46` p.39 n.9:gutter, **p.40 n.10:page**, p.41 n.4:gutter, **p.41 n.7:page**, p.42 n.2:gutter · `c2-n1-12` **p.44 n.7:page**, p.45 n.3, p.46 n.9 (gutter) · `c2-n13-20` p.49 n.8:gutter, **p.49 n.10:page**, p.50 n.4:gutter · `c3` p.52 n.5, p.53 n.5 (gutter), **p.53 n.13:page**, p.54 n.5:gutter · `c4-n1-8` p.57 n.5, p.58 n.7 (gutter) · `c4-n9-19` p.59 n.6, p.60 n.5, p.61 n.6 (gutter) · `c4-n20-27` p.63 n.4:gutter, p.64 n.6:gutter, **p.64 n.8:page**, p.65 n.3:gutter, **p.66 n.10:page**. All ten `vol8-runover-ledger.tsv` lines match exactly. (The scouting sheet predicted five page runovers from a 17-leaf sample; the plate has seven — p. 41 → 42 and p. 44 → 45 are the additions.)

## PASS 2 — register census: **COUNTED, NOT SAMPLED** (items 57–66)

Method: a per-segment instrument (each body paragraph — numbered ¶, unnumbered turn, heading — of the Latin against the same paragraph of the English, the two languages having equal paragraph counts in all ten chunks; and each apparatus def's **La.** against its **En.**), markers and page comments stripped, every lemma family below counted Latin → English, every mismatched segment listed and the decisive ones read by eye. Counts are body + apparatus.

**The ratified corpus rules: all conform (item 64).**

| rule | Latin | English | finding |
|---|---|---|---|
| *pietas* → piety (septem donis; ruling 10) | 17 | piety 17 | conform, quotations included; no "godliness" |
| *caritas* → charity (Vol VII r. 52; ruling 30) | 45 | charity 45 | conform, Rom. 8:35, I Cor. 13, I John 4:8 included |
| *dilectio* → dilection (ruling 27) | 29 | dilection 30 | conform (one elided-noun expansion, p. 44 n. 5) |
| *affectus / affectio* → affection (ruling 31) | 36 | affection 36 | conform; c4-n1-8 ¶ 1 has both two clauses apart, not contrasted |
| *intellectus* → understanding | 20 | understanding 22, **"intellect" 0** | conform; the narrow exception is never reached |
| *intelligentia* → intelligence (ruling 53) | 4 | intelligence 4 | conform (c1 ¶ 3 triad; Algazel's *Intelligentia agens*) |
| *lux* → light / *lumen* → "lumen" (Ps. 35:10 test) | *lumen* 12 | "lumen" 8 + "Father of lights" 4 | conform; five `tr-lumen` notes, one in each chunk where *lumen* occurs (c1-n1-9, c1-n10-28, c2-n1-12, c4-n9-19, c4-n20-27); the *lumen*-free chunks carry none; no verse exemption needed |
| *vacare* — contextual, `tr-vacare`, never "rest" (dikaisune rule) | 4 | "keep leisure" 2 · "there will be leisure" 1 · "give oneself to" 1 | conform; three `tr-vacare` notes (prol, c2-n1-12, c4-n20-27) — item 65 |
| *quies / requies* → rest | 24 (with *quiesc-*) | rest 32 | conform (surplus = "the rest", verbs) |
| *radius contemplationis* → the ray of contemplation (ruling 27) | 24 | ray 26 | conform (two elided) |

**Ruling 55's provisional rows (item 63).**

| row | Latin | English | finding |
|---|---|---|---|
| speaker labels (ruling 49) | 95 labelled units | 95 | Latin = English in every chunk (Pass 1) |
| *exercitium* → exercise / *exercitatio* → exercitation | 6 / 9 | 6 / 9 | conform (c3 ¶ 13 *mentem exercitavi* "I have exercised my mind", the verb) |
| *sponsus* → the Bridegroom / *sponsa* → the bride | 22 / 11 | 22 / 11 | conform; lower-case "bridegroom" for Matt. 25:6 (the parable) and Jerome's *pergit ad sponsum* (p. 57 n. 4), each by sense |
| *ebrietas / inebriare* → inebriation / inebriate | 24 | inebriat- 22 + "drunken" in the vice list (c2 ¶ 9) | conform (the row's licence) |
| *iubilus / iubilatio* → jubilation | 13 | 13 | conform |
| *homo interior* → the interior man | 6 | 6 | conform (Eph. 3:16 adjusted) |
| *gaudium* / *felicitas* / *beatitudo* → joy / felicity / beatitude | 104 / 27 / 15 | joy 108 / felicity 26 / beatitude 15 | conform; the one *felicitas* off-row is Augustine's own pair *infelicius … felicitate* (c2 ¶ 9 "more unhappy than the happiness") |
| *consolatio* → consolation | 29 | 29 | conform |
| *generose / vitiose / gratiose* → nobly / viciously / graciously | 9 | 9 (+2 adjectival) | conform; Cap. I's three § titles parallel |
| *mens* → mind / *animus* → spirit | 90 / 26 | mind 95 / spirit (by site) | conform at every *animus* the builders listed (c3 ¶¶ 3, 11; c4 ¶¶ 8, 20–21; Hugh; Chrysostom) |
| *charismata* → gifts (new) | 5 | gifts 5 | **never beside *dona*** (checked sentence by sentence) — item 62 |

**The strains (items 57–61, 65–66):**

| family | Latin | English as built | the finding |
|---|---|---|---|
| ***pius / pie / piissimus*** (God's and man's) | **20** (+4 in the work title *Meditationes piissimae*) | **"kind / kindly / most kind" 19**, "pious" 1 (prol ¶ 3 *pia et salutifera*); the title "*Most Pious Meditations*" ×4 | **the work contradicts itself** — prol ¶ 3 *pia et salutifera* "pious and saving" against c3 ¶ 14 *valde pia et salutifera* "very kind and salutary" — and the corpus (item 57) |
| *impius* | 5 | impious 5 | conform (I Pet. 4:18 adjusted from "ungodly") |
| ***suav-*** | **34** | **paired with *dulc-* in one sentence: "suave / suavity / suavely" 14** (four `tr-suavitas` notes: c1-n10-28, c1-n29-46, c2-n13-20, c4-n20-27); **alone: "sweet(ness / ly)" 18 + "pleasantly" 2** (*suaviter vivit*, idiom) | consistent with its own rule at 33 of 34; **one lemma slip**: p. 35 n. 6 **En.** quotes the body's *Si tam suavia sunt* as "If they are so **sweet**" where the body (¶ 18) reads "so **suave**" (item 58) |
| ***iucunditas / iucundus*** | 33 (17 noun · 13 adj. · 3 verb) | "pleasant(ness)" ≈ 20 (c1, c2-n1-12, c4-n20-27) · **"gladness" 2** (prol ¶ 3, p. 29 n. 5 — *laetitia*'s word) · **"delightfulness" 1** (c2-n13-20) · **"joyfulness / more joyful / most joyful" 3** (c3) · **"more joyful" 1** (c4-n1-8) · **"joy / joyful" 3** (c4-n9-19) · "glad and joyful" (c2-n1-12, *laetum et iucundum*) · verbs "make merry / gladdened" | **five renderings for one noun; two collide with other rows** (*laetitia* "gladness", *gaudium* "joy") — item 59 |
| *laetitia* → gladness | 15 | gladness 13 + Wis. 2:9 *signa laetitiae* "tokens of joy" (Douay, nothing leans) + c4-n9-19 ¶ 14 | conform |
| *vestigium* → vestige, Cant. 1:7 | 1 verse | "the vestiges of the flocks" | item 61 |
| *Pater luminum* | 4 | "the Father of lights" 4 | ruling 54 named two; c4-n20-27 added ¶ 24 and p. 65 n. 2 — item 66 |

## PASS 3 — plate re-reads: **EVERY LOGGED SLIP CONFIRMED AS PRINTED; ALL EIGHT CORRIGENDA ROWS CONFIRMED AND CORRECTLY APPLIED; 14 SAMPLED NOTE GROUPS ALL AGREE**

Read on `raw/vision/vol8/p-NNN.png` (300 dpi, 2130 × 3317) through PIL crops at 0.2× (orientation) and 0.6–2× (reading), in the session scratchpad; no image over ~1 MB sent.

### Quaracchi slips the builders transcribed as printed

| site | chunk | plate |
|---|---|---|
| p. 31 n. 8 *Prov. 8, 32.* (8:31) | c1-n1-9 | **32** ✓ |
| p. 32 n. 7 *quanta erat natura sublimior* (*quanto*) | c1-n1-9 | **quanta** ✓ |
| p. 34 n. 6 parenthesis *(ita etiam Breviar. Roman. …* never closed | c1-n10-28 | ends *…secundi Nocturn. antiph. 1.* — **no `)`** ✓ |
| p. 34 n. 8 *virtus amaricans mentem meam* (*maritans*) | c1-n10-28 | **amaricans** ✓ |
| p. 34 n. 9 *Libr. VIII. c. 5. n. 11* (Maurist n. 12) | c1-n10-28 | **n. 11** ✓ |
| p. 41 n. 7 *mundaret et propter et* \| p. 42 *somnum mortis* | c1-n29-46 | **propter et** at p. 41's foot ✓ |
| p. 43 n. 7 *[Matth. 20, 12. et 13, 30.]* (11:30) | c1-n29-46 | **13, 30** ✓ |
| p. 47 n. 3 *(Allegatur II. Tim. 1, 15.)* (I Tim.) | c2-n1-12 | **II.** (two strokes) ✓ |
| p. 48 n. 4 *quantumvis fulmine fulta* | c2-n1-12 | **fulmine fulta** ✓ |
| p. 50 n. 5 *humanitas Christi tac dicitur* (*lac*) | c2-n13-20 | **tac** ✓ |
| p. 58 n. 7 *(cfr. Gen. 15, 20.)* (Exod. 15:20) | c4-n1-8 | **Gen. 15, 20** ✓ |
| p. 60 n. 5 *Cfr. infra finis huius cap.* (*finem*) | c4-n9-19 | **finis** ✓ |
| p. 61 n. 1 first *[cfr. I. Cor. 15, 28.]* (15:41) | c4-n9-19 | **15, 28** ✓ |

The builders' reported list also named *Prov. 8:32*, *I Cor. 15:28* (above) and *propter et*; all confirmed. The other "as printed" readings in the chunks' Notes (*revirescit* p. 38 n. 7, a real variant; *Lib.* p. 54 n. 7; *h's* p. 63 n. 9, a print defect; *redundabit (sic!)*; *tentione*; *Epist. I. Cor.* p. 65 n. 10) were not re-read: none is a slip that changes a reference.

### Corrigenda, p. 758 — every Soliloquium row re-read, and every target site

| row (p. 758, read at 0.75× and the p. 30 row at 2×) | printed site | applied in |
|---|---|---|
| **30** *nota 4. lin. 2. addendum c. 5. n. 14.* — the italic **5** (stem and bowl) | p. 30 n. 4 line 2 *nis (cfr. supra nota 1.). Post quam longe*, no locus ✓ | c1-n1-9, *(cfr. supra nota 1.) c. 5. n. 14.* + `tr-corrigenda-p30` ✓ |
| **31** *nota 10. pro vide infra n. 41. legendum vide infra n. 42. notam 2. in fine.* | p. 31 n. 10 *…Augustinus; vide infra n. 41.* \| *et supra pag. 13, notam 12.* ✓ | c1-n1-9 ✓ |
| **38** *nota 6. in fine pro infra n. 38. substituendum infra n. 39.* | p. 38 n. 6 ends *Cfr. infra n. 38.* ✓ | c1-n10-28 ✓ |
| **39** *nota 1. pro locis ex Augustino ibi allatis substituatur Epist. 55. (alias 119.) c. 5. n. 8.* | p. 39 n. 1 *…c. 16. n. 43. Peccatum tenebra … tr. 35. n. 1; … tr. 1. n. 10; … Ps. 7. n. 19. et in Ps. 93. n. 6.* ✓ (= the printed text kept in `tr-corrigenda-p39`) | c1-n29-46 ✓ |
| **41** *nota 3. verba ibidem ex Augustino allegata inveniuntur Serm. 32. ad Fratres in eremo* | addendum | c1-n29-46 ✓ |
| **41** *notae 4. addendum Bernard. Instruction. sacerdotis … p. I. n. 12: Pervola manus, pervola pedes, invola latus!* | addendum; body ¶ 39 *in-* \| *vola lateri* ✓ | c1-n29-46 ✓ |
| **50** *nota 4. circa finem pro Serm. 2. legendum Serm. 32.* | p. 50 n. 4 (right block) *Bernardus [Serm. 2. in Cant. n. 3.]* — roman **2** ✓ | c2-n13-20 ✓ |
| **64** *col. I. lin. penultima pro fugendo lege fugiendo.* — **the one TEXT row** | p. 64 left column, penultimate line *quod mundum tam potenter fugendo et despicien-* ✓ | c4-n20-27, Latin *fugiendo* + `tr-corrigenda` ✓ |

**Opusc. I add4's row (*24 nota 2 … Vide supra pag. 41 in nota lineam 4*) — RE-READ ON p. 41 (item 69).** The fourth line of p. 41's register (left block, which opens with p. 40 n. 10's page-crossing tail) is ***simo vermiculo mori et crucifigi! O quam dulcis amicus, o*** — continuing *quam fortis auxiliator, o quam prudens consiliator!*: the *amicus dulcis, consiliarius prudens, adiutor fortis* triad that add4's addendum locates in Bernard. **The pointer is to the tail of p. 40 n. 10, not to p. 41 n. 4** (the *Pervola* note), exactly as `bon-sol-c1-n29-46` found against the scouting sheet.

**p. 67's closing statement — form re-read:** n. 4 ends *…ed. Vaticana tom. VI, pag. 236-276.*; then *Quoad nostram huius opusculi editionem haec in fine observamus.* as a new indented paragraph, no numeral, and *Primo, …* / *Secundo, …* filling the right block, the ornamental rule below ✓ (the chunk's form, item 68).

### Random digit sample — 14 note groups over 9 of the 10 chunks, all agree with the chunks

p. 31 nn. 9–11 (*tom. VI. pag. 17, nota 1*; *Meditat. 14. c. 2*; *Libr. XXVI. c. 44. n. 79*) · p. 32 n. 7 (*tr. 110. n. 7*; *tom. II. pag. 750, nota 5*) · p. 32 n. 9 (*homil. 35. n. 1*; *II. Confess. c. 1. n. 1 … c. 3. n. 7 … c. 4. n. 9*; *VIII. c. 5. n. 10*) · p. 34 n. 8 (*Rom. 6, 21*; *I. Confess. c. 13. n. 21*) · p. 38 nn. 7–8 (*Serm. 4. in Assumt. … n. 8*; *Orat. 52*; *Serm. 2. de Adventu, n. 5*) · p. 39 n. 1 printed loci (above) · p. 48 n. 2 (*Epist. 138. (alias 5.) c. 2. n. 14*) · p. 48 n. 4 (*Iob 20, 5*; *Epist. 104. n. 1*) · p. 50 n. 5 (*Cant. 2, 4; ibid. 5, 1 … 8, 2*; *c. 11. n. 31-33*) · p. 53 nn. 6–13 (*Epist. 13. § 15 … 23. § 8 … 30. § 6 … 70. § 3*; *Ps. 115, 15. et 33, 22*; *Epist. 105*; *Ier. 17, 18*; *Isai. 66, 24*; *Serm. 249 … (alias 67.)*; *c. 22. n. 46*; *I. Petr. 4, 18*; *Libr. II. in Luc. 3, 9. n. 76*; *Ps. 118, 62*) · p. 58 nn. 1–7 (*IV. de Trin. c. 20. n. 28*; *pag. 49, notam 4*; *c. 20. n. 60 / 61*; *Luc. 17, 21*; *c. 10. n. 25*; *Ps. 39, 4*; *Psalm. 44, 11*; *Ioan. 5, 24*; *Exod. 15, 1*; *Epist. 22. n. 41*) · p. 60 n. 6 (*Cant. 2, 10 … 8, 5*; *Apoc. 14, 1*; *Cant. 3, 4*) · p. 61 n. 1 (*IV. Dialog. c. 35*; *tr. 67. n. 2*; *Ioan. 14, 2*; *Matth. 20, 9*) · p. 66 nn. 6–9 (*Ioan. 16, 16*; *Serm. 74. in Cant. n. 4*; *XXII. de Civ. Dei, c. 30. n. 5*; *XII. de Gen. ad lit. c. 26. n. 54*; *Speculum … c. 29*; *Cap. 24*). **No new defect.**

### Plates — REPORTED, NOTHING DELETED (item 74)

- `raw/vision/vol8/`: **57 files, 103.4 MB** (300 dpi, gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). Of them **pp. 29–67 = 39 files, 86 MB** (this work's build plates); the other 18 (≈ 17 MB) are p. 28 (the work's first leaf, a scouting plate) and the scouting / reference set pp. 1, 2, 68, 69, 229–233, 579–583, 678, 679, 758.
- `/tmp/colcrop/vol8-p033-*`, `-p046-*`, `-p060-*`: **18 files, 43 MB** (the scouting sheet's gutter bands).
- This gate's own crops are in the session scratchpad, outside the repo.

## PASS 4 — ledger: `build-citations.py` → `build-index-json.py` (the mandatory pair)

| | before | after |
|---|---|---|
| chunks scanned | 2,468 | **2,478** (+10) |
| ledger records | 50,224 | **50,528 (+304, all `bon-sol-*`)** |
| rows of other chunks | — | **byte-identical but one**: `bon-trip-add4` p. 24 n. 2 *supra pag. 41* **`forward` → `chunk` `bon-sol-c1-n29-46`** — the chunk that owns p. 40 n. 10's tail and the only owner of p. 41 (item 69): the designed effect |
| QA flags | 215 | **217 (+2)**, both tool false positives (item 71): `bon-sol-c1-n1-9` p. 31 n. 7 *Breviar.* ***Roman. 21.*** *Ianuar.* read as Romans 21; `bon-sol-c4-n20-27` p. 67 n. 4 *ed. Vaticana* ***tom. VI, pag. 236*** read as Quaracchi tom. VI |
| unresolved anaphora | 486 | **486** (+0) |
| forward | 5 | **4** (add4's resolved) |
| printed slips (r. 57 C2) | 23 | 23 |
| works sidecar (`index/works.tsv`) | 22 works | **23** (`soliloquium`, attribution blank — genuine, ruling 52) |
| scripture / goto / crossref (site data) | — | scripture 35,440 citations; goto 2,477 chunks; crossref **1,962 chunks cited / 11,755 backlinks**; authorities 20,364 |

`site/src/data/` is gitignored (regenerated, not committed). Committed: `index/citations.tsv`, `index/works.tsv`, `manual-review/citation-qa-report.md`.

---

## THE DOCKET — items 57–75 (each answerable in one word; ⭐ = recommendation)

### A. Register (57–66)

**57. *pius / pie / piissimus* → "kind / kindly / most kind" (the builders' choice, every chunk from c1-n1-9 on).** **19 sites:** c1-n1-9 ¶ 5 *tam pius est* "so kind" · c1-n10-28 ×7 (¶ 13 Augustine's *piissime saeviens* "raging most kindly"; ¶ 22 *piissime Deus*; ¶ 25 *ambo piissimi*, *ad piam Matrem*; ¶ 28 Bernard's *tam pia, tam dulcis*; p. 37 n. 5 *piissime Deus*, *mansuetum et pium*) · c1-n29-46 p. 40 n. 5 *pie pati* "kindly" · c2-n1-12 ¶ 7 Bernard's *propter Christum piissimum est* "most kind" (against *Si impium est* "impious") · c2-n13-20 ×2 (*pii Patris*, *liberalis et pia*) · c3 ×3 (¶ 8 *O pie Iesu!*, ¶ 14 *valde pia et salutifera*, Gregory's *Pater piissimus*) · c4-n1-8 *pie sustinuisti* "kindly endure" · c4-n9-19 ×2 (*piis votis*, *de Patriarcharum pia conversatione* "kind conversation") · c4-n20-27 p. 64 n. 5 *pie viventi* "livest kindly". **Against it:** (i) **the corpus rule** — Vol VII ruling 86: *pietas* "piety", ***pius / pie* "pious / piously", human and divine** (closing the *pietas* review; ruling 51 adds *impius* "impious"); Opusc. I's census (ruling 28) found *pietas / pius / impius* 70 → piety / pious / impious; and `bon-sol-prol` ¶ 3 itself renders *pia et salutifera* **"pious and saving"**, so the work now says "pious" in its Prologue and "kind" for the same phrase at c3 ¶ 14; (ii) **costs the builders logged:** Bernard's *impium / piissimum* antithesis lost; I Cor. 13:4's *benigna* "is kind" (c1-n29-46 ¶ 46) shares the word; the soul's / Patriarchs' devout *pie sustinuisti*, *pia conversatione*, *pie viventi* read wrongly as "kindly". **For it:** "O pious Jesus", "most pious God" read stiffly in prayer; *tam pius est* of God's hospitality pairs with *liberalis*. The work-title *Meditationes piissimae* is already "*Most Pious Meditations*" ×4 (the Vol VI authorities row). *Options:* (a) **conform all 19 to "pious / piously / most pious"** (≈ 17 English lines in 9 chunks), which restores "impious … most pious" and frees "kind" for *benigna*; (b) ratify "kind" as a *Soliloquium* row and conform the Prologue's "pious" to it (1 line). ⭐ **(a)** — Vol VII ruling 86 governs, and the three stiff sites the builders flagged are stiff *because* the sense there is devotion, which is what "pious" says.

**58. *suavitas / suavis / suaviter* beside *dulcedo / dulcis* in one sentence → "suave / suavity / suavely"; alone → "sweet(ness)".** Built consistently: **14 paired sites → "suave", 20 lone sites → "sweet" (18) / "pleasantly" (2, *suaviter vivit*)**, four `tr-suavitas` notes (c1-n10-28 ¶ 15, c1-n29-46 ¶ 44, c2-n13-20, c4-n20-27 ¶ 20). Against: Opusc. I ruling 34 (*dulcor / dulcedo / suavitas* → "sweetness"; "reopen at the first text that **contrasts** them") and the Itinerarium's frozen *suavitas* "sweetness"; the pairs here are doublets, not contrasts (*quam dulcia … quam suavia*, *tam dulcis et tam suavis*), and modern "suave" leans to "urbane". For: reverting gives "how sweet … how sweet" / "sweetness and sweetness" at 14 sites, flattening a doublet Bonaventure builds on purpose (¶ 17 *dulcedinis et suavitatis*, Hugh's *omnis suavitas, omnis dulcedo*); the scope is mechanical (same sentence) and leaves ruling 34 and the Itinerarium untouched everywhere else. ⚠ **One lemma slip either way:** p. 35 n. 6 **En.** quotes the body's *Si tam suavia sunt* as "If they are so **sweet**" while ¶ 18 reads "so **suave**". *Options:* (a) ratify as built, **scoped to the same-sentence pairing** (ruling 34 stands for lone and contrasted sites), and conform p. 35 n. 6's lemma to "so suave" (1 line); (b) return all 14 to "sweet(ness)", drop the four `tr-suavitas` defs (≈ 14 lines + 4 defs). ⭐ **(a).**

**59. *iucunditas / iucundus* — five renderings, two colliding with other rows.** c4-n20-27 proposed ***iucunditas* → "pleasantness", *iucundus* → "pleasant"** as a new row, kept off "gladness" because *laetitia* has it. The work: "pleasant(ness)" ≈ 20 (c1-n1-9, c1-n10-28, c2-n1-12, c4-n20-27) · **"gladness" 2** (prol ¶ 3 and p. 29 n. 5 — *laetitia*'s word) · "delightfulness" 1 (c2-n13-20) · "joyfulness / more joyful / most joyful" 3 (c3) · "more joyful" 1 (c4-n1-8) · "joy / joyful" 3 (c4-n9-19, where "joy" is *gaudium*'s word) · "glad and joyful" (c2-n1-12, *laetum et iucundum*). Verbs (*iucundari*, *iucundabitur*, *iucundantes*) "make merry / be gladdened" by idiom. ⭐ **Ratify "pleasant / pleasantness" for the noun and adjective; conform the ≈ 10 outliers (prol ×2, c2-n1-12 ×1, c2-n13-20 ×1, c3 ×3, c4-n1-8 ×1, c4-n9-19 ×2–3; each checked against its sentence at the apply pass, ≈ 10 English lines); verbs stay by idiom.** *Alt:* ratify as built.

**60. *tam pius est* "so kind" (c1-n1-9 ¶ 5).** One of item 57's 19 sites. ⭐ **Decided by item 57** ("so pious" under (a)).

**61. Cant. 1:7 *post vestigia gregum* → "after the vestiges of the flocks" against the Douay's "steps" (c1-n1-9 ¶ 7).** The next clause leans on the word (*quae sunt vestigium Creatoris tui, tu vero speculum*) and p. 32 n. 5 cites the *vestigium / speculum* distinction; the Itinerarium row is *vestigium* "vestige". The Ps. 35:10 test's logic (the received wording yields where the body leans on the term). ⭐ **Ratify.**

**62. *charismata* → "gifts"** (c3 ¶¶ 11, 12, 14; Bernard's *charismata illa Spiritus sancti*, matched word for word with c2-n13-20; 5 / 5). Never in a sentence with *dona* (checked), so "gifts" carries no Latin distinction it could lose. ⭐ **Ratify.**

**63. Ruling 55's provisional rows** (Pass 2 table: exercise 6/6 · exercitation 9/9 · Bridegroom 22/22 · bride 11/11 · inebriation 22 + the vice-sense "drunken" · jubilation 13/13 · the interior man 6/6 · joy / felicity / beatitude 104 / 27 / 15 · consolation 29/29 · nobly / viciously / graciously · mind / spirit; and ruling 49's labels, 95 / 95). ⭐ **Ratify all as the Opusc. II rows, binding *Lignum vitae* and the later Classis I works.**

**64. The ratified corpus rules** (Pass 2 table: *pietas*, *caritas*, *dilectio*, *affectus*, *intellectus* with no "intellect", *intelligentia* per ruling 53, *lux / lumen*, *quies*, *radius*). ⭐ **Record as checked; no edit.**

**65. *vacare*: four sites, three notes, and the brief's ¶ 21 site is in the apparatus.** Prologue ¶ 3 and the last *Homo.* turn after Cap. IV ¶ 27 (*De civ. Dei* XXII. 30. 5) "we shall keep leisure", matched; c2-n1-12 ¶ 9 *comessationibus vacare* "to give oneself to revellings" (the pejorative sense); ***vacabitur Dei laudibus* stands in p. 63 n. 5**, a rejected Vatican addition anchored at ¶ 20's *regnat*⁵, **not in ¶ 21's body** (the scouting sheet's "Cap. IV ¶ 21 (p. 63)" named the leaf), rendered "there will be leisure for the praises of God" under c4-n20-27's one `tr-vacare`. ⭐ **Record; no edit.**

**66. *Pater luminum* → "the Father of lights" at two further sites** — ¶ 24 *supernam lucem Patris luminum* and p. 65 n. 2 (*cfr. Iac. 1, 17.*), both c4-n20-27. Ruling 54 named the Prologue's two; its reason (the divine title, not the *lux / lumen* distinction) holds at both — though ¶ 24 has *lucem* beside it, *lux* is "light" by rule, so the English "light of the Father of lights" carries no lost distinction. ⭐ **Ratify: ruling 54 reaches every *Pater luminum* in the work (4 / 4).**

### B. Structure, display and records (67–73)

**67. Ruling 51 (no `tr-headings` note) against the chapter-boundary notes.** No note claims or disowns the capitulum or § titles (all ten builders checked). But **the chapter LIMITS are the editors' choice at two seams, by their own notes:** Cap. I / II — p. 43 n. 7 (the Vatican ended Cap. I after ¶ 45), p. 44 n. 2 (older editions began Cap. II at ¶ 46's *Gregorius*), p. 44 n. 5 (*… et sic finem cap. I. imposuimus*); Cap. III / IV — **p. 55 n. 7** (*His versibus Vat. et antiquiores edd. finem imponunt cap. tertio, cui tamen auctoritate plurium codd. … n. 11-14. subneximus*: the Vatican ended Cap. III at ¶ 10, Quaracchi attaches ¶¶ 11–14) and p. 56 n. 8 (*Post hunc locum capitulum tertium finiunt A C I L, quos sumus secuti*). All five are rendered apparatus a reader sees at the seam itself, and none is about who wrote the titles. ⭐ **Ruling 51 stands; no `tr-headings` note; record.** *Alt:* one `tr-chapters` note on the English `### Chapter I.` heading: "The division into four chapters is the codices'; where each ends varies between the Vatican edition and the Quaracchi editors (pp. 43–44 nn. 2, 5, 7; pp. 55–56 nn. 7–8)" (1 line + 1 def).

**68. Ruling 56: the editors' closing statement is on disk but INVISIBLE — and so is `bon-praec-c6`'s p. 526 note, live since 2026-08-31.** *Diagnosis:* `parseApparatus` (`site/scripts/build-content.mjs` l. 78–102) matches only `[^label]:` defs; everything between `## Apparatus` and the first def (the `>` intro and any `**Unanchored, p. N**` block) is dropped, so `content.json` never carries it and `ApparatusBlock` (`site/src/components/text-reader.tsx` l. 276) cannot show it. `tools/build-citations.py` (l. 205–213) likewise reads defs only, so the p. 526 note's two loci (*III. Sent. d. 37. dub. 4-6*, Ps. 118:18) are absent from the ledger. **Corpus scan: exactly two such notes** (`vol5/bon-praec-c6.md`, `vol8/bon-sol-c4-n20-27.md`). *Not applied as a mechanical fix:* the fix needs a display label, a position in the list, paragraph handling (the statement is three paragraphs; `cleanApparatusEntry` collapses whitespace) and an export / ledger shape, and it changes a deployed Vol V page. ⭐ **One code commit before the first Vol VIII deploy:** (1) `parseApparatus` also collects each `**Unanchored, p. N** … **La.** … **En.** …` block as an entry `{ id: "p<N>-ed", la, en, unanchored: true }`, keeping paragraph breaks as `\n\n`; (2) `ApparatusBlock` renders it first in *Apparatus Criticus*, labelled "p. N (unnumbered)", with no back-link, paragraphs preserved; (3) `reading-layer.mjs` exports it with `unanchored: true`; (4) `build-citations.py` reads it under the same id. No chunk edit. Verified in `site/out/` on both chunks; the Vol V page changes at the next deploy. *Alt:* convert both to a numbered-style def `[^p67-ed]:` with no marker — a chunk-format change the pairing checkers would flag.

**69. Opusc. I add4's *Vide supra pag. 41 in nota lineam 4* (`bon-trip-add4` p. 24 n. 2) resolves to the TAIL OF p. 40 n. 10, not to p. 41 n. 4.** Plate-confirmed (Pass 3): line 4 of p. 41's notes is *simo vermiculo mori et crucifigi! O quam dulcis amicus, o …*, the *amicus dulcis / consiliarius prudens / adiutor fortis* triad the addendum locates; p. 41 n. 4 is the *Pervola* passage. The scouting sheet (p. 41 n. 4) and the Opusc. I gate's item 43(d) ("points forward into the *Soliloquium*", no note named) are corrected on the record here. **The ledger now resolves the row `forward` → `bon-sol-c1-n29-46`** (Pass 4), the chunk that holds p. 40 n. 10 and the whole of p. 41: right. add4's English reads "See above, p. 41, in the note, line 4", which a reader takes for "the note numbered 4". ⭐ **(a)** add4 **En.** → "in the notes, line 4" and one clause appended to its `tr-corrigenda`: "The fourth line of p. 41's notes is the end of p. 40 n. 10 (*Soliloquium* Cap. I ¶ 36), which carries the triad." (1 line + 1 clause). *Alt:* record only.

**70. Quaracchi slips — all confirmed on the plate** (Pass 3): p. 31 n. 8 *Prov. 8, 32* · p. 32 n. 7 *quanta* · p. 34 n. 6 the unclosed parenthesis · p. 34 n. 8 *amaricans* · p. 34 n. 9 *n. 11* · p. 41 n. 7 *propter et* · p. 43 n. 7 *Matth. … 13, 30* · p. 47 n. 3 *II. Tim.* · p. 48 n. 4 *fulmine fulta* · p. 50 n. 5 *tac* · p. 58 n. 7 *Gen. 15, 20* · p. 60 n. 5 *infra finis* · p. 61 n. 1 *I. Cor. 15, 28* (the stars). Each is transcribed as printed with its "(so printed)" / "as printed" mark or note as the builder set it; the eight Corrigenda rows are confirmed and correctly applied. ⭐ **Record; no edit.**

**71. Two new QA flags, both tool false positives** (Pass 4): p. 31 n. 7 *Breviar. Roman. 21. Ianuar.* parsed as "Romans 21"; p. 67 n. 4 *ed. Vaticana tom. VI, pag. 236-276* parsed as Quaracchi tom. VI. ⭐ **Queue both into the J-list tool job (Vol VII ruling 227) as J-14 (a `Breviar. Roman.` barrier) and J-15 (an `ed. Vatican… tom.` barrier); not a precondition of the close.**

**72. Label form `tr-corrigenda` in c4-n20-27** (the p. 64 text row) against `tr-corrigenda-p<page>` in the other four chunks that apply a row. Validates and renders; the bare form is Opusc. I add4's. ⭐ **Rename to `tr-corrigenda-p64` (marker + def, 2 tokens), at the apply pass.** *Alt:* leave.

**73. Ruling 20 (Classis I heading + `VOL8_WORKS`) — still owed; `soliloquium` joins its scope.** Neither exists yet (`build-progress.mjs` has no `VOL8_WORKS`; `build-content.mjs` l. 239 says the Classis headings are not designed). ⭐ **At that commit (before the first Vol VIII deploy, ruling 11's boundary after Opusc. III): `VOL8_WORKS` rows `triplici-via` 3–27 and `soliloquium` 28–67, both `complete: true`, and the Classis I heading on `/tome/8` and `/progress`.** Nothing to deploy before then.

### C. Plates and close (74–75)

**74. Plates.** pp. 29–67 (39 files, 86 MB) and `/tmp/colcrop/vol8-*` (18 files, 43 MB) are this work's, gitignored and regenerable. ⭐ **Delete both after Wilson rules; keep p. 68 (*Lignum vitae*'s first leaf) and the scouting / reference set pp. 1, 2, 28, 69, 229–233, 579–583, 678, 679, 758 (18 files, ≈ 17 MB).** The command is Wilson's to OK (zsh brace range; check the expansion with `ls` first):
```
ls raw/vision/vol8/p-0{29..67}.png /tmp/colcrop/vol8-p0{33,46,60}-*.png | wc -l   # expect 57
rm raw/vision/vol8/p-0{29..67}.png /tmp/colcrop/vol8-p0{33,46,60}-*.png
```

**75. The close.** ⭐ **Close Opusc. II on the record once 57–74 are ruled and applied** — text items 57 (≈ 17 lines), 58 (1 line), 59 (≈ 10 lines), 69 (1 line + 1 clause), 72 (2 tokens); code items 68 and 73 owed before the first Vol VIII deploy; tool item 71 queued. No deploy now (ruling 11: the first Vol VIII deploy is after Opusc. III). The *Lignum vitae* (Opusc. III, from p. 68) needs its own mini-pilot and its own "which model, and go?" (ruling 46: nothing past Opusc. II is approved).

---

## MECHANICAL FIXES MADE BY THIS GATE (zero-judgment)

**None to any chunk, tool or site file.** Every tool already knew vol8 and `bon-sol-` (wired at Opusc. I and by the builders); `polish-style-scan.py` was CLEAN, so no stray tokens. Ruling 56's rendering was diagnosed and **docketed (item 68), not applied**: it is not zero-judgment. Regenerated by the mandatory pair: `index/citations.tsv` (+304 rows, one `bon-trip-add4` row `forward` → `chunk`), `index/works.tsv` (+1 row), `manual-review/citation-qa-report.md` (+2 flags), and the gitignored `site/src/data/` JSON and `content.json`.

## CLOSE — suite after the gate (2026-11-26)

| check | result |
|---|---|
| `build-content.mjs` | 23 books, 2,477 / 2,477 translated |
| marker pairing, ¶ sequences, turns, per-page runs, boundaries | clean (Pass 1) |
| `validate-chunk.py vol8/bon-sol-*.md` | 10 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN |
| `check-vol5-apparatus.py --volume vol8` | 17 chunks, 621 entries, all pass |
| `check-vol5-census.py` | vol8 17 / 17, 51 runovers, rosters agree |
| `build-citations.py` → `build-index-json.py` | 50,528 records; QA 217; works sidecar 23 |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`.

## CLOSED (2026-11-27, Vol VIII ruling 75)

Wilson ruled docket 57–75 "Approve all" (`ba4672b`). Applied: text items 57–59, 69, 72 (`9c62c66`: *pius* 19 sites, *iucund-* 10, the p. 35 n. 6 lemma, add4's pointer, `tr-corrigenda-p64`); code item 68 (`e41027c`: unanchored apparatus notes parsed, rendered first as "p. N (unnumbered)", exported `unanchored: true`, indexed — ledger 50,528 → 50,530, QA 217 unchanged; full site build verified on `bon-praec-c6` and `bon-sol-c4-n20-27`). Plates pp. 29–67 and the colcrops deleted (74). **Owed before the first Vol VIII deploy: ruling 73 (with ruling 20).** J-14/J-15 queued (71). Next: *Lignum vitae* mini-pilot + its own burn ask.
