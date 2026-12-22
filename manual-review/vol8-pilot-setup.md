# Vol VIII — load + pilot setup (2026-11-25, Fable; scouting session, nothing built)

Everything below is labelled by how it was got: **PLATE** (read on a 300-dpi plate, at reduced scale unless said),
**TEXT LAYER** (measured on the PDF's text layer, which repeats the scan's errors), or **PREDICTION**.
Nothing here is a chunking decision or a ruling: § "What the pilot has to decide" lists the questions with a
recommendation each, and they are proposals until Wilson answers. **Vol VIII ruling numbering restarts at 1 in this
file** (Vol VII's ran 1–229 in `vol7-pilot-setup.md`); rulings are appended below the Traps section as they are given.
Standing warning: *a work map's description of an unopened work is a guess wearing a table cell.*

## Loaded

- Source: Internet Archive `doctorisseraphic08bona` (archive.org metadata: `volume: t.8`; identity confirmed by the
  title leaf's `OPUSCULA HUIUS TOMI`, the imprint `MDCCCXCVIII`, and the sheet signature `S. Bonav. — Tom. VIII.` at
  the page feet, TEXT LAYER). `raw/doctorisseraphic08bona.pdf` (88.2 MB, **898 pp**) +
  `raw/doctorisseraphic08bona_djvu.txt` (6.2 MB, 143,189 lines), both gitignored.
- ⛔ **THE OFFSET IS TWO-VALUED. `pdf = printed + 130` for printed 1–68; `pdf = printed + 132` from printed 69 on.**
  An unnumbered plate leaf stands between pp. 68 and 69: **PDF 199 is the engraved *Lignum vitae* tree** (PLATE,
  read), **PDF 200 its blank verso.** Folios read on the plate at 69, 229, 579, 678 (all agree with +132); the
  text-layer folios agree at 435 leaves after the plate and at every leaf before it, the disagreements being digit
  misreads of the usual kind (`13` for 15, `368` for 568, `848` for 348). No second step was found (TEXT LAYER).
- Pages are **2130 × 3317 px at 300 dpi NATIVE** (Vol VII's were 2476 × 3921 at 300). ⚠ A different leaf size again:
  no pixel figure carries from Vol VII. Two-column with a printed centre rule, outer-margin marginalia, per-page
  footnote register: the same Quaracchi furniture.
- Tooling wired this session: `tools/extract-pages.py --volume vol8` (a new optional `offset_steps` field on
  `VolumeConfig` carries the step at p. 69; printed 1–758) and `tools/colcrop.py` (`auto` gutter for `vol8`).
  `vol8/` and `raw/vision/vol8/` created. **NOT yet wired:** `site/scripts/build-content.mjs` `VOL_DIRS` and the
  registry entries (next free `book:` is **22**), `tools/build-citations.py` `VOLUME_COMPLETE`, the `check-vol5-*` /
  census `VOLUMES` lists, `site/scripts/build-progress.mjs` (its Tome VIII row says 676 pp. and "1898" already).
  Do these when the first chunk lands, not before.
- ⚠ The unnumbered plate leaf cannot be asked for by printed number. Pull it with
  `pdftoppm -f 199 -l 199 -r 300 -png raw/doctorisseraphic08bona.pdf <out>`.
- Plates pulled at 300 dpi (regenerable, gitignored): pp. 1, 2, 3, 68, 69, 229–233, 579–583, 678, 679, 758.

## The volume: twenty-four opuscula in two classes, and an appendix of seven

Front matter (PDF 1–130): the title leaf's `OPUSCULA HUIUS TOMI`; **Prolegomena pp. VII?–CXXIII** (three capita:
C. I the genuine mystical works, C. II the genuine works on the Order, C. III the doubtful and spurious; a § per
opusculum); **p. CXXIV** `TABULAE CODICUM`. The Prolegomena are editorial and are not chunked, as in Vols V–VII.
They are ≈ 115 pp and carry each work's attribution verdict: **each mini-pilot reads its own §.**

Start pages are the title leaf's (TEXT LAYER, each confirmed by the display heading `OPUSCULUM N.` standing at the
head of that PDF page). Spans are start-to-next-start. Words are the text layer's, apparatus included.

### Classis I. Opuscula mystica (half-title p. 1, blank p. 2 [0.0010 % dark]; body 3–229; p. 230 blank [0.0004 %])

| Opusc. | Work | Pages | pp | ≈ words | Divisions seen (running heads / in-column headings, TEXT LAYER) |
|---|---|---|---|---|---|
| I | *De triplici via, alias Incendium amoris* | 3–27 | 25 | 24.4K | Prologus + Cap. I–III (§§ within each); **Additamenta I–III from p. 18** ⛔ *corrected at the pilot: FOUR, I–IV (IV on p. 23)* |
| II | *Soliloquium de quatuor mentalibus exercitiis* | 28–67 | 40 | 39.5K | Prologus + Cap. I–IV (§§ within each) |
| III | *Lignum vitae* | 68–87 | 20 | 16.9K | Prologus (68–70; `EXPLICIT PROLOGUS, INCIPIT TRACTATUS` p. 70; the capitula list p. 70) · *De mysterio originis / passionis / glorificationis*, Fructus I–XII · `EXPLICIT LIGNUM VITAE` p. 86 · **Additamentum 86–87** · ⭐ the unnumbered tree plate after p. 68 |
| IV | *De quinque festivitatibus pueri Iesu* | 88–98 | 11 | 10.2K | Prologus + Festivitas I–V · `EXPLICIT` p. 95 · **Additamenta I–II 95–98** |
| V | *Tractatus de praeparatione ad Missam* | 99–106 | 8 | 7.0K | Prologus + Cap. I–II (§§ in Cap. I) |
| VI | *De perfectione vitae ad Sorores* | 107–127 | 21 | 19.7K | Prologus + Cap. I–VIII |
| VII | *De regimine animae* | 128–130 | 3 | 2.7K | undivided |
| VIII | *De sex alis Seraphim* | 131–151 | 21 | 18.3K | Prologus + Cap. I–VII · **Additamentum p. 151** |
| IX | *Officium de passione Domini* | 152–158 | 7 | 5.2K | a liturgical office: *Ad Matutinum, Laudes, Tertiam, Sextam, Nonam, Vesperas, Completorium* |
| X | *Vitis mystica seu Tractatus de passione Domini* | 159–229 | 71 | 76.4K | Prologus + Cap. I–XXIV (159–189) · **Additamenta I–VI, pp. 189–229 (≈ 40 pp, more than half the opusculum)** · `Explicit liber, qui dicitur Vitis` p. 229 (PLATE) |

### Classis II. Opuscula ad Ordinem spectantia (half-title p. 231, blank p. 232 [0.0006 %]; body 233–579)

