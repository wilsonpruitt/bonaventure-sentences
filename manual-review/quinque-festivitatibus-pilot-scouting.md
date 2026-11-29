# Opusc. IV *De quinque festivitatibus pueri Iesu*: mini-pilot scouting (2026-11-28)

Vol VIII ruling 105 requires this pilot and its own "which model, and go?". This is scouting only. No chunk was
built or edited, and no registry or site code was touched. Facts are labelled **PLATE** (read on the 300 dpi leaf;
whole leaves at 0.5×, headings and register openings at 1×), **TEXT LAYER** (`raw/doctorisseraphic08bona_djvu.txt`,
band **L30266 → L31939**; a prediction only), or **PRED**. The format follows `lignum-vitae-pilot-scouting.md`.

## Identity

- **Display heading (PLATE p. 88):** `OPUSCULUM IV.` / **`DE QUINQUE FESTIVITATIBUS`** / `PUERI IESU`, an ornamental
  rule, then a third of the leaf left white, then `PROLOGUS.` **There is no apparatus anchor on the title or on
  `PROLOGUS.`** All five of p. 88's notes are anchored in the body. (Contrast p. 99, where Opusc. V opens on `PROLOGUS¹`.)
- **The verdict (Prolegomena C. I § 4, pp. XLIX–L = PDF 55–56, PLATE; the codex list runs to p. LI = PDF 57, TEXT LAYER
  L6083–6340):**
  - **The work is genuine.** Bonelli defended it against Oudin, Sbaralea and the Venetian editors. The editors say
    they reached the same verdict "by another, safe way": *Meliores enim codices non habent fere mediam partem totius
    opusculi, et praecise eas partes, quae alienae a spiritu S. Bonaventurae aliis et nobis visae sunt. Resectis istis
    insertionibus, quae foede deturpant tractatum S. Doctoris vere seraphicum, etiam censurae contrariae … corruunt.*
  - § 4 b adds external evidence. Of 21 codices none names another author, and 13 name Bonaventure. The Prologue suits
    a Minister General (compare the Itinerarium's prologue and Opusc. XXI).
  - **The body takes no attribution label.**
- **What the Additamenta are (§ 4 a, PLATE p. XLIX–L):** *ipsa additamenta sua proprietate satis indicant, ea
  primitivo textui esse posterius inserta, quod et res et modus enuntiandi suadent. Insuper illis duobus longioribus
  additamentis ipsa aliorum quinque capitulorum proportio turbatur nimia eorum quae de **secunda et quarta
  festivitate** agunt extensione. — Praeter haec additamenta in editione nostra post opusculum posita alia quinque,
  sed minora, **in calce paginarum 90, 91, 92, 93, 94** posuimus.*
  - **The two Additamenta are the Vatican family's long interpolations**, cut out of Festivitas II and Festivitas IV
    and printed after the work.
  - **Five shorter interpolations are printed as apparatus notes** at the feet of pp. 90–94.
  - The text has two families. **A B C D E** omit the insertions and the text is reformed on them. **F G** carry the
    insertions together with the editions (Vat., Cologne 1486, and others).
- **Where each Additamentum belongs (PLATE):**
  - **p. 92 n. 1**: *Fide A B C D E addidimus Sic igitur puer nascitur spiritualiter et omisimus quae Vat. hic addit
    (cfr. infra Additamentum I.)*. So **Add. I = the Vatican's continuation of Festivitas II.**
  - **p. 94 n. 4**: *Vat. cum F G … omittit Sic ergo quaerite, adorate, vos animae, et offerte et addit multa, quae
    inferius in Additamento II. habentur*. So **Add. II = the Vatican's continuation of Festivitas IV.**
  - p. 96 n. 7 ties Add. II to p. 94 n. 2's Vatican insertion (*Respicit secundum membrum supra pag. 94, nota 2. et 4.
    a Vat. allatum*).
- ⚠ **The editors set the Additamenta's text on F and G, not A–E** (*Ita F; Vat. cum G …*, *secuti sumus F*, *Ex G
  supplevimus*, passim pp. 95–98), because A–E do not carry them. Their apparatus is therefore F/G/Vat. variants.
- **The work quotes the Soliloquium (p. 94 n. 9, PLATE):** Festivitas V ¶ 3 *cuius expositionem quaere supra in alio
  tractatu meditatione prima* is restored from A–E. The note says *scilicet Opusculo II. Soliloq. c. 1. n. 37. seq. His
  verbis confirmatur, utrumque opusculum esse eiusdem auctoris*. This is an internal reference into
  `bon-sol-c1-n29-46`.
- **Titles in the codices (§ 4):**
  - *de quinque spiritualibus festis infantie Xti* (A, E)
  - *de conceptione, nativitate, nominatione, adoratione et in templo praesentatione mentali Domini nostri Iesu Xti* (B)
  - *de quinque festis infantie* (C, D)
  - *de spirituali infancia Salvatoris* (F, and three uncollated codices)
  - *Meditationes devote de spirituali Xti nativitate in mente hominis* (Lambach)
- **First edition:** Cologne 1486.
- Proposed:
  - slug **`quinque-festivitatibus`**
  - id prefix **`bon-fest-`** (both unused: grep of `vol*/`, `site/scripts`, `tools` returns nothing)
  - **book id 25** (ruling 6: 22 `triplici-via`, 23 `soliloquium`, 24 `lignum-vitae`; `build-content.mjs` L1464/1531/1588)
  - English title **"On the Five Feasts of the Child Jesus"** (Decision 5)

