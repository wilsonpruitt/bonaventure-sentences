# Opusc. II *Soliloquium* — mini-pilot scouting (2026-11-26)

Vol VIII rulings 12, 17 and 45 require this pilot and its own "which model, and go?". Scouting only: no chunk built,
no chunk edited, no site code touched. Facts are labelled **PLATE** (read on the 300 dpi leaf), **TEXT LAYER**
(`raw/doctorisseraphic08bona_djvu.txt`, band **L20709 → L27065**; a prediction), or **PRED**. Plates pulled: pp. 29–67
(39 files, 106 MB, in `raw/vision/vol8/`, gitignored, left in place); pp. 28, 68, 758 were already there.
Read on the plate (reduced unless said): pp. 28 (heading at full size), 29, 38, 44, 52, 56, 64, 67, 68 (head), the
footer registers of 31, 35, 41, 47, 49, 54, and p. 758 at full size and 2×.

## Identity

- **Display heading (PLATE p. 28, full size):** `OPUSCULUM II.` / **`SOLILOQUIUM`** / `DE QUATUOR MENTALIBUS EXERCITIIS`,
  ornamental rule, then `PROLOGUS.` **No half-title** (Classis I's on p. 1 covers it), and **NO apparatus anchor on
  the title, the subtitle or `PROLOGUS.`** All seven of p. 28's notes are body-anchored (n. 1 on ¶ 1's *tertio*).
  ⚠ So there is **no title note of Opusc. I's p. 3 n. 1 kind** in this work: the codices, the alternate titles and
  the authenticity verdict are in the **Prolegomena C. I § 2** (pp. XXV–XXVI, TEXT LAYER L2588–L2745), not the footer.
- **Verdict (Prolegomena § 2 a, TEXT LAYER):** ***Genuinum et S. Bonaventura dignum foetum esse hoc opusculum, cum
  Oudino omnes confitentur … inutile est plura de hoc inquirere.*** Genuine; no attribution label.
  It imitates **Hugh of St Victor's dialogue *Soliloquium de arrha animae***, "from which Bonaventure took much"
  (p. 29 n. 6, PLATE).
- **Alternate titles (Prolegomena § 2 b):** *Imago vitae* · *Libellus de quatuor exercitiis* · *Meditationes* ·
  "more commonly *Soliloquium*"; the incunables add *dyalogus anime et hominis interioris*. One Wolfenbüttel codex
  carries a second, **non-genuine** long prologue (*per modum schematis*), which Quaracchi quotes in the Prolegomena
  only and does **not** print in the body (no additamentum).
- **The editors' text policy (Prolegomena § 2 c + p. 67's closing note):** the Vatican text carries later
  ***insertiones / interpolationes***; Quaracchi purged them on the older codices and ***ad calcem reiecimus*** — **they
  are printed in the footnotes, not as additamenta.** And: in the codices *saepe partes interrogantis et respondentis
  perperam distributae sunt* — **the speaker labels are themselves a textual question**, and notes record label variants.
- **Ends p. 67, NO `EXPLICIT`** (PLATE): Cap. IV ¶ 27's closing Anselm prayer ends *…benedictus in saecula. Amen⁴*,
  marginale `Oratio ad Deum.`, the register (a page-crossing runover, then nn. 1–4, then the editors' two-paragraph
  closing statement *Quoad nostram huius opusculi editionem haec in fine observamus. Primo… Secundo…*), an ornamental
  rule, the lower ~40 % blank. **p. 68 opens `OPUSCULUM III.` / `LIGNUM VITAE` at its head** (PLATE). The leaf is not
  shared; **p. 67 forwards nothing.** p. 67 n. 1 points *back* (*vide supra pag. 63, notam 6*).
- Proposed: slug **`soliloquium`**, id prefix **`bon-sol-`** (both unused: grep of `vol*/`, `site/scripts`, `tools`),
  **book id 23** (free: `WORKS` in `site/scripts/build-content.mjs` holds 22 = `triplici-via` and nothing above).
  English title **"Soliloquy on the Four Mental Exercises"**.

