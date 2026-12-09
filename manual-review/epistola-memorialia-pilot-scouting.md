# Opusc. XXI *Epistola continens viginti quinque memorialia*: mini-pilot scouting (2026-12-08)

Ruling 616 (Wilson, 2026-12-08: "Sonnet go"). Scouting only: no chunk built, no registry, ledger, `index/*.tsv` or site code touched; nothing pushed or deployed; no plate deleted.
Facts are labelled **PLATE** (read on the 300 dpi leaf, whole leaves at 0.6x, plus the p. 758 Corrigenda page at about 1x; the builder re-reads at 1x and
the digits at 4x), **TEXT LAYER** (`raw/doctorisseraphic08bona_djvu.txt`, band **L92777 to L93891**, **6,223 words**, apparatus included, against the setup sheet's 6.2K;
prediction only) or **PRED**. Format follows `regula-novitiorum-pilot-scouting.md`. Decisions are numbered 1-10, so **ruling = 617 + decision number (618-627)**.
Anything with no precedent is marked **NO PRECEDENT**.

## Identity and offsets (PLATE)

- **Work = pp. 491-498, eight leaves, a fresh-leaf start and a fresh-leaf successor.** p. 491 is a display leaf: `OPUSCULUM XXI.` (about 0.11 of the leaf) /
  **`EPISTOLA CONTINENS`** / **`VIGINTI QUINQUE MEMORIALIA ¹`** (anchor on the title, n. 1) / ornamental rule / white to about 0.31 / `PROLOGUS.` at about 0.34.
  No running head on p. 491 (display leaf).
- **+132 holds on all seven folio-bearing leaves, pp. 492-498** (the printed folio read in each running head: 492, 493, 494, 495, 496, 497, 498; the extraction tool's
  `+132` returned the matching leaf each time; PDF 624-630). p. 491 (PDF 623) and p. 499 (PDF 631) are display leaves with no folio. XX's sheet verified through p. 490.