## Structure (PLATE pp. 88–98 read whole)

**SIX ¶ RUNS, NOT ONE.**
- The **Prologus is unnumbered**: one paragraph in two columns, p. 88.
- **Each Festivitas restarts at ¶ 1**:
  - I ¶¶ 1–7
  - II ¶¶ 1–3
  - III ¶¶ 1–3
  - IV ¶¶ 1–4
  - V ¶¶ 1–4
- **The Additamenta are unnumbered** (I has two unnumbered paragraphs; II has many).
- So the citation unit is **festivitas + n.**, and Quaracchi cites it that way. The *Vitis mystica* apparatus has *Opusc.
  IV. de V Festivitatibus, festivitas IV. n. 2.* (TEXT LAYER L42448). ⛔ This differs from every earlier work in the
  volume: Opusc. I restarts by capitulum, Opusc. III by prologue/tractatus, and none of them has an unnumbered prologue
  in front of numbered units.

| Unit (display heading + italic subtitle, both full measure) | Pages | ¶ | Content |
|---|---|---|---|
| `PROLOGUS.` | 88 | — (unnumbered) | *Cum secundum virorum venerabilium …*. The five feasts are named in the Prologue itself: *concipere, parere, nominare, cum beatis Magis quaerere et adorare … in templo … praesentare … quinque festa, quae de puero Iesu agit Ecclesia* |
| `Festivitas I.` *Quomodo Filius Dei, Christus Iesus a mente devota spiritualiter concipiatur.* | 88–91 | 1–7 | the conception |
| `Festivitas II.` *Quomodo Filius Dei in mente devota spiritualiter nascatur.* | 91–92 | 1–3 | the birth |
| `Festivitas III.` *Quomodo infans Iesus a devota anima spiritualiter sit nominandus.* | 92–93 | 1–3 | the naming (the Holy Name; *circumcidere* occurs only in the p. 92 n. 9 interpolation) |
| `Festivitas IV.` *Quomodo Filius Dei a devota anima cum Magis sit spiritualiter quaerendus et adorandus.* | 93–94 | 1–4 | the Magi; ¶ 1 calls it *quarta solemnitas* |
| `Festivitas V.` *Quomodo Filius Dei a devota anima spiritualiter praesentetur in templo.* | 94–95 | 1–4 | the presentation; ends *… in saecula saeculorum. Amen.* + **`Explicit.`** |
| `ADDITAMENTUM I.` | 95–96 | — | the signs of the Nativity (Roman temple of Peace, Sodomites, Engaddi vines, oil fountain, three suns, Ara Coeli), each read spiritually in the soul; *O felix praesepe … refectionem Angelorum* (Sbaralea's objection, p. XLIX) |
| `ADDITAMENTUM II.` | 96–98 | — | *Quaerite etiam, o reges, cum doctoribus …*: seeking Jesus with the doctors, as bride in the *hortus deliciarum* / *cella vinaria* / *cubiculum* (Canticle), then the soul's *planctus* as Mary for the lost child; ends *… aliquando cum regibus in diversorio.* + ornamental rule |

- **Headings and anchors (PLATE, the headings and register openings at 1×):**
  - **No anchor on any heading**: `PROLOGUS.`, all five `Festivitas N.` lines and their italic subtitles,
    `ADDITAMENTUM I.` and `ADDITAMENTUM II.` (p. 95 and p. 96 at 1×).
  - The `Festivitas` headings are set as small caps (`Fᴇsᴛɪᴠɪᴛᴀs I.`), centred.
  - **No note claims the headings for the editors** (contrast Opusc. I p. 3 n. 1). The Prologue names the five feasts
    in the same order, and codex B's title lists them, so **no `tr-headings` note is needed** (the Opusc. III
    reasoning; Decision 6).
- **Verse, liturgy, display material: none in this work** (PLATE, all 11 leaves).
  - The prose carries three quoted prayers or antiphons, and all three stay prose as printed:
    - Fest. III ¶ 2 *O Iesu, Salvator mundi, salva nos, qui per crucem et sanguinem redemisti nos; auxiliare nobis,
      Domine Deus noster* (the antiphon; marginale `Oratio.`)
    - Fest. IV ¶ 2 the guillemeted *« O dulcissime, o amantissime puer aeterne … »* (n. 6 *Vide supra pag. 66, notam
      4*, a Soliloquium page)
    - Fest. III ¶ 1 Bernard's *« iubilus in corde, melos in aure, mel in ore »*
  - Ruling 8's verse form is not engaged.
- **Marginalia:** ≈ 1–3 per column (`Ratio harum meditationum.`, `Obiectum huius meditationis.`, `Hortatio.`,
  `Reflexio.`, `Oratio.`, `Allocutio ad puerum Iesum.`, `Interrogatio.`, `Responsio.`, `Notandum.`, `Planctus propriae
  animae.` …). They are trimmed to the `## Notes` Marginalia list.
  - ⚠ **They are clipped at the scan edge on BOTH sides.** On the rectos the inner margin is clipped (p. 89 *…ectus
    spi-ualis con-ptus.*, p. 91, p. 93 *…uid sint …tualiter reges.*, p. 95). On the versos the outer margin is clipped
    (p. 90 *Item, a … callidae … siones.*, *Reproba-tur.*; p. 94 *Eidem offerenda munera*, *Glorifican-dos Pater*;
    p. 96 *Item, c… sponsa horto d… ciarum.*).
  - Complete each from the text layer + sense and record it without flagging (the `Reprobatur.` precedent).