## Structure (PLATE at the heading pages; ¶ → page map from the TEXT LAYER running heads, 40 heads, no gaps)

**¶ numbers restart at the Prologus and at each capitulum** — Opusc. I's scheme, not the *Vitis*'s. Citation form
`prol. n. M` / `cap. N. n. M` (the Prolegomena itself cites *in prologo, n. 4*). Each capitulum has a **display
heading + long italic title**, and **numbered §§ with their own small-cap titles** inside it; Cap. II and III open
with an unheaded ¶ 1 before `§ 1.`

| Unit | Pages | ¶ | §§ (page of heading) |
|---|---|---|---|
| `PROLOGUS.` | 28–29 | 1–4 | — (¶ 4 states the dialogue form: *anima … interrogat, et homo interior … respondet*) |
| `Capitulum I.` *Quomodo anima … reflectere ad interiora sua …* | 29–44 | 1–46 | § 1 *Praeambulum* (29) ¶¶ 1–2 · § 2 *Quam generose … per naturam* (30) ¶¶ 3–9 · § 3 *Quam vitiose … per culpam* (33) ¶¶ 10–28 · § 4 *Quam gratiose … per gratiam* (38, PLATE) ¶¶ 29–46 |
| `Capitulum II.` *… convertere ad exteriora …* | 44–52 | 1–20 | ¶ 1 unheaded · § 1 *De triplici rerum mundanarum vanitate* (44, PLATE) ¶¶ 2–7 · § 2 *De ratione, quare multi mundani excaecantur* (47) ¶¶ 8–12 · § 3 *De consolatione divina …* (49) ¶¶ 13–20 |
| `Capitulum III.` *… convertere ad inferiora …* | 52–56 | 1–14 | ¶ 1 unheaded · § 1 *Primo, de mortis inevitabili necessitate* (52, PLATE) ¶¶ 2–4 · § 2 *Secundo, de iudicii finalis …* (53) ¶ 5 · § 3 *Tertio, de poenarum infernalium …* (54) ¶¶ 6–14 |
| `Capitulum IV.` *… reflectere ad superiora …* | 56–67 | 1–27 | § 1 *De gaudio caelesti in genere* (56, PLATE) ¶¶ 1–4 · § 2 *… in specie, et primo … quae infra sunt* (58) ¶¶ 5–8 · § 3 *Secundo … iuxta se* (59) ¶¶ 9–19 · § 4 *Tertio … intra se* (62) ¶¶ 20–22 · **§ 5** *Quarto … supra se* (64, PLATE; the text layer garbles it `§ 8.`) ¶¶ 23–27 |

- **NO additamenta, NO appendix, NO scholion, NO colophon.** Four capitula, as the title's *quatuor exercitia* and
  the Prologus's four objects (*interiora, exteriora, inferiora, superiora*) say.
- ⚠ **Not every speaker turn is numbered.** p. 52 shows unnumbered paragraphs (`Isidorus⁵:` · `Anima. Audio…`) between
  numbered ones; p. 66 runs three unnumbered `Homo.` / `Anima.` turns after ¶ 27. The ¶ number is the citation unit;
  a turn is not. **Count the body on the plate at each chunk** — the text layer drops or garbles numerals (Cap. I
  shows `24, 23` for 24, 25 and no 35; Cap. II–IV likewise skip; PRED that these are OCR, not Quaracchi).
- **Who made the headings?** Unlike Opusc. I (p. 3 n. 1), **no note claims the capitulum or § titles for the
  editors**, and none disowns them. But the editors' notes show the *chapter boundaries* are their choice among
  codices: p. 44 n. 2 *Edd. antiquiores cum praenotata propositione incipiunt cap. 2.*; p. 56 n. 8 *Post hunc locum
  capitulum tertium finiunt A C I L, quos sumus secuti*; the Prolegomena's incunable says the treatise was *postea
  divisus … in quatuor partes, deinde secundum singulas materias … in varias pecias*. **Standing rule applies: no
  English sentence writes "Bonaventure divides…" from a rubric.** (Decision 6.)
