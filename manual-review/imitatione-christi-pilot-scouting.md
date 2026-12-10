# Opusc. XXII *Epistola de imitatione Christi*: mini-pilot scouting (2026-12-10)

Ruling 637 (Wilson, 2026-12-10: "Continue", taken as go on the recommended model). Scouting only: no chunk built, no registry, ledger, `index/*.tsv` or site code touched; nothing pushed or deployed; no plate deleted.
Facts are labelled **PLATE** (read on the 300 dpi leaf, whole leaves at 0.6x, one digit pair at 2x; the builder re-reads at 1x and the digits at 4-5x), **TEXT LAYER** (`raw/doctorisseraphic08bona_djvu.txt`, band **L93892 to L94563**, **4,593 words**, apparatus included, against the setup sheet's 4.6K; prediction only) or **PRED**. Format follows `epistola-memorialia-pilot-scouting.md` (Opusc. XXI). Decisions are numbered 1-10, so **ruling = 638 + decision number (639-648)**. Anything with no precedent is marked **NO PRECEDENT**.

## Identity and offsets (PLATE)

- **Work = pp. 499-503, five leaves, a fresh-leaf start and a fresh-leaf successor.** p. 499 is a display leaf: `OPUSCULUM XXII.` (about 0.11 of the leaf) / **`EPISTOLA DE IMITATIONE CHRISTI ¹`** (anchor on the title, n. 1, about 0.17) / ornamental rule (0.21) / white / ¶ 1 `1. Frater, beatus Augustinus loquebatur sic ad Dominum Iesum Christum ...` at about 0.33. No running head on p. 499 and no `PROLOGUS.` heading (unlike XXI).
- **+132 holds on all four folio-bearing leaves, pp. 500-503** (printed folio read in each running head: 500, 501, 502, 503; the extraction tool's `+132` returned the matching leaf each time; PDF 632-635). p. 499 (PDF 631) and p. 504 (PDF 636) are display leaves with no folio.
- **Running heads** read `OPUSCULUM XXII. EPISTOLA DE IMITATIONE CHRISTI.` on pp. 500-503: the full title form, no paragraph number, no incoming-unit name (the XX shared-leaf trap does not arise; no later work shares a leaf).
- **END (PLATE):** p. 503. The last body words are `... Vale in Domino et ora Deum pro me.` (right column, about 0.22), then the centred small-caps **`EXPLICIT EPISTOLA DE IMITATIONE CHRISTI.`** (about 0.25), a rule (0.285), footnotes 1-5 to about 0.43, white to the foot, and a **tailpiece ornament at about 0.65** (an ornament is not a work-close signal by itself, `bon-qsc-q3` (f); here it stands under a printed Explicit, which is). **p. 504 is Opusc. XXIII's display leaf** (`OPUSCULUM XXIII.` / `LEGENDA SANCTI FRANCISCI ¹` / `PROLOGUS.` at about 0.33, ¶ 1 `Apparuit gratia Dei Salvatoris nostri`): no overlap, no shared leaf. TEXT LAYER agrees: Explicit L94531, XXIII's title L94566. Index (L171): `XXII. Epistola de imitatione Christi ... 499`. **Work = pp. 499-503.**
- **Plates extracted this session** (300 dpi, 2130x3317, `raw/vision/vol8/`, gitignored, **left in place**): **pp. 500-504** (p-499 pre-existed). **p-504 is Opusc. XXIII's display leaf, kept for its pilot** (the p-491/p-499 precedent). Downscaled 0.6x reading copies are in the session scratch directory only.

## Structure (PLATE)

One letter, no headings inside it. **Sixteen numbered paragraphs `1.`-`16.`** (period, no restart), then an **unnumbered closing paragraph**, then the printed Explicit.

| Part | Where (leaf, fraction of leaf height) | Printed form | Notes |
|---|---|---|---|
| Title block | 499 (0.07-0.21) | display; anchor ¹ on `CHRISTI` | n. 1 |
| ¶ 1 | 499 L (0.33) | opens on a quotation of "Augustine" (*Scio, Domine, quod ingratitudo ...*, Soliloq. animae ad Deum c. 18) | 499 nn. 2-4 |
| ¶¶ 2-3 | 499 | ¶ 3 announces **five ways** of Christ's life: *profundae humilitatis · extremae paupertatis · perfectae caritatis · immensae patientiae · admirabilis obedientiae* (italics) | 499 nn. 5-9 |
| ¶ 4 *Primo ... humilitatis* | 500 L (0.19) | marginale `Primo, de via humilitatis.` | 500 nn. 1-3 |
| ¶¶ 5-6 | 500 | exempla from the *Vitis Patrum*; **¶ 6 carries a second, unnumbered paragraph** (*Item, fuit petitum a quodam sancto Patre ...*) | 500 nn. 4-12 |
| ¶ 7 *Secundo ... paupertatis* | 501 L (0.17) | Bernard quotation, n. 2 | 501 nn. 1-3 |
| ¶ 8 | 501 L (0.28) | Francis asked what leads a man to perfection: poverty | 501 n. 3 |
| ¶ 9 *Tertio ... caritatis* | 501 L (0.32) | `In hoc cognoscent omnes` | 501 n. 4 |
| ¶¶ 10-11 *Quarto ... patientiae* | 501 R (0.07) to 502 L (0.08) | ¶ 11 ends on p. 502 (3 lines) | 501 nn. 5-10 |
| ¶ 12 *Quinto ... obedientiae* | 502 L (0.12) | `factus est obediens usque ad mortem` | 502 nn. 1-2 |
| ¶¶ 13-14 | 502 | ¶ 13 exemplum from the *Vitis Patrum*; ¶ 14 on prayer, Francis quoted | 502 nn. 3-6 |
| ¶ 15 | 502 R (0.28) to 503 L | silence and solitude; **a second unnumbered paragraph inside ¶ 15** (*Invenitur in Vitis Patrum, quod « abbas Arsenius ...*), the quotation running over p. 503 | 502 nn. 7-9; 503 nn. 1 |
| ¶ 16 | 503 L (0.13) | `Item, invenitur in dictis Vitis sanctorum Patrum` (Macarius), quotation closes in the right column of p. 503 | 503 nn. 2-3 |
| closing paragraph | 503 R (0.08-0.22) | **unnumbered, no heading**; begins *Si ista servaveris, carissime ...*, ends *Vale in Domino et ora Deum pro me.*; marginale **`Conclusio.`** beside it | 503 nn. 4-5 |
| `EXPLICIT ...` | 503 (0.25) | small caps | 0 |

**Notes per leaf (PLATE, counted note by note): 499: 9 · 500: 12 · 501: 10 · 502: 9 · 503: 5 = 45 notes.** Density **9.8 per 1K words** (XXI: 13.7). Sigla: **A B C** (D appears in the elenchus, not seen on these leaves at 0.6x), `ed. 1` (the 1484 printing), `Vat.` (Vatican/Bonelli), `textus originalis` (the *Vitis Patrum* source text, cited `Libr. V. libell. 15. n. 72`, `III. n. 190` etc.). **Codex B stops at ¶ 5** (p. 500 n. 5, *quibus verbis B finit*; the elenchus says the same), so B cannot be cited after p. 500: check at build. Long notes: p. 500 n. 4 (Vitis Patrum, 14 lines) and n. 11 (Wadding on Ioannes Firmanus), p. 502 n. 3 (Vitis Patrum, textual), p. 501 n. 1 and n. 2 (about 8 lines each). The **marginale `Conclusio.`** on p. 503 is a marginal gloss, NOT a printed heading (XXI's `CONCLUSIO.` was).

`KNOWN_TOTALS_VOL8` rows (PRED, for the builder): 499: 9, 500: 12, 501: 10, 502: 9, 503: 5.

## Gutter runovers, page-crossings, block/anchor (PLATE)

- **Gutter runover (1):** **p. 502 n. 4** (anchor *sacrificium ⁴*, left column; the left block ends *... propriam voluntatem, et* and the right block opens *hoc est quod magis placet Deo quam aliud ...*).
- **Page-crossing footer runovers (2, BOTH read on the plate; the setup's XXI sheet had none):** **p. 500 n. 12** (anchor *Dei ¹²*, last line of the right column; the entry begins at the foot of p. 500's right block, *... via autem humilitatis haec est, ut labores corporales assumi debeant, et*, and completes in the **head of p. 501's LEFT footer block**, unnumbered, ending *... sine intermissione Deum ». Cod. A: Et dixit ... omnibus.* above p. 501's own n. 1); **p. 501 n. 10** (anchor *inimici ¹⁰*; the entry ends the right block at *... humilitatem illius monachi, qui prostratus in terram veniam postu-* and completes in the **head of p. 502's LEFT footer block**, *labat a fratre suo, non praevalui in eis ...* above p. 502's own n. 1). Each is counted on the leaf where it opens and changes no numbering: **p. 501 and p. 502 each open mid-sentence; do not invent an n. 0 or shift the numbers.** Ledger lines (PRED): `bon-imit	p.500 n.12:page` · `bon-imit	p.501 n.10:page` · `bon-imit	p.502 n.4:gutter`.
- **Block and anchor come apart (state both in `## Notes`; read anchors only):** **p. 499 n. 6** (anchor *eum ⁶* is in the LEFT body column, *ut laudes eum ⁶ et diligas eum*; the entry prints at the head of the RIGHT block); **p. 503 n. 3** (anchor *oratione ³ »* is in the RIGHT column; the entry prints in the LEFT block, the `bon-memor-spec` p. 493 n. 7 shape). pp. 500, 501, 502: block and anchor agree (500 nn. 1-5 left / 6-12 right; 501 nn. 1-4 / 5-10; 502 nn. 1-4 / 5-9).
- **No shared leaf, no seam.** The only seam is the whole-leaf start (p. 499) and end (p. 503).
- **Worn-digit and OCR traps (do not adopt a digit from the TEXT LAYER):** the raw prints `pag. H8` for p. 118 (p. 499 n. 2), `c. l-i. n. 28` for `c. 14. n. 28` (p. 502 n. 4 `Moral. c. 14`), `Scrm.`, and the usual `l`/`1`/`I`/`H` mix. Every `pag. N`, `n. N`, `libell. N`, `Libr. N`, `d. 45. a. 3. q. 1` and the Wadding `an. 1272. n. 23` is read off the plate at 4x. **p. 500 n. 11 (`anno suae aetatis tertio decimo`, `Wadding. ad an. 1272. n. 23`) and the three `III. n. 190` / `V. libell. 2. n. 3` / `V. libell. 15. n. 10` references (p. 502 n. 9, p. 503 n. 1)** are where a swap would silently pass: the two `n. 190`s must agree.

## Marginalia (PLATE, about 24, a count at 0.6x to be confirmed)

p. 499: left 2 clipped (`...tauda ...itudo.`; `...enefi- ...icium ...ionis.`), right 2 (*Vocatio ad officium Angelorum.*; *Christum imitare in quinque virtutibus.*); p. 500: left 3 (*Primo, de via humilitatis.*; *Notandum.*; *Exemplum.*), right 1 clipped (`Alia e... pla...`); p. 501: left 2 clipped (`...do, de ...aoper-...`; `...io, de ...ritatis.`), right 3 (*Exemplum.*; *Quarto, de via patientiae.*; *Exemplum.*); p. 502: left 2 (*Quinto, de via obedientiae.*; *Exemplum.*), right 6 (clipped `Am... ora...`, *Notandum.*, clipped `Amar... silentio.`, *Exemplum.*, clipped `Aliud ex...`, clipped `Tertii...`); p. 503: left 1 clipped (`...rtum.`), right 1 (*Conclusio.*). To `## Notes` under the standing rule, ruling 125 bracket form for the clipped ones. **Left margin clipped on pp. 499, 501, 503 and right margin on pp. 500, 502** (XX/XXI pattern); p. 503's left margin is smeared with a dark edge band. The **five way-glosses** (*Primo ... Quinto, de via ...*) are the editors' structural map and echo the body's own ordinal openers.

## Worn-type risk (ruling 501, as unified by 607 and 628)

- **Lighter than XX, comparable to XXI.** Body and footers read at 0.6x with no non-word forms noticed on a first pass of pp. 499-503. The 501 test is still built in at <= 2x with the one-letter-swap screen, per 607; clear non-words restored as printed and flagged "(so printed)", the borderline band recorded only (628). **Marked at risk (read at 1x-2x):** p. 500's footnotes 4 and 11 (dense small italic, long), p. 501's footnote 5 (Libr. III n. 181 ...), p. 502's footnotes 1-3 (`Phil. 2, 8`, `Libr. V. libell. 14. n. 19`, `Cfr. III. n. 141`), the p. 503 left margin, and the digit pairs 1/4 and 5/3 (**see the Quaracchi-slip trap below**).
- Gutter not measured; **profile by region** (`tools/gutter-profile.py`, `bon-itin-c7` region rule) on **p. 499** (display + two-column body + footers, three regions at different measures) and **p. 503** (body to 0.22, Explicit centred, footers 0.29-0.43, white lower leaf). pp. 500-502 are plain two-column leaves.

## Authenticity (Prolegomena, TEXT LAYER L11145-L11172, `Opusculum XXII.` § 1-2; the plate was not pulled, so the builder confirms the quoted Latin and the page before a Notes line quotes it)

**The editors' verdict is guarded, not confident (unlike XXI).** The work is published from the Vatican codices and the editions *Bonelli, Supplem. III col. 1132 (first editor)*, and:

- Only **four** codices (A Paris 18327 *Epistola alia eiusdem ad quemdam iuvenem*; B Naples VII.F.35 *tractatus pulcherrimus domini Bonaventure*, ends at ¶ 5; C Naples XIV.C.35; D Rome S. Isidori 68 *Epistola beati Bonaventure de imitatione Xti Iesu*) and `ed. 1` (c. 1484), plus Bonelli's lost Isidori manuscript from Wadding's *anecdota*. (Sigla for XXII are the elenchus's own, "Pro opusculo XXII", L16260: A B C D + the Bonelli edition.)
- **The decisive sentence:** *Cum ad auctoritatem Waddingi et Bonelli accedat etiam testimonium plurium codicum et substantia doctrinae propositae bene conveniat cum Bonaventuriana, ausi non sumus hanc Epistolam expungere ex catalogo Operum seraphici Doctoris.* And, qualifying it: *Nolumus tamen negare, fieri potuisse, quod forma huius Epistolae, cuius substantia fortasse ex aliquo sermone S. Bonaventurae ab alio auctore deprompta sit, ab aliena manu postea non parum fuerit mutata et transformata.* Bonelli's hypothesis is that the author adapted his style to the simplicity of a Friar. The editors also note that a quotation attributed to the work by Bernardino de Bustis (*In omnibus virtutibus ... clarissimum speculum*) is **not in it** but in David of Augsburg.
- **Verdict:** kept among the works, **expressly less certain, and with an openly stated possibility of a later reworking.** The label set has an exact-enough fit: **`minus-certum`** (ruling 418; Determinationes Pars II, kept among the genuine works but judged less certain, *saltem quoad integrum opusculum*; the editors' suspicion of altered passages goes in Notes). Not `spurium` (the editors will not expunge it), not `interpolatio` (no passage is marked foreign), not `adauctum` (no foreign text is rendered into the body). **NO PRECEDENT** for applying `minus-certum` to a whole work (ruling 418 used it for a Pars). Alternative: **no label** + a Notes line (the XIX/XXI treatment), which would understate the editors. -> Decision 5. (If adopted the `CHUNK_ATTRIBUTIONS` comment in `build-content.mjs` needs a line for this work, a site-code change at the build, not now.)
- **Title trap:** this is **not** Thomas a Kempis's *Imitatio Christi*; the editors say so themselves in the same passage. The English title "Epistle on the Imitation of Christ" is Quaracchi's own; one Notes line records it so the reader does not read the Kempis tradition into the title.

## One home (grep of every `vol*/` directory, `index/`, `manual-review/`, `tools`)

- **No chunk in the repo contains this text or any translation of it.** Hits for *Arsenius* are Vol III/IV Sentences and `vol5/bon-don-c7`, and the `bon-pvs-c3-4` note p. 117 n. 3 (Arsenius's *Me saepe poenituit, tacuisse nunquam*), none a duplicate; hits for *Vitis Patrum* are the *Regula novitiorum*, *De perfectione vitae*, *Vitis mystica*, *Expositio super Regulam*, all other works quoting other passages.
- **Sister texts (not duplicates):** *De perfectione vitae ad sorores* (`bon-pvs`, quotes the same Bernard sermon and Arsenius saying), the *Regula novitiorum*, the *Epistola de XXV memorialibus* (Opusc. XXI, also a spiritual letter to a Friar; the editors compare it with this one in the Prolegomena). Link-free; one `## Notes` line at most.
- **Rule of St Francis quotations: the work contains none.** The guillemets in the body quote the *Vitis Patrum* (¶¶ 6, 13, 15, 16), Bernard (¶ 7), Gregory (¶ 1) and "Augustine" (¶ 1). I ran `python3 tools/rule-concordance.py lookup` on four phrases that echo the Rule's language (*Omnia vilia officia de domo facias*, *Quicquid enim desiderant sine dilatione percipiunt*, *Oratio te faciet esse humilem, patientem et obedientem*, *sicut ille ambulavit*): **all NOT a substring of the Rule/Bull** (nearest 0.05-0.12, `bon-exreg-c1`, `c2-n1-12`, `c3`: weak). **Expect `rule-concordance.py check` = 0 fragments**; the builder runs it.
- **Cross-references out of the apparatus (PRED; each resolves or is exempt):** p. 499 n. 2 `supra pag. 118, nota 6` -> **`bon-pvs-c5-6`** (p. 118 n. 6, Bernard *Serm. 51. in Cant. n. 6*: exists; **see the Quaracchi-slip trap**); p. 501 n. 2 `supra pag. 113, nota 4. et 10.` -> **`bon-pvs-c3-4`** (both notes exist, Bernard *Serm. 1. in Vigilia Nativit.* and *Serm. 3. in Tempore Resurrectionis*); p. 502 n. 4 `supra pag. 394, nota 7` -> **`bon-exreg-c1`** (p394-7, Gregory *XXXV. Moral. c. 14. n. 28*: exists, matches); p. 502 n. 7 `supra pag. 117, nota 3` -> **`bon-pvs-c3-4`** (p117-3, Arsenius: exists); p. 500 n. 9 `Bonav., IV. Sent. d. 45. a. 3. q. 1. seqq.` -> **`bon-sent-IV-d45-a3-q1`** (exists, vol4). **Forward references to Opusc. XXIII (not built):** p. 501 n. 3 `infra Opusc. XXIII. Legenda S. Francisci, c. 7`, p. 502 n. 4 `c. 6`, p. 502 n. 6 `c. 10` (three sites; unresolvable until XXIII is built: transcribe as printed, add a `build-citations.py` exemption if the scanner flags them, re-resolve at XXIII). Outside the repo (render in full): *Vitis Patrum* (Rosweyde/Migne PL 73 *libell.* citations, p. 500 nn. 4, 12; p. 501 nn. 1, 5, 10; p. 502 nn. 3, 7, 9), Soliloq. animae ad Deum c. 18 (p. 499 n. 2), Gregory *Hom. in Evang.* 9 n. 1 (p. 499 n. 4), Wadding *Annales ad an. 1272* (p. 500 n. 11), Moschus *Pratum* (p. 500 n. 6).

## Corrigenda p. 758 (TEXT LAYER L143085 ff.; the page was read on the plate for XXI at about 1x and the list is the same)

**No row in the Tome VIII Corrigenda et Addenda list touches pp. 499-503.** The page-numbered rows in order are ... 446 nota 4 · 483 nota 4 · 483 nota 9 · 484 col. II lin. penultima · **509 col. I lin. 40** (`pro aiiuls lege laiius`) · 525 nota 6 ...: **the list passes from 484 to 509**; the 509 row is Opusc. XXIII's. **Corrigenda rows for pp. 499-503: none.**

## Traps and "(so printed)" sites (do not re-derive)

- **⚠ A probable Quaracchi-side digit slip, p. 499 n. 2 (found at 2x, not settled):** the note prints *Cfr. Bernard., Serm. 41. in Cant. n. 6. supra pag. 118, nota 6 allegatus*, but the cited note (`bon-pvs-c5-6` p118-6) reads **Serm. 51.** in Cant. n. 6. The leading digit of `41` is the 1-vs-4 class of `bon-qsc` (the glyph carries a heavy top flag; two of the 118's `1`s on the same line look the same) and may be a printed `51` read as `41`, or a true Quaracchi slip (precedent: `bon-qsc-q2` p. 8 n. 7 `pag. 1`; `bon-qsc-q4` p. 17 n. 4). **The builder reads it at 5x and transcribes AS PRINTED, logs it, non-blocking.** The 5-read-as-3 and 1-vs-4 calibrations bind.
- **¶ 6 and ¶ 15 each carry a second, UNNUMBERED paragraph** (*Item, fuit petitum ...*; *Invenitur in Vitis Patrum ⁹, quod « abbas Arsenius ...*): kept as separate paragraphs in both languages with no number supplied (the `bon-pvs-c3-4` Cap. III ¶ 2 and `bon-epoff` precedents).
- **Nested and gutter-crossing guillemets.** ¶ 13's quotation (*« quidam sanctus Pater dixit ... omnes autem alii habuerunt aliquid propriae voluntatis »*) is closed inside ¶ 13; ¶ 15's second paragraph opens `« abbas Arsenius, cum adhuc in palatio esset ...` and closes on **p. 503** (left column, `... haec sunt principia salutis ».`), containing its own direct speech (*Domine, dirige me ad salutem*; *Arseni, fuge homines*); ¶ 16's `« abbas Macarius dicebat fratribus suis: ... et sic intrabat in cellam suam ... permanens in oratione ³ »` **crosses the gutter on p. 503** and closes in the right column. A quotation boundary can fall in either column: read it on the plate, not from the raw (the raw's `»` and `.` are often swapped).
- **The five ordinals are the work's spine** (¶ 3 announces them; ¶ 4 *Primo*, ¶ 7 *Secundo*, ¶ 9 *Tertio*, ¶ 11 *Quarto*, ¶ 12 *Quinto*, each opening the paragraph on the way and keyed by the editors' marginale): transcribe each as printed (italics on the *via ...* phrase), keep the ordinal openers in English ("Second, our Lord's life was one of *extreme poverty*").
- **Printed Explicit** (`EXPLICIT EPISTOLA DE IMITATIONE CHRISTI.`, small caps): kept, translated "Here ends the Epistle on the Imitation of Christ." (rulings 600, 621).
- **Scripture** runs through the body in italics (1 Jn 2:6; Wis. 7:26; Luke 22:29; Jn 13:35; 1 Pet. 2:23; Phil. 2:8; Ps. 106:7; Ecclus. 3:20 in the body of ¶ 4, with Matth. 23:12 in p. 500 n. 3): Douay leaning to Quaracchi's word, disclosed (378). The quotation-boundary and `lumen` questions do not arise.

## Register (binding: 430 · 478/496/501/528/555/607/628 worn type · 494/521 Rule · 505/551/567/577/582/587 Narbonne register · **603 / 611 regnov register · 624 / 631 memorialia register**)

### Governed (no question for Wilson)

| Latin | Rendering | Authority |
|---|---|---|
| *obedientia / obediens / obedire* (¶ 12-16, *factus est obediens*; *admirabilis obedientiae*; *Sacrificium obedientiae*) | obedience, obedient, obey | 505, 567, 582 |
| *servire / servitium / servitia* (¶ 5 *in servitio Dei*, ¶ 10 *servire fratribus tuis*, ¶ 14 *in servitio Dei*, ¶ 15 *tempus servitiorum*, *Completo servitio*) | "serve" / "service" / "services" for the day's tasks and the service of God; **no *servitus* in this text**, so 631's "servitude" row is not engaged | 603, 631 |
| *quies / quietus* | "rest" / "quiet" (the verb *quiesce*, ¶ 16, is the one site: see decision 7) | 631 |
| *Scriptura* quotations | Douay leaning to Quaracchi's word, disclosed | 378 |
| *tu / carissime* second-person exhortation | "you", "dearest" with the imperative (the `bon-pvs`, `bon-epoff` register for a letter to a Friar) | corpus |
| *Frater Minor, Ordo, confrater* | "a Friar Minor"; "my fellow-friar" (check `bon-epoff`) | corpus |
| *Vitis Patrum / Vitae Patrum* | Latin kept in the apparatus (`Libr. V. de Vitis Patrum`); English **"Lives of the Fathers"** (ten attestations in vol8) | corpus |
| *sanctus Pater* (the desert Fathers) | "holy Father" | corpus (`bon-regnov`) |
| *Missa / Missas ecclesiae* (¶ 16) | "the Masses of the Church" | corpus |
| *caritas, patientia, paupertas, humilitas* | charity, patience, poverty, humility | corpus |
| *memoria* | not in play | n/a |

### New in this work (each with a recommendation; **no exact precedent** for any)

| Latin | ⭐ Recommendation | Why |
|---|---|---|
| ***gratia / gratiae* in ¶ 1** (*quanto sunt maiora beneficia, tanto oportet quod sint maiores gratiae*, *regratiari Deo*) vs ¶ 4 *magnam gratiam* | "thanks" (¶ 1, the pun on *beneficia / gratiae*) vs "grace" (¶ 4, 5, 6); *regratiari* "to give thanks in return" (corpus: 8 attestations) | NO PRECEDENT for the split inside one paragraph (¶ 1 *Cum enim augentur dona, rationes etiam crescunt donorum* is Gregory); disclose in Notes |
| ***officium*** (¶ 2 *officium Angelorum*; ¶ 4 *usque ad officium vilissimum*; ¶ 6 *omnia vilia officia de domo*; ¶ 14 not in play) | "office" (the Angels' office is praise) / "the lowliest service" / "menial tasks": one Latin root, three English by sense; the pun *officium Angelorum / vilissimum officium* is not carried | NO PRECEDENT; disclose |
| ***humiliare se / humiliatio / humiliavit*** | "humble oneself" / "humbling" / "humbled himself" (Douay Ecclus. 3:20 *humilia te in omnibus* "humble thyself in all things") | register; one root |
| ***consolatio / utilitas*** (¶ 10, the *Vitis Patrum* contrast between the Fathers' care for another's *consolationem et utilitatem* and our own) | "consolation" / "advantage" ("their own consolation and advantage") | NO PRECEDENT for the pair |
| ***quiesce*** (¶ 16, Arsenius *fuge, tace et quiesce*) | "be at rest" (the *quies* "rest" root, ruling 631; the *Vitis Patrum* Greek *hesychia* is not at issue); `tr-vacare` is not engaged (no *vacare* in the work) | follows 631; NO PRECEDENT for the verb |
| ***otiosus / otium*** (¶ 15 *ne in solitudine sis otiosus, quia otium in solitudine est valde periculosum*) | "idle" / "idleness" (XXI generalia *fugere otium* "idleness"; check at build) | corpus |
| ***speculum sine macula*** (¶ 3, Wis. 7:26) | "spotless mirror" (Douay "unspotted mirror", adjusted to Quaracchi's *sine macula*, disclosed) | 378 |
| ***Conclusio*** (marginale only) | "Conclusion", bracketed with the other marginalia, **not** a heading | NO PRECEDENT as a marginale |

## Chunk plan (rulings 575, 606 respected)

**One chunk.** (XIX built 7 pp. as one chunk; XXII is 5 leaves with a half-empty display leaf and a short final leaf, about **4.4 pp of text**, 45 notes, one letter, no internal heading, the setup sheet's "≈ 8 pp or less is ONE chunk". Splitting a 16-paragraph letter would break its five-way structure for no gain.)

| Chunk | Id | Content | Leaves | Notes | Sessions (606 cap) |
|---|---|---|---|---|---|
| 1 | `bon-imit` | display, title anchor ¹, ¶¶ 1-16, closing paragraph, printed Explicit | 499-503 | **45** (499: 9, 500: 12, 501: 10, 502: 9, 503: 5) | **2 recommended** (the cap is ≤ ~2½ pp per session on dense worn leaves; these leaves are lighter than XX, so a single session may be tried): **A = pp. 499-501 through ¶ 11** (¶ 11 finishes on p. 502 L 0.08, builder A completes it and records p. 502's runover head as owned by p. 501 n. 10) and **B = ¶ 12 to the Explicit, p. 502-503**, via `manual-review/draft-bon-imit/` + `STATE.md`; B registers and commits |

- **id `bon-imit` (suffix-less)**: no existing id begins `bon-imit`; a single-chunk work has no suffix (the `bon-epoff`, `bon-sand` pattern), the census blind-spot class (`check-vol5-census.py` normalises; ledger rows `bon-imit	p.500 n.12:page` etc. use the full slug). **Slug `imitatione-christi`**; **book id 43** (42 is `viginti-quinque-memorialia`, `site/scripts/build-content.mjs` L2475); **English title "Epistle on the Imitation of Christ"**; `WORKS` entry initial **`F`** (*Frater, beatus Augustinus*), genre **"Letter"**, `unit: ["paragraph", "paragraphs"]` (the cite unit is the ¶ number 1-16), `countLabel` **"a letter in 16 paragraphs"**; `type: opusculum`, division 1, **no `paragraphs:`** (575 precedent: no field for a one-chunk letter work). Frontmatter `attribution: "minus-certum"` if decision 5 is yes.
- **Rows owed at the build (not now):** `KNOWN_TOTALS_VOL8` 499-503 (9, 12, 10, 9, 5), the three ledger lines above, census prefix `bon-imit`, `index/works.tsv`, `index/authorities.tsv` at the gate, `VOL8_WORKS` at the work close, `tools/check-imit-register.py` (the `check-memor-register.py` shape) for the rows above.
- **Alternatives:** one session (a first-builder call, recorded; stop at the draft if it passes 2½ pp); two chunks split at p. 501/502 (not advised: breaks the five ways).

## Burn estimate (hard stop 6; measured against Opusc. XIX-XXI)

Measured: **XIX 5.6K words / 1 chunk ≈ 1.0M** (0.18M per 1K); **XXI 6.2K words / 2 chunks, 8 leaves ≈ 0.1-0.14M per leaf all-in** (projection 1.1M; the builds ran lighter than XX's worn leaves). XXII: **4.6K words, 5 leaves, 1 chunk, 45 notes, no Rule work, lighter worn type.**
Per leaf (5 x 0.10-0.14M) = **0.50-0.70M**; per word (4.6K x 0.13-0.18M) = **0.60-0.83M**; per note at XX's rate (0.013-0.016M) x 45 = **0.59-0.72M**.

| Item | est. | range | arithmetic |
|---|---|---|---|
| register briefing + the five cross-reference checks + the Quaracchi-slip read | **≈ 0.05M** | 0.03-0.07M | the table above; no Rule work |
| the chunk (one or two sessions, 45 notes) | **≈ 0.32M** | 0.24-0.45M | 4.4 pp at about 0.07M per page |
| registry, census, ledger, label (first builder's call) | **≈ 0.04M** | 0.03-0.06M | |
| work-close gate (register, notes, both page-crossings, Index, plate vs text) | **≈ 0.12M** | 0.08-0.18M | one chunk, 45 notes |
| applying its rulings + `VOL8_WORKS` | **≈ 0.05M** | 0.03-0.08M | a docket of about five |
| **total (build + gate + apply, excluding this scouting)** | **≈ 0.6M** | **0.45-0.85M** | the coordinator's 0.5-0.7M restated; **nearer the low end** (XXI's rate), the page-crossing runovers and the label code are the extras |

⭐ **Sonnet** for build, gate and apply (the register is XX/XXI's; Latin is plain devotional prose; no Rule work; rulings 361, 388, 465, 570, 597, 616). Not Opus: the one judgement call (decision 5) goes to Wilson before the build.
**Checkpoint: stop and ask if the build passes ≈ 0.4M or the projection passes ≈ 0.85M.** This scouting ≈ 0.2M (my estimate of total tokens processed, five leaf-reads, one crop and the text-layer reads; not a measured API figure). **No deploy rides on this** (ruling 488); a push is its own OK (638 is still unanswered).

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation; ruling = 638 + number)

1. **(639) Burn: build Opusc. XXII (ONE chunk `bon-imit`, 1-2 builder sessions + work-close gate + applying its rulings, ≈ 0.6M tokens, range 0.45-0.85M), one Sonnet agent per step, sequential, full manual second pass, the go covering the gate straight after the chunk (stop at its docket); checkpoint at 0.4M on the build or a projection over 0.85M?**
   ⭐ **Sonnet go**. *Alt:* Opus go; hold.
2. **(640) Manifest: ONE chunk `bon-imit` (pp. 499-503, 45 notes), two builder sessions per 606 (A = pp. 499-501 through ¶ 11, B = ¶ 12 to the Explicit) via `draft-bon-imit/` + `STATE.md`, B registers and commits?**
   ⭐ **yes**. *Alt:* a single session (stop at the draft past 2½ pp); two chunks.
3. **(641) Identity: id `bon-imit`, slug `imitatione-christi`, book id 43, English title "Epistle on the Imitation of Christ", initial F, genre "Letter", unit paragraph(s), countLabel "a letter in 16 paragraphs", `type: opusculum`, division 1, no `paragraphs:` (575)?**
   ⭐ **yes**. ⚠ **NO PRECEDENT** for the title word *Imitation* (one Notes line: not Thomas a Kempis). *Alt:* "Letter on the Imitation of Christ".
4. **(642) Structure: ¶¶ 1-16 as printed (numerals kept), the unnumbered second paragraphs of ¶ 6 and ¶ 15 kept unnumbered, the closing paragraph unnumbered and unheaded with its marginale `Conclusio.` in bracket form (NOT a heading), the five ordinal openers kept, the printed Explicit kept?**
   ⭐ **yes**. ⚠ **NO PRECEDENT** for a `Conclusio` that is only a marginale (XXI's was a printed heading); the rest follows 575, 600, 621. *Alt:* a `### Conclusion` heading (not advised: it supplies a heading the page does not print).
5. **(643) Authenticity: label `minus-certum` (ruling 418) with the status line quoting the editors (*ausi non sumus ... expungere* / *ab aliena manu ... mutata et transformata*), Notes lines on the four codices, the first editor Bonelli, the Bernardino quotation not found here, and the Kempis non-connection?**
   ⭐ **yes (label)**. ⚠ **NO PRECEDENT** for `minus-certum` on a whole work (418 used it for a Pars); the label needs a `CHUNK_ATTRIBUTIONS` comment line (site code at the build). *Alt:* **no label** + the same Notes lines (the XIX/XXI shape; understates the editors); `interpolatio` (not advised).
6. **(644) One home and cross-references: nothing in the repo duplicates this; five internal references resolve (`bon-pvs-c5-6` p118-6, `bon-pvs-c3-4` p113-4/10 and p117-3, `bon-exreg-c1` p394-7, `bon-sent-IV-d45-a3-q1`); three forward references to Opusc. XXIII (cc. 6, 7, 10) transcribed as printed and exempted until XXIII is built; the p. 499 n. 2 `Serm. 41` / `Serm. 51` question read at 5x and transcribed as printed, logged, non-blocking?**
   ⭐ **yes**. *Alt:* none.
7. **(645) Register: the governed table binds; ratify the new rows (*gratiae* "thanks" vs *gratia* "grace" with *regratiari* "to give thanks in return", *officium* by sense with disclosure, *humiliare* one root, *consolatio / utilitas* "consolation / advantage", *quiesce* "be at rest", *otium* "idleness", *speculum sine macula* "spotless mirror", the *Lives of the Fathers* rendering)?**
   ⭐ **ratify**. ⚠ **NO PRECEDENT** for the *gratia / gratiae* split, the *officium* three-way and the verb *quiesce*. *Alt:* defer to the build's table.
8. **(646) Rule, Corrigenda: no Rule fragment (4 lookups, none a substring), no Corrigenda row for pp. 499-503 (the list passes 484 -> 509), both checked?**
   ⭐ **yes** (exact precedent). *Alt:* none.
9. **(647) Worn type, margins, ledger: about 24 marginalia to `## Notes` per ruling 125 (clipped ones in bracket form), the 501 test at <= 2x as unified by 607/628, the 1-vs-4 and 5-read-as-3 calibrations on every `pag. N` and `n. N`, the three ledger lines `p.500 n.12:page`, `p.501 n.10:page`, `p.502 n.4:gutter`, region gutter profiles on pp. 499 and 503, the two block/anchor splits (p. 499 n. 6, p. 503 n. 3) stated separately?**
   ⭐ **yes** (rulings 125, 501, 607, 628 precedent, no new rule).
10. **(648) Plates: pp. 499-503 stay in place through the gate; p-504 stays as XXIII's display leaf (the p-491/p-499 precedent); plates pp. 499-503 deleted at the gate's close, p-504 kept, 614/635-style?**
   ⭐ **yes**. *Alt:* delete none until the Vol VIII close.
