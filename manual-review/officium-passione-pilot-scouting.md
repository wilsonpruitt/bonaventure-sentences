# Opusc. IX *Officium de passione Domini*: mini-pilot scouting (2026-11-30)

Vol VIII ruling 255 requires this pilot and its own "which model, and go?". This is scouting only. No chunk was
built or edited, and no registry or site code was touched. Facts are labelled as follows:
- **PLATE**: read on the 300 dpi leaf. All eight leaves, pp. 152–159, were read whole at 0.45×. That is enough to
  count notes, headings, anchors and runovers. It is not a proofing pass. p. 758 (Corrigenda) was read at 0.5×.
  Prolegomena p. LXI (PDF 67) was read at 90 dpi.
- **TEXT LAYER**: `raw/doctorisseraphic08bona_djvu.txt`, band **L40199 → L41140**, ≈ 4.96K words with the apparatus
  included. A prediction only.
- **PRED**: a prediction.

The format follows `sex-alis-pilot-scouting.md` / `regimine-animae-pilot-scouting.md`. ⭐ **This is the first
liturgical office in the corpus and the first verse-bearing work since the *Lignum vitae*.** The precedents it
settles against are listed under "Precedents" below.

## Identity

- **Display heading (PLATE p. 152):** `OPUSCULUM IX.` / **`OFFICIUM DE PASSIONE DOMINI¹`**, then an ornamental rule
  and white space. The two-column body follows straight away under the in-column small-caps heading `AD MATUTINUM.`
  ⭐ **The anchor is on the TITLE line** (n. 1), as in `bon-regim`. n. 1 carries three things. (a) The title in
  codd. A E F is *Cursus de passione Domini*. (b) *Mira varietas* among the codices in chapters, responsories,
  verses, psalms and lessons: *Orationum forma plerumque aucta vel penitus mutata est. Pro sua particulari
  devotione multi hunc libellum precum proprio sensui accommodare voluerunt.* (c) Cod. C's prefatory rubric and
  verse, *Incipiunt hic iam horae de passione Domini. Iesus Dei Verbum …* There is no `PROLOGUS`, no ¶ numbers and
  no marginalia anywhere in the work (PLATE, all seven leaves).
- **The verdict: Prolegomena C. I § 9 (p. LXI = PDF 67, PLATE at 90 dpi; the elenchus runs on to p. LXIII, TEXT
  LAYER L7800–8100):**
  - **a. Genuine: *Hinc satis certum videtur, illud esse opus S. Bonaventurae.*** Oudin and the Venetian editors
    called it spurious. The editors answer that they did so not on grounds drawn from the work's defects, since
    Oudin himself grants it is *ex propriis s. Scripturae verbis compositum*. Bonelli and Sbaralea affirm it. Two
    witnesses decide it. The *Chronica XXIV Generalium* (Anal. Francisc. III p. 331) says Bonaventure *ad
    instantiam domini et sancti Ludovici, regis Franciae, Officium devotissimum de cruce composuit*. Paris cod.
    16309 (s. XIV, elenchus n. 27) reads *Incipit Officium sanctae crucis completum a fratre Bonaventura ad preces
    domini Ludovici*. Only five of the 38 codices name an author; the editors explain that people at prayer care
    little for an author's name. Peter of Perugia, Francis Samson and Marianus are also witnesses. The Vol I
    Prolegomena table (`vol1/bon-sent-I-proleg.md` l. 905, *j 34. Officium de passione dominica*) agrees: Oudin and
    the Venetians *spurium*, Sbaralea and Bonelli *certum*.
  - **b. The TEXT is unstable, and the editors say so:** the codices *valde dissentiunt, ponentes differentes
    antiphonas et orationes; unde certo determinare non potuimus, quae lectio fuerit primitiva*. They followed the
    codices that seemed best, mostly A B D, and put the weightier variants *ad calcem*. **So the apparatus is
    largely alternative liturgical text:** whole responsories, antiphons, prayers, a Vatican commemoration of the
    Virgin, cod. D's Marian prayer. Render them in full (ruling 113 / 120's form).
  - **Codices: 38.** Seven are collated, sigla A–G: Giessen 877 = A, Rome Borghese 54 = B, Trier 649 = C, Darmstadt
    1021 = D, Munich 3649 = E, Munich 8258 = F, Florence Baldovinetti 201 = G. The other 31 are not collated. Titles
    run *Officium de passione*, *Officium de cruce / sanctae crucis*, *Cursus de passione Domini*, *Horae de
    passione*.
  - **No attribution label; no Additamenta.**
- Proposed:
  - slug **`officium-passione`** (the house pattern, *de* dropped: `regimine-animae`, `praeparatione-missam`)
  - id **`bon-offpass`** (single chunk, suffix-less, ruling 135). ⛔ **Not `bon-off`**: Opusc. XIX *Epistolae
    officiales* may want a `bon-off…` prefix, and a suffix-less `bon-off` would be a census prefix of it (the
    `bon-red` blind-spot class). ⛔ **Not `bon-pass…`**: Opusc. X's subtitle is *Tractatus de passione Domini*.
    A grep of `vol*/`, `site/scripts`, `tools` and `manual-review` finds no `bon-off`, `bon-pass` or
    `officium-passione`.
  - **book id 30** (`build-content.mjs` WORKS ends at 29 `sex-alis-seraphim`, L1849)
  - English title **"Office of the Passion of the Lord"** (Decision 3)

