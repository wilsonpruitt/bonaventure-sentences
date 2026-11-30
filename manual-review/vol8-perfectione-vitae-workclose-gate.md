# Vol VIII — Opusc. VI *De perfectione vitae ad Sorores* WORK-CLOSE GATE (ruling 158) — DOCKET OPEN FOR WILSON

**STATUS: CLOSED 2026-11-30 — Wilson "approve all"; rulings 171–186 applied (§ RULINGS APPLIED at the end).** Gate record: The gate changed nothing: no chunk text, no tool, no site file, no scouting sheet. No mechanical defect was found in the chunks, so no fix is listed. It found one wrong word in the scouting sheet (item 178) and three resolver misbindings plus one false forward record in the ledger (items 180–182). The gate re-ran the mandatory ledger pair, and the output is byte-identical. Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the 4 chunks of pp. 107–127.** `bon-pvs-c1-2` (107–112: display stack, anchored `PROLOGUS¹`, Capp. I–II; `715aa5f`) · `bon-pvs-c3-4` (112–117, Capp. III–IV; `cadb7bc`) · `bon-pvs-c5-6` (117–124, Capp. V–VI; `670e8b9`) · `bon-pvs-c7-8` (124–127, Capp. VII–VIII; `774a50c`). That is **204 numbered apparatus entries (56 + 47 + 72 + 29) + 3 translator's notes** (`tr-suavitas` in c5-6 and in c7-8, `tr-vacare` in c5-6), zero `[?]`. Also in scope: the registry wiring (`WORKS["perfectione-vitae-sorores"]`, divisions 1–4, the `Capp. N–M` title line, `KNOWN_TOTALS_VOL8` 107–127) and the `VOL8_WORKS` row the work still owes (item 184).

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–170 (`vol8-pilot-setup.md`), so this docket is numbered **171–186**. The J-list runs to J-19, so new resolver cases are numbered from **J-20**.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **30 chunks, 1,191 entries, all checks passed**. This work: p. 107 7 · 108 10 · 109 11 · 110 10 · 111 10 · 112 10 · 113 11 · 114 10 · 115 10 · 116 11 · 117 11 · 118 11 · 119 8 · 120 12 · 121 12 · 122 10 · 123 11 · 124 8 · 125 8 · 126 11 · 127 2 = **204**, matching `KNOWN_TOTALS_VOL8` 107–127 and the scouting's plate count |
| `check-vol5-census.py` | vol8 **30 / 30 in ledger; 90 runovers (78 gutter, 12 page); 28 positive / 2 negative; "Rosters agree"**. This work's share is **15 (13 gutter / 2 page)**, the scouting's exactly: c1-2 p.107 n.5, p.108 n.5, p.109 n.6, p.111 n.4, p.112 n.7 (gutter) · c3-4 p.112 n.10 (page) · c5-6 p.117 n.6, p.118 n.8, p.119 n.5, p.120 n.7, p.121 n.8, p.123 n.6 (gutter) · c7-8 p.124 n.3 (gutter), p.126 n.11 (page), p.127 n.2 (gutter). These are `vol8-runover-ledger.tsv` lines 49–52, and they match each chunk's Notes row for row |
| `validate-chunk.py vol8/bon-pvs-*.md` (each) | **4 checked, 0 failed** |
| `check-live-flags.py vol8` | 30 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN** (30 files) |
| `cd site && npx tsc --noEmit` | **clean** |

### Marker pairing, ¶ sequences, display lines (gate script, every chunk)

- **Each numbered def has exactly one Latin marker and one English marker, and the order is the same in both languages and the same as the defs: c1-2 56 = 56, c3-4 47 = 47, c5-6 72 = 72, c7-8 29 = 29.** No duplicate, orphan or undefined marker. Every numbered def carries `**La.**` and `**En.**`. The three `tr-` notes stand in the English only (c5-6 `tr-suavitas`, `tr-vacare`; c7-8 `tr-suavitas`), each with one marker and one def. The script first reported 30 "orphan" defs. On reading, each was a marker followed by a colon (*dicit*[^n]: …), which the regex had excluded. That was the instrument artefact already seen at the Opusc. IV and V gates, not a defect.
- **¶ numerals, Latin = English:** Prologus **1–2** · Cap. I **1–6** · II **1–8** · III **1–10** · IV **1–5** · V **1–10** · VI **1–11** · VII **1–4** · VIII **1–8** (64 per language). Cap. III ¶ 2's unnumbered *Primum, dico …* is its own block, as the builder recorded. There is no `paragraphs:` field, correctly (ruling 112 / 144 form; J-18's third customer, ruling 170).
- **Paragraph blocks Latin = English** (25 · 16 · 21 · 12 = 74 / 74). **Headings Latin = English (12 / 12):** the display stack ×3 (`Opusculum VI.` / "On the Perfection of Life" / "to the Sisters"), `Prologus[^p107-1].` → "Prologue", and eight `Capitulum N. *title.*` → "Chapter N. *title.*" (I "On True Knowledge of Oneself", II "On True Humility", III "On Perfect Poverty", IV "On Silence and Taciturnity", V "On Zeal for Prayer", VI "On the Remembrance of Christ's Passion", VII "On the Perfect Charity of God" (ruling 164), VIII "On Final Perseverance"). There is no `tr-headings` note, correctly (ruling 163).
- **Page comments are identical in both languages and equal to `printed_pages:`** in every chunk (107–112 · 112–117 · 117–124 · 124–127).

