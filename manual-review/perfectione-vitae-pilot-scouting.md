# Opusc. VI *De perfectione vitae ad Sorores*: mini-pilot scouting (2026-11-30)

Vol VIII ruling 157 requires this pilot and its own "which model, and go?". This is scouting only. No chunk was
built or edited, and no registry or site code was touched. Facts are labelled **PLATE** (read on the 300 dpi leaf;
all 22 leaves pp. 107–128 read whole at 0.45×, which is enough to count notes, headings, anchors and runovers; it is
not a proofing pass), **TEXT LAYER** (`raw/doctorisseraphic08bona_djvu.txt`, band **L33190 → L36330**, ≈ 19.5K
words apparatus included; a prediction only), or **PRED**. The format follows `praeparatione-missam-pilot-scouting.md`.

## Identity

- **Display heading (PLATE p. 107):** `OPUSCULUM VI.` / **`DE PERFECTIONE VITAE`** / `AD SORORES`, an ornamental
  rule, white space, then full-measure **`PROLOGUS¹.`** ⭐ **`PROLOGUS` CARRIES AN ANCHOR** (as Opusc. I and V; not
  Opusc. IV): p. 107 n. 1 gives only the codices' prologue rubrics (*Incipit prologus in tractatum Bonaventurae de
  profectu vitae religiosae* B C; *Sequitur prologus in opusculum … de profectu vitae ad sorores suas* E). Unlike
  Opusc. V's n. 1 it says **nothing about the chapter division**. Nothing else in the stack is anchored.
- **The verdict (Prolegomena C. I § 6, pp. LVII–LIX = PDF 63–65; PLATE PDF 63 at 90 dpi for the § heading and
  § 6 a–c; codex list TEXT LAYER L7203–7470):**
  - **The work is genuine.** The author declares himself a Friar Minor (*Pater noster beatus Franciscus*, c. 2 n. 1;
    c. 3 n. 7); style and character say Bonaventure; even Oudin concedes it (*nihil … quod Bonaventura indignum
    sit*); the Venetian editors, Sbaralea and Bonelli agree. **24 codices: none names another author; all but 6
    anonymous name Bonaventure.** First edition Strasbourg 1495.
  - **§ 6 b — the addressee and the *mater* emendation.** The work is written to **one abbess of the Order of
    St Clare** (*ut passim in textu indicatur*). The editors keep *ad Sorores* in the title because the author
    sometimes addresses the sisters in the plural and the editions have it so. ⛔ **In the text, where the author
    addresses the abbess, the editors substitute *mater* for *soror*** (*rationibus moti, quas pag. 107, nota 7
    retulimus*). p. 107 n. 7 (PLATE): Du Cange *Mater, abbatissa*; codd. B C use *mater* throughout, often *F D* [*F D* on the plate; corrected at the gate, ruling 178],
    even Vat. at c. 6 n. 11; *Praedictos codd. sequemur substituendo mater pro soror.* So every *mater* in the
    address is an editorial choice between codex readings, documented in the apparatus (see p. 112 n. 4 *Consulo
    ergo tibi, o praedilecta soror [cfr. supra pag. 107, nota 7.]*).
  - **§ 6 c — the editors' own hypothesis:** the abbess was **Bl. Isabella of France** (sister of St Louis,
    1225–1270, foundress of Longchamp under a Rule of St Clare mitigated by Bonaventure). They argue it from the
    title *mater* in her Life and from c. 4 n. 4's rebuke *Audi, verbosa famula* (an abbess with serving-women),
    and say plainly that no one before them has asserted it. Against Sbaralea/Bonelli, who gave Opusc. VII to her.
  - **The work takes no attribution label. There are no Additamenta.**
- **Title tradition (TEXT LAYER, codex list):** *De perfectione vitae ad Sorores (suas)* (A, E, Vat. 7563); **_de
  profectu vitae religiosae_** (the commonest: C, Salzburg, Liegnitz, Melk, ten Vienna codd., often *ad quandam
  Sanctimonialem*); ***de cognitione sui ipsius*** (Olomouc, Prague chapter, Vienna 4308 — Cap. I's title taken
  for the whole); *de forma perfectionis Religiosorum* (Vienna 1399); *ad sorores de humilitate, de cognitione
  etc.* (Vienna 3939). Collated: A (Munich 11923), B (Salzburg St Peter b. VIII. 17), C (Prague Univ. XII. B. 16),
  D (Prague chapter B. LXXIX), E (Paris Mazarine 902), F (Prague chapter A. LXXIX); *B C D F … meliorem praebent*.
- **Inbound citations (TEXT LAYER, outside the band): ≈ 15 in the rest of Vol VIII**, all in the form *supra Opusc.
  VI. de Perfectione vitae ad sorores, c. N. n. M.* (c. 3 n. 2 at L41527; c. 6 n. 5 ×3; c. 2 n. 2; c. 6 n. 11;
  c. 7 n. 2; c. 5 n. 2; c. 8 n. 3; bare c. 8 ×2 …), plus the Prolegomena's *c. 2. n. 1*, *c. 3. n. 7*, *c. 4. n. 4*,
  *c. 6. n. 11* and one *de Perfectione ad Sorores* (L15537). **The citation unit is capitulum + ¶, confirmed
  (PLATE: c. 2 n. 1 is p. 110 ¶ 1, *Hac humilitate, qua apud se ipsum viluit Pater noster beatus Franciscus*).**
  The built corpus (vols 1–8) cites it nowhere (grep; the four "perfectione vitae" hits are other works or prose).
