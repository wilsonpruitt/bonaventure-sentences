# Opusc. XIII *Determinationes quaestionum circa Regulam Fratrum Minorum*: mini-pilot scouting (2026-12-05)

Ruling 410 closed Opusc. XII and named this work as the next front, with its own mini-pilot and its own "which model,
and go?" (ruling 388 approved nothing past Opusc. XII). This is scouting only. No chunk was built or edited, and no
registry or site code was touched. Facts are labelled **PLATE** (read on the 300 dpi leaf, whole leaves at ≈ 0.8×,
crops at 1×), **TEXT LAYER** (`raw/doctorisseraphic08bona_djvu.txt`, band **L69012 → L74515**, ≈ 32.2K words
apparatus included, against the setup sheet's 33.4K; a prediction only), or **PRED**. The format follows
`tribus-quaestionibus-pilot-scouting.md`; the manifest and burn sections follow `apologia-pauperum-pilot-scouting.md`.

## Identity

- **Display heading (PLATE p. 337):** `OPUSCULUM XIII.` / **`DETERMINATIONES QUAESTIONUM`** / `CIRCA REGULAM FRATRUM
  MINORUM` / **`PARS I¹.`**, then centred **`PROLOGUS.`** (unanchored) and the two-column Prologus, which fills p. 337
  and ends at the foot of its right column. ⭐ **The anchor is on `PARS I`** (n. 1, the editors' note on the work's two
  parts). No half-title, no running head on p. 337; foot `S. Bonav. — Tom. VIII.` and signature `43`.
- **p. 337 n. 1 (PLATE, in full):** *Huius opusculi partes distinguimus duas, quarum pars secunda hucusque impressa fuit
  ut opusculum distinctum cum titulo Liber apologeticus in eos qui Ordini Fratrum Minorum adversantur. Sed manifestum
  est, hunc libellum non esse nisi continuationem harum Determinationum; de quo plura in principio partis II. ad calcem
  dicentur.* Then the incipit of codd. A B and ed. 1 (*Incipiunt determinationes quaestionum quarundam [ed. 1
  multarum] editae a doctore devoto, scilicet S. Bonaventura … de statu Ordinis Fratrum Minorum contra detractores
  Regulae S. Francisci*), and *Vat. huic Prologo praemittit summam quaestionum*. "ad calcem" = the footer of Pars II's
  opening: **p. 356 n. 6** (below).
- **The verdict (Prolegomena C. II § 3, pp. LXIX–LXX = PDF 75–76, PLATE at 130 dpi, the key digits at 300 dpi; TEXT
  LAYER L8970–9070):**
  - **a. Pars I: genuine.** Oudin, the Venetian editors, Sbaralea and Bonelli (*Prodrom.*, col. 611) hold both parts
    genuine; first printed Strassburg 1495 (ed. 1), then in the later collections and the *Firmamentum trium Ordinum*
    (Paris 1512); ascribed to Bonaventure by Marianus of Florence and the Anonymous of Pistoia; **all six codices** of
    Pars I name him.
  - **b. Pars II: ONE lost witness.** *Pro secunda parte non habemus testem nisi unum codicem Romanum in Collegio S.
    Isidori, qui nunc ibi amplius non invenitur.* Every earlier edition printed it as a separate work, *Liber
    apologeticus in eos qui Ordini Fratrum Minorum adversantur* (*vide infra pag. 356, notam 6.*, PLATE). The editors
    hold it **certainly a continuation of Pars I**: no prologue, it opens *Praeter hoc, quod surripitis clericis
    eleemosynas*, which picks up Pars I q. 27. The lost codex was collated by P. Soldati O.P. for his Rome 1772
    edition (= **ed. 3**). Before Marianus of Florence no catalogue lists Pars II.
  - **c. Pars II: "less certain", not expunged** (PLATE, LXX col. I): *Licet praedicti quatuor viri docti etiam partem
    secundam, scilicet Librum apologeticum, certum esse Bonaventurae foetum censuerint, nos tamen hoc **minus certum**
    esse putamus, **saltem quoad integrum opusculum**.* Reasons: p. 356 n. 6, the lack of fit witnesses, the repetition
    of things said in Pars I; *fieri igitur potuit, ut ab alio auctore saltem plura secundum doctrinam S. Bonaventurae
    addita sint*, as the last words of Pars II themselves invite; *tamen haec suspicio nostra non tam certa nobis
    videtur, ut opusculum expungere potuerimus ex catalogo operum S. Bonaventurae.*
  - **p. 356 n. 6 adds (PLATE):** *Non tamen nobis deest suspicio, quosdam locos vel corruptos, vel ab aliis adiunctos,
    vel aliqualenus mutatos esse* (the editors' word for an interpolation class), and *nullo codice uti potuimus*.
- **Attribution: Pars I none. Pars II needs a label, and none of the existing values fits.** The chunk-level set
  (`CHUNK_ATTRIBUTIONS`, `build-content.mjs` L2309–2331) is `spurium` / `compilatio` / `adauctum` / `interpolatio` /
  `tabula`; Vol VII's `dubium` is work-level and was given to texts the editors put **in the appendix** (*ad incerta
  reiiciendum*). Pars II is weaker than that: kept in the catalogue, the doubt partial (*saltem quoad integrum*),
  possible additions by another hand. **⭐ A new chunk-level value `"minus-certum"`** on the four Pars II chunks, its
  status line from § 3 c verbatim, the single-lost-codex fact in each chunk's Notes. → Decision 5.
- **Codices (Prolegomena elenchus, Pars I only):** collated **A** Wrocław Univ. IV. 4. 12 (an. 1490) · **B**
  Wolfenbüttel, cod. Helm. · **C** Munich Univ. 15; not collated: Munich 8090, Schaffhausen 5 (*Expliciunt questiones
  27 …*, corrected by Conrad of Bondorf 1486), Utrecht 36. ⚠ **Corrigenda p. 758 (PLATE): `Pag. LXX col. II. n. 2.
  post cod. Helm. addendum 680.`** That is cod. B: any Notes witness line names it **Wolfenbüttel, cod. Helm. 680**.
  **Pars II witnesses: editions only** (edd. 1 Strassburg, 2 Venice, 3 Rome 1772 from the lost codex, and Vat.).
- **Title tradition:** codd. A B, ed. 1 *Determinationes quaestionum quarundam … contra detractores Regulae S.
  Francisci*; Pars II *Libellus / Liber apologeticus … id est excusatorius S. Bonaventurae* (edd. 1, 2, Vat.); the
  printed title and the `PARS I / II` division are the editors'.
- **Proposed** (→ Decision 4):
  - slug **`determinationes-quaestionum`**; id prefix **`bon-det-`** (grep of `vol8/`, `site/scripts`, `site/src`,
    `tools`, `manual-review`: no `bon-det` anywhere; no existing prefix collides)
  - **book id 34** (`build-content.mjs` WORKS ends at 33 `tribus-quaestionibus`, L2262)
  - English title **"Determinations of Questions concerning the Rule of the Friars Minor"**

## Structure (PLATE pp. 337, 338, 344, 345, 355, 356, 367, 374 read whole; 357, 366, 373 footers; TEXT LAYER for the rest)

**Two partes, 49 quaestiones: Pars I = Prologus + Quaest. I–XXVII (pp. 337–356 top); Pars II = Quaest. I–XXII
(pp. 356–374).** The setup sheet's "Pars II … I–XV at least" was the index's floor; the band has **XXII**, every
numeral present once, in order, in both parts (TEXT LAYER headers, garbled ones read by context: `Qn.iESTio II`,
`Qdaestio V`, `QUAESTIO L\.` = IX, `QCAESTIO XVII`, `Qu.\ESTIO XX`, `QuAEsrio XXVll`; Pars II `QOAESTIO II`,
`Qdaestio VIII`, `QU.\ESTI0 X`, `Xlf` = XII, `QCAESTIO XVII`). ⚠ **II. XIII and II. XIV print on ONE text-layer line
(L73450)** because they stand side by side at the head of p. 367, XIII over the left column, XIV over the right
(PLATE); XV follows XIV in the right column.

- **Every quaestio = `Qᴜᴀᴇsᴛɪᴏ N.` (small caps, centred in its column) + an italic rubric (*Cur Fratres …* /
  *Quaeritur, …*) + the objection in roman (*Item quaero: …*, *Cur ergo …*, in Pars II *Cum …*) + `Respondeo.`** No
  arguments numbered, no *Contra*, no *Conclusio*: this is not the disputed-question form, it is objection and answer.
  **No paragraph numbers anywhere in the work** (PLATE, all leaves read); the citation unit is the quaestio.
- **Rubric anchors vary and must be read per quaestio:** I. 1 n. 1 (on *instituit*; *Ed. 1 hanc rubricam omittit
  (idem occurrit in seqq.); Vat.: Cur tot existentibus …*), I. 14 n. 7 (mid-rubric), I. 27 n. 7, II. 1 n. 6; I. 26,
  I. 12, I. 13, II. 13, II. 14, II. 15 unanchored (PLATE).
- **Pars II's rubrics are the editors'** (p. 356 n. 6: *rubricae inscriptae singulis quaestionibus in edd. primis et
  in Vat. non habentur, sed a nobis adiunctae sunt propter conformitatem cum priori parte*); Pars I's are from the
  codices (*quibus ex nostris codd. substituimus alias*). Ruling 242's `tr-headings` precedent → Decision 6.
- **The dialogue's voices:** the objector addresses the Friars as **vos** (*surripitis, praedicatis, habetis*); the
  answer speaks as **nos** and as **I** (*Ad primum tibi respondeo*, I. 1; *Ut supra dixi*, II. 14). Pars II ends in
  the first person: *quae sicut impraemeditate, ita et inordinate conscripsi* (p. 374).
- **An authorial note on order, I. 9 end (PLATE p. 344):** *oportet nos singulis de suis quaestionibus respondere …
  licet sequentia praecedentibus … ad hoc non cohaereant, sed modo de hoc, modo de alio tractemus.* The sequence is
  admitted to be loose: an argument against hunting for a thematic grouping, and for cutting on size.
- **Marginalia on most leaves** (`B. Francisci triplex desiderium.`, `De Ordinibus antiquis.`, `Notandum.`, `Causa
  secunda.`, `Ratio 1.`, `Conquestio prima.`, `Ad conquestionem secundam.`, `Octava.` …), clipped at both edges on
  several leaves (p. 337 left, p. 345 left, p. 367 left). Ruling 125's bracket form.
- **Running heads** `OPUSCULUM XIII. DETERMINATIONES QUAESTIONUM. PARS I.` 338–355; **`PARS II.` from p. 356**, whose
  upper third is still Pars I q. 27 (the running-head-names-the-incoming-unit case, `decem praeceptis` § p. 510).
  Signatures seen: p. 337 `43`, p. 345 `44`.

### Quaestio table (heading page from the running-head count, corrected by one leaf after L70145, where p. 345's head is unread; words TEXT LAYER incl. apparatus; PRED except where PLATE)

| q. | head p. | ≈ words | rubric (short) | | q. | head p. | ≈ words | rubric (short) |
|---|---|---|---|---|---|---|---|---|
| Prol | 337 P | 610 | *Cum inter alios Ordines* | | II.1 | 356 P | 3,070 | accused by clerics of detraction (+ n. 6) |
| I.1 | 338 P | 470 | why Francis made a new Rule | | II.2 | 359 | 760 | why they rebuke vices in preaching |
| I.2 | 338 P | 680 | preaching / confessions without cure of souls | | II.3 | 360 | 260 | young preachers and confessors |
| I.3 | 339 | 630 | study of letters | | II.4 | 360 | 1,110 | qualities for preaching and confession |
| I.4 | 340 | 380 | why they beg | | II.5 | 361 | 600 | changing prelates so often |
| I.5 | 340 | 610 | living in cities | | II.6 | 362 | 410 | moving Friars from place to place |
| I.6 | 341 | 980 | large houses, costly oratories | | II.7 | 362 | 680 | other religious as neighbours |
| I.7 | 342 | 430 | gathering and keeping, though poor | | II.8 | 363 | 580 | others wearing like habits |
| I.8 | 342 | 670 | asking more than formerly | | II.9 | 364 | 900 | houses not contiguous |
| I.9 | 343 | 890 | impatient in want | | II.10 | 365 | 800 | houses to the parish priests' loss |
| I.10 | 344 P | 460 | not all received | | II.11 | 366 | 170 | expelling other religious |
| I.11 | 345 P | 190 | why they do not labour for food | | II.12 | 366 P | 590 | judges and conservators from the See |
| I.12 | 345 P | 210 | passing into this Order | | II.13 | 367 P | ≈ 330 | things received and then sold |
| I.13 | 345 P | 110 | leaving it after profession | | II.14 | 367 P | ≈ 250 | begging more than formerly |
| I.14 | 345 P | 1,700 | expelling, refusing re-entry | | II.15 | 367 P | 380 | why not a few in small houses |
| I.15 | 347 | 230 | useless persons received | | II.16 | 368 | 1,310 | the Order of Penitents (Beguines) |
| I.16 | 347 | 740 | religious distorted in manners | | II.17 | 369 | 180 | the cure of the Order of St Clare |
| I.17 | 348 | 240 | why the unruly are not expelled | | II.18 | 369 | 650 | Clares received only with money |
| I.18 | 348 | 560 | signs of a good religion | | II.19 | 370 | 660 | preaching in towns |
| I.19 | 349 | 1,720 | why Orders decline | | II.20 | 371 | 520 | no custom of precedence |
| I.20 | 351 | 480 | dissensions and envy | | II.21 | 371 | 810 | sharing their writings |
| I.21 | 351 | 880 | why religious hide their doings | | II.22 | 372 | 1,330 | not preaching the parish priests' rights |
| I.22 | 352 | 510 | tables of the rich | | | | | |
| I.23 | 353 | 400 | honouring the rich | | | | | |
| I.24 | 353 | 510 | houses, sites, gardens | | | | | |
| I.25 | 354 | 760 | having and receiving money | | | | | |
| I.26 | 355 P | 370 | alms from unjust gain | | | | | |
| I.27 | 355 P | 650 | why clerics hate "you" | | | | | |

**Sizes:** median ≈ 520 words incl. apparatus, i.e. **about half a printed page**; five run ≈ 1.1–1.7K (I. 14, I. 19,
II. 4, II. 16, II. 22) and one ≈ 3.1K (II. 1, with the editors' long note). Pars I ≈ 16.4K words / 19.3 pp; Pars II
≈ 15.7K / 18.3 pp.

## The work's END and the part boundary (fixed positively on the plate)

- **Part boundary, p. 356 (PLATE):** q. 27's answer runs to ≈ 0.22 of the leaf (*… et oneris sibi impositi fideles
  sublevatores. Et de his sufficiat⁵.*); centred full-measure **`PARS II.`** (unanchored); then `Qᴜᴀᴇsᴛɪᴏ I.` with its
  rubric anchored ⁶ and the body. **The register splits 5 / 4 by anchor: nn. 1–5 Pars I q. 27, nn. 6–9 Pars II q. 1**
  (n. 5 also gives codd. A B's *Expliciunt determinationes quaestionum quarundam Bonaventurae* — the codices end the
  work here). **n. 6 runs over the gutter** (left → right, ≈ 60 lines).
- **p. 374 (PLATE):** II. 22 ends at ≈ 0.14, *… sicut advertere potest legens².*, then centred small caps
  **`Exᴘʟɪᴄɪᴜɴᴛ Dᴇᴛᴇʀᴍɪɴᴀᴛɪᴏɴᴇs Qᴜᴀᴇsᴛɪᴏɴᴜᴍ ᴄɪʀᴄᴀ Rᴇɢᴜʟᴀᴍ.`**, the register (2 notes), and an ornamental rule at
  ≈ 0.55; the rest blank. n. 2: *Edd. 1, 2 addunt Explicit liber apologeticus, id est excusatorius.*
- **p. 375 (PLATE):** `OPUSCULUM XIV.` / `QUARE FRATRES MINORES PRAEDICENT` / `ET CONFESSIONES AUDIANT¹` + rule.
- **Work = pp. 337–374** (≈ 37.3 pp of text). No additamentum.

## Apparatus

- **Counted (PLATE), 11 leaves:** p. 337 **6** · 338 **12** · 344 **10** · 345 **8** · 355 **11** · 356 **9** · 357
  **7** · 366 **9** · 367 **10** · 373 **9** · 374 **2**. Mean on full leaves 9.1 → **PRED ≈ 330 notes (band
  300–370)**. Not a denominator: the builder counts every leaf.
- **Notes carrying text, not variants (render in full):** p. 337 n. 1 (above); **p. 356 n. 6** (≈ 60 lines: the *Liber
  apologeticus* title, the continuation argument, the rubrics statement, the authenticity paragraph with *ultimis
  etiam verbis huius partis augetur haec suspicio*, the lost codex); **p. 357 n. 7** (ed. 3's editor quoted at length on
  *in his terris*, and the Quaracchi rejoinder that Opusc. XIV's last part *ab alio auctore et in Germania scripta
  fuisse omnino videtur*, *Vide infra Additament. n. 3*); p. 355 n. 6 (Gregory IX 1241 and Innocent IV 1243 on
  sojourning among the excommunicate); p. 345 nn. 4, 6 (papal constitutions on transfer between Orders); p. 366 n. 4
  (the decretals on judges-conservator).
- **Part II's apparatus is edition-only** (edd. 1, 2, 3, Vat.; *Vat. in margine: Videtur aliquid deesse*, p. 373 n. 5).
- **Gutter runovers seen (0.8×, confirm at 1×):** p. 356 n. 6 (L → R) · p. 357 n. 7 (L → R) · p. 366 n. 4 (L → R).
  p. 337 n. 1 fills the left block and ends there (no runover). **Page-crossing: none seen on the 11 leaves**; the
  other 27 leaves are the builder's.
- **Gutters (`tools/gutter-profile.py`, python3.11):** p. 337 **954** (rows 0.40–0.70) · 338 **1148** · 345 **950** ·
  355 **969** · 356 **1143** (rows 0.45–0.60, below `PARS II.`) · 367 **950**; versos ≈ 1145, rectos ≈ 950–970, bands
  51–56 px with a 4–9 px centre-rule island, the leaf's normal. **p. 374: the window must sit on the four body lines
  (≈ 0.05–0.13)**; the tool's thin-region warning fired on 0.04–0.07.

## Cross-references

- **Outbound, by target (TEXT LAYER, digits PRED):** the *Apologia* throughout (*c. 3 n. 20*, *c. 7 n. 9 et 30*, *c. 9
  n. 13 seqq.*, *c. 10 n. 8*, *c. 11 n. 6*, *c. 12 nn. 7–17*; and by page *supra pag. 258, 273, 278, 279, 286, 292,
  329*) → `bon-apol-*`; Opusc. XII *n. 3–5, 6, 7* → `bon-trib`; *supra Opusc. VIII de Sex alis Seraphim* →
  `bon-alis-*`; *supra pag. 142* (PRED `bon-alis`); *tom. IV pag. 1049*, *tom. VI pag. 413*, *IV Sent. d. 17 p. III a. 1
  q. 2*, *I Sent. d. 48 a. 2 q. 2*; **forward, unbuilt:** Opusc. XIV (*n. 14 seqq.*, *n. 16*, *Additament. n. 3*), and
  the *Quo vos in Christo* / Sbaralea *Bullarium* citations (no target).
- **Internal (the citation unit in Quaracchi's own hand):** *supra p. I. q. 2*, *supra p. I. q. 6*, *Part. I. q. 8*
  (p. 367 n. 8), *supra quaest. 10*, *Cfr. quaest. praecedens*, *infra p. II. q. 5*, and page-notes *supra pag. 345 n.
  1 / n. 3, 346 n. 10, 348 n. 13, 356 n. 6, 357 n. 7, 364 n. 3 / n. 5*.
- **Inbound (TEXT LAYER, all from later Vol VIII works, none built):** Opusc. XIV *p. I. q. 2* (L74607) and *p. II. q.
  1* (L75967); PRED Opusc. XVI *p. I. q. 25 et p. II. q. 13* (L81450), *p. I. q. 11* (L81794), *p. I. q. 2* (L83266).
  **Vols I–VII: none** (grep of every raw layer and every built chunk; Vol I's Prolegomena lists the title, L1144,
  without a locus).
- ⭐ **The form is always `p. I. q. N` / `p. II. q. N` — part + quaestio, never a page and never a paragraph.** That is
  what the chunk has to preserve: every quaestio whole inside one chunk, the part in the id, the quaestio heading in
  the text, and a resolver row mapping `Opusc. XIII … p. X. q. N` to the chunk holding it (a J-item, nothing built).

## Corrigenda and printed slips

- **p. 758 (PLATE, full size this session): `338 nota 12. pro 3, 11 lege 3, 1.`** Confirmed on p. 338: n. 12 prints
  *Epist. II. Tim. 3, 11: In novissimis diebus instabunt tempora periculosa* (the verse is II Tim. 3:1). Apply at build,
  record in Notes (Vol VII rulings 8–9). **No other row for pp. 337–374.** The LXX row (cod. Helm. 680) is above.
- **Quaracchi-side slips (PLATE), each transcribed as printed and stated in Notes (ruling 375's class):**
  - **p. 374 n. 1 `Cfr. supra pag. 356, nota 1.` and n. 2 `… et pag. 356, notam 1.`** Both mean **n. 6** (p. 356 n. 1
    is a Vat. variant). Read at 1×.
  - **Prolegomena § 3 c `infra pag. 355, nota 6.`** (300 dpi: `355`), where § 3 b on the facing column prints the right
    `pag. 356, notam 6.` (Prolegomena only; matters if a Notes line quotes it.)
  - **p. 356 n. 6 `cfr. Prolegom. c. I. § 13.`** The authenticity discussion is C. II § 3; § 13 of C. I is PRED a
    different place (the editions?). Check at the build before calling it a slip.

## Register (rulings 359–360, 365–374 bind the Opusc. XI rows; rulings 394–397 and 403 the Opusc. XII rows)

Counts TEXT LAYER, Pars I / Pars II, approximate.

### Governed (no question for Wilson)

| Latin (≈ hits) | Rendering | Authority |
|---|---|---|
| *dominium* (4 / 2), *dominus* "owner" (II. 13 *cum non habeat alium dominum nisi Fratres*) | ownership in the property sense / dominion for lordship; owner | rulings 365–366, 394 |
| *proprietas* (6 / 2), *usus* (8 / 7), *abdicatio proprietatis* (I. 1) | ownership; use; abdication of ownership | rulings 374 (ii–iii) |
| *pecunia* (22 / 27), *per interpositam personam* (1 / 3) | money; "by an interposed person" | ruling 394 |
| *loculi* (1 / 1) | purses | ruling 367 |
| *ius* (4 / **29**) / *lex* | right / law (Pars II's canon-law *ius*: *ius suum cuique*, *iura privilegiorum*, *iura plebanorum*) | ruling 374 (iii) |
| *paupertas* (14 / 8), *mendicare / mendicitas* (16 / 12), *eleemosyna* (15 / 13) | poverty; beg / begging; alms | Opusc. XI |
| *religio* (73 / 23) | by sense: the religious life / religious order / religion | ruling 374 (iv) |
| *praelatus* (2 / 17), *praelatio* | prelate, prelacy | ruling 374 (iii) |
| *perfectio* (12 / 3), *status* | perfection; state | ruling 374 (i, iii) |
| *vacare / vacatio* (4 / 2): I. 1 *contemplationi … vacant*, *spiritualis vacationis*, *orationi … vacabat* | have leisure / leisure, never "rest" | ruling 374 (viii) |
| *Fratres*, *Regula*, *magister*, *nuntius* (5 / 3), *conscientia*, *studiosus / curiosus*, *labor manuum* | the Friars; the Rule; master; messenger; … | rulings 394, 403 |
| *officium* | office | ruling 369 |
| second person: the objector's *vos* | "you"; no "thou" outside quotations | ruling 374 (ix) |
| Scripture (Matt. 5:14, Prov. 25:4, I Pet. 3:15, Matt. 11:6, Ps. 17:26, II Tim. 3:1, Luke 21:37, Ps. 41:9, Deut. 23:25, I Tim. 4:8, Luke 14:29, Heb. 13:17, Wisd. 2:15, Acts 20:29, Jos. 1:12 …) | Douay, leaning to Quaracchi's word, disclosed | ruling 378 |

### New in this work (each with a recommendation)

| Latin (≈ hits) | ⭐ Recommendation | Why |
|---|---|---|
| ***determinatio / determinare*** (title, codd. incipits) | **determination** | the schools' word for a master's settling of a question |
| ***otium*** (2 / 0): I. 1 *interrumpat otium contemplandi*, *in otio corporis* | **"leisure"** at I. 1 (*otium contemplandi* is the good the Friars keep), "idleness" kept elsewhere (*otiosus*, I. 11) | ruling 42 ("idleness") would make Francis's contemplative leisure a vice; Decision 9 |
| ***plebanus*** (3 / 9) | **parish priest** | no corpus precedent ("curate" occurs only as an adverb) |
| *cura animarum*, *ordinarie* (I. 2) | the care of souls; "by ordinary right" | "care of souls" ×2 in vol8 |
| *decimae et oblationes* (0 / 3) | tithes and offerings | — |
| *iurisdictio* (5 / 1) | jurisdiction | — |
| *Sedes apostolica* | the Apostolic See | 7 × in `bon-apol-*` |
| *iudices et conservatores* (II. 12) | judges and conservators | the canonical office (*iudex conservator*) |
| *privilegium* (0 / 6) | privilege | — |
| *conventus* (1 / 8) | **convent** (*magnos conventus*, II. 15; I. 6) | the 13th-c. Franciscan word; not "friary" |
| *Ordo Poenitentium* (II. 16) / *Beginae* | the Order of Penitents / Beguines (n. on Bonelli via the Prolegomena) | — |
| *Ordo sanctae Clarae* (II. 17–18) | the Order of St Clare | — |
| *dyscoli* (I. 17) | **the unruly** | — |
| *praecedentia* (II. 20) | precedence | — |
| *procurator* (2 / 2; II. 13) | procurator | Gregory IX's *Quo elongati* sense, beside *nuntius* "messenger" |
| *Respondeo.* / *Item quaero:* / *Quaeritur, …* | "I answer." / "Again I ask:" / "It is asked, …" | the corpus formulae table |
| *Qᴜᴀᴇsᴛɪᴏ N.* / `PARS I.` | "Question N." / "Part I." | headings Englished, as in the Vol V QD (ruling 16 is for `OPUSCULUM` only) |
| *Expliciunt Determinationes Quaestionum circa Regulam.* | "Here end the Determinations of Questions concerning the Rule." | `bon-trib` precedent |

## Proposed manifest (for Wilson's OK)

**Ruling 3** asks for the capitulum's equivalent, fixed by evidence. The quaestio is the citation unit (above), but at
≈ 520 words it is half a page, so one chunk per quaestio would be **49 chunks** of 0.2–3 pp with 49 boundary leaves.
Each part whole would be ≈ 19 pp, past the largest chunk the corpus has built (`bon-qsc-q4`, 11 pp). **⭐ Groups of
consecutive whole quaestiones, cut on quaestio boundaries, ≈ 4–6 pp and ≈ 3.5–4.7K words each, never crossing the
part boundary — EIGHT chunks.** The Vitis / Soliloquium range-id form (`bon-vit-add4-n50-63`, `bon-sol-c1-n1-9`),
with the part in the id. I. 9's own admission that the order is loose (*modo de hoc, modo de alio*) is why the cuts
follow size, not topic.

| Chunk | Div. | Pages | Quaestiones | ≈ words | ≈ notes (PRED) | Boundary leaf at its end |
|---|---|---|---|---|---|---|
| `bon-det-p1-q1-6` | 1 | 337–342 | Prologus (display stack, n. 1 on `PARS I`) + I. 1–6 | 4.4K | 55 | p. 342 (q. 7 heading mid-leaf) |
| `bon-det-p1-q7-14` | 1 | 342–347 | I. 7–14 | 4.7K | 50 | p. 347 (q. 15) |
| `bon-det-p1-q15-19` | 1 | 347–351 | I. 15–19 | 3.5K | 40 | p. 351 (q. 20) |
| `bon-det-p1-q20-27` | 1 | 351–356 | I. 20–27 | 4.5K | 50 | **p. 356, measured: 5 / 4** |
| `bon-det-p2-q1-3` | 2 | 356–360 | `PARS II.` + II. 1–3 | 4.1K | 40 | p. 360 (q. 4) |
| `bon-det-p2-q4-9` | 2 | 360–365 | II. 4–9 | 4.3K | 45 | p. 365 (q. 10) |
| `bon-det-p2-q10-16` | 2 | 365–369 | II. 10–16 | 3.8K | 40 | p. 369 (q. 17) |
| `bon-det-p2-q17-22` | 2 | 369–374 | II. 17–22 + Explicit | 4.2K | 45 | work end |

- **Every interior boundary is a shared leaf** (each quaestio opens mid-page). The p. 498 rule decides each hand-off
  by body anchor; only p. 356 is measured. **Re-ask it on the plate at 342, 347, 351, 360, 365, 369**, and fix each
  span's end positively from the next chunk's heading.
- **Frontmatter:** `work: determinationes-quaestionum`, **`division: 1 | 2` (the pars)**, `type: quaestiones`, a new
  **`quaestiones: "1-6"`** range field (no `paragraphs:` — there are no paragraph numbers), `attribution:
  "minus-certum"` on the four Pars II chunks only. Inside a chunk, `### Quaestio N.` + the italic rubric per quaestio,
  so each quaestio is addressable. → Decision 3.
- **Registry:** `WORKS["determinationes-quaestionum"]`: book 34, tome 8, `classis: VOL8_CLASSIS_II`, title
  *Determinationes quaestionum circa Regulam Fratrum Minorum*, **initial `C`** (*Cum inter alios*), `divisionLabel:
  "Partes"`, divisions 1 *Pars I* / 2 *Pars II*, `countLabel: "two parts, 49 questions"`; meta row `titleEn`, genre
  **"Questions"**, `unit: ["question", "questions"]`; a `buildWorkChunkTitle` branch rendering "P. I, Qq. 1–6"; the
  `minus-certum` value added to `CHUNK_ATTRIBUTIONS` with its status line, built with `bon-det-p2-q1-3`, not before.
  Rows as each chunk lands: `KNOWN_TOTALS_VOL8`, the ledger lines, the census prefix `bon-det`.

## Burn estimate (hard stop 6)

Basis (none of it measured per chunk): Opusc. XII ≈ 0.18M build / 0.17M gate / 0.10M apply for 6 pp and 5.6K words
(**ruling 411 records these as ESTIMATED**, not measured); the Apologia, 15 chunks / 98 pp with Sonnet, ≈ 9.7–12M
all-in at 105–130 tok / word (ruling 385, also estimated). Per Sonnet chunk the fixed cost (briefing, CLAUDE.md greps,
rulings, registry, suite) is ≈ 0.06M; the rest scales with text: (0.18 − 0.06) M / 5.6K words ≈ 21 tok / word.

| Item | est. | range | arithmetic |
|---|---|---|---|
| 8 chunks + registry rows | **≈ 1.2M** | 0.95–1.7M | 8 × 0.06M + 33.4K words × 21 tok ≈ 0.48 + 0.70; upper end for the 49 rubrics, 8 shared-leaf splits and the new field / attribution code |
| work-close gate | **≈ 0.35M** | 0.25–0.5M | between Opusc. XII's 0.17M (6 pp) and the Apologia gate's 0.4–0.6M (98 pp) |
| applying its rulings | **≈ 0.15M** | 0.1–0.25M | docket + `VOL8_WORKS` commit |
| **total** | **≈ 1.7M** | **1.3–2.45M** | |

Cross-check: the Apologia's all-in rate (105–130 tok / word) would give 3.5–4.3M; Opusc. XII came in at ≈ 80 tok /
word (≈ 2.7M here). ⭐ Plan on **≈ 1.7M, and stop to re-ask if the first two chunks run past 0.4M together.** The
scouting itself ≈ 0.2M. One agent per step, sequential. ⭐ **Sonnet** for all three (rulings 361, 388; the register is
almost wholly Opusc. XI–XII's, the form is objection-and-answer with no new structure beyond the grouping).

## Traps (do not re-derive)

- **The anchor is on `PARS I¹`** (p. 337 n. 1); `PROLOGUS.`, `PARS II.` and the `OPUSCULUM` stack are unanchored.
- **No paragraph numbers in the whole work.** Do not invent them; the quaestio is the address.
- **Rubric anchors differ quaestio by quaestio** (I. 1 n. 1 on the rubric; I. 26 none; I. 27 n. 7). Read each.
- **Pars II's rubrics are the editors'** (p. 356 n. 6); Pars I's come from codices A B C.
- **II. XIII and II. XIV are side by side at the head of p. 367** (one text-layer line); XIII fills the left column.
- **p. 356 is shared: nn. 1–5 Pars I, nn. 6–9 Pars II**; its running head already says `PARS II.`
- **p. 374 nn. 1–2 say `pag. 356, nota 1`; they mean n. 6.** Prolegomena § 3 c says `pag. 355, nota 6`.
- **Corrigendum: p. 338 n. 12 `II. Tim. 3, 11` → `3, 1`**; Prolegomena LXX: cod. Helm. **680**.
- **Pars II has no codex.** Its apparatus is edd. 1–3 and Vat. only; do not look for sigla.
- **p. 357 n. 7 is about Opusc. XIV's authenticity**, not this work's: render it, do not carry its verdict here.
- **The text-layer folios lie:** `343` for 345, `330` for 350, `334` for 354, `336` for 356, `338` for 358, `363` for
  365; and p. 345's running head is unread, so a naive head count is one leaf short after L70145.
- ***otium contemplandi* (I. 1) is the good sense** (Decision 9); *vacare* is governed (have leisure).
- **Gutters alternate ≈ 1145 / ≈ 950** by verso / recto; p. 374 needs a body-rows window.

## Plates

- **Extracted this session** (300 dpi, `raw/vision/vol8/`, gitignored, **left in place for the build**): **pp. 338,
  344, 345, 355, 356, 357, 366, 367, 373, 374, 375** (11 leaves). pp. 337 and 758 pre-existed and were read.
- Prolegomena PDF 75–76 (pp. LXIX–LXX) rendered at 130 dpi (and PDF 76 at 300 dpi for the digits) to the session
  scratch dir only, not the repo.
- Nothing deleted. After the work-close gate pp. 337–374 can go (ruling 409's pattern); keep p. 375 for Opusc. XIV.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build Opusc. XIII (8 chunks + work-close gate + applying its rulings, ≈ 1.7M tokens, range 1.3–2.45M),
   one Sonnet agent per step, sequential — which model, and go?** ⭐ **Sonnet go**. *Alt:* Opus go (same tokens, higher
   price); hold.
2. **Manifest: EIGHT chunks of whole consecutive quaestiones, cut on quaestio boundaries, never across the part
   (`bon-det-p1-q1-6` · `p1-q7-14` · `p1-q15-19` · `p1-q20-27` · `p2-q1-3` · `p2-q4-9` · `p2-q10-16` · `p2-q17-22`),
   Prologus folded into the first?** ⭐ **yes**. *Alt:* one chunk per quaestio (49); six larger chunks (≈ 6 pp).
3. **Frontmatter: `division` = the pars (1, 2), a new `quaestiones: "a-b"` field (no `paragraphs:`), `### Quaestio N.`
   heading + rubric inside the chunk, chunk title "P. I, Qq. 1–6"?** ⭐ **yes**. *Alt:* reuse `paragraphs:` for the
   quaestio range.
4. **English title "Determinations of Questions concerning the Rule of the Friars Minor", slug
   `determinationes-quaestionum`, book id 34, divisions "Part I" / "Part II", countLabel "two parts, 49 questions",
   genre "Questions", unit "question"?** ⭐ **yes**.
5. **Pars II labelled with a new chunk-level attribution `"minus-certum"` (status line from Prolegomena § 3 c, *minus
   certum … saltem quoad integrum opusculum*; one lost codex in each chunk's Notes); Pars I unlabelled?** ⭐ **yes**.
   *Alt:* Vol VII's `dubium`; no label, Notes only.
6. **The editors' long notes rendered in full (p. 337 n. 1, p. 356 n. 6, p. 357 n. 7), plus one `tr-headings` note in
   `bon-det-p2-q1-3` saying Pars II's rubrics are the editors' (ruling 242's form)?** ⭐ **yes**.
7. **Corrigendum p. 338 n. 12 (`3, 11` → `3, 1`) applied at build and recorded; the slips (p. 374 nn. 1–2 `nota 1`,
   Prolegomena `pag. 355`, p. 356 n. 6 `c. I. § 13` once checked) transcribed as printed and stated in Notes (ruling
   375's class)?** ⭐ **yes**.
8. **The Opusc. XI and XII rows bind as tabled under "Governed" (rulings 374, 394, 403)?** ⭐ **yes**.
9. ***otium contemplandi* (I. 1) → "leisure", a disclosed departure from ruling 42 ("idleness") at the good-sense
   sites only?** ⭐ **yes**. *Alt:* "idleness" everywhere.
10. **New register rows as tabled** (*determinatio*, *plebanus* "parish priest", *conventus* "convent", *iudices et
    conservatores*, *dyscoli* "the unruly", the formulae, the Explicit …), provisional until the gate? ⭐ **ratify**.
11. **One work-close gate at p. 374, no shakedown (38 pp, under the ≈ 100 pp trigger)?** ⭐ **yes**.
12. **Deploy reminder (no answer needed now):** Opusc. XII's close is unpushed and undeployed (412 / 413 not approved);
    both may ride with Opusc. XIII's close, each on Wilson's separate OK.