### Per-page note runs (built files): every run contiguous, no id in two chunks

c1-2: 107 1–7 · 108 1–10 · 109 1–11 · 110 1–10 · 111 1–10 · **112 1–8** · c3-4: **112 9–10** · 113 1–11 · 114 1–10 · 115 1–10 · 116 1–11 · **117 1–3** · c5-6: **117 4–11** · 118 1–11 · 119 1–8 · 120 1–12 · 121 1–12 · 122 1–10 · 123 1–11 · **124 none** · c7-8: **124 1–8** · 125 1–8 · 126 1–11 · 127 1–2.

### The three seams, re-derived on the plate (text-layer word boxes plus crops of `raw/vision/vol8/p-NNN.png`)

| seam | outgoing / incoming (by body anchor) | finding |
|---|---|---|
| **p. 112** (Cap. II → III) | c1-2 nn. 1–8 (n. 8 *Ecclesiasticus*⁸, Cap. II ¶ 8, above the heading) / c3-4 nn. 9–10 (n. 9 *in Evangelio*⁹, n. 10 *Hugo de sancto Victore*¹⁰, both in Cap. III ¶ 1 below `Capitulum III.`) | ✓ **8 / 2 by anchor**. The running head `CAP. III.` stands over Cap. II ¶¶ 7–8; the split follows the in-column heading. **n. 10 completes at the head of p. 113's left block** (ledger `p.112 n.10:page`, c3-4's) |
| **p. 117** (Cap. IV → V) | c3-4 nn. 1–3 (*loquere*¹, *peccatum*², *sapiens*³, Cap. IV ¶ 5, above the heading) / c5-6 nn. 4–11 (n. 4 *tepidus*⁴ in Cap. V ¶ 1, below `Capitulum V.`) | ✓ **3 / 8 by anchor**. `KNOWN_TOTALS_VOL8[117]` = 11, entered whole. c5-6's n. 6 runs over the gutter |
| **p. 124** (Cap. VI → VII) | c5-6: Cap. VI ¶ 11's last four lines per column (*et ibi replicare coepit … in salsamento sanguinis Christi.*) carry **no superscript** / c7-8 nn. 1–8, all below `Capitulum VII.` | ✓ **0 / 8**. p. 124 sits in c5-6's `printed_pages` with no entry, and the checker's p. 124 line now reads 8 / 8 |
| p. 127 → 128 | Cap. VIII ¶ 8 ends *… per omnia saecula saeculorum. Amen.*; register; ornamental rule; p. 128 opens `OPUSCULUM VII.` | ✓ The work closes at p. 127. There is no `Explicit` in the text; the codices' explicits stand only in p. 127 n. 2 and are rendered as apparatus |

## PASS 2 — register census across all four chunks: **COUNTED, NOT SAMPLED** (items 171–175)

Method: the Opusc. III–V gate instrument (a session script, not committed). It compares the Latin body plus each def's **La.** against the English body plus each **En.**, with markers, page comments and line-end hyphens stripped. Each chunk is counted separately and the four are summed, so a row that drifts from one chunk to the next shows up. Every block-level surplus or deficit was then located in the 74 aligned paragraph blocks and read. Quoted Latin lemmas in the English apparatus were counted separately.

**Ruling 169's provisional rows (item 171): every one counted, in every chunk.**

