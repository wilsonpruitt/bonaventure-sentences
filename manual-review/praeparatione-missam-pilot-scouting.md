# Opusc. V *Tractatus de praeparatione ad Missam*: mini-pilot scouting (2026-11-29)

Vol VIII ruling 132 requires this pilot and its own "which model, and go?". This is scouting only. No chunk was
built or edited, and no registry or site code was touched. Facts are labelled **PLATE** (read on the 300 dpi leaf;
whole leaves at 0.6×, disputed words at 1×), **TEXT LAYER** (`raw/doctorisseraphic08bona_djvu.txt`, band
**L31941 → L33197**, ≈ 6.8K words apparatus included; a prediction only), or **PRED**. The format follows
`quinque-festivitatibus-pilot-scouting.md`.

## Identity

- **Display heading (PLATE p. 99):** `OPUSCULUM V.` / `TRACTATUS` / **`DE PRAEPARATIONE AD MISSAM`**, an ornamental
  rule, white space, then full-measure **`PROLOGUS¹.`** ⭐ **The `PROLOGUS` heading CARRIES AN ANCHOR** (the Opusc. I
  p. 3 shape, not Opusc. IV's): p. 99 n. 1 is the editors' note on the title, the codices' titles and the
  chapter division. Nothing else in the stack is anchored. No half-title (the Classis I half-title is p. 1).
- **The verdict (Prolegomena C. I § 5, p. LI = PDF 57, PLATE; the codex list runs to p. LVII, TEXT LAYER
  L6342–7202):**
  - **The work is genuine.** Oudin put it among the *incerta*, the Venetian editors among the *dubia*; Sbaralea
    and Bonelli among the *certa*, *et hoc rectissime*: *Tractatus hic est enim seraphico Doctore vere
    dignissimus*, proved by Trithemius, Marianus of Florence and above all by the codices.
  - **114 codices** (+ one in the Quaracchi archive, n. 115). ≈ 23 anonymous; **six give it to Pierre d'Ailly**
    (cardinal of Cambrai, 1350–1420). The editors explain that: a codex (n. 38) says he *distributed* the treatise
    at the Council of Constance, which does not make him its author. One codex (n. 99) names Bonaventure *vel
    secundum alios cardinalis Cameracensis*. **Over 80 name Bonaventure**, *sicut et ipsa criteria omnia interiora,
    ut nullatenus de hoc dubitari possit.*
  - § 5 b defends two passages: c. I n. 6 (God does not receive the sacrilegious priests' sacrifice: understood
    *quantum est ex parte similium sacerdotum*, cfr. IV Sent. d. 13 a. 1 q. 4) and **c. 1 n. 9's *Nam, cum sacerdos
    est absque mortali peccato …***, *quae in tot libris et pagellis tribuuntur Bedae*, which is not in Bede but
    is Bonaventure's (*vide infra pag. 102, notam 2*).
  - **The work takes no attribution label. There are no Additamenta.**
- **Title (PLATE p. 99 n. 1):** the editors took the Vatican title *De praeparatione ad Missam* and **added only
  the word *Tractatus***. Codices: *Tractatus … de Sacramento eucharistiae et praeparatione ad Missam* (G H);
  *Tractatus de corpore Christi* (M Q); *… ad eius devotam susceptionem* (C); ***Sermo domini Bonaventurae*** (B).
- **The corpus already names it once:** `bon-serm-s3` p. 556 n. 1 *opusculum de Praeparatione ad Missam* →
  "the opusculum On Preparation for Mass".
- **Inbound citations (TEXT LAYER):** Opusc. XII (p. ≈ 335) *supra Opusc. V. de Praeparatione ad Missam, c. 1. n. 8:
  Nisi pulveres et stipulae venialium* (this is ¶ 8 of Cap. I on the plate: the citation unit is **c. + n.**,
  confirmed); the Prolegomena *c. I. n. 6*, *c. 1. n. 9*, *infra pag. 102, notam 2*.
- Proposed:
  - slug **`praeparatione-missam`**
  - id **`bon-praep`** (single chunk; Decision 3). `bon-praep` and the slug are unused (grep of `vol*/`,
    `site/scripts`, `tools`, `manual-review`: nothing).
  - **book id 26** (`build-content.mjs`: 22 `triplici-via` L1466, 23 L1533, 24 L1590, 25 `quinque-festivitatibus` L1672)
  - English title **"Treatise on Preparation for Mass"** (Decision 4)

## Structure (PLATE pp. 99–106 read whole)

**THREE ¶ RUNS: an unnumbered Prologus, Cap. I ¶¶ 1–19, Cap. II ¶¶ 1–5.** And one more unnumbered paragraph:
Cap. I opens with ***Primo, accessurus ad mensam caelestis convivii …*** (p. 99, the fourfold division: *qua fide,
ex quanta caritate, in quali proposito et propter quid*), set before `§ 1.` and **unnumbered**; ¶ 1 follows § 1's
heading. Cap. I's run is **continuous through its four §§** (it does not restart per §); Cap. II restarts at 1.

| Unit (heading as printed) | Pages | ¶ | Content |
|---|---|---|---|
| `PROLOGUS¹.` (full measure, anchored) | 99 | — | *Ad honorem gloriosae ac individuae Trinitatis …* one paragraph, two columns: *describam tibi formam* … *sollicite ruminare* |
| `Cᴀᴘɪᴛᴜʟᴜᴍ I.` + italic *De praemittenda quadruplici sui ipsius probatione.* | 99–105 | (unnumbered opener) 1–19 | |
| `§ 1.` *Primo, quisque se ipsum probare debet, qua fide accedat ad altare.* (italic, two lines, in-column) | 99–100 | 1–4 | the four things under the species; why under two species; *velatum* |
| `§ 2.` *Secundo, … cum quali proposito et dispositione accedat.* | 100–101 | 5–7 | cleanness of mind and body; the sacrilegious priests (¶ 6) |
| `§ 3.` *Tertio, … ex quanta caritate et quali fervore accedat.* | 101–104 | 8–13 | venial sins; ¶ 9 « *O quam graves angustiae* » *Beda.* and *Nam cum sacerdos …*; ¶ 10 the two considerations; **`Oratio.`** (centred, in-column, p. 103) then ¶ 11 *Ecce, caelestis Pater …*; ¶¶ 12–13 the sweetest feeding |
| `§ 4.` *Quarto, … propter quid accedat.* | 104–105 | 14–19 | right desire (ten motives, *Primo … Decimo*, unnumbered sub-paragraphs inside ¶ 15); right intention: latria / dulia (¶ 16), fear-honour-love (¶ 17), ¶¶ 18–19 |
| `Cᴀᴘɪᴛᴜʟᴜᴍ II.` + italic *De contritione et confessione, de praeparatione immediata et de ipsa celebratione.* | 105–106 | 1–5 | confession (¶ 1); the five psalms (¶ 2); the canon, *Memento*, *Qui pridie*, *Communione* (¶ 3); **`Oratio.`** (centred, p. 106) then ¶ 4 *Domine mi, quis es tu …*; ¶ 5 after communion; *… praestare dignetur. Amen.* + **`Explicit.`** |

- **⭐ THE HEADINGS ARE THE EDITORS' (PLATE p. 99 n. 1):** *Vat. opusculo praemittit tabulam 14 capitulorum, quae in
  decursu operis repetit; aliis capitulis Q et B E opusculum distinguunt; alii vero codd. partibus huius tractatus
  titulos non praefigunt. Et cum capitula in ed. Vat. textum male distribuant, et ipse auctor tractatulum in duas
  partes principales dispertiatur, **nos duo tantum distinximus capitula.*** The two-part division follows the
  author's own; the titles are the editors'. This is Opusc. I's case (ruling 18), not Opusc. III/IV's
  (rulings 82, 111) → a `tr-headings` note (Decision 6).
- **p. 99 n. 3 records an inversion the builder must not "fix":** the opener announces *qua fide, ex quanta
  caritate, in quali proposito, propter quid*, but the §§ treat *proposito* second and *caritate* third. *Nec
  obstat … Nam apud auctorem nostrum non est inusitata [*inusitata* on the plate; corrected at the gate, ruling 149] similis membrorum divisionis inversio.* Transcribe as printed.
- **Prayers and liturgical matter (PLATE):**
  - **Two `Oratio.` display headings** (centred roman, in the column; p. 103 before Cap. I ¶ 11, p. 106 before
    Cap. II ¶ 4). Each prayer is **numbered prose**, set as an ordinary paragraph. No verse anywhere; ruling 8's verse
    form is not engaged.
  - Cap. I ¶ 9 is a **guillemeted quotation tagged *Beda²*** (*« O quam graves angustiae … damnabilis culpa ». Beda.*);
    n. 2 says only the quoted words are Bede's (*Comment. in I. Cor.*, by sense), the following (*Nam cum sacerdos
    …*) Bonaventure's, against the editions and *tabulae*. Render as printed + n. 2 in full.
  - Cap. II names the Mass's parts and texts by incipit, italic: the five psalms *Quam dilecta, Benedixisti,
    Inclina, Credidi* and *De profundis* (n. 2: Ps. 83, 84, 85, 115, 129, *qui dicuntur psalmi accessus*); the
    prayer *Summe Sacerdos* (n. 2: given to Ambrose, rather Anselm, *Oratio 29*); *canonem*; *Memento*; *Qui
    pridie*; *Communione*. See Decision 9.
  - Guillemeted patristic quotations: Ambrose (¶ 9), Augustine (¶ 10, n. 1: really Paschasius), Augustine
    *Confessions* VII (¶ 13 *« Non ego mutabor in te … »*).