- **Speaker labels (PLATE):** small caps, inline at the head of a turn: `Iɴᴛᴇʀʀᴏɢᴀᴛɪᴏ ᴀɴɪᴍᴀᴇ.` (Cap. I ¶ 1 only),
  then `Hᴏᴍᴏ.` / `Aɴɪᴍᴀ.` throughout. They carry apparatus (label variants are recorded in notes; Prolegomena § 2 c).
- **Editors' marginalia are dense** (≈ 1–3 per column: *Explicatio textus.*, *De ortu mentalis exercitationis.*,
  *Resp. Necessitas se ipsum cognoscendi.*, … and an **`Epilogus.`** marginale at Cap. IV ¶ 22, p. 64, which is a gloss,
  not a heading). Trimmed to the `## Notes` Marginalia list per the standing convention.
- ⚠ **Running heads name the incoming capitulum** on a shared leaf (p. 44's head reads `CAP. II.` above Cap. I ¶¶ 45–46),
  the *decem praeceptis* trap. Fix every span from the in-column `Capitulum N.` heading.


## Unit boundaries and forwarding (p. 498 rule: a shared leaf forwards a note only when the incoming unit's numbered BODY carries its anchor)

Every capitulum opens **mid-leaf**; there is no clean crossing between units. All the splits below were read by
**body anchor** on the plate at reduced scale (0.4×) and **must be re-derived on the plate by each builder**; a count
here is a map entry, not a hand-off.

| Leaf | Outgoing → incoming | Notes on the leaf | Split (out / in) |
|---|---|---|---|
| 29 | Prologus ¶ 4 → Cap. I ¶ 1 | 9 | **7 / 2** (n. 7 *perveniamus* ¶ 4; n. 8 *Ambrosium* ¶ 1; n. 9 ¶ 2) |
| 33 | Cap. I § 2 (¶ 9) → § 3 (¶ 10) | 8 | **1 / 7** (n. 1 *Moralibus*, ¶ 9's Gregory) — a chunk cut in the proposed manifest |
| 38 | Cap. I § 3 (¶ 28) → § 4 (¶ 29) | 9 | **8 / 1** (n. 9 ¶ 29 *contemplationis*) — a chunk cut |
| 44 | Cap. I ¶ 46 → Cap. II ¶ 1 | 7 | **5 / 2** (n. 6 *diligas*, n. 7 *Augustinus*) |
| 49 | Cap. II § 2 (¶ 12) → § 3 (¶ 13) | 10 | **6 / 4** (n. 7 *tempore*, ¶ 13) — a chunk cut; **n. 10 runs over onto p. 50** |
| 52 | Cap. II ¶ 20 → Cap. III ¶ 1 | 9 | **2 / 7** |
| 56 | Cap. III ¶ 14 → Cap. IV ¶ 1 | 9 | **8 / 1** (n. 9 *Domini*, Cap. IV ¶ 1) |
| 59 | Cap. IV § 2 (¶ 8) → § 3 (¶ 9) | 9 | **1 / 8** — a chunk cut |
| 62 | Cap. IV § 3 (¶ 19) → § 4 (¶ 20) | 8 | **7 / 1** (n. 8 ¶ 20 *remunerandum*) — a chunk cut |
| 67 | work end → Opusc. III on p. 68 | 4 + closing note | **forwards nothing**; Lignum vitae opens a fresh leaf |

**Every boundary forwards** (nine of nine, in nine different ratios). ⛔ Do not carry the tally: re-ask each on the plate.

## Apparatus

- **Density (PLATE, 17 leaves counted):** 28 = 7 · 29 = 9 · 31 = 13 · 33 = 8 · 35 = 13 · 38 = 9 · 41 = 10 · 44 = 7 ·
  47 = 12 · 49 = 10 · 52 = 9 · 54 = 9 · 56 = 9 · 59 = 9 · 62 = 8 · 64 = 8 · 67 = 4. Mean ≈ 9.1 → **planning band
  ≈ 340–380 for the work** (Opusc. I's body ran ≈ 8/page). A band, not a gate.
- ⚠ **The registers are LONG, not just numerous.** Because the Vatican interpolations were *ad calcem reiecimus*, many
  notes carry whole rejected passages (p. 62 n. 8 ≈ 30 lines; p. 64 nn. 4, 5, 8; p. 59 nn. 4–7; p. 49 n. 10). On most
  leaves the register fills **40–45 % of the page** against Opusc. I's ≈ 30 %. This raises the per-page burn (§ Burn).
- **Page-crossing runovers seen in the 17-leaf sample: five** — p. 40 → 41, p. 49 → 50, p. 53 → 54, p. 64 → 65, p. 66 →
  67. A register that opens mid-sentence is the normal case here; look at the previous leaf's foot. Gutter runovers not
  surveyed (expect them).
- **ONE register per leaf** throughout (no additamenta, so no Opusc. I p. 18 two-register leaf).
- ⚠ **p. 67's closing editorial statement** (*Quoad nostram huius opusculi editionem haec in fine observamus. Primo …
  Secundo …*, ≈ 20 lines) follows n. 4 as a new paragraph with no numeral. Either n. 4's continuation or an unanchored
  editorial note: decide on the plate at `bon-sol-c4-n20-27` (the `bon-praec-c6` unanchored-note precedent). It is the
  editors' account of their source-hunting and of relegating the *inserta supposititia* to the foot — worth rendering.
- Cross-references inside the work run both ways (p. 44 n. 2 *supra pag. 43, nota 2*; p. 67 n. 1 *supra pag. 63, notam
  6*; p. 49 n. 6 *Hug. a S. Vict. supra pag. 30, nota 7*); and **Opusc. I add4's applied corrigendum** (*Vide supra pag.
  41 in nota lineam 4*) lands here: p. 41 n. 4 is the Bernard *Pervola ad manus, pervola ad pedes, invola lateri*
  passage, for which p. 758 itself has a row (below). The ledger's `forward` on add4 should resolve once p. 41 is built.
- Gutters: NOT profiled. `colcrop.py` defaults on p. 33 = 969 / 49 px · p. 46 = 1138 / 50 px · p. 60 = 1141 / 51 px —
  **all three under the 58–64 px floor; profile every leaf per region**, as in Opusc. I. (Bands written to
  `/tmp/colcrop/vol8-p033…`, `-p046…`, `-p060…`.)

## Corrigenda (PLATE p. 758, full size and 2×): EIGHT rows on seven pages of pp. 28–67

| Page | Row as printed | Note |
|---|---|---|
| 30 | *nota 4. lin. 2. addendum* ***c. 5. n. 14.*** | ⚠ italic: in this fount the flat-topped italic **3** and **5** look alike at 2× (cf. the *38* in the p. 38 row); read the digit at 5× at build and check it against the source cited in p. 30 n. 4 |
| 31 | *nota 10. pro* ***vide infra n. 41.*** *legendum* ***vide infra n. 42. notam 2. in fine.*** | an internal cross-reference |
| 38 | *nota 6. in fine pro* ***infra n. 38.*** *substituendum* ***infra n. 39.*** | p. 38 n. 6 is plate-verified to end *Cfr. infra n. 38.* |
| 39 | *nota 1. pro locis ex Augustino ibi allatis substituatur Epist. 55. (alias 119.) c. 5. n. 8.* | replaces the Augustine loci |
| 41 | *nota 3. verba ibidem ex Augustino allegata inveniuntur Serm. 32. ad Fratres in eremo (inter opera August.).* | addendum |
| 41 | *notae 4. addendum* ***Bernard.*** *Instruction. sacerdotis (inter opera Bernardi), p. I. n. 12: Pervola manus, pervola pedes, invola latus!* | read at 1×/2×; the body p. 41 has *invola lateri*. Confirm the dot over the *i* at 5× at build |
| 50 | *nota 4. circa finem pro* ***Serm. 2.*** *legendum* ***Serm. 32.*** | ⚠ the same italic 3/5 question for "32" |
| 64 | *col. I. lin. penultima pro* ***fugendo*** *lege* ***fugiendo.*** | **a TEXT correction** (Cap. IV ¶ 22, *mundum tam potenter fugendo*; seen on the p. 64 plate) |

That is **eight rows on seven pages** (30, 31, 38, 39, 41 ×2, 50, 64), seven to the apparatus and one to the text.
Applied at build and recorded in `## Notes` (Vol VII rulings 8–9). Each builder's brief gets its own rows.

## Register (ruling 10; ruling 27 binds Opusc. I's rows here)

Counts are TEXT LAYER over the band, apparatus included, hyphenation joined; approximate. Each was checked against
`CLAUDE.md`, `vol8-pilot-setup.md` rulings 1–45 and the Opusc. I gate before being called open.

### Governed by a ruling already made (no question for Wilson)

| Latin (≈ hits) | Rendering | Authority |
|---|---|---|
| *pietas* (17) | piety, quotations too | *septem donis* gate; ruling 10 |
| *intellectus* (13) / *intelligentia* (4) | understanding / intelligence (body prose) | *septem donis* gate; narrow exception for fixed doctrines only — but see Decision 8 on the Augustinian triad |
| *caritas* (37) | charity, quotations too | Vol VII ruling 52; ruling 30 |
| *dilectio* (22) | dilection | ruling 27 (Opusc. I row) |
| *affectus* (12) / *affectio* (2) | affection | ruling 31 |
| *dulcedo* (41) / *dulcor* (1) / *suavitas* (13) | sweetness | ruling 34 (reopen only where contrasted: ⚠ check Prol. ¶ 3 / Cap. IV for *dulcedo* beside *suavitas* in one sentence at build) |
| *delectatio* (7) | delight | ruling 40; Itinerarium row |
| *contemplatio* (40) / *speculatio, speculari* (7) | contemplation / speculation | Itinerarium rows |
| *radius contemplationis* (20 *radius*) | the ray of contemplation | ruling 27's *radius intelligentiae* "ray" — **the work's leitmotif** (each capitulum turns the *radius* in one direction) |
| *virtus* (23) | power / virtue by sense (Vol VII ruling 47); "virtue" only where a passage turns on the word | ruling 39 is scoped to add4 and does not port |
| *lux* (19) / *lumen* (6 + *luminum* ×2) | light / "lumen", with the Ps. 35:10 test | *scientia Christi* ruling 2; ruling 36 — see Decision 9 |
| *excessus* (0) | — | absent (one *excedit* in a note) |
| *otium* (0) | — | absent |
| *quies / requies / quietare* (12) | rest / to quiet | ratified 2026-09-15 |
| ***vacare*** (4) | **CONTEXTUAL under the dikaisune rule, with a `tr-vacare` note; never "rest"** | ⛔ see below |

⛔ **CORRECTION TO THE BRIEF AND TO THE OPUSC. I SHEET: the fixed gloss *vacare* → "to keep leisure" is SUPERSEDED.**
`CLAUDE.md` (§ PERFECTIONE EVANGELICA, the dikaisune ruling, Wilson 2026-09-15): *vacatio/vacare* is chosen **by
context each time and footnoted** (`[^tr-vacare]`, English only), and *"This SUPERSEDES the fixed 'leisure / keep
leisure' gloss of the 2026-09-15 mysterio gate."* What survives of the earlier ruling is the negative half: **never
"rest"**. 85 chunks already carry `tr-vacare` (incl. `bon-trip-c2`, whose "keeping leisure for him" is the contextual
choice). The four sites here:
- Prol. ¶ 3 (p. 29) and Cap. IV, the unnumbered `Homo.` turn after ¶ 27 (p. 66) — Augustine, *De civ. Dei* XXII. 30. 5, ***vacabimus et videbimus …*** (twice, in two
  word orders) → "we shall keep leisure" (the `bon-praec-c4` / `bon-qmt-q7-a2` rendering of this very sentence).
- Cap. IV ¶ 21 (p. 63) — *vacabitur Dei laudibus* → "there will be leisure for the praises of God".
- Cap. II § 2, p. 48 (TEXT LAYER) — *comessationibus vacare* in a list of vices → "to give oneself to revellings": the
  **pejorative** sense, which the dikaisune ruling itself lists (*licentia vacationis* → "licence of idleness").
No Wilson decision is needed; the builder follows the ruling, one `tr-vacare` note per chunk.

### New in this work (each with a recommendation)

| Latin (≈ hits) | ⭐ Recommendation | Why |
|---|---|---|
| **Speaker labels** `Aɴɪᴍᴀ.` / `Hᴏᴍᴏ.` / `Iɴᴛᴇʀʀᴏɢᴀᴛɪᴏ ᴀɴɪᴍᴀᴇ.` | Latin as printed; English **`Soul.`** / **`Man.`** / **`The Soul's Question.`**, bold, at the head of the turn, anchors kept on the label where the plate has them | ¶ 4 names the pair *anima devota* and *homo interior*; "Man" is what *Homo* says, and the *interior* is the Prologus's gloss, not the label's word. Decision 4 |
| *exercitium* / *exercitatio* (17) | **exercise** / **exercitation** | Opusc. I as built (exercise ×16, exercitation ×3); the Prologus alternates the two words in one sentence |
| *sponsus* / *sponsa* (30) | **the Bridegroom** / **the bride** | Opusc. I as built (Bridegroom ×20); corpus elsewhere splits Bridegroom 46 / Spouse 50 files |
| *ebrietas*, *inebriare* (20) | **inebriation**, to inebriate; "drunkenness" only in the vice sense | Opusc. I as built |
| *iubilus*, *iubilatio* (12) | **jubilation** | Opusc. I as built (×2) |
| *homo interior* (2) | **the interior man** | corpus 15 files vs "inner man" 4 |
| *anima devota* | the devout soul | Opusc. I as built |
| *gaudium* (99) / *felicitas* (26) / *beatitudo* (11) | joy / felicity / beatitude | Cap. IV is a treatise on *gaudium*; keep the three apart |
| *consolatio* (24) | consolation | — |
| *generose / vitiose / gratiose* (the §§ of Cap. I) | **nobly / viciously / graciously** | the triad *per naturam / per culpam / per gratiam* must stay three parallel adverbs |
| *mens* (66) / *animus* (20) / *anima* | mind / spirit (*animus*) / soul | keeps *anima*, the speaker, unique |

## Proposed manifest (for Wilson's OK)

Unit: the capitulum, cut where needed on Quaracchi's own **§**, which always coincides with a ¶ number; ids carry the
¶ range (the Luke `-vN-M` pattern), since `cap. N. n. M` is the citation unit. `division:` = 0 for the Prologus,
N for Cap. N; `paragraphs:` = the ¶ range.

| Chunk | Div. | Pages | ¶ | Content | pp | Boundary at its end |
|---|---|---|---|---|---|---|
| `bon-sol-prol` | 0 | 28–29 | prol. 1–4 | title block + `PROLOGUS` | 1.3 | p. 29 forwards 7/2 |
| `bon-sol-c1-n1-9` | 1 | 29–33 | 1–9 | `Capitulum I.` + § 1 *Praeambulum* + § 2 *per naturam* | 3.8 | p. 33 forwards 1/7 |
| `bon-sol-c1-n10-28` | 1 | 33–38 | 10–28 | § 3 *per culpam* | 5.2 | p. 38 forwards 8/1 |
| `bon-sol-c1-n29-46` | 1 | 38–44 | 29–46 | § 4 *per gratiam* | 6.2 | p. 44 forwards 5/2 |
| `bon-sol-c2-n1-12` | 2 | 44–49 | 1–12 | `Capitulum II.` + ¶ 1 + §§ 1–2 | 5.4 | p. 49 forwards 6/4 |
| `bon-sol-c2-n13-20` | 2 | 49–52 | 13–20 | § 3 *De consolatione divina* | 3.1 | p. 52 forwards 2/7 |
| `bon-sol-c3` | 3 | 52–56 | 1–14 | `Capitulum III.` whole (§§ 1–3) | 4.3 | p. 56 forwards 8/1 |
| `bon-sol-c4-n1-8` | 4 | 56–59 | 1–8 | `Capitulum IV.` + §§ 1–2 | 3.0 | p. 59 forwards 1/8 |
| `bon-sol-c4-n9-19` | 4 | 59–62 | 9–19 | § 3 *iuxta se* | 3.6 | p. 62 forwards 7/1 |
| `bon-sol-c4-n20-27` | 4 | 62–67 | 20–27 | §§ 4–5 + the closing Anselm prayer, unnumbered dialogue turns, p. 67's editors' closing note | 4.7 | work end |

**Ten chunks, 40 pp.** Alternatives inside it (Decision 2, 3): fold the Prologus into `c1-n1-9` (Opusc. I's choice —
but there the Prologus shared Cap. I's number run; here it has its own, and the Prolegomena cite *prologo, n. 4*); or
plain capitulum ids with letters (`c1a`, `c1b`…), which lose the ¶ range from the id.

Registry: `WORKS["soliloquium"]` (book 23, tome 8, `divisionLabel: "Capitula"`, `titleEn` "Soliloquy on the Four
Mental Exercises", genre "Mystical dialogue"), added with the first chunk, divisions one at a time against the
in-place titles; `buildWorkChunkTitle` takes `Prologus` / `Cap. N` like the Itinerarium and `triplici-via`
(`build-content.mjs` l. 1531 branch). The runover ledger, `KNOWN_TOTALS_VOL8` and the census prefix get `bon-sol-`
rows as the chunks land.

## Burn estimate (hard stop 6)

Model fitted to Opusc. I's measured chunks: a fixed ≈ 160K per chunk (brief, plates, gutters, checks, commits) plus
≈ 35–40K per printed page (c1 341K / 5 pp, c3 387K / 8 pp, add1 205K / 1 p all sit on it within ≈ 5 %). The
*Soliloquium*'s registers are ≈ 15 % heavier per page (longer notes carrying the rejected interpolations), so
**≈ 160K + 46K/pp**:

| Chunk | pp | est. |
|---|---|---|
| `prol` | 1.3 | 220K |
| `c1-n1-9` | 3.8 | 335K |
| `c1-n10-28` | 5.2 | 400K |
| `c1-n29-46` | 6.2 | 445K |
| `c2-n1-12` | 5.4 | 410K |
| `c2-n13-20` | 3.1 | 305K |
| `c3` | 4.3 | 360K |
| `c4-n1-8` | 3.0 | 300K |
| `c4-n9-19` | 3.6 | 325K |
| `c4-n20-27` | 4.7 | 375K |
| **build** | **40** | **≈ 3.5M** |
| work-close gate (Opusc. I's 350K for 25 pp / 7 chunks, scaled) | | **≈ 0.45–0.5M** |
| **total** | | **≈ 4.0M (range 3.4–4.4M)** |

Folding the Prologus into `c1-n1-9` saves ≈ 0.15M. Against Opusc. I's approved ≈ 2.4M for six chunks + gate, this is
≈ 1.7× for 1.6× the pages. One Opus agent per chunk, sequential, as ruling 17.

## Traps (do not re-derive)

- **Every unit boundary is a shared leaf and every one forwards** (nine of nine) — and every ratio differs. Re-ask each.
- **Speaker labels are text with apparatus**, and the codices mis-assign them; transcribe the label the plate prints,
  never the one the sense suggests, and keep any anchor on the label.
- **Unnumbered turns** stand between numbered ¶¶; a chunk's `paragraphs:` range is the numerals, not the turns.
- **Rejected Vatican interpolations are in the footnotes** (not additamenta): long notes, many page-crossing runovers.
- **The `vacare` rule is the dikaisune rule** (above), not the fixed gloss the earlier sheets quote.
- **The p. 64 corrigendum corrects the TEXT** (*fugendo* → *fugiendo*); the other seven touch notes.
- **The italic 3 and 5 are not separable at 2×** in this fount (p. 758 rows for pp. 30, 50; and any italic reference).
- **Running heads name the incoming capitulum** on a shared leaf.
- **Gutters: all three defaults sampled are under 60 px.** Profile every leaf, per region.
- **Two `Epilogus.` marginalia** (p. 62 at ¶ 19, p. 64 at ¶ 22) are glosses, not headings; there is no epilogue unit.
- Plates pp. 29–67 (39 files, 106 MB) are in `raw/vision/vol8/`, left in place for the build; delete after the
  work-close gate as at Opusc. I (ruling 44 pattern), keeping p. 68 for the *Lignum vitae*.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build the *Soliloquium* (10 chunks + gate, ≈ 4.0M tokens), one Opus agent per chunk, sequential?**
   ⭐ **go** (Opus, as Opusc. I). *Alt:* hold.
2. **Prologus: its own chunk `bon-sol-prol` (division 0), or folded into the first Cap. I chunk?** ⭐ **separate** — its
   ¶ run is its own (*prol. n. 1–4*), which is why Opusc. I's fold reasoning does not carry. *Alt:* fold (saves ≈ 0.15M).
3. **The ten-chunk manifest above, with ¶-range ids (`bon-sol-c1-n10-28`…)?** ⭐ **yes**. *Alt:* letter ids (`c1a`…).
4. **Speaker labels: Latin as printed, English `Soul.` / `Man.` (and `The Soul's Question.` once)?** ⭐ **yes**.
   *Alt:* keep `Anima.` / `Homo.` in the English too (ruling 16's fixed-label logic).
5. **English title "Soliloquy on the Four Mental Exercises", slug `soliloquium`, book id 23?** ⭐ **yes**.
6. **Headings: no `tr-headings` note (no note in this work claims or disowns them), the boundary notes recorded in
   `## Notes`, and the standing "no 'Bonaventure divides'" rule?** ⭐ **yes**. *Alt:* a `tr-headings` note saying the
   division into four exercises and §§ varies in the codices (Prolegomena § 2; p. 44 n. 2; p. 56 n. 8).
7. **The genuine verdict needs no attribution label** (Prolegomena § 2 a, *Genuinum*); the rejected interpolations are
   rendered as the apparatus they are, nothing chunk-level. ⭐ **agree**.
8. ***memoria, intelligentia et voluntas* (Cap. I ¶ 3, p. 30, in a quoted meditation that goes on *Intelligentia ipsum intueor…*): the rule's "memory, intelligence and will"** — against
   `bon-itin-c3`'s "memory, understanding and will" for the same Augustinian triad, built before the *septem donis*
   ruling. ⭐ **rule** (intelligence; the Itinerarium not reopened). *Alt:* follow the Itinerarium.
9. ***Pater luminum* (Iac. 1:17, Prol. ¶ 1, echoed in ¶ 4's *Patrem luminum invocando*): "the Father of lights"?**
   The Ps. 35:10 test would deny the exemption, because ¶ 4's body prose reuses the phrase; but what ¶ 4 reuses is the
   divine title, not the *lux / lumen* distinction (no *lux* stands near). ⭐ **lights** (both sites, one line in
   `## Notes`). *Alt:* "the Father of lumens" by the test as written. The other six *lumen* sites take the test per site.
10. **New register rows as tabled** (exercise / exercitation; Bridegroom / bride; inebriation; jubilation; the
    interior man; joy / felicity / beatitude; nobly / viciously / graciously; mind / spirit). ⭐ **ratify** (provisional
    until the work-close gate, as Opusc. I's were).
11. **p. 67's unnumbered closing statement of the editors: rendered as an editorial note at the work's end?**
    ⭐ **yes** (the form — n. 4's continuation or its own unanchored note — fixed on the plate at the last chunk).