- ⚠ **Running heads name the incoming unit on a shared leaf, five times:** p. 92 `FESTIVITAS III.` over Fest. II's end,
  p. 93 `IV.` over III's end, p. 94 `V.` over IV's ¶¶ 3–4, and p. 95 `ADDITAMENTUM.` over Fest. V's ¶¶ 3–4 and the
  `Explicit`. Fix every span from the in-column heading.

## The work's END (fixed positively on the plate)

- **p. 95 (PLATE, 1× crop):** Fest. V ¶ 4 ends at the right column's foot, *… vivit et regnat in saecula saeculorum.
  Amen.*, then **`Exᴘʟɪᴄɪᴛ.`** centred below the right column. Then, at full measure, **`ADDITAMENTUM I.`** with no
  anchor. This is the explicit-BEFORE-additamenta shape the sheet predicted (✓; Opusc. III's shape, not the *Vitis*'s).
- **p. 98 (PLATE):** Add. II ends two-thirds down the right column (*… aliquando cum regibus in diversorio.*). There is
  no `Explicit` and no editors' closing statement, then the register (11 notes), then an **ornamental squiggle rule**.
  The lower fifth is blank.
- **p. 99 (PLATE):** `OPUSCULUM V.` / `TRACTATUS` / `DE PRAEPARATIONE AD MISSAM` / `PROLOGUS¹.` at the head of a fresh
  leaf.
- **Work = pp. 88–98:**
  - body (Prologus + Festivitates I–V) **88–95**
  - Additamentum I **95–96**
  - Additamentum II **96–98**
- **The sheet's table row is right this time** (11 pp; `EXPLICIT` p. 95; Additamenta I–II 95–98). Its "Prologus +
  Festivitas I–V" is right too. **What it could not show:** the ¶ runs restart five times; the Additamenta are
  interpolations displaced from inside Festivitates II and IV; and five more interpolations stand in the apparatus.

## Unit boundaries and forwarding (p. 498 rule), every leaf counted on the plate

All 11 leaves were read whole and the register numbered on each.
- **There is one page-crossing runover.** p. 95's second register n. 3 (Orosius / Baronius / the Ara Coeli legend)
  breaks at the foot of p. 95 and its last ≈ 10 lines open **p. 96's left register, unnumbered, above p. 96 n. 1**
  (*Mariam infantem in ulnis habentem, monente Sibilla …*, 1× crop). It is counted on p. 95; it is not a hand-off.
- **Gutter runovers:** p. 91 n. 4 · p. 92 n. 7 · p. 93 n. 5 · p. 95 n. 4 · p. 96 n. 4.

| Leaf | Outgoing → incoming | Notes | Split (out / in), by anchor |
|---|---|---|---|
| 88 | Prologus → Fest. I | 5 | 3 / 2 (n. 4 *igniculo⁴*, Fest. I ¶ 1). Inside the body chunk |
| 91 | Fest. I → II | 9 | 1 / 8 (n. 1 *pervenire¹*). Inside the body chunk |
| 92 | II → III | 10 | 1 / 9 (n. 1 *spiritualiter¹*). Inside |
| 93 | III → IV | 9 | 2 / 7 (*viriles¹*, *efficaciam²*). Inside |
| 94 | IV → V | 9 | 4 / 5 (*derelinquit¹ munera² liberalissimus³ offerte⁴*). Inside |
| **95** | **body → Add. I** | **7 + 3 (second register)** | **7 / 3, split by REGISTER, not by number.** Main register nn. 1–7 are Fest. V's. Then the centred heading **`Notae ad additamentum.`** and a second register nn. 1–3 (n. 1 on Add. I's *in te¹*). Ids **`p95-1…7`** and **`p95a-1…3`** (ruling 26). The Opusc. I p. 18 / Opusc. III p. 86 shape |
| **96** | **Add. I → Add. II** | **11** (+ the p95a n. 3 runover at its head) | **6 / 5.** n. 6 *refectionem Angelorum⁶* is Add. I's last; n. 7 *doctoribus⁷* is Add. II's first. One register, restarting at 1, with **no** `Notae ad additamentum` heading: it is the leaf's own register |
| 98 → 99 | work end → Opusc. V | 11 / 0 | p. 98's whole register is Add. II's; p. 99 opens a fresh work |

## Apparatus

- **Counted on all 11 leaves (not a sample):**

  | Leaf | 88 | 89 | 90 | 91 | 92 | 93 | 94 | 95 | 96 | 97 | 98 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | Notes | 5 | 9 | 10 | 9 | 10 | 9 | 9 | 7 + 3 | 11 | 14 | 11 |

  - **Total 107** (body 68 + Add. I 9 + Add. II 30). Per proposed chunk: body **68** · `add1` **9** (p95a 1–3 + p96 1–6)
    · `add2` **30** (p96 7–11 + p97 1–14 + p98 1–11).
  - Per festivitas, for the record: Prologus 3 · I 22 · II 9 · III 11 · IV 11 · V 12.
  - Mean ≈ 9.7 per body page (Opusc. III ran 10.7, the *Soliloquium* 9.1).