- **⛔ The title clash.** *De perfectione evangelica* is Vol V work 4: slug `perfectione-evangelica`, chunk prefix
  `bon-qpe-`, book 10, and a resolver row in `tools/scripture-books.json` keyed **"de Perf. evang."** with the
  (stale) pattern `bon-perf-q{q}`. Proposed (Decision 4):
  - slug **`perfectione-vitae-sorores`** (the third word removes any "perfectione-…" ambiguity in URLs, logs and
    greps; *ad Sorores* is how Vol VIII itself cites the work). *Alt:* `perfectione-vitae`.
  - id prefix **`bon-pvs-`** — not `bon-perf-` (the resolver pattern), not `bon-pe`/`bon-qpe` (Vol V), not
    `bon-sor-` (one letter from `bon-sol-`), not `bon-vit-` (*Vitis mystica*, Opusc. X, is coming). Unused (grep of
    `vol*/`, `site/scripts`, `tools`, `manual-review`: nothing).
  - **book id 27** (`build-content.mjs`: 22 `triplici-via` L1467, 23 L1534, 24 L1591, 25 L1673, 26
    `praeparatione-missam` L1718).
  - English title **"On the Perfection of Life, to the Sisters"** — "Life" and "to the Sisters" both absent from
    Vol V's "Disputed Questions on Evangelical Perfection".

## Structure (PLATE pp. 107–127 read whole)

**NINE ¶ RUNS: Prologus ¶¶ 1–2, then each capitulum restarts at 1.** The editors' and the volume's own citations
(*c. N. n. M*) depend on it.

| Unit (heading as printed) | Pages | ¶ | ≈ pp of text | notes | Content |
|---|---|---|---|---|---|
| `PROLOGUS¹.` (full measure, anchored) | 107–108 | 1–2 | 0.8 | 8 | ¶ 1 *Beatus homo, quem tu erudieris* (Ps. 93:12); ¶ 2 the letter frame (*Tu itaque, Deo devota, dilecta mihi, reverenda mater⁷, rogasti me …*); then **unnumbered**: *Ut autem facilius possis invenire quod quaeris, ideo singulorum capitulorum praemisi titulos.* + the eight-line table (*Et primo agitur de vera sui ipsius cognitione. Secundo …*), set in p. 108's right column |
| `Cᴀᴘɪᴛᴜʟᴜᴍ I.` *De vera sui ipsius cognitione.* | 108–109 | 1–6 | 1.6 | 20 | the three roots (negligence, concupiscence, malice), each triple |
| `Cᴀᴘɪᴛᴜʟᴜᴍ II.` *De vera humilitate.* | 110–112 | 1–8 | 2.5 | 28 | the three paths (*consideratio Dei, rememoratio Christi, circumspectio tui*); ¶ 6 *Discite … o virgines sacratae* |
| `Cᴀᴘɪᴛᴜʟᴜᴍ III.` *De perfecta paupertate.* | 112–115 | 1–10 | 2.65 | 28 | two motives (*divinum exemplum*, *divinum promissum*); ¶ 2 has an unnumbered sub-paragraph *Primum, dico …*; ¶ 10 ends in a **prayer to Christ closing *Amen.*** |
| `Cᴀᴘɪᴛᴜʟᴜᴍ IV.` *De silentio et taciturnitate.* | 115–117 | 1–5 | 1.5 | 19 | ¶ 2 Mary's seven words; ¶ 3 the *Theutonia* argument; ¶ 4 *Audi, verbosa famula* |
| `Cᴀᴘɪᴛᴜʟᴜᴍ V.` *De studio orationis.* | 117–120 | 1–10 | 2.9 | 32 | three requisites; ¶¶ 6–9 Richard of St Victor's three causes of *alienatio mentis* |
| `Cᴀᴘɪᴛᴜʟᴜᴍ VI.` *De passionis Christi memoria.* | 120–124 | 1–11 | 3.5 | 40 | the four qualities of the Passion (*ignominiosissima, acerbissima, generalissima, diuturnissima*); ¶ 11 the exemplum from the *Chronica XXIV Generalium* |
| `Cᴀᴘɪᴛᴜʟᴜᴍ VII.` *De perfecta Dei caritate.* | 124–125 | 1–4 | 0.95 | 11 | *ex toto corde / tota anima / tota mente* |
| `Cᴀᴘɪᴛᴜʟᴜᴍ VIII.` *De finali perseverantia.* | 125–127 | 1–8 | 1.65 | 18 | the threefold good prepared (servant, food, company); ¶¶ 6–8 Anselm, *Proslogion* 24–26, adapted (*mater mea … virgo beata*); doxology *Amen.* |

- **⭐ THE CHAPTER TITLES ARE THE AUTHOR'S, BY HIS OWN WORD (PLATE p. 108):** *ideo singulorum capitulorum praemisi
  titulos*, followed by the table, in the Prologus itself. **All eight in-place subtitles agree word for word with
  the table** (checked on the plate). No note on any heading or on the table; p. 107 n. 1 is silent on the division;
  Vienna 4308 is described as *plurium capitulorum, quorum quodlibet est tituli specialis* (TEXT LAYER). **This is
  Opusc. II–IV's case, not I's or V's: no `tr-headings` note** (rulings 51, 82, 111 against 18, 138). Only the
  `Capitulum N.` numerals are setting.
