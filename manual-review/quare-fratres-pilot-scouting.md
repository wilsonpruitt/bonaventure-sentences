# Opusc. XIV *Quare Fratres Minores praedicent et confessiones audiant*: mini-pilot scouting (2026-12-06)

Ruling 438 named Sonnet for this mini-pilot and for the build; its decisions still come to Wilson before the first
chunk is built. This is scouting only. No chunk was built or edited, and no registry, tool or site code was touched.
Facts are labelled **PLATE** (read on the 300 dpi leaf, whole leaves at ≈ 0.8×), **TEXT LAYER**
(`raw/doctorisseraphic08bona_djvu.txt`, band **L74520 → L76229**, ≈ 10.3K words apparatus included, ≈ 6.0K to the
Explicit and ≈ 4.3K after it; a prediction only), or **PRED**. The format follows
`determinationes-quaestionum-pilot-scouting.md` and `tribus-quaestionibus-pilot-scouting.md`; the body + Additamentum
manifest follows `quinque-festivitatibus-pilot-scouting.md` (Opusc. IV).

## Identity and the offset check

- **Offset (PLATE): +132 holds at both ends.** `extract-pages.py --volume vol8` pulled p. 375 (PDF 507) as the
  `OPUSCULUM XIV.` display leaf, with p. 376's running head and folio `376` on the next leaf; p. 385 (PDF 517) prints
  folio **`385`**, and p. 386 (PDF 518) is the `OPUSCULUM XV.` display leaf. Every folio read (376–385) matches its
  file name. Foot signatures: p. 377 `S. Bonav. — Tom. VIII.` / `48`, p. 385 `49`.
- **Display heading (PLATE p. 375):** `OPUSCULUM XIV.` / **`QUARE FRATRES MINORES PRAEDICENT`** / `ET CONFESSIONES
  AUDIANT¹` + an ornamental rule; white space to ≈ 0.35; then ¶ 1 in two columns. ⭐ **The anchor is on the last display
  word `AUDIANT`** (n. 1: *Cod. B et ed. 1: Incipit tractatus sancti Bonaventurae determinantis, quare Fratres etc.*).
  No `PROLOGUS`, no half-title, no running head and no folio on p. 375. Running head from p. 376:
  `OPUSCULUM XIV. QUARE FRATRES MIN. PRAEDICENT ET CONFESSIONES AUDIANT.`
- **The verdict: Prolegomena C. II § 4, p. LXXI = PDF 77 (PLATE at 110 dpi; TEXT LAYER L9137–9161).** The heading is
  `§ 4. Opusculum XIV. Quare Fratres Minores praedicent et confessiones audiant.` (XIII was § 3 in the same chapter).
  The decisive Latin:
  - ***Cum P. Bonelli (Prodrom. col. 607 seqq.) et tribus aliis saepe citatis viris eruditis etiam nos hunc libellum
    certo genuinum esse censemus, licet ante Marianum Florentinum in nullo priore indiculo referatur et duorum tantum
    codicum auctoritate Bonaventurae adscribatur. Tanta evidentia doctrinam et stilum seraphici Doctoris prae se fert,
    ut alium auctorem nequaquam supponere possimus.***
  - ***Hoc tamen non de toto opusculo, ut in editis exstat, intelligendum est, sed de ea parte, quam habet cod. A, qui
    finito n. 20. ponit « Amen. Et sic est finis illius quaestionis. Explicit ». Reliqua, quae in cod. B et editione
    Argentinensi an. 1495 et subsequentibus habentur et a nobis sub rubrica Additamentum subiuncta sunt, omnino
    arbitramur esse supposititia, moti quattuor rationibus pag. 381 ad calcem in nota 9. expositis.*** (The
    Prolegomena print `pag. 38i` in the text layer; the plate leaf of p. 381 carries the note, so read it as 381.)
  - A third paragraph answers Bonelli's dating: his inference from *Decretalis Innocentii IV* (*Cum sit medicinalis*,
    **p. 384 col. 2, marginale `Duodecimo`**, in the Additamentum) *per se non valet pro parte genuina, quae certe
    anterior est illo Additamento*.
- **p. 381 n. 9 (PLATE), the editors' own four reasons, the second half of a long note** (the left column of the
  register ends with *Haec sententia tribuitur a S. Bonav. diversis in locis Bernardo … Hanc propositionem praebet A,
  qui hic Opusculum finit. Cod. A scriptus est an. 1437.*; the right column opens, in a larger type, *Pro loco S.
  Bernardi cod. B et omnes editiones habent quandam continuationem illius propositionis, deinde longum additamentum
  **manifeste spurium**. Haec assertio non tantum auctoritate illius codicis, sed etiam aliis argumentis gravibus
  comprobatur … Primo itaque genuinum opusculum rem tractatam ultima parte quasi epilogo apte concludit. Secundo, totum
  additamentum vix aliud habet nisi iam dictorum repetitionem, maiorem amplificationem et ad quosdam casus
  applicationem. Tertio, quae n. 3. dicuntur de clericis « in Anglia vel Francia » melioribus non conveniunt cum verbis
  S. Thomae et Bonaventurae alibi dictis et ostendunt, hoc scriptum esse in aliis terris. Quarto, in fine satis clare
  insinuatur, hoc additamentum scriptum esse in Germania, dum tanquam obligatorium profert quoddam statutum factum ab
  episcopo Portuensi pro Theutonia. Denique ipse stilus et indoles additamenti in pluribus locis non sapit ingenium S.
  Bonaventurae.*) → Decision 6. ⚠ **Whether the right-hand paragraph is n. 9's runover or an unnumbered editorial note
  is a 1× question** (it reads as the continuation; the count stays 9 either way, so only the ledger line differs).
