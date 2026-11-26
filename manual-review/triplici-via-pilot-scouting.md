# Opusc. I *De triplici via* — mini-pilot scouting (2026-11-25)

Vol VIII ruling 2 makes this the first-work pilot. Facts are labelled **PLATE** (read on the 300 dpi leaf),
**TEXT LAYER** (pdftotext of the IA PDF; a prediction), or **PRED**. Plates pulled: pp. 3–27.

## Identity

- Title as printed (PLATE p. 3): `OPUSCULUM I.` / **`DE TRIPLICI VIA`** / `ALIAS INCENDIUM AMORIS`, ornamental rule.
  No half-title of its own: the Classis I half-title stands on p. 1.
- Proposed slug **`triplici-via`**, id prefix **`bon-trip-`**, book id **22** (ruling 6). English title proposed:
  **"On the Threefold Way"** (alias *Incendium amoris*, "The Fire of Love", given as the subtitle because Quaracchi
  prints it).
- The work runs pp. 3–18 (it ends at Cap. III ¶ 14, *…quoniam in illis est fons vitae*, top of p. 18, PLATE). The
  additamenta run pp. 18–27, and p. 27 closes on an ornamental rule (PLATE). *Soliloquium* opens on p. 28.

## Structure (PLATE unless marked)

| Unit | Pages | ¶ | Notes |
|---|---|---|---|
| `PROLOGUS¹` | 3 | 1 | Anchored heading. n. 1 = the title, the spurious prologue, and the editors' headings |
| `Capitulum I.` *De meditatione, qua anima purgatur, illuminatur et perficitur.* | 3–7 | 2–19 | §§ 1–3 (the three ways) + **§ 4 *Corollarium*** (p. 7) |
| `Capitulum II.` *De oratione, qua deploratur miseria, imploratur misericordia, exhibetur latria.* | 8–11 | 1–12 (TEXT LAYER) | Opens at the head of p. 8. §§ 1–3 (*deploratio · imploratio · exhibitio latriae*) + more (count it) |
| `Capitulum III.` *De contemplatione, qua pervenitur ad veram sapientiam.* | 11–18 | 1–14 | TEXT LAYER headings inside: *Recapitulatio praedictorum*, *De septem gradibus, quibus pervenitur ad soporem pacis* (p. 12), *De duplici contemplatione rerum divinarum* (p. 16) |
| `ADDITAMENTUM I.` `PROLOGUS¹` *Evigilans vero animam meam…* | 18 | none | The spurious prologue. It ends *istius libri titulus Incendium amoris dicatur*, which is where the alias came from |
| `ADDITAMENTUM II.` | 18–19 | 1–2 | *Nota, quod in Missa cogitandum est…* (¶ 1); ¶ 2 *Vis ergo scire, quae et quibus debeas?* (the four debtors) |
| `ADDITAMENTUM III.` *De speculatione Dei per vestigia eius in universo* | 19–23 | 1–15 | *Notandum, quod sex sunt potentiae animae…* |
| `ADDITAMENTUM IV.` | 23–27 | 16–~33 (TEXT LAYER for the end) | *Septem sunt gradus proficiendi in amorem Dei…*; **numbering continues from III** |

- ⛔ **¶ numbers restart at each capitulum** (PLATE pp. 3, 7, 8). The Prologus and Cap. I share one run (1–19).
  The citation form is **`cap. N. n. M`**, and the Prolegomena use it (*cap. 3. n. 12*). This corrects the
  volume sheet's "continuous through the opusculum" (now marked there).
- ⭐ **p. 3 n. 1 at full size:** the spurious prologue *Evigilans vero animam meam* *certissime spurius est*. It is
  absent from the first editions and from the codices except three quite recent ones, and is given in
  Additamentum I. Then: ***Inscriptiones capitulorum et paragraphorum in plerisque codd. desunt, in aliis inter se
  non conveniunt; unde a nobis aliae aptiores textui additae sunt.*** **Every capitulum and § title in this
  work is the editors'.** Render them, but a translator's note says so once, and no English sentence may write
  "Bonaventure divides…" from them.
- ⭐ **The editors' own marginalia** (*Notandum.*, *Triplex obiectum meditationis.*, …) are dense, roughly one per
  ¶. They are trimmed to the `## Notes` Marginalia list per the standing convention.

## The additamenta: what the editors say (decides ruling 4)