- **⭐ FIVE NOTES ARE INTERPOLATED TEXT, NOT VARIANTS.** These are the Prolegomena's *alia quinque, sed minora, in
  calce paginarum 90–94*. Each is a full paragraph the Vatican adds, with the text that A–E transmit:
  - p. 90 n. 10 *Tu ergo, o anima divino semine gravida …*. This holds Sbaralea's *malum est perdere propter
    perdidisse*, which the Prolegomena say is "not in the genuine text".
  - p. 91 n. 1 *Sed notandum est, quod beata Virgo …*
  - p. 92 n. 9 *Sed heu, unum est … circumciditur et nominatur … dies octava exspectatur*
  - p. 93 n. 5 *Propter tuam gloriam videndam non venimus …*
  - p. 94 n. 2 *Sed notandum, quod Iesus quaesitus legitur a regibus … a doctoribus … a sponsa … a Maria*
  - Smaller *Vat. addit* clauses also occur: p. 91 nn. 3, 5; p. 93 n. 2; p. 94 n. 3.
  - They are long (p. 92 n. 9 ≈ 25 lines). **They are rendered as the apparatus they are** (ruling 52's form,
    Decision 8), never lifted into the text. ⚠ Their Latin is interpolated prose and needs full English like any note.
    This is the main reason this work's registers run ≈ 35–40 % of the leaf.
- **Notes anchored on headings: none.**
- **Cross-references:**
  - **Into the *Soliloquium*, by page and NOTE:**
    - p. 90 n. 2 *supra pag. 46, nota 7*
    - p. 91 n. 6 *pag. 48, notam 12*
    - p. 92 n. 4 *pag. 43, nota 1*
    - p. 93 n. 6 *pag. 66, notam 4*
    - p. 94 n. 1 and p. 97 n. 14 *pag. 50, nota 4*
    - p. 97 n. 2 *pag. 50, nota 5*
    - p. 98 n. 8 *pag. 51, nota 2*
  - **Into the *Soliloquium*, by c. + n.:**
    - p. 88 n. 5 *Soliloq. c. 3. n. 10*
    - p. 89 n. 3 *c. 2. n. 8*
    - p. 90 n. 4 *c. 2. n. 19*
    - p. 94 n. 9 *c. 1. n. 37*
    - p. 97 n. 1 *c. 4. n. 11 et 12*
  - **Into Opusc. I:** p. 88 n. 4 *de Triplici Via, c. 1. n. 2-17*; p. 91 n. 7 *c. 2. n. 2*.
  - **Into Vols VI–VII:** p. 91 n. 7 *tom. VII. pag. 21, nota 10*; p. 96 n. 6 *tom. VII. pag. 47, nota 2*; p. 96 n. 10
    *tom. VI. pag. 460, notas 10. et 11.*
  - **Inside the work:** p. 95a n. 1 *Cfr. de I. additam. supra pag. 92, nota 1*.
  - ⚠ **`pag. N, nota M` is a page + NOTE** (the p. 80 n. 4 trap). The resolver must not read `nota`/`n.` there as ¶.
    J-16/J-17 (ruling 101) touch the same barrier.