| row | Latin | English | finding |
|---|---|---|---|
| ***mater*** (the abbess) → "mother" (r. 165) | body 21 (c1-2 11 · c3-4 4 · c5-6 4 · c7-8 2), of which 3 are not the abbess (*matris Clarae* ×2, *matrem confusionis*) | mother 22 | conform at every site. The +1 is *genitrix* (Mary, c3-4 ¶ 7, "That poor mother once of the poor Jesus"). c7-8's ×2 are inside the Anselm (*mater mea*). p. 107 n. 7 rendered in full |
| ***famula*** → "servant" / ***ancilla*** → "handmaid" (r. 166) | famula 22 body + 2 app. / ancilla 9 + 2 | servant at every *famula* (incl. *verbosa famula* "talkative servant") / handmaid 9 + 2 | conform in all four chunks; *ancilla* never "servant". English "servant" also renders *servus* (Phil. 2:7 *formam servi*, c5-6; *servus speciosus*, c7-8 ¶ 3) and *ministri* (c3-4); these are masculine Douay and literal sites that no row claims. Cap. II ¶ 7 *o famulae Dei, o ancillae Christi* holds the two apart |
| *professio / professores paupertatis* → "professors of poverty" | 5 body (c3-4) | professors of poverty 3 · professors of the same perfection 3 | conform |
| *cognitio sui ipsius* / *notitia* → "knowledge of oneself" / "knowledge" | 8 / 2 (c1-2) | knowledge of oneself / thyself / himself 13 (incl. title ×3) | conform. The English surplus is *scientia* (Prologus ¶ 2 "nor knowledge", Cap. II) |
| *vilescere / viluit* → "grow vile" | 9 | grow / grows / grew vile 9 | conform (c1-2 8, c7-8 1). The other "vile" sites are *vilis* |
| *silentium / taciturnitas* → silence / taciturnity | 16 + 4 app. / 5 + 1 | 17 + 4 / 5 + 1 | conform. The +1 "silence" is Ps. 38:3 Douay "kept silence" (*silui*) |
| *studium orationis* → "zeal for prayer" / *orationum studiis* → "pursuits of prayer" | 7 | zeal for (devout) prayer 6 + title ×3 · pursuits of prayer 3 | conform; "study" absent from all four chunks |
| *alienatio mentis* → "alienation of mind" / *abalienatio* → "abalienation" (r. 168) | 2 body + 1 app. / 2 app. | 2 + 1 / 2 | conform; *excessus* "transport" 1 (p. 120 n. 1), *rapta* "rapt" 3 kept apart |
| *morosa* → "morose" | 2 | 2 | conform |
| *consummatrix … nutrix … mediatrix* | 3 | consummatrix / nurse / mediatrix | conform (c7-8 Cap. VIII ¶ 1) |
| *Theutonia / Theutonice / Theutonicus* → Germany / German / a German (r. 167) | 3 body + 2 app. | 3 + 2 | conform (c3-4 only) |
| new banked words | *praeamicabilis* · *florigero exercitu* | "exceedingly friendly" · "flower-bearing army" | conform (c7-8) |
| chapter titles | 8 | as Pass 1 | conform |

**Governed rows and ratified corpus rules (item 172): all conform.**

| rule | Latin / English | finding |
|---|---|---|
| *caritas* / *dilectio* (r. 27) | 25 / 25 · 5 / "dilection" 5 | conform in every chunk |
| *pietas* → piety (rr. 10, 57) | 1 / 1 | conform (c5-6, Bernard *fontem pietatis*) |
| ***lumen*** (rr. 86, 142) | 1 body (Cap. V ¶ 8, Richard) + 1 app. (p. 109 n. 6) | "lumen" 1 + 1 | conform; no verse quoted |
| *sponsa / sponsus* (r. 63) | 12 / 14 | bride 12 / Bridegroom 14 | conform |
| *devotio*, *affectus*, *contemplatio*, *meditatio*, *compunctio*, *perseverantia* | 34 / 17 / 8 / 12 / 2 / 7 | equal block for block | the apparent deficits are *affectat* (c1-2 ¶ 8, "he affects to be preferred", a verb) and the surplus "meditate" ×2 renders *cogitare* in the Anselm and in c5-6 ¶ 3 |
| *humilitas* → humility | 29 nouns / 28 | one site: c1-2 Cap. II ¶ 2 *superbum sequitur humilitas* (Prov. 29:23) takes the Douay's "humiliation", correctly |
| *paupertas* → poverty | 51 / 53 | the surplus is *penuria* (Prologus ¶ 2 "the poverty of my heart") and II Cor. 8:9 *inopia* (Douay "through his poverty") |
| *iucunditas* (r. 59), *delectatio* (r. 40), *thalamus* (r. 116), *tepidus* (r. 145), *accidia*, *speculum*, *forma virtutum*, *perseverantia finalis* | 3 / 21 / 1 / 3 / 2 / 2 / 2 / 7 | pleasant 3 · delight 22 (+1 c1-2 *carnalia* "luxurious delights") · bedchamber · tepid · accidie · mirror · "the form of the virtues" · "final perseverance" | conform |
| *conversari* (rr. 116, 118) | 1 | Phil. 3:20 Douay "have their conversation in heaven" | conform |
| *vacare* (PE ruling, never "rest") | 1 | "give themselves to" + `tr-vacare` | conform |
| **suave pairs (rr. 34, 58, 140)** | *suav-* 8 Latin; pairs 4 | "suave / suavity" at 4 pairs: c5-6 Cap. V ¶ 5 *non perdas suavitatem, non frustreris dulcedine*, ¶ 10 *divinae dulcedinis suavitatem*, Cap. VI ¶ 11 *asperum dulce et suave*; c7-8 Cap. VIII ¶ 4 *suavis et deliciosus … in dulcedine sua* | conform, **except the one site set out in item 174.** Lone *suav-* → "sweetness": c1-2 Cap. I ¶ 6, c5-6 Cap. V ¶ 9 *internae suavitatis*, c7-8 Wis. 16:20 *omnis saporis suavitatem* (Douay, quoted as a verse) |