| | Verdict (PLATE, the note on the heading) | Content |
|---|---|---|
| **I** | p. 18 *Notae ad additamenta* n. 1: *De hoc spurio prologo…* → p. 3 n. 1, ***certissime spurius*** | The *Evigilans* prologue that gave the work its alias |
| **II** | n. 2: ***Hoc additamentum certo spurium habetur*** in the Vatican and other editions (cf. p. 11 n. 7). p. 19 n. 3: ¶ 2 is taken from **Bernard, *Serm. 22 de diversis*** | An interpolation into Cap. II |
| **III** | p. 19 n. 13: ***ex variis locis operum S. Bonaventurae sumtum est, modo contractum, modo adauctum***. p. 23 n. 3: ¶ 14 is extracted from the ***Collationes de septem donis*, de pietate, nn. 17–19** | **A compilation from Bonaventure's own works by another hand.** It is not spurious in II's sense |
| **IV** | p. 23 n. 6 and p. 19 n. 13: ***non est nisi continuatio praecedentis***, appended in other codices after Cap. III ¶ 14. The editors kept its progressive numbering (*numeros progressivos pro additamentis III. et IV. retinuimus*). The Prolegomena (PDF 18) say III–IV are what the separately printed *opusculum de Pietate* was put together from | The continuation of III |

- **Two different verdicts, and the label must keep them apart.** I–II are *spuria*. III–IV are a *compilatio*
  of genuine Bonaventure made by someone else, and they contain verbatim *septem donis* text the corpus already
  publishes.
- ⚠ **The Vol VII machinery is work-level** (`attribution` / `appendix` on the `WORKS` entry,
  `build-content.mjs` ~L1316). Labelling a chunk inside a genuine work needs a **chunk-level** field. That is a
  small build change, made with the first additamentum chunk, not now.

## Apparatus

- ⛔ **TWO REGISTERS ON ONE LEAF.** p. 18 carries the work's register (nn. 1–2, Cap. III) **and** a second register
  headed **`Notae ad additamenta.`**, restarting at n. 1 (nn. 1–4). So the leaf has **two n. 1s and two n. 2s**.
  From p. 19 the additamenta notes are the only register (p. 19 nn. 1–13). **Never key a p. 18 note by number
  alone.** Ledger form: `p.18 n.2` for the work, `p.18 add n.2` for the additamenta.
- Density (PLATE): p. 3 = 6 notes (n. 6 a half-column dissertation on the *legendo, meditando, orando* reading,
  running on), p. 7 = 8, p. 8 = 11, p. 19 = 13, p. 23 = 8, p. 27 = 7. Planning figure ≈ 8/page → **≈ 130 for
  the work, ≈ 75 for the additamenta**. This is a band, not a gate.
- **Corrigenda (PLATE p. 758, full size): ONE row in pp. 3–27.** It is **p. 24 n. 2** (Additamentum IV): *Locum
  Bernardi postea invenimus Serm. 22. de Diversis, n. 5. et Serm. 20. in Cant. n. 3: Amicus dulcis, consiliarius
  prudens, adiutor fortis; cfr. Scala Claustralium (inter opera Bernardi), c. 13. n. 15. [CORRECTED 2026-11-26 at `bon-trip-add4`, read at 5×; first transcribed here as "c. 13.-15."] Vide supra pag. 41 in nota
  lineam 4.* Applied at build, recorded in `## Notes` (Vol VII rulings 8–9). **pp. 3–18, the work proper, have
  none.**

## Register (ruling 10)

Counts are TEXT LAYER and approximate (body pp. 3–18 / additamenta 18–27):