- **The table is transmitted text** (the Itinerarium test: it is the author's sentence and list inside the Prologus).
  It is rendered in place, in both languages, as part of the Prologus — not trimmed as editorial matter.
- **Letter form, prayer, verse:**
  - The work is a **treatise in an epistolary frame**: Prologus ¶ 2 is the request-and-apology (*rogasti me … sic
    obedivi humiliter, sicut suppliciter postulasti … mihi benigne indulgeas et ignoscas*); no salutation formula,
    no signature, no *Vale*. It closes on a doxology (*qui cum Patre et Spiritu sancto vivit et regnat … Amen.*),
    not a letter close. Address is second person singular to the abbess (*mater*, *famula Dei*, *ancilla Christi*,
    *sponsa Christi*, *virgo*), **with plural turns** (*Discite, o virgines sacratae*, Cap. II ¶ 6; *Sitis ergo, o
    famulae Dei*, ¶ 7; *O Iesu Christi sponsae amabiles*, Cap. IV ¶ 2) — thou / ye.
  - **No `Oratio.` heading anywhere**; the prayers (Cap. III ¶ 10 *O dives in omnes … Amen.*; Cap. VI ¶¶ 4, 6
    apostrophes) are numbered prose.
  - **No verse set as verse.** Cap. VI ¶ 10's guillemeted Bernardine *Homo, vide, quid pro te patior …* is printed
    as prose; p. 123 n. 6 identifies it as *versiculi* of a hymn (Mone, *Hymni latini medii aevi*). Ruling 8 is
    not engaged; render as printed prose.
- **Marginalia:** ≈ 2–6 per column (`A se ipso incipiendum.`, `Peccata tripliciter committuntur.`, `Occasio scribendi
  hoc opusculum.`, `Capitula opusculi.`, `Triplex via perveniendi ad humilitatem.`, `Ratio 1.` … `Ratio 4.`,
  `Exhortatio.`, `Admonitio.`, `Notandum.`, `Exemplum.` …), trimmed to the `## Notes` Marginalia list. ⚠ **Clipped
  at the scan edge on both sides, as in Opusc. IV–V**: rectos lose the left margin (p. 107 `[…]vero sa-|pie[n]te.`),
  versos the right (p. 108 `Capitula [o]|pusculi.`, `De concu[pi]|scentia t[riplici]`). Ruling 125's form.
- ⚠ **Running heads name the incoming unit** on every shared leaf (p. 112 `CAP. III.` over Cap. II ¶ 8; p. 115
  `CAP. IV.`; p. 117 `CAP. V.`; p. 120 `CAP. VI.`; p. 124 `CAP. VII.`; p. 125 `CAP. VIII.` over Cap. VII ¶¶ 3–4).
  Fix spans from the in-column heading.

## The work's END (fixed positively on the plate)

- **p. 127 (PLATE):** Cap. VIII ¶ 8 ends ~0.17 down the right column, *… donec introducat te in thalamum dilecti
  Sponsi tui, qui cum Patre et Spiritu sancto vivit et regnat unus Deus per omnia saecula saeculorum. Amen.*; the
  left column runs level; then the register (the tail of p. 126 n. 11 + nn. 1–2); then an **ornamental rule** at
  ~0.58; the lower ≈ 40 % is blank. **No `Explicit` in the text** — the explicits are the codices' and stand in
  p. 127 n. 2 (*In fine addit A: Explicit Bonaventura ad sorores suas, moniales sanctae Clarae; B autem: Explicit
  tractatus Bonaventurae de profectu vitae religiosae*). No Additamentum, no editors' closing statement.
- **p. 128 (PLATE):** `OPUSCULUM VII.` / `DE REGIMINE ANIMAE¹` at the head of a fresh leaf; ¶ 1 *Primum omnium
  necesse habes, anima mea*. Nothing of Opusc. VI continues.
- **Work = pp. 107–127**, ≈ 18.0 pp of text over 21 leaves (p. 107's upper ≈ 37 % is the display stack; p. 127's
  lower ≈ 60 % is ornament and blank).
- **The sheet's table row is right** (107–127, 21 pp, ≈ 19.7K words — the band measures ≈ 19.5K; "Prologus + Cap.
  I–VIII"). **What it could not show:** the anchored `PROLOGUS`, the author's own capitula table, the nine ¶ runs,
  the *mater* emendation, and that the work ends without an `Explicit` line.

## Unit boundaries and forwarding (p. 498 rule), every leaf counted on the plate

All 21 leaves were read whole and each register numbered.
- **Page-crossing runovers (2):** **p. 112 n. 10** (Cap. III's Hugh of St Victor note) completes at the head of
  p. 113's left block above p. 113 n. 1; **p. 126 n. 11** completes at the head of p. 127's left block. Both inside
  one capitulum.
- **Gutter runovers (left block into right) (13):** p. 107 n. 5 · 108 n. 5 · 109 n. 6 · 111 n. 4 · 112 n. 7 ·
  117 n. 6 · 118 n. 8 · 119 n. 5 · 120 n. 7 · 121 n. 8 · 123 n. 6 · 124 n. 3 · 127 n. 2.

| Leaf | Outgoing → incoming | Notes | Split (out / in), by anchor |
|---|---|---|---|
| 108 | Prologus → Cap. I | 10 | **1 / 9** (n. 1 *humiliter¹* in Prologus ¶ 2; n. 2 *perfectionis²* opens Cap. I ¶ 1) |
| 109 → 110 | Cap. I → Cap. II | 11 / 10 | **leaf edge**: Cap. I ends at the foot of p. 109; `CAPITULUM II.` heads p. 110 |
| **112** | **Cap. II → Cap. III** | **10** | **8 / 2** (nn. 9–10 at Cap. III ¶ 1 *in Evangelio⁹*, *Hugo de sancto Victore¹⁰*) |
| 115 | Cap. III → Cap. IV | 10 | **5 / 5** (n. 6 at Cap. IV ¶ 1 *peccatum⁶*) |
| **117** | **Cap. IV → Cap. V** | **11** | **3 / 8** (n. 4 at Cap. V ¶ 1 *tepidus⁴*) |
| 120 | Cap. V → Cap. VI | 12 | **5 / 7** (n. 6 at Cap. VI ¶ 1 *semper⁶*) |
| **124** | **Cap. VI → Cap. VII** | **8** | **0 / 8** — Cap. VI ¶ 11's last five lines stand on the leaf with **no anchor**; all eight notes are Cap. VII's (n. 1 *proficere¹*) |
| 125 | Cap. VII → Cap. VIII | 8 | **3 / 5** (n. 4 at Cap. VIII ¶ 1 *praemium⁴*) |
| 127 → 128 | work end → Opusc. VII | 2 / 0 | p. 127's register is Cap. VIII's; p. 128 opens a fresh work |

Bold = a chunk boundary under the proposed manifest. ⭐ **p. 124 is the case the p. 498 rule is for, read the other
way round:** the outgoing capitulum's body reaches the leaf but carries no anchor there, so `c5-6` owns no note on
p. 124 although p. 124 is in its `printed_pages`.

## Apparatus

- **Counted on all 21 leaves (not a sample):**

  | Leaf | 107 | 108 | 109 | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 | 120 | 121 | 122 | 123 | 124 | 125 | 126 | 127 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Notes | 7 | 10 | 11 | 10 | 10 | 10 | 11 | 10 | 10 | 11 | 11 | 11 | 8 | 12 | 12 | 10 | 11 | 8 | 8 | 11 | 2 |

  - **Total 204.** Per unit: Prologus **8** · I **20** · II **28** · III **28** · IV **19** · V **32** · VI **40** ·
    VII **11** · VIII **18**. Mean ≈ 11.3 per text page (Opusc. V 10.0, IV 9.7, III 10.7).
- **Notes anchored on headings: one, p. 107 n. 1 on `PROLOGUS`** (codex prologue rubrics only). No `Capitulum`
  heading and no subtitle is anchored.
- **Notes carrying text, not variants (render in full, Latin and English):**
  - **p. 107 n. 7** — the *mater/soror* note (Du Cange; Jerome, Gregory, Adelger, Anselm; *Praedictos codd. sequemur
    substituendo mater pro soror*). The work's key editorial note.
  - p. 109 n. 6 — Richard of St Victor, *Benjamin maior*, the three heavens and the tabernacle (*extra nos … intra
    nos … supra nos*), with *Cfr. tom. V. Itinerar. mentis in Deum, c. 5. n. 1*.
  - p. 113 (p. 112 n. 10's runover) — Jerome, Bernard and Eucherius on poverty of *cupiditas*.
  - p. 115 n. 2 — the *Vitae Patrum* tale of the half-mat (*Vita Ioan. Eleemosynarii*, Guillaume Peyraut).
  - p. 116 n. 2 — Mary's seven words, verse by verse.
  - pp. 119–120 nn. 5–8, 1 — **Richard of St Victor's text on the three causes of *mentis alienatio***, with
    *abalienatio* and *in abalienationis excessum tripudii* (see Register).
  - **p. 123 n. 6** — the Bernardine hymn (*in persona Christi, prologus primus*; Mone).
  - **p. 123 n. 11** — the exemplum's source, *Chronica XXIV Generalium* (Analecta Franciscana III), *sub generali
    ministro Ioanne de Parma*.
  - **p. 127 n. 2** — Anselm's close; *Sicut Breviloquium et Soliloquium, ita et hoc Opusculum … iisdem concludit
    verbis Anselmi*; the codices' explicits.
- **Cross-references (all resolve to built chunks or Vols I–VII):**
  - **Opusc. I:** p. 108 n. 4 *Opusculum I. de Triplici Via, c. 1. n. 4-6* (… *n. 2-4*); p. 117 n. 9 *c. 2. n. 2*.
  - **Opusc. II:** p. 109 n. 9 *Soliloq. c. 1. n. 2*; p. 125 n. 7 *c. 4. n. 1*; p. 125 n. 8 *c. 4. n. 3*; p. 126
    n. 2 *c. 4. n. 12*, n. 5 *c. 4. n. 11; ibid. n. 12*.
  - **Opusc. III:** p. 122 n. 1 *in Opusculo III. Lignum vitae … n. 18. 27. 29. 31. 36. 38. 47. et 48.* (eight ¶s
    in one pointer).
  - **Same-volume pages:** *supra pag. 4, 30, 40, 41, 44, 46, 54, 58, 60, 62, 66, 107, 112, 113* and *infra pag.
    119* — J-17's class (page + note), many of them.
  - **Earlier tomes:** *tom. V. pag. 324 / 125 / 126 / 137* (incl. *De perfectione evangelica*), *tom. V. Itinerar.
    c. 5. n. 1*, *tom. VI. pag. 290*, *tom. VII. pag. 244 / 432*, *tom. I. pag. 81*, *tom. III. pag. 613*,
    *III. Sent. d. 16. a. 1. q. 2*, *d. 36. q. 6*.
  - **Intra-capitulum ¶ pointers:** p. 114 n. 10 *Cfr. supra n. 1.*; p. 119 n. 2 *supra c. 4. n. 3. in fine*; p. 122
    n. 8 *cfr. supra n. 3.*; p. 125 n. 3 *Cfr. supra nota 1.*; p. 126 n. 6 *cfr. supra nota 1*. ⚠ *n.* = ¶ and
    *nota* = note stand side by side here; **J-17 / J-18 test cases** (ruling 152's kind).
  - ⚠ **Book-of-Numbers trap (ruling 151's kind):** p. 120 n. 12 *Cfr. Num. 25, 4* is a real Numbers citation; no
    bare *Num. N.* ¶ pointer was seen. Watch for one at the build.
- **Gutters (profiled on every leaf, `tools/gutter-profile.py <p> <lo> <hi> vol8`, by region):**

  | Leaf | Gutter (px) | Region | | Leaf | Gutter (px) | Region |
  |---|---|---|---|---|---|---|
  | 107 | **976** | Prologus body (0.37–0.62) | | 118 | **1130** | |
  | 108 | **1129** | Cap. I body (0.36–0.62) | | 119 | **981** | |
  | 109 | **957** | | | 120 | **1147** / 1149 | Cap. V / Cap. VI |
  | 110 | **1152** | 0.20–0.58 (0.12 catches the heading: island 26 px) | | 121 | **966** | |
  | 111 | **958** | | | 122 | **1142** | |
  | 112 | **1138** / 1143 | Cap. II / Cap. III's ¶ 1 (too thin; step 3) | | 123 | **963** | |
  | 113 | **971** | | | 124 | **1131** | Cap. VII body |
  | 114 | **1143** | | | 125 | **988** / 985 | Cap. VII / Cap. VIII |
  | 115 | **956** / 958 | Cap. III / Cap. IV | | 126 | **1122** | |
  | 116 | **1142** | | | 127 | **≈ 980** | body too thin (0.06–0.17 island 17 px "catching text"); register region 983 |
  | 117 | **976** | Cap. V body | | | | |

  - Every sound band is **50–57 px with a 3–13 px centre-rule island**, the 2130-px leaf's normal. Rectos ≈ 956–988,
    versos ≈ 1122–1152. Start upper regions at **0.10** at the earliest (running head); below a mid-leaf heading,
    profile below it.

## Corrigenda (PLATE p. 758, upper half at 0.55×): NO row for pp. 107–127

- The rows bracketing the range are **p. 72** (*in cuno → in cunis*, Opusc. III) and **p. 128 nota 1** (Opusc. VII:
  *c. I. § 7 et 8 → c. I. § 6 et 7* — a pointer into the Prolegomena, where § 6 is this work's). Nothing falls in
  107–127. The builders record "no Corrigenda entry for pp. 107–127" in Notes.

## "(so printed)" sites found at scouting

- **None seen** at 0.45×. That is not a finding: the builders read every word at 1× as usual (ruling 70's form for
  whatever they meet). The editors' own *(sic)* (p. 115 n. 2 *[mattam]* bracket; p. 116 n. 9 *[verba]*) are
  editorial, not slips.

## Register (ruling 10; rulings 27, 63, 89, 96, 116 and 145 bind the Opusc. I–V rows here)

Counts are from the TEXT LAYER over the band (hyphenation joined, apparatus included); approximate. Contexts read
for every row.

### Governed by a ruling or settled corpus usage (no question for Wilson)

| Latin (≈ hits) | Rendering | Authority / note |
|---|---|---|
| *sponsa / sponsa Christi* (≈ 22) / *sponsus, Sponsus tuus* (4) | **the bride / the bride of Christ** / **the Bridegroom, thy Bridegroom** | ruling 63; here *sponsa Christi* is the consecrated virgin herself |
| *caritas* (12) / *dilectio* (≈ 6) / *amor* (24) | charity / dilection / love; Cap. VII title → Decision 7 | ruling 27; Vol VII ruling 52 |
| *forma virtutum* (2, Cap. VII ¶ 1 n. 2) | "the form of the virtues" | corpus ×13 |
| *perseverantia finalis* | "final perseverance" | corpus ×14 |
| *devotio / devotus* (20) | devotion / devout | ruling 63 |
| *affectus / affectio* (12) | affection | ruling 31 |
| *dulcis / dulcedo* (18) / *suavis / suavitas* (8) | sweet / sweetness; **same-sentence pairs → "suave / suavity"**: Cap. V ¶ 5 *non perdas suavitatem, non frustreris dulcedine*; ¶ 10 *divinae dulcedinis suavitatem*; Cap. VI ¶ 11 *dulce et suave*; Cap. VIII ¶ 4 *suavis et deliciosus … in dulcedine sua*. Lone *suavitas* (Cap. I ¶ 6, Cap. V ¶ 9) "sweetness"; Ps. 33:9 *quam suavis est Dominus* Douay "how sweet the Lord is" (verse quoted as a verse) | rulings 34, 58, 140; the builder counts pairs per sentence |
| *iucunditas / iucundus* (3, Anselm) | pleasantness / pleasant | ruling 59 |
| *delectatio / delectabilis* (17) | delight / delightful | ruling 40 |
| *pietas* (1, Bernard *fontem pietatis*) | piety | rulings 10, 57 |
| *contemplatio / meditatio* (6 / 9) | contemplation / meditation | Opusc. III rows |
| *mens* (≈ 17) / *animus* / *anima* | mind / spirit / soul | rulings 55, 63 |
| *raptus / rapta* (7) | rapt / rapture | Itinerarium |
| *excessus* (1, **apparatus only**: p. 120 n. 1, Richard *in abalienationis excessum tripudii*) | **"transport"** (mental) | Itinerarium; Vol VII ruling 67 scope |
| *vacare* (1: Cap. V ¶ 10 *qui huiusmodi meditationibus vacent*) | contextual, dative "free for": "who give themselves to such meditations", **`tr-vacare`** note (English only) | PE ruling 2026-09-15; never "rest" |
| *quies* (1, apparatus: p. 116 n. 5 Bernard *perpetua quies*) | rest | ratified 2026-09-15 |
| *lumen* (1 body: Cap. V ¶ 8 Richard *divino lumine mens irradiata*; 1 apparatus: p. 109 n. 6 *supra nos per lumen*) | **"lumen"** — body prose / apparatus, no verse quoted | ruling 86's test (as ruling 142) |
| *lux* (Sap. 7:26 *candor lucis aeternae*, Cap. VI ¶ 5) | "the brightness of eternal light" (Douay) | *lux* → light |
| *speculum* (2) | mirror (*virtutum speculum Mariam*; Sap. 7:26 "the unspotted mirror") | Itinerarium |
| *ratio* (body ≈ 3; most hits are *oratio*) | reason (*in promptu ratio est*); marginalia `Ratio 1.` … "Reason 1."; **no exemplar *ratio*** | ruling 41 not reached |
| *morosa* (Cap. VI ¶ 9 *quam morosa fuerit mors*) | "morose" (lingering) | ruling 96 |
| *thalamus* (Cap. VIII ¶ 8) | "bedchamber" | ruling 116 |
| *conversari* (Cap. V ¶ 10 *conversentur in caelis*; n. 4 Phil. 3:20) | "have their conversation in heaven" (Douay Phil. 3:20 "our conversation is in heaven"); *conversatio* "conduct" elsewhere | rulings 116, 118 |
| *tepidus* (3) / *accidia* (2) / *concupiscentia* / *curiositas* / *vanitas* / *negligentia* / *nequitia* | tepid / **accidie** / concupiscence / curiosity / vanity / negligence / malice | ruling 145 (tepid); Sent. II usage |
| *compunctio* | compunction | — |
| *bravium* (I Cor. 9:24) | "the prize" (Douay) | Vol VII scripture rulings |
| *religiosus* (27) / *claustrum, claustrales* (3) | a religious, religious (man) / the cloister, cloistered | PE work rule; corpus "the religious" ×44 |
| *paupertas* (44) / *votum, vovere* (3) | poverty / vow | PE rulings |
| *Pater noster beatus Franciscus*, *mater Clara* | "our father blessed Francis", "mother Clare" | — |
| Richard / Bernard / Anselm / Augustine quotations | rendered from Quaracchi's text, guillemets kept | standing |

### New in this work (each with a recommendation)

| Latin (≈ hits) | ⭐ Recommendation | Why |
|---|---|---|
| ***mater*** (19, the abbess) | **"mother"** as printed (*dilecta mater* "beloved mother", *mater sanctissima* "most holy mother", *mater carissima* "dearest mother"); `## Notes` records the editors' *soror → mater* substitution, p. 107 n. 7 rendered in full; **no extra `tr-` note** (n. 7 already says it) | Decision 8 |
| ***famula / famulae*** (26) | **"servant(s)"** (*famula Dei* "servant of God"; Cap. IV ¶ 4 *verbosa famula* "talkative servant") | *ancilla* takes "handmaid" (Douay *ecce ancilla Domini*); Cap. II ¶ 7 sets both in one clause (*o famulae Dei, o ancillae Christi*), so they must differ. "Servant" also leaves the Prolegomena's Isabella argument (a literal serving-woman at c. 4 n. 4) readable |
| *ancilla* (8) | **"handmaid"** | Douay; corpus ×99 |
| *virgo / virgines sacratae / virginitas* (≈ 33) | virgin / consecrated virgins / virginity | — |
| *soror / Sorores* (title and n. 7) | "sister(s)" | title: "to the Sisters" |
| *professio, professae, professores paupertatis* (7) | "profession", "professed", **"professors of poverty"** (Cap. III ¶ 6 *cum simus professores paupertatis*; ¶ 7 *eiusdem perfectionis professores*) | keeps *profiteri* one root; "professors" in its old sense, as the corpus's *Sent.* usage |
| *cognitio sui ipsius* / *notitia* | "knowledge of oneself" (Cap. I title "On True Knowledge of Oneself") / *notitia* "knowledge" (¶ 4 *certam tui ipsius notitiam*) | Vol V: *notitia* → knowledge / *cognitio* → cognition was held apart only where a *Respondeo* turns on it; here both mean self-knowledge in one chapter. ⚠ If Wilson wants the Vol V split, *cognitio* → "cognition" costs the title idiom |
| *humilitas / humiliari / vilescere* (30) | humility / humble oneself / **"grow vile to oneself"** (*sibi ipsi vilescit*; *apud se ipsum viluit*) | PE *vilificare se* "make oneself vile" |
| *silentium / taciturnitas* (19 / 6) | **silence / taciturnity** (Cap. IV title keeps both) | kept apart; corpus "taciturnity" ×1 |
| *studium orationis* (Cap. V title; ¶¶ 1, 10) | **"zeal for prayer"** (Cap. V "On Zeal for Prayer"); *orationum studiis* "pursuits of prayer" | *zelus* absent from the work (TEXT LAYER), so no collision; "study" misleads in English |
| ***alienatio mentis*** (4, Cap. V ¶¶ 6–9, Richard) / *abalienatio* (apparatus) | **"alienation of mind"** / "abalienation" | Vol VI `bon-ioan-c8-v37-50` precedent ("alienation of mind"); Richard's term, kept apart from *excessus* "transport" and *raptus* "rapture", which stand beside it |
| *consummatrix virtutum, nutrix ad meritum, mediatrix ad praemium* (Bernard, Cap. VIII ¶ 1) | "the consummatrix of the virtues, the nurse of merit, the mediatrix of reward" | keeps the three feminine agent nouns (perseverance personified) |
| *Theutonia / Theutonice / Theutonicus* (Cap. IV ¶ 3) | **"Germany / German / a German"** | the argument needs a recognisable language; Decision 10 gives the alternative |
| *exploratores gaudii caelestis* (Bernard, Cap. V ¶ 10) | "explorers of heavenly joy" | — |
| Chapter titles | I "On True Knowledge of Oneself" · II "On True Humility" · III "On Perfect Poverty" · IV "On Silence and Taciturnity" · V "On Zeal for Prayer" · VI "On the Remembrance of Christ's Passion" · VII → Decision 7 · VIII "On Final Perseverance" | `Capitulum N.` → "Chapter N." (ruling 138's form, without its `tr-headings` note) |

## Proposed manifest (for Wilson's OK)

Unit, under **ruling 3**: the capitulum; the work is **21 pp (≈ 18 of text)**, so it is NOT one chunk. But its
capitula are short (0.95–3.5 pp), so **chunks take whole capitula in pairs** (never splitting one), the Prologus
folded into the first (the `bon-fest-c1` / Opusc. I precedent; its ¶¶ 1–2 are its own run). Pairs land at 2.6–6.4 pp,
the Soliloquium's scale (40 pp / 10 chunks) and inside the 7.5–8 pp the volume has measured as a chunk ceiling.

| Chunk | Div. | Pages | ¶ runs | Content | ≈ pp | notes | Boundary at its end |
|---|---|---|---|---|---|---|---|
| `bon-pvs-c1-2` | 1 | 107–112 | prol. 1–2; I 1–6; II 1–8 | display stack · `PROLOGUS¹` + capitula table · Cap. I · Cap. II | 4.9 | 56 | p. 112 forwards 8 / 2 |
| `bon-pvs-c3-4` | 2 | 112–117 | III 1–10; IV 1–5 | Cap. III (prayer, *Amen.*) · Cap. IV | 4.15 | 47 | p. 117 forwards 3 / 8 |
| `bon-pvs-c5-6` | 3 | 117–124 | V 1–10; VI 1–11 | Cap. V (Richard) · Cap. VI (the Passion; the exemplum) | 6.4 | 72 | p. 124: **0 / 8** (Cap. VI's tail unanchored) |
| `bon-pvs-c7-8` | 4 | 124–127 | VII 1–4; VIII 1–8 | Cap. VII · Cap. VIII (Anselm) · doxology | 2.6 | 29 | work end (ornament, p. 128 = Opusc. VII) |

**Four chunks, 204 notes.** Per-chunk notes: 56 + 47 + 72 + 29 = 204 ✓.

- **`paragraphs:`** — every chunk holds two or three ¶ runs: **omit it** (ruling 112 / 144, as `bon-fest-c1` and
  `bon-praep`); record the runs in Notes. ⭐ **This work is J-18's third customer, and its strongest:** ≈ 15 inbound
  *c. N. n. M* citations in Vol VIII alone. J-18 (`#cN-n-M` anchors) stays queued in the J-list tool job; not owed
  before any deploy, but the resolver row for this work should be written with it.
- **Frontmatter:** `work: perfectione-vitae-sorores`, `division: 1–4`, `type: capitulum`, `capitulum:` the first of
  the pair (1, 3, 5, 7); no `attribution`.
- **Registry:** `WORKS["perfectione-vitae-sorores"]`: book 27, tome 8, `classis: VOL8_CLASSIS_I`, title *De
  perfectione vitae ad Sorores*, **initial `B`** (*Beatus homo*), `divisionLabel: "Capitula"`, **`countLabel: "a
  prologue and 8 capitula"`** (four divisions would otherwise print "4 capitula"), division titles from the printed
  pairs (*De vera sui ipsius cognitione · De vera humilitate*, …), added one at a time against the in-place
  subtitles; meta row (`titleEn` "On the Perfection of Life, to the Sisters", genre "Mystical treatise", `unit:
  ["chapter", "chapters"]`). **One `buildWorkChunkTitle` line** returning `Capp. I–II` … `Capp. VII–VIII` (the
  `Festivitates I–V` / `Myst. N` form), so the breadcrumb never says "Cap. 2" for Chapters III–IV.
- Rows as the chunks land: `KNOWN_TOTALS_VOL8` 107: 7 … 127: 2; the runover ledger (13 gutter, 2 page lines);
  census prefix `bon-pvs-`. `VOL8_WORKS` gains the work at its close (the ruling-130 / 155 form).
- **Alternatives:** (A) **per capitulum**, eight chunks (`bon-pvs-c1` with the Prologus folded … `bon-pvs-c8`), each
  with a clean `paragraphs:` and `division` = capitulum, no title-builder line, inbound *c. N. n. M* resolving
  without J-18 — at ≈ +0.75M (four more fixed costs on 0.95–2.5 pp chunks, the size that overran at Opusc. IV).
  (B) three chunks (Prol.–II 107–112 · III–V 112–120 · VI–VIII 120–127), ≈ 0.15M cheaper than four but with
  three-capitulum chunks up to 7 pp; not recommended. (C) two chunks of ≈ 9 pp: beyond any measured Vol VIII chunk;
  not offered.

## Burn estimate (hard stop 6)

Model: ≈ 160K fixed per chunk + ≈ 46K per printed page. **Measured Vol VIII:** Opusc. IV `c1` ≈ 444K / 7.5 pp
(model 505K, × 0.88), `add1` ≈ 300K / 1.5 pp (model 229K, × 1.31), `add2` ≈ 244K / 2.5 pp (model 275K, × 0.89);
Opusc. V `bon-praep` ≈ 360K / 7.6 pp (model 510K, × 0.71); gates ≈ 0.2M; applying a gate's rulings ≈ 0.09–0.17M;
scouting ≈ 0.28M. **A least-squares line through the four measured chunks is ≈ 222K fixed + ≈ 24K per page**: the
model under-prices small chunks and over-prices large ones. Both are shown.

| Item | model | measured fit | ⭐ est. |
|---|---|---|---|
| `bon-pvs-c1-2` (4.9 pp, 56 notes) | 385K | 340K | ≈ 0.36M |
| `bon-pvs-c3-4` (4.15 pp, 47) | 351K | 322K | ≈ 0.34M |
| `bon-pvs-c5-6` (6.4 pp, 72) | 454K | 376K | ≈ 0.41M |
| `bon-pvs-c7-8` (2.6 pp, 29) | 280K | 284K | ≈ 0.28M |
| registry + `countLabel` + title-builder line | | | ≈ 0.03M (inside c1-2) |
| work-close gate (4 chunks, 21 pp, 204 notes) | | | **≈ 0.25M** (Opusc. IV's 207K for 3 chunks / 11 pp) |
| **total for the go** | 1.47M + 0.28 | 1.32M + 0.28 | **≈ 1.65M (range 1.5–1.85M)** |
| *afterwards, its own OK:* applying the gate's rulings | | | ≈ 0.09–0.17M |

- **Alternative A (eight per-capitulum chunks):** build ≈ 2.1M (model) / 2.2M (fit) + gate ≈ 0.27M → **≈ 2.4M (range
  2.2–2.6M)**, i.e. ≈ +0.75M for clean `paragraphs:` and J-18-free resolution.
- Alternative B (three chunks): ≈ 1.1–1.3M + 0.25M → ≈ 1.5M.
- One Opus agent per chunk, sequential (rulings 17, 46, 76, 106, 133).

## Traps (do not re-derive)

- **Nine ¶ runs**: Prologus 1–2, then every capitulum restarts at 1. `n. M` in any citation needs its capitulum.
- **The capitula table is the author's** (*praemisi titulos*), in the Prologus, unnumbered, and all eight in-place
  titles agree with it. **No `tr-headings` note.**
- **`PROLOGUS¹` is anchored** (n. 1 = the codices' prologue rubrics; it says nothing about the division).
- **The *mater* in the address is the editors' choice for *soror*** (p. 107 n. 7; Prolegomena § 6 b). Render
  "mother"; do not "restore" *soror*. p. 112 n. 4 shows a *soror* reading in Vat.
- **No `Explicit` in the text.** The work ends on *… saeculorum. Amen.* + an ornament; the explicits are in p. 127 n. 2.
- **Two page-crossing runovers** (p. 112 n. 10 → p. 113; p. 126 n. 11 → p. 127): each leaf's register opens with
  another note's tail. Thirteen gutter runovers.
- **p. 124 forwards nothing back:** Cap. VI ¶ 11 ends on it without an anchor; all eight notes are Cap. VII's.
- **p. 109 → p. 110 is a leaf edge** (Cap. I ends at the foot of p. 109).
- **Running heads name the incoming capitulum** on all six shared leaves.
- **Cap. VI ¶ 10's Bernardine hymn and Cap. VIII ¶¶ 6–7's Anselm are guillemeted prose**, not verse; Anselm is
  abridged and re-addressed (*mater mea … virgo beata*; n. 7: *Textus originalis hinc inde plura interserit*).
- **`bon-perf-` is the resolver pattern of *De perfectione evangelica*** and its abbreviation is "de Perf. evang.":
  the new resolver row must key on *de Perfectione vitae* (and *de Perfectione ad Sorores*) without matching the
  Vol V row.
- **Marginalia clipped on both scan edges**; `Ratio N.` marginalia are "Reason N.", not ruling 41's *ratio*.
- **Gutter windows from 0.06–0.12 catch the running head or a heading** (p. 110: 26 px island). Start at 0.10 and
  below any heading.
- **No Additamenta, no attribution label, no Corrigenda row, no verse, no `Oratio.` heading.**

## Plates

- **Extracted this session** (300 dpi, `raw/vision/vol8/`, gitignored, **left in place for the build**): **pp.
  108–128** (21 files; 2130 × 3317, dpi checked: 300). With the pre-existing p. 107, that is the work's leaves
  107–127 plus p. 128 (Opusc. VII's opening).
- Prolegomena PDF 63 (p. LVII) rendered at 90 dpi to the session scratch dir only, not the repo. p. 758 read from
  the existing plate. Whole-leaf 0.45× views in the scratch dir only.
- Nothing was deleted. Delete pp. 108–127 after the work-close gate (the ruling 44 / 74 / 104 / 131 / 156 pattern),
  keeping p. 107 if the reference set wants a work-opening leaf and p. 128 for Opusc. VII's pilot.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build *De perfectione vitae ad Sorores* (4 chunks + gate, ≈ 1.65M tokens, range 1.5–1.85M), one Opus
   agent per chunk, sequential?** ⭐ **go**. *Alt:* hold.
2. **Manifest: four chunks of paired capitula** (`bon-pvs-c1-2` 107–112 with the Prologus, `c3-4` 112–117, `c5-6`
   117–124, `c7-8` 124–127)? ⭐ **pairs**. *Alt:* **eight** (per capitulum, ≈ 2.4M, clean `paragraphs:`, no
   title-builder line).
3. **Prologus folded into the first chunk** (its own ¶ run 1–2 and the author's capitula table, recorded in Notes)?
   ⭐ **fold**. *Alt:* own chunk `bon-pvs-prol` (division 0, ≈ +0.2M; the Soliloquium's choice, where the Prolegomena
   cite *prologo, n. 4* — here nothing cites the Prologus).
4. **Slug `perfectione-vitae-sorores`, prefix `bon-pvs-`, book id 27, English title "On the Perfection of Life, to
   the Sisters", `countLabel` "a prologue and 8 capitula"?** ⭐ **yes**. *Alt:* slug `perfectione-vitae`.
5. **No attribution label (genuine, Prolegomena § 6 a)?** ⭐ **yes**.
6. **Headings: `Capitulum N.` → "Chapter N.", subtitles translated, the capitula table rendered in the Prologus, and
   NO `tr-headings` note (the titles are the author's: *praemisi titulos*)?** ⭐ **yes**.
7. **Cap. VII *De perfecta Dei caritate* → "On the Perfect Charity of God"** (literal; the genitive stays as open as
   the Latin, and ¶ 2 makes it love *for* God)? ⭐ **literal**. *Alt:* "On Perfect Charity toward God".
8. **The abbess's *mater* → "mother" as printed, with p. 107 n. 7 in full and one `## Notes` line on the editors'
   *soror → mater* substitution; no `tr-` note?** ⭐ **yes**. *Alt:* add a `tr-mater` note at the first site.
9. ***famula* → "servant", *ancilla* → "handmaid"** (both in one clause at Cap. II ¶ 7)? ⭐ **yes**. *Alt:* *famula*
   → "maidservant".
10. ***Theutonia / Theutonice / Theutonicus* → "Germany / German / a German"** (Cap. IV ¶ 3)? ⭐ **German**. *Alt:*
    "Teutonia / Teutonic".
11. ***alienatio mentis* → "alienation of mind"** (Richard, Cap. V ¶¶ 6–9; Vol VI precedent), kept apart from
    *excessus* "transport" and *raptus* "rapture"? ⭐ **yes**.
12. **New register rows as tabled** (*mater*, *famula*/*ancilla*, professors of poverty, knowledge of oneself, grow
    vile, silence/taciturnity, zeal for prayer, alienation of mind, consummatrix/nurse/mediatrix, the chapter
    titles)? ⭐ **ratify** (provisional until the work-close gate).
13. **J-18 (`#cN-n-M`) noted with this work as its third customer, and the resolver row (*de Perfectione vitae ad
    sorores, c. N. n. M*, kept clear of "de Perf. evang.") queued with it in the J-list tool job; nothing built now?**
    ⭐ **yes**.
14. **Deploy reminder (no answer needed now):** ruling 11's next proposed deploy boundary is after Opusc. X. This
    work's close carries no deploy. Push and deploy stay Wilson's own OKs.