**The `tr-` notes (item 173).** `tr-suavitas` appears **once per chunk that has a pair** (c5-6 and c7-8), each with one marker and its own def. That is the corpus convention: the *Soliloquium* carries its own `tr-suavitas` in four chunks (`bon-sol-c1-n10-28`, `-c1-n29-46`, `-c2-n13-20`, `-c4-n20-27`), and `bon-fest-c1` and `bon-praep` carry one each. Each chunk is its own page, so a def cannot be shared across chunks. The two defs are not copies: each names its own chunk's sites, and c7-8's reads Ps. 67:11's *dulcedo* inside the pair as the Douay's "sweetness". `tr-vacare` (c5-6 ¶ 10) is the PE ruling's form. **No note is duplicated within a chunk, and no note is missing where its rule fires.**

**Italics (tracked, not verified):** italics are the editor's call (the Opusc. III item 99 rule). There is no pass.

## PASS 3 — plate re-reads: **EVERY "SO PRINTED" SITE CONFIRMED; THE SCOUTING'S *E D* IS A MISREAD**

These were read on `raw/vision/vol8/p-NNN.png` (300 dpi). Each site was located through the PDF text layer's word boxes (`pdftotext -bbox`, PDF page = printed + 132) and cropped in the session scratchpad. No full leaf was sent.

