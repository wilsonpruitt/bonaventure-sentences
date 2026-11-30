# Opusc. VII *De regimine animae*: mini-pilot scouting (2026-11-30)

Ruling 186 requires this pilot and its own "which model, and go?". This is scouting only. No chunk was built or
edited, and no registry or site code was touched. Facts are labelled **PLATE** (read on the 300 dpi leaf; whole
leaves at 0.6×), **TEXT LAYER** (`raw/doctorisseraphic08bona_djvu.txt`, band **L36325 → L36812**, ≈ 2.65K words
apparatus included; a prediction only), or **PRED**. The format follows `praeparatione-missam-pilot-scouting.md`,
cut to the size of a three-page work.

## Identity

- **Display heading (PLATE p. 128):** `OPUSCULUM VII.` / **`DE REGIMINE ANIMAE¹`**, ornamental rule, white space, then
  the two-column body straight away: ¶ 1 *Primum omnium necesse habes, anima mea …*. ⭐ **The TITLE line carries the
  anchor** (n. 1, the title tradition and the addressee). No `PROLOGUS`, no capitulum or § heading anywhere, no
  half-title.
- **The verdict (Prolegomena C. I § 7, p. LIX = PDF 65, PLATE; the codex list runs onto p. LX = PDF 66, TEXT LAYER
  L7472–7656):**
  - **Genuine.** Only Oudin doubted it, for its "barbarous words" (*viscerosa, annihilatio, vilipensio,
    deordinari*); the editors answer that such words are normal in a 13th-century author and occur in Bonaventure's
    certain works (Bonelli). All the codices (setting aside the mutilated n. 7), Trithemius, Forestus, Marianus and
    the editions from Cologne 1486 on give it to him: ***libellum legitimum iudicamus.***
  - **The addressee is left UNDECIDED (§ 7 b):** *rem hanc controversam relinquimus iniudicatam.* The Vatican and
    six codices title it *ad Blancham, reginam Hispaniae*; Oudin and the Venetian editors make it a soliloquy to the
    writer's own soul; Bonelli argues for a devout woman. The editors weigh both: the feminine *abusa es* (¶ 6) does
    not prove a woman, since the author may address his own *anima* (fem.) as in the *Soliloquium*; codices A B
    address a male religious; *moralis honestas et regularis observantia* (¶ 8) suits a religious, not Queen Blanche;
    the closing *Quod tibi ipse praestare dignetur* tells against Oudin's monologue. Perhaps a prologue fell out, or
    a private letter was published by others.
  - **Bl. Isabella of France is REJECTED** (§ 7 end, and p. 128 n. 1): Sbaralea and Bonelli proposed Isabella, St.
    Louis's sister; the editors find it *improbabilis* (reasons given at Opusc. VI's §). The "Blanche" of the title
    tradition is Blanche, **daughter** of St. Louis, wife of Fernando de la Cerda (p. 128 n. 1).
  - **Codices: 13** (6 collated, sigla A–F: Trier ×2 = A B, Assisi = C [via Bonelli's edition], Paris Mazarine = D,
    Munich Univ. = E, Munich Reg. = F; 7 not collated). ⚠ TEXT LAYER only, not in the chunk: the *Tabulae codicum*
    give D as "n. 8" and A as "398" against the elenchus's n. 5 and 599 (599 read on the plate).
  - **No attribution label; no Additamenta.**
- **Title tradition (PLATE p. 128 n. 1; Prolegomena):** *Opusculum ad Blancham Hispaniae Reginam* (Vat.); *Epistola
  ad Dominam Blankam, reginam Hispanie de regimine anime* (Cologne 1486 and most editions; codd. D E F and four
  uncollated); *Meditatio, quam scripsit frater Bonaventura cuidam devote domine* (C); *tractatus
  compendiosissimus … in quo relucet perfectio admirabilis interioris exteriorisque hominis* (A, Metz); explicits
  *compendiosa doctrina vite spiritualis* (A B), *regimen conscientie* (D), *via devotionalis* (Tours). The printed
  title *De regimine animae* has no note saying the editors chose it.
- ⚠ **Not this work:** `vol1/bon-sent-I-proleg.md` l. 1876 lists a *Meditatio, sive de regimine animae* with incipit
  *Ave Maria* — a different piece. The corpus does not yet cite Opusc. VII anywhere (grep `vol*/`).
- Proposed:
  - slug **`regimine-animae`**
  - id **`bon-regim`** (single chunk, ruling 135). ⛔ **Not `bon-reg`**: unused today, but Opusc. XVI *Expositio
    super Regulam*, XVII *Sermo super Regulam* and XX *Regula novitiorum* will want a `bon-reg…` prefix, and a
    suffix-less `bon-reg` is a census prefix (the `bon-red` blind-spot class). `bon-regim` and the slug are unused
    (grep of `vol*/`, `site/scripts`, `tools`, `manual-review`: nothing).
  - **book id 28** (`build-content.mjs` WORKS ends at 27 `perfectione-vitae-sorores`, L1755)
  - English title **"On the Governance of the Soul"** (Decision 3; "Rule" is avoided because three Classis II works
    are about the Franciscan *Regula*)

## Structure (PLATE pp. 128–130 read whole)

**ONE ¶ RUN, ¶¶ 1–10, no headings of any kind.** The structure is a triad of triads, visible only in the marginalia:

| ¶ | Pages | Content |
|---|---|---|
| 1–2 | 128 | think of God *altissime, piissime, sanctissime* (marg. `Triplici modo de Deo sentiendum.`); Ps. 96:8–9, Ps. 144:9, Isai. 6:3 |
| 2 (end)–3 | 128–129 | the threefold *Sanctus*; the law: *cor humile* to the Most High, *cor devotum* to the Most Pious, *cor illibatum* to the Most Holy |
| 4–7 | 129–130 | examination; penance: the threefold fear (¶ 5), sorrow (¶ 6), desire (¶ 7), each *vehementer / vehementius / vehementissime* |
| 8–10 | 130 | exercise *ad extra*: threefold modesty (¶ 8), justice (¶ 9), piety (¶ 10); *memoria Crucifixi*; doxology *… in saecula saeculorum. Amen.* |

- **No letter form:** no salutation, no address line, no prologue; the second person (*anima mea*, *tu*) throughout.
  The close is a short doxology, then **`Exᴘʟɪᴄɪᴛ.`** (small caps, centred).
- **No verse, no `Oratio.`, no liturgical display.** Scripture quotations are italic in the prose (≈ 20).
- **Codex rubrics recorded only in the apparatus (A B):** p. 129 n. 1 *Sequitur conversio ad legem Dei*; n. 5
  *Sequitur conversio ad poenitentiam*; p. 130 n. 3 *Sequitur exercitium virtutis ad extra*. Not headings.
- **Marginalia (≈ 19):** p. 128 `Triplici modo de Deo sentiendum.` · `Altissime.` · `Piissime.` · `Sanctissim[e].`;
  p. 129 L `[I]tem, respi[ci]endum ad [le]gem Dei.` · `[H]aec iubet [ex]hibere pri[m]o cor hu[m]ile.` ·
  `[S]ecundo, cor devotum.` · `[T]ertio, cor illibatum.` · `[D]e his tota [vi]ta est exa[m]inanda.`; p. 129 R
  `Praestanda est emenda.` · `Dolor habeat duos comites.` · `Primo, de triplici timore iudiciorum divinorum.` · `De
  triplici dolore propter peccata.` · `Secundo, de triplici ardore desiderii.`; p. 130 `Item, te exerce ad tres
  virtutes.` · `Primo, ad triplicem modestiam.` · `Secundo, ad triplicem iustitiam.` · `Tertio, ad triplicem
  pietatem.` · `Notandu[m].` ⚠ **Clipped:** the recto (129) loses its inner-left glosses' first letters; the versos
  (128, 130) their outer-right. Ruling 125's form (brackets; read each at 1×).
- **Running heads** `OPUSCULUM VII. DE REGIMINE ANIMAE.` on 129 and 130; sheet signature `S. Bonav. — Tom. VIII.`
  / `17` at p. 129's foot.

## The work's END (fixed positively on the plate)

- **p. 130 (PLATE):** ¶ 10 ends ~0.58 down the right column, *… quod tibi ipse praestare dignetur qui est benedictus
  in saecula saeculorum. Amen.*, then **`Exᴘʟɪᴄɪᴛ.`** centred at ~0.62; the left column ends level with ¶ 9's
  opening; the register (14 notes) fills ~0.66–0.92. No ornament, no editors' statement.
- **p. 131 (PLATE):** `OPUSCULUM VIII.` / `DE SEX ALIS SERAPHIM`, ornamental rule, white space, `PROLOGUS.` at the
  head of a fresh leaf (no anchor visible at 0.5× on either line: PRED for Opusc. VIII's pilot).
- **Work = pp. 128–130**, ≈ 2.4 pp of text (p. 128's upper ≈ 30 % is the display stack). The sheet's row (128–130,
  3 pp, 2.7K words, "undivided") is right.

## Unit boundaries and forwarding

One chunk; nothing forwarded or inherited (p. 128 opens on a fresh leaf, p. 131 opens Opusc. VIII).
- **No page-crossing runover:** each register opens with its own n. 1.
- **One gutter runover:** **p. 129 n. 6** (*Epist. ad Rom. 8, 26. — Supra Vat. ponit attribuas pro* | *tribuas …
  in uno horum.*). p. 128's left block is n. 1 alone (long) and ends complete; p. 130's left ends complete at n. 8.
- Ledger line: `bon-regim	p.129 n.6:gutter`.

## Apparatus

- **Counted on all three leaves:** p. 128 **9** · p. 129 **12** · p. 130 **14** = **35** (`KNOWN_TOTALS_VOL8`
  128: 9, 129: 12, 130: 14).
- **Anchored heading:** p. 128 n. 1 on the title (long: Blanche, the title tradition, the A B / C readings at *anima
  mea*: A B *Christi religiose servitor*, C *Christi ancilla*; Bonelli's reporting habit). Render in full.
- **Notes carrying text, not variants (render in full):** p. 128 n. 1; p. 128 n. 3 (the editors' account of the
  italics as a *tabula seu schema*, with a **three-line brace display**: *si cuncta* { *de nihilo creantis … /
  gubernantis … / iudicantis …* } — Decision 10); p. 129 n. 5 (¶¶ 4–5 lost in Bonelli's edition, *errori
  typographico*); p. 130 n. 14 (A B's alternative close and explicit, *[A sed scripta anno 1490]*); the three A B
  rubrics above.
- **Cross-references:** p. 128 n. 2 *Breviloq. p. I. c. 2* (`bon-brev-p1-c2`), *QD de Mysterio Trinit. q. 1. a. 2.*
  (`bon-qmt-q1-a2`), *Collation. de septem Donis … collat. 3. n. 5* (`bon-don-c3`); p. 129 n. 3 *Itinerar. mentis in
  Deum, c. 4. n. 3* (`bon-itin-c4`); p. 129 n. 9 *Collat. de septem Donis … collat. 2. n. 10-13* (`bon-don-c2`),
  *IV. Sent. d. 50. p. I. a. 2. q. 2; p. II. a. 2. q. 1.*; p. 130 n. 7 *Cfr. supra pag. 128, nota 1* and n. 14 *vide
  pag. 128, notam 1* — **self-references into this chunk** (J-17's *nota / notam* class; expect `tom8:p128` to bind
  to `bon-regim` itself). p. 129 n. 11 carries an editors' bracketed *[Prov. 6, 4.]*.
- **Gutters (`tools/gutter-profile.py`, python3.11):** p. 128 **1119** (rows 0.33–0.47; a 0.10–0.60 window hits the
  display stack and finds no gutter) · p. 129 **992** · p. 130 **1123** (register region 1121 agrees). All 53–57 px
  bands with a 4–7 px centre-rule island: the leaf's normal.

## Corrigenda (PLATE p. 758): ONE row

- **`128 nota 1. lin. 19. pro c. I. § 7 et 8 lege c. I. § 6 et 7.`** Verified: line 19 of p. 128 n. 1 reads *in
  nostris Prole-|gomenis c. I. § 7 et 8*; the Prolegomena themselves repeat the correction (*Obiter notamus …*,
  p. LIX), and § 6 / § 7 are indeed Opusc. VI / VII. No row for pp. 129–130 (the next is p. 185). → Decision 5.

## "(so printed)" sites

- None found at 0.6×. The TEXT LAYER's *conformitaiem*, *Dolc*, *poeniteiitiam* are scan errors (plate reads
  correctly) [*Dolc* is the PLATE's reading (italic *c*, no eye, 8×), not a scan error; the builder found five
  so-printed sites, p. 128 n. 9 *Isai, 6, 4.*, ¶ 4 *conspcctu*, ¶ 6 *Dolc*, ¶ 8 *tc*, p. 129 n. 9 *Cfr Cullat.*;
  corrected at the gate, ruling 205]. The builder reads every word at 1× as usual.

## Register (ruling 10; rulings 27, 63, 89, 96, 116, 145, 171 bind the Classis I rows here)

Counts are TEXT LAYER over the band, approximate.

### Governed (no question for Wilson)

| Latin (≈ hits) | Rendering | Authority |
|---|---|---|
| *pietas* (7) incl. I Tim. 4:8 *pietas ad omnia valet* | **piety**, inside the verse too ("piety availeth to all things": Quaracchi's *valet*, n. 11 *utilis est*) | *septem donis* ruling (I Tim. 4:8 named there) |
| *piissime / Piissimo* (4) | most piously / the Most Pious | ruling 57 |
| *benignam* (¶ 2) | kind | ruling 57 ("kind" free for *benignus*) |
| *suavis* (Ps. 144:9, lone, quoted verse) / *suavitatum* (¶ 3, lone) | "The Lord is sweet to all" (Douay) / "sweetnesses" | rulings 34, 58 (no same-sentence *dulcis*: zero *dulc-* in the band) |
| *charismata* (¶ 7) | gifts | ruling 62 |
| *complacentia* (¶ 7) | complacency | ruling 29 |
| *contuitu* (¶ 2) / *intuitu* (¶ 1) | contuition / intuition, kept apart | Vol V ruling 3 |
| *ratio* (¶ 1 *rationis intuitu*, ¶ 8 *recta ratio*) | reason / right reason; **no exemplar *ratio*** | ruling 41 not reached |
| *devotio / devotus* (3) | devout | ruling 63 |
| *affectus* (3) | affection | ruling 31 |
| *mens* (¶ 3, ¶ 10) | mind | rulings 55, 63 |
| *sumere eucharistiam* | receive the Eucharist | ruling 145 |
| *poenitentia / contritus / confessio / satisfactio* | penance / contrite / confession / satisfaction | ruling 116 |
| *planctus / luctus* (Jer. 6:26, quoted verse) | Douay "mourning … a bitter lamentation" | verse quoted, body does not lean |
| *Isai. 6:3 Sanctus* ×3 | Holy | — |
| *otium* (¶ 8 *in otio et labore*) | idleness | ruling 42 |
| *misericordia / miserationes* (Ps. 144:9) | mercy / Douay "tender mercies" | quoted verse |

### New in this work (each with a recommendation)

| Latin (≈ hits) | ⭐ Recommendation | Why |
|---|---|---|
| ***altissime, piissime, sanctissime*** (the spine, ¶¶ 1–3) | adverbs **"most highly, most piously, most holily"**; datives **"the Most High, the Most Pious, the Most Holy"**; *optimus Deus* **"the best God"** (corpus ×2) | the triad is the work's structure (marginalia); keep it visible (Decision 7) |
| *cor humile / devotum / illibatum* | humble / devout / **unsullied** heart | Ps. 118:80 in the same ¶ has *immaculatum* (Douay "undefiled"): keep them apart |
| ***viscerosam*** (¶ 2, one of Oudin's "barbarous" words) | **"visceral"**, one `## Notes` line (the bowels of mercy image; Prolegomena § 7 a) | the *invisceratio* ruling (145) kept the image; Decision 8 |
| *liberalem / liberalissime* | liberal / most liberally | — |
| *perpessio*, *datio*, *assumtio* | suffering, giving, assumption | — |
| *animus* (*dolor animi*, *in animo*, *ex animo*) | **"mind"** (*dolor animi* "sorrow of mind"); *ex animo* "heartily" | ¶ 5 has *cor humile* in the *dolor animi* sentence, so "heart" is taken |
| *timor / dolor / ardor* (*vehementer / vehementius / vehementissime*) | fear / sorrow / ardour; "vehemently / more vehemently / most vehemently" | the gradation is the argument |
| *modestia* (7) | modesty (Phil. 4:5 Douay "modesty", matches) | corpus ×94 |
| ***honestas*** (*modestia honestatis*; *moralis honestas*; I Cor. 14:40 *honeste*) | **"decency"** (→ Douay "Let all things be done decently") | aligns body and verse at no cost; Decision 9 |
| *regularis observantia* | regular observance | corpus ×1 |
| *parsimonia / disciplina / moderamen / regulatio, ordinatio, compositio* | parsimony / discipline / moderation / regulation, ordering, composing | — |
| *iustitia integra / ordinata / perfecta*; *sociabilitas*; *castigatio* | whole / ordered / perfect justice; sociability; chastisement | n. 9 *alias societatem* |
| *zelus divini honoris* | zeal for the divine honour | — |
| *horas canonicas persolvere*; *Missam audire* | to discharge the canonical Hours; to hear Mass | — |
| *Sponsus* (¶ 3 *sanctissimo Sponso*) | the most holy Spouse | Canticle register |
| *Exᴘʟɪᴄɪᴛ.* | "Here it ends." | `bon-praep` precedent |

## Proposed manifest (for Wilson's OK)

Under **ruling 3** (≤ 8 pp → ONE chunk) and **ruling 135** (suffix-less id, `type: opusculum`, division 1):

| Chunk | Div. | Pages | ¶ | Content | ≈ pp | notes | Boundary at its end |
|---|---|---|---|---|---|---|---|
| `bon-regim` | 1 | 128–130 | 1–10 | display stack (title anchored) · ¶¶ 1–10 · `Explicit.` | 2.4 | 35 | work end |

- **`paragraphs: "1-10"`** — one run, so the field is carried (the `bon-sol-c3` / `bon-orat` form; rulings 112 /
  144 / 170 omit it only for multi-run chunks). No J-18 case.
- **Frontmatter:** `work: regimine-animae`, `division: 1`, `type: opusculum`, no `attribution`.
- **Registry:** `WORKS["regimine-animae"]`: book 28, tome 8, `classis: VOL8_CLASSIS_I`, title *De regimine animae*,
  **initial `P`** (*Primum*), division 1 *De regimine animae*. ⭐ **No `countLabel`:** the card prints **"One text"**
  (commit `ebf7677`'s rule), which is true of an undivided work, as for `oratio-dominica`; `bon-praep` needed the
  field only because its one chunk holds a prologue and two capitula. Meta row: `titleEn`, genre "Mystical treatise",
  `unit: ["text", "texts"]` (the `oratio-dominica` precedent). Rows as the chunk lands: `KNOWN_TOTALS_VOL8`, the
  ledger line, the census prefix `bon-regim` (suffix-less). `VOL8_WORKS` gains the work at its close (ruling-184 form).

## Burn estimate (hard stop 6) — measured Vol VIII figures

Measured: `bon-praep` (one chunk, 8 pp) ≈ 0.36M; small additamenta ≈ 0.24–0.30M for 1.5–2.5 pp; work-close gates
≈ 0.21–0.25M; applying a gate's rulings ≈ 0.09–0.17M. The fixed cost per chunk dominates at this size.

| Item | est. | range | arithmetic |
|---|---|---|---|
| `bon-regim` + registry rows | **≈ 0.27M** | 0.24–0.31M | 2.4 pp / 35 notes sits at the additamenta end; one long n. 1, no headings |
| work-close gate | **≈ 0.15M** | 0.12–0.19M | below the 0.21–0.25M measured for 3–4-chunk works: one chunk, 3 pp, one ¶ run |
| applying its rulings | **≈ 0.08M** | 0.06–0.12M | below the measured 0.09–0.17M if the docket is short; the VOL8_WORKS commit is fixed cost |
| **total** | **≈ 0.50M** | **0.42–0.62M** | |

One Opus agent for the chunk; the gate and its application each their own agent, sequential (rulings 17, 46, 76).

## Traps (do not re-derive)

- **The anchor is on the TITLE line** (`DE REGIMINE ANIMAE¹`), not on a `PROLOGUS` (there is none).
- **One ¶ run 1–10, no headings**; the triads live only in the marginalia and the italics.
- **The addressee is undecided by the editors.** Do not add "to Blanche" or "to Isabella" anywhere; Isabella is
  rejected outright. The feminine *abusa es* (¶ 6) and *imitatrix perfecta* (¶ 9; A B *imitator perfectus*, n. 10)
  agree with *anima mea* (Decision 6).
- **p. 128 n. 1 line 19: the Corrigenda row** (§ 7 et 8 → § 6 et 7).
- **p. 128 n. 3's brace schema** is a display inside a note, not verse.
- **p. 129 n. 6 runs over the gutter**; no page-crossing runover.
- **p. 130 nn. 7, 14 point back to p. 128 n. 1** (the same chunk).
- **The A B rubrics (*Sequitur conversio …*) are apparatus, not headings.**
- **Gutter window from 0.10 on p. 128 hits the display stack;** profile 0.33–0.47.
- **Clipped marginalia both sides.** No Additamenta, no attribution label.

## Plates

- **Extracted this session** (300 dpi, `raw/vision/vol8/`, gitignored, **left in place for the build**): **pp. 129,
  130, 131** (2130 × 3317). p. 128 pre-existed. p. 758 read from the existing plate.
- Prolegomena PDF 65 (p. LIX) rendered at 100 dpi to the session scratch dir only, not the repo.
- Nothing was deleted. After the work-close gate, pp. 129–130 can go (the ruling 156 / 185 pattern); keep p. 128 if
  the reference set wants the work-opening leaf, and p. 131 for Opusc. VIII's pilot.

## Decisions for Wilson (each answerable in one word; ⭐ = recommendation)

1. **Burn: build *De regimine animae* (1 chunk + gate + applying its rulings, ≈ 0.50M tokens, range 0.42–0.62M), one
   Opus agent per step, sequential?** ⭐ **go**. *Alt:* hold.
2. **Manifest: ONE chunk `bon-regim`, pp. 128–130, ¶¶ 1–10, `paragraphs: "1-10"` (rulings 3, 135); id `bon-regim`,
   not `bon-reg` (keeps `bon-reg…` free for the Regula works XVI / XVII / XX)?** ⭐ **yes**.
3. **English title "On the Governance of the Soul", slug `regimine-animae`, book id 28, NO `countLabel` (card reads
   "One text"), unit "text"?** ⭐ **yes**. *Alt:* "On the Rule of the Soul" (collides with the *Regula* works) or a
   `countLabel` "10 paragraphs".
4. **No attribution label (genuine, Prolegomena § 7 a), and no addressee in the title (the editors leave it
   undecided, § 7 b; n. 1 rendered in full carries Blanche, Isabella and A B's religious man)?** ⭐ **yes**.
5. **Corrigenda: apply § 6 et 7 in p. 128 n. 1 (Latin and English), with a `tr-corrigenda-p128` note quoting the
   printed *§ 7 et 8* and the p. 758 row (the `bon-fest-c1` p. 72 form)?** ⭐ **apply**.
6. **Feminine forms (*abusa es*, *imitatrix perfecta*): English neutral ("thou hast abused", "a perfect imitator"),
   one `## Notes` line citing § 7 b and n. 10; no `tr-` note?** ⭐ **yes**. *Alt:* "imitatrix" kept, with a `tr-`
   note.
7. **The triad: "most highly / most piously / most holily", "the Most High / the Most Pious / the Most Holy", *optimus
   Deus* "the best God"?** ⭐ **yes**. *Alt:* "think of God as most high …" (paraphrase).
8. **¶ 2 *summe viscerosam in crucis … perpessione* → "supremely visceral"** (keeps Oudin's "barbarous" word and the
   image, like *invisceratio*)? ⭐ **visceral**. *Alt:* "tender-hearted".
9. ***honestas* → "decency"** (*modestia honestatis* "the modesty of decency", *moralis honestas* "moral decency",
   so I Cor. 14:40 keeps the Douay "decently")? ⭐ **decency**. *Alt:* "seemliness" (Vols I–III).
10. **Tit. 2:12, adapted (*abnegans impietatem … sobrie et iuste et pie vivas*) inside ¶ 8's *pietas* triad → "denying
    impiety and worldly desires, thou mayest live soberly, and justly, and piously in this world"** (ruling 57 and the
    *septem donis* *pietas* ruling; the verse is re-cast and ¶¶ 8–10 lean on *pietas*, so the exemption test fails)?
    ⭐ **piously**. *Alt:* Douay "ungodliness … godly".
11. **¶ 5 *semper carens lumine, semper ardens igne* → "ever lacking lumen, ever burning in fire"** (ruling 86 / 142's
    test: body prose, no verse quoted; `bon-praep`'s `tr-lumen` precedent)? ⭐ **lumen**. *Alt:* "light" (no *lux*
    in the work to contrast).
12. **p. 128 n. 3's brace schema: render as *si cuncta* followed by the three members on hard-broken lines, Latin and
    English?** ⭐ **yes**.
13. **New register rows as tabled** (*illibatum* "unsullied", *animus* "mind", *viscerosa*, *honestas*, the triads,
    modesty / justice / piety sub-kinds, "Here it ends.")? ⭐ **ratify** (provisional until the work-close gate).
14. **Deploy reminder (no answer needed now):** ruling 11's next boundary is after Opusc. X. This work's close carries
    no deploy. Push and deploy stay Wilson's own OKs.