## Structure (PLATE pp. 152–158 read whole)

**One continuous office, no ¶ numbers, eight hour headings.** ⚠ **The volume sheet's row lists seven hours and
OMITS PRIME.** `AD PRIMAM⁷` stands on p. 154 (PLATE). The printed hours are:

| Hour heading (as printed) | Pages | Content, in order |
|---|---|---|
| `AD MATUTINUM.` | 152 | *Domine, labia mea aperies* ℟ · ℣ *Deus, in adiutorium* ℟ · *Gloria Patri etc. Alleluia.* · *Invitatorium.* (* *Venite adoremus*) · *Psalmus.* *Venite, exsultemus* (unnumbered) · `Hymnus.` *In passione Domini* (5 quatrains + the doxology quatrain) |
| `AD NOCTURNUM.` (inside Matins) | 152–153 | *Antiph.* cue · *Psalmus.* *Quare fremuerunt* (unnumbered) · full *Antiph.* · ℣ ℟ · *Pater noster.* · *Absolutio.* · three × [*Iube domne benedicere. Bened.* … ℟ *Amen.* · `Lectio prima / secunda / tertia.` (John 19:1–3 + Matt. 27:30; John 19:16–18 + Luke 23:34; John 19:28–30) *Tu autem.* · ℟ with * repetendum, ℣, repeat cue] · *Gloria Patri. Et inclinato.* |
| `AD LAUDES.` | 154 | *Deus, in adiutorium …* · *Antiph.* cue · *Psalmus 12.* · full *Antiph.* · `Capitulum.` (Lam. 4:20) ℟ *Deo gratias.* · `Hymnus.` *Christum ducem* (5 strophes of internally rhymed long lines + doxology) · ℣ ℟ · *Ad Benedictus. Antiph.* · *Kyrie eleison* ×3 · `Oratio.` … *Qui vivis et regnas etc.* |
| `AD PRIMAM.` | 154–155 | *Deus, in adiutorium* · `Hymnus.` *Tu qui velatus facie* (2 + doxology) · *Antiph.* · *Psalmus 42.* · *Antiph.* · `Capitulum.` (Heb. 12:3) · ℣ ℟ · *Kyrie* · `Oratio.` |
| `AD TERTIAM.` | 155 | the same shape: *Hora qui ductus tertia* · *Psalmus 63.* · `Capitulum.` (I Pet. 2:21–22) |
| `AD SEXTAM.` | 155–156 | *Crucem pro nobis subiit* · *Psalmus 115.* · `Capitulum.` (I Pet. 2:23–24) |
| `AD NONAM.` | 156 | *Beata Christi passio* · *Psalmus 141.* · `Capitulum.` (Heb. 2:10) |
| `AD VESPERAS.` | 156–157 | *Antiph.* · *Psalmus 29.* · *Antiph.* (Apoc. 5:9) · `Capitulum.` (Heb. 2:9) · `Hymnus.` *Qui pressura mortis dura* (5 + doxology) · ℣ ℟ · *Ad Magnificat. Antiph.* · *Kyrie* · `Oratio.` |
| `AD COMPLETORIUM.` | 157–158 | ℣ *Converte nos* ℟ · *Deus, in adiutorium* · *Antiph.* · *Psalmus 87.* · *Antiph.* · `Hymnus.` *Qui iacuisti mortuus* (2 + doxology) · `Capitulum.` (I Pet. 4:1) · ℣ ℟ · *Antiph.* · *Canticum Simeonis, Luc. 2. 29. Nunc dimittis etc.* · *Antiph.* · *Kyrie … Pater noster.* · `Oratio.` … *Qui vivis et regnas etc.* |

- **Typography (PLATE).** The hour headings are centred small caps inside the column. ⚠ **`AD VESPERAS.` alone is
  set in larger full capitals** (p. 156 R), a fount difference with no note. Transcribe the words; the heading level
  is the same. `Hymnus.`, `Capitulum.`, `Oratio.` and `Lectio prima.` are centred italic display lines. *Antiph.*,
  *Psalmus*, *Invitatorium.*, *Absolutio.*, *Bened.* and *Ad Benedictus.* are italic run-in labels. Prose openings
  of the chapters, lessons and prayers have a drop initial and small caps (*Dᴏᴍɪɴᴇ*, *Aᴘᴘʀᴇʜᴇɴᴅɪᴛ*). Each hymn opens
  with a two-line drop initial.
- **Verse layout (PLATE).** One printed line per verse line. **A strophe is marked by indenting its first line, with
  no blank line between strophes.** The doxology quatrain *Laus, honor Christo vendito / Et sine causa prodito, /
  Mortem passo pro populo / In aspero patibulo. Amen.* is **printed in full after all eight hymns**. Footnote
  anchors stand on verse lines (p. 152 nn. 3–6; p. 154 n. 3; p. 155 n. 6; p. 155 n. 8 *fossus et⁸*; p. 156 n. 4;
  p. 157 n. 2).
- **℣ and ℟ are printed as symbols** (a stroked V, ℟). The corpus has ℟ already (`bon-lv-add`) but **no ℣ anywhere**
  (grep `vol*/`). **The responsory asterisk `*` is printed** (Invitatory *\* Venite adoremus*; every responsory's
  repetendum). ⚠ **It is a Markdown emphasis character** (Trap).