- **So the work is mixed in the exact sense the setup sheet said.** The genuine part = what cod. A has, **¶¶ 1–20 to
  the `Amen. Et sic est finis illius quaestionis.` and the bare `EXPLICIT.`** on p. 381; the **Additamentum** = ¶¶ 1–13
  (with an unnumbered opening paragraph) on pp. 381–385, which the editors call *manifeste spurium* (n. 9) and
  *supposititia* (Prolegomena), written in another place (not England or France; Germany) by another hand. The
  Prolegomena's phrase for its status is **`sub rubrica Additamentum subiuncta`**, the same device as Opusc. I add. I–II.
- **Codices and editions (Prolegomena elenchus p. LXXI; Tabulae p. CXX, PLATE for the first, TEXT LAYER for the rest):**
  - **A** = Wolfenbüttel, Ducal Library, **cod. Helm. 530** (Tabulae: *530 (num. 1.)*), paper in 4°, fol. 352 r–356 v,
    no title, incipit *Quoniam plerique dubitant et querunt*, ends *… non debet contra caritatem militare. Et sic est
    finis illius qnestionis.* + the colophon *Anno Domini 1437 scripsi die Palmarum propria manu in Magdeburg ego frater
    Iohannes Rümeland, pro tunc Custos Custodie Magdeburgensis*.
    ⚠ **The elenchus's digits read `550` at 110 dpi; the Tabulae read `530`. A worn-5/3 class, the `q6` rule: confirm at
    300 dpi before any Notes line names the shelfmark.**
  - **B** = the lost Roman codex (Collegio S. Isidoro, the same house as XIII Pars II's codex; Bonelli *Prodromus* col.
    463 n. 92), collated by Soldati for his Rome 1773 edition (= **ed. 2**), whose editor's notes the apparatus quotes
    (*Auctor ed. 2 … putat*, p. 384 n. 3 *haec periodus ex nota marginali in textum irrepsit*).
  - **Editions** (Tabulae, TEXT LAYER: `1. Veneta an. 1504` and `2. Romana an. 1773`, the OCR prints `1304`). ⚠ The
    Prolegomena § 4 text names **`editione Argentinensi an. 1495`** as carrying the Additamentum. The Tabulae's two
    editions and § 4's Strassburg 1495 are not reconciled in print; the apparatus siglum **ed. 1** stands for whichever
    it is. Record the sigla as printed and say so once in Notes; do not resolve (ruling 375's class, flag not hunt).
  - **No A text of the Additamentum exists**: cod. A stops before it. p. 385 n. 4 (*Cod. B et ed. 1 addunt: Explicit
    tractatus determinans, quare Fratres Minores praedicent et confessiones audiant.*) shows the Additamentum is B's and
    ed. 1's, and that **B and ed. 1 close the whole after it**.
- **Title tradition:** A has no title; B and ed. 1 *Incipit tractatus sancti Bonaventurae determinantis, quare Fratres
  etc.* / *Explicit tractatus determinans, quare Fratres Minores praedicent et confessiones audiant*. The printed title
  is the editors' form of that. The mention in Prolegomena § 6 (*Quare Fratres Minores praedicent etc.*) is the editors
  of the Venetian edition pairing it with the *Libellus apologeticus*.
- **Proposed** (→ Decision 3): slug **`quare-fratres-minores`**; id prefix **`bon-quare`** (grep of `vol*/`,
  `site/scripts`, `tools`, `manual-review`: nothing; no existing prefix starts `bon-qua`, so no collision either way);
  **book id 35** (`build-content.mjs` WORKS ends at 34 `determinationes-quaestionum`, L2295); English title
  **"Why the Friars Minor Preach and Hear Confessions"**.

## Structure (PLATE pp. 375–385 all read whole)

| Unit | Pages | Content |
|---|---|---|
| Display stack | 375 (≈ 0–0.35) | heading + rule (n. 1 on `AUDIANT`) |
| **¶¶ 1–4** | 375 | the origin: the Church's institution of the parochial order; the plenitude of the Pope's power; the three reasons for the distinction of churches (*rectorum sollicitudinem*, *subditorum utilitatem*, *deprehendendas fraudes haereticorum*) |
| ¶¶ 5–8 | 376 | the pastor's office and the people's obedience; the six reasons for annual confession to one's own priest; who is *proprius sacerdos* (four kinds) |
| ¶¶ 9–11 | 376–377 | why the Friars' ministry does not prejudice the pastors (¶ 9 first reason, ¶ 10 `Ratio 2.`, ¶ 11 `Ratio 3.`, each *non fit eis praeiudicium*); the net of Peter begins at the foot of 377 |
| ¶¶ 12–13 | 378–379 | the net of Peter (Luke 5), the two ships; why the Friars are sent now (*Messis quidem multa*) |
| ¶¶ 14–16 | 379 | the six cases in which a parishioner may go to another; the insufficient *plebanus* (three kinds); the *plebanus nullus* |
| ¶¶ 17–19 | 380 | why the Apostolic See sent the Friars; whether those who confessed to the Friars must confess again; the cases in which the Friars may hear confessions (*Primus casus* … *Quintus*) |
| ¶ 19 (cont.) | 381 | the run-in series *Sextus* … *Decimus septimus* (17 cases in all, each a short paragraph, NOT numbered) |
| ¶ 20 | 381 | *Sunt et alii casus* … *Quod enim pro caritate institutum est non debet contra caritatem militare. Amen. Et sic est finis illius quaestionis.* (marginale `Alii casus 4.`, `Notandum.`) |
| **`EXPLICIT.`** | 381 | centred small caps, below the right column, ≈ 0.54 of the leaf (**the genuine part ends here**) |
| **`ADDITAMENTUM.`** | 381 | full-measure display heading (unanchored), ≈ 0.58; then a **two-column opening paragraph, unnumbered** (*Sicut medicina, non, sicut expedit, aegro porrecta …*), which crosses to p. 382 (*… statuitur, ita laxandus est, ubi talis effectus non sequitur …*) |
| Add. ¶¶ 1–4 | 382 | prohibition by a *plebanus*; the three reasons it does not bind; contrition, confession and satisfaction; the defects of clerics (¶ 3, with the *in Anglia vel Francia* clause); regular Religious |
| Add. ¶¶ 5–9 | 383 | the licence to hear confessions; the bishop's synodal precept; the *sententia excommunicationis* (the six modes, ¶ 8 ***Sex enim modis***); how few good parish priests (¶ 9) |
| Add. ¶¶ 9–11 | 384 | the irregularities; ***Videmus*** series with ordinal marginalia `Primo.` … `Undecimo.`; **`Duodecimo`** (Innocent IV *Cum sit medicinalis*, n. 4); ¶ 10, ¶ 11 (laymen's confession) |
| Add. ¶¶ 11–13 | 385 | archdeacons; ¶ 12 Cardinal **C.** (Conrad) of Porto, Legate of Germany; ¶ 13 the *forma petendi auctoritatem ab episcopis audiendi confessiones* (a form of petition to the bishop) |
| **`Explicit Additamentum.`** | 385 | centred small caps below the right column, ≈ 0.45 of the leaf; register ≈ 0.45–0.60; ornamental rule ≈ 0.70; foot `S. Bonav. — Tom. VIII.` / `49` |

- **Numbered ¶ run 1–20 in the body (PLATE).** ¶ 19's *Primus casus est … Quintus*, then p. 381's *Sextus … Decimus
  septimus* are run-in paragraphs inside ¶ 19, not numbered units. The Additamentum has **its own numbering, ¶¶ 1–13,
  restarting at 1** after an unnumbered proem; the editors cite it as `Additament. n. 3` (p. 357 n. 7; n. 9's *quae n.
  3.*; p. 383 n. 8 *supra in ipso Opusc. n. 15.* cites the body). → `bon-quare` `paragraphs: "1-20"`,
  `bon-quare-add` `paragraphs: "1-13"` + an unnumbered opening paragraph (the Opusc. I `bon-trip-c1` form: a prologue
  folded into a ¶ run).
- **No headings of any kind other than the display stack, `EXPLICIT.` and `ADDITAMENTUM.`**; the *Videmus* ordinals and
  `Primo` … `Undecimo` are marginalia (p. 384), not headings. No verse, no liturgical display.
- **Marginalia** (clipped on both sides, ruling 125's bracket form, each read at 1× at the build): present on every
  leaf, roughly 6–14 a leaf, ≈ 100 for the work (PRED; the builder counts). p. 375 L three clipped (`[Occ] scri-
  endi.` / `[Con]stitutio Ecclesiae.` / `[Plenitudo] ex ple- lo pote- s.`), R `Rationes 3 pro distinctione
  ecclesiarum.` · `Prima.` · `Secunda.` · `Tertia.`. The right-margin ones are clipped by the scan edge on pp. 376, 377,
  380–385.
- **Running heads** on 376–385 (the leaf-381 head carries the folio; verso heads fold folio-left).

## The work's END and the part boundary (fixed positively on the plate)

- **p. 381 (PLATE): the genuine part ends mid-leaf.** ¶ 20 ends at ≈ 0.52 of the right column (*… Amen. Et sic est finis
  illius quaestionis.*), then centred small-caps **`Explicit.`** (≈ 0.55), white space, the full-measure display
  **`ADDITAMENTUM.`** at ≈ 0.58, and the Additamentum's opening lines (3 lines a column) to ≈ 0.64. The register then
  sets **two blocks on one leaf, as p. 95 did at Opusc. IV**: the body's nn. 1–9 and, below a **`Notae ad additamentum`**
  sub-heading (≈ 0.88), the Additamentum's n. 1 (anchored on *effectus »¹*, Aristotle's *Phys.* / *Metaph.*, running over
  the gutter, *II. Phys. text. 37 … et pag. 493, nota 6.*). → ledger id `p381a` as `p95a` was keyed.
- **p. 385 (PLATE): the whole work ends.** ¶ 13 ends at ≈ 0.45 of the right column (*… omnia, quae concesserit,
  reserventur⁴.*), then centred **`Explicit Additamentum.`**, the register (4 notes), a short ornamental rule at ≈ 0.70
  (the Opusc. XIII-style closing ornament), the rest white to the foot (`S. Bonav. — Tom. VIII.` / `49`).
- **p. 386 (PLATE): `OPUSCULUM XV.` / `EPISTOLA DE SANDALIIS APOSTOLORUM` / `SIVE DE EO QUOD CHRISTUS ET APOSTOLI ET
  DISCIPULI EIUS INCESSERUNT DISCALCEATI¹`** on a fresh leaf, ¶ 1 *Talis lector tali lectori spiritum intelligentiae
  sanioris.* Opusc. XV's own pilot; keep p. 386 for it. **Work = pp. 375–385** (≈ 10.7 pp of text counting p. 375's
  display stack as ≈ 0.65 and p. 385 as 0.5). The setup sheet's row (375–385, 11 pp, 10.3K words, `EXPLICIT` p. 381,
  `Additamentum 381–385`) is exact.

