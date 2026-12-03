# Opusc. XI *Apologia pauperum contra calumniatorem*: mini-pilot scouting (2026-12-03)

The Opusc. X close (ruling 354) requires this pilot and its own "which model, and go?". **Scouting only. No chunk was
built, no registry or site code touched, no plate deleted.** Model: Sonnet (Wilson: "go for sonnet"). Facts are labelled:
- **PLATE**: read on the 300 dpi leaf (pp. 233–330 extracted to `raw/vision/vol8/`, 98 leaves). Read at ≈0.45× as
  two-leaf sheets: **pp. 233–240, 251–252, 257–258, 265–266, 271–272, 285–286, 293–294, 303–304, 309–310, 315–316,
  329–330**, i.e. the front matter, every capitulum opening and the END. The other leaves were NOT read; their notes,
  anchors and runovers are for the builder. It is not a proofing pass.
- **TEXT LAYER**: `raw/doctorisseraphic08bona_djvu.txt`, band **L52765 → L68121**, ≈ 92.4K words, apparatus included.
  Predictions only. Per-capitulum word counts are by line band, so ±2 %.
- **PRED**: a prediction.

Chosen economy: boundaries and word counts from the text layer, plates only where a boundary has to be fixed
(computation before vision). The format is a shortened `vitis-mystica-pilot-scouting.md`.

## Identity

- **Display heading (PLATE p. 233):** `OPUSCULUM XI.` / **`APOLOGIA PAUPERUM`** / `CONTRA CALUMNIATOREM` / ornamental rule,
  all **unanchored**; then centred `PROLOGUS ¹.` **anchored** (n. 1 on the same page). Printed after the heading the
  *Prologus* runs ¶¶ 1–3 (p. 233 into p. 234 top-left).
