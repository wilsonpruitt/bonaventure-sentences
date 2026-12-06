# Opusc. XII *Epistola de tribus quaestionibus ad magistrum innominatum*: mini-pilot scouting (2026-12-05)

Ruling 384 closed Opusc. XI; Opusc. XII needs its own mini-pilot and its own "which model, and go?". This is scouting
only. No chunk was built or edited, and no registry or site code was touched. Facts are labelled **PLATE** (read on
the 300 dpi leaf; whole leaves at ≈ 0.8×), **TEXT LAYER** (`raw/doctorisseraphic08bona_djvu.txt`, band **L68122 →
L69012**, ≈ 5.6K words apparatus included; a prediction only), or **PRED**. The format follows
`regimine-animae-pilot-scouting.md`, sized for a six-page work.

## Identity

- **Display heading (PLATE p. 331):** `OPUSCULUM XII.` / **`EPISTOLA DE TRIBUS QUAESTIONIBUS`** / **`AD MAGISTRUM
  INNOMINATUM¹`**, ornamental rule, white space, then the two-column body: ¶ 1 *Innominato magistro spiritum
  intelligentiae et veritatis²! Proponis, carissime, …*. ⭐ **The anchor is on the third display line** (n. 1, the
  editors' scholion). No `PROLOGUS`, no capitulum heading, no half-title, no running head on p. 331.
- **The verdict (Prolegomena C. II § 2, p. LXVIII = PDF 74, PLATE; the codex list runs onto p. LXIX = PDF 75, TEXT
  LAYER L8722–8945):**
  - **Genuine, beyond question:** *Superfluum est quaestionem instituere, num hoc opusculum … sit legitimum
    Bonaventurae scriptum.* No scholar ever doubted it, not even Oudin; of **30 codices** only 4 lack the author's
    name and 26 name Bonaventure explicitly.
  - **The occasion** is given in the letter itself and in **p. 331 n. 1**.
  - ⚠ **A correction printed in the Prolegomena, not on p. 758:** *cfr. pag. 332, nota 1, in qua tamen corrigenda sunt
    verba lineae 8, quod cod. L sit « omnium aliorum antiquior », quia revera est saeculi XV.* **"pag. 332" is a
    misprint for p. 331** (PLATE: p. 332 n. 1 is *Epist. II. Tim. 2, 7*; p. 331 n. 1 line 8 reads *Epistolae exhibemus
    ad calcem ex cod. L omnium aliorum anti-*, line 9 *quiore, cuius aetas ascendit usque ad finem saeculi XIII*; the
    same § ends with the right reference, *cfr. pag. 331, nota 1. in fine*). The elenchus agrees: cod. L = Paris,
    Mazarine 1129, *membr. in 4. saec. XV*. → Decision 5.
  - Also flagged by the Prolegomena: *notatu dignum est id quod pag. 336, nota 6. ex illo codice exscriptum est*
    (cod. L's closing addition). → Decision 6.
  - **Codices: 30** (14 collated, sigla A–O without J: Wolfenbüttel = A, Florence Laur. Plut. XXVII = B, Laur. Plut.
    XXXI = C, Munich Reg. 8090 = D, Munich 23446 = E, Munich 23595 = F, Trier = G, Rome Borghese = H, Rome S.
    Isidoro ×4 = I M N O, Assisi = K, Paris Mazarine = L; 16 not collated). The apparatus also cites **cod. P**
    (Wrocław, uncollated n. 29, the source of n. 1's rubric).
  - **No attribution label; no Additamenta in the body.**
- **Title tradition (Prolegomena rubrics, TEXT LAYER):** *Responsiva super quibusdam articulis regule* (K); *ad
  magistrum innominatum* (G); *de declaratione quorundam articulorum regule* (B); *contra quosdam regulae detractores*
  (D, A); *quam misit cuidam magistro super dubiis motis ab ipso in Regula* (F, N, Barberini); *ad quendam magistrum
  Parisiensem epistola* (L); *super tribus punctis Regule* (I, O); explicits *eliminatio errorum magistri … contra
  Regulam beati Francisci* (A B D E and five uncollated); one Jena copy *ad magistrum Guillerrimum (sic) de sancto
  Amore* (uncollated n. 20). The printed title has no note saying the editors chose it.
- Proposed:
  - slug **`tribus-quaestionibus`**
  - id **`bon-trib`** (single chunk, ruling 135, suffix-less). Unused (grep of `vol*/`, `site/scripts`, `tools`,
    `manual-review`: nothing); no existing id starts with `bon-trib` (the *De triplici via* ids are `bon-trip…`, which
    `bon-trib` does not prefix, nor the reverse). ⛔ **Not `bon-epist`**: Opusc. XV, XIX, XXII and App. VI are also
    letters.
  - **book id 33** (`build-content.mjs` WORKS ends at 32 `apologia-pauperum`, L2121)
  - English title **"Letter on Three Questions to an Unnamed Master"** (Decision 3)

## Structure (PLATE pp. 331–336 read whole)

**ONE ¶ RUN, ¶¶ 1–13, no headings of any kind.** The structure is the three *dubitationes* answered in order, visible
in the marginalia and the codices' rubrics (apparatus only):

| ¶ | Pages | Content |
|---|---|---|
| 1 | 331 | salutation *Innominato magistro …*; the three doubts: poverty (money *per interpositam personam*, books, houses), manual labour, the friars' study and the name *magister* (Matt. 23:8); the scruple planted by "certain men" |
| 2 | 331–332 | *Incipit responsio*: where the two agree and disagree |
| 3–5 | 332 | money: alms through the *n*-th hand; the money stays the giver's (*primi domini*); Gregory IX *Quo elongati* on the *nuntius* |
| 6–7 | 332–333 | books and utensils: use granted, appropriation forbidden; the cardinal protector; the father's Bible |
| 8 | 333–334 | houses: the site the donors', the buildings the builders' (*cedit solo*); *advenas et peregrinos* (I Pet. 2:11) is not vagrancy (Ecclus. 29:31) |
| 9 | 334 | manual labour: neither precept nor counsel; *quibus dedit Dominus gratiam laborandi*; Francis never earned twelve pence by it |
| 10–11 | 334–335 | the chair and the name *magister*: study forbidden to the unlettered, not the lettered; Francis and the leaves of the New Testament; Paul *magister gentium*; Alexander of Hales |
| 12 | 335–336 | the *philosophantes*: curiosities condemned, philosophy's use (Augustine's *Confessions*, *De Genesi ad litteram*, *De Trinitate*, *De civitate Dei*, *De doctrina christiana*: the spoils of Egypt) |
| 13 | 336 | exhortation not to draw back; the Church began with fishermen; *Vale in Domino. Amen.* |

- **Letter form, but only at the ends:** the salutation (*Innominato magistro spiritum intelligentiae et veritatis!*)
  is the first sentence of ¶ 1, run in, not a display line; the close is *Vale in Domino. Amen.* then **`Exᴘʟɪᴄɪᴛ
  Eᴘɪsᴛᴏʟᴀ ᴅᴇ ᴛʀɪʙᴜs ǫᴜᴀᴇsᴛɪᴏɴɪʙᴜs.`** (small caps, centred) and an ornamental rule. Vocatives *carissime* (¶¶ 1,
  13), *amice carissime* (¶ 12).
- **No verse, no liturgical display.** Scripture and the Rule are quoted in italic or in guillemets in the prose.
- **Codex rubrics recorded only in the apparatus** (A, B, D, E, M, O, P: *De libris*, *De labore manuum*, *Secundus
  articulus*, *Solutio tertii dubii*, *De curiositate Fratrum* …). Not headings.
- **Marginalia (≈ 22; clipped on both sides, ruling 125's bracket form, read each at 1×):** p. 331 L `[Occ]asio hoc
  [sc]ribendi.` · `[D]ubitatio prima.` · `Secunda.`; R `Tertia.` · `Notandum.` · `Incipit responsio.`; p. 332 L `In
  quo consentiant et dissentiant.` · `Primo, de receptione pecuniae et paupertate.`; R `Obiectio …` (clipped) ·
  `Confirm[atu]r auctor[itate] Papae` · `De lib[ris] et utensil[ibus].`; p. 333 L `[…] rerum […], [p]roprietas […]`
  (clipped, three lines) · `[Obiec]tio sol[vi]tur.`; R `Specialiter de domibus agitur.` · `Alia difficultas
  solvitur.`; p. 334 L `Secundo, de labore manuum.` · `Notandum.`; R `Notand[um].` · `Terti[o, de] magist[erio et]
  studio` · `Notand[um].`; p. 335 L four clipped lines beside ¶ 11 · `[De] studio [phil]osophiae.`; R `Notandum.` ·
  `Utilitas philosophiae.`; p. 336 L `Hortatio ad illum magistrum non se retrahendi.`
- **Running heads** `OPUSCULUM XII. EPISTOLA DE TRIBUS QUAESTIONIBUS.` on 332–336. No sheet signature seen on 331–336
  (p. 337's foot carries `S. Bonav. — Tom. VIII.` / `43`).

## The work's END (fixed positively on the plate)

- **p. 336 (PLATE):** ¶ 13 ends ~0.30 down the right column, *… et si te vocaverit, non recuses⁶. Vale in Domino.
  Amen.*, then the centred small-caps **Explicit** at ~0.34 across the measure; the register (6 notes, n. 6 long)
  fills ~0.38–0.80; an ornamental rule at ~0.89 closes the leaf. No editors' statement.
- **p. 337 (PLATE):** `OPUSCULUM XIII.` / `DETERMINATIONES QUAESTIONUM` / `CIRCA REGULAM FRATRUM MINORUM` / `PARS I¹.`,
  then `PROLOGUS.` on a fresh leaf. Opusc. XIII's own pilot.
- **Work = pp. 331–336**, ≈ 5.3 pp of text (p. 331's upper ≈ 30 % is the display stack). The sheet's row (331–336,
  6 pp, 5.6K words, "one letter") is right.

## Unit boundaries and forwarding

One chunk; nothing forwarded or inherited (p. 331 opens on a fresh leaf after the Apologia's p. 330, p. 337 opens
Opusc. XIII).
- **One page-crossing runover:** **p. 332 n. 13** (Rule c. 9 + Nicholas III *Exiit qui seminat* a. 2 n. 6, ending
  *Sed constans est, quod haec prae-*) → the head of p. 333's left footer (*supponunt scientiam, … post Regula
  omittunt alia.*). p. 333's own n. 1 follows it.
- **Gutter runovers (PLATE, 0.8×; confirm at 1×):** p. 331 n. 1 (the scholion, L → R) · p. 332 n. 9 (*Quo
  elongati*) · p. 333 n. 7 · p. 334 n. 6 · p. 335 n. 8 · p. 336 n. 6 (cod. L's addition, L → R).
- Ledger lines (PRED): `bon-trib	p.331 n.1:gutter`, `p.332 n.9:gutter`, `p.332 n.13:page`, `p.333 n.7:gutter`,
  `p.334 n.6:gutter`, `p.335 n.8:gutter`, `p.336 n.6:gutter`.

## Apparatus

- **Counted on all six leaves (PLATE):** p. 331 **6** · p. 332 **13** · p. 333 **13** · p. 334 **11** · p. 335 **12**
  · p. 336 **6** = **61** (`KNOWN_TOTALS_VOL8` 331: 6, 332: 13, 333: 13, 334: 11, 335: 12, 336: 6).
- **Anchored heading:** p. 331 n. 1 on `INNOMINATUM` (long: cod. P's rubric — *per dominum Bonaventuram tunc degentem
  Parisius … transmissa cuidam in artibus liberalibus magistro, averso ab Ordine per quosdam aemulos alterius Ordinis
  Religiosos*; the cod. L addition *sine dubio genuinum*, suppressed when the letter was published; the master was
  already inclined to the Order; the codices' unusual mass of variants, mostly omitted). Render in full.
- **Notes carrying text, not variants (render in full):** p. 331 n. 1; p. 332 n. 9 (*Quo elongati* quoted at length)
  and n. 13 (Nicholas III, running over the page); p. 333 n. 10 (Digest XLI. 1 with the Gloss); p. 335 n. 1 (Francis's
  Testament), nn. 10–12 (the Augustine loci); **p. 336 n. 6: cod. L's closing addition, ≈ 330 words** (*Singulas
  rationes tuas … non pertractavi … quendam parietem dealbatum [cfr. Act. 23, 3.] … Minister Angliae a Magistro
  Ordinis quaesivit … Vale in Christo. Amen. Epistolae Bonaventurae declaratoriae quorundam articulorum Regulae
  Minorum finis. Deo gratias.*), then the editors' gloss **_Titulus_ Magister _datur Generali Praedicatorum_** and A B
  E's explicit (Bonaventure *qui tunc rexit Parisius … Minister generalis septimus … XVIII annis … cardinalis
  episcopus*). → Decision 6.
- **Cross-references (all PRED targets, by page):** *supra pag. 292, nota 1* (`bon-apol-c9`), *pag. 312, nota 3*
  (`bon-apol-c11`), *pag. 314, nota 9* (`bon-apol-c11`), *pag. 320, nota 5* (`bon-apol-c12-a`), *pag. 321, nota 6*
  (`bon-apol-c12-a`), *Opusc. XI. Apologia pauperum, c. 7. seqq.* (`bon-apol-c7-a`), p. 333 n. 4 *Apologia pauperum,
  c. 11. n. 6* (plate reads `c. 11.`; text layer `c. II.`: confirm at 1×; `bon-apol-c11`), **p. 335 n. 8 *supra Opusc.
  V. de Praeparatione ad Missam, c. 1. n. 8*** (`bon-praep`: **J-18's inbound case**, ruling 153), p. 335 n. 1 *Bonav.,
  Legenda S. Francisci, c. 11* (**a forward reference: the *Legenda maior* is not built**), p. 335 n. 10 *II. Sent. d.
  7. p. II. a. 2. q. 1.* and *d. 18. a. 1. q. 2.*; **self-references** p. 334 n. 10 *supra pag. 331, nota 6* and p.
  336 n. 6 *supra pag. 331, notam 1* (J-17's *nota / notam* class; `tom8:p331` should bind to `bon-trib` itself).
- **Inbound (grep `vol*/`):** none to the letter itself; it is the citing side of `bon-praep`'s recorded inbound.
- **Gutters (`tools/gutter-profile.py`, python3.11, window 0.15–0.60; p. 331 from 0.40):** p. 331 **967** · p. 332
  **1142** · p. 333 **951** · p. 334 **1160** · p. 335 **949** · p. 336 **1175** (band only 27 px: the window crosses
  the Explicit; re-profile 0.40–0.75 at the build). The others are 51–56 px bands with a 5–11 px centre-rule island,
  the leaf's normal.

## Corrigenda

- **p. 758 (PLATE, read at full size this session): NO row for pp. 331–336** (the rows run … 300 nota 8 · **338**
  nota 12 …). The earlier reduced-scale list stands for this range.
- **The Prolegomena correction (p. LXVIII) to p. 331 n. 1, line 8:** see Identity. It names the words to correct but
  gives no replacement wording. → Decision 5.

## "(so printed)" sites

- None confirmed at 0.8×. TEXT LAYER noise (*Dorainus*, *iramo*, *hbris*, *ianiant*) is scan error: the plate reads
  *Dominus*, *immo*, *libris*, ***laniant***. The builder reads every word at 1× as usual.

## Register (rulings 359, 360, 365–374 bind the Opusc. XI rows here)

Counts are TEXT LAYER over the band, approximate.

### Governed (no question for Wilson)

| Latin (≈ hits) | Rendering | Authority |
|---|---|---|
| *dominium* (¶ 3 *in eius dominium*; ¶ 8 *locorum et domorum dominio*, quoting *Quo elongati*) | **ownership** (property sense, against *usus*) | ruling 365 (a) |
| *dominus* (the giver, *primi domini*, *domini* ¶¶ 3–4; *dominos assignare* ¶ 1) | **owner** | ruling 365's *domini* class; *dominus Papa* "the lord Pope" |
| *proprietas* (¶¶ 2, 6, 7 ×2) incl. ¶ 2 *proprietates librorum atque domorum* | **ownership** ("the ownership of books and of houses") | rulings 365–366 |
| *usus* / *appropriare*, *appropriatio* | use / appropriate, appropriation | ruling 374 (Opusc. XI rows) |
| *per se vel per interpositam personam* (Rule c. 4) | "by themselves or by an interposed person" | the Apologia's English for the same Rule text |
| *Fratres* | the Friars | Opusc. XI (22 × "the Friars") |
| *eleemosyna* | alms | — |
| *otium / otiosus* (¶ 9) | idleness / idle | ruling 42 |
| *dulciora* (¶ 9) | sweeter | rulings 34, 58 (no *suavis* in the ¶) |
| *intelligentia* (¶ 1 *spiritum intelligentiae et veritatis*; ¶ 12 *ad intelligentiam veritatis*) | understanding | ruling 374 (vi) |
| *status* (¶¶ 1, 2, 13) | state | ruling 374 (iii) |
| *officium* (¶¶ 9, 11) | office | ruling 369 |
| Scripture: I Pet. 2:11, Ecclus. 29:31, II Tim. 2:7, 4:1, Matt. 23:8, 25:26, 5:19, 5:3, I Cor. 3:18, 7:24, II Tim. 1:11, Rom. 10:2, 12:3, 14:5, Lev. 11:3 | Douay, leaning to Quaracchi's word where it differs, disclosed in Notes | ruling 378 |

### New in this work (each with a recommendation)

| Latin (≈ hits) | ⭐ Recommendation | Why |
|---|---|---|
| ***magister / magisterium*** (¶¶ 1, 10–11, n. 6) | **master / the mastership** (*in magisterio pompam* "pomp in the mastership"); *magister gentium* (II Tim. 1:11) Douay "teacher of the Gentiles" kept, with the Latin's *magister* noted | the third doubt turns on the *name*; Decision 8 |
| *Magister Ordinis* (p. 336 n. 6) + the editors' gloss *Titulus Magister datur Generali Praedicatorum* | **"the Master of the Order"**, the gloss rendered "The title *Magister* is given to the General of the Preachers" | Decision 8 |
| *Minister Angliae*; *Minister generalis* | the Minister of England; the Minister General | Franciscan offices |
| *cathedra* (¶ 10 *ascendentibus cathedram*) | the chair | — |
| *doctor* (¶ 10 *doctores sacrae Scripturae*, *nomen doctoris*) | doctor | kept apart from *magister* |
| *philosophantes* (¶ 12) | **those who philosophize** | — |
| *curiositas / curiosus* vs *studiosus* (¶ 12) | curiosity / curious vs studious | the ¶'s pun |
| *scrupulus / conscientia* (¶ 1, and *conscientia Fratrum* ×4 "Certus sum, quod haec est conscientia Fratrum") | scruple / conscience | the refrain is kept word for word |
| *nuntius* (¶ 5, *Quo elongati*) | messenger | — |
| *numismatum percussores* (¶ 1) | **coiners of money** | — |
| *lectitant, scriptitant* (¶ 1) | "read and read again, write and write again" (frequentatives) | — |
| *laniant, dissipant et aedificant* (¶ 1) | tear, scatter and build | — |
| *cedit solo* (¶ 8; Digest XLI. 1 in n. 10) | **"yields to the soil"**, one `## Notes` line on the Roman-law maxim | Decision 9 |
| *ruminare tanquam munda animalia* (¶ 11; Lev. 11:3) | chew the cud like clean animals | — |
| *zelus secundum scientiam* (¶ 12; Rom. 10:2) | zeal according to knowledge | Douay |
| *grana / paleae / triticum* (¶ 12) | grains / chaff / wheat | — |
| *Vale in Domino. Amen.* / *Vale in Christo* (n. 6) | Farewell in the Lord. Amen. / Farewell in Christ | — |
| *carissime / amice carissime* | dearest one / dearest friend | — |
| *Exᴘʟɪᴄɪᴛ Epistola de tribus quaestionibus.* | "Here ends the Letter on Three Questions." | `bon-regim` precedent |

## Proposed manifest (for Wilson's OK)

Under **ruling 3** (≤ 8 pp → ONE chunk) and **ruling 135** (suffix-less id, `type: opusculum`, division 1):

| Chunk | Div. | Pages | ¶ | Content | ≈ pp | notes | Boundary at its end |
|---|---|---|---|---|---|---|---|
| `bon-trib` | 1 | 331–336 | 1–13 | display stack (n. 1 anchored) · ¶¶ 1–13 · Explicit | 5.3 | 61 | work end |

- **`paragraphs: "1-13"`** (one run; the `bon-regim` form).
- **Frontmatter:** `work: tribus-quaestionibus`, `division: 1`, `type: opusculum`, no `attribution`.
- **Registry:** `WORKS["tribus-quaestionibus"]`: book 33, tome 8, `classis: VOL8_CLASSIS_II`, title *Epistola de
  tribus quaestionibus ad magistrum innominatum*, **initial `I`** (*Innominato*), division 1. **No `countLabel`**
  (card reads "One text"). Meta row: `titleEn`, genre **"Letter"**, `unit: ["text", "texts"]`. Rows as the chunk
  lands: `KNOWN_TOTALS_VOL8`, the ledger lines, the census prefix `bon-trib`. `VOL8_WORKS` gains the work at its close.

## Burn estimate (hard stop 6)

Measured: `bon-praep` (one chunk, 8 pp, 76 notes) ≈ 0.36M; Opusc. XI with Sonnet ≈ 0.5–0.8M per 6–8-page chunk
(ruling 385: not measured per chunk, wall-clock only); work-close gates ≈ 0.15–0.25M; applying rulings ≈ 0.08–0.17M.

| Item | est. | range | arithmetic |
|---|---|---|---|
| `bon-trib` + registry rows | **≈ 0.42M** | 0.34–0.52M | 5.3 pp / 61 notes, three long text-notes (p. 331 n. 1, p. 332 nn. 9 + 13, p. 336 n. 6) |
| work-close gate | **≈ 0.17M** | 0.13–0.22M | one chunk, one ¶ run |
| applying its rulings | **≈ 0.09M** | 0.06–0.13M | short docket + the `VOL8_WORKS` commit |
| **total** | **≈ 0.68M** | **0.53–0.87M** | |

One agent per step, sequential. ⭐ **Sonnet** for all three (the Opusc. XI choice, ruling 361; the gate caught that
work's register drifts, and this letter is governed almost wholly by Opusc. XI's rows).

## Traps (do not re-derive)

- **The anchor is on `AD MAGISTRUM INNOMINATUM¹`**, the third display line; the salutation is body ¶ 1, run in.
- **The Prolegomena's "pag. 332, nota 1" means p. 331 n. 1.** Line 8 is *… ex cod. L omnium aliorum anti-*.
- **p. 336 n. 6 is cod. L's genuine closing addition** (≈ 330 words) and A B E's explicit, not a variant list.
- **p. 332 n. 13 runs over the page** into p. 333's footer head; six gutter runovers.
- ***Magister Ordinis* in n. 6 is the Dominican Master General** (the editors say so); *Minister Angliae* the English
  Franciscan provincial. Do not name either.
- **The unnamed master stays unnamed.** One uncollated Jena copy titles it *ad magistrum Guillerrimum (sic) de sancto
  Amore*; the editors do not adopt it. No name in the title or the English.
- **p. 333 n. 4: `c. 11.` on the plate** (text layer `c. II.`).
- **p. 335 n. 8 → `bon-praep` c. 1 n. 8** is J-18's recorded inbound; p. 335 n. 1 *Legenda S. Francisci c. 11* is
  forward (unbuilt).
- **The A B D E M O P rubrics are apparatus, not headings.**
- **p. 336's gutter window must avoid the Explicit line.**

## Plates

- **Extracted this session** (300 dpi, `raw/vision/vol8/`, gitignored, **left in place for the build**): **pp.
  331–337**. p. 330 pre-existed; p. 758 read from the existing plate at full size.
- Prolegomena PDF 74–75 (pp. LXVIII–LXIX) rendered at 110 dpi to the session scratch dir only, not the repo.
- Nothing was deleted. After the work-close gate, pp. 331–336 can go (the ruling 382 pattern); keep p. 337 for Opusc.
  XIII's pilot.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build Opusc. XII (1 chunk + work-close gate + applying its rulings, ≈ 0.68M tokens, range 0.53–0.87M),
   one Sonnet agent per step, sequential?** ⭐ **Sonnet go**. *Alt:* Opus go (≈ same tokens, higher price); hold.
2. **Manifest: ONE chunk `bon-trib`, pp. 331–336, ¶¶ 1–13, `paragraphs: "1-13"` (rulings 3, 135)?** ⭐ **yes**.
3. **English title "Letter on Three Questions to an Unnamed Master", slug `tribus-quaestionibus`, book id 33, NO
   `countLabel` ("One text"), genre "Letter", unit "text"?** ⭐ **yes**. *Alt:* "Letter to an Unnamed Master on Three
   Questions".
4. **No attribution label (genuine beyond question, Prolegomena § 2); the master unnamed everywhere?** ⭐ **yes**.
5. **The Prolegomena correction to p. 331 n. 1: translate the note as printed, plus a `tr-corrigenda-p331` note that
   quotes the Prolegomena sentence, says cod. L is 15th-century (elenchus n. 8), and records that the Prolegomena
   print "pag. 332" for p. 331; no emendation of the Latin (no replacement words are given)?** ⭐ **yes**. *Alt:*
   bracket the correction into the English of n. 1.
6. **p. 336 n. 6 (cod. L's genuine closing addition, ≈ 330 words, + A B E's explicit): render in full in the
   apparatus where the editors put it, with one `## Notes` line pointing to it from the Explicit; not promoted to the
   body?** ⭐ **yes**. *Alt:* also show it after the Explicit as a labelled "Addition in codex L" section.
7. **The Opusc. XI rows bind (rulings 365–374): *dominium* "ownership" (both sites are property sense), *dominus*
   "owner", *proprietas* "ownership" incl. ¶ 2's plural, *interposita persona* "interposed person", *Fratres* "the
   Friars"?** ⭐ **yes**.
8. ***magister* "master" / *magisterium* "the mastership"; *Magister Ordinis* (n. 6) "the Master of the Order" with the
   editors' gloss rendered; II Tim. 1:11 Douay "teacher of the Gentiles" with a Notes line on *magister*?** ⭐ **yes**.
   *Alt:* "master of the Gentiles" (leans to the Latin, since the ¶ argues from the word).
9. ***cedit solo* → "yields to the soil"**, with one `## Notes` line on the Roman-law maxim (Digest XLI. 1, n. 10)?
   ⭐ **yes**. *Alt:* "goes with the land".
10. **New register rows as tabled** (*philosophantes*, *curiosus / studiosus*, *conscientia Fratrum* refrain,
    *numismatum percussores*, frequentatives, *Vale*, the Explicit), provisional until the gate? ⭐ **ratify**.
11. **Deploy reminder (no answer needed now):** the letter's close carries a push and a deploy only on Wilson's
    separate OKs; at 6 pages it could ride with Opusc. XIII's close instead (the ≤ 1–2 deploys per project per day
    rule).