## Unit boundaries and forwarding

- **One shared leaf, p. 381, and the seam is clean.** The body ends and the Additamentum begins on the same leaf, each
  with its own register (`p381` nn. 1–9 body; `p381a` n. 1 Additamentum), so there is **no hand-off to settle**: nn.
  1–9 anchor in ¶¶ 19–20 (anchors ¹ *debent*, ² *periculum utriusque*, ³ *sciunt*, ⁴ *debuit*, ⁵ *saepius*, ⁶ *sacerdotali*,
  ⁷ *perire*, ⁸ *decimo*, ⁹ *militare*); the Additamentum's own n. 1 sits under *effectus »¹*. p. 382 onwards restarts at 1
  with **no sub-heading**, all the Additamentum's (anchors in ¶¶ 1–4, p. 382).
- **Body page-crossing runovers: none seen.** The Additamentum's opening *Sicut medicina …* sentence crosses the
  leaf (p. 381 → 382) in the BODY text, not in a note.
- **Gutter runovers (PLATE, 0.8×; confirm at 1×):** p. 381 n. 9 (L → R, with the larger-type paragraph) · p. 381
  `Notae` n. 1 (L → R) · p. 382 n. 5 (*Respicitur Hieron., Epist. 130 … Com- | ment. in Isai. 3, 9*). pp. 375–380 and
  383–385: none seen (nn. 5, 6 on p. 376, 1–5 / 6–10 on p. 380 end inside their blocks).