- **Gutters (profiled on every leaf, `tools/gutter-profile.py <p> <lo> <hi> vol8`, region by region):**

  | Leaf | Gutter (px) | Region notes |
  |---|---|---|
  | 88 | **1141** / 1138 | Prologus / Fest. I region |
  | 89 | **981** | |
  | 90 | **1133** | |
  | 91 | **977** | |
  | 92 | **1129** | |
  | 93 | **971** | |
  | 94 | **1123** | |
  | 95 | **973** / 975 | body / Add. I region |
  | 96 | **1141** / 1145 | Add. I / Add. II region |
  | 97 | **971** | |
  | 98 | **1128** | |

  - Every band is **54–57 px with a 3–5 px centre-rule island**, under the 58–64 px floor as on Opusc. II–III (a
    property of the 2130-px leaf). Rectos sit at ≈ 971–981 and versos at ≈ 1123–1145.
  - ⚠ The first pass over whole-body windows flagged six leaves **WIDE** (89, 90, 95, 96, 97, 98: windows catching
    text or a mid-leaf heading). Narrowing to two row bands each reproduced the values above to within 1 px.
  - The three-to-six-line tops of pp. 91, 92 and 93 (the outgoing festivitas's last lines) are **too thin for the
    window loop**; use the leaf's lower-region value.

## Corrigenda (PLATE p. 758, read whole at 0.5×): NO row for pp. 88–98

- The rows bracketing the range are **p. 72** (*in cuno → in cunis*, Opusc. III) and **p. 128 nota 1** (Opusc. VII).
  Nothing falls in 88–98. Each builder records "no Corrigenda entry for pp. N" in Notes.
- ⚠ **There is an indirect touch, but no edit.** The **p. 50 nota 4** row (*circa finem pro Serm. 2. legendum Serm.
  32.*, Soliloquium) corrects the note to which **p. 94 n. 1** and **p. 97 n. 14** point (*supra pag. 50, nota 4*).
  - p. 94 n. 1 itself prints the right sermon, *Bernard., Serm. 32. in Cant. n. 3*.
  - The builders of the body chunk and `add2` add one sentence each to Notes, and touch nothing in `bon-sol-*`
    (the p. 50 row is already applied there, `tr-corrigenda-p50` in `bon-sol-c2-n13-20`; do not re-apply).

## Register (ruling 10; rulings 27, 63, 89 and 96 bind the Opusc. I–III rows here)

Counts are from the TEXT LAYER over the band (hyphenation joined, apparatus included). They are approximate.
Contexts were read for every row.

### Governed by a ruling already made (no question for Wilson)

| Latin (≈ hits) | Rendering | Authority / note |
|---|---|---|
| *pietas* (7) | **piety**, incl. Fest. I ¶ 4 *nondum diminutam pietatem Altissimi* "the piety of the Most High", Add. I *virtutem pietatis*, Add. II *divinae pietatis*, *ex solita pietate*, Fest. V ¶ 4 *per tuam benedictam pietatem et clementiam* | ruling 10; ⚠ the *misericordia* sense costs, as at Opusc. III Fructus IV |
| *piissimus* (1, p. 98 *piissimus Iesus*) / *impius* (Fest. I ¶ 3 *impiae tepiditatis*) | "most pious" / "impious" | ruling 57 |
| *Pater luminum* (1, Fest. I ¶ 1, Iac. 1:17) | "the Father of lights" | rulings 54, 66 |
| *lux* (5) / *lumen* (0) / *illuminare* | light; **no *lumen*, no Ps. 35:10** in the work | ruling 86 not engaged |
| *dilectio* (≈ 24 *dilect-*, incl. *dilectus* "beloved") / *caritas* (6) | dilection / charity; *dilectus meus* (Cant.) "my beloved" | ruling 27; Vol VII ruling 52 |
| ***igniculus*** (Fest. I ¶ 1 *affectu dilectionis igniculo*) | "the little flame (of dilection)" | ruling 27 (*igniculus sapientiae* row) |
| *intellectus* (2) | Fest. I ¶ 1 *purgato intellectu* "understanding"; Add. I *virtutes intellectuales* "intellectual virtues" | *septem donis* gate |
| *affectus / affectio* (15) | affection | ruling 31 |
| *dulcedo / dulcis* (37) / *suavitas / suavis* (13) | sweetness / sweet. **Same-sentence pairs → "suave / suavely"**: Prologus *suavius delectat, dulcius inebriat*; Fest. V ¶ 3 / p. 95 *iugum meum suavissimum … fructus suavissimus … dulcedinem* (check sentence bounds at build) | rulings 34, 58 |
| *iucundus / iucunditas* (7) | pleasant / pleasantness (Fest. II ¶ 2 *iucunda … nativitas*) | ruling 59 |
| *delectare / delectatio* (6) | delight | ruling 40 |
| *inebriare* (4) / *iubilus, iubilare* (4) | inebriate / jubilation, jubilate (Bernard's *iubilus in corde*) | ruling 63 |
| *sponsus / sponsa* (6, Add. II) | the Bridegroom / the bride | ruling 63 |
| *planctus* (3, Add. II, marginale `Planctus propriae animae.`) | as the Opusc. III row | ruling 96 |
| *devotus / devotio* (40) | devout / devotion; *anima devota* "the devout soul" (corpus ×7), *anima Deo devota* (Prologus) "the soul devoted to God" (corpus ×2) | Opusc. II rows (ruling 63) |
| *contemplatio* (9) / *meditatio* (10) | contemplation / meditation | Itinerarium; Opusc. III rows |
| *requies / requiescere / quies* (≈ 10) | rest / to rest (Matth. 11:29 *requiem animabus vestris*; p. 95 *requies opulenta*, as Opusc. III ¶ 44; p. 97 *quietem magnam*) | ratified 2026-09-15 |
| *vacare* (2, **apparatus only**: p. 91 n. 1 and p. 92 n. 9 *non vacat mysterio*) | contextual, "is not without mystery"; never "rest" | `tr-vacare` rule; ruling 65's form |
| *ratio* (5) | faculty / causal: *rationis obnubilatio*, *rectum rationis iudicium*, *ratione vitae* → unchanged. **No exemplar *ratio***, so ruling 41 does not reach this work | ruling 41's scope |
| *virtus* (≈ 18) | by sense: Fest. I ¶ 1 *virtute Altissimi* "the power of the Most High" (Luc. 1:35); *virtutes naturales*, *virtutes theologicae* "virtues"; Add. I *per virtutem humilitatis* "virtue" | Vol VII ruling 47 |
| *mens* | mind; *in mente* "in the mind" (the work's key locative: Christ conceived and born *in mente devota*) | rulings 55, 63 |
| *excessus*, *ecstasis*, *contuitus*, *charismata*, *lignum* | **absent** | — |

### New in this work (each with a recommendation)

| Latin (≈ hits) | ⭐ Recommendation | Why |
|---|---|---|
| ***festivitas*** (headings ×5, title) / *festum* (*quinque festa*, Prologus) / *solemnitas* (Fest. IV ¶ 1 *quarta solemnitas*; Add. II) | ***festivitas* → "feast"**; heading `Festivitas I.` → **"Feast I."** in English, the Latin as printed. *festa* → "feasts"; *solemnitas* → **"solemnity"** | Opusc. III's precedent puts `Fructus I.` → "Fruit I." (`bon-lv-m1`); only `Opusculum` and `Additamentum` are fixed Latin labels (rulings 16, 21c). "Festival" would split the work's word from the Church's *festa* in the Prologue's own sentence (Decision 6) |
| ***concipere / conceptus / conceptio*** (16) | "conceive" / "the conception" (*O felix conceptus* "O happy conception"), literal; *spiritualiter concipiatur* "be spiritually conceived" | the work's governing figure (the soul as mother, *Pater caelestis … animam gravidam facit*) must keep its bodily words; corpus "conceive/conception" ×18 in Vol VIII |
| *parere / partus / nasci* | "bring forth" / "birth" / "be born" | — |
| ***nativitas*** (14 body + notes) | **"birth"** for Christ's birth in the soul (*ista beatissima nativitate*, Fest. II); **"Nativity"** only for the feast or the historical event as a proper noun (p. 89 n. 2 *in Nativitate Domini tres missae*; Add. I *in Christi nativitate … signa* → "the Nativity of Christ") | keep the spiritual birth from reading as the feast's name |
| *nominare / nomen / impositio nominis* | "name" / "the name" / **"the imposition of the name"** (Fest. III ¶ 3, Fest. V ¶ 1) | Luke 2:21 Douay "his name was called Jesus"; the work never says *circumcisio* in the text |
| the five adjectives of the Holy Name, Fest. III ¶ 1 *virtuosum, gratiosum, gaudiosum, deliciosum, gloriosum* | **"virtuous, gracious, joyous, delicious, glorious"**, keeping the *-osum* rhyme, + a `tr-virtuosum` note that *virtuosum* is glossed by its own clause as "powerful" (*superat hostes, reparat vires*) | the rhyme is what Oudin attacked as affectation (Prolegomena § 4 a), so it is part of the work's reception; Decision 9 |
| *Magi / reges / adoratio* | "the Magi" / "kings" / "adoration" (*Magorum adoratio* "the adoration of the Magi"); *aurum, thus, myrrha* "gold, frankincense, myrrh" (Douay Matth. 2:11) | — |
| *praesentare / praesentatio in templo* | "present / the presentation in the temple" | Luc. 2:22 |
| *spiritualiter* (13) | "spiritually", every site | the adverb carries the whole conceit; never drop it as redundant |
| *puer / infans / infantulus / parvulus* (≈ 25) | "child" / "infant" / "little infant" / "little one"; title *pueri Iesu* "of the Child Jesus" | Isai. 9:6 Douay *Puer natus est nobis* "a CHILD is born to us" |
| *Maria … amarum mare, illuminatrix, domina* (Fest. II ¶ 2, Jerome's etymology) | "bitter sea, enlightener, lady" | p. 91 n. 7 gives Jerome's *Nomina Hebraica* |
| *Sunamitis* (Fest. V ¶ 3, Cant. 6:12) | "Sulamitess" (Douay) | — |
| *hortus deliciarum / cella vinaria / cubiculum* (Add. II) | "the garden of delights" / "the cellar of wine" (Douay Cant. 2:4) / "the bedchamber" | the three-room figure must stay three distinct places |
| *conversatio* (6) | "conduct" for manner of life (*humilitatem in conversatione*, *honestam conversationem*); the Isidore quotation *socius conversationis* "companion in converse" | Opusc. III Fructus II "conduct" (ratified); corpus also has "conversation" ×20 |
| *propositum* (≈ 10: *novo vivendi proposito*, *propositum formatum*, *bonum propositum*) | **"purpose"** | — |
| *mundialis / mundialiter* | "worldly" / "in worldly fashion" (*in mundo mundialiter viventium*, quoted by Sbaralea) | — |
| *consilium* (14) | "counsel(s)" (*mundialium consilia* "the counsels of worldlings") | — |
| *contritio / poenitentia / confessio* | contrition / penance / confession (Fest. IV ¶ 3 *Iuda confitens*: Judah "confessing") | — |

## Proposed manifest (for Wilson's OK)

Unit, under **ruling 3**: the body (Prologus + Festivitates I–V) is **≈ 7.0 printed pp**, so it is **one chunk**, and
each Additamentum is its own chunk (the Opusc. I `add1`–`add4` precedent).
- Divisions: **1** the work, **2** the Additamenta (`type: additamentum`, `additamentum: 1 | 2`, chunk-level
  `attribution`, Decision 4).
- Ids carry no ¶ range.

| Chunk | Div. | Pages | ¶ | Content | ≈ pp | notes | Boundary at its end |
|---|---|---|---|---|---|---|---|
| `bon-fest-c1` | 1 | 88–95 | prol. (unnumbered); I 1–7; II 1–3; III 1–3; IV 1–4; V 1–4 | title block · `PROLOGUS` · Festivitates I–V with subtitles · `Explicit.` | 7.0 | 68 | p. 95 splits by register 7 / 3 |
| `bon-fest-add1` | 2 | 95–96 | — | `ADDITAMENTUM I.` (second register p95a nn. 1–3, n. 3 running over to p. 96's head) + p96 nn. 1–6 | 0.95 | 9 | p. 96 splits 6 / 5 by anchor |
| `bon-fest-add2` | 2 | 96–98 | — | `ADDITAMENTUM II.`, to *… cum regibus in diversorio.* | 2.3 | 30 | work end |

**Three chunks, 11 pp, 107 notes.**

- ⚠ **The `paragraphs:` field cannot carry this chunk.**
  - `build-content.mjs` L1932–1938 parses one `"a-b"` range.
  - `text-reader.tsx` `paraId` (L427–443) mints `#n-N` once per N and then refuses repeats (`anchors.used`).
  - With five restarting runs in one chunk, only Festivitas I's ¶¶ would get anchors. A *festivitas IV. n. 2*
    citation would land at the chunk head, not the ¶.
  - ⭐ **Omit `paragraphs:` on `bon-fest-c1`**, record the five runs in `## Notes`, and **queue J-18**: section-scoped
    ¶ anchors (`#f4-n-2`) for a chunk with several ¶ runs, a small reader change, not owed before any deploy (Decision 7).
  - The alternative removes the problem by structure: per-festivitas chunks (`bon-fest-prol-f1` 88–91 · `f2` 91–92 ·
    `f3` 92–93 · `f4` 93–94 · `f5` 94–95) give **7 chunks, ≈ +0.65M** (Decision 2). Each festivitas is only ≈ 1.2 pp,
    and ruling 3 was made to stop exactly that.
  - ⭐ The corpus has never yet put two ¶ runs in one chunk: Opusc. II and III each made the Prologus a separate chunk
    (I's Prologus is ¶ 1 of the same run).
- **Registry:**
  - `WORKS["quinque-festivitatibus"]`: book 25, tome 8, `divisionLabel: "Feasts and Additamenta"`,
    `titleEn` "On the Five Feasts of the Child Jesus", genre "Mystical treatise", `unit: ["feast", "feasts"]`.
  - Divisions `1` "De quinque festivitatibus" and `2` "Additamenta", added with their chunks.
  - **Not** in `UNNUMBERED_ADDITAMENTUM`, since they are printed I and II.
  - `buildWorkChunkTitle` needs a branch (`Festivitates I–V` / `Additamentum N`).
  - Rows for `bon-fest-` as the chunks land: the runover ledger (the p95a n. 3 page-crossing line + 5 gutter lines),
    `KNOWN_TOTALS_VOL8` (with p. 95's second register, key `"95a": 3`), and the census prefix.
  - `VOL8_WORKS` gains the work at its close (the ruling-103 form).
  - The new attribution value (Decision 4) is one line each in `CHUNK_ATTRIBUTIONS` (`build-content.mjs` L1695) and
    `CHUNK_STATUS` (`site/src/components/attribution-status.tsx` L17), plus the export. Build it with `add1`.

## Burn estimate (hard stop 6)

Model: ≈ 160K fixed per chunk + ≈ 46K per printed page (the *Soliloquium* fit).
- ⚠ **The measured ratio:** the *Soliloquium* came in at **3.07M against the model's 3.44M (× 0.89)**.
- **No measured Opusc. III figure is on disk** (grep of the Lignum vitae gate and the resume: none). So × 0.89 stays
  the only measured ratio, and it gives the floor.
- This work's registers carry long interpolated paragraphs (≈ 35–40 % of the leaf), so the model is applied unscaled.

| Chunk | pp | est. | arithmetic |
|---|---|---|---|
| `c1` | 7.0 | 480K | 160 + 7.0 × 46 = 482 (68 notes incl. the five long interpolations) |
| `add1` | 0.95 | 205K | 160 + 44 (second register, page-crossing runover) |
| `add2` | 2.3 | 265K | 160 + 106 |
| **build** | **10.25** | **≈ 0.95M** | (× 0.89 measured ratio → ≈ 0.85M) |
| work-close gate | | **≈ 0.2M** | Opusc. I gate 0.35M for 7 chunks / 25 pp; the *Soliloquium* 0.38M for 10 / 40; scaled to 3 / 11 |
| attribution-label code (Decision 4) | | ≈ 0.05M | two one-line maps + export, built by `add1` |
| **total** | | **≈ 1.2M (range 1.05–1.35M)** | |

The per-festivitas alternative is 7 × 160K + 10.25 × 46K ≈ 1.59M build, **≈ 1.85M with the gate**. The model is one
Opus agent per chunk, run sequentially (rulings 17, 46, 76).

## Traps (do not re-derive)

- **Six ¶ runs:**
  - the Prologus is unnumbered
  - each Festivitas restarts at 1 (7 / 3 / 3 / 4 / 4)
  - the Additamenta are unnumbered

  `n. 2` in a citation needs its festivitas.
- **One chunk with five ¶ runs breaks `#n-N` anchors** (`paraId` refuses repeats). Omit `paragraphs:` (Decision 7).
- **The Additamenta are displaced interpolations:**
  - I belongs after Fest. II (p. 92 n. 1)
  - II belongs after Fest. IV (p. 94 n. 4; p. 96 n. 7)

  Each chunk's Notes says where the Vatican printed it. **Their base text is F (and G), not A–E.**
- **Five more interpolations are in the apparatus** (p. 90 n. 10, p. 91 n. 1, p. 92 n. 9, p. 93 n. 5, p. 94 n. 2).
  They are long, full prose, and are rendered as notes, never as text.
- **p. 95 carries two registers.** The second (`Notae ad additamentum.`) restarts at 1, giving `p95a-N`, and its n. 3
  **runs over onto the head of p. 96's left register, unnumbered**. p. 96's own register then restarts at 1 with no
  heading.
- **p. 96's register splits 6 / 5 between the two Additamenta by anchor.** n. 7 *doctoribus⁷* opens Add. II.
- **`Explicit.` stands at the foot of p. 95's right column, BEFORE the Additamenta.** The work's last leaf is still p. 98.
- **Running heads name the incoming unit** (pp. 92, 93, 94, 95).
- **`pag. N, nota M` is a page + note** (eight Soliloquium pointers). `Soliloq. c. N. n. M` is chapter + ¶.
- **p. 94 n. 9 is the editors' authorship argument** (the restored *in alio tractatu meditatione prima* = Soliloquium
  c. 1 n. 37). Render it in full; it is evidence, not a variant.
- **Marginalia are clipped on both sides of the scan** (inner edge on rectos, outer edge on versos). Complete them from
  the text layer + sense and record them.
- **No Corrigenda row**, but the p. 50 n. 4 row touches p. 94 n. 1 / p. 97 n. 14's pointer (note only).
- **Gutters are 54–57 px everywhere, and the whole-body windows go WIDE on six leaves.** Profile two row bands per leaf.

## Plates

- **Extracted this session** (300 dpi, `raw/vision/vol8/`, gitignored, **left in place for the build**): **pp. 89–99**
  (11 files; 2130 × 3317, dpi checked by the tool). With the pre-existing p. 88, that is the work's leaves 88–98 plus
  p. 99.
- The Prolegomena leaves PDF 55–57 (pp. XLIX–LI) were rendered at 150 dpi to the session scratch dir only, not the repo.
- Nothing was deleted. Delete pp. 89–99 after the work-close gate (the ruling 44 / 74 / 104 pattern), keeping p. 88 if
  the reference set still wants a work-opening leaf.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build *De quinque festivitatibus* (3 chunks + gate + the attribution-label line, ≈ 1.2M tokens, range
   1.05–1.35M), one Opus agent per chunk, sequential?** ⭐ **go**. *Alt:* hold.
2. **Manifest: ONE body chunk `bon-fest-c1` (88–95; ruling 3, ≈ 7 pp) + `bon-fest-add1` + `bon-fest-add2`?** ⭐
   **yes**. *Alt:* five per-festivitas chunks (7 in all, ≈ +0.65M; each festivitas gets its own ¶ anchors without code).
3. **Additamenta: one chunk each?** ⭐ **two**. They are separate interpolations from different points in the work
   (after Fest. II / after Fest. IV), under separate headings, and p. 96 divides cleanly by anchor; Opusc. I precedent.
   *Alt:* one `bon-fest-add` (≈ −0.16M).
4. **Attribution label: a new chunk-level value `interpolatio`**, status line "An additamentum: the Quaracchi editors
   print this after the work as a later interpolation into the text (codd. F G and the Vatican edition), removed from
   the genuine work", tag "later interpolation". This is in the editors' own words, *insertiones … posterius inserta*,
   Prolegomena § 4 a; `author: null` per rulings 19 / 100. ⭐ **interpolatio**. *Alt:* reuse `spurium` (no code; but
   "spurious" is not the editors' word here, as it was for Opusc. I add. I–II).
5. **English title "On the Five Feasts of the Child Jesus", slug `quinque-festivitatibus`, prefix `bon-fest-`, book
   id 25?** ⭐ **yes**.
6. **Headings: `Festivitas N.` → "Feast N." in English (as `Fructus` → "Fruit"), italic subtitles rendered, no
   `tr-headings` note** (the Prologue names the five feasts; no note claims the headings)? ⭐ **yes**. *Alt:* keep
   "Festivitas N." in Latin as a fixed label (ruling 16's extension).
7. **¶ numbering: omit `paragraphs:` on `bon-fest-c1`, record the five runs in Notes, and queue J-18 (section-scoped
   `#fN-n-M` anchors) in the J-list tool job?** ⭐ **yes**. *Alt:* `paragraphs: "1-7"` (anchors Festivitas I only).
8. **The five apparatus interpolations (pp. 90–94) rendered in full as apparatus notes, Latin and English (ruling
   52's form)?** ⭐ **yes**.
9. **Fest. III ¶ 1's Holy-Name series as "virtuous, gracious, joyous, delicious, glorious", with a `tr-virtuosum`
   note giving "powerful"?** ⭐ **rhyme**. *Alt:* sense-first ("powerful, gracious, joyful, delightful, glorious"),
   losing the *-osum* series Oudin objected to.
10. **New register rows as tabled** (*festivitas* "feast" / *solemnitas* "solemnity"; conceive / conception; *nativitas*
    "birth", "Nativity" only for the feast or event; "the imposition of the name"; child / infant; Magi / kings /
    frankincense; "Sulamitess"; garden of delights / cellar of wine / bedchamber; *conversatio* "conduct";
    *propositum* "purpose"; worldly / counsels)? ⭐ **ratify** (provisional until the work-close gate).
11. **Deploy reminder (no answer needed now):** ruling 11's next proposed deploy boundary is after Opusc. X. This work's
    close carries no deploy. Push and deploy stay Wilson's own OKs.