- **Marginalia:** ≈ 2–5 per column (`Quid de hoc Sacramento credendum.`, `Quatuor res.`, `Haec ibi tota simul.`,
  `Notandum.`, `Epilogus.`, `Monitio.`, `Hortatio.`, `Duo timenda.`, `De praeparatione immediata.`, `De
  celebratione.` …), trimmed to the `## Notes` Marginalia list. ⚠ **Clipped at the scan edge on both sides**, as in
  Opusc. IV: rectos (99, 101, 103, 105) lose the inner (left) margin, versos (100, 102, 104, 106) the outer (right).
  Two on p. 99 are unrecoverable at the head: *[…]is huius [o]pusculi.* and *[…]aestiones [qua]tuor exa[min]andae.*
  (TEXT LAYER no better). Ruling 125's form: brackets for supplied letters, `[…]` for lost heads.
- ⚠ **Running heads name the incoming unit:** p. 105's head reads `CAP. II.` over Cap. I ¶¶ 16–19. Fix spans from
  the in-column heading.

## The work's END (fixed positively on the plate)

- **p. 106 (PLATE):** Cap. II ¶ 5 ends ~0.30 down the right column, *… quod ipse tibi et mihi praestare dignetur.
  Amen.*, then **`Exᴘʟɪᴄɪᴛ.`** centred below it; the left column runs level; then the register (8 notes); the lower
  ≈ 40 % of the leaf is blank. **No Additamentum, no editors' closing statement, no ornament.**