- Ledger lines (PRED): `bon-quare	p.381 n.9:gutter` · `bon-quare-add	p.381a n.1:gutter` ·
  `bon-quare-add	p.382 n.5:gutter`.
- **Cross-reference chunks cut across this seam**: p. 382 n. 4 *supra … pag. 357, nota 7* is **Opusc. XIII Pars II**
  (`bon-det-p2-q1-3`, p. 357 n. 7), which in turn forwards *Vide infra Additament. n. 3* to `bon-quare-add` (the inbound
  pair, J-17's `nota / notam` class and J-43's loci).

## Apparatus

- **Counted on all eleven leaves (PLATE):** p. 375 **8** · 376 **13** · 377 **8** · 378 **11** · 379 **10** · 380 **10**
  · 381 **9 + 1a** · 382 **7** · 383 **8** · 384 **6** · 385 **4** = **95** (body 69, Additamentum 26). Mean on full
  leaves 9.7; the work is **notes-dense**, mostly variant lists from A, B, edd. 1, 2 and Vat., plus citations. For the
  checker: `KNOWN_TOTALS_VOL8` 375: 8, 376: 13, 377: 8, 378: 11, 379: 10, 380: 10, 381: 9, **"381a": 1**, 382: 7,
  383: 8, 384: 6, 385: 4 (the `95a` entry's form; one register per leaf otherwise).
- **Notes carrying text, not variants (render in full):** p. 375 n. 1 (B / ed. 1's incipit) and n. 2 (cross-ref to
  XIII) ; p. 376 n. 4, n. 5 (decretal + Cod. A's variant text), n. 12 (the 1268 Clermont statute on *proprius
  sacerdos*), n. 13 (Trent, on the annual-confession discipline); p. 377 n. 4, n. 7 (Gregory IX *Si Ordinis*, 1 Feb
  1230); p. 378 nn. 1, 3 (Bede, Ambrose, Bonaventure's Luke commentary on James and John); p. 379 n. 4 (Bonaventure
  *IV Sent.* d. 17 p. III a. 1 q. 2); p. 380 n. 1 (the three bulls: Honorius III 1219 *Cum dilecti filii*, Gregory IX 1237
  *Quoniam abundavit*, Alexander IV 1255 *Patris aeterni benignitas*) and n. 9 (ed. 2's note on the Friars' and
  Preachers' share, Council of Nîmes 1284); **p. 381 n. 9 (≈ 200 words, the four reasons)**; the `Notae ad
  additamentum` n. 1 (Aristotle and Avicenna); p. 382 n. 5 (Jerome); p. 383 n. 2 (ed. 2's note on Trent and the
  condemned proposition, *prop. 13. inter damnatas ab Alexandro VII.*); p. 385 nn. 2–3 (Conrad of Porto; the German
  council of 1225, ed. 2's note) and n. 4.
- **Variant notes name sigla A, B, ed. 1, ed. 2, Vat.** (`Ita ed. 2, aliae edd. cum B`, `Cod. A omittit`). Part of
  the work (the Additamentum) has **no A witness at all**, so its notes cite B and the editions; say so once in each
  chunk's Notes.
- **Cross-references (PRED targets, by page; the plate reads the printed form):**
  - to **Opusc. XIII**: p. 375 n. 2 *Determinationes quaest. etc. p. I. q. 2.* (`bon-det-p1-q1-6`); p. 383 n. 8
    *Opusc. XIII. p. II. q. 1.* (`bon-det-p2-q1-3`); p. 382 n. 4 *pag. 357, nota 7* (`bon-det-p2-q1-3`);
    p. 379 n. 10 and p. 384 n. 6 *supra pag. 358, nota 2* (`bon-det-p2-q1-3`);
    p. 377 n. 3 *supra pag. 338, nota 12* (`bon-det-p1-q1-6`, **the corrected note** (338 n. 12, ruling 420) → the
    cross-reference resolves to the corrigendum's verse, II Tim. 3:1); p. 377 n. 8 *pag. 339, nota 4* and p. 378 n. 2 *pag. 339, notam 3*
    (`bon-det-p1-q1-6`);
  - **self-references** (`bon-quare`): p. 380 n. 1 *pag. 377, nota 7*, p. 383 n. 8 *supra in ipso Opusc. n. 15.*; and from the Additamentum back to the body, p. 383 n. 3 *supra pag. 381, nota 8*;
  - to **Opusc. XII**: p. 380 n. 7 *supra pag. 332, nota 13* (`bon-trib`, **a page-crossing note of XII**);
  - to **Opusc. XI**: p. 376 n. 3 *supra Opusc. XI. Apologia pauperum, c. 12. n. 3* (`bon-apol-c12-*`); p. 380 n. 7
    *supra pag. 318, notam 12* (`bon-apol-c12-*`?);
  - to **Opusc. VIII** *de Sex alis Seraphim*: p. 375 n. 7 *supra Opusc. VIII. de Sex alis Seraphim, c. 6. n. 19*
    (**J-27's recorded inbound** → `bon-alis-c5-6`, already queued, ruling 232 / 251);
  - to *IV. Sent.* d. 17 p. III a. 1 q. 2 (p. 376 nn. 5, 6, 10; p. 380 n. 5; p. 379 n. 4), d. 17 lit. Magistri c. 4
    (p. 384 n. 5), d. 16 lit. Magistri c. 1 (p. 382 n. 2), d. 18 p. II dub. 2 (p. 383 n. 5), all `bon-sent-IV-d17-*`
    targets (Vol IV is built; each its own `Bonav., IV. Sent.` record);
  - to *Comment. in Luc.* (p. 378 n. 3 *9, 28. n. 45* and *c. 6, 14. n. 36*) (`bon-luc-*`), to *tom. IV pag. 453/456/
    821* (p. 381 n. 9), *tom. IV pag. 314 nota 1 / pag. 584 nota 2* (p. 382 n. 5), *tom. IV pag. 495 nota 3* (p. 383 n.
    4), the *Apologia* c. 10 etc. These are PRED; the builder reads every one at 1× (the digit-misread class).
  - **Inbound (grep `vol*/`):** `bon-det-p2-q1-3` (p. 357 n. 7, *infra Additament. n. 3*) and J-27's cases; the work is
    the citing side of XII/XIII.
- **Gutters (`tools/gutter-profile.py`; python3.11):** not profiled this session (scouting). Plate observation:
  p. 375's two-column body begins at ≈ 0.35, so the window must avoid the display stack (rows ≥ 0.40); **p. 381 and
  p. 385 have a full-measure heading/Explicit/ornament across the measure and need region-specific windows** (the `bon-itin-c7`
  region rule; p. 381 stacks body, `Explicit.`, `ADDITAMENTUM.`, the Additamentum opening and two registers). Profile the
  region transcribed, never the whole page.

## Corrigenda and printed slips

- **p. 758 (PLATE, full size this session): NO row for pp. 375–385** (the rows run … 338 nota 12 · 413 col. I …).
  Nothing to apply at build. ⚠ The first row, `Pag. LXX col. II n. 2 post cod. Helm. addendum 680`, belongs to XIII.
- **Prolegomena pp. LXXI cross-reference** `pag. 381 ad calcem in nota 9` is right (TEXT LAYER prints `38i`).
- **Quaracchi-side slips to expect at 1× (not yet confirmed):** the editions' identity (Strassburg 1495 in § 4 vs
  Venice 1504 in the Tabulae); the cod. A shelfmark (530 / 550, see Identity).

## "(so printed)" sites

- None confirmed at 0.8×. TEXT LAYER noise: `plebanns`, `Quodsi`, `Fratres` read fine on the plate; the builder reads
  every word at 1× as usual. p. 384 ¶ 9's italic *tales … a talibus … taliter* and the capital `C.` for Conrad (p. 385
  ¶ 12) are the editors'.

## Register (rulings 359–361, 365–374, 394–398, 403, 430 bind; ruling 430 explicitly binds Opusc. XIV)

### Governed (no question for Wilson)

| Latin | Rendering | Authority |
|---|---|---|
| *Religio / Religiosi* | by sense ("the Religious", "the Order"; a *Religio* is a religious institute) | ruling 430 |
| *pro posse* | "as far as they can" | ruling 430 (¶ 5 *pro posse in corporeis necessitatibus*) |
| *quaestio* in the closing formula (*finis illius quaestionis*) | "question" | corpus |
| *Fratres* | the Friars | rulings 374, 394 |
| *magister*, *Ordo* | master / the Order | rulings 395, 403 |
| *dominus Papa* | "the lord Pope" | Opusc. XII / XIII rows |
| *intelligentia*, *status*, *officium* | understanding, state, office | rulings 374, 394 |
| *dominium* | ownership (property sense) | ruling 365; the work has few sites |
| *eleemosyna*, *otium* (¶ 14) | alms; idleness (ruling 42) | rulings 42, 374 |
| *Ordines praenotati* (¶ 11, Preachers and Minors) | "the aforesaid Orders" | corpus |
| Scripture (Heb. 5:1, Ezech. 34:10, Luke 5:4–7, Matt. 4:17, John 1:9, Prov. 27:23, II Cor. 10:8 and 13:10, Phil. 2:21, Num. 23:8, Deut. 24:19–21) | Douay, leaning to Quaracchi's word | ruling 378 |
| Roman-law / canon-law citations (*Decretales*, *Gratian.*, *Clementin.*) | transcribed; one `## Notes` line | ruling 396's class |

### New in this work (each with a recommendation; provisional until the gate, Decision 9)

| Latin | ⭐ Recommendation | Why |
|---|---|---|
| ***plebanus*** (¶¶ 5–19, 40+ hits) | **"parish priest"** (the *plebs*'s own pastor); *plebs* "the people" | the work's key term; Quaracchi treats it as *rector / pastor*, canonically the priest of a *plebs* parish; "pastor" is held for *pastor* |
| ***pastor*** / ***rector*** | pastor / ruler; *cura animarum* "the cure of souls" | corpus |
| ***proprius sacerdos*** (¶ 8, Add. ¶ 2) | "one's own priest" (the *Lateran IV* canon *Omnis utriusque sexus*, p. 376 n. 6) | the work's technical term |
| ***auctoritas confessiones audiendi*** | "the authority to hear confessions" | the title's verb phrase |
| ***forum poenitentiae*** | "the forum of penance" | canon-law term |
| *ligare et solvere / absolvere* | bind and loose / absolve | the keys |
| ***poenitentiarius*** (¶ 14) | "penitentiary" | |
| ***ratihabitio*** (¶ 14, ¶ 7) | **"ratification"** (consent given after the fact) | ¶ 7 *sub spe ratihabitionis pastoris* |
| ***licentia*** | **"leave"** (the permission to confess elsewhere) | not "licence" |
| *subditi* | "subjects" (the parishioners) | |
| *suspensus / irregularis / excommunicatus* | suspended / irregular / excommunicated | |
| *simonia, simoniacus* | simony, simoniac | |
| ***notorius fornicator*** (marginale `Decimo.`) | "notorious fornicator" | the canon's term |
| ***in articulo necessitatis*** | "in the extremity of need" (the text itself glosses it *dum timet mori*) | the literal "article" has no English sense |
| ***idiota*** (¶ 15, ¶ 14) | **"unlettered man"** | the canon-law sense, not "idiot" |
| *sollicitudo* (¶ 4, *rectorum sollicitudinem*) | concern / care; kept one word | |
| *tabula* (Add. ¶ 3 *per confessionis tabulam*) | "plank" (Jerome's *secunda tabula post naufragium*) | |
| *rigor iuris positivi* (¶ 20) | "the rigour of positive law" | |
| *Medicina* image (Add. proem) | "medicine ... the sick man" | one image run |
| *Explicit.* / *Explicit Additamentum.* | "Here it ends." / "Here ends the Additamentum." | `bon-fest-c1` (`### Here it ends.`), `bon-alis-add` |

## Proposed manifest (for Wilson's OK)

Under **ruling 3** (≤ 8 pp → ONE chunk), **ruling 135** (suffix-less id for a single-body work; here the body takes the
bare prefix) and **rulings 107–108 / 221** (a body chunk and its Additamentum as a separate chunk, `UNNUMBERED_ADDITAMENTUM`
kept for an unnumbered one):

| Chunk | Div. | Pages | ¶ | Content | ≈ pp | notes | Boundary at its end |
|---|---|---|---|---|---|---|---|
| `bon-quare` | 1 | 375–381 | 1–20 | display stack (n. 1 anchored) · ¶¶ 1–20 · `Explicit.` | 6.4 | 69 | Explicit, ≈ 0.55 of p. 381 |
| `bon-quare-add` | 2 | 381–385 | proem + 1–13 | `ADDITAMENTUM.` heading · unnumbered proem · ¶¶ 1–13 · `Explicit Additamentum.` | 4.3 | 26 | work end |

- **Frontmatter `bon-quare`:** `work: quare-fratres-minores`, `division: 1`, `type: opusculum`, `paragraphs: "1-20"`, no
  `attribution`. **`bon-quare-add`:** `division: 2`, `type: additamentum`, `additamentum: 1`, `attribution: "spurium"`
  (Decision 5), `paragraphs: "1-13"` (+ the unnumbered proem noted in Notes), `author: null` per rulings 19 / 100.
  `title_la` for the add: the incipit *Sicut medicina, non, sicut expedit, aegro porrecta* (`title_is_incipit: true`).
- **Registry:** `WORKS["quare-fratres-minores"]`: book 35, tome 8, `classis: VOL8_CLASSIS_II`, title *Quare Fratres Minores
  praedicent et confessiones audiant*, **initial `Q`**, `divisionLabel: "Treatise and Additamentum"`,
  **`countLabel: "the treatise and an additamentum"`** (the form of Opusc. VIII's "3 mysteria and an additamentum"). Meta row:
  `titleEn`, genre **"Treatise"**, `unit: ["text", "texts"]`. Rows as the chunks land: `KNOWN_TOTALS_VOL8`
  (incl. `381a`), the ledger lines, the census prefix `bon-quare`. `VOL8_WORKS` gains the work at its close.
- **Why not one chunk:** the Additamentum is a different hand and carries a different label; ruling 3 would allow one
  11-page chunk, but ruling 107 (Opusc. IV) separates a body from its Additamentum on the editors' own rubric, and a
  chunk-level `attribution` cannot be split inside one file.

## Burn estimate (hard stop 6)

Measured: Opusc. XIII ≈ **2.87M** all-in (33.4K words / 8 chunks, incl. the per-page plate verification pass and gate,
≈ 0.077M per printed page); Opusc. XII ≈ **0.45M** (5.6K words, 6 pp, ≈ 0.075M per page; the sheet had forecast 0.68M);
work-close gates ≈ 0.12–0.35M.

| Item | est. | range | arithmetic |
|---|---|---|---|
| `bon-quare` + registry rows | **≈ 0.42M** | 0.34–0.52M | 6.4 pp / 69 notes (heavy variant apparatus) |
| `bon-quare-add` + label | **≈ 0.25M** | 0.20–0.32M | 4.3 pp / 26 notes + `p381a` register |
| work-close gate | **≈ 0.15M** | 0.10–0.22M | two chunks, one shared leaf, the seam |
| applying its rulings | **≈ 0.08M** | 0.06–0.12M | short docket + the `VOL8_WORKS` commit |
| **total** | **≈ 0.90M** | **0.70–1.16M** | cross-check: 10.7 pp × 0.077 ≈ 0.82M; 10.3K words × 0.086M per K ≈ 0.89M |

One agent per step, sequential, build then gate then apply. ⭐ **Sonnet** for all (ruling 438).

## Traps (do not re-derive)

- **The offset is +132; verified by the folios 376–385 on the plates.** Not +130.
- **The seam is on p. 381**, with two registers (`p381`, `p381a`); p. 382 onward restarts at n. 1 with no sub-heading.
- **p. 381 n. 9 runs over the gutter into a larger-type paragraph** that is the editors' four reasons; it is the
  decisive authenticity evidence, not a variant list. Render in full.
- **The `Explicit.` stands before the Additamentum, and `Explicit Additamentum.` after it**; neither is the other's
  colophon. p. 385 n. 4's B / ed. 1 *Explicit tractatus determinans …* is the whole's closing line in the sources.
- **¶ 19's seventeen cases are run-in paragraphs inside ¶ 19**; the Additamentum's ¶¶ 1–13 restart the numbering
  (cited `Additament. n. 3`). `paragraphs:` ranges are per chunk.
- **Cod. A shelfmark 530 or 550** (worn 5/3) and **the editions' identity** (Strassburg 1495 / Venice 1504): confirm at 1×.
- **J-27 inbound** (p. 375 n. 7 → `bon-alis-c5-6`) and the pair with `bon-det-p2-q1-3` (p. 357 n. 7 ↔ `Additament. n. 3`).
- **p. 380 n. 7 `supra pag. 332, nota 13`** targets XII's page-crossing note; resolve against `bon-trib`.
- **No p. 758 row; no Corrigendum to apply.**
- **The Additamentum's author is "unknown, German"**: say it in Notes as the editors' inference, never name Conrad of
  Porto as author (¶ 12 names the Cardinal Legate **as a topic**, a statute of 1225).

## Plates

- **Extracted this session** (300 dpi, `raw/vision/vol8/`, gitignored, **left in place for the build**): **pp.
  376–386** (p. 375 pre-existed; p. 758 read from the existing plate). Prolegomena PDF 77 (p. LXXI) rendered at 110
  dpi to the session scratch directory only.
- Nothing was deleted. Per ruling 436 (amended) pp. 337–374 and these go in one cleanup after Opusc. XIV closes; keep
  p. 386 for Opusc. XV's pilot.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build Opusc. XIV (2 chunks + work-close gate + applying its rulings, ≈ 0.90M tokens, range 0.70–1.16M), one
   Sonnet agent per step, sequential?** ⭐ **Sonnet go** (ruling 438). *Alt:* Opus go; hold.
2. **Manifest: TWO chunks, `bon-quare` (pp. 375–381, ¶¶ 1–20, 69 notes) + `bon-quare-add` (pp. 381–385, proem + ¶¶ 1–13, 26
   notes), `type: opusculum` / `type: additamentum`, divisions 1 / 2 (rulings 3, 107, 108, 135, 221)?** ⭐ **yes**.
3. **English title "Why the Friars Minor Preach and Hear Confessions", slug `quare-fratres-minores`, prefix
   `bon-quare`, book id 35, genre "Treatise", unit "text", `countLabel` "the treatise and an additamentum", initial
   `Q`?** ⭐ **yes**. *Alt:* "Why the Friars Minor Should Preach and Hear Confessions" (the subjunctive's *should*).
4. **The body carries no attribution label (the editors hold it *certo genuinum*; a Notes line records that this is only
   cod. A's part and that the whole rests on two codices) (rulings 391, 107)?** ⭐ **yes**. *Alt:* a `minus-certum` on the
   body (rejected: the editors do not doubt it).
5. **Additamentum label: chunk-level `attribution: "spurium"` (ruling 14's value; status line "An additamentum: the
   Quaracchi editors print this after the work and judge it spurious"; no code change), NOT `interpolatio`?** ⭐
   **`spurium`.** The brief expected `interpolatio` (Opusc. X, ruling 292); **both have precedent, so this is a choice
   between precedents, not a no-precedent call.** Why `spurium`: the editors' words are ***manifeste spurium*** (n. 9) and
   ***supposititia*** (Prolegomena), their grounds are authorship and place (another hand, Germany), not the removal
   of a passage the witnesses insert into the text, which is what `interpolatio` says; Opusc. I add. I–II
   (*certissime / certo spurium*) is the exact twin. *Alt:* `interpolatio`, in ruling 292's witness-neutral wording.
6. **p. 381 n. 9 (the four reasons, ≈ 200 words, with its left-column opening on Bernard) rendered in full in the
   apparatus; the Prolegomena § 4 sentences (including Bonelli's dating of the Additamentum by Innocent IV's *Cum sit
   medicinalis*) quoted in both chunks' `## Notes` as one line each (the `tr-corrigenda-p331` form, ruling 392)?** ⭐
   **yes**. *Alt:* apparatus only, no Notes lines.
7. **Explicit lines: `Explicit.` → "Here it ends." (`bon-fest-c1`'s form) and `Explicit Additamentum.` → "Here ends the
   Additamentum.", each set as a `###` heading in sentence case; the closing B / ed. 1 line (p. 385 n. 4) rendered in
   the apparatus only?** ⭐ **yes**.
8. **The unnumbered Additamentum proem sits inside `bon-quare-add` with `paragraphs: "1-13"`, noted in Notes; p. 381's
   `p381a` register keyed in the ledger and `KNOWN_TOTALS_VOL8` as `"381a": 1` (the `95a` form)?** ⭐ **yes**. *Alt:* a
   separate one-paragraph chunk for the proem (no: it is one sentence-run continuing across the leaf).
9. **The register as tabled** (*plebanus* "parish priest", *proprius sacerdos* "one's own priest", *ratihabitio*
   "ratification", *licentia* "leave", *idiota* "unlettered man", *in articulo necessitatis* "in the extremity of
   need", *tabula* "plank", the Explicit lines), provisional until the gate, on top of the ruling 430 / 403 / 394 rows?
   ⭐ **ratify**. *Alt:* *plebanus* "pastor" (rejected: held for *pastor*).
10. **Editions and cod. A shelfmark:** sigla *ed. 1 / ed. 2 / Vat.* kept as printed; Notes carry one line that the
    Prolegomena (§ 4, Strassburg 1495) and the Tabulae (Venice 1504) name the first edition differently, **unresolved**; the
    shelfmark is whatever 300 dpi shows (530 expected)? ⭐ **yes** (no new precedent: ruling 375's flag-don't-hunt class).
    **No direct precedent for the two-edition-names discrepancy; the answer follows the class.**
11. **Deploy reminder (no answer needed now):** ruling 440 holds the deploy until Opusc. XIV closes; XII, XIII and XIV then
    deploy together on Wilson's separate OK; the push (412 / 439) and the deploy (413 / 440) are still unanswered.