| Opusc. | Work | Pages | pp | ≈ words | Divisions seen |
|---|---|---|---|---|---|
| XI | *Apologia pauperum contra calumniatorem* | 233–330 | 98 | 92.2K | Prologus · the capitula list (`EXPLICIUNT CAPITULA. INCIPIT TRACTATUS` p. 234) · Cap. I–XII (four *responsiones*, each in *particulae*) |
| XII | *Epistola de tribus quaestionibus ad magistrum innominatum* | 331–336 | 6 | 5.6K | one letter |
| XIII | *Determinationes quaestionum circa Regulam FF. Minorum* | 337–374 | 38 | 33.4K | Prologus · Pars I, Quaest. I–XXVII (337–355) · Pars II (356–374; the index shows Quaest. I–XV at least, count it) |
| XIV | *Quare Fratres Minores praedicent et confessiones audiant* | 375–385 | 11 | 10.3K | `EXPLICIT` p. 381 · **Additamentum 381–385** |
| XV | *Epistola de sandaliis Apostolorum* | 386–390 | 5 | 4.8K | one letter |
| XVI | *Expositio super Regulam Fratrum Minorum* | 391–437 | 47 | 46.8K | Cap. I–XII (the Rule's twelve chapters) |
| XVII | *Sermo super Regulam Fratrum Minorum* | 438–448 | 11 | 10.5K | one sermon |
| XVIII | *Constitutiones generales Narbonenses* | 449–467 | 19 | 15.7K | Prologus · Rubrica I–XII · *Definitiones* p. 464 · **Additamentum p. 467** |
| XIX | *Epistolae officiales* | 468–474 | 7 | 5.6K | Epistola I–VI or VII (the running heads reach VII; headings seen for I, II, III, V, VI: count them) |
| XX | *Regula novitiorum* | 475–490 | 16 | 14.7K | Prologus? + Cap. I–XVI |
| XXI | *Epistola continens viginti quinque memorialia* | 491–498 | 8 | 6.2K | Prologus + 25 numbered *memorialia* |
| XXII | *Epistola de imitatione Christi* | 499–503 | 5 | 4.6K | one letter |
| XXIII | *Legenda sancti Francisci* (the *Legenda maior*) | 504–564 | 61 | 53.3K | Prologus 504–505 · `INCIPIT VITA BEATI FRANCISCI` · Cap. I–XV to p. 549 · *Miracula post transitum* 549–564 |
| XXIV | *Legenda minor sancti Francisci* | 565–579 | 15 | 10.9K | `INCIPIT MINOR VITA` · chapters of *lectiones* (not visible in the running heads: read the plate) · `EXPLICIT MINOR VITA` p. 579 |

### Appendix plurium opusculorum quae sunt dubia (p. 580 blank [0.0001 %]; half-title p. 581; blank p. 582 [0.0012 %]; body 583–678)

| Opusc. | Work | Pages | pp | ≈ words | Divisions seen |
|---|---|---|---|---|---|
| App. I | *Speculum disciplinae* | 583–622 | 40 | 44.2K | Prologus · Pars I to p. 614 (`EXPLICIT PRIMA HUIUS OPUSCULI PARTICULA`) · Pars II 615–622 |
| App. II | *Speculum conscientiae* | 623–645 | 23 | 24.1K | Prooemium + Cap. I–III(+) + Epilogus |
| App. III | *Summa de gradibus virtutum* | 646–654 | 9 | 8.6K | ≈ 26+ short capitula (*Gradus …*, per the Index generalis) |
| App. IV | *Collatio de contemptu saeculi* | 655–657 | 3 | 2.8K | one piece |
| App. V | *Compendium de virtute humilitatis* | 658–662 | 5 | 5.5K | — |
| App. VI | *Epistola ad quendam novitium insolentem* | 663–666 | 4 | 3.6K | one letter |
| App. VII | *Rhythmica* | 667–678 | 12 | 9.5K | **verse**: *Philomena* (to p. 674), *Hymnus de septem verbis Domini in cruce* (to p. 676), *Corona B. Mariae Virginis* (V., 677–678; `Explicit` p. 678, PLATE) and two more pieces before it (the Corona is numbered V) |

Back matter: **pp. 679–750 Index alphabeticus** (Tome VIII only, as far as the running heads show) ·
**pp. 751–757 Index generalis** (the detailed contents: every capitulum, §, quaestio and fructus with its page; the
text layer scrambles its columns badly, so each mini-pilot reads its own work's entries on the plate) ·
**p. 758 `CORRIGENDA ET ADDENDA`** · PDF 891 the *Imprimatur* (9 May 1898).

**Totals (TEXT LAYER):** the 24 opuscula ≈ **535K words over 575 pp**; the Appendix ≈ **98K words over 96 pp**;
together ≈ 633K words, against Vol VII's ≈ 543K (Luke 497K + Appendix 46K). **Vol VIII is about one-sixth larger
than Vol VII, and it is 31 works where Vol VII was three.**

**Every one of the 31 works opens at the head of a fresh page** (the `OPUSCULUM N.` display stands first on its PDF
page in all 31, TEXT LAYER; p. 3 and p. 583 seen on the plate). So no leaf is shared between two works and no
footer register is split between two works. ⚠ Inside a work the old rule still holds: capitula fall mid-page.

## Structure signals

- **Numbered paragraphs run continuously through a whole opusculum, across Prologus and capitula** (PLATE p. 3:
  ¶ 1 is the Prologus, ¶ 2 opens `Capitulum I.`; p. 229: the *Vitis mystica* ends in ¶ 177). The editors' own
  cross-references use it: *Cfr. supra Opusc. III. Lignum vitae, n. 35* (p. 229 n. 4). **The citation unit of this
  volume is `Opusc. N. … n. M`**, not chapter + number as in Vol V's works.
  ⛔ **CORRECTED AT THE OPUSC. I PILOT (2026-11-25, PLATES pp. 3, 7, 8, 11): NOT TRUE OF OPUSC. I.** There ¶ numbers
  restart at each capitulum: Prologus ¶ 1 + Cap. I ¶¶ 2–19 (one run), Cap. II ¶ 1 ff. (p. 8), Cap. III ¶ 1 ff.
  (p. 11, ends ¶ 14 on p. 18). The Prolegomena cite it so (*cap. 3. n. 12*, *cap. 3. n. 7*). The *Vitis mystica*
  and *Lignum vitae* evidence stands for those works. **The numbering scheme is a per-work fact, read at each
  work's mini-pilot. It is not a volume rule.**
- ⭐ **`PROLOGUS¹` on p. 3 CARRIES AN APPARATUS ANCHOR** (PLATE, reduced; re-read at full size at the pilot). Note 1
  is on the work's title and on a second prologue, *Evigilans vero animam meam*, "qui certissime spurius est",
  which the editors print after the work as Additamentum I; it also says ***Inscriptiones capitulorum et
  paragraphorum in plerisque codd. desunt, in aliis inter se non conveniunt; unde a nobis aliae aptiores textui
  additae sunt.*** So in Opusc. I **the chapter and § headings are the editors'**, by their own word. Ask the same
  question of each work before treating its headings as text.
- **The Additamenta are the editors' way of printing what they judge not to be the author's**: rejected prologues,
  interpolated chapters, alternative endings. They stand after seven works (I, III, IV, VIII, X, XIV, XVIII), each
  under an `ADDITAMENTUM` heading, ≈ 65 pp in all, of which the *Vitis mystica*'s six are ≈ 40. What each one is
  has NOT been read: that is in the notes and in the Prolegomena.
- **Genres, in the order the corpus has met them:** treatise by capitulum (I–VI, VIII, X, XX; the Apologia's
  chapters are 5–13 pp each) · the *quaestio*, in a short question-and-answer form with no *videtur / contra*
  apparatus visible on the text layer (XIII: read one on the plate) · the letter (XII, XV, XIX, XXI, XXII, App. VI)
  · a rule commentary by the Rule's chapters (XVI) · a sermon (XVII) · **three new to the corpus: legislation
  (XVIII, rubrics and definitions), hagiography (XXIII, XXIV: narrative chapters, a miracle collection, liturgical
  *lectiones*), and liturgy and verse (IX the Office; App. VII the *Rhythmica*; the verses inside the *Lignum
  vitae*).**
- **The tree plate (PDF 199) carries text**: the three bands *Origo / Passio / Glorificatio*, the twelve fruits with
  four leaves each (48 labels), the quatrain *O crux, frutex salvificus*, and Apoc. 22 around the root. It is an
  1898 engraving, public domain like the rest.
- Marginalia are present as before (p. 3: *Triplex intellectus…*, *Notandum.*, at the outer margins; clipped at
  the binding edge on this leaf).
- Running heads: `OPUSCULUM N. <TITLE>. <DIVISION>.` The opusculum numbers restart at I in the Appendix
  (`OPUSCULUM VII. RHYTHMICA.` is App. VII): **a running head's numeral does not say which series it is in.**

## `CORRIGENDA ET ADDENDA` (p. 758; read on the plate at reduced scale: RECOUNT at full size before use)

One general note (*pro* Cremisani *et* Medelcii *semper legendum est* Cremifani *et* Mellicii), three entries for
the Prolegomena (pp. LXX, LXXVI, XCVII), and **≈ 36 entries for the body**, at pp. 24, 30, 31, 38, 39, 41 (×2), 50,
64, 72, 128, 185, 223, 244, 245, 246, 249 (×2), 274, 280 (×2), 300, 338, 413, 416, 432, 446, 483 (×2), 484, 509,
525, 526, 590, 612, 616. Most correct a note's reference or add a source; several correct the text (64 *fugendo* →
*fugiendo*; 72 *in cuno incentem* → *in cunis iacentem*; 185 *indicarent* → *iudicarent*; 223 *vitium credulitatis*
→ *incredulitatis*; 245, 246, 249; 413, 416 guillemets; 484; 509 *aliuls* → *latius*).
**No entry for an earlier tome was seen** (Vol VII's leaf carried six for Tome VI; this one appears to carry none).
Vol VII's convention (rulings 8–9: apply at build, record in `## Notes`) is the one to carry. The transcribed table
is owed at the first mini-pilot, from full-size crops, and each builder's brief gets its own rows.

## Mechanics

- **Plates at 300 dpi**, the scan's native resolution: `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`.
- Gutter: NOT yet profiled on this volume. The leaf is narrower than Vol VII's (2130 px), so expect the gutter
  near x ≈ 1000–1150 and moving by leaf; `auto` split, and `python3.11 tools/gutter-profile.py <page> <lo> <hi> vol8`
  on the region being transcribed (PREDICTION until run).
- The raw's footnote numerals, rubric wording and folio digits are untrustworthy as in every volume.
- **Inbound citations (MEASURED on the built chunks, grep):** *Soliloquium* 114 hits in 42 files · *Lignum vitae*
  ≈ 176 hits in ≈ 50 files (two spellings) · *Legenda S. Francisci* ≈ 26 in 14 · *Apologia pauperum* 13 in 5 ·
  *De triplici via* 12 in 8 · *Vitis mystica* 9 in 5 · *De sex alis* 6 in 4 · *De perfectione vitae* 4 in 3. Many of
  these are the Quaracchi editors' own scholia citing by `c. N` or by the older editions' divisions: the resolver
  class for Tome VIII needs both `n. M` and `c. N`.

## What the pilot has to decide (a recommendation with each; none is a ruling until Wilson gives it)

1. **Order of work.** *Recommended:* print order, Classis I first, the Appendix last. It opens on a small, central
   work, and the mystical register settled there serves ten works running.
2. **The first-work pilot.** *Recommended:* **Opusc. I, *De triplici via*** (pp. 3–18 for the work; its three
   Additamenta 18–27 are the test case for question 4). It is 16 pp of text, the volume's opening, and it carries
   every structural question at small scale: the anchored `PROLOGUS`, editors' headings, continuous ¶ numbers,
   §§ inside capitula, an additamentum.
3. **The chunk unit.** *Recommended:* the capitulum (or its equivalent: *Festivitas*, *Fructus*-group, *Rubrica*,
   *Epistola*, *Quaestio*-group) where a work has them, with `paragraphs:` carrying the Quaracchi ¶ range, since
   the edition cites by ¶; a work of ≈ 8 pp or less as ONE chunk (VII, XII, XV, XXII, App. IV–VI). Fixed once per
   work in a short manifest at that work's mini-pilot, as Luke's was. ⚠ Open inside this: XIII's 40+ short
   questions (per quaestio they would be half a page each), the *Legenda maior*'s *Miracula*, the *Legenda
   minor*'s lectiones, App. III's 26 one-paragraph *gradus*.
4. **The Additamenta: in scope or not, and under what label.** ≈ 65 pp. *Recommended:* decide at the Opusc. I
   pilot on its three, with the editors' verdict for each read from the note and the Prolegomena; the working
   presumption being that they are translated and labelled (the `attribution` / `appendix` machinery built for
   the Vol VII Appendix already does this), because the reader of the *Vitis mystica* in any older edition has
   read them as Bonaventure's. The Vol V *additamentum* ruling (p. 155–156, not transcribed) was explicitly not a
   precedent.
5. **The Appendix of seven dubia.** 96 pp, ≈ 98K words. *Recommended:* in scope, built last, labelled as Vol VII's
   Appendix is, each verdict taken from the Prolegomena C. III. ⚠ The editors' word here is *dubia*, not *saltem
   dubia*: the status line is re-read, not copied.
6. **The data model for 31 works.** One `WORKS` entry per opusculum is the Vol V / VII precedent and gives book ids
   **22–45** for Opusc. I–XXIV and **46–52** for the Appendix. *Recommended:* that, plus the two *Classis* headings
   and the Appendix heading on `/tome/8` and `/progress`. The alternative (one work per classis, opuscula as
   divisions) loses the per-work citation, landing page and attribution.
7. **The tree plate.** *Recommended:* publish the engraving as an image on the *Lignum vitae* landing page, with its
   text transcribed and translated beside it (the 48 leaf labels are the work's own outline). The site has shipped
   no image from the edition before; this is a new kind of asset.
8. **Verse and liturgy.** The Office (IX), the *Rhythmica* (App. VII) and the *Lignum vitae*'s verses.
   *Recommended:* the house form already ruled for verse (Vol VII ruling on the distich: a block with hard line
   breaks), English in plain lines without metre or rhyme; liturgical rubrics (*Antiph.*, *Psalm.*, ℟) kept as
   printed. Settle on the *Lignum vitae*, which comes third.
9. **Three new genres.** Legislation (XVIII), hagiography (XXIII–XXIV), liturgy (IX). *Recommended:* each gets its
   own short mini-pilot when reached, as each Vol V genre did; nothing is decided for them now. ⚠ The *Legenda
   maior* has well-known English versions; ours stays a fresh literal rendering of Quaracchi's text, as everywhere.
10. **Register.** What carries: the Itinerarium's mystical register (*excessus* "transport" in the contemplative
    sense, *contemplatio*, *speculatio*, the hierarchic acts), the *septem donis* rulings (*pietas* "piety"), the
    *De perfectione evangelica* rulings for Classis II (*dominium* split by sense, *usus*, *ius* / *lex*,
    *paupertas*), and Vol VII's Luke rulings where Scripture is quoted. ⚠ [CORRECTED 2026-11-26: NOT open — ruled 2026-09-15: *vacatio/vacare* is CONTEXTUAL and footnoted (`tr-vacare`), never "rest" (CLAUDE.md § PERFECTIONE EVANGELICA; this superseded the fixed "keep leisure" gloss — re-corrected 2026-11-26 at the *Soliloquium* scouting); the next words are wrong] ***vacatio* / *quies*, open since Vol V,
    is likely to be tested at last in the mystical works** (*De triplici via* c. 3 treats *sopor pacis*; count
    the family at the pilot). New and unruled: *via purgativa / illuminativa / perfectiva*, *stimulus conscientiae*,
    *radius intelligentiae*, *igniculus sapientiae*, *latria*.
11. **Gates and deploys.** 31 work closes cannot be 31 deploys (standing rule: ≤ 1–2 deploys a project a day).
    *Recommended:* a short gate at each work close; deploys at group boundaries of Wilson's choosing (a natural
    set: after Opusc. III, after X, after XI, after XVI, after XXIV, after the Appendix), each on his own OK.
12. **The size of the build.** Vol VIII ≈ 1.17 × Vol VII by words. The per-chunk burn figures are in Vol VII's
    record and were not re-derived here; **the estimate and "which model, and go?" are owed before any build
    beyond the pilot chunk (hard stop 6).**

## Traps (do not re-derive)

- ⛔ **Two offsets.** +130 to p. 68, +132 from p. 69. A hand-computed PDF page from the wrong side is two leaves off
  and returns a real, plausible page. Use the tool.
- ⛔ **2130 × 3317, not Vol VII's 2476 × 3921.** No gutter or crop figure carries.
- ⛔ **Opusculum numbers restart in the Appendix.** "Opusc. III" is the *Lignum vitae* or the *Summa de gradibus
  virtutum*. Slugs and ids must not be built from the roman numeral alone.
- ⛔ **An `ADDITAMENTUM` is not the work.** `EXPLICIT` can stand BEFORE the additamenta (IV p. 95, XIV p. 381) or
  AFTER them (X: `Explicit liber, qui dicitur Vitis` stands on p. 229 after Additamentum VI, and its note says *Ut
  additur in A.*). Fix each work's END from its own text and notes, not from where the explicit line falls.
- ⛔ **The headings may be the editors'** (p. 3 n. 1 says so for Opusc. I). Do not write "Bonaventure divides…"
  from a rubric.
- ⚠ The spans in the tables are start-to-next-start from the title leaf. Blank leaves and half-titles inside the
  run are accounted for (230, 231–232, 580–582); a short last page is not: read each work's last leaf.
- ⚠ The Index generalis on the text layer is column-scrambled. It was used here only to see what kinds of division
  a work has. Counts of capitula and quaestiones marked "count it" above are not denominators.
- Everything in `vol7-pilot-setup.md` § Traps and `vol6-pilot-setup.md` § Traps still binds (300 dpi, worn-digit
  folio misreads, blank-leaf ink percentages, the incremental-append discipline, never `git stash`).

---


## Vol VIII rulings (Wilson, 2026-11-25: "All as recommended")

Numbered from 1 for Vol VIII. Each adopts the recommendation of the same-numbered pilot question above, as written there.

1. **Order:** print order — Classis I (Opusc. I–X), Classis II (XI–XXIV), the Appendix (App. I–VII) last.
2. **First-work pilot:** Opusc. I *De triplici via* (pp. 3–27, body 3–18, Additamenta 18–27).
3. **Chunk unit:** the capitulum or its equivalent, `paragraphs:` carrying the Quaracchi ¶ range; a work of ≈ 8 pp or less is ONE chunk (VII, XII, XV, XXII, App. IV–VI). Fixed per work in a manifest at that work's mini-pilot. The four open cases (XIII's quaestiones, the *Legenda maior*'s *Miracula*, the *Legenda minor*'s lectiones, App. III's *gradus*) are decided at their own mini-pilots.
4. **Additamenta:** decided at the Opusc. I pilot on its three, from the note and the Prolegomena. Working presumption: translated, and labelled with the Vol VII `attribution` / `appendix` machinery. Vol V's *additamentum* ruling is not a precedent.
5. **Appendix of seven dubia:** in scope, built last, labelled as Vol VII's Appendix is; each status line re-read from Prolegomena C. III, not copied.
6. **Data model:** one `WORKS` entry per opusculum; book ids **22–45** (Opusc. I–XXIV) and **46–52** (App. I–VII); the two *Classis* headings and the Appendix heading on `/tome/8` and `/progress`. Slugs never built from the roman numeral alone (the Appendix restarts at I).
7. **Tree plate:** published as an image on the *Lignum vitae* landing page, its text transcribed and translated beside it. A new kind of asset; its mechanics settled at the *Lignum vitae* mini-pilot.
8. **Verse and liturgy:** the house verse form (a block with hard line breaks), English in plain lines without metre or rhyme; liturgical rubrics (*Antiph.*, *Psalm.*, ℟) kept as printed. Settled in detail at the *Lignum vitae*.
9. **New genres:** legislation (XVIII), hagiography (XXIII–XXIV), liturgy (IX) each get their own short mini-pilot when reached; nothing decided for them now. The *Legenda maior* stays a fresh literal rendering of Quaracchi's text.
10. **Register:** the Itinerarium mystical register, the *septem donis* rulings, the *De perfectione evangelica* rulings (Classis II) and Vol VII's Luke rulings for quoted Scripture all carry. *vacatio* / *quies* is to be counted at the Opusc. I pilot. The new terms (*via purgativa / illuminativa / perfectiva*, *stimulus conscientiae*, *radius intelligentiae*, *igniculus sapientiae*, *latria*) are ruled at the pilot where met.
11. **Gates and deploys:** a short gate at each work close; deploys only at group boundaries Wilson chooses (proposed set: after III, after X, after XI, after XVI, after XXIV, after the Appendix), each on his own OK.
12. **Build size:** the burn estimate and "which model, and go?" are owed before any build beyond the pilot chunk (hard stop 6).
13. **Opusc. I manifest (Wilson, 2026-11-26: "yes to all 3"):** seven chunks: `bon-trip-c1` (pp. 3–7, Prologus folded in, ¶¶ 1–19) · `bon-trip-c2` (8–11) · `bon-trip-c3` (11–18) · `bon-trip-add1`…`add4` (18–27). Slug `triplici-via`, book id 22. Evidence: `triplici-via-pilot-scouting.md`.
14. **Additamenta labels:** I–II are marked **spurious** (*certissime* / *certo spurium*); III–IV are marked **compiled from Bonaventure's works by a later hand** (*ex variis locis operum S. Bonaventurae sumtum*). The chunk-level field is built with the first additamentum chunk, not before.
15. **English title:** "On the Threefold Way", subtitle "The Fire of Love" (*alias Incendium amoris*).
16. **`OPUSCULUM N.` display headings stay "Opusculum N." in the English** (Wilson, 2026-11-26: "Keep opusculum"). They are a fixed citation label, like the Latin *Collatio* / *Quaestio* headings. This binds all 31 works, the Appendix's restarted numbering included. `bon-trip-c1` corrected from "Little Work I."
17. **Burn approved for the rest of Opusc. I** (Wilson, 2026-11-26: "yes"): `bon-trip-c2`, `c3`, `add1`–`add4` + the work-close gate, ≈ 2.4M tokens, one Opus agent per chunk, sequential. Nothing past Opusc. I is approved; the *Soliloquium* needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 18–45 — the Opusc. I work-close docket (Wilson, 2026-11-26: "Approve all")

Every item of `manual-review/vol8-triplici-via-workclose-gate.md` § THE DOCKET is ruled **as that sheet's ⭐ recommendation**; the ruling numbers are the docket numbers. In short:

18. Add a `tr-headings` translator's note in `bon-trip-c1`, marker on the English `### Chapter I.` heading (the titles are the editors', p. 3 n. 1).
19. Chunk-level attribution reaches JSON-LD, Cite this and the export (spurium / compilatio wording per the gate); `works.tsv` unchanged + one README sentence. **Before the first Vol VIII deploy.**
20. `VOL8_WORKS` + the Classis I heading on `/tome/8` and `/progress`: **at the first deploy boundary (after Opusc. III), not now.**
21. (a) division list "Capitula and Additamenta"; (b) incipit titles kept, shown "*…* (incipit)" via frontmatter `title_is_incipit: true`; (c) "Additamentum N." stays Latin in English for every work that has them (ruling 16 extended).
22. vol8 ledger wiring ratified; `VOLUME_COMPLETE[7]` → `True` at the next ledger run, after the Vol VI-style before/after byte comparison.
23. *Incendium amoris* / *de Triplici via* `c. N [n. M]` → `bon-trip-cN` resolver row **queued as J-13** in the Vol VII ruling-76 tool job (not run).
24. `manual-review/vol8-runover-ledger.tsv` created with the gate's seven lines; vol8 added to `check-vol5-census.py`.
25. `KNOWN_TOTALS_VOL8` in `check-vol5-apparatus.py`, p. 18's second register accepted; the 15 pages the gate did not count are counted on the plate **before the plates are deleted** (ruling 44).
26. `p<page>a-<n>` ratified as the corpus id form for a page's second register; `polish-style-scan.py` label regex widened to `p\d+a?-\d+`.
27. The work's own terms (goad of conscience, ray of intelligence, little flame of wisdom, latria, synderesis, slumber of peace, deploring / imploring / showing, dilection) are the Opusc. I rows and **bind later Classis I works**.
28. The ratified corpus rules recorded as checked; no edit.
29. *complacentia* → "complacency". 30. Rom. 8:35/39 "charity" (Vol VII ruling 52). 31. *affectio* / *affectus* → "affection" (reopen only where a text contrasts them).
32. "exasperate" kept; one `tr-exasperare` note in c1 explaining the goad image (roughening / whetting).
33. Cant. 5:16 "wholly desirable". 34. *dulcor / dulcedo / suavitas* → "sweetness" (reopen where contrasted). 35. *excedentia* → "going-beyond" (new row). 36. John 8:12 "the light of life" (Ps. 35:10 test; Vol VI's three "lumen of life" sites stay as built). 37. *intellectus* → "intellect" scoped to the named faculty in the Itinerarium's ladder of powers.
38. add3 ¶ 3 *per excessum* (Dionysian naming by eminence) → **"by way of excess"**; *amor excessivus* "transporting love" stands.
39. *virtus* → "virtue" throughout add4 as built, scoped by `tr-virtus` (against Vol VII ruling 47, by the *pietas* reasoning); c3 ¶ 6 "Lord of hosts" stands.
40. *delectatio* → "delight". 
41. Exemplar / formal *ratio* → **"account(s)"** at the ≈ 14 sites the gate lists (add3 ¶¶ 2, 10; add4 ¶¶ 27–30); faculty and causal *ratio* and *ratione materiae* unchanged.
42. *otium* → "idleness".
43. Records stand as the gate states them; a Vol I plate check of `bon-sent-I-d34-a1-q1`'s `printed_pages` (skips 589) is queued, outside Vol VIII.
44. **Plate deletion approved:** `raw/vision/vol8/p-003…p-027.png` and `/tmp/colcrop/vol8-p0*.png`, after ruling 25's plate counts are done; pp. 1, 2, 28, 68, 69, 229–233, 579–583, 678, 679, 758 kept.
45. Opusc. I closes on the record once 18–44 are applied. No deploy now (ruling 11). The *Soliloquium* needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 46–56 — the *Soliloquium* (Opusc. II) (Wilson, 2026-11-26: "Opus go")

The decisions of `manual-review/soliloquium-pilot-scouting.md` § Decisions, each **as its ⭐ recommendation** (ruling = 45 + decision number):

46. **Burn approved:** build the *Soliloquium* (10 chunks + work-close gate, ≈ 4.0M tokens), one Opus agent per chunk, sequential. Nothing past Opusc. II is approved.
47. Prologus is its own chunk `bon-sol-prol` (division 0).
48. The ten-chunk manifest with ¶-range ids (`bon-sol-prol` · `c1-n1-9` · `c1-n10-28` · `c1-n29-46` · `c2-n1-12` · `c2-n13-20` · `c3` · `c4-n1-8` · `c4-n9-19` · `c4-n20-27`).
49. Speaker labels: Latin as printed; English `Soul.` / `Man.` (and `The Soul's Question.` once).
50. English title "Soliloquy on the Four Mental Exercises", slug `soliloquium`, book id 23.
51. No `tr-headings` note; boundary notes in `## Notes`.
52. No attribution label (*Genuinum*); rejected interpolations rendered as apparatus.
53. *memoria, intelligentia et voluntas* → "memory, intelligence and will" (the rule; `bon-itin-c3` not reopened).
54. *Pater luminum* → "the Father of lights" at both sites (one line in `## Notes`); other *lumen* sites take the Ps. 35:10 test per site.
55. The new register rows as tabled, provisional until the work-close gate.
56. p. 67's closing editors' statement rendered as an editorial note at the work's end; its form fixed on the plate at the last chunk.

⚠ Correction recorded with these rulings: *vacatio/vacare* is the CONTEXTUAL (dikaisune) rule, never "rest" — not the fixed "keep leisure" gloss (commit `48b9cab`).

## Vol VIII rulings 57–75 — the *Soliloquium* work-close docket (Wilson, 2026-11-27: "Approve all")

Each item of `manual-review/vol8-soliloquium-workclose-gate.md` § THE DOCKET, **as its ⭐ recommendation**:

57. *pius / pie / piissimus* → **"pious / piously / most pious"** at all 19 sites (Vol VII ruling 86 governs); "kind" stays free for *benignus*.
58. Same-sentence *suavitas*/*dulcedo* pairs → "suave / suavity / suavely" ratified, **scoped to the same-sentence pairing** (ruling 34 stands for lone and contrasted sites); p. 35 n. 6's lemma conformed to "so suave".
59. *iucunditas* → "pleasantness", *iucundus* → "pleasant"; the ≈ 10 outliers conformed, each checked against its sentence; verbs stay by idiom.
60. *tam pius est* → "so pious" (by 57).
61. Cant. 1:7 "after the vestiges of the flocks" ratified.
62. *charismata* → "gifts" ratified.
63. Ruling 55's provisional rows ratified as the Opusc. II rows, binding *Lignum vitae* and the later Classis I works.
64. The ratified corpus rules recorded as checked; no edit.
65. *vacare*: four sites, three notes; *vacabitur* stands in p. 63 n. 5 (apparatus), not ¶ 21; recorded, no edit.
66. Ruling 54 reaches every *Pater luminum* in the work (4 / 4).
67. Ruling 51 stands; no `tr-headings` / `tr-chapters` note.
68. **Unanchored apparatus notes** (`**Unanchored, p. N**` blocks): `parseApparatus` collects them as `{ id: "p<N>-ed", la, en, unanchored: true }` with paragraph breaks kept; `ApparatusBlock` renders them first, labelled "p. N (unnumbered)", no back-link; `reading-layer.mjs` exports `unanchored: true`; `build-citations.py` reads them under the same id. One code commit, before the first Vol VIII deploy; covers `bon-praec-c6` p. 526 and `bon-sol-c4-n20-27` p. 67.
69. `bon-trip-add4` p. 24 n. 2 **En.** → "in the notes, line 4", plus the clause on p. 40 n. 10 appended to its `tr-corrigenda`.
70. Quaracchi slips recorded as confirmed; no edit.
71. J-14 (`Breviar. Roman.` barrier) and J-15 (`ed. Vatican… tom.` barrier) queued in the J-list tool job.
72. `tr-corrigenda` in `bon-sol-c4-n20-27` → `tr-corrigenda-p64` (marker + def).
73. Ruling 20's commit takes `soliloquium` (`VOL8_WORKS` 28–67, `complete: true`) beside `triplici-via`; owed before the first Vol VIII deploy.
74. **Plate deletion approved:** `raw/vision/vol8/p-029…p-067.png` and the 18 `/tmp/colcrop/vol8-*` files; p. 68 and the scouting / reference set kept.
75. Opusc. II closes on the record once 57–74 are applied. No deploy now (ruling 11). *Lignum vitae* needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 76–88 — the *Lignum vitae* (Opusc. III) (Wilson, 2026-11-27: "Opus go")

The decisions of `manual-review/lignum-vitae-pilot-scouting.md` § Decisions, each **as its ⭐ recommendation** (ruling = 75 + decision number):

76. **Burn approved:** build the *Lignum vitae* (5 chunks + the tree-image commit + work-close gate, ≈ 2.1M tokens), one Opus agent per chunk, sequential. Nothing past Opusc. III is approved.
77. Five chunks by *mysterium*: `bon-lv-prol` (68–70) · `bon-lv-m1` (71–75, ¶¶ 1–16) · `bon-lv-m2` (75–80, ¶¶ 17–32) · `bon-lv-m3` (80–86, ¶¶ 33–49) · `bon-lv-add` (86–87).
78. The tree plate rendered as an image at the head of `bon-lv-prol` and on the landing page, its text transcribed in the plate's spelling and translated, with one line on its origin (editors' drawing, Prolegomena § 3 b; the pelican the draughtsman's).
79. Whole-division ids, `paragraphs:` carrying the ¶ range, divisions 0–4.
80. English title "The Tree of Life", slug `lignum-vitae`, book id 24.
81. Versicles as italic display lines (anchors kept); table and strophes as verse blocks; the table's `»` transcribed as printed, "Jesus" in English.
82. No `tr-headings` note.
83. The Additamentum in scope, own chunk, attribution label "the genuine verses as reworked and expanded by later hands"; the editors' p. 87 bridge paragraph rendered and marked as theirs.
84. *lignum* → "tree" at every site, *lignum crucis* "the tree of the cross", one `tr-lignum` note.
85. ¶ 40 *charismatum dona* → "the gifts of the charisms" (ruling 62 stands elsewhere).
86. Ps. 35:10 at ¶ 47 fails the exemption test → "in thy lumen we shall see lumen"; *lux omne lumen illuminans* "light illuminating every lumen".
87. The new register rows as tabled, provisional until the work-close gate.
88. Reminder recorded: before the first Vol VIII deploy (ruling 11, after this work's gate) — rulings 20 + 73 and ruling 78's image machinery.

## Vol VIII rulings 89–105 — the *Lignum vitae* work-close gate (Wilson, 2026-11-28: "Approve")

The docket of `manual-review/vol8-lignum-vitae-workclose-gate.md` § THE DOCKET, each **as its ⭐ recommendation**:

89. Ruling 87's provisional rows ratified as the Opusc. III rows, binding the later Classis I works (the ruling-63 form).
90. *arbor* and *lignum* both → "tree"; recorded, no edit (`tr-lignum` carries it).
91. *stipes* (tree and cross) → "trunk" ratified.
92. ¶ 35 / ¶ 39 *speciosus / pulcher* → "beautiful" (Douay) ratified; ruling 87's row scoped to *decor* "comeliness" / *pulcritudo* "beauty".
93. ¶ 16 *dilectionis excessus* → "excess of dilection"; p. 79 n. 3 *excessum* → "departure"; p. 80 n. 7 *excessivi* → "excessive" ratified. No mental *excessus* in the work.
94. *fons*: Ps. 41:2 (¶ 16) keeps "fountains"; Isai. 12:3 (¶ 30) "the Saviour's founts"; Ps. 35:10 (¶ 47) "the fount of life" — the ruling-86 test, ratified at all three.
95. ¶ 46 *rationibus* → "accounts" ratified (ruling 41 reaches it).
96. The new words outside the tables (*formositas*, *virtuositas*, *amoenitas*, *morose*, *claritas*, *miseratio*, *frutex*, *planctus*, *Virginis sponsus*) ratified as Opusc. III rows.
97. The ratified corpus rules recorded as checked; no edit.
98. **Transcribe as printed** p. 75 *sacrutus* (`m1`), p. 78 n. 7 *moleficos* (`m2`), p. 82 n. 2 *suom* and p. 83 n. 3 *grotiam* (`m3`), each with a "(so printed)" sentence in its chunk's Notes stating the intended reading (ruling 70's rule). English unchanged.
99. Italics mismatches recorded; no pass.
100. `adauctum` export keeps `author: null` with its `author_note`.
101. J-16 (`Prolegom.` antecedent barrier) and J-17 (`nota` → `notam?`, with before/after byte comparison) queued in the J-list tool job.
102. The p. 87 editors' bridge paragraph recorded as marked by `tr-editors`; no in-text label.
103. **One code commit before the first Vol VIII deploy:** `VOL8_WORKS` (`triplici-via` 3–27, `soliloquium` 28–67, `lignum-vitae` 68–87, all `complete: true`), `WORKS_BY_VOL[8]`, the Classis I heading *Opuscula mystica* (ruling 6) on `/tome/8` and `/progress`; full site build verified in `site/out/`. Push and deploy each Wilson's separate OK.
104. **Plate deletion approved:** `raw/vision/vol8/p-069…p-087.png` and the 18 `/tmp/colcrop/vol8-p0{72,78,84}-*` files; p. 68, p. 88, the reference set and `plate-lignum-vitae.png` kept.
105. Opusc. III closes on the record once 98 and 103 are applied. No deploy from the close. Opusc. IV (*De quinque festivitatibus pueri Iesu*, from p. 88) needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 106–115 — *De quinque festivitatibus pueri Iesu* (Opusc. IV) (Wilson, 2026-11-28: "Opus go")

The decisions of `manual-review/quinque-festivitatibus-pilot-scouting.md` § Decisions, each **as its ⭐ recommendation** (ruling = 105 + decision number):

106. **Burn approved:** build *De quinque festivitatibus* (3 chunks + work-close gate + the attribution-label code line, ≈ 1.2M tokens, range 1.05–1.35M), one Opus agent per chunk, sequential. Nothing past Opusc. IV is approved.
107. Manifest: ONE body chunk `bon-fest-c1` (pp. 88–95, Prologus + Festivitates I–V) + `bon-fest-add1` (95–96) + `bon-fest-add2` (96–98).
108. The Additamenta one chunk each (two).
109. New chunk-level attribution value `interpolatio`: status line "An additamentum: the Quaracchi editors print this after the work as a later interpolation into the text (codd. F G and the Vatican edition), removed from the genuine work", tag "later interpolation"; `author: null` per rulings 19 / 100.
110. English title "On the Five Feasts of the Child Jesus", slug `quinque-festivitatibus`, prefix `bon-fest-`, book id 25.
111. `Festivitas N.` → "Feast N.", italic subtitles rendered, no `tr-headings` note.
112. No `paragraphs:` on `bon-fest-c1`; the five ¶ runs recorded in its Notes; J-18 (section-scoped `#fN-n-M` anchors) queued in the J-list tool job.
113. The five apparatus interpolations (pp. 90–94) rendered in full as apparatus notes, Latin and English (ruling 52's form).
114. Fest. III ¶ 1's Holy-Name series → "virtuous, gracious, joyous, delicious, glorious", with a `tr-virtuosum` note giving "powerful".
115. The new register rows as tabled in the scouting sheet, provisional until the work-close gate.

## Vol VIII rulings 116–132 — the *De quinque festivitatibus* work-close gate (Wilson, 2026-11-29: "approve all")

The docket of `manual-review/vol8-quinque-festivitatibus-workclose-gate.md` § THE DOCKET, each **as its ⭐ recommendation**:

116. Ruling 115's provisional rows ratified as the Opusc. IV rows, binding the later Classis I works (the ruling-89 form): *festivitas* "feast" / `Feast N.`; *solemnitas* "solemnity"; conceive / conception; *nativitas* "birth" (in the soul) / "Nativity" (feast, event), by sense; *praesepe* "manger"; *propositum* "purpose"; *spiritualiter* "spiritually"; garden of delights / cellar of wine / bedchamber; "Sulamitess"; child / infant; the imposition of the name; worldly; counsels; Magi / kings; the Holy-Name series.
117. add1 ¶ (b) *illic post nativitatem a Matre reponitur* → "after the birth" ratified as built.
118. **Amend** Fest. I (p. 89) *societate et conversatione* → "the company and **converse** of men …" (1 word, `bon-fest-c1` English); the *conversatio* row stays "conduct" for manner of life.
119. The ratified corpus rules recorded as checked; no edit. Italic-span differences tracked, not verified.
120. p. 92 n. 7 / p. 93 n. 2 *Vat. addit* rendered in full ratified (ruling 113 reaches them).
121. p. 88 n. 1 *Bernard., Serm. 4. in Epiph.* recorded as printed; no edit.
122. *interierunt* (p. 96 n. 2), *me dulcis Iesus solatiis* (p. 97), *digni habili sunt* (p. 98) recorded as built (ruling 70's form).
123. p. 97 n. 4 *Marc. 66, 22.* → **(a)** one `PRINTED_SLIPS` tuple (ruling 57 C2); QA 218 → 217, slips 23 → 24.
124. p. 98 n. 6's anchor printed ⁸, keyed `p98-6`, recorded as built.
125. Clipped marginalia recorded as built (brackets for supplied letters; unrecoverable heads `[…]`).
126. p. 92 n. 4's *ibid.* mis-bound to the parenthetical *supra pag. 43, nota 1* queued as **J-19** in the J-list tool job (a parenthesised page crossref must not stand as a following *ibid.*'s antecedent).
127. **J-17 widened to `nota(m|s)?`** (the plural binds to the first note named); the rest recorded under J-13; no chunk changes.
128. J-18 recorded; stays queued, nothing owed at the close.
129. The `interpolatio` export / JSON-LD recorded as checked; no code owed.
130. **One code commit:** `VOL8_WORKS` gains `quinque-festivitatibus` pp. 88–98, `complete: true`, Classis I (the ruling-103 form); full site build verified in `site/out/` (`/tome/8`, `/progress`).
131. **Plate deletion approved:** `raw/vision/vol8/p-089…p-098.png` (10 files); p. 88, p. 99, p. 68, the reference set and `plate-lignum-vitae.png` kept.
132. Opusc. IV closes on the record once 118, 123, 130 and 131 are applied. No deploy (ruling 11's next boundary is after Opusc. X). Opusc. V *De praeparatione ad Missam* (p. 99–) needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 133–144 — *Tractatus de praeparatione ad Missam* (Opusc. V) (Wilson, 2026-11-29: "Opus go")

The decisions of `manual-review/praeparatione-missam-pilot-scouting.md` § Decisions, each **as its ⭐ recommendation** (ruling = 132 + decision number):

133. **Burn approved:** build *De praeparatione ad Missam* (1 chunk + work-close gate, ≈ 0.64M tokens, range 0.55–0.72M), one Opus agent. Nothing past Opusc. V is approved.
134. Manifest: ONE chunk `bon-praep`, pp. 99–106 (ruling 3).
135. Single-chunk id form: suffix-less `bon-praep`, `type: opusculum`, division 1 — the pattern for every later one-chunk Vol VIII work.
136. English title "Treatise on Preparation for Mass", slug `praeparatione-missam`, book id 26, `countLabel` "a prologue and 2 capitula".
137. No attribution label (genuine, Prolegomena § 5).
138. `Capitulum N.` → "Chapter N.", §§ rendered, `Oratio.` → "Prayer."; a `tr-headings` note on "Chapter I." stating the two-chapter division and all titles are the editors' (p. 99 n. 1; ruling 18's form).
139. Cap. I ¶ 11 *offero tibi hostiam hanc* → "this victim"; "host" kept for the species (¶ 2).
140. ¶ 12 *dulcissimam … suavis* (Sap. 12:1 adapted) → ruling 58's same-sentence pair: "most sweet feeding … how good and suave his spirit is in us".
141. Mass incipits kept as printed Latin italics, untranslated; "the canon", "at the *Communion*"; psalm numbers left to n. 2.
142. ¶ 12 *de perenni et vivo fonte luminis* → "the perennial and living fount of lumen" (ruling 86's test).
143. The new register rows as tabled in the scouting sheet, provisional until the work-close gate.
144. J-18 generalised to section-scoped ¶ anchors (`#cN-n-M` as well as `#fN-n-M`); p. 105 n. 8 *Num. 10* carried to the gate as a resolver item.

## Vol VIII rulings 145–157 — the *De praeparatione ad Missam* work-close gate (Wilson, 2026-11-30: "approve all")

The docket of `manual-review/vol8-praeparatione-missam-workclose-gate.md` § THE DOCKET, each **as its ⭐ recommendation**:

145. Ruling 143's provisional rows ratified as the Opusc. V rows, binding the later Classis I works (the ruling-89 / 116 form): *hostia* by sense (host for the species, victim for the offering); *probare / probatio* → prove / proving; *accedere* → approach; *percipere / perceptio / sumere* → receive / reception; *manducare / comestio* → eat / eating; *cibatio* → feeding, *refectio* → refection; *invisceratio* → invisceration; ruminate / rumination; *sacrilegi* → "sacrilegious men"; *res Sacramenti* → "the reality of the Sacrament"; "the table of the heavenly banquet"; `Oratio.` → "Prayer.".
146. The governed rows and ratified corpus rules recorded as checked; no edit (the apparent deficits *latrinam*, *communior*, *Summe Sacerdos*, *requiruntur* are false hits). Italics tracked, not verified.
147. The four `tr-` notes (`tr-headings` r. 138, `tr-suavitas` r. 140, `tr-lumen` r. 142, `tr-invisceratio` r. 143) ratified as built.
148. The four "(so printed)" sites (p. 103 *similitutinem*, p. 104 *ob omni adversitate*, p. 104 *spiri-*|*ritualis*, p. 106 *ponitentiae*) recorded as built (ruling 70's form).
149. **(a)** The scouting sheet's p. 99 n. 3 *insolita* corrected to *inusitata* (the plate's reading) in `manual-review/praeparatione-missam-pilot-scouting.md`, one word, with a bracketed note; the chunk was already right.
150. Clipped marginalia recorded as built (ruling 125's form).
151. **(a)** p. 105 n. 8 *Num. 10.* (= ¶ 10 above, not Numbers) recorded, with a watch: should a later ledger run ever produce a `bon-praep apparatus:p105-8` `Num 10` row, that row is a defect to be ruled then. No preventive J-list barrier.
152. p. 103 n. 4 *Cfr. supra pag. 79, n. 29. in fine et ibi nota 6* (resolves to `bon-lv-m2`, no `fn-` anchor; *n. 29* is a ¶, *nota 6* a note) and p. 103 n. 6 *I. Sent. p. 82. nota 8* (no record) recorded as **J-17 test cases** in the queued J-list tool job; the *n. 29* ¶-not-note case is the one the widened `nota(m|s)?` must not mis-take. No chunk change.
153. J-18 (section-scoped `#cN-n-M` anchors; `bon-praep` its second customer, inbound Opusc. XII *c. 1. n. 8*) recorded; stays queued, nothing owed at the close.
154. The `site/src/components/tome-view.tsx` countLabel line ratified as built: an explicit `countLabel` wins on any card.
155. **One code commit:** `VOL8_WORKS` gains `praeparatione-missam` pp. 99–106, `complete: true`, Classis I (the ruling-130 form); full site build verified in `site/out/` (`/tome/8`, `/progress`).
156. **Plate deletion approved:** `raw/vision/vol8/p-100…p-106.png` (7 files); p. 99, p. 107, pp. 68 and 88, the reference set and `plate-lignum-vitae.png` kept.
157. Opusc. V closes on the record once 149, 155 and 156 are applied. No deploy (ruling 11's next boundary is after Opusc. X). Opusc. VI *De perfectione vitae ad Sorores* (pp. 107–127) needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 158–170 — *De perfectione vitae ad Sorores* (Opusc. VI) (Wilson, 2026-11-30: "Opus go")

The decisions of `manual-review/perfectione-vitae-pilot-scouting.md` § Decisions, each **as its ⭐ recommendation** (ruling = 157 + decision number):

158. **Burn approved:** build *De perfectione vitae ad Sorores* (4 chunks + work-close gate, ≈ 1.65M tokens, range 1.5–1.85M), one Opus agent per chunk, sequential. Nothing past Opusc. VI is approved.
159. Manifest: four chunks of two whole capitula — `bon-pvs-c1-2` (107–112) · `bon-pvs-c3-4` (112–117) · `bon-pvs-c5-6` (117–124) · `bon-pvs-c7-8` (124–127).
160. The Prologus folded into `bon-pvs-c1-2`.
161. Slug `perfectione-vitae-sorores`, prefix `bon-pvs-`, book id 27, English title "On the Perfection of Life, to the Sisters", `countLabel` "a prologue and 8 capitula".
162. No attribution label (genuine, Prolegomena § 6).
163. "Chapter N." headings; no `tr-headings` note (the titles are the author's, Prologus *singulorum capitulorum praemisi titulos*).
164. Cap. VII *De perfecta Dei caritate* → "On the Perfect Charity of God" (literal).
165. The abbess's *mater* → "mother" as printed, p. 107 n. 7 in full, one `## Notes` line on the editors' *soror → mater* substitution; no `tr-` note.
166. *famula* → "servant", *ancilla* → "handmaid".
167. *Theutonia / Theutonice / Theutonicus* → "Germany / German / a German".
168. *alienatio mentis* → "alienation of mind", kept apart from *excessus* "transport" and *raptus* "rapture".
169. The new register rows as tabled in the scouting sheet, provisional until the work-close gate.
170. J-18 (`#cN-n-M`) noted with this work as its third customer; the resolver row (*de Perfectione vitae ad sorores, c. N. n. M*, kept clear of *de Perf. evang.*) queued with it in the J-list tool job; nothing built now.

## Vol VIII rulings 171–186 — the *De perfectione vitae ad Sorores* work-close gate (Wilson, 2026-11-30: "approve all")

The docket of `manual-review/vol8-perfectione-vitae-workclose-gate.md` § THE DOCKET, each **as its ⭐ recommendation**:

171. Ruling 169's provisional rows ratified as the Opusc. VI rows, binding the later Classis I works (the ruling-89 / 116 / 145 form): *mater* → "mother" (including any later work addressed to an abbess); *famula* → "servant" / *ancilla* → "handmaid", kept apart; "professors of poverty"; "knowledge of oneself" / *notitia* → "knowledge"; "grow vile"; silence / taciturnity; "zeal for prayer" / "pursuits of prayer"; *alienatio mentis* → "alienation of mind" / *abalienatio* → "abalienation"; *morosa* → "morose"; consummatrix / nurse / mediatrix; Germany / German; the eight chapter titles; the banked *praeamicabilis* "exceedingly friendly" and *florigero exercitu* "flower-bearing army".
172. The governed rows, the ratified corpus rules and rulings 163–168 as applied recorded as checked; no edit (the apparent deficits and surpluses are false hits or Douay sites: *affectat*, Prov. 29:23 "humiliation", *penuria* / *inopia* "poverty", Ps. 38:3 "kept silence", *cogitare* "meditate", *servus* / *ministri* "servant").
173. The three `tr-` notes (`tr-suavitas` in `bon-pvs-c5-6` and in `bon-pvs-c7-8`, `tr-vacare` in `bon-pvs-c5-6`) ratified as built; c5-6's `tr-suavitas` last sentence amended under ruling 174.
174. **(b)** Ps. 33:9 + Ps. 30:20 re-cast in one sentence (`bon-pvs-c5-6`, Cap. V ¶ 5, p. 119, *quam suavis est Dominus … multitudo dulcedinis eius*) → ruling 58's same-sentence pair: "how **suave** the Lord is", "sweetness" kept for *dulcedinis* (the ruling-140 precedent; the verses are re-cast, not quoted as verses, so the exemption test fails). c5-6's `tr-suavitas` lists it as the work's fourth pair; Notes line updated. A lone, quoted *suavis* (c7-8's Wis. 16:20) keeps the Douay "sweetness".
175. Lam. 3:28 *levavit se supra se* → "because he hath lifted himself above himself" and Ps. 118:131 *attraxi spiritum* → "I opened my mouth and drew in the spirit" ratified as built (Quaracchi's Latin over the Douay; the body leans on both terms, so the exemption test fails).
176. The "(so printed)" sites (p. 107 n. 6 *Discat* / *Dicat* / *Discas*; Cap. V ¶ 9 *prae multitudine*; p. 125 n. 3 *Non solum autem*; Cap. VIII ¶ 7 *Si delectat longa …* without *te*; p. 121 n. 11, p. 122 n. 6) recorded as built (ruling 70's form).
177. p. 125 n. 4 *(ita B C)*: the damaged first siglum recorded as **B**, as built (siglum order).
178. **(a)** The scouting sheet's p. 107 n. 7 *E D* corrected to *F D* (the plate's reading) in `manual-review/perfectione-vitae-pilot-scouting.md`, one letter, with a bracketed note; the chunk was already right.
179. Clipped marginalia recorded as built (ruling 125's form).
180. **J-20 queued** in the J-list tool job: a *pag. N* that follows a named non-Quaracchi author and work (*Mone, Hymni latini … p. I. pag. N*) is that work's page and makes no `tom` crossref. Test case: p. 123 n. 6 (now `tom8:p172`, `forward`; would bind silently once p. 172 is built). Before/after byte comparison. No chunk change.
181. **J-21 queued:** an *ibid.* whose own note names a work (here a Quaracchi opusculum crossref) binds to that work or to nothing, never across the note boundary to scripture. Test case: p. 126 n. 5 *ibid. n. 12. seqq.* (now bound to `Ioan 6:52`; antecedent *Opusculum II. Soliloq. c. 4. n. 11*). No chunk change.
182. **J-22 queued:** a *loc. cit.* directly governed by an author name (*Anselm., loc. cit.*) binds to that author's last-cited locus, or to nothing, never to scripture. Test cases: p. 127 nn. 1, 2 (now bound to `1Cor 2:9`; antecedent Anselm, *Proslogion* cc. 24–26). J-21 and J-22 kept apart (different triggers); they may prove one barrier when the job runs. No chunk change.
183. Recorded as **J-17 / J-18 test cases** in the queued J-list job: the ¶ / note pointers with no record (p. 114 n. 10, p. 119 n. 2, p. 122 n. 8, p. 125 n. 3, p. 126 n. 6, p. 126 nn. 1, 5), p. 126 n. 5's *supra Opusculum II. Soliloq. c. 4. n. 11* (→ `bon-sol-c4-n9-19`, a J-18 case naming the *Soliloquium*) and its bare *Cap. 16, 20. seq.* (Wis. 16:20); with ruling 170's resolver row (*de Perfectione vitae ad sorores, c. N. n. M*, kept clear of *de Perf. evang.*). Opusc. VI is J-18's third customer (four ¶ runs per language, no `paragraphs:`). Nothing owed at the close.
184. **One code commit:** `VOL8_WORKS` gains `perfectione-vitae-sorores` pp. 107–127, `complete: true`, Classis I (the ruling-130 / 155 form); full site build verified in `site/out/` (`/tome/8`, `/progress`).
185. **Plate deletion approved:** `raw/vision/vol8/p-108…p-127.png` (20 files); p. 107, p. 128, pp. 68, 88 and 99, the reference set and `plate-lignum-vitae.png` kept.
186. Opusc. VI closes on the record once 174, 178, 184 and 185 are applied. No deploy (ruling 11's next boundary is after Opusc. X). Opusc. VII *De regimine animae* (pp. 128–130) needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 187–199 — *De regimine animae* (Opusc. VII) (Wilson, 2026-11-30: "opus go")

The decisions of `manual-review/regimine-animae-pilot-scouting.md` § Decisions, each **as its ⭐ recommendation** (ruling = 186 + decision number). Wilson's go also covers running the work-close gate straight after the build (the stop comes at the gate's docket).

187. **Burn approved:** build *De regimine animae* (1 chunk + work-close gate + applying its rulings, ≈ 0.50M tokens, range 0.42–0.62M), one Opus agent. Nothing past Opusc. VII is approved.
188. ONE chunk `bon-regim` (not `bon-reg`: the *Regula* works will want that prefix), pp. 128–130, `type: opusculum`, division 1, `paragraphs: "1-10"`.
189. English title "On the Governance of the Soul", slug `regimine-animae`, book id 28; no `countLabel` (the card reads "One text").
190. No attribution label; no addressee in the title.
191. The p. 758 Corrigenda row applied: p. 128 n. 1 *§ 7 et 8* → *§ 6 et 7* (Latin and English), with a `tr-corrigenda-p128` note quoting the printed form and the row (the `bon-fest-c1` p. 72 form).
192. Feminine forms (*abusa es*, *imitatrix perfecta*) in neutral English ("thou hast abused", "a perfect imitator"); one `## Notes` line citing Prolegomena § 7 b and n. 10; no `tr-` note.
193. The triad: "most highly / most piously / most holily", "the Most High / the Most Pious / the Most Holy", *optimus Deus* "the best God".
194. ¶ 2 *summe viscerosam* → "supremely visceral".
195. *honestas* → "decency" (*modestia honestatis* "the modesty of decency", *moralis honestas* "moral decency"); I Cor. 14:40 keeps the Douay "decently".
196. Tit. 2:12 adapted, inside ¶ 8's *pietas* triad → "… live soberly, and justly, and piously in this world" (exemption test fails).
197. ¶ 5 *semper carens lumine* → "ever lacking lumen" (rulings 86 / 142).
198. p. 128 n. 3's brace schema rendered as *si cuncta* + the three members on hard-broken lines, Latin and English.
199. The new register rows as tabled in the scouting sheet, provisional until the work-close gate.

## Vol VIII rulings 200–217 — the *De regimine animae* work-close gate (Wilson, 2026-11-30: "approve all")

The docket of `manual-review/vol8-regimine-animae-workclose-gate.md` § THE DOCKET, each **as its ⭐ recommendation**:

200. Ruling 199's provisional rows plus the builder's four ratified as the Opusc. VII rows, binding the later Classis I works (the ruling-89 / 116 / 145 / 171 form): the triad *altissime / piissime / sanctissime* → "most highly / most piously / most holily" and the datives → "the Most High / the Most Pious / the Most Holy"; *optimus Deus* "the best God"; *cor humile / devotum / illibatum* → humble / devout / unsullied heart; *viscerosam* "visceral"; *animus* → "mind" (*ex animo* "heartily"); *timor / dolor / ardor* → fear / sorrow / ardour with *vehementer / -ius / -issime* → vehemently / more / most vehemently; *modestia* "modesty"; *honestas* → "decency" with *dehonestasti* "disgraced" (kept off "decency" and off *inhonorasti* "dishonoured"); the justice and observance rows; *Explicit.* → "Here it ends."; *vilipensio* "slighting", *interpellatio* "intercession", *honorificentia* "honouring", Ps. 96:9 "the Lord most high".
201. The governed rows and ratified corpus rules (piety 7 / 7, the lone *suav-* sites, contuition / intuition, *ratio*, devotion, affection, gifts, complacency, the penance rows, the Eucharist, idleness) recorded as checked; no edit.
202. The two `tr-` notes (`tr-corrigenda-p128`, ruling 191; `tr-lumen`, ruling 197) ratified as built.
203. Rulings 192–198 recorded as applied (198's site display is ruling 214).
204. The five "(so printed)" sites, all confirmed on the plate (p. 128 n. 9 *Isai, 6, 4.*; ¶ 4 *conspcctu*; ¶ 6 *Dolc*; ¶ 8 *tc*; p. 129 n. 9 *Cfr Cullat.*), recorded as built (ruling 70's form).
205. **(a)** The scouting sheet's l. 127 corrected by bracket (`manual-review/regimine-animae-pilot-scouting.md`): *Dolc* is the plate's reading, not a scan error, and the five so-printed sites are listed (the ruling 149 / 178 form).
206. The sheet's "Isai. 6:3" (ll. 59, 152) identifies the *Sanctus* verse correctly; no sheet change.
207. `bon-regim` `## Notes` "Gate items" (1): the parenthesis corrected to "(p. 128 n. 9; the resolver makes no record)". Notes-only; no text, apparatus or rendered change.
208. Clipped marginalia (19 glosses, both scan edges) recorded as built (ruling 125's form).
209. **J-23 queued** in the J-list tool job: *Quaestion. Disput. de Mysterio Trinit. q. N. a. N.* (and abbreviations) → `bon-qmt-qN-aN`. Test case: p. 128 n. 2 → `bon-qmt-q1-a2`. Before/after byte comparison. No chunk change.
210. **J-24 queued:** *Collat(ion). de septem Donis Spir(itus) S. collat. N. n. M* → `bon-don-cN` (`#n-M` once J-18 lands). Test cases: p. 128 n. 2 *collat. 3. n. 5* → `bon-don-c3`; p. 129 n. 9 printed *Cullat.* *collat. 2. n. 10-13* → `bon-don-c2` (tolerate the misprint, or leave it deliberately unbound and record it). No chunk change.
211. **J-25 queued:** *Itinerar. mentis in Deum, c. N. (n. M)* → `bon-itin-cN` (today stops at `work:itinerarium`, 26 rows / 21 chunks besides this one). Test case: p. 129 n. 3 → `bon-itin-c4`; controls that must not change: `bon-red` *Itinerar. c. 3.* → `bon-itin-c3`, `bon-brev-p4-c1` *Itinerar. c. 4.* → `bon-itin-c4`. No chunk change.
212. **J-26 queued as a watch:** p. 128 n. 9 *Isai, 6, 4.* (comma after the book) makes no record; if a parse fix ever binds it, the row must carry the r. 57 C2 printed-slip annotation to **Isa. 6:3**, never silently 6:4. Test case only; no barrier, nothing to fix now (the ruling 151 form).
213. **J-17 test cases recorded** in the J-list job: p. 130 n. 14 *vide pag. 128, notam 1* → `bon-regim` with no `fn-` anchor (the *notam* accusative a widened `nota(m|s)?` must catch; n. 7's *nota 1* gets `#fn-p128-1`); p. 129 n. 9's unbound coordinate locus *; p. II. a. 2. q. 1.* Nothing owed at the close.
214. **(a) One code commit:** `build-content.mjs` `cleanApparatusEntry()` keeps hard breaks (only where the source has them; a blank line directly before a hard-broken line becomes a break), and `text-reader.tsx`'s numbered and `tr-` renderers use a small `renderLines()` (`\n` → `<br/>`). Verified: `content.json` changes only at `bon-regim` p128-3. Paragraph breaks corpus-wide (103 halves / 51 chunks) are out of scope, a separate job.
215. **One code commit:** `VOL8_WORKS` gains `regimine-animae` pp. 128–130, `complete: true`, Classis I (the ruling-184 form); full site build verified in `site/out/` (`/tome/8`, `/progress`).
216. **Plate deletion approved:** `raw/vision/vol8/p-129.png`, `p-130.png`; p. 128, p. 131, pp. 68, 88, 99, 107, the reference set and `plate-lignum-vitae.png` kept (23 files).
217. Opusc. VII closes on the record once 205, 207, 214, 215 and 216 are applied. No deploy (ruling 11's next boundary is after Opusc. X). Opusc. VIII *De sex alis Seraphim* (pp. 131–151) needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 218–232 — *De sex alis Seraphim* (Opusc. VIII) (Wilson, 2026-11-30: "Opus go")

The decisions of `manual-review/sex-alis-pilot-scouting.md` § Decisions, each **as its ⭐ recommendation** (ruling = 217 + decision number; decision 16 is a reminder, not a ruling). Wilson's go also covers running the work-close gate straight after the build (the stop comes at the gate's docket).

218. **Burn approved:** build *De sex alis Seraphim* (5 chunks + work-close gate + applying its rulings, ≈ 2.1M tokens, range 1.9–2.4M), one Opus agent per chunk, sequential. Nothing past Opusc. VIII is approved.
219. Five chunks: `bon-alis-c1-2` (pp. 131–136, with the Prologus), `bon-alis-c3-4` (136–140), `bon-alis-c5-6` (140–147), `bon-alis-c7` (147–151), `bon-alis-add` (151).
220. The Prologus folded into `bon-alis-c1-2`, unnumbered and unanchored.
221. The Additamentum its own chunk (`UNNUMBERED_ADDITAMENTUM`), its 42 rubrics rendered as a list in both languages, p. 151 n. 1 in full; *EXPLICIT OPUSCULUM CUM TABULA.* → "Here ends the little work, with the table."
222. New chunk-level attribution value `tabula`, `author: null` (rulings 19 / 100 / 109); tag "table of contents"; status line: "An additamentum: a table of the work's principal sentences, transmitted after the Prologus in the collated Munich codex and the first edition (Strasbourg 1495) and printed by the Quaracchi editors after the work; they do not name its author."
223. Slug `sex-alis-seraphim`, prefix `bon-alis-`, book id 29, English title "On the Six Wings of the Seraph", `countLabel` "a prologue, 7 capitula and an additamentum".
224. The work itself takes no attribution label (genuine, Prolegomena § 8 a–b).
225. Headings: *Capitulum N.* → "Chapter N.", subtitles translated; a `tr-headings` note on "Chapter I." stating that the division and titles are the editions' (p. 147 n. 6, p. 151 n. 1; Quaracchi re-cut the Vatican's eight into seven) (rulings 18 / 138's form).
226. *rector* → "ruler" (*rector animarum* "ruler of souls", *regere* "rule"); *regimen* → "governance" (ruling 189's title).
227. Bernard's *subesse / coesse / praeesse* (Cap. I ¶ 1) → "to be under … to be with … to be over"; *praeesse* "to be over" elsewhere.
228. *continentia* (Cap. VI ¶ 8) → "bearing", with p. 144 n. 3 (Du Cange *Contenance*) in full.
229. Judg. 9:11 (Cap. II ¶ 5) keeps the Douay "my sweetness, and my delicious fruits" (exemption test passes: quoted as a verse, no body prose leans on either word).
230. *pontifex* → "pontiff" at every site ("the supreme Pontiff" for the Pope); *vicarius Dei / Christi* of the prelate → lowercase "vicar".
231. The new register rows as tabled in the scouting sheet, provisional until the work-close gate.
232. J-list (queued, nothing built now): **J-27** *de Sex alis Seraphim, c. N. n. M* → `bon-alis-…` (Quaracchi numbering; inbound Opusc. XIV *c. 6. n. 19* → `bon-alis-c5-6`), queued with J-18; **J-28 (watch)** tomes I–VII cite the Vatican's eight chapters (`bon-serm-s3` p. 561 n. 5 *c. 8* = Quaracchi c. 7 ¶ 7, p. 149): never bind by printed number; a tome-scoped *c. N → c. N−1* rule only if a second site appears; ruling 151's *Num.* watch extended to p. 135 n. 2 and p. 140 n. 3.

## Vol VIII rulings 233–255 — the *De sex alis Seraphim* work-close gate (Wilson, 2026-11-30: "Approve all")

The docket of `manual-review/vol8-sex-alis-workclose-gate.md` § THE DOCKET, each **as its ⭐ recommendation**:

233. Ruling 231's provisional rows ratified as the Opusc. VIII rows, binding the later Classis I works (the ruling-89 / 116 / 145 / 171 / 200 form): *rector* "ruler" / *rector animarum* "ruler of souls" / *regere* "rule"; *regimen* "governance"; *subesse / coesse / praeesse* "to be under / to be with / to be over", *qui praesunt* "those who are over"; *magisterium* "mastership"; *zelator* "zealot"; *pastor / grex* shepherd / flock; *superior* "superior"; wing / feather; "the ecclesiastical Seraph"; the seven chapter titles; *exemplaritas vitae* "exemplariness of life"; *continentia* "bearing" (Cap. VI ¶ 8); *pontifex* "pontiff"; *vicarius* lowercase "vicar"; the rational of judgement / rows / stones; palaestra; jubilations / absorption of the spirit; the Divine Office / the third hour; dispense; false brethren; *excessus* "excesses" (fault) / "transports" (mental); the explicit; the builders' *habilitatio profectus spiritualis* "fitting-out for spiritual progress" and the table's *socialiter vivere* "to live sociably"; rulings 235–239 folded in.
234. The governed rows and ratified corpus rules and rulings 226–230 as applied (piety 10 / 10, decency 5 / 5, observance with the misprint *obervantiae*, charity / dilection, devotion, rest, *vacare*, *lux* "light" with no *lumen*, *ratio*; the two same-sentence pairs; I Cor. 11:31 *diiudicaremus* kept Douay) recorded as checked; no edit.
235. Wis. 6:6 *his qui praesunt* → "for those who are over" ratified (ruling 227 extended to a verse quoted as a verse; the exemption test fails).
236. Heb. 4:15 *Pontificem* → "a Pontiff" ratified (ruling 230, every site).
237. Deut. 1:13 *principes* → "princes" ratified ("ruler" kept for *rector*).
238. *continentia* → "bearing" only where the Du Cange sense stands (Cap. VI ¶ 8); "continence" for the vow (c1-2 Cap. II ¶ 7, c5-6 Cap. VI ¶ 6); the row amended so.
239. Wis. 8:16 *conversatio* → "Her converse" ratified; the row reads "conduct" for manner of life, "converse" for company (ruling 118).
240. **(a)** Table rubric 19 keeps its printed clause; one `tr-` note (`tr-rubrica`, English only, at "third") in `bon-alis-add`: the rubric is elliptical, n. 4 supplies the condition, Cap. IV ¶ 7 gives the sense, "that he not [cease to] carry out his office when reviled".
241. The table's 42 rubrics against the body's English recorded as checked.
242. The two `tr-` notes (`tr-headings`, `tr-vacare`) ratified as built.
243. **(a)** `tr-suavitas` added to `bon-alis-c5-6` at Cap. V ¶ 6 "more suave" (English only, on `bon-praep`'s model): one pair, *suavior … dulcedo*, Ps. 24:8 *Dulcis* kept Douay.
244. The six "(so printed)" sites (p. 131 n. 3 *Vers. 13. 14.*; p. 133 *irc*; p. 134 *obervantiae*; p. 138 *ct*; p. 143 n. 5 *cst*; p. 145 *ct ca*, two eyeless sorts) recorded as built (ruling 70's form).
245. **(a)** One `PRINTED_SLIPS` row in `tools/build-citations.py`: `bon-alis-c1-2` `latin_body` `p131-3` `1Tim 3:13` → `1Tim 3:14`; ledger re-run, slips 24 → 25, filed target unchanged, no other record moved.
246. **(a)** `bon-alis-c7` Notes: the two p. 148 R glosses amended to *Petend[a] pro se t[ria]* and *Officii d[ivi]ni institu[en]di 5 cau[sae]*; the other clipped marginalia recorded as built (ruling 125's form).
247. **(a)** `bon-alis-c5-6` Notes-only correction: "The noun 'bearing' is used nowhere else in the chunk (Cap. V ¶ 1's 'bearing the labour' renders the verb *tolerare*)". No text change.
248. **J-29 recorded as a watch:** the bare *Num. 7.* intra-work pointers (p. 135 n. 2, p. 140 n. 3) make no record; should a ledger run ever produce a `bon-alis-c1-2 apparatus:p135-2` or `bon-alis-c3-4 apparatus:p140-3` `Num 7` row, it is a defect to be ruled then. No barrier now.
249. **J-30 queued** in the J-list tool job: p. 137 n. 2 *sed in Luc. 19, 26.* makes no record while its siblings bind (likely trigger: the *in* before the locus). Test case: p. 137 n. 2 → `Luc 19:26` (A). Before/after byte comparison. No chunk change.
250. **J-31 queued:** the one-chapter-book rule. For *Abd.*, *Philem.*, *II. / III. Ioan.*, *Iudae*, a lone number is the verse. Test case: p. 145 n. 9 *II. Ioan. 8.* → `2Ioan 1:8` (QA 219 → 218). Controls: every existing `ch:v` citation of those books unchanged. Before/after byte comparison. No chunk change.
251. **J-27 / J-28 / J-25 test cases recorded:** J-27, Opusc. XIV *c. 6. n. 19* = Cap. VI ¶ 19 in `bon-alis-c5-6`; c7 resolves by its `paragraphs: "1-15"`; the three two-run chunks wait on J-18. J-28 (watch), `bon-serm-s3` p. 561 n. 5 *c. 8* = Quaracchi Cap. VII ¶ 7 (p. 149), no sex-alis record today, as required. J-25, p. 133 n. 1 *Itinerar. mentis in Deum, prolog. n. 1. 2.* → `bon-itin-prol` (today `work:itinerarium`). Nothing owed at the close.
252. The `tabula` wiring's composed wordings (tag, JSON-LD `disambiguatingDescription`, Cite parenthesis, export `author_note`, export README) ratified as built.
253. **One code commit:** `VOL8_WORKS` gains `sex-alis-seraphim` pp. 131–151, `complete: true`, Classis I (the ruling-184 / 215 form); full site build verified in `site/out/` (`/tome/8`, `/progress`).
254. **Plate deletion approved:** `raw/vision/vol8/p-132.png` … `p-151.png` (20 files); p. 131, p. 152, pp. 68, 88, 99, 107, 128, the reference set and `plate-lignum-vitae.png` kept (24 files).
255. Opusc. VIII closes on the record once 240, 243, 245, 246, 247, 253 and 254 are applied. No deploy (ruling 11's next boundary is after Opusc. X). Opusc. IX *Officium de Passione Domini* (p. 152 on) needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 256–269 — *Officium de passione Domini* (Opusc. IX) (Wilson, 2026-11-30: "Opus go")

The decisions of `manual-review/officium-passione-pilot-scouting.md` § Decisions, each **as its ⭐ recommendation** (ruling = 255 + decision number; decision 15 is a reminder, not a ruling). Wilson's go also covers running the work-close gate straight after the build (the stop comes at the gate's docket).

256. **Burn approved:** build the *Officium de passione Domini* (1 chunk + work-close gate + applying its rulings, ≈ 0.78M tokens, range 0.64–0.94M), one Opus agent per step, sequential. Nothing past Opusc. IX is approved.
257. ONE chunk `bon-offpass` (not `bon-off`: kept clear for Opusc. XIX *Epistolae officiales*), pp. 152–158, `type: opusculum`, division 1, no `paragraphs:` (no ¶ numbers printed).
258. English title "Office of the Passion of the Lord", slug `officium-passione`, book id 30, `countLabel` "8 hours", unit "hour", new genre "Liturgical office".
259. No attribution label (genuine, *satis certum*, Prolegomena § 9 a: the St Louis testimony); one `## Notes` line that the printed text is the editors' choice among divergent codices, mostly A B D (§ 9 b, p. 152 n. 1).
260. Headings: the eight hours (Prime included) as `###` "At Matins. / At Lauds. / At Prime. / At Terce. / At Sext. / At None. / At Vespers. / At Compline.", `#### At the Nocturn.` under Matins; *Hymnus.* / *Capitulum.* / *Lectio N.* / *Oratio.* as `####` display lines ("Hymn." / "Chapter." / "First Lesson." / "Prayer."); *Antiph.*, *Psalm*, *Invitatory.*, *Absolution.*, *Blessing.* as run-in italic labels, *Antiph.* kept as printed (ruling 8).
261. Verse: each strophe a `>` block with hard breaks (the `bon-lv-add` form, a blank line between strophes); the English line-for-line and literal, without metre or rhyme; the doxology transcribed at all eight sites.
262. ℣ (U+2123) and ℟ (U+211F) kept as symbols in both languages; the printed `*` kept and escaped `\*`.
263. Cues split: (a) psalm and canticle incipits keep the printed Latin, italic and untranslated, numbered as printed (ruling 141); (b) antiphon cues, responsory repetenda and the Invitatory refrain in English, the cue being the opening words of the full English text printed nearby.
264. Fixed formulas in English ("Glory be to the Father, etc.", "Our Father.", "Thanks be to God.", "Who livest and reignest, etc.", "Bid, sir, a blessing." / "Blessing.", "But thou." + a Notes line); *Kyrie eleison, Christe eleison*, *Alleluia*, *Amen* kept.
265. *Capitulum.* (the hour's short reading) → "Chapter.", with one `tr-capitulum` note saying it is a liturgical reading and not a division.
266. Vespers hymn *Consors paterni luminis* → "Sharer in the Father's lumen" (rulings 86 / 142 / 197), one `tr-lumen` note on `bon-praep`'s model.
267. *versus / versiculus* by sense: "verse" for a hymn line, "versicle" for the liturgical ℣ (ruling 87's row scoped to the strophe sense).
268. The new register rows as tabled in the scouting sheet, provisional until the work-close gate.
269. J-list: no resolver row (no inbound citation exists); p. 155 nn. 1, 2, 6 recorded as J-17 test cases and the five Breviary / Missal pointers as J-14 test cases in the queued tool job; nothing built now.

## Vol VIII rulings 270–286 — the *Officium de passione Domini* work-close gate (Wilson, 2026-11-30: "Approve all")

The docket of `manual-review/vol8-officium-passione-workclose-gate.md` § THE DOCKET, each **as its ⭐ recommendation**:

270. Ruling 268's provisional rows ratified as the Opusc. IX rows, binding the later Classis I works (the ruling-89 / 116 / 145 / 171 / 200 / 233 form): the hour names and display lines; the formulas; *passio* lowercase "passion"; *plaga* "stripe" / *vulnus* "wound"; *livor* "bruise(s)"; reproaches / insults / spittings / blows / scourges / slaps / scars; *vendito … prodito* "sold … betrayed"; "gibbet"; "buffeted"; responsory / short responsory / Collect / Suffrages / commemoration / Course / Hours / little book of prayers / Absolution; refreshment; the borrowed hymn lines literal; *clave mortis tuae dignantissimae* "by the key of thy most condescending death"; *planctus et lamentatus* "bewailed and lamented"; *versus / versiculus* by sense, with *versiculos* of a psalm → "verses"; rulings 271–272 folded in.
271. John 19:3 *dabant ei alapas* → "they gave him slaps" ratified (Douay "blows"; "blows" kept for *verbera*, three sites).
272. I Pet. 2:24 *cuius livore sanati sumus* → "by whose bruises we are healed" ratified (Douay "stripes"; "stripe" kept for *plaga*; the Douay's own Isa. 53:5 "bruises").
273. The governed rows, ratified corpus rules and rulings 257–264, 267 as applied recorded as checked; no edit.
274. The two `tr-` notes (`tr-lumen`, `tr-capitulum`) ratified as built, `tr-capitulum` with ruling 275's correction.
275. **(a)** Seven *Capitula* and seven *Orationes*, not eight; all five places corrected: `tr-capitulum` "(eight times, …)" → "(seven times, one at each hour from Lauds to Compline)"; frontmatter `transcription_status` "eight chapters" → "seven chapters"; Notes Headings *Capitulum* "(8;" → "(7;" and *Oratio* "(8)" → "(7)"; the scouting sheet's row "*Capitulum* (liturgical, ×8)" kept with the bracket "[×7: Lauds to Compline; Matins has lessons instead; corrected at the gate, ruling 275]" (the ruling 205 form).
276. **(a)** The seven `<!-- page N -->` comments inserted in `bon-offpass` `## English` at the points the Latin and the Notes' page-break map give (152 under `## English`; 153 before the first "Bid, sir, a blessing."; 154 before `### At Lauds.`; 155 between the Prime hymn's strophe 2 and its doxology; 156 between the Sext hymn's strophe 1 and "Honour and blessing"; 157 before the full antiphon "Worthy art thou, O Lord, …"; 158 after the Compline chapter's "℟. Thanks be to God[^p157-7]."); a comment directly after a `>` line gets a blank line before it in both languages. English sequence = Latin (152–158); apparatus and census unchanged.
277. *Canticum Simeonis, Luc. 2. 29.* (p. 158 L) recorded as built, no marker.
278. p. 152 n. 8 A *divisi*, G *Collaphizabant* (p. 155 n. 3), the editors' three *(!)* sites and p. 153 n. 1 *Matth. 27, 27-50* recorded as built.
279. **(a)** p. 155 n. 6 *(vide supra pag. 154. notam 1.)*, a Quaracchi slip (the antiphon *Locuti sunt* stands in p. 153 n. 8), recorded as printed; **J-32 queued as a watch:** when J-17 lands, p. 155 n. 6 binds as printed to `#fn-p154-1` (the index never emends) and carries a printed-slip annotation to `#fn-p153-8` in the r. 57 C2 form if the slip table is extended to crossrefs, never silently re-pointed; before/after byte comparison.
280. The `\*` change in `renderInline` ratified as built (rendered change confined to `bon-offpass`, measured over 183,259 `content.json` strings). **Edge recorded:** a `\*` inside an italic run (`*foo \* bar*`) would be swallowed by the emphasis pattern opening at the first `*`, leaving `<em>foo \</em>`; the fix would be for the emphasis patterns to skip `\*`. No instance in the corpus (0 measured); no change now.
281. **J-17 / J-14 test cases recorded (ruling 269):** p. 155 n. 1 → `#fn-p152-7`; p. 155 n. 2 → `#fn-p154-2` (+ *[vide infra ad Completorium]*, an hour pointer with no ledger form); p. 155 n. 6 (ruling 279, J-32); the five Breviary / Missal pointers make no record of any kind (measured). Nothing owed at the close.
282. **(a)** One derived-data commit at this close: `python3 tools/build-authorities.py` → `python3.11 tools/build-index-json.py`, `index/authorities.tsv` verified as exactly the 124 additions (0 removals, no `bon-offpass` row), counts checked. **Standing rule from Opusc. X on: the three-step ledger (`build-citations.py` → `build-authorities.py` → `build-index-json.py`) runs at each work-close gate**, so the gate measures what will deploy.
283. The superseded resume block's unpushed count ("89", one high; measured 88 after `8afc8a7`) recorded only; no correction to the superseded block.
284. **One code commit:** `VOL8_WORKS` gains `officium-passione` pp. 152–158, `complete: true`, Classis I (the ruling-184 / 215 / 253 form); full site build verified in `site/out/` (`/tome/8`, `/progress`).
285. **Plate deletion approved:** `raw/vision/vol8/p-153.png` … `p-158.png` (6 files); p. 152, p. 159, pp. 68, 88, 99, 107, 128, 131, the reference set and `plate-lignum-vitae.png` kept (25 files).
286. Opusc. IX closes on the record once 275, 276, 282, 284 and 285 are applied. No deploy (ruling 11's next boundary is after Opusc. X). Opusc. X *Vitis mystica* (pp. 159–229) needs its own mini-pilot and its own "which model, and go?".

## Vol VIII rulings 287–305 — *Vitis mystica* (Opusc. X) (Wilson, 2026-12-01: "Opus go whenever it finishes", given before the scouting reported)

The decisions of `manual-review/vitis-mystica-pilot-scouting.md` § Decisions (commit `51d8f69`), each **as its ⭐ recommendation** (ruling = 286 + decision number; decision 20 is a reminder, not a ruling). Wilson's go also covers running Gate A straight after the body build (the stop comes at Gate A's docket, where Go 2 is asked).

287. **Go 1 approved:** build the body (6 chunks), run Gate A straight after, apply its rulings, ≈ 2.7M tokens (range 2.4–3.1M), one Opus agent per chunk, sequential.
288. **Go 2 asked separately at Gate A's docket** (Additamenta: 9 chunks + work-close Gate B + apply, ≈ 3.95M, range 3.4–4.6M). Nothing past the body and Gate A is approved.
289. Body manifest, six thematic groups: `bon-vit-c1-2` pp. 159–161 (with the Prologus) · `bon-vit-c3-4` 162–168 · `bon-vit-c5-6` 168–172 · `bon-vit-c7-13` 172–179 · `bon-vit-c14-17` 179–183 · `bon-vit-c18-24` 183–189.
290. Additamenta manifest, nine chunks: `add1-3` · Add. IV in five (split at Caput XIX / XXIV / XXVIII / XXXI) · `add5` · Add. VI in two (split at Caput XLVI), ids as the scouting sheet tables them.
291. Two gates: Gate A (body) and Gate B (Additamenta; the work close).
292. Additamenta label: reuse `interpolatio`, its status line made witness-neutral ("a later interpolation into the text, removed by the editors from the genuine work"; witnesses in each chunk's Notes); Opusc. IV's line is re-worded with it.
293. The Additamenta are in scope and translated in full (§ 10 d *quia utilia continent*; ruling 4's presumption).
294. Slug `vitis-mystica`, prefix `bon-vit-`, book id 31, English title "The Mystical Vine, or Treatise on the Passion of the Lord", initial E, `countLabel` "a prologue, 24 capitula and 6 additamenta".
295. The body takes no attribution label (the genuine short form, § 10 a, c).
296. The Prologus folded into `bon-vit-c1-2`, unnumbered.
297. Headings: `Capitulum N.` → "Chapter N.", subtitles translated, one `tr-headings` note on "Chapter I." (the inscriptions vary and are omitted in some codices: p. 160 n. 6, p. 172 n. 7, p. 187 n. 9); Additamenta `Caput N.` → "Chapter N." with a `tr-` note that these are the longer recension's numbers and collide with the body's XVI–XXIV.
298. Note-borne interpolations rendered in full, Latin and English, unlabelled, named in each chunk's Notes.
299. ¶ numbers as printed in both systems (body restarts per chapter; Additamenta keep Bonelli's running numbers); `paragraphs:` on the single-run Additamenta chunks only.
300. The new register rows as tabled in the scouting sheet, provisional until the gates.
301. *excessus* ¶ 120 → "excess" (the measure sense; the writer's own digression).
302. Cap. IX ¶ 1 *Dulce verbum et suave* → "a sweet word and a suave" (ruling 58); Ecclus. 24 at ¶ 148 Douay.
303. Ps. 103:2 *amictus lumine* Douay "light"; Add. IV ¶ 118 *in cuius lumine videbitur lumen* → "lumen" (ruling 86's test).
304. Corrigenda rows for pp. 185 and 223 applied at build and recorded in Notes.
305. J-list (queued, nothing built now): **J-33** resolver rows for the *Vitis* in Quaracchi numbering (body *c. N. n. M* → the group chunk, J-18's fifth customer; Additamenta *n. M* by Bonelli range); **J-34 (watch)** tomes III / IV / VII cite the long recension "inter opera Bernardi" (*c. 2 n. 4* → p. 161 n. 9; *c. 36-41* → Capp. XVIII–XXIII; *c. 43 n. 148* → `add5`; *c. 46 n. 163* → `add6-n160-177`): bind by Bonelli *n.* where it falls in an Additamentum, never to `bernard`; **J-35** the twelve intra-work `pag. N nota M` pointers as J-17 test cases.

## Vol VIII rulings 306–330 — the *Vitis mystica* Gate A (body) (Wilson, 2026-12-01: "Approve all, opus go")

The docket of `manual-review/vol8-vitis-mystica-gate-a.md` § THE DOCKET, each **as its ⭐ recommendation**; "opus go" answers item 330 (Go 2) separately:

306. Ruling 300's provisional rows ratified as the Opusc. X body rows, binding the later Classis I works (the ruling-89 / 116 / 145 / 171 / 200 / 233 / 270 form): *vitis* vine / *vitis mystica* the mystical vine / *vinea* vineyard / *palmes* branch; *praecisio / praecidere* pruning / prune (apart from *amputare* cut away, *concidere* cut back, *abscindere* cut off); *circumfossio / circumfodere* digging about / dig about (*perfodere* dig through); *ligatura / ligare / vinculum* binding / bind / bond, "the seven bonds"; *plantare* plant / *cultura* tending; *cithara / chorda* harp / string; *effusio sanguinis* shedding of blood, "the first … seventh shedding"; rose / lily / violet / saffron; *corona spinea / clavi*; the 24 chapter titles as built; rulings 307–315 folded in. The Additamenta-only rows (*aureola*, *trabea*, *lychnus*, *botrus / granum*, *virgines Christi*, the abuses of Add. V, the *Explicit*) stay provisional for Gate B.
307. *dolor / doleo / condoleo* → "sorrow" ratified at every site (52 Latin), *tristitia / contristari* "sadness / grieve" kept apart.
308. *statua* → "post" / *columna* → "pillar" ratified.
309. *dilectio* "dilection" inside Cant. 8:6 and *sponsa* "bride" inside Cant. 4:9 ratified (ruling 86's exemption fails: the body leans on both words; rulings 27, 63 hold).
310. *species* fairness / species, *decor* comeliness, *speciosus* comely, *formosus* beauteous (Douay "beautiful" inside the quoted Canticle), *pulcritudo* beauty ratified as built.
311. *traditor* "betrayer" / *proditor* "traitor"; *dilector / amator* "lover" ratified as built, c5-6 Cap. V ¶ 6's noun-to-verb turn ("O how many have delivered thee up!") included.
312. *suavis* ratified as built (p. 174 n. 7 *Verbum bonum et suave* "a good word and a sweet"; Cap. IX ¶ 1 "a sweet word and a suave"; Cap. XXIII ¶ 2 "O most sweet").
313. **(a)** Received-name exception: `bon-vit-c18-24` p. 186 n. 10 *in festo Ss. quinque plagarum* → "on the feast of the Five Holy Wounds (*quinque plagarum*)", English only, the Latin kept in italics; the exception scoped to a feast's proper name (the ruling-233 form); *plaga* "stripe" stands everywhere else.
314. Three Douay readings adjusted to the printed Latin ratified (Cant. 6:12 *Sunamitis*, Ps. 68:8 *confusio*, Ps. 63:7 *cor altum* "a high heart").
315. The governed rows, ratified corpus rules and rulings 289, 294–299, 301–304 as applied recorded as checked; no edit.
316. The two `tr-` notes (`tr-headings`, `tr-corrigenda-p185`) ratified as built.
317. **(a)** `tr-suavitas` added to `bon-vit-c7-13` at "a suave" (English only, the `bon-alis-c5-6` model): one pair, *Dulce … suave*; p. 174 n. 7's *Verbum bonum et suave* takes "sweet" because *suave* stands there without *dulce*.
318. **(a)** One `tr-vacare` each in `bon-vit-c3-4` (at "be still", Ps. 45:11) and `bon-vit-c18-24` (at "free for him alone", naming Cap. XIX ¶ 2's *Nec vacat a mysterio*), English only, the `bon-alis-c5-6` model, each naming only its own sites.
319. **(a)** Two `PRINTED_SLIPS` rows in `tools/build-citations.py` (ruling 245's form): p. 163 n. 5 *Col. 3, 7* → Col 3:3 and p. 166 n. 5 *Matth. 27, 25* → Matth 27:26; slips 25 → 27, `index/citations.tsv` byte-identical. **J-36 queued:** extend the `PRINTED_SLIPS` key with an optional `raw_text`, then add p. 167 n. 3's row (*Psalm. 18, 6* `Ps 18:6` → `Ps 44:3`; the note carries two `Ps 18:6` records); before/after byte comparison.
320. The other printed sites recorded as built (p. 168 n. 7 *signifificare*; p. 170 n. 7 *Eph. 5, 2*; p. 178 n. 8 *donec. ipso*; p. 183 n. 1 *codd*; p. 186 n. 2 *Opusc. VII.*; p. 176 n. 7 *Ioan. 19, 29*; p. 180 n. 10; p. 182 n. 9 *Iudith 11, 6*; type debris omitted). **Watch folded into J-36's job:** when a resolver for *supra Opusc. N. <title>* lands, p. 186 n. 2 binds by the title (→ `bon-pvs-c5-6`), never by the numeral, with a printed-slip annotation.
321. **(a)** Three scouting-sheet brackets in `manual-review/vitis-mystica-pilot-scouting.md` (the ruling 205 / 275 form), nothing deleted: the page-runover count (8, not 6); *c. 17. n. 53* (Bonelli's numbering inside Add. IV); Cap. XXIV's rubric (A C D E + edd. omit, F differs).
322. **(a)** The Mone barrier in `scan_page` (`tools/build-citations.py`): a bare `pag. N` immediately preceded by `p. <roman>.` is an outside book's part and page and makes no record; committed with the ledger re-run (−1 record exactly: `bon-pvs-c5-6` p. 123 n. 6 → `bon-vit-c5-6+bon-vit-c7-13`), then `build-index-json.py`.
323. **J-18 / J-33 test cases recorded** (nothing owed): J-18 live intra-chunk case p. 164 n. 6 *Supra n. 2* (c3-4); J-33 p. 168 n. 5 *c. 1. n. 2* → c1-2; p. 172 n. 3 *[c. 3.]* → c3-4; p. 178 n. 3 *c. 11. n. 1* → c7-13; p. 179 n. 8 *c. 1. n. 2*; p. 181 n. 10 *c. 3. n. 4*; p. 183 n. 1 *supra c. 5. n. 2* → c5-6; p. 183 n. 4 *supra c. 2. n. 1* → c1-2; p. 187 n. 8 *c. 3. n. 2. seqq.* → c3-4. All make no record today.
324. **J-34 (watch) test cases recorded:** *c. 2 n. 4* → p. 161 n. 9 (mutual pair with `bon-sent-III-d3-p1-a2-q3` n. 15); *c. 36-41* → Capp. XVIII–XXIII (offset 18; p. 187 n. 8's *c. 42* continues it); Bonelli's own *c. 17. seqq.* at p. 181 n. 7 (a third numbering, recorded, not resolved); the long text inserts Add. IV after Cap. XIV ¶ 1 (p. 180 n. 2). Inbound sites make no record and no `bernard` row. Nothing owed.
325. **J-35 recorded:** five body `pag. N nota M` pointers already bind at note level (p. 163 n. 7, p. 186 n. 10 → `fn-p159-1`; p. 170 n. 10 → `fn-p176-7`; p. 177 n. 1 → `fn-p170-4`; p. 188 n. 7 → `fn-p167-8`); the body → Additamenta pointers wait for Go 2; the reverse pointers are Gate B's. Nothing owed at Gate A.
326. The body's *ibidem* (`bon-vit-c18-24 latin_body`, Cap. XXIV ¶ 3) as an `ibid` anaphor recorded; no change (the class, if ever fixed, is a J-list job).
327. Derived data and registry recorded: no derived-data commit owed beyond rulings 319 / 322; no `VOL8_WORKS` `vitis-mystica` row at Gate A (the work closes at Gate B); `KNOWN_TOTALS_VOL8["189a"] = 8` owed by `bon-vit-add1-3`.
328. **Plate deletion approved:** `raw/vision/vol8/p-160.png` … `p-188.png` (29 files); p. 159, pp. 189–230, pp. 68, 88, 99, 107, 128, 131, 152, the reference set and `plate-lignum-vitae.png` kept.
329. Gate A closes on the record once 313, 317, 318, 319, 321, 322 and 328 are applied. No deploy (ruling 11's boundary is after Gate B's docket is applied, the Opusc. X close). Push and deploy stay Wilson's separate OKs.
330. **Go 2 approved ("opus go"):** build the Additamenta, 9 chunks (`bon-vit-add1-3` · `add4-n50-63` · `add4-n64-79` · `add4-n80-92` · `add4-n93-107` · `add4-n108-120` · `add5` · `add6-n153-159` · `add6-n160-177`, divisions 7–15, pp. 189–229, 641 notes) under rulings 290, 292, 293, 299, then the work-close Gate B, then apply; ≈ 4.5M tokens (range 3.9–5.2M); one Opus agent per chunk, sequential. **`bon-vit-add1-3` first**, carrying ruling 292's witness-neutral `interpolatio` status-line rewording (which also re-words Opusc. IV's line, with the JSON-LD / Cite / export paths) and `KNOWN_TOTALS_VOL8["189a"] = 8`.

## Vol VIII rulings 331–356 — the *Vitis mystica* Gate B (work close) (Wilson, 2026-12-01: "Approve all push and deploy")

The docket of `manual-review/vol8-vitis-mystica-gate-b.md` § THE DOCKET, each **as its ⭐ recommendation**; "push and deploy" answers item 355 (no ⭐), Wilson's own OK:

331. Ruling 300's Additamenta rows and every provisional row the Additamenta builders added ratified as the Opusc. X Additamenta rows, binding the later Vol VIII works (Classis II and the Appendix; the ruling-89 / … / 270 / 306 form): *aureola* aureole, *trabea* trabea, *lychnus* wick, *botrus / granum / uva / mustum* cluster / grain / grape / new wine, *acinus* grape-skin, *flosculus* floweret, *vinum myrrhatum*, *virgines Christi* virgins of Christ, *Nazarenus* the Nazarene (*florens* flowering), *holocaustum*, the five abuses ("too soon, daintily, too much, greedily, eagerly"), the *Explicit* "Here ends the book which is called The Vine.", and the ≈ 50 builders' rows from *exterminatio* "wasting" to *stigmata* "marks" (Gate B Pass 2's list); rulings 332–335 folded in.
332. **(a)** *mansuetudo* → "mildness" at every Opusc. X site where *mitis* "meek" stands near: one word in `bon-vit-add1-3` ¶ 29 English (*meekness* → *mildness*) and its Notes row; the other Vol VIII works not reopened.
333. The two by-context rows ratified, the tests written into the rows: *candor / candidus* "whiteness / white" unless *albus / albedo* stands against it ("bright / brightness", n64-79 ¶ 66); *despectio* "lowliness" unless a *respect-* word stands against it ("disregard", n80-92 ¶ 85).
334. **(a)** *iucundus / iucunditas* conformed: the nine `bon-vit-add6-n160-177` sites → "delightfulness / most delightful" (¶ 168's Ps. 15:11 *Adimplebis me iucunditate* keeps Douay "joy", the Ecclus. 15:6 exemption); *delectabilis* → "delectable" at every site (n50-63 ¶ 56 ×2, n160-177 ×2 incl. "delectably"), *delectatio / delectari* "delight / be delighted" kept; Notes lines.
335. **(a)** *dolor* "pain" ×2 in `bon-vit-add5` conformed to ruling 307: ¶ 141 "without any sorrow", p. 219 n. 12 "soothes sorrow"; English only.
336. The `tr-` notes ratified as built: `tr-caput` (add1-3), `tr-suavitas` ×3 (¶¶ 52, 112, 141), `tr-lumen` ×2 (¶¶ 118, 142), `tr-vacare` (n93-107), `tr-corrigenda-p223` (n153-159).
337. **(a)** `tr-lumen` added to `bon-vit-add4-n93-107` at "the true lumen" (¶ 103), English only, the n108-120 / add5 form, naming ¶ 103 and the Jas. 1:17 exemption.
338. Rulings 290, 292, 293, 298, 299, 301, 302, 303, 304 as applied recorded as checked; no edit.
339. **(a)** The `interpolatio` status line reworded, ruling 292's clause kept word for word and "Quaracchi" moved out of the subject: chunk line → *"An additamentum, printed after the work in the Quaracchi edition: a later interpolation into the text, removed by the editors from the genuine work."*; JSON-LD / export → *"Printed after {work} in the Quaracchi edition as an additamentum: a later interpolation into the text, removed by the editors from the genuine work."* (`attribution-status.tsx`, `reading-layer.mjs`); one code commit with a site build, verified on Opusc. IV and Vitis pages; the other statuses untouched.
340. Every Douay adjustment ratified as a class (Gate B item 340's three groups), with Ps. 132:1 following ruling 334 and no other exception.
341. The "(so printed)" sites recorded as built (Gate B item 341's list).
342. **(b)** ¶ 167 *recordamus* rendered as printed: "let us recall" (one English phrase in `bon-vit-add6-n160-177`); the Notes line keeps the conjecture *recondamus* as a reading, not adopted.
343. A `PRINTED_SLIPS` row added: `bon-vit-add6-n160-177` `apparatus:p228-15` `2Cor 1:27` → `2Cor 11:27` (p. 228 n. 15 prints *II. Cor. 1, 27*); slips 27 → 28.
344. **(a)** The own-source barrier in `tools/build-citations.py` (`scan_relative` + `resolve_anaphora` + `resolve_anaphora_across_chunks`, scoped to Vol VIII): a *loc. cit.* / *ibid.* directly preceded by an author siglum with comma or *Hoc*, or directly followed by *c. N* / *n. N*, names its own source and stays `unresolvable`; committed with rulings 343, 345 and the three-step ledger. **J-37 queued:** the two uncaught work-word anaphors (`bon-sol-c4-n9-19` p. 62 n. 2 *ibid. II. homil. 25* → `Matth 15:27`; `bon-vit-c5-6` p. 172 n. 4 *Cfr. ibid. enarrat. 2* → `Ps 21:17`) plus the bare-continuation case (ruling 345).
345. **(a)** One `D1_SITES` "retarget" row: `("bon-vit-add1-3", "apparatus:p190-8", "ibid. v. 41", "retarget", "Matth 25:41")`; J-37 test case: p. 190 n. 8's bare *25, 12* continuation that makes no record.
346. **J-38 queued:** a *secundum Hebr. / sec. Hebraeos / iuxta Hebraicam* barrier in the scripture scanner (the numeral after it is the Hebrew Psalter's and binds nothing; *Hebr.* after *secundum* is never the Epistle). Test cases: p. 173 n. 3 `Ps 145`; p. 190 n. 14 `Ps 9` + false `Hebr 10`; p. 197 n. 13 `Ps 116`; p. 207 n. 12 `Ps 10`; before/after byte comparison. Nothing applied at the close.
347. p. 192 n. 13 *supra c. 14. n. 1. pag. 179* (`page-multi`, c7-13 + c14-17; the locus c14-17) recorded as a J-33 test case; no change.
348. **J-39 queued (one authorities job, measured first):** (1) *Serm. N. in Cant.* → `sermones-in-cantica` (p. 197 n. 5, p. 216 n. 6, p. 219 n. 12, p. 225 n. 13, p. 228 n. 1; the class corpus-wide among Bernard's generic `sermones` rows); (2) *inter opera* in square brackets (p. 208 n. 12 → pseudo, not `jerome / epistolae`); (3) *de Nominib. Hebraic. de Epist. Pauli* not an *Epist.* (p. 222 n. 4); (4) *Op. imperfect. contra Iulian.* not also `contra-iulianum` (p. 224 n. 10); (5) table rows: Bede `in-matthaeum` (p. 190 n. 1), Ovid `remedia-amoris` and *Met.* (p. 193 n. 13, p. 194 n. 1), Damascene homilies *in Dormitionem* (p. 193 n. 17), Jerome *Dialogi contra Pelagianos* (p. 192 n. 9). Mabillon (p. 193 n. 6): no row owed. Nothing applied at the close.
349. **J-33 / J-34 / J-35 / J-18 / J-17 test cases recorded** (Gate B item 349's lists): J-33 the Additamenta *n. M* by Bonelli range (add1-3 nn. 20, 21, 29, 38, 39; n50-63 nn. 50–63, *supra c. 14. n. 1.*, *infra n. 63*, *supra n. 56*, *Num. praecedente*; n64-79 *Num. 66.*; p. 201 n. 16 *Cap. 6. n. 1.*, p. 203 n. 14 *n. 83.*; p. 214 n. 8, p. 215 n. 2; p. 216 n. 9, p. 220 n. 8, p. 221 n. 10; p. 224 n. 3 *supra c. 1. seqq.*; p. 192 n. 13); J-34 *c. 43 n. 148* → `bon-vit-add5` ¶ 148, *c. 46 n. 163* → `bon-vit-add6-n160-177` ¶ 163; J-35 reverse pointers bind at note level, the body's forward pointers carry no page; J-18 p. 223 n. 12 *supra nota 1*; J-17 p. 204 nn. 4, 11, p. 210 nn. 12–13, p. 229 n. 3. All make no record today; nothing owed.
350. **(a)** `bon-vit-add4-n64-79` `## Notes` re-quoted without the literal bracket-caret (`` `*…trunci*` `` + the p. 198 n. 4 marker + `` `*, id est …*` ``); Notes only.
351. Derived data recorded: rulings 343–345 make one tool commit with the three-step ledger re-run (`build-citations.py` → `build-authorities.py` → `build-index-json.py`), before/after in the commit.
352. One code commit: `VOL8_WORKS` gains `{ slug: "vitis-mystica", title: "Vitis mystica seu Tractatus de passione Domini", first: 159, last: 229, complete: true, classis: CLASSIS_I }` (`site/scripts/build-progress.mjs`), verified in `site/out/` (`/tome/8`, `/progress`). **Classis I complete** (body pp. 3–229; p. 230 blank).
353. **Plate deletion approved:** `raw/vision/vol8/p-189.png` … `p-228.png` (40 files); kept p. 159, p. 229, p. 230, pp. 231–233, pp. 1, 2, 28, 68, 88, 99, 107, 128, 131, 152, 579–583, 678, 679, 758, `plate-lignum-vitae.png`.
354. Opusc. X *Vitis mystica* closes on the record once 331–353 are applied. **Opusc. XI *Apologia pauperum*** (Classis II, pp. 233–330, ≈ 92K words) is next: its own mini-pilot and its own "which model, and go?" before anything is built.
355. **Wilson approved push and deploy** (ruling 11's "after X" boundary, reached once this docket is applied); carried out by the main session after this apply, push and deploy each as its own step (one deploy per OK; the site is not git-connected).
356. Gate B recorded as run (`manual-review/vol8-vitis-mystica-gate-b.md`); the J-list extended to J-39 (J-37 anaphor work-words and bare continuations, J-38 Hebrew-psalter barrier, J-39 authorities job).

## Vol VIII rulings 357–361 — Opusc. XI *Apologia pauperum* mini-pilot (Wilson, 2026-12-03: "go with your choices for the decisions, sonnet go for the build")

Scouting sheet: `manual-review/apologia-pauperum-pilot-scouting.md`. Each decision as its ⭐ recommendation:

357. **Chunking: 15 chunks** — `bon-apol-prol` (Prologus + *Capitula* list, pp. 233–235) · `bon-apol-c1` … `c6` · `c7-a`, `c7-b` · `c8` · `c9` · `c10` · `c11` · `c12-a`, `c12-b`. The Cap. VII and Cap. XII cuts at a paragraph boundary near the midpoint, fixed on the plate at the build.
358. **Prologus n. 1 (the editors' scholion, ¶¶ 1–4, incl. *non ante 1269*) translated in full.**
359. **The Vol V *Perfectione evangelica* rulings bind** (*dominium* split by sense, *ius/lex* held; census per site).
360. **Register:** *abdicatio / abrenuntiatio / renuntiatio* kept as three words (abdication / abrenunciation / renunciation); *loculi* = "purses"; both tested on the census at the first chunk that carries them, any departure disclosed in that chunk's Notes and carried to the work-close gate.
361. **Go: Sonnet builds all fifteen chunks**, one subagent per chunk, sequentially; Wilson's rulings at the work-close gate (Gate B-style docket). Budget ≈ 8–12M tokens all-in. Push and deploy are NOT covered (each its own OK).

## Vol VIII rulings 362–385 — the *Apologia pauperum* work-close gate (Wilson, 2026-12-03: "Approve all")

The docket of `manual-review/vol8-apologia-pauperum-gate.md` § THE DOCKET, items 362–385, each **as its ⭐ recommendation**; full text and the per-item applied-status table live in that file (copied here by pointer, 2026-12-05). The ones that bind later works: **365** *dominium* "ownership" in the property sense (against *usus*), "dominion" for lordship / sway and where it stands beside *proprietas*; **366** the pair *dominium et proprietatem* "dominion and ownership"; **367** *loculi* "purses", *zona* by verse; **374** the Opusc. XI registers ratified as binding Opusc. XII–XV; **375** printed slips kept as printed; **376** J-40 / J-41 / J-42 queued; **378** Douay adjustments ratified as a class; **379** no `tr-` note owed. 386 (push) and 387 (deploy) carried no ⭐ and were given separately.

## Vol VIII rulings 388–398 — Opusc. XII *Epistola de tribus quaestionibus* mini-pilot (Wilson, 2026-12-05: "yes on all decisions")

Scouting sheet: `manual-review/tribus-quaestionibus-pilot-scouting.md`. Each decision as its ⭐ recommendation (ruling = 387 + decision number):

388. **Burn approved:** build Opusc. XII (1 chunk + work-close gate + applying its rulings, ≈ 0.68M tokens, range 0.53–0.87M), **one Sonnet agent per step, sequential**. Wilson's go covers running the gate straight after the build (the stop comes at the gate's docket). Push and deploy are NOT covered. Nothing past Opusc. XII is approved.
389. ONE chunk `bon-trib`, pp. 331–336, `type: opusculum`, division 1, `paragraphs: "1-13"`.
390. English title "Letter on Three Questions to an Unnamed Master", slug `tribus-quaestionibus`, book id 33, no `countLabel` ("One text"), genre "Letter", `unit: ["text", "texts"]`, `classis: VOL8_CLASSIS_II`, initial `I`.
391. No attribution label; the master unnamed everywhere (title and English).
392. p. 331 n. 1 translated as printed, plus a `tr-corrigenda-p331` note quoting the Prolegomena (p. LXVIII) correction (cod. L is saec. XV, elenchus n. 8) and recording that the Prolegomena print "pag. 332" for p. 331; no emendation of the Latin.
393. p. 336 n. 6 (cod. L's closing addition + A B E's explicit) rendered in full in the apparatus; one `## Notes` line pointing to it from the Explicit; not promoted to the body.
394. The Opusc. XI rows bind: *dominium* "ownership" (both sites), *dominus* "owner", *proprietas* "ownership" incl. ¶ 2's plural, *interposita persona* "interposed person", *Fratres* "the Friars".
395. *magister* "master" / *magisterium* "the mastership"; *Magister Ordinis* (n. 6) "the Master of the Order", the editors' gloss rendered; II Tim. 1:11 Douay "teacher of the Gentiles" with a Notes line on *magister*.
396. *cedit solo* → "yields to the soil", one `## Notes` line on the Roman-law maxim (Digest XLI. 1, n. 10).
397. New register rows as tabled in the scouting sheet, provisional until the work-close gate.
398. Deploy reminder noted: push and deploy each Wilson's own OK; the close may ride with Opusc. XIII's.

## Vol VIII rulings 399–411 — the *Epistola de tribus quaestionibus* work-close gate (Wilson, 2026-12-05: "approve all")

The docket of `manual-review/vol8-tribus-quaestionibus-workclose-gate.md` § THE DOCKET, items 399–411, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Items 412 (push) and 413 (deploy) are NOT approved.

399. **Printed slips transcribed as printed:** p. 332 ¶ 2 `de qna tu intelligis`, p. 335 ¶ 12 italic `naturam temporis ct materiae`; both stated, with the intended reading, in a "(so printed)" sentence in the chunk's Notes (CORRIGENDA paragraph); S3 p. 333 ¶ 6 `cuiuscun?que` recorded there as damaged letters, standard form *cuiuscunque* kept. English unchanged.
400. **Marginalia list corrected to the plate:** p. 331 `[S]ecunda.`; p. 332 R `Obiectio …` with its legible second line `vita …`; p. 333 L first gloss four lines; p. 334 L `nnnm.` and `Notandnm.` as printed; p. 334 R `Notan[d]m.` / `Notao a` clipped; p. 335 L five clipped lines; "about 22" becomes **25**.
401. **Three Notes defects fixed:** the false "none is silently normalised" sentence replaced by the S1–S5 list; the doubled *magister* clause reduced to one; Notes item (6) marked discharged.
402. **English edits both made:** ¶ 6 "imposing on the Friars the authority"; p. 336 n. 6 "whited wall" (Douay, Acts 23:3); the Latin *parietem dealbatum* unchanged.
403. **Ruling 397's provisional register rows ratified** as the Opusc. XII rows, **binding Opusc. XIII–XV** (*magister* "master" / *magisterium* "the mastership"; *Magister Ordinis* "the Master of the Order"; *Minister Angliae* / *generalis*; *cathedra* "the chair"; *doctor* kept apart; *philosophantes* "those who philosophize"; *curiositas / curiosus* against *studiosus*; *conscientia Fratrum* refrain; *nuntius* "messenger"; *numismatum percussores* "coiners of money"; *lectitant, scriptitant*; *laniant, dissipant et aedificant*; *cedit solo* "yields to the soil"; *ruminare tanquam munda animalia*; *zelus secundum scientiam*; *Vale in Domino / in Christo*; the Explicit "Here ends the Letter on Three Questions."). No standing note for the *magister* / *magisterium* pun.
404. **Opusc. XI rows held, and the Douay class,** recorded as checked; no edit.
405. **p. 331 n. 1, `tr-corrigenda-p331`, p. 336 n. 6 (apparatus only) and the eleven cross-references ratified as built** (rulings 392 / 393).
406. **The citation-QA `ibid.` at p. 335 n. 12** recorded; no chunk change.
407. **J-43 queued** (resolver job; nothing built), test cases in the gate file item 407 and `next-session-resume.md`: same-work `ibid.` binding (p. 335 n. 12 → *De doctrina christiana* II. 40. 60), the unrecorded loci (p. 335 n. 7, n. 12, n. 8; p. 333 nn. 3–4), the J-17 class (p. 336 n. 6 `notam 1`), with the three unresolved `ibid.` rows as controls; before / after byte comparison.
408. **`VOL8_WORKS` row added:** `tribus-quaestionibus`, pp. 331–336, `complete: true`; Classis II stays incomplete (no per-Classis flag; Opusc. XIII–XV and the Appendix follow).
409. **Plates `raw/vision/vol8/p-331.png` … `p-336.png` deleted** (six files; p-337 kept for Opusc. XIII); regenerable with `extract-pages.py`.
410. **Opusc. XII CLOSED** once 399–409 applied. Next work: Opusc. XIII *Determinationes quaestionum circa Regulam Fratrum Minorum* (p. 337 onward), needing its own mini-pilot and its own "which model, and go?"; ruling 388 approved nothing past Opusc. XII.
411. **Burn note, recorded as ESTIMATED, not measured:** build ≈ 0.18M, gate ≈ 0.17M, apply ≈ 0.1M, total ≈ 0.45M against ruling 388's approved ≈ 0.68M (range 0.53–0.87M); under budget. Size Opusc. XIII on the build and gate figures, not on the gate-notes' earlier 0.4–0.6M guess.

## Vol VIII rulings 414–425 — Opusc. XIII *Determinationes quaestionum* mini-pilot (Wilson, 2026-12-05: "keep going yes on all decisions")

Scouting sheet: `manual-review/determinationes-quaestionum-pilot-scouting.md` § Decisions. Each decision **as its ⭐ recommendation** (ruling = 413 + decision number; the full text of each is in the sheet). Items 412 (Opusc. XII push) and 413 (deploy) remain NOT approved.

414. **Burn approved:** build Opusc. XIII (8 chunks + work-close gate + applying its rulings, ≈ 1.7M tokens, range 1.3–2.45M), **one Sonnet agent per chunk, sequential**; the go covers running the work-close gate straight after the last chunk (the stop comes at the gate's docket). Push and deploy NOT covered. Nothing past Opusc. XIII is approved.
415. Manifest: eight chunks of whole consecutive quaestiones, never across the part boundary, as tabled in the sheet (`bon-det-p1-q1-6` … `bon-det-p2-q17-22`).
416. Frontmatter: `division` = the pars (1, 2), a new `quaestiones: "a-b"` field (no `paragraphs:`), a heading per quaestio inside the chunk, as decision 3.
417. English title "Determinations of Questions concerning the Rule of the Friars Minor", book id 34, as decision 4.
418. Pars II chunks carry the new chunk-level attribution `"minus-certum"` (Prolegomena C. II § 3 c); Pars I none.
419. The editors' long notes (p. 337 n. 1, p. 356 n. 6, p. 357 n. 7) rendered in full; one `tr-headings` note, as decision 6.
420. Corrigendum p. 338 n. 12 (`3, 11` → `3, 1`) applied at build and recorded; the printed slips kept as printed and recorded, as decision 7.
421. The Opusc. XI and XII rows bind (rulings 374, 394, 403).
422. *otium contemplandi* → "leisure", a disclosed departure from ruling 42 at those sites only.
423. New register rows as tabled, provisional until the work-close gate.
424. One work-close gate at p. 374, no shakedown.
425. Reminder recorded: Opusc. XII's push (412) and deploy (413) are still unapproved.
426. **Burn extension (Wilson, 2026-12-06: "go"):** Pars I measured ≈ 1.01M for chunks 1–4 (0.21 / 0.26 / 0.25 / 0.29M, the per-page plate verification pass added after the Opusc. XII gate); projected total ≈ 2.5M, over ruling 414's 2.45M top. Approved to finish Pars II + gate + apply; stop and ask again if the projection passes ≈ 2.7M.
427. **Second burn extension (Wilson, 2026-12-06: "go"):** chunks 1–6 measured ≈ 1.67M (… 0.36M for `bon-det-p2-q1-3` incl. the `minus-certum` label code, 0.30M for `bon-det-p2-q4-9`); projected total ≈ 2.77M. Approved to finish chunks 7–8 + gate + apply.
428. **Third burn extension (Wilson, 2026-12-06: "go"):** all eight chunks built, measured ≈ 2.37M (chunk 7 0.34M, chunk 8 0.36M); projected total with gate + apply ≈ 2.87M. Approved: run the work-close gate (≈ 0.35M); the stop comes at its docket (items numbered from 429).

## Vol VIII rulings 429–438 — the *Determinationes quaestionum* work-close gate (Wilson, 2026-12-06: "approve all")

The docket of `manual-review/vol8-determinationes-quaestionum-workclose-gate.md` § Docket, items 429–437, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 438 (model for Opusc. XIV) is a question, still open. Items 439 (push) and 440 (deploy) are NOT approved, nor are Opusc. XII's 412 / 413.

429. **D1 + D2 fixed:** `<!-- page 350 -->` in the Latin of `bon-det-p1-q15-19` (in place of the blank line at the p. 349/350 break, mirroring the English); `build-content.mjs` gains a sort-only `quaestioFirst` tie-break (stripped from output), so the work's chunks run q1-6, q7-14, q15-19, q20-27. content.json: only book 34's order and that one chunk changed.
430. **Register ratified as built:** *Religio* by sense; *abditi loci* "secluded places"; *incurialis* "uncourtly"; *quaterni* "quires"; *pro posse* "as far as they can"; the Explicit "Here end the Determinations of Questions concerning the Rule." Binding on Opusc. XIV–XV.
431. **`CROSSREF_SLIPS` ratified:** the three entries of commit 6725726 stay `unresolvable`.
432. ***cod.* in Pars II** = ed. 3's lost Roman codex as reported by its editor (the editors' usage; Latin as printed). The "never a codex, which agrees with that" sentence in the Notes of `bon-det-p2-q4-9` and `bon-det-p2-q10-16` corrected.
433. ***eum* in Q. XXVII** stays "Him"; no edit.
434. **J-list:** J-42 gains `bon-det-p2-q10-16`; J-17 gains p. 374 nn. 1–2 → p. 356 n. 6 as test cases (recorded beside J-43 in `vol8-apologia-pauperum-gate.md` item 376). Nothing built.
435. **`VOL8_WORKS` row** `determinationes-quaestionum`, pp. 337–374, `complete: true`, Classis II (Classis II stays incomplete).
436. **Plates pp. 337–374 to be deleted** (p-375 kept). Approved; the deletion was blocked by the session's permission guard, so it is left for Wilson to run by hand: `rm ~/bonaventure-sentences/raw/vision/vol8/p-3{37..74}.png`.
437. **Opusc. XIII CLOSED** 2026-12-06. Ledger three-step re-run: citations, authorities, index JSON unchanged in git (37 slips annotated, 0 stale). Suite green: apparatus vol8 76 chunks / 3,846 entries, census 76 / 76, validate-chunk, build-progress, build-content 2,536, tsc.


## Vol VIII rulings 438–440 answered (Wilson, 2026-12-06: "Let's hold deploy until 14 and same with image deletions. Sonnet go to build")

438. **Opusc. XIV (*Quare Fratres Minores praedicent*, pp. 375–385): Sonnet, go.** One Sonnet agent for the mini-pilot scouting, then one Sonnet agent per chunk, in order. The scouting sheet's decisions still come to Wilson before the first chunk is built (a new work needs its mini-pilot ruled).
436 (amended). **Plate deletion held:** pp. 337–374 stay on disk until Opusc. XIV closes, then they go with XIV's plates in one cleanup.
440. **Deploy held until Opusc. XIV closes:** Opusc. XII, XIII and XIV then deploy together, with their own OK. 439 (push) not answered → still NOT approved; nor are 412 / 413.

## Vol VIII rulings 441–451 — Opusc. XIV *Quare Fratres Minores praedicent* mini-pilot (Wilson, 2026-12-06: "Yes to all")

Scouting sheet: `manual-review/quare-fratres-pilot-scouting.md` § Decisions for Wilson. Each decision **as its ⭐ recommendation** (ruling = 440 + decision number; full text in the sheet).

441. **Burn approved:** build Opusc. XIV (2 chunks + work-close gate + applying its rulings, ≈ 0.90M, range 0.70–1.16M), one Sonnet agent per chunk, sequential; the go covers running the work-close gate straight after the last chunk (the stop comes at the gate's docket). Stop and ask if the projection passes ≈ 1.3M. Push and deploy NOT covered.
442. Manifest: `bon-quare` (body, pp. 375–381, ¶¶ 1–20, to `Explicit.`) + `bon-quare-add` (Additamentum, pp. 381–385, proem + ¶¶ 1–13).
443. Title "Why the Friars Minor Preach and Hear Confessions", slug `quare-fratres-minores`, book 35, countLabel as decision 3.
444. Body carries no attribution label.
445. Additamentum carries `spurium` (ruling 14's twin), not `interpolatio`.
446. p. 381 n. 9 rendered in full; Notes lines quote Prolegomena C. II § 4.
447. Explicits: "Here it ends." / "Here ends the Additamentum."
448. The unnumbered proem sits inside `bon-quare-add`; checker totals carry `"381a": 1` as decision 8.
449. New register rows ratified as tabled (provisional until the gate).
450. Edition names and cod. A shelfmark discrepancies: kept as printed, flagged, not hunted.
451. Reminder: deploy held until XIV closes (440); push (412 / 439) unanswered; plate cleanup (436 + pp. 376–385) after the close.
452. **Burn extension (Wilson, 2026-12-06: "Continue"):** `bon-quare` + its owed second pass measured ≈ 0.45–0.9M (harness vs agent estimates); projected total ≈ 1.2–1.6M, over ruling 441's 1.3M stop. Approved to finish `bon-quare-add` + work-close gate + apply, up to ≈ 1.7M; the stop comes at the gate's docket.


## Vol VIII rulings 453–467 — the *Quare Fratres* work-close gate (Wilson, 2026-12-06: "approve all")

The docket of `manual-review/vol8-quare-fratres-workclose-gate.md` § Docket, items 453–462 and 464, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 463 is approved, its deletion carried out separately. Items 465, 466 and 467 are NOT approved.

453. **D1 fixed:** four `CROSSREF_SLIPS` entries (`bon-quare`: p. 377 n. 7 `pag. 58`; p. 380 n. 1 `pag. 2`, `pag. 214`, `pag. 29`) retire the false Sbaralea edges to Sentences chunks. Ledger three-step re-run: printed slips 37 → 41 annotated, 0 stale; only `index/citations.tsv` (the four rows) and the QA report moved; authorities and index JSON unchanged.
454. **D2 fixed:** `paragraphs: "1-13"` added to `vol8/bon-quare-add.md`.
455. **Cod. A shelfmark settled as printed, 550** (elenchus p. LXXI and Tabulae p. CXX; the text layer's 530 is OCR), flagged as unchecked outside the volume; Notes of both chunks.
456. **Edition names:** the Tabulae reading (ed. 1 = Venice 1504, ed. 2 = Rome 1773; Strassburg 1495 only in § 4, never collated) stated in the Notes of both chunks, still flagged, not settled (ruling 450).
457. **Notes housekeeping applied** in both chunks (stale PENDING / "not built here" / "Remaining for the gate" / "NOT touched" lines; S3 reordered before S4 in `bon-quare`). No Latin or English text changed.
458. **Register ratified as built** (rulings 443–449 on top of 430); binding on Opusc. XV.
459. **Printed slips kept as printed, ratified** (`Iacubus`, `sacc. XIII.`, `praececeptum`, `praeindicat`, the worn 5, `Num. 3.`, `allegatus`); no Corrigenda row.
460. **`VOL8_WORKS` row** `quare-fratres-minores`, pp. 375–385, `complete: true`, Classis II (Classis II stays incomplete).
461. **`addresses.mjs` (`b3df5eb6`) ratified:** `/quare-fratres-minores/text` and `/add` permanent at the first deploy.
462. **J-44 recorded** (outside-work page cites), beside J-43 in `vol8-apologia-pauperum-gate.md`; J-27's inbound list gains p. 376 n. 3. Nothing built.
463. **Plate deletion pp. 337–385 (keep p-386): approved**; carried out separately by the coordinator, not by this apply. **DONE 2026-12-06**: 49 plates p-337…p-385 deleted (also discharges 436); p-386 kept.
464. **Opusc. XIV CLOSED** 2026-12-06.
465. Next work / model for Opusc. XV: **NOT approved, unanswered** (model not yet named).
466. Push: **NOT approved, unanswered.** 467. Deploy (Opusc. XII + XIII + XIV jointly, ruling 440): **NOT approved, unanswered.**


## Rulings 465–467 answered (Wilson, 2026-12-07: "Sonnet for the next one, push, and then deploy")

465. **Opusc. XV (*Epistola de sandaliis Apostolorum*, pp. 386–390): Sonnet, go** — mini-pilot scouting first; its decisions come to Wilson before the build.
466. **Pushed** `60191f39..d1332dc0` to `origin/master` (also discharges 412 / 439).
467. **DEPLOYED** 2026-12-07 `dpl_CnYY5h5PWkiQAzx3YqnDcDzCc6sG` (prebuilt; Opusc. XII + XIII + XIV live; also discharges 413 / 440). Verified by served content: `/quare-fratres-minores/text` ("Here it ends."), `/quare-fratres-minores/add` (JSON-LD "judged spurious"), `/determinationes-quaestionum/p2-q17-22` ("less certain (minus certum)"), `/tome/8` lists the *Epistola de tribus quaestionibus*, `/progress` 85 % (6,018 of 7,078 pp.; build log 2538/2539 carry printed_pages).

## Vol VIII rulings 468–476 — Opusc. XV *Epistola de sandaliis Apostolorum* mini-pilot (Wilson, 2026-12-07: "Yes on all")

Scouting sheet: `manual-review/sandaliis-pilot-scouting.md` § Decisions. Each decision **as its ⭐ recommendation** (ruling = 467 + decision number; full text in the sheet).

468. **Burn approved:** build `bon-sand` (≈ 0.48M, range 0.36–0.65M), one Sonnet agent per step, sequential; the go covers the chunk, its full second pass, and running the work-close gate straight after (the stop comes at the gate's docket). Stop and ask if the projection passes ≈ 0.75M. Push and deploy NOT covered.
469. Manifest: one chunk `bon-sand`, pp. 386–390, ¶¶ 1–16, slug `sandaliis-apostolorum`, book 36.
470. Title "Letter on the Sandals of the Apostles"; the *sive de eo quod Christus … incesserunt discalceati* line rendered in the display stack; genre "Letter".
471. Salutation stays numbered ¶ 1; the *Quoniam* paragraph unnumbered beneath it, as printed.
472. No attribution label; the editors' hedge (Prolegomena C. II § 5) quoted in Notes.
473. Sigla `A`, `ed. 1`, `ed. 2` as printed; Notes line on the numbering's difference from Opusc. XIV.
474. Footwear register: one English word per Latin term (shoe, sandal, sole, rustic boots, boot), never mixed.
475. New register rows ratified provisionally (until the gate); Opusc. XII and XIV rows binding.
476. Explicit "Here ends the Letter on the Sandals of the Apostles."; *Vale in Domino* "Farewell in the Lord."


## Vol VIII rulings 477–488 — the *De sandaliis* work-close gate (Wilson, 2026-12-07: "approve all")

The docket of `manual-review/vol8-sandaliis-workclose-gate.md` § Docket, items 477–483 and 485, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 484 is approved, its deletion carried out separately. Items 486, 487 and 488 are NOT approved.

477. **D1 fixed:** two `CROSSREF_SLIPS` entries (`bon-sand`: p. 387 n. 1 `pag. 497`, the Bollandists' *Acta Sanctorum* tom. XI; p. 387 n. 4 `ibid.`, the Gloss of n. 3) retire the false edges to `tom11:p497`. Ledger three-step re-run: printed slips 41 → 43 annotated, 0 stale.
478. **D2 fixed, the Opusc. XII/XIII rule:** the worn-type non-words are transcribed AS PRINTED in `vol8/bon-sand.md` (`anctoritatibus`, `gloriosnm`, `intellectnm` ×2, `inxta`, `nnctio`, `doccre`, `habcbimus`, `Sanctornm`) and recorded in the Notes "(so printed)", the withdrawn "worn *u*, not slips" paragraph replaced. The bounded ≤2× re-read of pp. 386–390 found no further decisive non-word; six pixel-marginal sites (`cuius`, `inbente`, `sicnt`, `nndis`, `snique`, `nt`) are read sound and listed in the Notes as undecidable. English and ledger unchanged.
479. **D3 + D4 applied (Notes only):** S3 `expo- / sitio.` dropped (plain hyphenation); footwear counts gain the display stack (sandal 18, unshod 3) and a barefoot column (10); *socci* and *sculponeae* in the register; p. 389 third marginal narrowed to `[…]entam.`; Bollandist `pag. 497` and the `ibid.` in the cross-references paragraph; stale gate / registry lines closed.
480. **`index/authorities.tsv` +35 `bon-sand` rows committed** with `citations.tsv` and the QA report (ruling 282 effect).
481. **J-45 recorded** (authority misfiles `origen` p387-6, `plato` p389-3), beside J-44 in `vol8-apologia-pauperum-gate.md`. Nothing built.
482. **Register ratified as built**, with *socci* "slippers" and *sculponeae* kept; binding on Opusc. XVI (c. 2 n. 16 ff.).
483. **`VOL8_WORKS` row** `sandaliis-apostolorum`, pp. 386–390, `complete: true`, Classis II (Classis II stays incomplete).
484. **Plate deletion pp. 386–390 (keep p-391): approved**; carried out separately by the coordinator, not by this apply. **DONE 2026-12-07**: p-386…p-390 deleted; p-391 kept.
485. **Opusc. XV CLOSED** 2026-12-07.
486. Opusc. XVI (*Expositio super Regulam FF. Minorum*, pp. 391–437) model / go: **NOT approved, unanswered.**
487. Push: **NOT approved, unanswered.** 488. Deploy: **NOT approved, unanswered.**

488 (answered, Wilson 2026-12-07: "I would like to save deploys for the end of the volume"). **No further Vol VIII deploys until the volume closes** (Opusc. XVI–XXIV + Appendix I–VII); Opusc. XV and everything after it deploy together at the Vol VIII close, with its own OK. 486 (Opusc. XVI scouting) and 487 (push) still unanswered.
486 (answered, Wilson 2026-12-07: "sonnet go"). **Opusc. XVI *Expositio super Regulam* (pp. 391–437) mini-pilot scouting on Sonnet: go.** Scouting only; its decisions and build burn come to Wilson before any chunk. 487 (push) still unanswered.
487 (answered, Wilson 2026-12-07: "push"). **Pushed** `d1332dc0..6ed1c8fb` to `origin/master`. No deploy (488).

## Vol VIII rulings 489–500 — Opusc. XVI *Expositio super Regulam* mini-pilot (Wilson, 2026-12-07: "yes on all")

Scouting sheet: `manual-review/expositio-regulae-pilot-scouting.md` § Decisions. Each decision **as its ⭐ recommendation** (ruling = 488 + decision number; full text in the sheet).

489. **Burn approved:** build Opusc. XVI (10 chunks + work-close gate + apply, ≈ 4.0M, range 3.3–5.0M), one Sonnet agent per chunk, sequential, each with the full second pass; the go covers running the gate straight after the last chunk (stop at its docket). **Checkpoint: stop and ask if chunks 1–2 together pass ≈ 0.75M, or if the projection passes ≈ 5.0M.** Push and deploy not covered (deploys held to the Vol VIII close, 488).
490. Ten chunks as tabled (`bon-exreg-c1` … `bon-exreg-c11-12`).
491. Frontmatter / ids as decision 3 (`work: expositio-regulae`, prefix `bon-exreg-`).
492. Title "Exposition on the Rule of the Friars Minor", book 37, initial H, divisionLabel "Chapters".
493. Rule block per chapter as a blockquote under `### Chapter N.`, commentary below (decision 5).
494. One translation, one home: the Rule is translated ONCE (the blocks); every lemma / *Sequitur* quotation reuses the block's English word for word. This work is the Rule's home on Wroot sites.
495. Marginalia in Notes only.
496. Corrigenda p. 758 (pp. 413, 416, 432 n. 7) applied and recorded; worn-type non-words kept as printed (ruling 478).
497. No attribution label.
498. Sigla A–G as printed.
499. New register rows ratified provisionally until the gate.
500. One work-close gate at p. 437 incl. the lemma = block word-for-word check; no shakedown.

## Vol VIII rulings 501–516 — the *Expositio super Regulam* work-close gate (Wilson, 2026-12-07: "approve all")

The docket of `manual-review/vol8-expositio-regulae-workclose-gate.md` § Docket, items 501–512 and 514, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 513 is approved, its deletion carried out separately by the coordinator. Items 515 and 516 are NOT approved.

501. **D1 applied, the 478 rule uniform across the work:** pp. 406–437 (c3 … c11-12) re-read at <= 2x by four bounded Sonnet passes (pp. 406–413, 414–421, 422–429, 430–437); decisive worn-type non-words restored AS PRINTED in the Latin body, the Rule blocks and the La apparatus: **110 forms** (c3 21, c4-n1-11 14, c4-n12-22 2, c5-6 7, c7-9 38 including ten in the Cap. IX Rule block, c10 22 including twelve in the Cap. X Rule block, c11-12 6; c1, c2a, c2b already conformed). Each chunk's Notes: the stricter "arch AND independent OCR" sentence superseded, a "Restored as printed" list with the sound reading, and the pixel-marginal / moderate-confidence sites (agent readings marked moderate or medium, margins, small-face apparatus u/n/a) listed as read sound. The printer's regular worn capital H (`Il-` for *H-*) is read *H* (as c4's own Notes held). English unchanged; the lemma script (substring check of the italic English lemmas against the Rule-block English) gives the same result after the changes as before them.
502. **Six `CROSSREF_SLIPS` added** (c2-n1-12 p. 401 nn. 1, 3 ×3; c11-12 p. 435 n. 9; c4-n12-22 p. 417 n. 3 `ibid`); ledger three-step re-run: printed slips 58 → 64 annotated, 0 stale.
503. **`index/authorities.tsv` +175 `bon-exreg` rows committed** with `citations.tsv` and the QA report (ruling 282 effect; the gate counted +176 before 501 changed some Latin).
504. **D4 applied:** c1 n. 3 English lemma *this is* → *is this, namely …*; a "ruling 494 exceptions" paragraph in c1, c2-n1-12, c3, c5-6, c7-9, c10 (now five exceptions, incl. n. 3), c11-12.
505. **D5 applied:** *Religio* → "this religious order" / "the Order" / "the religious life" at the c7-9, c10 and c11-12 sites (c7-9 register row corrected); *Provincial Ministers* → *provincial Ministers* (c1, c2-n1-12); *Minister General* → *general Minister* (c1, c4-n12-22, c11-12); bulls and the Cap. II capitals unchanged.
506. **D6 applied:** `divisions` map completed (Chapter I … IV, Chapters V–VI, VII–IX, Chapter X, Chapters XI–XII Conclusion Confirmation); c10 `paragraphs: "1-11"`. A full `site/out` build is checked before the Vol VIII close.
507. **p. 432 n. 7 corrigendum, option (a):** `n. 11` → `n. 10` in the La and En of the note; `tr-corrigenda-p432` rewritten to the ruling 420 shape; the body keeps *Gregorius*.
508. **Ratified:** *portare* conflict with Opusc. XV left (no retrofit).
509. **J-46 recorded** in `vol8-apologia-pauperum-gate.md`; the printed `[?]` of p. 419 n. 11 ratified as printed, `check-live-flags` reports it (2 lines), no allowlist.
510. **Register rows of 499 ratified** as built (Chapter of Pentecost etc.), binding on Opusc. XVII–XXIV.
511. **Scouting corrections recorded** (the gate's Pass 10 table); no edit.
512. **`VOL8_WORKS` row** `expositio-regulae`, pp. 391–437, `complete: true`, Classis II (Classis II stays incomplete).
513. **Plate deletion pp. 391–437 (keep p-438): approved**; carried out separately by the coordinator after 501, not by this apply. **DONE 2026-12-07**: p-391…p-437 deleted; p-438 kept.
514. **Opusc. XVI CLOSED** 2026-12-07.
515. Opusc. XVII (*Sermo super Regulam*, pp. 438–448) model / go: **NOT approved, unanswered.**
516. Push (`git push origin master`): **NOT approved, unanswered.** Deploys stay held to the Vol VIII close (488).
515 (answered, Wilson 2026-12-07: "Go"). **Opusc. XVII *Sermo super Regulam* (pp. 438–448) mini-pilot scouting on Sonnet: go.** Scouting only; its decisions and build burn come to Wilson before any chunk. 516 (push) not explicitly answered → still NOT approved.

## Vol VIII rulings 517–527 — Opusc. XVII *Sermo super Regulam* mini-pilot (Wilson, 2026-12-07: "Yes on all two chunks")

Scouting sheet: `manual-review/sermo-regulae-pilot-scouting.md` § Decisions. Each decision as its ⭐ recommendation **except 518, ruled TWO chunks** (ruling = 516 + decision number).

517. **Burn approved:** build Opusc. XVII (2 chunks + work-close gate + apply, ≈ 1.15M, range 0.9–1.6M), one Sonnet agent per chunk, sequential, each with the full manual second pass; the go covers running the gate straight after the last chunk (stop at its docket). Stop and ask if the projection passes ≈ 1.6M. Push and deploy not covered (488).
518. **TWO chunks** (coordinator's recommendation over the sheet's one): split at the numbered-paragraph boundary nearest the work's midpoint (≈ ¶ 20/21, fixed on the plate by the first chunk's builder); ids `bon-sermo-n1-N` and `bon-sermo-nN+1-41`, titles "nn. a–b" (the expositio-regulae `-nA-B` id-suffix pattern).
519. Title, initial `I`, Explicit wording as decision 3.
520. No attribution label.
521. Rule quotations reuse the Opusc. XVI Rule-block English word for word (ruling 494), by scripted concordance from `vol8/bon-exreg-*.md`; checked at the gate.
522. Corrigendum p. 446 n. 4 `V. 11` → `V. 22` applied (ruling 420 / 507 shape).
523. p. 438 n. 1 "c. I. § 17" printed slip recorded (Latin as printed).
524. Cross-references as printed; resolver to the J-list.
525. Standing rulings carry (430, 478/496/501 worn type as printed, 505 register).
526. New register rows provisional until the gate.
527. One work-close gate; then plates pp. 438–448 deleted, p-449 kept.

## Vol VIII rulings 528–541 — the *Sermo super Regulam* work-close gate (Wilson, 2026-12-07: "approve all")

The docket of `manual-review/vol8-sermo-regulae-workclose-gate.md` § Docket, items 528–537 and 539, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 538 is approved, its deletion carried out separately by the coordinator. Items 540 and 541 are NOT approved.

528. **D1 applied, the 501 rule uniform across the work:** pp. 438–448 re-read at <= 2x (1.5–3.2x crops; an independent Latin OCR at four scales and a glyph-shape check proposed the sites, each confirmed by eye on a 2–3x crop). Decisive worn-type non-words restored AS PRINTED: **chunk 1 11 forms** in the Latin body (`quatnor`, `mittnntur`, `ocnlo`, `euim`, `mnltiplicem`, `debemns`, `opprimebantnr`, `ntilitatem`, `praeseus`, `poudere`, `nltimo`; `Attendaot`, `intelligentiac`, `nt cognoscant`, `convncet` already conformed), **chunk 2 15 forms** in the body (`quatnor`, `regnlatur`, `Teneautur`, `Domiui`, `beue`, `devotiouis`, `secnndae`, `snbdito`, `euim`, `Respectn`, `alicnius`, `virtntibus`, `snnt`, `Fratribns`, `ininngi`; the seven earlier ones stand) and **5 marginal readings** (p. 446 L: `doplex` ×2, `quatnor`, `tangnntur`, `Primnm`). Chunk 2's 3–5x sentence replaced by the 501 test; marginalia on one rule in both chunks; chunk 1's Notes gain the worn-H sentence; pixel-marginal sites and real words (`dens`, `indicet`, `Qnam`, `secundum`/`secundo`, `commendationibus`, `explicando`, p. 446 n. 1 `ntpote`) kept sound and listed. p. 448 n. 6 `cfr`: stop not visible at 0.7x, kept as built. English unchanged. The ledger reads the sound form of two anchor words (`nltimo`, `secnndae`) through `WORN_ANCHOR_FORMS` in `tools/build-citations.py`, so no citation edge is lost.
529. **D2 applied:** c1 ¶ 11 English *their own provincial Ministers* → *their own Ministers*; the Notes line records that the sermon's Latin has no *provincialibus*.
530. **D3 applied:** c2 ¶ 34 English → « I admonish and exhort my Friars in the Lord Jesus Christ », listed as a lifted-with-ellipsis exception; `tools/rule-concordance.py` carries it as `LISTED_EXCEPTIONS` (counted VARIANT, not FAIL).
531. **D4 applied:** chunk 1's Notes list completed (¶ 2 *auctoritate apostolica confirmamus*, ¶ 8, ¶ 16, ¶ 17 *Sed vadant*; the "about seven" corrected to ten); chunk 2's ¶ 34 line per 530. Concordance after the apply: chunk 1 **72 fragments, 33 PASS, 0 FAIL, 8 VARIANT, 31 NON-RULE**; chunk 2 **81, 57 PASS, 0 FAIL, 6 VARIANT, 17 NON-RULE, 1 SHORT**.
532. **D5 applied:** `divisions` for `sermo-super-regulam` = `1: "Nn. 1–22", 2: "Nn. 23–41"`; the built tree no longer shows "Opusculum 2". A full `site/out` build is checked before the Vol VIII close.
533. **`index/authorities.tsv` +41 `bon-sermo` rows committed** (ledger three-step re-run after 528; `citations.tsv` and the QA report unchanged).
534. **Ratified:** the p. 446 n. 4 corrigendum (`v. 11` → `v. 22`, `tr-corrigenda-p446`) and the p. 438 n. 1 slip (recorded, not emended).
535. **The unresolved QA `ibid` row kept** (a standing unresolvable class; no `CROSSREF_SLIPS` entry).
536. **`VOL8_WORKS` row** `sermo-super-regulam`, pp. 438–448, `complete: true`, Classis II (stays incomplete).
537. **Register rows of 526 ratified** as built, binding on Opusc. XVIII–XXIV.
538. **Plate deletion pp. 438–448 (keep p-449): approved**; carried out separately by the coordinator after 528, not by this apply. **DONE 2026-12-07**: p-438…p-448 deleted; p-449 kept.
539. **Opusc. XVII CLOSED** 2026-12-07.
540. Opusc. XVIII (*Constitutiones generales Narbonenses*, pp. 449–467) model / go: **NOT approved, unanswered.**
541. Push (`git push origin master`): **NOT approved, unanswered** (supersedes 516). Deploys stay held to the Vol VIII close (488).
540 + 541 (answered, Wilson 2026-12-08: "Push and keep going"). **541: pushed** to `origin/master` (no deploy, 488). **540: Opusc. XVIII *Constitutiones generales Narbonenses* (pp. 449–467) mini-pilot scouting on Sonnet: go**; its decisions and build burn come to Wilson before any chunk.

## Vol VIII rulings 542–553 — Opusc. XVIII *Constitutiones generales Narbonenses* mini-pilot (Wilson, 2026-12-08: "Yes on all")

Scouting sheet: `manual-review/constitutiones-narbonenses-pilot-scouting.md` § Decisions. Each decision **as its ⭐ recommendation** (ruling = 541 + decision number; full text in the sheet).

542. **Burn approved:** build Opusc. XVIII (6 chunks + work-close gate + apply, ≈ 1.8M, range 1.4–2.3M), one Sonnet agent per chunk, sequential, each with the full manual second pass; the go covers running the gate straight after the last chunk (stop at its docket). **Checkpoint: stop and ask if chunks 1–2 together pass ≈ 0.8M, or the projection passes ≈ 2.3M.** Push and deploy not covered (488).
543. Six chunks: `bon-narb-c1-3` (449–453) · `c4-6` (453–457) · `c7-9` (457–461) · `c10-12` (461–464) · `def` (464–467) · `add` (467).
544. Frontmatter / registry as decision 3 (`work: constitutiones-narbonenses`, prefix `bon-narb-`, genre "Legislation").
545. Citation unit `Rubr. N`; paragraphs unnumbered as printed.
546. `### Rubric N. <English title>` with the printed Latin title beneath; marginalia in Notes only.
547. Square-bracketed spans kept in brackets in Latin and English, listed in Notes.
548. Body unlabelled; `author_note` (Bonaventure as compiler and promulgator under the Chapter).
549. *Definitiones* and *Rubricae Breviarii* unlabelled; editors' words in Notes.
550. Additamentum: NEW chunk-level attribution `alius-capituli`, status line quoting the editors (p. 467 n. 2).
551. New register rows as tabled (the Discreets; the legislative-verb ladder one English word per verb; offices; penalty formulae).
552. The seven Trier question-and-answer notes rendered in full.
553. One work-close gate; then plates pp. 449–467 deleted, p-468 kept.
554. **Burn extension (Wilson, 2026-12-08: "Go"):** six chunks built, measured ≈ 1.84M (scouting 0.30; c1-3 0.17; c4-6 0.17; c7-9 0.36; c10-12 0.27; def 0.36; add 0.21); projection with gate + apply ≈ 2.3–2.4M, at ruling 542's top. Approved to run the work-close gate and apply its docket, up to ≈ 2.5M; the stop comes at the gate's docket.

## Vol VIII rulings 555–571 — the *Constitutiones Narbonenses* work-close gate (Wilson, 2026-12-08: "approve all")

The docket of `manual-review/vol8-constitutiones-narbonenses-workclose-gate.md` § Docket, items 555–567 and 569, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 568 is approved, carried out separately by the coordinator. Items 570 and 571 are NOT approved.

555. **D1 applied, the 501 rule uniform:** pp. 457–464 re-read at <= 2x (OCR one-letter-swap screen, each candidate confirmed on a 2x crop). c10-12 restores nine decisive non-words as printed (*Regnla*, *omnibns*, *examinentnr* p. 461; *absqne*, *dicimns*, *seorsnm*, *reputatnr* p. 462; *teneantnr*, *aliqnis* p. 463); c7-9 and def's part of p. 464 restore nothing further; the "2-3x" and "3-8x" sentences replaced by the 501 test; English unchanged. The 449–456 / 465–467 screen was not run (candidates only; the gate's own sample there found none decisive).
556. **D2 applied:** c7-9 ¶ 9 *prohibemus* "we prohibit strictly".
557. **D3 applied:** c4-6 ¶ 2 *nolumus*: "we will that guests going within their own province ... not be understood".
558. **D4 applied:** *altaria quaestuaria* "altars of gain" (c1-3 text and Notes gloss), *cippi* "alms-boxes" (add text and Notes).
559. **D5 applied:** add "Guardians"; c4-6 "Vicar"; "province(s)" lowercase at the eight sites in add (2) and def (6).
560. **D6 applied:** Lyons 1274 given to Ehrle, not the editors, in status line, JSON-LD description, Cite (`attribution-status.tsx`), `chunkAuthorNote` (`reading-layer.mjs`) and the two code comments.
561. **D7 / D7b applied:** c4-6 n. 5 "Discreets, consenting" (stray "approaching" removed); the two literal `[^` tokens in c1-3 / c4-6 Notes reworded; `polish-style-scan` CLEAN.
562. **D8 applied:** 11 `CROSSREF_SLIPS` rows in `tools/build-citations.py` (c1-3 nine, add two); slips 65 -> 76 annotated, 0 stale; backlinks 12,136 -> 12,125; c1-3 and add Notes sentences corrected.
563. **`author_note` wired (option a):** `WORK_AUTHOR_NOTES` in `reading-layer.mjs`; every `bon-narb-*` export record carries the work note with `author` kept; README clause in `build-export.mjs`.
564. **Recorded as built:** the 1511-only tail boundary and p. 465 n. 11 *reputanda sunt csse*; Errata appended to the scouting sheet.
565. **`VOL8_WORKS` row** `constitutiones-narbonenses`, pp. 449–467, `complete: true`, Classis II (stays incomplete); build-progress warning gone (Tome VIII 462 / 676).
566. **Recorded:** Rule quotations 13 fragments, 0 FAIL; no `LISTED_EXCEPTIONS` entry.
567. **Register table ratified** (as amended by 556–559, with *mandat* "charges", *iubet* "bids"); binding on Opusc. XIX–XXIV.
568. **Plate deletion pp. 449–467 (keep p-468): approved**; carried out separately by the coordinator after 555, not by this apply. **DONE 2026-12-08**: p-449…p-467 deleted; p-468 kept.
569. **Opusc. XVIII CLOSED** 2026-12-08.
570. Opusc. XIX (*Epistolae officiales*) model / go: **NOT approved, unanswered.**
571. Push (`git push origin master`): **NOT approved, unanswered.** Deploys stay held to the Vol VIII close (488).
570 (answered, Wilson 2026-12-08: "Go on scout"). **Opusc. XIX *Epistolae officiales* (pp. 468–474) mini-pilot scouting on Sonnet: go.** Scouting only; decisions and build burn come to Wilson before any chunk. 571 (push) still unanswered.

## Vol VIII rulings 572–580 — Opusc. XIX *Epistolae officiales* mini-pilot (Wilson, 2026-12-08: "Yes on all")

Scouting sheet: `manual-review/epistolae-officiales-pilot-scouting.md` § Decisions. Each decision **as its ⭐ recommendation** (ruling = 571 + decision number; full text in the sheet).

572. **Burn approved:** build Opusc. XIX (1 chunk + work-close gate + apply, ≈ 0.85M, range 0.65–1.15M), Sonnet, with the full manual second pass; the go covers running the gate straight after the chunk (stop at its docket). Stop and ask if the projection passes ≈ 1.15M. Push and deploy not covered (488).
573. One chunk `bon-epoff` (pp. 468–474, Letters I–VII).
574. id `bon-epoff`, slug / book 40 / title as decision 3.
575. Each letter a heading inside the chunk; no `paragraphs:` field (I–II ¶¶ 1–5 printed, III–VII unnumbered).
576. No attribution label.
577. Narbonne register (551/567) binds, plus the new rows tabled.
578. Roman calendar dates kept as printed; modern equivalent in Notes.
579. Source slips transcribed as printed (e.g. p. 473 n. 2 "Opusc. XVII" for XVIII), recorded in Notes.
580. Letter VII's Rule fragment reuses `bon-exreg-c5-6` English (494/521).

## Vol VIII rulings 581–596 — the *Epistolae officiales* work-close gate (Wilson, 2026-12-08: "approve all")

The docket of `manual-review/vol8-epistolae-officiales-workclose-gate.md` § Docket, items 581–592 and 594, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 593 is approved, carried out separately by the coordinator. Items 595 and 596 are NOT approved.

581. **D1 applied:** the Prolegomena "568-471" struck as a source slip (plate prints 468-471; the text layer misread it); Notes slips paragraph (b) struck; Errata appended to the scouting sheet.
582. **D2 applied:** *obedientiam salutarem* "salutary obedience" in Letters IV and V and the Notes register paragraph, matching `bon-narb-def`.
583. **D3 applied:** *pridie Idus Iunii* 1299 = 12 June 1299 added to the Notes Dates paragraph.
584. **D4 applied:** `index/works.tsv` row `bon-epoff` committed (three-step re-run: build-citations, build-authorities, build-index-json).
585. **D5 applied:** the literal `[^` token removed from the Notes Headings paragraph; polish-style CLEAN.
586. **Recorded / ratified:** `snmtuosa` and `perpetnam` kept as printed "(so printed)".
587. **Register ratified** (as amended by 582): *Occurrit* "There occurs", *mando … iniungo* "I charge … and enjoin", *mandamus* "we charge", *concedo* "I grant", Poor Ladies / Sisters, *Religio* by sense, *sumtuosa et curiosa* "sumptuous and curious"; binding on Opusc. XX–XXIV.
588. **Dates ratified** (with 583).
589. **Source slips ratified** as (a), (c)–(g); (b) struck.
590. **Rule fragment ratified:** a variant, NONRULE, 0 FAIL; no `LISTED_EXCEPTIONS` entry.
591. **Recorded:** 11 `CROSSREF_SLIPS` rows live, 0 stale; the `p472-1` `pag. 369` page-multi left as is.
592. **`VOL8_WORKS` row** `epistolae-officiales`, pp. 468–474, `complete: true`, Classis II.
593. **Plate deletion pp. 468–474 (keep p-475, p-476): approved**; carried out separately by the coordinator, not by this apply. **DONE 2026-12-08**: p-468…p-474 deleted; p-475/p-476 kept.
594. **Opusc. XIX CLOSED** 2026-12-08.
595. Opusc. XX (*Regula novitiorum*) model / go: **NOT approved, unanswered.**
596. Push (`git push origin master`): **NOT approved, unanswered.** Deploys stay held to the Vol VIII close (488).
595 (answered, Wilson 2026-12-08: "Scouting on sonnet go"). **Opusc. XX *Regula novitiorum* (pp. 475–490) mini-pilot scouting on Sonnet: go.** Scouting only; decisions and build burn come to Wilson before any chunk. 596 (push) still unanswered.

## Vol VIII rulings 597–605 — Opusc. XX *Regula novitiorum* mini-pilot (Wilson, 2026-12-08: "Yes on all")

Scouting sheet: `manual-review/regula-novitiorum-pilot-scouting.md` § Decisions. Each decision **as its ⭐ recommendation** (ruling = 596 + decision number; full text in the sheet).

597. **Burn approved:** build Opusc. XX (4 chunks + work-close gate + apply, ≈ 1.9M, range 1.45–2.4M), Sonnet, one agent per chunk, sequential, full manual second pass; the go covers running the gate straight after the last chunk (stop at its docket). Checkpoint: stop and ask if chunks 1–2 exceed ≈ 0.9M or the projection passes ≈ 2.4M. Push and deploy not covered (488).
598. Four chunks: `bon-regnov-c1-2` (475–479), `-c3-6` (479–483), `-c7-12` (483–487), `-c13-16` (487–490).
599. Prefix `bon-regnov-`, slug `regula-novitiorum`, book 41, English title "Rule for Novices".
600. Praefatiuncula "Preface"; Cap. III's closing unnumbered ¶ left unnumbered; printed Explicit kept.
601. No attribution label; the Vatican *additamentum* (p. 490 n. 6, *ab aliena manu*) rendered within the apparatus; one Notes line.
602. One-home Notes line: not David of Augsburg's *De institutione novitiorum*; never title this "Institution" (*Speculum disciplinae* = Appendix I).
603. Register: the sheet's seven new rows and chapter titles ratified; Narbonne register (551/567/577/582) binds.
604. Rule fragments via `tools/rule-concordance.py` (494/521); Corrigenda rows (p. 483 nn. 4, 9; p. 484 comma) applied per 420.
605. Worn numerals (p. 483 n. 6 `⁰`, p. 489 n. 8 `⁶`), marginalia into Notes, ledger lines as the sheet.
606. **Opusc. XX burn checkpoint (Wilson, 2026-12-08: "go").** Measured: `bon-regnov-c1-2` ≈ 0.53M (one builder stopped mid-chunk; a second finished from its draft, then was sent back for the p. 479 second pass and the 4× digit zoom); `bon-regnov-c3-6` first builder ≈ 0.23M, stopped after pp. 479–480 (draft in `manual-review/draft-bon-regnov-c3-6/`). Cause: dense, heavily worn leaves (u/n throughout) + the mandatory 4× digit zoom exceed one Sonnet session at ~4–5 pp. **Cap raised to ≈ 3.2M for Opusc. XX** (incl. gate + apply). **Manifest unchanged** (four chunks); each builder session now takes ≤ ~2½ pp, handing off via a draft directory + `STATE.md`; only the session that completes a chunk registers and commits it.

## Vol VIII rulings 607–617 — the *Regula novitiorum* work-close gate (Wilson, 2026-12-08: "approve all")

The docket of `manual-review/vol8-regula-novitiorum-workclose-gate.md` § Docket, items 607–613 and 615, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 614 is approved, carried out separately by the coordinator. Items 616 and 617 are NOT approved.

607. **D1 applied (the 501 test uniform across the four chunks):** the builders' undecidable / "read sound" lists re-read once at <= 2x on the plate with the one-letter-swap screen; **10 forms restored as printed**, "(so printed)" in Notes with the sound reading, English unchanged: c1-2 3 (`nnmero`, `consnmmationem`, `hnmiliter`), c3-6 2 (`Matutinnm`, `priinus`), c7-12 2 (`fneris`, `hnmilis`), c13-16 3 (`Snperius`, `snbdidit`, `rebns`). Sites not restored read sound at 2x.
608. **D2 applied:** c1-2 page markers 477 (La + En) and 478 (La); c13-16 p. 487 marker in the plain form.
609. **D3 applied:** c1-2 Notes "FORTY APPARATUS ENTRIES"; forms count made true (20 + 3 restored).
610. **Recorded:** c7-12 Cap. VIII ¶ 2 = NONRULE 0.54 (variant in substance); 52 fragments, 0 FAIL; no `LISTED_EXCEPTIONS` entry.
611. **Recorded:** register as built (`tools/check-regnov-register.py` exit 0); binding on Opusc. XXI–XXIV.
612. **Applied:** ledger three-step; `index/authorities.tsv` +74 `bon-regnov-*` rows committed.
613. **`VOL8_WORKS` row** `regula-novitiorum`, pp. 475–490, `complete: true`, Classis II.
614. **Plate deletion pp. 475–490 (keep p-491): approved**; carried out separately by the coordinator after this apply. **DONE 2026-12-08**: p-475…p-490 deleted; p-491 kept.
615. **Opusc. XX CLOSED** 2026-12-08.
616. Opusc. XXI (*Epistola continens viginti quinque memorialia*, pp. 491–498) model / go: **NOT approved, unanswered.**
617. Push (`git push origin master`): **NOT approved, unanswered.** Deploys stay held to the Vol VIII close (488).
616 (answered, Wilson 2026-12-08: "Sonnet go"). **Opusc. XXI *Epistola continens viginti quinque memorialia* (pp. 491–498) mini-pilot scouting on Sonnet: go.** Scouting only; decisions and build burn come to Wilson before any chunk.
617 (answered, Wilson 2026-12-08: "push yes"). **Pushed** `f6421872..75021b45`; 0 unpushed. Deploys stay held to the Vol VIII close (488).

## Vol VIII rulings 618–627 — Opusc. XXI *Epistola continens viginti quinque memorialia* mini-pilot (Wilson, 2026-12-09: "Approve all")

Scouting sheet: `manual-review/epistola-memorialia-pilot-scouting.md` § Decisions. Each decision **as its ⭐ recommendation** (ruling = 617 + decision number; full text in the sheet). Scouting measured ≈ 0.27M (Sonnet).

618. **Burn approved:** build Opusc. XXI (2 chunks, 3 builder sessions + work-close gate + apply, ≈ 1.1M, range 0.8–1.5M), Sonnet, one agent per step, sequential, full manual second pass; the go covers running the gate straight after the last chunk (stop at its docket). Checkpoint: stop and ask if chunk 1 exceeds ≈ 0.45M or the projection passes ≈ 1.5M. Push and deploy not covered (488).
619. Two chunks: `bon-memor-prol` (491–493, Prologus + Memorialia generalia, one session) · `bon-memor-spec` (493–498, Memorialia specialia 1–25 + Conclusio + closing + Explicit; two sessions at the p. 495 seam, A = memorials 1–20, B = 21–25 and the rest); p. 493 shared, split by anchor.
620. Prefix `bon-memor-`, slug `viginti-quinque-memorialia`, book 42, English title "Epistle Containing Twenty-Five Memorials", initial E, genre "Letter", unit memorial(s), countLabel "a prologue and 25 memorials".
621. Structure as the sheet: "Prologue" (unnumbered salutation, ¶¶ 1–7), printed `EXPLICIT PROLOGUS.` kept, "General Memorials" one unnumbered ¶, "Special Memorials" 1–25 with rubrics as headings and ordinal openers kept, "Conclusion", closing ¶ unnumbered and unheaded, printed Explicit kept.
622. No attribution label; one Notes line quoting the editors' decisive sentence; Codd. C F addition (p. 498 n. 5) rendered as an apparatus variant.
623. One home: nothing duplicates; no link; one Notes line on the title.
624. Register: new rows (*memorialia* "memorials", *colligationes* "bonds", *despectus sui* "self-contempt", *sacratissimam paupertatem* "most sacred poverty", *custodia* "guarding", *singulares amicitiae* "particular friendships", *accidia* "accidie", *vacare* per 318(a)) and the 25 rubrics ratified; 603/611 register binds.
625. No Rule fragment, no Corrigenda row; four cross-references resolved or exempted by the builder.
626. Marginalia (≈ 30) per ruling 125; 501 test at ≤ 2× (as unified by 607); the 5-read-as-3 trap settled on the plate; ledger `p.491 n.4`, `p.493 n.7`, `p.494 n.5`, `p.497 n.5` (gutter); region gutter profiles pp. 493, 497, 498.
627. Plates pp. 491–498 stay through the gate, deleted at its close; p-499 kept.

## Vol VIII rulings 628–638 — the *Epistola viginti quinque memorialium* work-close gate (Wilson, 2026-12-09: "approve all")

The docket of `manual-review/vol8-viginti-quinque-memorialia-workclose-gate.md` § Docket, items 628–636, each **as its ⭐ recommendation**; per-item applied-status table at the foot of that file. Item 635 (plates) is carried out by the coordinator after 628 is applied. Items 637 and 638 are NOT approved. Measured burn to the gate: scouting ≈ 0.27M, prol ≈ 0.23M, spec A ≈ 0.18M, spec B ≈ 0.10M (likely undercounted), gate ≈ 0.36M; ≈ 1.14M.

628. D1: restore `coninnctae` (p. 497) and `Ponnntur` (p. 493) as printed, "(so printed)"; record the borderline band (7 sites, 4 doubtful over-kept, 1 margin) as recorded only.
629. D2: English `<!-- page 497 -->` marker added.
630. D3: footer readings p. 492 n. 12 `introibo`, p. 493 n. 7 `seq.` (En "f."), p. 497 n. 3 `August.`.
631. D4: register row *servitus* "servitude"; *quies* "rest" / *quietus* "quiet" ratified as built.
632. Recorded as built: marginalia, p. 496 n. 7 gloss, 622/623 lines, `tr-vacare`, cross-references, rubrics.
633. Recorded: ledger three-step changed no tracked file.
634. `VOL8_WORKS` row `viginti-quinque-memorialia`, pp. 491–498, `complete: true`, Classis II.
635. Plate deletion pp. 491–498 (keep p-499): approved; coordinator, after 628. **DONE 2026-12-09**: p-491…p-498 deleted; p-499 kept.
636. Opusc. XXI CLOSED 2026-12-09.
637. Opusc. XXII (*Epistola de imitatione Christi*, pp. 499–503) model / go: **NOT approved, unanswered.**
638. Push (`git push origin master`): **NOT approved, unanswered.** Deploys stay held to the Vol VIII close (488).
637 (answered, Wilson 2026-12-10: "Continue", taken as go on the recommended model). **Opusc. XXII *Epistola de imitatione Christi* (pp. 499–503) mini-pilot scouting on Sonnet: go.** Scouting only; decisions and build burn come to Wilson before any chunk.
638 (answered, Wilson 2026-12-10: "push"). **Pushed** `75021b45..bf60d278` (includes the Opusc. XXII scouting commit); 0 unpushed. Deploys stay held to the Vol VIII close (488).

## Vol VIII rulings 628–636 — applied (2026-12-09)

628 applied (p. 497 `coninnctae`, p. 493 `Ponnntur`, each verified on the plate; borderline band recorded in the chunk-2 Notes as 607's residual); 629 applied (English `<!-- page 497 -->`); 630 applied (`introibo`, `seq.` with English "f.", `August.`, each verified on the plate); 631 applied (*servitus* "servitude" row in `tools/check-memor-register.py`; *quies* "rest" / *quietus* "quiet" ratified; binding on Opusc. XXII–XXIV); 632–633 recorded; 634 applied (`VOL8_WORKS` `viginti-quinque-memorialia`, 491–498, `complete: true`, Classis II); 635 approved, plate deletion (p-491…p-498, keep p-499) carried out by the coordinator, not this apply; **636 Opusc. XXI CLOSED 2026-12-09.** 637 and 638 remain unanswered.

## Vol VIII rulings 639–648 — Opusc. XXII decisions (Wilson, 2026-12-10: "yes. approve all.")

Scouting sheet `manual-review/imitatione-christi-pilot-scouting.md`, decisions 1–10, every ⭐ taken as recommended there.
639. Build Opusc. XXII on Sonnet, ≈ 0.6M (0.45–0.85M), one Sonnet agent per step, sequential; the go covers the work-close gate straight after the chunk (stop at its docket); checkpoint at 0.4M on the build or a projection over 0.85M.
640. ONE chunk `bon-imit`, two builder sessions (A = pp. 499–501 through ¶ 11; B = ¶ 12 to the Explicit) via `manual-review/draft-bon-imit/` + `STATE.md`; B registers and commits.
641. Identity as the sheet: `bon-imit`, slug `imitatione-christi`, book 43, "Epistle on the Imitation of Christ", genre Letter, countLabel "a letter in 16 paragraphs".
642. Structure as printed (sheet decision 4); `Conclusio.` a marginale in bracket form, not a heading.
643. Label `minus-certum` (ruling 418), status line and Notes lines as the sheet.
644. One home + cross-references as the sheet; three forward refs to Opusc. XXIII exempted until XXIII is built; p. 499 n. 2 `Serm. 41`/`51` read at 5x, transcribed as printed, logged.
645. New register rows ratified as the sheet.
646. No Rule fragment, no Corrigenda row: recorded.
647. Worn type, marginalia, ledger lines (`p.500 n.12:page`, `p.501 n.10:page`, `p.502 n.4:gutter`), gutter profiles, block/anchor splits as the sheet.
648. Plates pp. 499–503 stay through the gate, deleted at the gate's close; p-504 kept.
639 checkpoint (2026-12-10): build crossed 0.4M (scouting ≈0.23M; session A ≈0.33M; session B ≈0.30M; build ≈0.63M); projection ≈0.85–1.0M reported to Wilson; Wilson: "keep going" → work-close gate on Sonnet, go.

## Vol VIII rulings 649–658 — Opusc. XXII work-close gate (Wilson, 2026-12-11: "Approve all three": approve all ⭐, XXIII scouting, push)

Gate sheet `manual-review/vol8-imitatione-christi-workclose-gate.md`; every ⭐ as recommended there.
649. Restore `qniesce` and `loqnor` (p. 503) as printed; record the band; nothing else changes.
650. *confrater*: "fellow-brother" for a monk or recluse, "fellow-friar" for a Friar Minor; scoped register row.
651. `CROSSREF_SLIPS` row for the false `loc. cit.` edge at p. 503 n. 1 (→ `bon-pvs-c3-4`).
652. Recorded as built; the three Opusc. XXIII forward references re-checked when XXIII is built.
653. Commit `index/authorities.tsv` once with the apply, after 649 and 651.
654. `VOL8_WORKS` row `imitatione-christi`, 499–503, `complete: true`, Classis II.
655. Delete plates p-499…p-503 after 649 (coordinator); keep p-504. **DONE 2026-12-11**: 5 files, 9,673,907 bytes deleted; p-504 kept.
656. Opusc. XXII CLOSED after the apply.
657. Opusc. XXIII (pp. 504–564): **scouting only, on Sonnet, ≈ 0.4M: go.** The build (≈ 7M, range 6.3–8.8M) is NOT approved; it comes back to Wilson with the scouting sheet.
658. Pushed `bf60d278..68db0e11` (2026-12-11); 0 unpushed at that point. Deploys held to the Vol VIII close (488).

## Vol VIII rulings 649–656 — applied (2026-12-11)

649 applied (p. 503 `qniesce` and `loqnor` restored as printed, each verified on the plate at 6x; chunk Notes: 13 kept sites, the two moved out of "read sound", and the residual band of about twenty sites plus the two italics recorded as 607's residual); 650 applied (*confrater* scoped row in `tools/check-imit-register.py`, "fellow-brother" for a monk or recluse of the *Vitis Patrum*, "fellow-friar" for a Friar Minor, binding on Opusc. XXIII–XXIV; the `quiesce` row also matches the printed `qniesce`; the chunk Notes' open point is now the ruling); 651 applied (`CROSSREF_SLIPS` row `("bon-imit", "apparatus:p503-1", "loc. cit.")`, edge to `bon-pvs-c3-4` retired to `unresolvable`, record kept); 652 recorded; 653 applied (ledger three-step, `index/authorities.tsv` +8 `bon-imit` rows committed); 654 applied (`VOL8_WORKS` `imitatione-christi`, 499–503, `complete: true`, Classis II); 655 plate deletion (p-499…p-503, keep p-504) is the coordinator's, not this apply; **656 Opusc. XXII CLOSED 2026-12-11.** 657: Opusc. XXIII scouting only. 658: pushed through `68db0e11`; deploys held to the Vol VIII close (488).

## Vol VIII rulings 659–669 — Opusc. XXIII *Legenda maior* decisions (Wilson, 2026-12-11: "Go", answering "start the build on Sonnet under 659–669, stopping after chunks 1–2 (≈ 0.9M) to report the real burn")

Scouting sheet `manual-review/legenda-maior-pilot-scouting.md`, decisions 1–11; every ⭐ taken as recommended there.
659. Build Opusc. XXIII on Sonnet, sequential, one agent per step. **Hard checkpoint after chunks 1–2** (≈ 0.9M planned): the coordinator stops and reports the measured per-leaf burn to Wilson before chunk 3. The coordinator's own projection (XXII build ≈ 0.13M/leaf) is 9–9.5M all-in against the sheet's 6.2M; the checkpoint settles it.
660. Eleven chunks as the sheet's table; session cap raised provisionally to ≤ 4 pp (606's stop-at-the-draft the fallback), reviewed at the checkpoint.
661. Identity as the sheet: `bon-leg-`, `legenda-maior`, book 44, "The Major Life of Saint Francis", initial A, genre "Life", countLabel "a life in 15 chapters, with ten sections of miracles", `type: capitulum`.
662. Structure as the sheet (incl. `sections:` field, Prologus in `chapters:`, § rendered "Section").
663. Genuine, no label; Notes lines as the sheet.
664. One home and cross-references as the sheet; XXIV links to XXIII, never re-hosts.
665. Register rows ratified as the sheet; `tools/check-leg-register.py`.
666. No Rule block; Corrigenda 509, 525 n. 6, 526 n. 2 applied at the build.
667. Worn type, margins, ledger as the sheet (125/501/607/628).
668. One work-close gate in two sessions; narrowed digit re-zoom (reversed at the first mismatch).
669. Plates 504–564 stay through the gate; delete at the gate's close; keep p-565.
659 checkpoint (2026-12-11): chunks 1–2 measured — `bon-leg-prol-c1` ≈ 0.25M (3.65 pp, incl. first-chunk registry), `bon-leg-c2-3` ≈ 0.44M (A 0.25 + B 0.19, 5.35 pp); ≈ 0.68M for 9.0 pp = **0.076M/pp**, matching the sheet's 0.075M. Projection: 52 pp × 0.076 ≈ 3.95M + gate 0.9 + apply 0.3 → ≈ 5.8M all-in (inside 6.2M). The 4-pp cap (660) held: no worn-type failure. Reported to Wilson; Wilson: "Keep going" → chunks 3–11 go. Open for the gate: chunk 1 kept the Prologus ¶ 5 capitula list as separate paragraphs (as printed) against 662's "one paragraph".

## Vol VIII rulings 670–681 — Opusc. XXIII work-close gate (Wilson, 2026-12-11: "Yes on all three": approve all ⭐ with 670 exhaustive; XXIV scouting go; push)

Gate sheet `manual-review/vol8-legenda-maior-workclose-gate.md` (PART 1 `a3afce87`, PART 2 `774767d7`); every ⭐ as recommended there, except 670 widened.
670. D1 worn-type uniformity: restore AS PRINTED **every** clear worn non-word across the whole work under one criterion (501/607/628) — the ≈ 30 named in PART 1 (chunks 1–5) and the ≈ 150 found in chunks 6–11 — not a sample of the clearest; each verified on the plate; record the borderline band.
671. M1 p. 525 page marker moved above the ¶ 8 number; D3 p. 533 n. 9 `1` → Roman `I` (re-confirmed at 5× before the change). M2 (c12-13 English markers 543–545) already applied by the gate.
672. Recorded as built.
673. Prologus ¶ 5 capitula list kept as 16 paragraphs as printed (amends 662).
674. *Terra Laboris* → "Terra di Lavoro" in the English (Latin unchanged).
675. Commit `index/authorities.tsv` (+16 `bon-leg` rows) with the apply.
676. p. 515 n. 6 printed slip logged.
677. *pium obsequium* "devoted service": recorded.
678. `VOL8_WORKS` row `legenda-maior`, 504–564, `complete: true`, Classis II; Opusc. XXIII CLOSED after the apply.
679. Delete plates p-504…p-564 (61 files, 131,684,551 bytes) after 670–671 (coordinator); keep p-565. **DONE 2026-12-11** after the 670 wider-net completion (`fe30d9b6`, +36 sites; whole-work total 435); p-565 kept.
680. Opusc. XXIV *Legenda minor* (pp. 565–579): **scouting only, on Sonnet: go.** Build not approved.
681. Pushed (2026-12-11) through `774767d7`. Deploys held to the Vol VIII close (488).
Burn to the docket: scouting ≈ 0.27M, build ≈ 4.45M, gate ≈ 1.4M (session 1 ≈ 1.2M with self-spawned forks; session 2 ≈ 0.22M).

## Vol VIII rulings 670–678 — applied (2026-12-11)
Applied in two Sonnet sessions. **670:** 114 Latin sites restored as printed in chunks 1–5 (session 1, commit `171bae0e`) and 285 in chunks 5–11 (session 2: c8-9 tail 1, c10-11 43, c12-13 58, c14-15 19, m1-3 82, m4-8 48, m9-10 34), **399 in all**, each judged on the plate at 4–6× (tesseract candidates in three passes, 515 candidates, restore only where the glyph is unmistakably another letter and the word is then a non-word); about 39 borderline words and 4 marginal lines recorded, not restored; English unchanged; per-site lists in `manual-review/legenda-maior-apply-670-sites.md` (parts 1 and 2), Notes paragraphs in each chunk. **671:** M1 and D3 done (session 1). **672/673:** recorded as built (`bon-leg-prol-c1` Notes). **674:** *Terra Laboris* → "Terra di Lavoro" in the English at 4 body lines and the matching Notes (Latin unchanged), register row added to `tools/check-leg-register.py`. **675:** ledger three-step re-run, `index/authorities.tsv` +16 `bon-leg` rows committed. **676:** p. 515 n. 6 `Psalm. 77, 54` logged, English "(so printed)" (`bon-leg-c4-5`). **677:** *pium obsequium* "devoted service" recorded (`bon-leg-c6-7`). **678:** `VOL8_WORKS` row `legenda-maior` 504–564 complete, Opusc. XXIII CLOSED. **679** (plates) is the coordinator's, not applied. Suite clean: 116 chunks / 5,630 entries, census agrees, validate-chunk 0 failed, live flags only p. 419 n. 11, style scan clean, build-content 44 / 2,576 / 2,576, tsc clean, slips 107 / 0 stale, 12,186 backlinks.


## Vol VIII rulings 682–691 — Opusc. XXIV *Legenda minor* decisions (Wilson, 2026-12-11: "Approve all")

Scouting sheet `manual-review/legenda-minor-pilot-scouting.md` (`a548cfe6`), decisions 1–10; every ⭐ taken as recommended there.
682. Build Opusc. XXIV on Sonnet, ≈ 1.54M (1.1–2.2M), sequential, one agent per step, no subagents/forks; checkpoint after chunk 1 (stop if it passes 0.6M or the projection passes 2.2M); the go covers the gate straight after the last chunk (stop at its docket).
683. Four chunks `bon-legm-t1-2`, `t3-4`, `t5-6`, `t7`, one session each (≤ 4 pp cap, 660).
684. Identity as the sheet: `bon-legm-`, `legenda-minor`, book 45, "The Minor Life of Saint Francis".
685. Structure as the sheet; lessons "First Lesson." etc. per ruling 260; heading-anchored lessons.
686. Genuine, no label; Notes lines as the sheet.
687. One home: XXIV links to XXIII; reuse proposer `tools/legm-reuse-map.py`, ledger `manual-review/legm-reuse-ledger.tsv`, checker `tools/check-legm-reuse.py` (read-only); shared Latin gets XXIII's English.
688. Register ratified as the sheet.
689. Worn-type net (670's wider tesseract method + plate decision) run at BUILD time per chunk.
690. One-session gate, hard stop 0.40M, no forks.
691. Plates p-565…p-580 deleted at the gate's close; keep p-581.
682 checkpoint (2026-12-11): chunk 1 session 1 stopped at the p. 565 lesson boundary (`a77138a6`) after the reuse tools + p. 565 at full method, ≈ 0.33M measured; full method ≈ 0.09–0.11M/leaf. Revised projection ≈ 2.2–2.3M all-in (sheet 1.54M). Wilson: "A" — continue at the full standard, sessions split at lesson boundaries as the budget allows (≈ 0.35M each).
692. (Wilson, 2026-12-11, with "A") Fix XXIII's *speciosum* "spacious" → "beautiful" (or "comely" where the context is a person's form) at every XXIII site, and the reused XXIV site; record in Notes; register row added to both checkers.
693. (Wilson, 2026-12-12: "A") Second burn checkpoint: chunk 1's three sessions measured ≈ 0.95M (0.33 + 0.25 + 0.37) for 4.2 leaf-equivalents, ≈ 0.2M/leaf at the full method; revised projection ≈ 3.5–3.7M all-in. Wilson chose to **continue at the FULL standard** (both visual passes at ≥ 2×, worn-type net at build time). Sessions ≈ 0.35M each, split at lesson boundaries; a completing session per chunk for second pass/assembly/registry where needed. Next checkpoint: projection over 4.2M.
694. (Wilson, 2026-12-12: "Yes final check") Third burn checkpoint: chunk 2 sessions 1–2 measured ≈ 0.34M + 0.26M; ≈ 0.23M/leaf; spent ≈ 1.92M incl. scouting; projection ≈ 4.25M. **Continue at the full standard for the body (both visual passes ≥ 2×, worn net at build time), but footers are read ONCE at 4× by the builder; the second footer read moves to the work-close gate**, which reads every XXIV footer at 4×. Next checkpoint: projection over 4.6M.

695–705. (Wilson, 2026-12-12: "Approve all") Opusc. XXIV work-close gate docket (`manual-review/vol8-legenda-minor-workclose-gate.md`, gate commit `4b161514`): every ⭐ item adopted as recommended. 695 the gate's 4× footer read (158 notes, 0 discrepancies) is the second read required by 694 · 696 restore p. 571 n. 5 `derolionis` as printed · 697 restore p. 577 `Cumqne` as printed; `Erantque` p. 576 recorded borderline · 698 keep p. 573 `cum` as printed · 699 p. 572 L6 *ille*: Notes line on the antecedent · 700 record minor findings, no change · 701 borderline bands closed under 628, no further pass · 702 four English normalisations (Isaias, Ezechiel, "is/are regarded" phrasing, p. 579 n. 6 book names in full) · 703 *Fratres* left as is · 704 delete plates p-565…p-580 AFTER the apply (keep p-581) · 705 gate registry rows ratified. 706 (apply model + go) and 707 (push) carry no ⭐ and await their own word.

708–720. (Wilson, 2026-12-12: "Sonnet and go", in reply to the coordinator's question approving 708 and 710–719 as recommended with the FULL standard A for 709, and the App. IV pilot on Sonnet.) Appendix docket (`manual-review/vol8-appendix-pilot-scouting.md`, `4db27aae`): **708** all seven in scope, authorised ONE WORK AT A TIME (each its own "which model, and go?"), never a whole-Appendix authorisation · **709 standard A — the full XXIV standard (rulings 693/694: both visual passes ≥ 2×, worn net at build time, footers once at 4× by the builder, every footer read a second time at 4× at the work-close gate); the sampled standard B is NOT adopted** (Wilson's standing rule: price the full pass only; XXIII's second read found ≈ 150 slips) · 710 pilot App. IV, then V, VI, III, VII, II, I; registry book ids 46–52 in print order · 711 `dubium` for all seven, per-work verdict sentences · 712 verse literal line-by-line, rhyme not carried · 713 registry/slugs/titles as proposed · 714 VII.IV title from the page (*Meditatio*), Prolegomena name in Notes · 715 link, never re-host · 716 verdict sentences only · 717 indexes untranslated; three Corrigenda applied in App. I · 718 checkpoints after the pilot and at each work close; hard stop on a projection over the figure set per work · 719 keep the 24 sample plates until the pilot; deletion at the first gate needs Wilson's OK · **720 App. IV pilot: Sonnet, go.** 721 (push) not given; Wilson earlier: "wait and bundle".

722–726, 728. (Wilson, 2026-12-12: "Keep going", read as completing the App. IV pilot already authorised at 720.) App. IV gate docket (`manual-review/vol8-appendix-iv-workclose-gate.md`, `261843ab`): 722 restore the eight worn sites as printed · 723 worn-form net over pp. 655–657 in the apply · 724 finish the second footer read (p. 656 nn. 6–14, p. 657 nn. 1–9) in the apply · 725 the English edits (*deificum*; ¶ 9 "whom") · 726 gate registry rows ratified · 728 apply on Sonnet. **727 (calibration) HELD by the coordinator**: the gate's 0.145M/leaf used its own guessed usage; the harness measured builder 0.136M + gate 0.241M, and the apply is still to come — the calibration goes to Wilson at the 718 checkpoint with the apply measured. 729 (App. V go) and 730 (push) await Wilson.

731. (Coordinator, 2026-12-12, under Wilson's "Keep going" after the apply report) p. 657 n. 8 `Gen. II, 28` → `Gen. 11, 28` / `11:28` in `bon-ccs`: plate-verified at the 724 footer read, one character, the verse is Ur of the Chaldees. App. IV is CLOSED. Measured all-in (harness): builder 0.136M + gate 0.241M + apply 0.184M = **0.561M for 3 pp ≈ 0.19M/leaf** (Appendix scouting 0.247M is Appendix-wide). 727 stays held; the 718 checkpoint goes to Wilson.

732. (Wilson, 2026-12-12: "Keep going all the way through the appendix", in reply to the 718 checkpoint stating the remaining Appendix at ≈ 17.7M, range 14–18M.) **Whole-Appendix authorisation, superseding 708's one-work-at-a-time go** for V, VI, III, VII, II, I in that order (710), on Sonnet (720's model), at the full standard A (709). Each work runs build → work-close gate (second 4× footer read of every note, PASS 1, docket) → apply; the coordinator applies the gate's ⭐ items under this ruling and records them, and reports at each work close. **Hard stop (coordinator returns to Wilson): if the measured spend plus the projection for what remains exceeds 23M (1.3 × 17.7M), or a gate finds a real defect class the ⭐ items cannot settle.** Builders must do BOTH visual passes and a page-by-page worn-form net at build time (App. IV's builder skipped pass 2 and its net missed 32 of 40). Push still "wait and bundle"; deploys held (488). Plate deletions: per work after its apply, as with XXIV (704), under this ruling. 727 superseded by the measured 0.19M/leaf.

733–741. (Coordinator under 732, 2026-12-13.) App. V gate docket (`manual-review/vol8-appendix-v-workclose-gate.md`, `9d4a6f7b`) applied: 733 `uuo`, `laetitiau` and 734 `scde` restored as printed · 735 "the gate of wisdom" · 736 *vilificatio* → "making vile" (2 sites) · 737 first half (*omnem magnitudinem* → "every greatness") applied; **second half NOT applied** — the gate's "the graces which God has done him" for *quas ipse sibi fecit* reads *ipse* as God, but both *ipse* in the sentence are the man; the literal rendering stands · 738 owed lines closed in Notes · 739 slips-label tooling fix ratified · 740 registry rows ratified · 741 plates p-658…p-662 deleted after the apply. **App. V CLOSED.** Measured (harness): build 0.223 + 0.286 + 0.204 + gate 0.340 = 1.05M for 5 pp ≈ 0.21M/leaf (apply done by the coordinator).

743–751. (Coordinator under 732, 2026-12-13.) App. VI gate docket (`manual-review/vol8-appendix-vi-workclose-gate.md`, `2bf8e001`) applied in full: 743 footer read ratified · 744 `qna` restored · 745 `congaudebimus`, `praesertim` sound · 746 reversal confirmed · 747 spot-check closed · 748 *sciolus* "half-learned" · 749 owed lines closed · 750 registry rows ratified · 751 plates p-663…p-666 deleted. **App. VI CLOSED.** Measured (harness): build 0.294 + 0.311 + 0.295 + gate 0.233 = 1.13M for 4 pp ≈ 0.28M/leaf.

753. (Wilson, 2026-12-13: "yes. take option 2", in reply to the 732 stop at App. VI's close — spent ≈ 3.0M, whole-Appendix projection 22–26.5M.) **Scope narrowed: build App. VII, III and II (44 pp, ≈ 10–12M) at the full standard A on Sonnet, then STOP and return to Wilson before App. I** (*Speculum disciplinae*, 40 pp, ≈ 9–11M, which the editors say is certainly not Bonaventure's). Order VII → III → II (710). **Hard stop: if spent + projection for VII/III/II exceeds 15M Appendix-wide.** Gate ⭐ items applied by the coordinator under this ruling as under 732; plates deleted per work after its apply. Push still bundled; deploys held (488).

754. (Wilson, 2026-12-13: "i am fine with going over. i just want to finish vol8 and the quaracchi") **No token ceiling for the rest of Vol VIII.** Supersedes the 15M stop of 753 and its stop before App. I: build VII, III, II **and I**, at the full standard A on Sonnet, gate and apply each, then close Vol VIII. The coordinator still reports at each work close (measured cost, running total) but does not stop on a projection. Push still bundled; deploys held (488) — the Vol VIII close is where the deploy question comes back, as its own hard stop. Spent at this ruling: Appendix ≈ 3.2M (scouting 0.25, IV 0.56, V 1.05, VI 1.13, VII session 1 0.20).
755. (Coordinator, under the standing worn-type rulings 501/607/628/670 — no new decision.) App. VII's "au" class (`gandio`, `plande`, `gande`, `frande`, `lande`, `stnde`: *u* printed as *n*) is the ordinary n/u worn class: decided **per site on the plate** at ≥ 6× (this verse face separates n/u only at 6–8×); clear → restored AS PRINTED, doubtful → borderline, kept sound. Not ruled as a block.

756–768. (Coordinator under 732/754, 2026-12-13.) App. VII gate docket (`manual-review/vol8-appendix-vii-workclose-gate.md`, `b43ecab4`) applied in `9c6ff138`: footers 136/136 read a second time at 4× (plus the even-leaf right-edge re-read after the band-tool gap: 0 discrepancies; tool fixed) · 757 `mittit` restored (p. 673 n. 17) · 758 footer lemma `zubulus` as printed, body `zabulus` · 759–760 two quotations roman as printed · 761–766 Notes/registry · 767 plates p-667…p-678 and p-581/582 deleted by the coordinator; App. II/III/I sample plates kept. **App. VII CLOSED.** Measured (harness): build ≈ 2.16M + gate 0.104 + 0.261 + apply (pending figure) for 12 pp ≈ 0.21M/leaf.

769–776. (Coordinator under 732/754, 2026-12-13.) App. III gate docket (`manual-review/vol8-appendix-iii-workclose-gate.md`, `f385c3d2`/`853d2e4b`) applied by the coordinator: 769 p. 647 n. 2 `lucos` AS PRINTED (En. unchanged) · 770 chunk 2 Notes wording fixed (`II. Cor. 9, 27` is printed) · 771 footers 90/90 read a second time at 4×; every "by sense" worn-1 digit settled by glyph at 4–8× or by source/sequence, recorded in gate Part 1(b), no digit changed · 772–774 borderlines/spot-checks closed (gate's borderline sample was 9, not the 15 asked, and its body check was 3 strips, not 3 full columns: recorded, not repassed, since the three builders' independent passes found 0 discrepancies) · 775 registry ratified · 776 plates p-646…p-654 deleted; App. I/II samples kept. **App. III CLOSED.** Measured: build ≈ 1.10M + gate ≈ 0.12M (one session, resumed after a login time-out) for 9 pp ≈ 0.14M/leaf.

777–785. (Coordinator under 732/754, 2026-12-13.) App. II gate docket (`manual-review/vol8-appendix-ii-workclose-gate.md`, `9ae8c0ae`/`27acff18`) closed and applied in `d43d6176`: footers 238/238 read a second time at 4×, 0 discrepancies · 16 borderlines kept sound (the Prooemium's "c-as-e" sites are an epsilon-shaped c) · 23 restorations confirmed · body spot-check, one full column per chunk: 4 clean; **c1-a p. 626 L 8 worn forms missed; c1-b p. 629 R a word-order slip; c2 p. 634 L `cmptoribus`** — fixed · English: `accidia` in the Epilogus, Prooemium n. 1 wording, 4 Notes lines · registry ratified · plates p-623…p-645 deleted; App. I samples kept. **App. II CLOSED** subject to 786. Measured: build ≈ 4.8M + gate ≈ 0.80M for 23 pp ≈ 0.24M/leaf.
786. (Coordinator, 2026-12-13.) Located-cause repass (the gate's one-column check found errors the builders' two passes missed in c1-a and c1-b, the chunks built in the first Cap. I sessions): the 670 net at 6–8× over the remaining columns of pp. 625–627 (c1-a), and an independent full ≥ 2× read of pp. 628–630 (c1-b). Not extended to c2/c3/epilogus, whose columns checked clean or near-clean.
786 closed. (Coordinator, 2026-12-13.) Repass done (`67ccf4c5`, `f5616620`): c1-a +10 worn forms (pp. 625–626 R), p. 627 clean at 6×; c1-b pp. 628, 629 L, 630 read independently: +2 (`vcl`, `zclum`), no misreads or order slips. **App. II CLOSED.** Plates p-625…p-630 deleted. Repass ≈ 0.55M.

787. (Coordinator under 754/786, 2026-12-14.) **App. I located-cause sweep repass.** The full ≥ 4× line-tile sweep on pp. 599–600 (`c712ba81`) found 10 c/e and n/u forms the builder's OCR-guided sweep missed: the same failure App. II showed. So every App. I page whose STATE record does not show a full every-line tile sweep at ≥ 4× gets one now (expected: pp. 591 lower–598; the repass reads STATE and lists which pages it covers and why). Site decisions at 7–8× (670/755). Latin only; registry untouched. Builders from c18-21 on are held to the full tile sweep (no OCR-guided substitute).

788. (Wilson, 2026-12-14: "Yes on your rec".) **App. I gate re-sweep trimmed to Tier A.** The gate's tile-width audit (`manual-review/vol8-appendix-i-workclose-gate.md`) found that 32 App. I page-parts had not been swept at a verifiable true 4× (the viewer downsamples past 1568 px).
   - **Tier A** (18 page-parts recorded or inferred under 4×): re-swept at true 4× (≤ 390 px tiles).
   - **Tier B** (10, 4× claimed with the width unrecorded) and **Tier C** (4, 6× claimed): NOT re-swept. They stand on the builders' sweeps.
   - **Why:** cost. The full standard A runs about 0.19–0.27M per page against about 0.076M for the early Vol VIII works. Its finds are almost all printer's worn type restored as printed, and the re-sweep yield so far is 1 form in 2.5 pages (p. 619b gave 6). Trimming saves about 2M.
   - The rest of the gate is unchanged: the second 4× footer read, the owed items, the spot-checks and the English.
   - **Before Vol IX** the verification standard is to be decided afresh with Wilson: the text layer plus targeted plate checks, with one policy for worn type, rather than standard A by default.

- **Rulings 789-814 (work-close gate docket, App. I, 2026-12-14), CLOSED.** 789-794, 796-803, 806-813 APPLIED as the docket specifies (La. and En., rulings 732/754); honorable -> honourable approved (British spelling, corpus 143 to 48). **795** NOT applied: the gate's 8x re-read left n/u unresolved, so the bracket `ca[...]t` stays and "worn" is noted. **804** (`frnctum`) and **805** (`gestunm`, `hymnorum`, `frequentissime`) are DOUBTFUL and stay SOUND per 670/755; each recorded in its chunk's Notes as "borderline, kept sound (gate)". **814** (push) HELD: Wilson's "wait and bundle" stands.


## Vol VIII ruling 815: the worn-type forms were PDF damage (Wilson, 2026-12-22: correction approved)

815. (Wilson, 2026-12-22, approved.) **Vol VIII's "worn, so printed" forms are withdrawn. This supersedes the worn-type rulings: 478, 496, 501, 528, 555, 607, 628, 649, 670, 755, 786-788 and every "restored as printed" decision made under them.** The archive.org PDF stores its text as a mask that drops hairlines, so a sound `u` looks like `n`, `e` like `c`, `h` like `b`, `H` like `Il`. The archive's page JPEG keeps the strokes.
   - **Evidence:** about 3,000 sites read on the page images, listed one by one in `manual-review/vol8-worn-forms-verdicts.tsv`. Apart from `Cans.` (below), no n/u, c/e or b/h form recorded as worn proved to be on the page.
   - **Applied:** 2566 words of Latin corrected in 105 files, 36 of them our own misreadings. English that followed a wrong word is corrected. Notes and `transcription_status` no longer claim worn type.
   - **Kept:** 51 slips the page really prints (doubled or dropped syllables, wrong reference numbers, a few wrong letters). They stand as printed, are glossed where they were, and are listed in each chunk's Notes.
   - **Open:** `Cans.` (p. 485 n. 5; only *Caus.* makes sense) and `Matth. 25` (p. 348 n. 6; 23 or 25) could not be settled on the image.
   - **Marginalia** in Notes were read from the PDF and are unreliable; they were not read again.
   - **Not covered:** digits, manuscript sigla, Greek and punctuation were not checked systematically.
   - **From now on:** plates are read from the archive's page images, never the PDF. A letter is called worn or a slip only on the page image.
   - **Tools:** `tools/vol8-recheck-locate.py` finds a word on its page image; `tools/vol8-recheck-apply.py verify <commit>` compares the Latin with the TSV. `WORN_ANCHOR_FORMS` is gone from `tools/build-citations.py`.