- **Sheet signature:** p. 497 foot `S. Bonav. - Tom. VIII.` / `63` (layout, not a note).
- **Running heads** read `OPUSCULUM XXI. EPISTOLA DE XXV MEMORIALIBUS.` on all seven (pp. 492-498): a shorter form than the title, **never** carries a memorial number, so it
  does not name incoming units (XX's shared-leaf trap does not arise here).
- **END (PLATE):** p. 498. The last body words are `... per infinita saecula saeculorum. Amen ⁵` (right column, about 0.24), then the centred small-caps
  **`EXPLICIT EPISTOLA VIGINTI QUINQUE MEMORIALIUM.`** (about 0.27), a rule, footnotes 1-5 to about 0.43, then a white lower leaf with a **tailpiece ornament at about 0.65**
  (an ornamental rule under a work's end is not a work-close signal by itself, `bon-qsc-q3` (f); here it stands under a printed Explicit, which is).
  **p. 499 is Opusc. XXII's display leaf** (`OPUSCULUM XXII.` / `EPISTOLA DE IMITATIONE CHRISTI ¹`, first paragraph `1. Frater, beatus Augustinus ...`):
  no overlap. Index generalis (p. 755, TEXT LAYER L142746): `OPUSC. XXI. EPISTOLA CONTINENS XXV MEMORIALIA.` / `Prologus 491` / `Memorialia generalia 493` / `Memorialia specialia ib.` /
  `OPUSCULUM XXII. Epistola de imitatione Christi`. **Work = pp. 491-498.**
- **Plates extracted this session** (300 dpi, 2130x3317, `raw/vision/vol8/`, gitignored, **left in place**): **pp. 492-499** (p-491 pre-existed; **p-499 is Opusc. XXII's display leaf,
  kept for its pilot**, the p-491 precedent). Downscaled 0.6x reading copies are in the session scratch directory only.

## Structure (PLATE; Index confirmed on the leaves)

The setup table's "Prologus + 25 numbered *memorialia*" is right, but the work has **five more parts** that the Index does not list:

| Part | Where (leaf, fraction of leaf height) | Printed form | Notes |
|---|---|---|---|
| Title block | 491 (0.07-0.23) | display; anchor ¹ on `MEMORIALIA` | n. 1 |
| `PROLOGUS.` | 491 (0.34) to 493 (0.24) | centred heading; unnumbered **salutation** (*In Christo suo dilecto Fratri N. Frater Bonaventura ...*, anchor ² on *exuto*), then **¶¶ 1-7 numbered `1.` ... `7.`**, ¶ 7 runs 492 (0.48) into 493 | 26 (491 nn. 1-10; 492 nn. 1-14; 493 nn. 1-2) |
| `EXPLICIT PROLOGUS.` | 493 (0.265) | small caps, centred, **printed mid-work** | 0 |
| `MEMORIALIA GENERALIA.` | 493 (0.29) | centred heading; **one unnumbered paragraph** (*Sunt ergo haec virtutes quaedam probatae ...*, the **eight** general memorials, run together in italics: *sancta verecundia, tarditas loquendi, promptitudo obediendi, frequentatio orationis, fugere otium et dissolutiones, pure et frequenter confiteri, libenter servire, infructuosum consortium devitare*) | 2 (493 nn. 3-4) |
| `MEMORIALIA SPECIALIA.` | 493 (0.61) | centred heading; **25 memorials**, each an italic centred rubric `N. De ...` / `Quod ...` / `Ut ...` then ONE paragraph opening on the ordinal word (*Primum, Secundum, ... Tertiumdecimum, Quartumdecimum, ... Decimum septimum, Decimum octavum, Decimum nonum, Vigesimum ... Vigesimum quintum et ultimum*) | 50 (see table) |
| `CONCLUSIO.` | 497 (0.45) | small caps, centred; one paragraph, ends *Amen.* | 2 (497 nn. 9-10) |
| closing paragraph | **498 (0.09-0.24)**, begins *Haec autem, carissime, non ideo tibi scripsi ...*, ends *Amen* ⁵ | **unnumbered, no heading** | 5 (498 nn. 1-5) |
| `EXPLICIT ...` | 498 (0.27) | small caps | 0 |

Per leaf the PLATE count is
**491: 10 · 492: 14 · 493: 13 · 494: 10 · 495: 11 · 496: 12 · 497: 10 · 498: 5 = 85 notes.** By anchor: Prologus 26 (491 nn. 1-10, 492 nn. 1-14, 493 nn. 1-2), Memorialia
generalia 2 (493 nn. 3-4), Memorialia specialia **50** (493 nn. 5-13 = 9; 494 = 10; 495 = 11; 496 = 12; 497 nn. 1-8 = 8), Conclusio 2 (497 nn. 9-10), closing paragraph 5 (498 nn. 1-5).
**26 + 2 + 50 + 2 + 5 = 85.** (The table's Notes column gives the Prologus 26, generalia 2, specialia 50, Conclusio 2 and closing 5 as the five anchor groups; the chunk plan's "57" is specialia + Conclusio + closing.)

### The 25 memorials (rubrics as printed; start position by leaf; notes by anchor)

| N | Rubric (printed Latin) | Starts | Notes anchored |
|---|---|---|---|
| 1 | *De concupiscentiis mortificandis* ⁵ (anchor on the rubric) | 493 L (0.64) | 493 nn. 5-6 |
| 2 | *De vitiis exstirpandis* | 493 R (0.13) | 493 n. 7 |
| 3 | *De colligationibus resecandis* | 493 R (0.28) | 493 n. 8 |
| 4 | *De tribulationibus cum patientia tolerandis* | 493 R (0.36) | 493 nn. 9-10 |
| 5 | *Ut de nulla re conqueraris.* (rubric prints a stray point-and-dot after the stop; read at 1x) | 493 R (0.51) | 493 n. 11 |
| 6 | *De paupertate et despectu sui ipsius* | 493 R (0.58) | 493 nn. 12-13 |
| 7 | *De honoribus fugiendis* | 494 L (0.18) | 494 nn. 1-2 |
| 8 | *De humilitate vera* | 494 L (0.31) | 494 n. 3 |
| 9 | *De pace animae, et quomodo habeatur* | 494 L (0.49) | 494 n. 4 |
| 10 | *De custodia sensuum* | 494 L (0.63) | 494 n. 5 |
| 11 | *De solitudine et vigiliis* | 494 R (0.14) | none |
| 12 | *De divino officio* | 494 R (0.25) | 494 nn. 6-7 |
| 13 | *Quod super omnia habeas in devotione Virginem gloriosam* (two lines) | 494 R (0.38) | 494 nn. 8-9 |
| 14 | *Quod fugienda sint consortia mulierum* (¶ carries an internal `- Unum, ubicumque fueris ...` dash-led continuation) | 494 R (0.62) | 494 n. 10 |
| 15 | *De fuga accidiae et tristitiae* | 495 L (0.15) | 495 n. 1-2 |
| 16 | *Quod de omnibus habeas bonum exemplum* | 495 L (0.30) | 495 nn. 3-4 |
| 17 | *De custodia cordis* | 495 L (0.53) | 495 n. 5 |
| 18 | *De caritate ad proximos* | 495 L (0.64) | 495 n. 6 |
| 19 | *De orationibus cum operibus sanctis* | 495 R (0.17) | 495 nn. 7-8 |
| 20 | *De obedientia sancta* (¶ carries a dash-led continuation `- Affabilitates, amicitias ...`) | 495 R (0.33) | 495 nn. 9-10 |
| 21 | *Quod consolationes et tribulationes occulte teneas* (two lines) | 495 R (0.62) | 495 n. 11; 496 n. 1 |
| 22 | *Quod Deum semper et ubique habeas in memoria* (two lines) | 496 L (0.24) | 496 nn. 2-7 |
| 23 | *De sollicita custodia sui ipsius* | 496 R (0.30) | 496 nn. 8-11 |
| 24 | *De pura confessione peccatorum* | 496 R (0.55) | 496 n. 12; 497 nn. 1-5 |
| 25 | *Quales esse debeamus in nostra reputatione, quamvis perfecti* (two lines) | 497 R (0.07) | 497 nn. 6-8 |

Citation unit (PRED): the editors cite no memorial number anywhere visible; the Index cites only pages. **No numbered-paragraph citation unit exists outside the Prologus ¶¶ 1-7**
and the memorial numbers 1-25 (both printed). Fractions are read off the 0.6x plate, +-0.02; the builder re-measures.

- **The memorial rubrics are the editions' not the codices':** p. 493 n. 5 (on rubric 1): *Hanc atque seqq. rubricas, omissas quandoque a fere omnibus codd., servavimus cum edd.*
  They are printed text in the Quaracchi page and are translated (as XX's chapter titles); one Notes line records the editors' sentence.
- **Variant inscriptions** (p. 491 n. 2, TEXT LAYER, Prolegomena § II): *Prologus in Epistolam sequentem* (A), *Incipit Epistola domini Bonaventurae perutilis ac devota*
  (B C D E ed. 1), *Epistola venerabilis Patris Fratris Bonaventurae* (F); the Vatican/editions add *de Balneoregio* after *Bonaventuram* (n. 2). One Notes line.
- **Recipient:** *Fratri N.* The editors substitute `N.` because the name is uncertain (Vat. *E.*, Bonelli *Petro*; Prolegomena p. LXXX, TEXT LAYER L10553 ff.). Notes line, "Brother N.".

## Apparatus (PLATE, counted note by note on every leaf)

| Leaf | 491 | 492 | 493 | 494 | 495 | 496 | 497 | 498 | **Total** |
|---|---|---|---|---|---|---|---|---|---|
| Notes | 10 | 14 | 13 | 10 | 11 | 12 | 10 | 5 | **85** |

`KNOWN_TOTALS_VOL8` rows (PRED, for the builder): 491: 10, 492: 14, 493: 13, 494: 10, 495: 11, 496: 12, 497: 10, 498: 5. Density **13.7 notes per 1K words**, against XX's 9.9: this is a **short,
heavily annotated text** (every note is a variant against **A B C D E F G**, `ed. 1`, `Vat.` and `edd.`, plus source-finding, mainly Scripture, Jerome, Bernard, Gregory,
the *Lamentatio in passionem Christi*, Gennadius). **No long editorial note** (the longest, p. 495 n. 1 on Jerome *Comment. in Mich.*, and p. 497 n. 3 on Gennadius with a
*Bonav., IV. Sent.* cross-reference, run to about 10-12 lines). The sigla are a **different, simpler set from XX's**: A B C D E F G (no `H I L`), so the XX
`I`/`1` caution is milder (`ed. 1` only; `I.` appears as a roman numeral in book numbers).

- **Gutter runovers (4, left block into right block; PLATE):** **p. 491 n. 4** (*Epist. II. Cor. 12, 11 ... vos me* / right block opens *coegistis (cfr. I. Cor. 3, 18)*),
  **p. 493 n. 7** (anchor *expurgato ⁷* in memorial 2, right column; entry prints in the left block's tail and completes at the head of the right block, *novitate vitae ambulemus*),
  **p. 494 n. 5** (anchor *custodiam ponas ⁵*, left column; left block ends *perfecte restringens,* and the right block opens *edd. diligentissime restringas ...*),
  **p. 497 n. 5** (anchor *praemia iustis ⁵*; left block ends *quam sit mors certa*, right opens *et hora eius incerta ...*).
- **Page-crossing footer runovers: none** (each leaf's right block ends on a complete note, read at 0.6x; the builder confirms each foot).
- **Ledger lines (PRED, 4; the id follows the chunk that owns the note by its anchor, see Chunk plan):**
  `bon-memor-prol	p.491 n.4:gutter` · `bon-memor-s1-20	p.493 n.7:gutter` · `bon-memor-s1-20	p.494 n.5:gutter` · `bon-memor-s21-25	p.497 n.5:gutter`.
- **Block and anchor come apart (state both in `## Notes`; read anchors only):** p. 493 n. 7 (anchor right, prints left tail); p. 491 n. 4 (anchor *stultum fieri in parte ista ⁴*, left column,
  completes right); p. 492 (nn. 1-7 print left and nn. 8-14 right, with the anchors of nn. 7 *nostrum ⁷* and 14 *inquit ¹⁴* on the right column: n. 7's anchor is the second note
  of the right body column; check by anchor).
- **Seams:** **p. 493** (nn. 1-4 Prologus/generalia; nn. 5-13 specialia) and **p. 495** (nn. 1-10 memorials 15-20; **n. 11 anchors in memorial 21's first line, *misericordia ¹¹***).
- **Worn footer digits / OCR traps (do not adopt a digit from the TEXT LAYER):** the raw prints the Prologus **¶ 5 and memorial 5's rubric as `3.`**
  (`3.  0  Deus, unde nobis^ tantae ...`, `3.   Ut  de  nulla  re  conqueraris`), where the plate prints **`5.`**: the 5-read-as-3 class of `bon-qsc-q6`. Also the raw's `ni` for the
  roman `II.` in `Epist. II. Cor.` forms and the `l`/`1`/`I` mix (`Ilebr. 12, II` for *Hebr. 12, 11*; `Ilebr. 4, 11`). Every `pag. N`, `Epist. I./II.`, `Libr. II. Reg.` and
  `d. N. p. N. a. N.` in the footers is read off the plate at 4x.

## Marginalia (PLATE, about 30, a count at 0.6x to be confirmed)

About **30** one- or two-line glosses: p. 491: left 2 (clipped `...scri-di.`, `...idom.`), right 2 (*Custodiendum cor.*, *Allocutio affectuosa ad Christum.*); p. 492: left 3 (*Hortatio.*,
*Continuator.*, *Remedium perversitatis.*), right 2 (*Hortati...*, *Gr... agen...*, both **clipped at the right trim edge**); p. 493: left 3 (clipped `...orialia ...tionis.`, `...odom.`, `...xerci-tatum.`); p. 494: left 1
(*Exemplum Christi imitandum ex amore.*), right 2 (`Nota...`, *Pater spiritualis eligendus*, clipped); p. 495: left 1 (clipped `...odom.`), right 1 (*Singulares amicitiae fugiendae.*); p. 496: left 2 (*Notandum.*,
*Materia considerationis.*), right 2 (`Nota...`, *Septies in die ... examinare*, clipped); p. 497: left **5** (clipped, including *Spiritus ... et contritio et satisfactio* and *Quinque ... cotidie ... consideranda*),
right 3 (*Virtutes theologicae exercendae.*, *Notandum.*, *Orandum.*); p. 498: left 1 (*Notandum circa scribentis vitam.*). They go to `## Notes` under the standing rule, ruling 125 bracket form for clipped ones.
**Left margin clipped on pp. 491, 493, 495, 497, 499 and right on pp. 492, 494, 496** (binding and trim edges; XX's pattern). Left margin smeared on p. 497.

## Worn-type risk (ruling 501, as unified by 607)

- **Lighter than XX.** Body text, footers and the Prologus italics read at 0.6x with no non-word forms noticed on a first pass of pp. 491-498; the heavily worn `u/n` of XX (pp. 479-483) is
  not repeated here. The 501 test is still built in at <= 2x with the one-letter-swap screen, per 607. **Marked at risk (read at 1x-2x before relying on them):** p. 497's left body column and margin
  (the left margin is smeared); p. 495's footnote 1 (Jerome, long italic); the pp. 491 and 493 footers (`Prov. 25, 22. et Rom. 12, 20`; `Gal. 1, 15. seqq.`; `Sap. 1, 3`) where digit pairs 1/4 and 5/3 are the live classes.
- **Page and sigla traps:** a page-top `1` (p. 493 first line is the italic *desiderare iustificationes tuas ...*, Ps. 118, 12 context) and `Hebr. 12, 11` read `II` in the raw. None of XX's `⁰` / `⁶` footer-numeral
  oddities was seen at 0.6x; counts and anchors settle any that appear.
- **Not applicable:** no mid-leaf heading splits a gutter on any leaf except **p. 493** (`EXPLICIT PROLOGUS.` / `MEMORIALIA GENERALIA.` / `MEMORIALIA SPECIALIA.` at 0.26-0.64) and **p. 497**
  (`CONCLUSIO.` in the right column at 0.45) and **p. 498** (a half-leaf work end); profile those three leaves by region with `tools/gutter-profile.py` (`bon-itin-c7` region rule). Gutters otherwise not measured.

## Authenticity (Prolegomena C. II § 2, pp. LXXX-LXXXII; TEXT LAYER L10553 ff.; the plate was not pulled, so the builder confirms the quoted Latin before a Notes line quotes it)

The editors hold this work **genuine, in the strongest terms**, and speak against its only dissenters:

- Oudin concedes *ex inscriptione et dictione operis certo spectare ad divum Bonaventuram*. **Only the Venetian editors, nulla adducta ratione, threw it into the dubia; Bonelli *acriter, sed iuste* refutes them.**
- Trithemius, Marianus Florentinus and the early editions agree; one early edition (c. 1480, `ed. 1`) is titled *Utilissima quaedam Epistola eximii et devoti Doctoris Bonaventurae, quae est quaedam regula et institutio omnium pie et
  spiritualiter in Christo vivere volentium, et distinguitur in XXV Memorabilia (sic)*.
- **The decisive sentence:** *Omnem autem dubitationem tollunt tum Epistolae sententiae earumque forma, tum auctoritas tot codicum, quorum multi sunt optimae notae. Inter 74 codices tantum quatuor sunt anonymi,
  et tres erronee Bernardum nominant auctorem.* **No codex names another author** (three Bernard, labelled erroneous).
- *Revera haec Epistola praebet Regulae novitiorum ... quoddam pretiosum supplementum*; and *vitam interiorem S. Doctoris authentice nobis magna ex parte manifestat, cum contineat ea proposita, quae ipse ad proprium usum sibi
  collegerat* (cfr. p. 491 n. 1 and p. 498 col. 1). The work is therefore a **personal rule of life addressed to a brother**, which the Notes line should say.
- The other titles the codices give it (*de spirituali profectu*, *de modo proficiendi compendioso*, *de ordine vitae spiritualis*, *Exhortatorius ad Fratres*, *Speculum Fratrum et Sororum*) are the editors' list; the **codex elenchus**
  (pp. LXXX-LXXXII+, 17+ of the 74 codices described, sigla A-G + `ed. 1`) is the apparatus's source for `A B C D E F G`.
- **Verdict: NO attribution label.** All the existing labels (`spurium`, `compilatio`, `interpolatio`, `minus-certum`, `alius-capituli`, `tabula`, `adauctum`) mark a doubt the editors do not express (74 codices, none
  against). Precedent: XIX, XX, XII, XV. `adauctum` does not apply: no foreign text is rendered into the body; the Codd. C F addition at p. 498 n. 5 (*Vale, frater, in Domino Iesu Christo ... Expliciunt memorialia pauperis servuli Crucifixi*)
  is an **apparatus variant** and rendered as such. One `## Notes` line quotes the decisive sentence. -> Decision 5.

## One home (grep of every `vol*/` directory, `index/`, `manual-review/`, `tools`, `site/scripts`)

- **No chunk in the repo contains this text or any translation of it.** Hits for `memorial*` are only: `vol8/bon-lv-m1.md` (*Inter omnia memorialia Christi* in the *Lignum vitae*, an unrelated sense), `vol4/bon-sent-IV-proem.md` (*memorialibus passionis*), the three
  scouting/setup sheets. The Scripture-bearing Prologus phrases (*prunas congeris super caput*, *impietatis colligationibus*, *Levemus ergo ad Deum mentis nostrae oculos*) are Vulgate quotations; the **only hits** are in Vol IV/VI exegesis (`bon-sent-IV-d37-a1-q3`, `bon-ioan-*`, `bon-exreg-c2-n13-26`): different works.
- **Sister texts (not duplicates):** the *Regula novitiorum* (Opusc. XX, `bon-regnov-*`) which the editors call its *supplementum*; the *Lignum vitae* (the editors compare the prologue's affective style, Prolegomena
  p. LXXIV, TEXT LAYER L8221 ff., *ut in prologo Opusculi XXI. de XXV Memorialibus*); *De perfectione vitae ad sorores* (`bon-pvs`). Link-free; one `## Notes` line at most.
- **Rule of St Francis quotations:** the work **contains none**. No guillemet fragment is a Rule quotation (the only guillemets in the body are the Jerome/Prov. 14, 12 *« quae ducit ad mortem »* on p. 495 ; the Augustine quotation on p. 499 is Opusc. XXII's). I ran `python3 tools/rule-concordance.py lookup` on the three memorial-6 and -4 phrases that echo the Rule's language (*zelansque sacratissimam paupertatem*, *nec in aliis requiras*,
  *omnes mundi huius persecutiones*): **all three NOT a substring of the Rule/Bull** (nearest 0.07-0.22, `bon-exreg-c11-12`, `-c5-6`, `-c7-9`: weak). *Zelansque sacratissimam paupertatem* echoes the Rule's *paupertatem et humilitatem*
  but is not a fragment. **Expect `rule-concordance.py check` = 0 fragments on every chunk**; the builder runs it.
- **Cross-references out of the apparatus (PRED; each resolves or is exempt):** **`bon-sol-c4-n9-19`**: p. 492 n. 12 `supra pag. 62, nota 6` (resolves: p. 62 n. 6 is the Ambrose *De Isaac et anima*, *Fugiamus ... in patriam*; *Ierusalem ... mater nostra* is
  the very verse); **`bon-regnov-c1-2`**: p. 494 n. 7 `supra pag. 476, nota 3` (resolves: p. 476 n. 3 exists, *Psalm. 67, 26 ...*; check that n. 3 is the target by sense: it is the editors' pointer for choral praise);
  **`bon-sol-c1-n29-46`**: p. 496 n. 7 `supra Opusc. II. Soliloq. c. 1. n. 42` (resolves); **`bon-sent-IV-d15-p2-a1-q1`** (vol4): p. 497 n. 3 `Bonav., IV. Sent. d. 15. p. II. a. 1. q. 1.` (exists). Outside the repo (render in full, add
  `build-citations.py` exemptions if the scanner flags them): Jerome *Comment. in Mich. 7, 14 seqq.* (p. 495 n. 1), Gennadius *de Ecclesiasticis Dogmatibus c. 24 (alias 54)* (p. 497 n. 3), *Lamentatio in passionem Christi* (inter opera Bernardi) (p. 492 n. 3),
  Hieron., *de Nominibus Hebraicis* (p. 496 n. 11), the *Prov. 14, 12 / Ecclus. 4, 25 / Ps. 67, 23* chain in p. 495 n. 1.

## Corrigenda p. 758 (PLATE, the page read at about 1x; and TEXT LAYER L143085 ff.)

**No row in the Tome VIII Corrigenda et Addenda list touches pp. 491-498.** The page-numbered rows in order are ... 446 nota 4 · **483 nota 4 · 483 nota 9 · 484 col. II lin. penultima** · **509 col. I lin. 40** · 525 nota 6 · 526 nota 2 · 590 nota 12 ...:
**the list passes from 484 to 509**. The Prolegomena rows (LXX, LXXVI, XCVII) are outside this work; LXXVI col. II lin. 32 (*singulorum novitiorum -> singulorum vitiorum*) concerns Opusc. XX's apparatus only. **Corrigenda rows for pp. 491-498: none.** (Plate read, not
only the text layer; the three XX rows 483/483/484 were applied in XX.)

## "(so printed)" sites and traps (do not re-derive)

- **`EXPLICIT PROLOGUS.` stands mid-work** (p. 493, 0.265), between the Prologus and `MEMORIALIA GENERALIA.`: a printed rubric, kept as printed, translated "Here ends the Prologue." (cf. XX's printed `EXPLICIT REGULA NOVITIORUM.`, ruling 600). NO PRECEDENT for a mid-work Explicit.
- **The closing paragraph (p. 498, *Haec autem ...*) is unnumbered, has no heading, and is NOT inside `CONCLUSIO.`** by layout (the `CONCLUSIO.` paragraph ends *Amen.* at p. 497 0.64; p. 498 opens a new paragraph with an `Amen ⁵` of its own). Transcribe as printed; do not supply a number. NO PRECEDENT (nearest: XX Cap. III's unnumbered closing ¶, ruling 600; XIX's unnumbered letters).
- **The salutation is unnumbered and is part of the Prologus** (before `1.`); the `¶ 1`-`¶ 7` numbers print with period and restart nowhere.
- **Memorial rubrics 5 and 13/14/21/22/25 vary in form** (*Ut de nulla re conqueraris* in the *Ut* form; *Quod ...* in 13, 14, 16, 21, 22; *Quales esse debeamus ...* in 25; two-line rubrics at 13, 21, 22, 25): transcribe each as printed, no regularisation.
- **Memorial 14's and 20's dash-led continuations** (*- Unum, ubicumque fueris, elige tibi patrem ...*; *- Affabilitates, amicitias et familiaritates fugias singulares ...*) are **in the same paragraph** as printed (an em-dash inside one paragraph, not a new one).
- **Verse / lists:** no verse. The generalia paragraph's eight virtues are a run-on list in italics; keep as one paragraph, italics as printed.
- **Scripture runs through the body in italics** (Prov. 25, 22; Isa. 58, 6; Matth. 11, 28; Hebr. 4, 12; Phil. 4, 7; Gal. 1, 15; Ps. 118; Luc. 17, 10 ...), each with a footnote giving the Vulgate verse and codex variants.
  The English follows the corpus rule (Douay leaning to Quaracchi's word, disclosed, ruling 378). The quotation-boundary and `lumen`-class questions do not arise.
- **Sigla and heavy variants:** p. 491 nn. 3-4, p. 493 n. 1 and p. 495 n. 2 are among the **densest sigla notes** (A C E F G, ed., edd.); `ed. 1` vs `edd.` vs `Vat.` are three different bodies: keep them distinct.

## Register (binding: 430 · 478/496/501/528/555 worn type · 494/521 Rule · 505/551/567/577/582/587 Narbonne register · **603 / 611 the regnov register**)

### Governed (no question for Wilson)

| Latin | Rendering | Authority |
|---|---|---|
| *Regula* in cross-reference to Opusc. XX | the *Rule for Novices* (Notes only); the Franciscan Rule = the Rule | 599, 494 |
| *obedientia / obedire / praelatus / subditus / maiores* | obedience, obey, prelate, subject, superiors (the Narbonne register; no *obedientia salutaris* here) | 505, 567, 582 |
| *Religio / religiosus* | by sense (no occurrence in the body; titles in codices only) | 587 |
| *honestas* | "seemliness" held (not in play: *munditia*, *honestas vitae* absent from this text; check at the build) | 603 |
| *servire* (memorial **8** *vilissimi servi formam*, **19** *servitia*, the generalia list *libenter servire*) | "serve" / "service(s)" for the day's tasks | 603 |
| *accidia, accidiosus* (memorial 15 rubric) | **"accidie"** (the corpus: 14 + 11 attestations in `bon-lv`, `bon-vit`, `bon-pvs`, `bon-regnov`) | corpus |
| *Scriptura* quotations | Douay leaning to Quaracchi's word, disclosed | 378 |
| *tu* / *stude, cave* second-person exhortation | "you" with the imperative | `bon-pvs`, `bon-regnov` |
| *Fratres*, *Ordo noster*, *confrater* | the Friars; our Order; "fellow-friar" (check `bon-epoff`) | corpus |
| *vacare* (memorial 17 *libere possit vacare omnium Creatori*; memorial 21 *orationi et meditationi sanctae vacare*) and *quies / quietus* (Prologus ¶ 2, ¶ 6; memorial 12 *in te ipso quietus*) | the **ruling 318 (a) `tr-vacare`** treatment: English "be free for" / "be still", one English-only `tr-vacare` Note at each *vacare* site naming only its own sites; *quies* "rest", *quietus* "quiet" | 318, `bon-vit-c3-4`, `bon-vit-c18-24` |
| *memoria, memorare, recordari* | memory, remember, call to mind | corpus |

### New in this work (each with a recommendation; **no exact precedent** for any)

| Latin | ⭐ Recommendation | Why |
|---|---|---|
| ***memorialia / memoriale*** (title, `MEMORIALIA GENERALIA/SPECIALIA`, *Primum, Secundum ...* implied) | **"memorials" / "memorial"** ("a memorial", an item to be kept in mind; the editors' own n. 1 says the word was also used of the *definitiones* of general chapters, cf. Opusc. XVIII's *Definitiones*); title **"Epistle Containing Twenty-Five Memorials"**; headings **"General Memorials"** / **"Special Memorials"** | NO PRECEDENT. The Notes line records the Latin, the editors' n. 1 and the codices' *Memorabilia (sic)*. Alt: "memoranda". Never "reminders". |
| ***Prologus*** (this work's, with salutation) | "Prologue" (as `bon-sol-prol`, `bon-pvs`) | corpus |
| ***Memorialia generalia / specialia*** | "General Memorials" / "Special Memorials"; the eight generalia kept as the run-on list | NO PRECEDENT for the two-level structure |
| ***Conclusio*** | "Conclusion" (the printed small-caps heading; `bon-qsc` renders the scholastic *Conclusio* as "Conclusio" in a blockquote, **a different unit**: here it is a letter's closing) | NO PRECEDENT; Notes line |
| ***homine veteri iam exuto*** (salutation) | "the old man now put off" (Col. 3, 9 Douay: *stripped yourselves of the old man*; Quaracchi's *exuto*) | Scripture adjusted to Quaracchi, disclosed |
| ***colligationes / colligare / dissolvere colligationes*** (Prologus ¶ 1; memorials 3, 21 etc.) | one root: **"bonds"** ("loosing the bonds of impiety", "bound to the Lord"; Douay Isa. 58, 6 "bands of wickedness" **adjusted** to "bonds" and disclosed) | register (one Latin root, one English root, `pietas`-class); NO PRECEDENT |
| ***fasciculi deprimentes*** | "oppressing bundles" (Isa. 58, 6 *fasciculos deprimentes*, Douay "bundles that oppress") | Scripture |
| ***despectus sui ipsius*** (memorial 6) | "self-contempt" (*despectui temetipsum* "hold yourself in contempt"; *cupiens ab omnibus te haberi* "desiring to be held ..." ) | NO PRECEDENT |
| ***sacratissimam paupertatem*** (memorial 6) | **"most sacred poverty"** (not "most holy": the Rule's *sanctissima* is "most holy", ruling 494/521; *sacratissima* is a different word and is not a Rule fragment) | register split; NO PRECEDENT |
| ***custodia sensuum / cordis / sui ipsius*** (10, 17, 23) | "guarding of the senses / the heart / oneself" (one root *custodia* "guarding"; *custos* "keeper") | NO PRECEDENT |
| ***singulares amicitiae*** (memorial 20) | "particular friendships" (Cassian's *amicitiae particulares*; *singulares* as the editors print) | NO PRECEDENT |
| ***consortia mulierum*** (memorial 14) | "association with women" | NO PRECEDENT |
| ***iuvenes imberbes*** (memorial 14) | "beardless youths" | new |
| ***horam canonicam*** (memorial 24) | "canonical hour" (`bon-narb`) | corpus |
| ***servum inutilem*** (memorial 25; Luc. 17, 10 in n. 6) | "unprofitable servant" (Douay "unprofitable servants") | Scripture |
| ***tepiditas, incuria, negligentia*** (Prologus ¶ 7) | "lukewarmness", "carelessness", "negligence" | new |
| **Memorial rubrics (25, proposed, unratified)** | 1 On Mortifying Concupiscences; 2 On Rooting Out Vices; 3 On Cutting Off Bonds; 4 On Bearing Tribulations with Patience; 5 That You Complain of Nothing; 6 On Poverty and Self-Contempt; 7 On Fleeing Honors; 8 On True Humility; 9 On the Peace of the Soul, and How It Is Had; 10 On the Guarding of the Senses; 11 On Solitude and Vigils; 12 On the Divine Office; 13 That You Hold the Glorious Virgin Above All in Devotion; 14 That the Company of Women Is to Be Shunned; 15 On Fleeing Accidie and Sadness; 16 That You Hold a Good Example Toward All; 17 On the Guarding of the Heart; 18 On Charity toward Neighbors; 19 On Prayers with Holy Works; 20 On Holy Obedience; 21 That You Keep Consolations and Tribulations Hidden; 22 That You Hold God Always and Everywhere in Memory; 23 On Watchful Guarding of Yourself; 24 On Pure Confession of Sins; 25 What We Ought to Be in Our Reckoning, Even Though Perfect | ratify with the table; Douay/Narbonne register |

## Chunk plan (ruling 606 respected; rulings 3, 135, 598 precedent)

**Two chunks, three builder sessions.** (XIX built a 7 pp. work as one chunk in one session at about 1.0M; this work is the same length and about 2.4x as dense in notes, and ruling 606 caps a session at about 2½ pp of text on dense leaves.)

| Chunk | Id | Content | Leaves | Notes | Sessions (606 cap) |
|---|---|---|---|---|---|
| 1 | `bon-memor-prol` | display, title anchor ¹, `PROLOGUS` + salutation + ¶¶ 1-7, `EXPLICIT PROLOGUS`, `MEMORIALIA GENERALIA` (ends p. 493 about 0.58) | 491-493 | **28** (491: 10, 492: 14, 493: nn. 1-4) | **1** (about 2.3 pp of text) |
| 2 | `bon-memor-spec` | `MEMORIALIA SPECIALIA` 1-25, `CONCLUSIO`, closing paragraph, `EXPLICIT` (493 about 0.61 to 498 about 0.27) | 493-498 | **57** (493 nn. 5-13 = 9; 494: 10; 495: 11; 496: 12; 497: 10; 498: 5) | **2**: **A = memorials 1-20** (493 about 0.61 to 495 about 0.62, about 2.2 pp; notes 9 + 10 + 10 = 29) and **B = memorials 21-25 + Conclusio + closing + Explicit** (495 about 0.62 to 498 end, about 2.4 pp; notes 495 n. 11 + 12 + 10 + 5 = 28) via `manual-review/draft-bon-memor-spec/` + `STATE.md`; B registers and commits |

Totals **85** notes (28 + 29 + 28), 6.2K words. **No chunk ends on a leaf boundary**; shared leaf **p. 493** (chunk 1 nn. 1-4; chunk 2 nn. 5-13) and the **session seam on p. 495** inside chunk 2.

- **id prefix `bon-memor-`:** no existing id begins with `bon-mem`; `bon-memor-` is clear (the census prefix trap: `bon-mem` would collide with nothing, but use the full prefix). **Slug `viginti-quinque-memorialia`**; **book id 42** (41 is `regula-novitiorum`);
  **English title "Epistle Containing Twenty-Five Memorials"**; `WORKS` entry initial `E`, genre **"Letter"**, `unit: ["memorial", "memorials"]`, `countLabel` **"a prologue and 25 memorials"** (the `bon-pvs` form). Frontmatter: `work`, divisions 1 (prol) and 2 (spec),
  **the builder chooses between the `bon-epoff` (`type: opusculum`) and `bon-pvs` (`type: capitulum`) shapes (a first-builder call, recorded in Notes); the title branch needs a case for the split "Prol. / Memorials 1-20 / Memorials 21-25"** (as `bon-regnov`'s `chapters:` field, here `memorials: "1-20"` rendering "Mem. 1-20"). NO PRECEDENT for the title branch on a numbered-memorial split: the first builder's call, recorded in Notes.
- **No attribution label; no `paragraphs:`** (Prologus ¶¶ 1-7 cite as `Prol. n. M`; the memorials cite as `Mem. N`).
- **Rows owed at the build (not now):** `KNOWN_TOTALS_VOL8` 491-498 (10, 14, 13, 10, 11, 12, 10, 5), the four ledger lines above, census prefix `bon-memor`, `index/works.tsv`, `index/authorities.tsv` at the gate, `VOL8_WORKS` at the work close.
- **Alternatives:** **one chunk** (XIX shape; 8 leaves, 7 pp. of text, 85 notes, three builder sessions into one file, **not advised**: a long chunk past the 6-leaf comfort and 606's draft-state overhead for a single file); **three chunks** (`prol` 491-493, `s1-12` 493-494, `s13-25` 494-498; +0.15M for little).

## Burn estimate (hard stop 6; measured against Opusc. XVIII-XX)

Measured (setup sheet): **XVIII 15.7K words / 6 chunks ≈ 2.3M** (0.146M per 1K); **XVII 10.5K / 2 chunks ≈ 1.35M** (0.129); **XIX 5.6K words / 1 chunk ≈ 1.0M** (0.18; the projection was 0.85M, range 0.65-1.15M);
**XX 14.8K words / 4 chunks, projection 1.9M, cap raised to 3.2M by 606**: chunks 1-2 ≈ 0.53M, chunk 3 first builder 0.23M for 2 pp. (the cap-raise measures 0.20-0.23M per 2 pp. on dense worn leaves).
Per-word: 6.2K x 0.15-0.18 = **0.93-1.12M**; per page (7 pp. at 0.15-0.20M) = **1.05-1.40M**; per note at XX's rate (146 notes ≈ 1.9-2.4M, 0.013-0.016M per note) x 85 = **1.1-1.4M**.

| Item | est. | range | arithmetic |
|---|---|---|---|
| register briefing + the four cross-reference checks + the `tr-vacare` treatment | **≈ 0.06M** | 0.04-0.09M | the table above; no Rule work (0 fragments) |
| chunk 1 (one session, Prologus, 28 notes) | **≈ 0.28M** | 0.22-0.38M | 2.3 pp. at 0.12M per page; no worn-type surprise expected |
| chunk 2 (two sessions, 57 notes) | **≈ 0.50M** | 0.38-0.70M | 2 x 0.25M, plus the draft/STATE hand-off |
| registry, census, ledger, title branch (first builder's call) | **≈ 0.05M** | 0.03-0.08M | |
| work-close gate (register, notes, seam p. 495, Index, plate vs text) | **≈ 0.15M** | 0.10-0.22M | two chunks, 85 notes |
| applying its rulings + `VOL8_WORKS` | **≈ 0.07M** | 0.04-0.11M | a docket of about six |
| **total (build + gate + apply, excluding this scouting)** | **≈ 1.1M** | **0.8-1.5M** | the coordinator's 0.8-1.2M restated: the high end now 1.5M for 606's overhead and the note density |

⭐ **Sonnet** for build, gate and apply (the register is XX's; Latin is plain devotional prose; no Rule work; rulings 361, 388, 465, 570, 597 pattern). Not Opus: no judgement-dense decision is left once 4, 7 and 9 are ruled.
**Checkpoint: stop and ask if chunk 1 passes ≈ 0.45M or the projection passes ≈ 1.5M.** This scouting ≈ 0.25M (my estimate of total tokens processed this session, six leaf-reads and the text-layer reads; not a measured API figure).
**No deploy rides on this** (ruling 488); a push is its own OK.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation; ruling = 617 + number)

1. **(618) Burn: build Opusc. XXI (2 chunks, 3 builder sessions + work-close gate + applying its rulings, ≈ 1.1M tokens, range 0.8-1.5M), one Sonnet agent per step, sequential, full manual second pass, the go covering the gate straight after the last chunk (stop at its docket); checkpoint at 0.45M after chunk 1 or a projection over 1.5M?**
   ⭐ **Sonnet go**. *Alt:* Opus go; hold.
2. **(619) Manifest: TWO chunks `bon-memor-prol` (491-493, Prologus + Memorialia generalia, 28 notes, one session) · `bon-memor-spec` (493-498, Memorialia specialia 1-25 + Conclusio + closing + Explicit, 57 notes, two sessions at the p. 495 seam: A = memorials 1-20, B = 21-25 and the rest); p. 493 shared, split by anchor?**
   ⭐ **yes**. *Alt:* one chunk (XIX shape, 3 sessions into one file); three chunks.
3. **(620) Prefix `bon-memor-`, slug `viginti-quinque-memorialia`, book id 42, English title "Epistle Containing Twenty-Five Memorials", initial E, genre "Letter", unit memorial(s), countLabel "a prologue and 25 memorials"?**
   ⭐ **yes**. ⚠ **NO PRECEDENT** for the English word *memorials* and for a chunk title branch splitting by memorial number. *Alt:* "Twenty-Five Memoranda"; "The Epistle of the Twenty-Five Memorials".
4. **(621) Structure: "Prologue" with the unnumbered salutation then ¶¶ 1-7 as printed; the printed `EXPLICIT PROLOGUS.` kept; "General Memorials" as one unnumbered paragraph; "Special Memorials" 1-25 with the printed rubric translated as a heading and each paragraph's ordinal opener kept ("First, that ..."); "Conclusion"; the closing paragraph unnumbered and unheaded; the printed `EXPLICIT` kept?**
   ⭐ **yes**. ⚠ **NO PRECEDENT** for a mid-work Explicit and for the two-level generalia/specialia structure (nearest: ruling 600; `bon-pvs` fold). *Alt:* fold the generalia into the Prologus.
5. **(622) Authenticity: NO attribution label (editors: Oudin and the manuscripts, 74 codices, 4 anonymous, 3 mistaken for Bernard, none against; the Venetian rejection answered by Bonelli); one `## Notes` line quoting the decisive sentence; the Codd. C F addition on p. 498 n. 5 rendered as an apparatus variant?**
   ⭐ **yes** (XIX, XII, XV, XX precedent). *Alt:* an `adauctum` flag on the Codd. C F addition (not advised: it is an apparatus variant).
6. **(623) One home: nothing in the repo duplicates this; the Regula novitiorum, Lignum vitae and De perfectione vitae are sister texts only; no link now; one Notes line on the title (the editors' n. 1 on *memorialia*, the codices' variant inscriptions p. 491 n. 2, the recipient `N.`)?**
   ⭐ **yes**. *Alt:* no Notes line on the title.
7. **(624) Register: the governed table binds; ratify the new rows (*memorialia* "memorials", *colligationes* "bonds", *despectus sui* "self-contempt", *sacratissimam paupertatem* "most sacred poverty", *custodia* "guarding", *singulares amicitiae* "particular friendships", *accidia* "accidie", the three *vacare* sites under ruling 318(a)) and the 25 memorial rubrics?**
   ⭐ **ratify**. ⚠ **NO PRECEDENT** for the first six rows. *Alt:* defer the rubrics to the first build's table.
8. **(625) Rule, Corrigenda and cross-references: no Rule fragment, no Corrigenda row for pp. 491-498 (both checked); the four cross-references (`bon-sol-c4-n9-19`, `bon-regnov-c1-2`, `bon-sol-c1-n29-46`, `bon-sent-IV-d15-p2-a1-q1`) resolved by build-citations or exempted by the builder?**
   ⭐ **yes** (exact precedent). *Alt:* none.
9. **(626) Worn type, margins and ledger: about 30 marginalia to `## Notes` in ruling 125 bracket form (clipped ones included), the 501 test built in at <= 2x, the 5-read-as-3 trap (Prologus ¶ 5, memorial 5 rubric) settled on the plate, the four gutter lines `p.491 n.4`, `p.493 n.7`, `p.494 n.5`, `p.497 n.5`, region gutter profiles on pp. 493, 497, 498?**
   ⭐ **yes** (rulings 125, 501, 543-553, 607 precedent, no new rule).
10. **(627) Plates: pp. 491-498 stay in place through the gate; p-499 stays as XXII's display leaf (the p-491 precedent); plates pp. 491-498 deleted at the gate's close, p-499 kept, 614-style?**
   ⭐ **yes**. *Alt:* delete none until the Vol VIII close.