- **p. 107 (PLATE):** `OPUSCULUM VI.` / `DE PERFECTIONE VITAE` / `AD SORORES`, ornamental rule, `PROLOGUS¹.` (anchored)
  at the head of a fresh leaf.
- **Work = pp. 99–106**, ≈ 7.6 pp of text (p. 99's upper ≈ 40 % is the display stack).
- **The sheet's table row is right** (99–106, 8 pp, ≈ 7.0K words — the band measures 6.8K; "Prologus + Cap. I–II (§§
  in Cap. I)"). **What it could not show:** the anchored `PROLOGUS`, the editors' headings, the unnumbered Cap. I
  opener, Cap. II's restarting ¶ run, and the two `Oratio.` headings.

## Unit boundaries and forwarding (p. 498 rule), every leaf counted on the plate

All eight leaves were read whole and each register numbered.
- **No page-crossing runover:** every register opens with its own n. 1 at the head of the left block (99–106).
- **Gutter runovers (left block into right):** p. 99 n. 1 · p. 102 n. 7 · p. 104 n. 6 · p. 106 n. 4.

| Leaf | Outgoing → incoming | Notes | Split (out / in), by anchor |
|---|---|---|---|
| 99 | Prologus → Cap. I | 4 | 2 / 2 (n. 1 on `PROLOGUS`, n. 2 *honorem*; n. 3 *Apostolum³* opens Cap. I). Inside the chunk |
| **105** | **Cap. I → Cap. II** | **10** | **9 / 1** (n. 10 at Cap. II ¶ 1 *ignis¹⁰*; Cap. II's numbered body begins on the leaf). Inside the chunk |
| 106 → 107 | work end → Opusc. VI | 8 / 0 | p. 106's whole register is Cap. II's; p. 107 opens a fresh work |

With one chunk (Decision 2) nothing is forwarded or inherited. If Wilson chooses two chunks, p. 105 is the split
leaf: `c1` owns nn. 1–9, `c2` n. 10 (forwarding, by the p. 498 rule).

## Apparatus

- **Counted on all eight leaves (not a sample):**

  | Leaf | 99 | 100 | 101 | 102 | 103 | 104 | 105 | 106 |
  |---|---|---|---|---|---|---|---|---|
  | Notes | 4 | 10 | 11 | 11 | 12 | 10 | 10 | 8 |

  - **Total 76.** Per unit: Prologus **2** · Cap. I **65** · Cap. II **9**. Mean ≈ 10 per text page (Opusc. IV ran
    9.7, Opusc. III 10.7). Most are short Vat./codex variants; no long interpolated paragraphs as in Opusc. IV.
- **Notes anchored on headings: one, p. 99 n. 1 on `PROLOGUS`** (the Opusc. I p. 3 n. 1 shape). It is long
  (title, chapter division, the editors' principle of not printing most variants: *Collatio codicum … exhibuit
  numerum excessivum variantium lectionum, quas plerumque ad calcem non notavimus*).
- **Notes carrying text, not variants (render in full, Latin and English):**
  - p. 102 n. 2 — the Bede attribution (the § 5 b argument).
  - p. 103 n. 4 — codex E adds, *pro more suo*, the Roman Missal's Offertory prayer *In spiritu humilitatis et in
    animo contrito suscipiamur a te, Domine …*: a liturgical text in the apparatus.
  - p. 104 n. 10 — codex B ends the work after Cap. I ¶ 15: *Amen. Explicit sermo domini Bonaventurae de sancto
    Sacramento.* (so B lacks Cap. I ¶¶ 16–19 and Cap. II).
  - p. 105 n. 3 — the Vatican's *propter quem* reading makes the text *non intelligibilem*.
  - p. 106 n. 4 — the Vatican's lacuna (*Manifesta est lacuna*) in Cap. II ¶ 3.
- **Editors' own sic marks, transcribed as printed:** p. 101 n. 4 *sicut abrotanum (!)*; p. 104 n. 5 *tanquam Datan
  (sic) et Abiron*.
- **Cross-references:**
  - p. 100 n. 9 *De doctrina in num. 1-4. exhibita cfr. Breviloq. p. VI. c. 9.* → `bon-brev-p6-c9`.
  - p. 103 n. 4 *Cfr. supra pag. 79, n. 29. in fine et ibi nota 6* → Lignum vitae ¶ 29 (`bon-lv-m2`) and p. 79 n. 6:
    **page + ¶ + note** in one pointer (J-17's class; ⚠ `n. 29` here IS a ¶, `nota 6` a note).
  - p. 103 n. 6 *cfr. I. Sent. p. 82. nota 8.*
  - ⛔ **p. 105 n. 8 *Num. 10.*** = "number (¶) 10 above" (*Et de hoc dictum est supra⁸*: Christ's death, Cap. I
    ¶ 10). **`build-citations.py` will read it as the Book of Numbers, ch. 10.** The same work has real *Num.*
    citations (p. 102 n. 7 *Vers. 13* = Num. 9:13; p. 104 n. 5 *[Num. 16, 1. seqq.]*). English: "No. 10 above".
    Expect one false QA/ledger record; gate item (J-list candidate or `PRINTED_SLIPS`-style annotation, Wilson's
    call at the gate).
  - Inbound *c. 1. n. 8* (Opusc. XII) needs a cap-scoped ¶ anchor (J-18, below).
- **Gutters (profiled on every leaf, `tools/gutter-profile.py <p> <lo> <hi> vol8`, by region):**

  | Leaf | Gutter (px) | Region notes |
  |---|---|---|
  | 99 | **979** / 980 / 978 | Prologus (too thin for windows; step 3) / Cap. I body / register |
  | 100 | **1138** / 1142 | upper / lower body |
  | 101 | **975** | both regions |
  | 102 | **1142** / 1144 | |
  | 103 | **965** / 966 | |
  | 104 | **1141** / 1143 | |
  | 105 | **976** / 972 / 973 | Cap. I body / Cap. II's two lines (too thin; step 3) / register |
  | 106 | **1132** / 1135 | |

  - Every band is **53–58 px with a 3–9 px centre-rule island**, the 2130-px leaf's normal (Opusc. II–IV). Rectos
    ≈ 965–980, versos ≈ 1132–1144.
  - ⚠ Windows starting at 0.06 catch the **running head** and go WIDE (16–26 px islands, "catching text") on five
    leaves; start the upper region at **0.10**. p. 104 at 0.06–0.32 collapsed to a 7 px band for the same reason.

## Corrigenda (PLATE p. 758, upper half read at 0.6×): NO row for pp. 99–106

- The rows bracketing the range are **p. 72** (*in cuno → in cunis*, Opusc. III) and **p. 128 nota 1** (Opusc. VII,
  *c. I. § 7 et 8 → c. I. § 6 et 7*). Nothing falls in 99–106. The builder records "no Corrigenda entry for
  pp. 99–106" in Notes.

## "(so printed)" sites found at scouting (ruling 70's rule; English unaffected)

- **p. 106, Cap. II ¶ 4: *lacrymarum anni et ponitentiae⁶*** (1× crop: no *e*; the sense and n. 6's own lemma *Vat.
  omittit poenitentiae* want *poenitentiae*). Transcribe *ponitentiae*, one "(so printed)" sentence in Notes.
- (The two editors' own *(!)* / *(sic)* above are not slips; transcribe.)
- Whole-leaf reading at 0.6× is not a proofing pass: the builder reads every word at 1× as usual.

## Register (ruling 10; rulings 27, 63, 89, 96 and 116 bind the Opusc. I–IV rows here)

Counts are from the TEXT LAYER over the band (hyphenation joined, apparatus included); approximate. Contexts read
for every row. ⚠ Corpus precedent for the Eucharist was measured on Sent. IV dd. 8–13 + `bon-brev-p6-c9` (the
chapter p. 100 n. 9 itself cites) and across `vol1–8`.

### Governed by a ruling or settled corpus usage (no question for Wilson)

| Latin (≈ hits) | Rendering | Authority / note |
|---|---|---|
| *latria* (6) / *dulia* (1, ¶ 16) | **latria / dulia** (*cultus latriae soli Deo debitus*; *quae dicitur dulia*) | ruling 27 (latria); corpus *latria* ×607, *dulia* ×163 |
| *charismatum dona* (¶ 9, p. 102) | **"the gifts of the charisms"** | ruling 85 (the identical phrase); p. 104 n. 9 *charismatum* → "charisms" |
| *excessivae caritatis* (Cap. I ¶ 15) | "excessive charity" | ruling 93 (*excessivi* → "excessive"); no mental *excessus* in the work |
| *caritas* (9) / *dilectio* (1, *Dei amor et dilectio*) | charity / dilection | ruling 27; Vol VII ruling 52 |
| *pietas* (2: ¶ 11 *Illa ergo pietas, quae Filium tuum traxit*; Cap. II ¶ 4 *de tua pietate confisus*) | **piety** (the *misericordia* sense costs, as at Opusc. III Fructus IV) | rulings 10, 57 |
| *devotio / devotus* (9) | devotion / devout | ruling 63 |
| *affectus / affectio* (6) | affection | ruling 31 |
| *dulcis / dulcedo* (4) / *suavis* (1) | sweet / sweetness; the one same-sentence pair → Decision 8 | rulings 34, 58 |
| *delectare / delectabiliter* (2) | delight / delightfully | ruling 40 |
| *propositum* (8) | **purpose** (*in quali proposito*, *peccandi propositum*, *proposito poenitendi*) | ruling 116 |
| *solemnitas* (2) / *festivitas* (1) | solemnity / feast (*festivitates, celebrationes et solemnitates luminarium* "feasts, celebrations and solemnities of lights") | ruling 116; *luminare* (candles) is not *lumen* |
| *contritio / confessio / poenitentia* | contrition / confession / penance | Opusc. IV rows (ruling 116) |
| *mens* (14) | mind | rulings 55, 63 |
| *contemplatio / meditatio* (1 / 1) | contemplation / meditation | Itinerarium; Opusc. III rows |
| *requies* (1, *requie defunctorum*) | rest | ratified 2026-09-15; *vacare/vacatio* absent (*vagetur*, *vagationes* "wander(ings)" are not *vacare*) |
| *ratio* (≈ 9) | faculty / argument / cause only (*anima rationalis*, *rationibus humanis* "human reasons", *ratione solemnitatis* "by reason of"); **no exemplar *ratio*** | ruling 41 not reached |
| *intellectus* (1, *pleno affectu et intellectu*) | understanding | *septem donis* gate |
| *Sacramentum* (15, the Eucharist) | **the Sacrament** (capital S) | Sent. IV usage |
| *res Sacramenti* (¶ 4 *sumitur Sacramentum, sed non res Sacramenti*) | **"the reality of the Sacrament"** | Sent. IV: "reality" ×13 against "thing" ×4 |
| *species / accidentia* | species / accidents | Sent. IV ×338 / ×135 |
| *viaticum* (¶ 9 *abiicit viaticum*) | viaticum | corpus ×65 |
| *fomes* (¶ 9 *fomitis mitigatio*) | "the tinder" | corpus ×108 |
| *incorporatio / incorporare* (5) | incorporation / incorporate | Sent. IV ×77 |
| *corpus mysticum* (3) | the mystical body | Sent. IV ×37 |
| *Panem Angelorum manducavit homo* (Ps. 77:25) | "Man ate the bread of Angels" (Douay; corpus "bread of Angels" ×15) | Vol VII scripture rulings |
| *Hoc facite in meam commemorationem* (Luc. 22:19) | **"Do this for a commemoration of me"** | `bon-luc-c22-v14-23` lemma (Douay), binding by ruling 10 |
| *Iudicium sibi manducat et bibit* (I Cor. 11:29) | "eateth and drinketh judgment to himself" (Douay) | corpus mixed (×5 Douay, ×7 modern): follow the Douay base |
| *celebrare / celebratio* (11) | celebrate / celebration (absolute *celebrare* "to celebrate", i.e. Mass) | Sent. IV ×32 |
| *communio* (3) | communion (*sacra communio* "holy communion"); the Mass's *Communio* → Decision 9 | Sent. IV ×25 |
| *immolare* (5) / *oblatio* (2) / *sacrificium* (4) | immolate / oblation / sacrifice | Sent. IV |
| *sacerdos* (6) | priest | — |

### New in this work (each with a recommendation)

| Latin (≈ hits) | ⭐ Recommendation | Why |
|---|---|---|
| ***hostia*** (≈ 11) | **by sense: "host"** for the consecrated species (¶ 2 *in calice quam in hostia*); **"victim"** for the sacrificial offering (¶ 10 *hostias et sacrificia*, *viva et rationabilis hostia*, *illam unam hostiam sui corporis*; ¶ 15 *hostiam placationis*); Ps. 115:17 *sacrificare hostiam laudis* Douay "sacrifice the sacrifice of praise". ¶ 11's prayer → Decision 7 | Sent. IV does both ("host" ×51 for the bread; "victim" ×7, incl. Hugh's *ipsa sacra hostia*) |
| ***probare / probatio*** (title of Cap. I, §§ 1–4) | **"prove" / "proving"**: *proba te ipsum* "prove thyself" (I Cor. 11:28 Douay "let a man prove himself"); *quadruplici sui ipsius probatione* "the fourfold proving of oneself" | the work's spine is the Apostle's *probet*; "examine" is reserved for *examina* in the same sentence |
| ***accedere*** (≈ 20) | **"approach"** (*accedere ad altare / ad mensam*); *psalmi accessus* (n. 2) "the psalms of approach" | one verb throughout keeps *accedere indigne / non accedere* (¶ 9) audible |
| *percipere / perceptio* (4) / *sumere* (3) | **"receive" / "reception"** (*ad eius perceptionem* "to its reception"; *congruam perceptionem Sacramenti*) | `bon-brev-p6-c9` "receiving" |
| *manducare* (5) / *comestio* (≈ 4) | "eat" / **"eating"** (*quam participationem ideo comestionem voco* "I call it eating"; *comestionem corporalem et spiritualem* "bodily and spiritual eating") | Sent. IV "spiritual eating" ×23 |
| *cibatio* (2) / *refectio* (7) | **"feeding" / "refection"** (*sacri corporis cibationem dulcissimam* "the most sweet feeding of the sacred body"; *spiritualis refectio* "spiritual refection") | `bon-brev-p6-c9` "viaticum of refection" (the chapter p. 100 n. 9 cites); corpus "refection" ×92 |
| ***invisceratio*** (2: ¶ 13, ¶ 15) | **"invisceration"**, with a one-line `tr-invisceratio` note (taking the food into one's inward parts) | a rare word carrying the eating image; "assimilation" would lose it |
| *ruminare / ruminatio* (Prologus; Cap. II ¶ 1) | **"ruminate" / "rumination"** | the Prologus's reading-instruction (*non raptim … sed … sollicite ruminare*) frames the whole work |
| *sacrilegi* (¶ 6 *Tales non sunt sacerdotes, sed sacrilegi; non Christiani, sed haeretici*) | **"sacrilegious men"** | keeps the parallel to "not Christians, but heretics" |
| *tepidus / torpor / desidia / negligentia* | tepid / torpor / sloth / negligence | corpus "tepid(ity)" |
| *mensa caelestis convivii* | "the table of the heavenly banquet" | — |
| ***fons luminis*** (¶ 12 *de perenni et vivo fonte luminis*) | → Decision 10 | ruling 86's test: body prose, not a verse quoted |
| *Oratio.* (two headings) | **"Prayer."** in English, Latin as printed | like `Festivitas` → "Feast" (ruling 111) |
| Mass parts and incipits | → Decision 9 | — |

## Proposed manifest (for Wilson's OK)

Unit, under **ruling 3**: the work is **8 printed pp (≈ 7.6 of text)**, so it is **ONE chunk**. This is the first
Vol VIII work ruled whole, and its id form will be the pattern for VII, XII, XV, XXII and App. IV–VI.

| Chunk | Div. | Pages | ¶ | Content | ≈ pp | notes | Boundary at its end |
|---|---|---|---|---|---|---|---|
| `bon-praep` | 1 | 99–106 | prol. (unnumbered); Cap. I opener (unnumbered) + 1–19; Cap. II 1–5 | display stack · `PROLOGUS¹` · Cap. I (§§ 1–4, `Oratio.`) · Cap. II (`Oratio.`) · `Explicit.` | 7.6 | 76 | work end |

- **`paragraphs:`** — two ¶ runs in one chunk: **omit it**, record the runs in Notes (ruling 112, as `bon-fest-c1`).
  ⭐ **J-18 should be generalised** from festivitas (`#fN-n-M`) to any section-scoped run (`#cN-n-M`): this work is
  the second customer, and its inbound citations (*c. 1. n. 8*, *c. I. n. 6*, *c. 1. n. 9*) are by capitulum + n.
  Not owed before any deploy.
- **Frontmatter:** `work: praeparatione-missam`, `division: 1`, `type: opusculum` (the `bon-red` precedent;
  `buildWorkChunkTitle` already returns "Opusculum" for it, no code), no `attribution`.
- **Registry:** `WORKS["praeparatione-missam"]`: book 26, tome 8, `classis: VOL8_CLASSIS_I`, title *Tractatus de
  praeparatione ad Missam*, **initial `A`** (*Ad honorem*), `divisionLabel: "Capitula"`, **`countLabel: "a prologue
  and 2 capitula"`** (commit `5b5554f`'s field: with one division the default would read "1 capitula"), division 1
  *De praeparatione ad Missam*; the meta row (`titleEn`, genre "Treatise", `unit: ["chapter", "chapters"]`).
  Rows as the chunk lands: `KNOWN_TOTALS_VOL8` 99: 4 … 106: 8; the runover ledger (4 gutter lines, no page line);
  the census prefix `bon-praep` (⚠ suffix-less: the census blind-spot class, as `bon-red`). `VOL8_WORKS` gains the
  work at its close (the ruling-130 form).

## Burn estimate (hard stop 6)

Model: ≈ 160K fixed per chunk + ≈ 46K per printed page. **Measured Opusc. IV figures:** `c1` ≈ **444K for ~7.5 pp**
(model said 480K, × 0.93) · `add1` ≈ 300K for ~1.5 pp · `add2` ≈ 244K for ~2.5 pp · build ≈ **0.99M against a
0.95M estimate** (× 1.04: the small chunks overran, the big one underran) · gate ≈ **207K** · scouting ≈ 274K.

| Item | est. | arithmetic |
|---|---|---|
| `bon-praep` | **≈ 470K** | model 160 + 7.6 × 46 = 510K; Opusc. IV `c1` measured 444K for 7.5 pp with 68 notes, here 76 shorter notes and no long interpolations → ≈ 0.45–0.51M |
| registry + `countLabel` + meta row | ≈ 0.02M | inside the chunk build, as Opusc. IV's |
| work-close gate | **≈ 0.15M** | Opusc. IV's gate 207K for 3 chunks / 11 pp; one chunk / 8 pp, plus the *Num. 10* item |
| **total** | **≈ 0.64M (range 0.55–0.72M)** | |

The two-chunk alternative (Decision 2: `c1` 99–105 + `c2` 105–106, ≈ 1.3 pp) adds one fixed cost: `c2` ≈ 220K, `c1`
≈ 450K → build ≈ 0.67M, **≈ 0.84M with the gate**. One Opus agent per chunk, sequential (rulings 17, 46, 76, 106).

## Traps (do not re-derive)

- **`PROLOGUS¹` is anchored** (n. 1 = title + chapter division + variant policy). Opusc. IV's was not; Opusc. VI's
  (p. 107) is.
- **Three ¶ runs + two unnumbered paragraphs:** Prologus unnumbered; Cap. I's opener *Primo, accessurus …*
  unnumbered, then ¶¶ 1–19 **continuous through §§ 1–4**; Cap. II restarts at 1 (1–5). `n. 8` in a citation needs
  its capitulum.
- **The chapter division and all titles are the editors'** (p. 99 n. 1; Vat. had 14 capitula).
- **The announced order and the §§' order differ** (fides/caritas/propositum vs fides/propositum/caritas): p. 99
  n. 3 defends it. Do not reorder.
- **p. 105's running head says `CAP. II.` over Cap. I's end.**
- **p. 105 splits 9 / 1** (Cap. II's ¶ 1 carries n. 10) — inside the chunk, but the heading must go in the right place.
- **⛔ p. 105 n. 8 *Num. 10.* is ¶ 10, not Numbers 10.** Real *Num.* citations sit on pp. 102 and 104.
- **p. 103 n. 4 *pag. 79, n. 29 … nota 6*: a ¶ and a note in one pointer.**
- **¶ 9's « … » *Beda.* is only the quoted sentence**; *Nam cum sacerdos …* is Bonaventure's (n. 2; Prolegomena § 5 b).
- **p. 104 n. 10: codex B ends at Cap. I ¶ 15** — a codex fact, not the work's end.
- **p. 106 *ponitentiae*** (so printed; n. 6's lemma has *poenitentiae*).
- **Two `Oratio.` headings; the prayers are numbered prose (¶ 11, Cap. II ¶ 4), not verse.**
- **Marginalia clipped on both scan edges**; two p. 99 heads unrecoverable.
- **Gutter windows from 0.06 catch the running head.** Start at 0.10.
- **No Additamenta, no attribution label, no Corrigenda row.**

## Plates

- **Extracted this session** (300 dpi, `raw/vision/vol8/`, gitignored, **left in place for the build**): **pp. 100–107**
  (8 files; 2130 × 3317, dpi checked: 300). With the pre-existing p. 99, that is the work's leaves 99–106 plus p. 107.
- Prolegomena PDF 57 (p. LI) rendered at 110 dpi to the session scratch dir only, not the repo. p. 758 read from the
  existing plate.
- Nothing was deleted. Delete pp. 100–106 after the work-close gate (the ruling 44 / 74 / 104 / 131 pattern),
  keeping p. 99 if the reference set wants a work-opening leaf and p. 107 for Opusc. VI's pilot.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build *De praeparatione ad Missam* (1 chunk + gate, ≈ 0.64M tokens, range 0.55–0.72M), one Opus agent,
   sequential?** ⭐ **go**. *Alt:* hold.
2. **Manifest: ONE chunk `bon-praep`, pp. 99–106 (ruling 3)?** ⭐ **one**. *Alt:* two (`c1` 99–105 Prologus + Cap. I,
   `c2` 105–106 Cap. II; ≈ +0.2M; each gets a clean `paragraphs:` without J-18).
3. **Single-chunk id form: suffix-less `bon-praep`, `type: opusculum`, division 1 — the pattern for every later
   one-chunk Vol VIII work?** ⭐ **yes** (`bon-red` precedent; no title code). *Alt:* `bon-praep-c1`.
4. **English title "Treatise on Preparation for Mass", slug `praeparatione-missam`, book id 26, `countLabel` "a
   prologue and 2 capitula"?** ⭐ **yes** (renders the printed *TRACTATUS*; `bon-serm-s3` already says "On
   Preparation for Mass"). *Alt:* "On Preparation for Mass".
5. **No attribution label (genuine, Prolegomena § 5; the d'Ailly codices explained there)?** ⭐ **yes**.
6. **Headings: `Capitulum N.` → "Chapter N.", §§ rendered, `Oratio.` → "Prayer.", plus a `tr-headings` note on
   "Chapter I." saying the two-chapter division (the author's own two parts) and all titles are the editors' (p. 99
   n. 1; ruling 18's form)?** ⭐ **yes**.
7. **Cap. I ¶ 11's prayer *offero tibi hostiam hanc, quam ipse tibi olim obtulit* → "this victim"** (it is the
   offering Christ once made on the cross; the work's sacrificial sites all take "victim"), with "host" kept for the
   species (¶ 2)? ⭐ **victim**. *Alt:* "host".
8. **¶ 12 *cibationem dulcissimam, et vide, quam bonus et suavis est spiritus eius in nobis* (Sap. 12:1 adapted:
   *eius in nobis*, not the Vulgate's *tuus in omnibus*) → ruling 58's same-sentence pair: "most sweet feeding …
   how good and suave his spirit is in us"?** ⭐ **suave** (the quotation is reworded, so no received Douay wording
   is at stake). *Alt:* "sweet" (Douay).
9. **Mass parts and incipits:** keep the printed Latin incipits in italic untranslated (*Quam dilecta*, *Benedixisti*,
   *Inclina*, *Credidi*, *De profundis*, *Summe Sacerdos*, *Memento*, *Qui pridie*), English "the canon", "at the
   *Communion*"; the psalm numbers left to n. 2? ⭐ **yes**. *Alt:* English glosses in brackets.
10. **¶ 12 *de perenni et vivo fonte luminis* → "the perennial and living fount of lumen"** (ruling 86's test: body
    prose, no verse quoted; ruling 94 kept "fount" for *fons*)? ⭐ **lumen**. *Alt:* "fount of light" (the
    pre-ruling Vols II–III form).
11. **New register rows as tabled** (*hostia* by sense; prove/proving; approach; receive/reception; eating;
    feeding/refection; invisceration + `tr-invisceratio`; ruminate; "sacrilegious men"; the reality of the
    Sacrament)? ⭐ **ratify** (provisional until the work-close gate).
12. **J-18 generalised to section-scoped ¶ anchors (`#cN-n-M` as well as `#fN-n-M`), and p. 105 n. 8 *Num. 10*
    carried to the gate as a resolver item?** ⭐ **yes** (queued in the J-list tool job; nothing built now).
13. **Deploy reminder (no answer needed now):** ruling 11's next proposed deploy boundary is after Opusc. X. This
    work's close carries no deploy. Push and deploy stay Wilson's own OKs.