| site | plate | chunk |
|---|---|---|
| p. 107 n. 7 (the scouting's *E D*) | **saepe cum ipsis conveniunt F D, immo etiam ipsa Vat.** ✓ | the chunk reads ***F D*** ✓. The scouting sheet, **line 26** (not 28 as the resume has it), reads *often E D* (item 178) |
| p. 107 n. 6 *Discat* / *Dicat* / *Discas* | **« Discat quantum vult … »** then **Pro *Dicat* C cum textu originali *Discas;*** ✓ (three forms: the quotation *Discat*, the lemma *Dicat*, the variant *Discas*) | all three transcribed as printed; the English brackets "[so printed: the quotation just given reads *Discat*]" ✓ |
| Cap. V ¶ 9 (p. 119) *prae multitudine* | **9. Item, aliquando fit prae multitudine *exsul-*** ✓ (against ¶¶ 6–8's *prae magnitudine*) | as printed, "for the multitude of *exultation*" ✓ |
| p. 125 n. 3 vs body ¶ 4 | note: ***Non solum autem ex toto corde*** · body (Cap. VII ¶ 4): **Non autem solum ex toto corde** ✓ | both as printed; the disagreement is the editors', recorded in Notes ✓ |
| p. 125 n. 4 *(ita B C)* | the first siglum is damaged, with a broken lower bowl, and could be **B** or **D** | the chunk reads **B**. Quaracchi prints sigla in alphabetical order (*B C*, *C D*, *D F*), so "D C" would be out of order; **B** is the reading (item 177) |
| Cap. VIII ¶ 7 (p. 126) | **Si delectat *longa et salubris vita*, ibi** ✓ (no *te*) | as printed ✓ |

The two punctuation sites in c5-6 (p. 121 n. 11 *d. 16: a. 1.*, p. 122 n. 6 *Serm in Feria*) stand as the builder read them at 3×; they are not re-read here, as the resume carried no doubt about them.

The clipped marginalia (pp. 113 L, 115 L in c3-4; 118 R, 119 L, 120 R, 122 R in c5-6; 124 R, 127 L in c7-8; the scan edges in c1-2) are scan-edge losses that a re-read cannot recover. They stand as the builders bracketed them (item 179).

## PASS 4 — ledger: `build-citations.py` → `build-index-json.py` (the mandatory pair)

| | result |
|---|---|
| ledger | **51,186 records**, of which **226 are this work's**. The re-run output is **byte-identical** to the committed `index/citations.tsv` (`git status` clean) |
| QA flags | **218**, of which **none is this work's** (`citation-qa-report.md` has no `bon-pvs` line) |
| printed slips (r. 57 C2) | 24 annotated, 0 stale; anaphora unresolved 486 |
| site data | crossref **1,969 chunks cited / 11,801 backlinks**; authorities 89 authors / 444 works / 20,712 citations; goto 2,490 chunks |

**Crossrefs read (41 rows):** every *supra pag. N, nota M* to the *Soliloquium*, *De triplici via* and the Opusc. VI chunks binds with its `fn-` anchor ✓. Every *tom. V / VI / VII / I. pag. N, nota M* binds to the right chunk ✓ (tom. III p. 613 = `page-multi`, correctly). p. 116 n. 6 *infra pag. 119, nota 2* → `bon-pvs-c5-6#fn-p119-2` ✓. p. 121 n. 1 *Comment. in Ioan. 19, 17. n. 29* → `bon-ioan-c19-v16-27#n-29` ✓.

**The resolver misbindings, each checked against the La. text (items 180–182). None raises a QA flag, so each is silent:**

| row | La. text | resolver | correct target |
|---|---|---|---|
| p. 123 n. 6 | *Fr. Mone, Hymni latini medii aevi, p. I. pag. 172* | crossref `page`, **`tom8:p172`, `forward`** | Mone's own page 172. This is not a Quaracchi crossref, and the record will bind silently to Vol VIII p. 172 once that page is built |
| p. 126 n. 5 | *… Cfr. supra Opusculum II. Soliloq. c. 4. n. 11; **ibid.** n. 12. seqq. …* | scripture anaphor → **`Ioan 6:52`**, A, antecedent p. 126 n. 4's *Subinde allegatur Ioan. 6, 52* | *Soliloq.* c. 4 n. 12 (`bon-sol-c4-n9-19`). The resolver crossed a note boundary and skipped the work named in the same sentence, so the record points to the wrong BOOK |
| p. 127 n. 1 | *Ultimam propositionem, in qua allegatur I. Cor. 2, 9, exhibet **Anselm., loc. cit.** c. 26.* | explicit `1Cor 2:9` ✓ **plus** anaphor *loc. cit.* → **`1Cor 2:9`** | Anselm, *Proslogion* c. 26 (the work of p. 126's notes). The explicit row is right; the anaphor row is wrong |
| p. 127 n. 2 | ***Anselm., loc. cit.** Allegatur Matth. 25, 21. …* | anaphor *loc. cit.* → **`1Cor 2:9`** (across notes) | Anselm, *Proslogion* (as n. 1). `Matth 25:21` ✓ and *supra pag. 66, nota 9* → `bon-sol-c4-n20-27#fn-p66-9` ✓ |

**Measured absences (item 183):** the J-17 / J-18 test cases make **no record**: p. 114 n. 10 *Cfr. supra n. 1.*, p. 119 n. 2 *supra c. 4. n. 3. in fine*, p. 122 n. 8 *cfr. supra n. 3.*, p. 125 n. 3 *Cfr. supra nota 1.*, p. 126 n. 6 *cfr. supra nota 1*, p. 126 nn. 1, 5 *infra n. 5*. So do p. 126 n. 5's ***supra Opusculum II. Soliloq. c. 4. n. 11*** (a work + chapter + ¶ pointer to `bon-sol-c4-n9-19`, J-18's class) and its bare ***Cap. 16, 20. seq.*** (Wis. 16:20, named only in the body). No record is false; each is a missing link.

---

## THE DOCKET: items 171–186 (each answerable in one word; ⭐ = recommendation)

### A. Register (171–175)

**171. Ruling 169's provisional rows** (Pass 2, first table: *mater* "mother"; *famula* "servant" / *ancilla* "handmaid"; "professors of poverty"; "knowledge of oneself" / *notitia* "knowledge"; "grow vile"; silence / taciturnity; "zeal for prayer" / "pursuits of prayer"; "alienation of mind" / "abalienation"; "morose"; consummatrix / nurse / mediatrix; Germany / German; the eight chapter titles; the banked *praeamicabilis* "exceedingly friendly" and *florigero exercitu* "flower-bearing army"). Every row conforms at every site in all four chunks. ⭐ **Ratify all as the Opusc. VI rows, binding the later Classis I works** (the ruling-89 / 116 / 145 form). This includes *mater* → "mother" for any later work addressed to an abbess, and *famula* / *ancilla* kept apart.

**172. The governed rows and ratified corpus rules, and rulings 163–168 as applied** (Pass 2, second table). Every apparent deficit or surplus was read and is either a false hit or a Douay site (*affectat*, Prov. 29:23 "humiliation", *penuria* / *inopia* "poverty", Ps. 38:3 "kept silence", *cogitare* "meditate", *servus* / *ministri* "servant"). ⭐ **Record as checked; no edit.**

**173. The three `tr-` notes** (`tr-suavitas` in c5-6 and in c7-8, one per chunk with a pair, the *Soliloquium*'s four-chunk convention; `tr-vacare` in c5-6). Each states its ruling, and each names only its own chunk's sites. ⭐ **Ratify as built** (c5-6's `tr-suavitas` last sentence changes only if item 174 is amended).

**174. Ps. 33:9 + Ps. 30:20 in one sentence (c5-6, Cap. V ¶ 5, p. 119).** In plain terms, Bonaventure writes *degustato, **quam suavis** est Dominus, et quam magna multitudo **dulcedinis** eius*. The chunk renders it "tasted **how sweet** the Lord is, and how great the multitude of his **sweetness**", so the English uses one word where the Latin has two. That is the very thing ruling 58's same-sentence rule exists to stop, and the rule would read "how **suave** the Lord is". The scouting row kept the Douay "sweet" because the verse is quoted.
- *For keeping "sweet":* Ps. 33:9 is "the Lord is sweet" at every corpus site (about a dozen: Vol III d. 34 and d. 36, `bon-hex-c19`/`c20`, `bon-sap-c12`/`c15`, `bon-luc-c24`, `bon-orat`, `bon-trip-c2`, `bon-fest-c1` Fest. III ¶ 3). But **every one of them is a lone *suavis***, with no *dulc-* word in the sentence.
- *For "suave":* (i) **ruling 140 (`bon-praep` ¶ 12) already put "suave" inside an adapted verse** (Wis. 12:1, *quam bonus et suavis est spiritus eius in nobis* → "how good and suave his spirit is in us") because a *dulc-* word stood in the same sentence. That is the same situation as here. (ii) The CLAUDE.md exemption test protects a received wording only where **the verse is quoted as a verse**. Here both verses are re-cast into Bonaventure's sentence: *degustato* is a participle, not the imperative *Gustate*, and Ps. 30:20's *tuae* has become *eius*. (iii) c7-8's Wis. 16:20 *omnis saporis suavitatem*, which is lone and quoted as a verse, keeps the Douay "sweetness", which shows the line holds where it should.
- *Options:* (a) keep "sweet" and amend the row so that a quoted verse beats the pair rule. That would create a new carve-out from ruling 58, against ruling 140. (b) **"how suave the Lord is"**: one English word in c5-6's body, plus the last sentence of c5-6's `tr-suavitas` (which now discloses the exception) rewritten to list this as the fourth pair, plus the Notes line. ⭐ **(b)**: the case matches ruling 140, and the exemption test is not met.

**175. Lam. 3:28 and Ps. 118:131 rendered from Quaracchi's Latin over the Douay** (ruling 86-type test).
- **Lam. 3:28** (c3-4 Cap. IV ¶ 4, p. 116 n. 6): Quaracchi prints *quia **levavit se supra se***, not the Vulgate's *levavit super se*. The Douay's "because he hath taken it up upon himself" translates a different Latin. Bonaventure also argues from the clause: the prose before it says *qui iam levavit se supra statum hominum*, and he then glosses it phrase by phrase (*He shall sit … solitary … shall be silent … he hath lifted himself above himself, by tasting heavenly things*). So the standing rule, "Douay base adjusted to Quaracchi's actual Latin", applies, and the exemption test fails twice over.
- **Ps. 118:131** (c5-6 Cap. V ¶ 5, p. 119 n. 1): *Os meum aperui et **attraxi spiritum*** is the Vulgate's Latin, but the Douay's "and panted" drops the *spiritum* that the sentence works on. The Gloss is quoted on it (*attraxi spiritum, dicit Glossa: « Id est hausi »*), and the paragraph runs on *haurire* (*Oratio … hausorium est, quo Spiritus sancti gratia hauritur*). The body leans on the term, so the exemption fails.
- ⭐ **Ratify both as built** ("because he hath lifted himself above himself"; "I opened my mouth and drew in the spirit").

### B. Printed text (176–179)

**176. The "(so printed)" sites, all confirmed on the plate** (Pass 3): p. 107 n. 6 *Discat* / *Dicat* / *Discas* (three forms); Cap. V ¶ 9 *prae multitudine* against ¶¶ 6–8's *magnitudine*; p. 125 n. 3 *Non solum autem* against the body's *Non autem solum*; Cap. VIII ¶ 7 *Si delectat longa …* without *te*; and the two c5-6 punctuation sites (p. 121 n. 11, p. 122 n. 6). Each is transcribed as printed, with a "(so printed)" sentence in Notes or a bracket in the English. This is **ruling 70's form already, so nothing is owed.** ⭐ **Record as built.**

**177. p. 125 n. 4 *(ita B C)*:** the damaged first siglum is read **B**. Under magnification it could be B or D, and Quaracchi's alphabetical siglum order decides it, since "D C" would be out of order. ⭐ **Record B as built.**

**178. The scouting sheet's p. 107 n. 7 *E D*** (`manual-review/perfectione-vitae-pilot-scouting.md` **line 26**, *codd. B C use mater throughout, often **E D***) misreads the plate, which prints ***conveniunt F D***. The chunk is right. *Options:* (a) **correct the one letter in the sheet**, with a bracketed "[*F D* on the plate; corrected at the gate, ruling 178]" (ruling 149's form); (b) record it here only. ⭐ **(a)**.

**179. Clipped marginalia** (all four chunks; the least certain are p. 113 L's first and p. 115 L's second in c3-4, p. 118 R, 119 L, 120 R, 122 R in c5-6, and p. 124 R *Diligen[dus] est ex t[oto] corde.* and p. 127 L *[Gau]dium est [se]cundum [mo]dum amoris.* in c7-8). Supplied letters are bracketed and `[…]` marks what neither source preserves. ⭐ **Record as built** (ruling 125's form).

### C. Records, tools and code (180–184)

**180. p. 123 n. 6: Mone's *p. I. pag. 172* is read as Vol VIII p. 172** (`tom8:p172`, `forward`). Once p. 172 is built, this record will bind silently to an unrelated chunk. ⭐ **Queue as J-20 in the J-list tool job:** a *pag. N* that follows a named non-Quaracchi author and work (*Mone, Hymni latini … p. I. pag. N*) is that work's page and makes no `tom` crossref. Test case: p. 123 n. 6. Before/after byte comparison as usual. No chunk change.

**181. p. 126 n. 5: *ibid. n. 12. seqq.* is bound to `Ioan 6:52`**, the previous note's scripture, which is the wrong book and comes from across a note boundary. The true antecedent, *Opusculum II. Soliloq. c. 4. n. 11*, stands in the same sentence. ⭐ **Queue as J-21:** an *ibid.* whose own note names a work (here a Quaracchi opusculum crossref) binds to that work or to nothing, never across the note boundary to scripture. Test case: p. 126 n. 5. No chunk change.

**182. p. 127 nn. 1–2: *Anselm., loc. cit.* is bound to `1Cor 2:9`** (n. 1 within the note, n. 2 across notes). The antecedent is Anselm's *Proslogion* (cc. 24–26, p. 126's notes). ⭐ **Queue as J-22:** a *loc. cit.* directly governed by an author name (*Anselm., loc. cit.*) binds to that author's last-cited locus, or to nothing, and never to scripture. Test cases: p. 127 nn. 1, 2. No chunk change. (J-21 and J-22 may prove to be one barrier when the tool job runs; they are kept apart here because their triggers differ.)

**183. J-17 / J-18 test cases and ruling 170's resolver row.** The resolver makes no record for the ¶ / note pointers listed under Pass 4's measured absences (p. 114 n. 10, p. 119 n. 2, p. 122 n. 8, p. 125 n. 3, p. 126 n. 6, p. 126 nn. 1, 5), nor for p. 126 n. 5's *supra Opusculum II. Soliloq. c. 4. n. 11* (→ `bon-sol-c4-n9-19`, a J-18 case naming the *Soliloquium*) or its bare *Cap. 16, 20. seq.* (Wis. 16:20). ⭐ **Record all as J-17 / J-18 test cases in the queued J-list job**, with ruling 170's row (*de Perfectione vitae ad sorores, c. N. n. M*, kept clear of *de Perf. evang.*). Opusc. VI is J-18's third customer, with four ¶ runs per language and no `paragraphs:`. Nothing is owed at the close.

**184. `VOL8_WORKS` owes its Opusc. VI row.** `site/scripts/build-progress.mjs` currently ends at `praeparatione-missam` 99–106, line 214. ⭐ **One code commit at the close:** `{ slug: "perfectione-vitae-sorores", title: "De perfectione vitae ad Sorores", first: 107, last: 127, complete: true, classis: CLASSIS_I }` (the ruling-130 / 155 form), then a full site build checked in `site/out/`: `/tome/8` should list six works under *Opuscula mystica*, the sixth reading "a prologue and 8 capitula · Quaracchi pp. 107–127", and `/progress` should move to Tome VIII **125 / 676 pp.** (104 + 21).

### D. Plates and close (185–186)

**185. Plates.** `raw/vision/vol8/` holds 42 files. **pp. 108–127 = 20 files, 42 MB**, are this work's build plates (gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). There are no `/tmp/colcrop/vol8-*` files, and this gate's crops are in the session scratchpad. **Keep p. 107** (the work's first leaf, the p. 68 / 88 / 99 precedent), **p. 128** (Opusc. VII's first leaf, for its mini-pilot), pp. 68, 88 and 99, the reference set (pp. 1, 2, 28, 229–233, 579–583, 678, 679, 758) and `plate-lignum-vitae.png`. ⭐ **Delete pp. 108–127 after Wilson rules** (22 files kept). The command is Wilson's to OK; check the expansion first (zsh pads `{08..27}`):
```
ls raw/vision/vol8/p-1{08..27}.png | wc -l   # expect 20
rm raw/vision/vol8/p-1{08..27}.png
```

**186. The close.** ⭐ **Close Opusc. VI on the record once 171–185 are ruled and applied.** Text: item 174 (one English word in c5-6 plus its `tr-suavitas` sentence and Notes line), if (b). Sheet: item 178, one letter, if (a). Code: item 184 (the `VOL8_WORKS` row plus a site build). Plates: item 185. Everything else records or ratifies as built, and J-20–J-22, J-17 and J-18 are queued. **No deploy:** ruling 11's next proposed deploy boundary is after Opusc. X. Push and deploy stay Wilson's separate OKs. **Opusc. VII *De regimine animae* (pp. 128–130) needs its own mini-pilot and its own "which model, and go?"**, because ruling 158 approved nothing past Opusc. VI.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. No mechanical defect was found in the chunks. Nothing in any chunk, tool, site file or the scouting sheet was changed. The ledger pair was re-run and its output is byte-identical.

## SUITE AFTER THE GATE (2026-11-30)

| check | result |
|---|---|
| marker pairing, ¶ sequences, display lines, per-page runs | clean (Pass 1): 204 = 204 in order (56 · 47 · 72 · 29), ¶ runs equal in both languages (64), 12 / 12 headings, 74 / 74 blocks; seams 8 / 2, 3 / 8, 0 / 8 |
| `validate-chunk.py vol8/bon-pvs-*.md` | 4 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN (30 files) |
| `check-vol5-apparatus.py --volume vol8` | 30 chunks, 1,191 entries, all pass |
| `check-vol5-census.py` | vol8 30 / 30, 90 runovers (78 gutter / 12 page), rosters agree |
| `build-citations.py` → `build-index-json.py` | 51,186 records (byte-identical; 226 ours); QA 218 (0 ours); slips 24 |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`. Unpushed: 43 commits before this record.

## RULINGS APPLIED — CLOSED (2026-11-30)

Wilson approved docket 171–186 as recommended ("approve all"); recorded as Vol VIII rulings 171–186 (`c5d7619`). Applied:

- **Ruling 174 (b)** (`b660687`): `vol8/bon-pvs-c5-6.md` Cap. V ¶ 5 (p. 119), "*tasted how sweet the Lord is,*" → "*tasted how **suave** the Lord is,*" ("sweetness" kept for *dulcedinis*). The chunk's `tr-suavitas` now lists the site as the work's fourth same-sentence pair and no longer discloses it as an exception; the Notes *dulcedo / suavitas* line records the ruling. Checked and left alone: `bon-pvs-c7-8`'s `tr-suavitas` names only its own site (Cap. VIII ¶ 4) and its lone Wis. 16:20; `bon-trip-c2`'s Ps. 33:9 is a lone *suavis* and keeps "sweet"; the scouting sheet's register row (l. 237) is the pre-gate record and stands superseded by ruling 174 on this one site (not edited; ruling 178 is the sheet's only edit).
- **Ruling 178 (a)** (`a45aab4`): `manual-review/perfectione-vitae-pilot-scouting.md` l. 26, p. 107 n. 7 *E D* → ***F D*** with the bracket "[*F D* on the plate; corrected at the gate, ruling 178]". Nothing else in the sheet touched; the chunk was already right.
- **Rulings 180–183:** the J-list lives in the rulings record (`vol8-pilot-setup.md`): J-20 (p. 123 n. 6, Mone *pag. 172*), J-21 (p. 126 n. 5 *ibid.*), J-22 (p. 127 nn. 1–2 *Anselm., loc. cit.*) queued; the J-17 / J-18 test cases and ruling 170's resolver row recorded. No tool run (the J-list job is its own approval).
- **Ruling 184** (`090602a`): `VOL8_WORKS` row `perfectione-vitae-sorores` 107–127, `complete: true`, Classis I. Full site build passed (`next build` 3,322 static pages; pagefind 2,490 pages). `site/out/tome/8.html` lists six works under *Opuscula mystica*, the sixth "a prologue and 8 capitula · Quaracchi pp. 107–127"; `/progress` shows pp. 107–127 "21 / 21 pp. · Complete", Tome VIII 125 / 676 pp. `site/out/perfectione-vitae-sorores/c5-6.html` carries "how suave the Lord is". `site/vercel.json` unchanged by the build (nothing derived to commit).
- **Ruling 185:** `raw/vision/vol8/p-108…p-127.png` deleted (20 files, listed first and deleted by an explicit loop over 108..127); 22 kept (p. 107, p. 128, pp. 1, 2, 28, 68, 88, 99, 229–233, 579–583, 678, 679, 758, `plate-lignum-vitae.png`). No `/tmp/colcrop/vol8-p1*` crops existed.
- Rulings 171–173, 175–177, 179: record / ratify as built; no edit.

Suite after the edits: apparatus vol8 30 chunks / 1,191 entries, all pass · census vol8 30 / 30, 90 runovers (78 gutter / 12 page; 28 positive / 2 negative), rosters agree · style CLEAN (30 files) · `validate-chunk.py` 4 / 4 · live flags none · citations 51,186 (byte-identical: the text edit moves no record) / QA 218 / slips 24 / anaphora unresolved 486 · crossref 1,969 cited / 11,801 backlinks · authorities 89 / 444 / 20,712 · content build 2,490 / 2,490 translated, 27 books · `next build` passes (first run, no SIGSEGV).

**Opusc. VI is closed** (ruling 186). No deploy (ruling 11's next boundary is after Opusc. X). Push and deploy stay Wilson's separate OKs. Opusc. VII *De regimine animae* (pp. 128–130) needs its own mini-pilot and its own "which model, and go?".