- ⛔ **CORRECTED 2026-11-26.** The text-layer count of *vacatio* / *vacare* as 0 / 0 was WRONG: Cap. II ¶ 9 has *vacando… ei* (found at `bon-trip-c2`; the regex missed the OCR's form). The question was also never open: the corpus rule (Wilson, 2026-09-15, CLAUDE.md § PERFECTIONE EVANGELICA) is that ***vacatio* / *vacare* is CONTEXTUAL and footnoted, never "rest"** (it superseded the fixed "leisure / keep leisure" gloss the same day; ⚠ re-corrected 2026-11-26 — this line first cited the superseded gloss). `c2` first rendered it "being free for him" and was changed to "keeping leisure for him"; both are contextual choices the rule allows, and the latter stands beside *sabbatizando*.
- The work's own technical vocabulary is **new and unruled**. Proposed, to be confirmed at the c1 build:
  - *via purgativa / illuminativa / perfectiva* → "the purgative / illuminative / perfective way"
  - *stimulus conscientiae* → "the goad of conscience" (18 hits, and the work's alternate title in codices is
    *Stimulus conscientiae*, so it must be one fixed phrase)
  - *radius intelligentiae* → "the ray of intelligence" (*intelligentia* → "intelligence", per the *septem donis*
    ruling)
  - *igniculus sapientiae* → "the little flame of wisdom"
  - *latria* → "latria" (technical; the *dulia / latria* pair forbids "worship")
  - *synderesis* → "synderesis"
  - *sopor pacis* → "the slumber of peace"
- *excessus* (8 / 3): "transport" in the contemplative sense (Itinerarium register, Vol VII ruling 67 scope).
  Check each site.
- *pietas* is essentially absent from the work (1) and saturates III–IV (55). The *septem donis* ruling ("piety"
  everywhere) binds, and III–IV quote that very work.

## Proposed manifest (for Wilson's OK)

| Chunk | Pages | Content |
|---|---|---|
| `bon-trip-c1` | 3–7 | Title block + `PROLOGUS` (¶ 1) + Cap. I (¶¶ 2–19). **Prologus folded in**: half a page, one ¶, and it shares Cap. I's number run. The Itinerarium's separate prologue chunk was 1.5 pp in its own run |
| `bon-trip-c2` | 8–11 | Cap. II, ends on the shared p. 11 |
| `bon-trip-c3` | 11–18 | Cap. III, ends top of p. 18 |
| `bon-trip-add1` | 18 | Additamentum I (spurious prologue) |
| `bon-trip-add2` | 18–19 | Additamentum II |
| `bon-trip-add3` | 19–23 | Additamentum III, ¶¶ 1–15 |
| `bon-trip-add4` | 23–27 | Additamentum IV, ¶¶ 16–end |

Seven chunks. The work is 16 pp, so the build is about the size of the Itinerarium's (24 pp, 10 chunks).

## Traps

- p. 18's two registers (above).
- Cap. II opens at the **head** of p. 8 with p. 7 ending Cap. I flush: a clean crossing. Cap. III shares p. 11
  with Cap. II (TEXT LAYER), so the p. 498 rule applies there.
- Leaf 2130 × 3317 at 300 dpi; **gutters not yet profiled.** Profile per region, every leaf.
- The editors' headings (above). The running head is `OPUSCULUM I. DE TRIPLICI VIA.` on both versos and rectos.

## Pilot chunk built: `bon-trip-c1` (2026-11-26, `edd186f`)

- pp. 3–7, ¶¶ 1–19, 46 apparatus entries (3 = 6 · 4 = 10 · 5 = 12 · 6 = 10 · 7 = 8), zero `[?]`. Nothing passes to `c2`.
- p. 3 n. 6 runs over onto the next page: its last 14 lines head p. 4's left footer block. There are five gutter
  runovers.
- The raw OCR had eleven digits or numerals wrong (Hugh *Didasc.* c. 11, *Luc.* 12, 35, *Matth.* 12, 33, I *Sent.*
  d. 22, III *Sent.* d. 35, ¶ 5, ¶ 6, ¶ 15, …). Every one was taken from the plate. No Quaracchi misprint was found.
- Every register proposal held. *intellectus spiritualis* → "spiritual understanding" (the `q3` precedent).
  Strains noted in the chunk: *affectio* and *affectus* both → "affection"; *exasperare* → "exasperate". Cant.
  5:16 keeps the *-bilis* series ("wholly desirable") against the Douay.
- Footnote ids use the corpus form `[^p3-1]`, not `[^p003-1]`.
- Site: `WORKS["triplici-via"]` (book 22, tome 8), `TOMES[8]`, and vol8 in `VOL_DIRS` (content and progress).
  **The Classis I / II / Appendix headings are not built yet.**
- ⚠ **Open for Wilson, volume-wide:** the display heading `OPUSCULUM I.` was Englished as **"Little Work I."**
  Every one of the 31 works carries such a heading, so the choice binds the whole volume. Alternative: keep
  **"Opusculum I."** in the English as well, since it is a fixed citation label, like *Collatio* / *Quaestio*
  headings that already stay in Latin elsewhere.
- Cost: the subagent used **≈ 341K tokens**, matching Vol VII's ≈ 340K per chunk.