- **No ¶ numbers, no marginalia, no running-head divisions** (`OPUSCULUM IX. OFFICIUM DE PASSIONE DOMINI.` on every
  leaf). There is no `Explicit` (below).

## The work's END (fixed positively on the plate)

- **p. 158 (PLATE):** a short leaf. The left column (~0.08–0.21) holds the Compline ℣ ℟, *Antiph.*, the *Canticum
  Simeonis* cue, the full antiphon and *Kyrie … Pater noster.* The right column holds `Oratio.` *Domine Iesu Christe,
  qui hora diei ultima in sepulcro quievisti … in ardenti desiderio retinere. Qui vivis et regnas¹ etc.*, ending at
  ~0.21. Then come a short rule, the one-note register (~0.25–0.37) and **an ornamental tailpiece at ~0.60**. The
  lower 40 % of the leaf is blank. **No `Explicit`, no editors' statement.**
- **p. 159 (PLATE):** `OPUSCULUM X.` / `VITIS MYSTICA` / `SEU` / `TRACTATUS DE PASSIONE DOMINI` at the head of a
  fresh leaf, then an ornament and `PROLOGUS¹.` (anchored).
- **Work = pp. 152–158**, ≈ 6.0 pp of text (p. 152's upper ≈ 22 % is the display stack; p. 158 is a fifth of a
  leaf). The sheet's 152–158 / 7 pp / 5.2K is right, except that **"seven hours" omits Prime**.

## Unit boundaries and forwarding (p. 498 rule), every leaf counted on the plate

One chunk. Nothing is inherited, because p. 152 opens on a fresh leaf (p. 151's seven notes are all `bon-alis-add`'s,
ruling 221). Nothing is forwarded, because p. 159 opens Opusc. X on a fresh leaf.