- **p. 233 n. 1 is a long editorial scholion** (≈ one full column-and-a-half of the apparatus, ¶¶ 1–4): the Paris
  controversy (Alexander IV's condemnation of William of St-Amour, 5 Oct 1256); the adversary's libel *Tantum sibi
  praesumtionis assumserunt quidam homines* and its authorship (Gerardus/Giraldus de Abbatisvilla, Bertrand de Bayonne,
  Thomas of York; Cod. Burghesianus); and **¶ 4: written after Bonaventure became Minister General and "certainly not
  before 1269"** (from *sexaginta annos et amplius*, c. 12). It must be carried whole (see Decision 2).
- **Authorship: GENUINE.** Prolegomena C. I § 1 (TEXT LAYER L8451 ff.): *inter certissima s. Doctoris opera*; Ubertino
  de Casale, Raymund, Michael of Cesena, the XXIV Generals' Chronicle and Bartholomew of Pisa cite it; codices of the
  13th c. name him. **No attribution label (contrast Opusc. X's Additamenta).** The occasion and the 1269 terminus are
  in the Prolegomena § 1 b. Codices: Assisi 121 (G), Laurentianus (A, second hand names Thomas of York), B C D E F G
  (sigla as in the body's apparatus), plus Vat. and **ed. 1 / ed. 2** (the early printed collections).
- **Inbound citations (grep vols 1–8):** `vol1/bon-sent-I-proleg.md`, `vol3/bon-sent-III-d30-a1-q1.md`,
  `vol5/bon-qpe-q2-a3.md`, `vol5/bon-qpe-q4-a3.md`, `vol7/bon-luc-c6-v27-31.md` (matches the "13 in 5" of the setup sheet).
  Outbound: the *Apologia* cites Vol V (*Qq. disputatae de perfectione evangelica*) by tome and page throughout; the
  builder's crossref pass will bind these.

## Structure (PLATE: leaves named above; TEXT LAYER band)

The work is **four *responsiones*, each in three *particulae* = twelve capitula** (Prologus ¶ 3 and p. 234 *CAPITULA*).
**Every capitulum opens MID-PAGE** (except VII, at the head of p. 272) with the full-measure centred
`CAPITULUM N.` (**unanchored**) and an italic two-line subtitle *"Xae responsionis Nta particula Nmumque capitulum, in
quo …"* (**unanchored; no anchor seen on any of the twelve**). Paragraphs are numbered 1…n, restarting at each capitulum.

| Division | Pp. | Opens (PLATE) | Words (TEXT LAYER) |
|---|---|---|---|
| Prologus ¶¶ 1–3 + *Capitula huius opusculi* + *Explic. capitula* | 233–235 top | p. 233 heading | ≈ 1.6K |
| **Cap. I** (resp. 1, part. 1) | 235–239 | p. 235 head of leaf, ¶ 1; ends ¶ 11 on p. 239 | ≈ 4.0K |
| **Cap. II** (1, 2) | 239–244 | p. 239 ≈ 0.45 down (left leaf, below Cap. I's ¶ 11) | ≈ 4.8K |
| **Cap. III** (1, 3) | 244–252 | p. 244 (≈ 0.17–0.25), ¶¶ to 26 on p. 251 (¶ 24–26 seen) | ≈ 7.3K |
| **Cap. IV** (2, 1) | 252–257 | p. 252 ≈ 0.18 down | ≈ 5.1K |
| **Cap. V** (2, 2) | 257–266 | p. 257, bottom of the left column's last line | ≈ 8.3K |
| **Cap. VI** (2, 3) | 266–272 | p. 266 ≈ 0.42 (¶ 31 above it is Cap. V's last) | ≈ 5.3K |
| **Cap. VII** (3, 1) | 272–286 | p. 272 top (head of leaf), ¶ 1 | ≈ 13.6K |
| **Cap. VIII** (3, 2) | 286–294 | p. 286 ≈ 0.17 (three lines of Cap. VII above) | ≈ 8.1K |
| **Cap. IX** (3, 3) | 294–304 | p. 294 ≈ 0.5 (¶ 23 above is Cap. VIII's) | ≈ 9.1K |
| **Cap. X** (4, 1) | 304–310 | p. 304 ≈ 0.2 | ≈ 6.4K |
| **Cap. XI** (4, 2) | 310–316 | p. 310 ≈ 0.7 (¶ 19 above is Cap. X's) | ≈ 5.0K |
| **Cap. XII** (4, 3) | 316–330 | p. 316 ≈ 0.3 | ≈ 13.9K |

(Words sum to 92.4K = the setup sheet's 92.2K.) Capitulum VII and XII are about 14K each, the longest units.

- **Every shared leaf carries one continuous note run across the boundary**, so the builder has to split the counted
  notes at each opening. Seen on p. 239: n. 1–5 belong to Cap. I ¶ 11, n. 6–9 to Cap. II ¶ 1–2 (n. 4 *voluisset*/
  *humiliter attendere* and n. 5 *errorem*/*rigorem* sit in ¶ 11). Do the same count on pp. 244, 252, 257, 266, 286, 294,
  304, 310, 316 (not read here).
- **Capitulum numbers:** paragraph runs seen: I ¶¶ 1–11; II ¶ 1–6+; III up to ¶ 26 on p. 251 (its last ¶ not seen);
  V ¶¶ 1–31?; VII ¶¶ 39–40 on p. 285; **VIII ¶ 23 on p. 294** (its last); **X ¶¶ 1–4 p. 304, ¶¶ 13–16 p. 309, ¶ 19
  p. 310 (its last)**; XI ¶¶ 15–17 p. 315; **XII ¶¶ 38–41 pp. 329–330, ¶ 41 = last of the work**. The TEXT LAYER gave
  no reliable last-¶ counts (footnote numbers pollute the regex): the builder fixes each on the plate.
- **Marginalia on nearly every paragraph** (outer margin, small caps/italic rubrics: *Mandata legislatoris, Notandum,
  Primo, Secundo, Epilogus, Corollarium*, patristic names *Augustinus / Gregorius / Hieronymus / Ambrosius*, *Error 1–3*,
  *Blasphemia in Christum* …). Both scan edges clip many (pp. 233, 239, 251, 265, 271, 293, 329 all clipped at the
  left). Ruling 125's form applies: brackets for supplied letters, `[…]` for unrecoverable heads.

## The work's END (PLATE p. 330, fixed positively)

¶ 41 *Haec idcirco diximus, non quia commendemus effrenatam mendicantium multitudinem … Desinat igitur persecutor hic
pauperum a malignis calumniis … Confitebor Domino nimis in ore meo et in medio multorum laudabo eum; quia astitit a
dextris pauperis, ut salvam faceret a persequentibus animam meam. Amen.*, then centred small caps
**`EXPLICIT APOLOGIA PAUPERUM.`**, then a printed ornament; the rest of the leaf is blank apart from the apparatus
(n. 1–4, p. 330; n. 4 is the long Ps. 108 note). **No Additamentum, no appendix.** p. 331 is Opusc. XII
(*Epistola de tribus quaestionibus*), not extracted. **Next heading to guard:** none inside this work.

## Apparatus (PLATE sampled: 26 leaf-sides)

Per-leaf note counts, PLATE: p. 235 8 · 236 10 · 237 7 · 238 11 · 239 9 · 240 13 · 251 13 · 252 10 · 257 7 · 258 14 ·
265 7 · 266 8 · 271 9 · 272 11 · 285 9 · 286 10 · 293 12 · 294 7 · 303 8 · 304 10 · 309 11 · 310 9 · 315 5 · 316 12 ·
329 9 · 330 4. **Mean 9.3 → PRED ≈ 900–1,000 notes** in 98 leaves (the Vitis body was ≈ 937 notes in 76.7K words).
No exact count is claimed; the builder counts every leaf.

Note types (PLATE, all seen at least once): **collation notes** (*Ita A B C D; edd. …*, *Cod. G …*, *Vat. et ed. 2 …*,
"supplevimus", "Textus originalis … addit"); **source locators** (Gregorius, Hieronymus *ad Demetriadem / contra Iovinianum /
contra Vigilantium*, Augustinus, Bernardus *De Consideratione / ad fratres de Monte Dei*, Glossa *ordinaria*, Lyranus,
Beda); **inter-capitulum cross-references** (*Cfr. supra c. 7. n. 9–12*, *supra pag. 233, nota 1*, *tom. V. pag. 209*);
**the originals' text** (*textus originalis* = the adversary's libel as quoted: long notes at pp. 233, 257, 303);
and **editorial scholia** (Prologus n. 1 ¶¶ 1–4; p. 235 n. 8 on the second-hand attribution; p. 330 n. 4).
The vol. 8 apparatus checker applies as before.

## Register (rulings 10, 27, 63, 89, 96, 116, 145, 171, 200, 233, 270 and the Vol V *Perfectione evangelica* rulings bind)

Counts from the TEXT LAYER (hyphenation joined, apparatus included; whole work): *perfect-* 910 · *imperfect-* 192 ·
*paupertas* etc. 204 · *possessio* 82 · *religio* 54 · *mendic-* 44 · *penuri-* 40 · *dominium* 32 · *proprietat-* 40 ·
*condescens-* 36 · *calumni-* 23 · *eleemosyn-* 23 · *renunti-* 23 · *abdicat-* 47 · *loculi* 22 · *usus* 19 · *abrenunti-* 6.

| Latin | Proposed rendering | Authority / note |
|---|---|---|
| *perfectio / perfectus / imperfectus* (≈ 1,100) | perfection / perfect / imperfect, one-to-one | Vol V *Perfectione evang.* usage; **the work's own definition (Cap. II ¶ 2: *perfectio huius vitae est, non ut peccatum non habeamus, sed ne regnet in nostro mortali corpore*) must read the same everywhere** |
| *condescensio / condescendere* (36) | condescension | Cap. I's theme (Christ's, the infirm's). One word. |
| *paupertas*, *penuriosa paupertas* (Cap. VII/IX title) | poverty; *penuriosa* "penurious" or "of want", **for a ruling** | Cap. IX's *duodenaria praerogativa* |
| *abdicatio / abrenuntiatio / renuntiatio* (≈ 76) | **three words kept apart: abdication / abrenunciation / renunciation**; the text distinguishes them (Cap. IX ¶ 1 *abdicatio proprietatis*; Cap. XI *renuntiare non est perfectioni contrarium*) | check the census before ruling |
| *dominium / usus / proprietas / possessio / ius* | ***dominium* split by sense; *ius/lex* held**; *usus* = "use", *proprietas* "ownership", *possessio* "possession" | **Perfectione evangelica rulings (`b50fb91`) bind; the census is per site, as then** |
| *loculi* (22; *religio carentium loculis*, Cap. X) | **"purses"? or "money-boxes"** (*Iudas loculos habebat*, John 12:6); `tr-` tag if one word is held | for a ruling |
| *Religio / Religiosus* (54) | "the religious life" / "religious"; the Order's own sense (*Ordo Minorum*) held | ruling 10 usage |
| *calumniator, calumnia* | calumniator, calumny; **the adversary is never named in the text** (Prologus n. 1 discusses who) | — |
| *responsio / particula / capitulum* | response / part / chapter | the text's own scheme; keep the Prologus ¶ 3's *quadruplex … tripartita* |
| *infirmus / infirmitas* | infirm / infirmity (Cap. I) | cf. Vitis rows |
| *eleemosyna / eleemosynae* | alms | Vol V |
| *mendicus / mendicitas* | beggar / begging; *Fratres Minores* "Friars Minor" | Vol VII/VIII usage |
| Scripture | Douay, "so printed" Vulgate departures noted per site | rulings 55, 89, 233 |

## Traps (do not re-derive)

- ⛔ **Offset +132** from p. 69: PDF = printed + 132 (`extract-pages.py --volume vol8` is already wired; it worked for
  pp. 234–330 first time). p. 233 was already on disk.
- ⚠ Signature marks (*30*, *33*, *34*, *42* with *S. Bonav. — Tom. VIII.*) at the foot of pp. 233, 257, 265, 329:
  **printer's gathering signatures, not folios, not notes**.
- ⚠ The textus originalis notes quote the *adversary's libel* (not Bonaventure); translate as the editors' quotation, in
  the apparatus register, never as body.
- ⚠ A capitulum opens in the middle of a leaf; counting notes by leaf alone will assign Cap. N's first notes to Cap. N−1.
- ⚠ Cross-refs to Vol V pages (*tom. V. pag. 209, 351*) bind through the crossref pass; page numbers are Quaracchi's.

## Proposed manifest (for Wilson's OK)

**15 chunks**, one per division, with the two ≈ 14K-word capitula cut in two at a paragraph boundary near their
midpoints (the cut ¶ to be fixed on the plate at the build); sizes ≈ 1.6–9K words, matching the Vitis chunks:

`bon-apol-prol` (Prologus + *Capitula* list, pp. 233–235) · `bon-apol-c1` · `c2` · `c3` · `c4` · `c5` · `c6` ·
`c7-a` · `c7-b` · `c8` · `c9` · `c10` · `c11` · `c12-a` · `c12-b`.
All Tier 2, "approve all" gate at the work's close, three-step ledger at the gate, `VOL8_WORKS` row with `complete: true`.
Classis II heading (**Classis II: *Opuscula ad Ordinem spectantia*, Opusc. XI–XV**, Prolegomena C. I § 1 intro) arrives with
the first chunk's `WORKS` row; the exact Latin of the Classis heading is taken from the printed leaf at p. 233's facing
Prolegomena page (**to be fixed, not guessed**).

## Burn estimate (hard stop 6)

Vol VIII's measured rate was 40–50M tokens for ≈ 382K words (≈ 105–130 tok/word all-in: read, build, gate, apply).
For 92.4K words → **≈ 10–12M all-in** (**PRED**). The Vitis mystica is the nearest measured case (76.7K words incl.
Additamenta, ≈ 6.6M all-in, so ≈ 86 tok/word) and gives **≈ 8M** on its rate. Reasonable band: **8–12M**.
The scouting itself cost ≈ 0.25M tokens. Not part of the estimate: none of Wilson's rulings.

## Plates

pp. 233–330 extracted at 300 dpi to `raw/vision/vol8/p-NNN.png` (98 leaves, ≈ 0.2 GB). **None deleted** (ruling 125 /
plate discipline: delete per work at its close). Two-leaf scouting sheets sit in the session scratchpad and are disposable.

## Decisions for Wilson (each one word; ⭐ = recommendation)

1. **Chunking: 15 chunks as above (VII and XII each split in two)?** ⭐ yes / or one per capitulum (13 chunks, the two long ones whole).
2. **Prologus n. 1 (the editors' scholion, ¶¶ 1–4, ≈ 0.6K words incl. dating *non ante 1269*) translated in full?** ⭐ yes (editorial apparatus, as for Opusc. IV's/V's introductory notes).
3. **Perfectione evangelica rulings (dominium split by sense; *ius/lex* held) bind here?** ⭐ yes.
4. **Register: *abdicatio / abrenuntiatio / renuntiatio* kept as three words; *loculi* = "purses"?** ⭐ yes to both, to be tested on the census at the first chunk.
5. **Which model builds, and go?** ⭐ Sonnet for the build chunks as in Opusc. I–X (**≈ 8–12M all-in**); Wilson's rulings at the gate. Say "go" or name another tier.