| Page | Notes | Runovers |
|---|---|---|
| 152 | **10** (n. 1 on the title) | **n. 7 gutter** (*… B D Traditus sum. De-* \| *inde pro Ps. 2*) · **n. 10 PAGE** (*… contumelias* → head of p. 153 L register) |
| 153 | **8** (register opens with p. 152 n. 10's unnumbered tail) | **n. 3 gutter** (*… benedictionem. Amen ;* \| *et G :*) · **n. 8 PAGE** (*… Oratio: Domine Iesu Christe, qui tempore* → head of p. 154 L register, *nocturno ex Maria Virgine …*) |
| 154 | **8** (opens with p. 153 n. 8's tail; nn. 3 and 4 share a line) | **n. 6 gutter** (*Codd. C E F G* \| *habent alias*) |
| 155 | **8** | none (L ends complete at n. 4 *… satis insulsos.*) |
| 156 | **7** | **n. 5 gutter** (*Laboravi cla-* \| *mans*) |
| 157 | **7** (nn. 5 and 6 share a line) | **n. 4 gutter** (*… Filium in cruce* \| *clavari.*) |
| 158 | **1** | **n. 1 gutter** (*… salus vitae sperantium,* \| *virgo ante partum*) |
| **total** | **49** | **8: 6 gutter + 2 page** |

- `KNOWN_TOTALS_VOL8`: 152: 10, 153: 8, 154: 8, 155: 8, 156: 7, 157: 7, 158: 1.
- Ledger line (PRED until the builder re-derives it): `bon-offpass	p.152 n.7:gutter,p.152 n.10:page,p.153 n.3:gutter,p.153 n.8:page,p.154 n.6:gutter,p.156 n.5:gutter,p.157 n.4:gutter,p.158 n.1:gutter`.
- ⚠ **Two page-crossing runovers in seven leaves:** pp. 153 and 154 each open their register mid-sentence. Do not
  number those tails as n. 1.

## Apparatus

- **49 entries** (above). These are long notes: the register fills ~0.30–0.40 of every full leaf, and pp. 153–157
  are mostly variant liturgy in italic Latin. **The entry count understates the work.** p. 153 n. 8 alone (the
  Vatican's *Sicut ovis* responsory, the *Te Christum laudamus* addition, cod. A's ℣, cod. F's versicle and the
  start of its prayer) runs ~30 lines across both columns and onto p. 154.
- **Notes carrying text rather than variants (render in full):** p. 152 n. 1 (the title and the editors'
  statement on the variety); p. 152 n. 7 (G's three-psalm nocturn with antiphons); p. 153 nn. 1, 2, 8 (alternative
  lessons and responsories); p. 154 n. 6 (the Vatican's *Commemoratio de beata Virgine* with its prayer; A C's
  substitutes; the *Suffragia*); p. 155 nn. 3, 4 (*quosdam versus satis insulsos*, the editors' "rather insipid
  verses"), 7; p. 156 nn. 3, 6 (the Vatican's prayers; *nec placent*); p. 157 nn. 2 (the borrowed last lines of
  the Vespers strophes: *Comm. Virgin.*, Ascension, *Comm. Conf. Pont.*, Ambrose hymn 62), 4 (the Vatican's
  *Commemoratio Virginis*, *Regina clementiae*), 7; p. 158 n. 1 (the Vatican's Compline prayer and cod. D's long
  Marian prayer *Deprecor te, sancta Maria*).
- **Editors' own sic marks:** *(!)* at p. 155 n. 3 (twice, cod. G's *velatus (!)*, *fangatus (!)*), p. 153's head
  tail (G *moreieris (!)*), and p. 158 n. 1 (*deflemus tua (!)*). These are Quaracchi's, so print *(!)* in both
  languages. They are not "(so printed)" sites.
- **Self-references inside the work (J-17 test cases):** p. 155 n. 1 *[vide supra pag. 152. notam 7.]*; p. 155 n. 2
  *[vide supra pag. 154. notam 2.]* and *[vide infra ad Completorium]*; p. 155 n. 6 *(vide supra pag. 154. notam
  1.)*; p. 154 n. 2 *vide infra ad Primam*; p. 157 nn. 3, 4 *ut supra ad Nonam / ad Laudes*; p. 155 nn. 4, 5 *ut
  supra*. PRED: the three `pag. N. notam M` pointers should bind to `bon-offpass` with `#fn-p152-7`,
  `#fn-p154-2`, `#fn-p154-1` once J-17 lands. The *ad Primam* / *ad Nonam* hour pointers have no ledger form.
- **Breviary and Missal pointers (J-14 test cases, the `Breviar. Roman.` barrier):** p. 153 n. 1 *ex Breviar.
  Romano (fer. V. in Coena Domini, Nocturn. I. Respons. 2.)*; p. 153 n. 8 *ex Breviar. Rom. (fer. VI. in Parasceve,
  Nocturn. 2. Respons. 2.)*; p. 154 n. 6 *in Missali Rom. in Missa votiva de VII Doloribus*, *[cfr. Brev. Rom. in
  festo S. Ioan. …]*; p. 156 n. 1 *Breviar. Rom. feria VI. in Parasceve, antiph. ad Benedictus*; p. 157 n. 7 *Brev.
  Rom. in Sabbato sancto vers. ad 3. Noct.* ⚠ PRED: *Respons. 2* / *Nocturn. 2* / *ad 3.* must not bind as a
  following Scripture locus, nor feed an *ibid.*
- **Scripture citations are dense in the notes:** Ps. 94, 2, 87, 1, 3, 58, 54, 116, 42, 63, 65, 108, 122, 21, 68,
  23, 56, 130, 29, 40, 150; Lam. 4:20, 3:30; Heb. 12:3–4, 2:10, 2:9; I Pet. 2:21–24, 3:18, 4:1, 4:13; Isai. 53:2–5,
  7, 12; Matt. 26–27; John 19, 10:15; Apoc. 5:9; Zach. 12:10; Gal. 6:14; Rom. 5:10. Psalms in Vulgate numbering.
  ⚠ The BODY prints *Psalmus 12.*, *42.*, *63.*, *115.*, *141.*, *29.*, *87.* with no verse, and *Canticum
  Simeonis, Luc. 2. 29.* PRED: the resolver may or may not take a body *Psalmus N.* with no verse. The builder
  reports what the ledger does.
- **Gutters (`tools/gutter-profile.py`, python3.11):** 152 **1130** (body 0.30–0.55; register 1133) · 153 **992**
  · 154 **1146** (register 0.66–0.93) · 155 **971** · 156 **1132** · 157 **980** (register 0.67–0.93) · 158
  **1133** (body 0.08–0.20). All are 53–57 px bands with a 4–9 px centre-rule island. ⚠ **On pp. 154 and 157 every
  body window fails** (188 px and 125 px runs; on narrowed windows the island is 23–31 px wide): **the hymns' short
  verse lines leave the left column's right half white**, and the window reads that white as gutter. Profile the
  register, or a prose stretch with both columns full. **This is a new member of the bad-window family: verse.**

## Corrigenda (PLATE p. 758, upper half at 0.5×): NO row for pp. 152–158

The body rows run … 128 (*§ 7 et 8* → *§ 6 et 7*), then **185** (*indicarent* → *iudicarent*). Nothing falls between.
No Corrigenda note is owed.

## "(so printed)" candidates found at scouting

- *Canticum Simeonis, Luc. 2. 29.* (p. 158 L): a period where Quaracchi's citations use a comma. The builder should
  confirm at 1× and decide whether it is ruling 70's case. Body Scripture labels may simply be set that way.
- Nothing else at 0.45×. The TEXT LAYER's *caelnm*, *Crueem*, *araaritudinem*, *Mortera*, *1S4*, *133* (= 153),
  *138* (= 158) and *Psalmus Hb.* (= 115) are scan errors, and the plate reads them correctly where the 0.45× view
  resolves them. The builder reads every word at 1×.

## Precedents for verse and liturgy (grep of `vol*/`, `manual-review/`, `CLAUDE.md`)

- **`CLAUDE.md` has no verse or liturgy rule.** Searches for *hymn*, *antiph*, *distich*, *metre*, *rhyme* and
  *hard break* return nothing.
- **Vol VIII ruling 8:** verse is set as a block with hard line breaks; the English is in plain lines without metre
  or rhyme; liturgical rubrics (*Antiph.*, *Psalm.*, ℟) are kept as printed. Ruling 9 gives liturgy its own
  mini-pilot (this one).
- **Vol VII ruling 215:** one line of verse is its own paragraph; two or more lines are a `>` block with hard
  breaks.
- **Vol VIII ruling 81 / `bon-lv-add` (the model):** strophes are `>` blocks with two-space hard breaks, **one block
  per strophe**, a blank line between blocks. **The English is line-for-line and literal**, with no metre or rhyme
  (*Iesus, liber signatus* → "Jesus, the sealed book"). **℟ is kept as the symbol in both languages**, and the
  refrain cue is translated (*℟. O crux etc.* → "℟. O cross, etc."). Anchors sit on verse lines.
- **Ruling 87/89 row:** *versiculus* / *versus* → "verse" and *stropha* → "strophe". That row was scoped to the
  *Lignum vitae*, where p. 86a n. 2 says the author uses *versus* for a strophe.
- **Ruling 141 (`bon-praep`):** Mass incipits are kept in Latin italics, untranslated. **They include psalms named
  by incipit (*Quam dilecta*, *Credidi*, *De profundis*).** The formula is "at the *Communion*". This office's Sext
  cue is *Psalmus 115. Credidi, propter quod etc.*, the same incipit.
- **Ruling 138 / 145:** `Oratio.` → "Prayer." as a `####` display line (`bon-praep`). Ruling 214's hard-break
  machinery is for the APPARATUS (`renderLines()`); the body verse uses `>` blocks, which already render.
- **Ruling 233:** *hora tertia* → "the third hour"; *Completorio* → "at Compline"; *Officium divinum* → "the Divine
  Office".
- Corpus usage: *patibulum* → **"gibbet"** (24 sites, `bon-lv-m2`, `bon-pvs-*`, Luke); *colaphizatus* →
  "buffeted" (`bon-lv-add`); *passio* → lowercase "passion" (≈ 33 sites against ≈ 6 capitalised). The corpus
  English has "Our Father" (13) and "Thanks be to God" (7). The 19 "Pater noster" hits are Latin halves.

## Register (ruling 10; rulings 27, 63, 89, 96, 116, 145, 171, 200, 233 bind the Opusc. I–VIII rows here)

Counts are TEXT LAYER over the band, approximate.

### Governed by a ruling or settled corpus usage (no question for Wilson)

| Latin (≈ hits) | Rendering | Authority |
|---|---|---|
| *piissimam animam suam* (p. 153 n. 8) · *ut pie creditur* (Vespers prayer) · *Pietatem tuam* (p. 154 n. 6) · *pietate plenissima* (p. 158 n. 1) | "most pious soul" · "as is piously believed" · "Thy piety" · "most full of piety" | rulings 57, 200; *septem donis* |
| *dulciter inebrient* (hymn) · *dulcem et amabilem* (p. 153 n. 8) · *Fili dulcissime* (p. 157 n. 4) | sweetly · sweet · most sweet | ruling 34 (lone *dulc-*; **zero *suav-* in the band**, so no same-sentence pair) |
| *gaudia verae lucis* (Matins blessing 1) | "the joys of the true light" | *lux* "light" |
| *quiescere* (Compline hymn) · *requie* (Terce hymn) · *in sepulcro quievisti* | rest | ruling 233 ("rest" for *quies*) |
| *devotione* (Compline prayer) | devotion | ruling 63 |
| *virtus / virtutibus* (6) | virtue / "power" for *per virtutem sanctae crucis* / *tuae passionis* | ruling 39's scope (*virtus* of the cross is power, not a habit; the builder reads each site) |
| *patibulum* (9) | gibbet | corpus |
| *colaphis caedi* | to be buffeted | `bon-lv-add` |
| *hora diei tertia / sexta / nona / prima / ultima* | "the third / sixth / ninth / first / last hour of the day" | ruling 233 |
| *pontifices* (lesson 1 ℣) | chief priests (Douay, a verse quoted as a verse) | ruling 230 is for *pontifex* as office; here the exemption test passes (Matt. 26 quoted, no body leans on it) |
| Scripture lessons, chapters, antiphons | Douay adjusted to Quaracchi's Latin | corpus rule |

### New in this work (each with a recommendation)

| Latin (≈ hits) | ⭐ Recommendation | Why |
|---|---|---|
| *Ad Matutinum / Nocturnum / Laudes / Primam / Tertiam / Sextam / Nonam / Vesperas / Completorium* | "At Matins. / At the Nocturn. / At Lauds. / At Prime. / At Terce. / At Sext. / At None. / At Vespers. / At Compline." | the received English hour names; ruling 233 has "at Compline" (Decision 5) |
| *Invitatorium · Hymnus · Antiph. · Psalmus · Capitulum · Lectio prima … · Absolutio · Bened. · Oratio · Canticum* | "Invitatory. · Hymn. · Antiph. · Psalm · **Chapter.** · First Lesson … · Absolution. · Blessing. · Prayer. · Canticle" | ruling 8 keeps *Antiph.* as printed (the abbreviation is English too); ruling 145 "Prayer." (Decisions 5, 10) |
| *Capitulum* (liturgical, ×8) [×7: Lauds to Compline; Matins has lessons instead; corrected at the gate, ruling 275] | **"Chapter."** + one `tr-capitulum` note: the hour's short scriptural reading, not a division of the work | the English breviary's term; the note stops a reader taking it for ruling 138's "Chapter N." (Decision 10) |
| *versus / versiculus* | **by sense:** "verse" for a line of a hymn (p. 154 n. 3 *Ultimus versus omnis strophae*, p. 157 n. 2), **"versicle"** for the liturgical ℣ (p. 153 n. 8 *Versiculus*, p. 157 n. 7 *Quoad versum*, *habet hunc vers.: ℣.*) | ruling 87's row was scoped to the *Lignum vitae*'s strophe sense; here both senses stand within three notes (Decision 12) |
| *responsorium / respons. br.* · *collecta* · *suffragia* · *commemoratio* | responsory / short responsory · collect · suffrages · commemoration | — |
| *cursus* (*Cursus de passione Domini*) · *horae* · *libellus precum* | "course" · "Hours" · "little book of prayers" | n. 1, Prolegomena |
| *passio* (31) | **passion** (lowercase; "Passion" only in the work's English title) | corpus majority |
| *vendito … prodito* (doxology ×8) | "sold … betrayed" | — |
| *opprobria* (6) · *contumeliae* (4) · *sputa* · *verbera* · *flagella* · *alapae* · *cicatrices* | reproaches · insults · spittings · blows · scourges · slaps · scars | — |
| *plaga* · *vulnus* | **"stripe"** · "wound", kept apart (Matins *plagas sacratissimas*, Lauds *vulnerum*) | the Douay's "stripes" for *plagae* |
| *aspersio sanguinis* | sprinkling of the blood | I Pet. 1:2 Douay |
| *refrigerium* | refreshment | — |
| *sol iustitiae* · *Iudex iudicum* · *corona virginum* · *Rex altissime* | sun of justice · Judge of judges · crown of virgins · most high King | the borrowed hymn lines: literal, as Englished in their own hymns |
| *Conditor alme siderum* · *Aeterna Christi munera* (borrowed last lines, p. 154 n. 3) | "kindly Creator of the stars" · "the eternal gifts of Christ" | literal; n. 3 names them as borrowings, so no `tr-` note is needed |
| ***Consors paterni luminis*** (Vespers hymn, strophe 4) | **"Sharer in the Father's lumen"** | rulings 86 / 142 / 197: *lumen* in body text, not Scripture quoted (Decision 11) |
| *clave mortis tuae dignantissimae* (None prayer) | "by the key of thy most condescending death" | *dignari* "deign" (*condescend*); one `## Notes` line |
| *planctus et lamentatus* · *compunctione* · *moestissima* | bewailed and lamented · compunction · most sorrowful | *planctus* is a ruling-96 row ("lament") for the noun; this is the participle |
| *Plangent eum quasi unigenitum* (Zach. 12:10 adapted) | "They shall mourn for him as for an only son" | Douay |
| *Iube domne benedicere. Bened.* · *Tu autem.* | **"Bid, sir, a blessing. Blessing."** · **"But thou."** + one `## Notes` line (*Tu autem, Domine, miserere nobis*) | literal; *domne* is the contracted vocative to a cleric (Decision 9) |

## Proposed manifest (for Wilson's OK)

Under **ruling 3** (≤ 8 pp → ONE chunk) and **ruling 135** (suffix-less id, `type: opusculum`, division 1):

| Chunk | Div. | Pages | ¶ | Content | ≈ pp | notes | Boundary at its end |
|---|---|---|---|---|---|---|---|
| `bon-offpass` | 1 | 152–158 | — | display stack (title anchored) · eight hours (Matins with its Nocturn and three lessons) · the eight hymns · Compline's prayer | 6.0 | 49 | work end (tailpiece; p. 159 opens Opusc. X) |

- **No `paragraphs:`.** There are no ¶ numbers in the work (PLATE, all seven leaves). The hour headings are the
  only interior address: `### At Matins.` … `### At Compline.` (Latin `### Ad Matutinum.` …), with
  `#### At the Nocturn.` under Matins. Display rubrics (`Hymnus.`, `Capitulum.`, `Lectio prima.`, `Oratio.`) are
  `####` lines (the `bon-praep` `#### Oratio.` form). Run-in labels (*Antiph.*, *Psalmus*, *Absolutio.* …) are
  italic at the head of their paragraph, as printed. ℣ / ℟ items are one paragraph each, as printed.
- **Frontmatter:** `work: officium-passione`, `division: 1`, `type: opusculum`, no `attribution`.
- **Registry:** `WORKS["officium-passione"]`: book 30, tome 8, `classis: VOL8_CLASSIS_I`, title *Officium de
  passione Domini*, **initial `D`** (*Domine, labia mea*), division 1 *Officium de passione Domini*,
  `divisionLabel: "Opusculum"`. ⭐ **`countLabel: "8 hours"`** (Decision 3). Meta row: `titleEn`, **genre
  "Liturgical office"** (new; none of the eleven existing genres fits), `unit: ["hour", "hours"]`. As the chunk
  lands: `KNOWN_TOTALS_VOL8` rows, the ledger line, and the census prefix `bon-offpass` (suffix-less). `VOL8_WORKS`
  gains the work at its close (the ruling-253 form).
- **Alternative B (two chunks):** `bon-offpass-1` Matins–Lauds (152–154, through the Lauds prayer; p. 154 nn. 1–6)
  and `bon-offpass-2` Prime–Compline (154–158; p. 154 nn. 7–8 forwarded, n. 7 anchoring `AD PRIMAM⁷`). This gives
  smaller builds and a hand-off on p. 154 split 6/2. ⚠ It costs a hand-off, a seam that falls inside a leaf, and two
  ids for a work of 6 pp. The Matins half is also the heavy one (three lessons, the longest notes). **Not
  recommended:** ruling 3 covers this work, and nothing in it resists one chunk.

## Burn estimate (hard stop 6)

**Measured per WORK (Wilson's brief):** Opusc. VII (3 pp, 1 chunk, 35 notes) 0.22 + 0.28 + 0.23 + 0.16 = 0.90M ·
Opusc. V (8 pp, 1 chunk, 76 notes) ≈ 0.94M all-in · Opusc. VIII (21 pp, 5 chunks, 183 notes) build 1.62 + gate 0.28 +
apply 0.18. This scouting is already spent (≈ 0.25M) and is not counted below.

| Item | ⭐ est. | range | basis |
|---|---|---|---|
| `bon-offpass` + registry / meta / genre lines | **≈ 0.38M** | 0.32–0.46M | VII built 3 pp in 0.28M. This is 6 pp and 49 notes, but the notes are long and the genre is new: ℣ / ℟, the cue rules, `\*` escaping, eight hymns, the doxology ×8. Above VII, at or above V's chunk. |
| work-close gate | **≈ 0.24M** | 0.20–0.28M | VII 0.23 (one chunk); verse and cue conformance adds checks |
| applying its rulings | **≈ 0.16M** | 0.12–0.20M | VII 0.16, VIII 0.18 |
| **remaining for the work** | **≈ 0.78M** | **0.64–0.94M** | |

- **Alternative B (two chunks):** build ≈ 0.30 + 0.32 = 0.62M, gate ≈ 0.26M, apply ≈ 0.17M → **≈ 1.05M (range
  0.92–1.2M)**, i.e. ≈ +0.27M for the split.
- One Opus agent for the chunk; the gate and its application each have their own agent, run sequentially (rulings
  17, 46, 76, 106, 133, 158, 187, 218). The go should also cover running the gate straight after the build (the
  ruling-187 / 218 form), with the stop at its docket.

## Traps (do not re-derive)

- ⛔ **EIGHT hour headings, not seven: Prime is there** (`AD PRIMAM⁷`, p. 154 R). The sheet's row omits it. `AD
  NOCTURNUM.` is a sub-part of Matins, not a ninth hour.
- ⛔ **The anchor is on the TITLE line** (`OFFICIUM DE PASSIONE DOMINI¹`).
- ⛔ **`*` is printed text** (the responsory repetendum mark and the Invitatory's *\* Venite adoremus*). Escape it
  `\*` in Markdown, or the renderer italicises the line. Check the rendered page.
- ⛔ **℣ is new to the corpus.** Use U+2123 ℣ and U+211F ℟ in both languages. Check that the site font has the
  glyph.
- ⛔ **`Capitulum.` here is the liturgical chapter, a short reading.** It is not a division, and it is not ruling
  138's "Chapter N." There are eight.
- ⛔ **The doxology quatrain is printed in full after all eight hymns.** Transcribe all eight. The anchor *sine⁶*
  stands only in the first (p. 152).
- ⛔ **Verse breaks the gutter windows** (pp. 154, 157). Profile the register.
- ⚠ **Two page-crossing runovers** (p. 152 n. 10 → 153; p. 153 n. 8 → 154). p. 153's and p. 154's registers open
  mid-sentence.
- ⚠ **The cue lines are not all the same kind** (Decision 8). A psalm cue names a text not printed here. An
  antiphon cue, a responsory repetendum or *Et inclinato* repeats text printed in full a few lines away.
- ⚠ **The apparatus is alternative LITURGY, not variants of words.** Render each alternative text in full, Latin and
  English, with its own ℣ / ℟ / * marks. *R. br.* is "short ℟.".
- ⚠ **`AD VESPERAS.` is in a different fount.** It is the same heading level.
- ⚠ **No ¶ numbers, so no `paragraphs:` and no J-18 case.** No marginalia. No `Explicit`.
- ⚠ The editors' *(!)* marks are theirs. Print them; they are not "(so printed)" sites.

## Plates

- **Extracted this session** (300 dpi, `raw/vision/vol8/`, gitignored, **left in place for the build**): **pp.
  153–159** (7 files, 2130 × 3317). p. 152 and p. 758 pre-existed. Reduced views and the Prolegomena p. LXI render
  went to the session scratch directory only, not the repo.
- Nothing was deleted. After the work-close gate, pp. 153–158 can go (the ruling 216 / 254 pattern). Keep p. 152 for
  the reference set and p. 159 for Opusc. X's pilot.

## J-list (how later works cite this one)

- **No inbound citation exists.** A grep of `vol*/`, `index/citations.tsv` (`tom8:p152…158`: none) and the Vol VIII
  text layer after p. 158 (*pag. 152–158*, *Officium / Cursus de passione*: none) finds nothing. The only mention is
  the Vol I Prolegomena authorship table (not a locus). **No resolver row is proposed.** Should a later work cite it
  (*Officium de passione* / *de cruce*, *ad Nonam*), that work's pilot queues the row then. It would bind to
  `bon-offpass` with an hour anchor.
- **J-17 test cases** (self-references, above): p. 155 nn. 1, 2, 6 → `bon-offpass` `#fn-p152-7` / `#fn-p154-2` /
  `#fn-p154-1`.
- **J-14 test cases** (Breviary / Missal barrier, above): p. 153 nn. 1, 8; p. 154 n. 6; p. 156 n. 1; p. 157 n. 7.
- Outbound to an earlier Vol VIII work: none in this office. (Opusc. X p. 159 n. 2 *Cfr. supra Opusc. III. Ligni
  Vitae prolog. n. 2.* belongs to the next pilot.)

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build the *Officium de passione Domini* (1 chunk + gate + applying its rulings, ≈ 0.78M tokens, range
   0.64–0.94M), one Opus agent per step, sequential, the gate run straight after the build?** ⭐ **go**. *Alt:*
   hold.
2. **Manifest: ONE chunk `bon-offpass`, pp. 152–158, `type: opusculum`, division 1, no `paragraphs:` (no ¶ numbers
   printed); id `bon-offpass`, not `bon-off` (keeps the prefix clear for XIX *Epistolae officiales*)?** ⭐ **yes**.
   *Alt:* two chunks split at `AD PRIMAM` (≈ 1.05M).
3. **English title "Office of the Passion of the Lord", slug `officium-passione`, book id 30, `countLabel` "8 hours",
   unit "hour", new genre "Liturgical office"?** ⭐ **yes**. *Alt:* "Office on the Passion of the Lord"; or no
   `countLabel` (the card reads "One text").
4. **No attribution label (genuine, *satis certum*, Prolegomena § 9 a: the St Louis testimony); one `## Notes` line
   that the printed text is the editors' choice among divergent codices, mostly A B D (§ 9 b, p. 152 n. 1)?** ⭐
   **yes**.
5. **Headings: the eight hours as `###` "At Matins. / At Lauds. / At Prime. / At Terce. / At Sext. / At None. / At
   Vespers. / At Compline.", `#### At the Nocturn.` under Matins; `Hymnus.` / `Capitulum.` / `Lectio N.` / `Oratio.`
   as `####` display lines ("Hymn." / "Chapter." / "First Lesson." / "Prayer."); *Antiph.*, *Psalm*, *Invitatory.*,
   *Absolution.*, *Blessing.* as run-in italic labels, *Antiph.* kept as printed (ruling 8)?** ⭐ **yes**.
6. **Verse: each strophe a `>` block with hard breaks (the `bon-lv-add` form, a blank line between strophes); the
   English line-for-line and literal, without metre or rhyme; the doxology transcribed at all eight sites?** ⭐
   **line-for-line**. *Alt:* English as prose per strophe.
7. **℣ (U+2123) and ℟ (U+211F) kept as symbols in both languages; the printed `*` kept and escaped `\*`?** ⭐
   **yes**.
8. **Cues. (a) Psalm and canticle incipits keep the printed Latin, in italics and untranslated, with the number as
   printed: "Psalm 12. *Usquequo, Domine, oblivisceris me in finem* etc.", "at the *Benedictus*", "*Nunc dimittis*
   etc." (ruling 141, which already kept *Credidi* untranslated). (b) Antiphon cues, responsory repetenda and the
   Invitatory refrain are in English, the cue being the opening words of the full English text printed nearby,
   which keeps the Latin order where literal English allows ("Antiph. Insults." / "Antiph. Insults and terrors have
   I suffered from them …").** ⭐ **split**. *Alt:* all cues in Douay English; or all cues in Latin.
9. **Fixed formulas in English: "Glory be to the Father, etc.", "Our Father.", "Thanks be to God.", "Who livest and
   reignest, etc.", "Bid, sir, a blessing." / "Blessing.", "But thou." (+ a Notes line); *Kyrie eleison, Christe
   eleison*, *Alleluia*, *Amen* kept?** ⭐ **yes**. *Alt:* "Pray, sir, a blessing" (the breviary English).
10. ***Capitulum.* (the hour's short reading) → "Chapter.", with one `tr-capitulum` note saying it is a liturgical
    reading and not a division?** ⭐ **Chapter**. *Alt:* "Little Chapter." with no note.
11. **Vespers hymn *Consors paterni luminis* → "Sharer in the Father's lumen"** (rulings 86 / 142 / 197: the hymn is
    body text, not Scripture quoted; one `tr-lumen` note on `bon-praep`'s model)? ⭐ **lumen**. *Alt:* "light"
    (verse exemption, which no ruling has granted).
12. ***versus / versiculus* by sense: "verse" for a hymn line, "versicle" for the liturgical ℣** (ruling 87's row
    scoped to the *Lignum vitae*'s strophe sense)? ⭐ **yes**.
13. **New register rows as tabled** (hours, rubric labels, *plaga* "stripe" / *vulnus* "wound", reproaches /
    insults, sold / betrayed, passion lowercase, *dignantissimae* "most condescending", the borrowed hymn lines
    literal)? ⭐ **ratify** (provisional until the work-close gate).
14. **J-list: no resolver row (no inbound citation exists); p. 155 nn. 1, 2, 6 recorded as J-17 test cases and the
    five Breviary / Missal pointers as J-14 test cases in the queued tool job; nothing built now?** ⭐ **record**.
15. **Deploy reminder (no answer needed now):** ruling 11's next boundary is after Opusc. X, the *Vitis mystica*, the
    next work and the largest in Classis I (71 pp, ≈ 40 pp of Additamenta). This work's close carries no deploy.
    Push and deploy stay Wilson's own OKs.
