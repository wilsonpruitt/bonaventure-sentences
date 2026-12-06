# Vol VIII — Opusc. XII *Epistola de tribus quaestionibus ad magistrum innominatum* WORK-CLOSE GATE (pp. 331–336; rulings 388–398) — DOCKET 399–413 AWAITS WILSON

**STATUS: RUN 2026-12-05 (Sonnet, read-only).** Nothing was applied: no chunk text, no Notes, no registry row, no ledger or tool, no plate, no `VOL8_WORKS` flag, no push, no deploy, no `git stash`. The three-step ledger was re-run and is **byte-identical** (`git status` clean after it). The only files this gate writes are this record and the START HERE block in `next-session-resume.md`. **Scope:** the one chunk `vol8/bon-trib.md` (commit `f8923cd`; resume `7030249`): ¶¶ 1–13, 61 apparatus entries (6 / 13 / 13 / 11 / 12 / 6) + one translator's note (`tr-corrigenda-p331`), zero `[?]`.

**How to answer.** "Approve all" takes every ⭐ (items 412 and 413, push and deploy, carry no ⭐: each is Wilson's own OK, separately). Otherwise give the item number and the option letter. Vol VIII rulings run 1–398 (`vol8-pilot-setup.md`), so this docket is numbered **399–413**. The J-list runs to J-42 (ruling 376); the new resolver case is **J-43**.

**Result in one paragraph.** The mechanical suite is green and the structure is exact (61 = 61 = 61, in order, both languages; every plate-read anchor, run-over and per-page count agrees). The apparatus reads clean against the plate, every cross-reference lands on its target, and the Prolegomena correction was re-read and quoted correctly. **The printed-slips pass found what the builder's note said did not exist: three letter-level slips the chunk silently normalised** (p. 332 ¶ 2 *qna* for *qua*; p. 335 ¶ 12 italic *ct* for *et*; and a damaged *cuiuscun?que* on p. 333 ¶ 6), **plus two printed marginalia slips** (p. 334 *nnnm.* for *manuum*, *Notandnm.*). The marginalia re-read found the Notes list wrong in three places (p. 333 L is four lines, p. 335 L five, total 25 not "about 22"). **Three Notes defects** (a false "none is silently normalised", a doubled clause, the unfinished marginalia sentence) and **one real English error** (¶ 6 "imposing the Friars", an omitted *on*) complete the list. `VOL8_WORKS` has **no `tribus-quaestionibus` row at all**, and `build-progress` warns about it. No text-layer digit was adopted anywhere; every digit below was read on the plate.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **68 chunks, 3,492 entries, all checks passed**; `bon-trib` 61 entries, La 61 = En 61; p. 331 **6** · 332 **13** · 333 **13** · 334 **11** · 335 **12** · 336 **6** = `KNOWN_TOTALS_VOL8` 331–336 (3,431 + 61 = 3,492) |
| `check-vol5-census.py` | vol8 **68 on disk, 68 in ledger; 214 runovers (187 gutter, 27 page; 60 chunks positive / 8 negative); "Rosters agree"** (207 + this work's 7). The prefix `bon-trib` is in the census comment (l. 42) |
| `validate-chunk.py vol8/bon-trib.md` | **1 checked, 0 failed** |
| `check-live-flags.py vol8` | 68 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN (68 files)** |
| `node site/scripts/build-content.mjs` | **33 books, 2,528 questions, 2,528 translated** |
| `cd site && npx tsc --noEmit` | **clean** (exit 0) |
| `build-progress.mjs` | prints **"WORK SLUG NOT IN THE VOL V/VI MAP: tribus-quaestionibus"**; Tome VIII 331 / 676 pp.; see item 408 |

**Gate script (frontmatter, markers, pages, ¶).** Frontmatter: `id bon-trib`, `volume 8`, `work tribus-quaestionibus`, `division 1`, `type opusculum`, `paragraphs "1-13"`, `printed_pages` 331–336, `pdf_pages` 463–468 (= printed + 132), `has_scholion: false`, `has_apparatus: true`. **61 numbered defs, 61 Latin markers, 61 English markers: the three sequences are identical in order** (no orphan, no duplicate; every def carries `**La.**` and `**En.**`). `[^tr-corrigenda-p331]` is defined once (En. only) and stands once in the English, in p. 331 n. 1's **En.**, on the printed claim *cuius aetas ascendit … saeculi XIII*. ¶ numerals **1–13 in both languages**, in order. Page comments `331 … 336` identical in both languages; the five breaks fall at the same words: *Virginis et | beati Francisci* · *imponens | Fratribus* · *cum dicat | in prima Canonica sua* · *ad Ordinem, in | summa reverentia* · *discimus per | Sanctos*, and each matches the plate (the first word on the next leaf was read on p. 332, 333, 334, 335, 336). Headings: the three-line display stack, with the anchor on the third line (read on p. 331 at 1×: **`AD MAGISTRUM INNOMINATUM¹`**), and the Explicit "Here ends the Letter on Three Questions." The unnumbered *Sed nunquid Regula …* paragraph inside ¶ 6 stands in both languages.

**Anchors against the plate, every one.** All 61 body anchors were read at 1× on the plate's column crops, and each stands on the word the chunk puts it on (p. 331: title, *veritatis, Regula, iniuncto, Regula, Matthaei*; p. 332: *intellectum … Regula*; p. 333: *habere … retorqueri*; p. 334: *Canonica … Apostolum*; p. 335: *morte … christiana*; p. 336: *intrantes … recuses*). **Per-page note counts read on the plate** at 6 / 13 / 13 / 11 / 12 / 6. **The seven runovers** (the footer blocks read on all six leaves): p. 331 n. 1, p. 332 n. 9, p. 333 n. 7, p. 334 n. 6, p. 335 n. 8, p. 336 n. 6 run over the **gutter** (left block into right); **p. 332 n. 13** (Nicholas III) breaks off at the foot of the right block and its tail opens p. 333's left footer (*supponunt scientiam … post Regula omittunt alia.*), then p. 333's n. 1. **`vol8-runover-ledger.tsv` line 90 matches exactly:** `bon-trib  p.331 n.1:gutter,p.332 n.9:gutter,p.332 n.13:page,p.333 n.7:gutter,p.334 n.6:gutter,p.335 n.8:gutter,p.336 n.6:gutter`.

**Registry rows.** `WORKS["tribus-quaestionibus"]` (`build-content.mjs` l. 2262): book 33, tome 8, `classis: VOL8_CLASSIS_II`, `divisionLabel: "Opusculum"`, initial `I`, `divisions[1]` = the Latin title, no `countLabel` ✓ (ruling 390). The meta row (l. 331): "Letter on Three Questions to an Unnamed Master", genre "Letter", unit text / texts ✓. `KNOWN_TOTALS_VOL8` 331–336 ✓ (l. 7559 ff., the block comments match the plate: L block / R block splits). `index/works.tsv` line 34 ✓. **`VOL8_WORKS` is NOT flipped, because it carries no `tribus-quaestionibus` row at all** (the table ends at `apologia-pauperum`, l. 224); item 408.

## PASS 2 — the builder's two admitted gaps

### (a) The PRINTED-SLIPS pass (Latin body and every La note, 1×, word by word)

Method: every column of the six leaves (12 body crops + 12 footer crops, 967–1,181 px wide, no full leaf) was read at 1× against the chunk's Latin and La notes; every doubtful letter was re-read at 3–10×. Every digit in a locator was read on the plate; the 1-versus-4 glyph (a 1 with a heavy flag reads as a 4 at 1–2× in this scan) was settled at 10× against two controls in the same volume (p. 335 n. 10 *c. 14. n. 17.*, a true 14 with a crossbar; p. 335 n. 2 *Cap. 1, 11*, a true 11 with flags). **Result: the Latin body and the 61 La notes agree with the plate word for word except at the places below; no digit differs.**

| # | place | plate | chunk | verdict |
|---|---|---|---|---|
| S1 | p. 332 ¶ 2, 8th line | **`de qna tu intelligis`** (10×: a turned *u*, no cup) | `de qua tu intelligis` | **a printed slip the chunk silently normalised**; the sort is a turned *u*, the same class as regim's *conspcctu* / *Dolc* / *tc* (ruling 204) |
| S2 | p. 335 ¶ 12, line 4 of the right column | italic **`naturam temporis ct materiae`** (10×: *ct*, no eye; *temporis* and *materiae* in the same line show theirs) | `naturam temporis et materiae` | **a printed slip silently normalised** (the exact regim *tc* class) |
| S3 | p. 333 ¶ 6 (the cardinal) | **`cuiuscun?que`**: after *cu* two stems and a dotless *i*-like stroke, then *que*; 10×, no single clean letter | `cuiuscunque` | **damaged letters, intended *cuiuscumque* or *cuiuscunque*; not decisively transcribable**; the chunk's form is the sensible one, but nothing is said |
| S4 | p. 334, left margin | **`Secundo, de labore ma- / nnnm.`** (5×: *manuum* with both *u* turned) | `Secundo, de labore manuum.` | printed marginale slip; list normalised |
| S5 | p. 334, left margin | **`Notandnm.`** (*u* turned) | `Notandum.` | printed marginale slip; list normalised |

**Everything else matches, including the places a normalising eye passes over:** the guillemets and the italic runs; *numismatum*; *Exiit qui seminat* n. 13 with *ad...* (ellipsis printed); *c. 11. n. 6* in p. 333 n. 4 (the second glyph is a flagged **1**, not a 4: no crossbar, no triangular head, 10× against the control; and the Apologia has twelve chapters, so *c. 14* could not stand); *tit. 1.* and *leg. Adeo quidem (7.)* in n. 10; *Cap. 1, 11* (n. 2, p. 335); the five Quaracchi back-references (*pag. 292, nota 1* · *312, nota 3* · *314, nota 9* · *320, nota 5* · *321, nota 6*) and the two forward ones (*pag. 331, nota 6* · *pag. 331, notam 1*); *c. 14. n. 17. seqq.*, *XII. c. 3. n. 3.*, *V. c. 23. n. 44.*, *VI. c. 10. n. 17-19*, *c. 14. n. 25.*, *IX. c. 17. n. 32.* (every Augustine locus checks against the work it names); *XVIII annis* (p. 336); the sigla throughout (A B C D E F G H I K L M N O P, *Vat.*, *ed. 1*, *ed. 2*).

**Quaracchi-side errors in the printing (kept as printed, recorded in Notes?).** None in the Latin text. The one Quaracchi misprint in the volume that touches this work is the Prolegomena's *pag. 332, nota 1* (for p. 331), which `tr-corrigenda-p331` records (Pass 4). The builder's Notes say "Any other printed slip is transcribed as printed and not corrected; none is silently normalised." **That sentence is false: S1–S5 were silently normalised** (item 399, 401).

### (b) MARGINALIA, pp. 331–335 re-read at 1× (both margins) against the chunk's list

| leaf | plate | chunk | finding |
|---|---|---|---|
| 331 L | `…asio hoc / …ribendi.` · `…ubitatio / prima.` · `…ecunda.` | `[Occ]asio hoc [sc]ribendi.` · `[D]ubitatio prima.` · `Secunda.` | agree; the first letter of *Secunda* is partly clipped (`[S]ecunda.`) |
| 331 R | `Tertia.` · `Notandum.` · `Incipit re- / sponsio.` | same | agree |
| 332 L | `In quo con- / sentiant et / dissentiant.` · `Primo, de / receptione / pecuniae / et pauper- / tate.` | same | agree |
| 332 R | `Obiecti… / vita…` (clipped) · `Confirm… / auctor… / Papae` · `De lib… et / utensil….` | `Obiectio …` · `Confirm[atu]r auctor[itate] Papae` · `De lib[ris] et utensil[ibus].` | agree; the second line of the first gloss (*vita…*) is legible and is not in the list |
| 333 L | **four** clipped lines (`…e rerum / …editur, / p…rietas / …atur.`) · `…tio sol- / …tur.` | "`[…] rerum […], [p]roprietas […]` (clipped, **three** lines)" · `[Obiec]tio sol[vi]tur.` | **the first gloss is four lines, not three** |
| 333 R | `Specialiter / de domibus / agitur.` · `Alia difficul- / tas solvitur.` | same | agree |
| 334 L | `Secundo, de / labore ma- / **nnnm.**` · **`Notandnm.`** | `Secundo, de labore manuum.` · `Notandum.` | **S4, S5** (printed slips, normalised) |
| 334 R | `Notan m.` (the *d* is missing) · `Tert… / magis… / studio` · `Notao a` (clipped) | `Notand[um].` · `Terti[o, de] magist[erio et] studio` · `Notand[um].` | agree in sense; the first has a missing letter |
| 335 L | **five** clipped lines beside ¶ 11 (`…rorum / …a re- / …ur, of- / …n com- / …atur.`) · `…stodio / …ophiae.` | "four clipped lines" · `[De] studio [phil]osophiae.` | **five lines, not four** |
| 335 R | `Notandum.` · `Utilitas phi- / losophiae.` | same | agree |
| 336 L (builder re-read) | `Hortatio ad / illum magi- / strum non se / retrahendi.` | same | agree (5×: *Hortatio* has a heavy *o*, not a slip) |

**Count:** 6 + 5 + 4 + 5 + 4 + 1 = **25 glosses**, against the Notes' "about 22". The Notes' item (6) ("carried from the scouting sheet … re-read only for p. 336") is now discharged by this table, which corrects the list in four places (items 400, 401).

## PASS 3 — register: rulings 388–398 and the binding Opusc. XI rows (counted Latin → English)

Method: a gate script paired each Latin ¶ and each note La / En half; every count mismatch was read. "Sites" = Latin forms in the body and the La halves; "notes" the apparatus.

| row | Latin sites | English | finding |
|---|---|---|---|
| ***dominium*** (ruling 365; 394) | ¶ 3 *in eius dominium*; ¶ 8 *locorum et domorum dominio* (quoting *Quo elongati*): **2** | "ownership" **2** | conform; neither stands beside *proprietas*, so "dominion" is not reached |
| ***proprietas*** | ¶ 2 plural *proprietates librorum atque domorum*; ¶ 6 *proprietas assignabitur*; ¶ 7 ×2: **4** | "ownership" **4** (¶ 2 "the ownership of books and of houses") | conform; with the two *dominium* sites the English "ownership" reads **6 / 6** |
| ***dominus*** | owner and lord: **17** (¶ 1 *dominos assignare*, ¶¶ 3–4 *domini / dominus*, ¶¶ 5–8 *dominus Papa* ×5, the Lord ×5, vocatives) | "owner(s)" / "the lord Pope" / "the Lord" **17** | conform (ruling 365's *domini* class) |
| ***usus / appropriare, appropriatio*** | **4 / 6** | use / appropriate (¶ 6 *usus … appropriatio*, ¶ 7, ¶ 8) | conform; the Rule's *approprient* → "appropriate" at each of its three stations (¶ 1, ¶ 6, p. 333 n. 2) |
| ***interposita persona*** | ¶ 1 ×2, ¶ 4: **3** | "interposed person" **3** | conform |
| ***Fratres*** | **48** (body) | "the Friars" **49** | conform; the one extra is ¶ 7 *et essent quasi perpetui ad vitam* (subject understood) → "the Friars would be as it were perpetual" |
| ***magister*** (ruling 395) | **9** (¶¶ 1, 10, 11, 12 ×3, salutation) | "master(s)" **8** | **conform, the one difference being the disclosed departure:** II Tim. 1:11 *magistrum gentium* → Douay's "teacher of the Gentiles" (¶ 10); `## Notes` carries it. ¶ 10's *nolimus vocari magistri* → "we are not to be called *masters*" stays on the word |
| ***magisterium*** | ¶ 1 *in magisterio*; ¶ 11 *in magisterio pompam*, *magisterio penitus indignum*: **3** | "mastership" **3** | conform |
| ***Magister Ordinis*** (n. 6) | **1** | "the Master of the Order" **1**; the editors' gloss "The title *Magister* is given to the General of the Preachers" | conform (ruling 395) |
| ***cedit solo*** (ruling 396) | ¶ 8 *cedit solo*, *cedat solo*; n. 10 *solo cedit*; n. 12 *cedit / cedunt solo* | "yields to the soil" **2 + 4** | conform; one `## Notes` line on the Digest maxim (Register paragraph) |
| ***otium*** | ¶ 9 *otium declinandum*, *otiosos*; n. 1 *otiositatem*; n. 5 *otio*: **4** | "idleness / idle" **4** | conform (ruling 42) |
| ***curiositas / studiosus*** | ¶ 12 *curiositates, curiosi, curiosus, curiosos* **5**; *studiosi, studiosum* **2** | curiosities / curious **5**; studious **2** | conform; the ¶ 12 pun (*qui magis sunt* studiosi) stays audible, and ¶ 11's *commendo studiosum* uses the same word |
| ***conscientia*** and the refrain | ¶¶ 1, 3, 5 ×2 … **8**; *quod haec est conscientia Fratrum* **×2** (¶¶ 7, 8) | conscience **8**; "this is the conscience of the Friars" **×2** | conform; the refrain is word for word |
| ***scrupulum*** | **1** | "scruple" **1** | conform |
| ***doctor / philosophantes*** | **4 / 7** | doctors **4** / those who philosophize; philosoph- **7** | conform; *doctor* kept apart from *magister* |
| ***Regula*** | **16** | "the Rule" **17** | conform (the extra is the ¶ 2 apposition "of the *Rule* [c. 9]" inside a note) |
| the apparatus label | n. 1 "the Friars Minor", n. 6 "Minister of England", "Minister General" | as ruled | conform |

**Douay and the Latin base (ruling 378's class).** Scripture is on the Douay base, adjusted to Quaracchi's Latin where it differs: II Tim. 2:7 "for the Lord will give thee …"; Matt. 23:8; I Pet. 2:11 "as strangers and pilgrims"; Ecclus. 29:31 "A wicked life it is to lodge from house to house" (*hospitandi*); Matt. 5:19, 5:3; Lev. 11:3 "clean animals"; Rom. 10:2, 14:5; I Cor. 3:18 (Latin shorter than the Douay); II Tim. 1:11 disclosed. **One undisclosed departure:** p. 336 n. 6 *parietem dealbatum* → "whitewashed wall", where the Douay of Acts 23:3 reads "whited wall". It is an allusion in a long note, not a quoted verse; item 402. **Does the *magister* / *magisterium* pun need a standing note (gate item 3 of the Notes)?** No: the English "master" carries it in every sentence where the Latin does, and the single departure is disclosed in the chunk.

## PASS 4 — the apparatus

**p. 331 n. 1 and `tr-corrigenda-p331` (ruling 392).** n. 1 is rendered in full, both languages, as printed (read at 1× in both columns; every clause agrees). The `tr-` note **re-read on the Prolegomena plate** (`raw/doctorisseraphic08bona.pdf`, PDF p. 74 = **p. LXVIII**, running head `PROLEGOMENA C. II.`): the line reads *… cfr. pag. 332, nota 1, in qua tamen corrigenda sunt verba lineae 8, quod cod. L sit « omnium aliorum antiquior », quia revera est saeculi XV. Praeterea notatu dignum est id quod pag. 336, nota 6. ex illo codice exscriptum est.*, verbatim as the note quotes it; the codices list reads **8. *Parisiis, bibliotheca Mazzarinea, cod. 1129. membr. in 4. saec. XV.* — … *Ex hoc cod. sumta est specialis additio pag. 336, nota 6 buius voluminis. Sign. L.***, which is the note's "Paris, Mazarine 1129, parchment, quarto, 15th century (the Prolegomena's list of codices, n. 8)". The note's reading of "pag. 332" as a misprint for p. 331 holds (p. 332 n. 1 is *Epist. II. Tim. 2, 7*; the words in question are at **lines 8–9 of p. 331 n. 1**, *omnium aliorum anti- / quiore*). The Latin is not emended; the English renders the printed claim; the note states all that. **Only the "§ 2" in "c. II § 2" was not re-checked** (the page header and the line were; it is the scouting sheet's locator). ✓.

**p. 336 n. 6, in full (ruling 393).** The Latin (cod. L's addition, the colophon, the editors' sentences, the explicit of A B E) was read against the plate and agrees to the word; the English follows it clause by clause (Pass 5). One `## Notes` line points to it; it is not in the body. ✓.

**Cross-references (read, then grepped in the target chunks):** *pag. 292, nota 1* → `bon-apol-c8` p292-1 (*Loc. cit. XIV. n. 16: Nonne ego … duodecim elegi*) ✓; *pag. 312, nota 3* → `bon-apol-c11` p312-3 (*Quo elongati*) ✓; *pag. 314, nota 9* → `bon-apol-c11` p314-9 ✓; *pag. 320, nota 5* → `bon-apol-c12-a` p320-5 (*Vers. 11. seq.: Audivimus … inquiete*) ✓; *pag. 321, nota 6* → `bon-apol-c12-a` p321-6 (where *Exiit qui seminat* is introduced) ✓; *Apologia pauperum c. 11 n. 6* → `bon-apol-c11` ¶ 6 (the *Nec vendi debent mobilia …* text) ✓; *Opusc. V c. 1 n. 8* → `bon-praep` c. 1 ¶ 8 ✓; the two self-references (p. 334 n. 10 *nota 6* → `#fn-p331-6` ✓, p. 336 n. 6 *notam 1*) ✓.

**The open citation-QA flag, p. 335 n. 12 `ibid.`.** The note reads *Libr. II. c. 27. n. 41. seqq.; ibid. c. 40. n. 60. seq. asportatio vasorum Aegyptiorum …*, and the body names *Augustinum de Doctrina christiana*. **The `ibid.` binds to Augustine, *De doctrina christiana*, book II** (II. 40. 60 is the spoils-of-Egypt passage; II. 27. 41 is the preceding locus): **the tool's refusal to bind it is correct and the flag is right as a flag, not a defect in the chunk.** The ledger keeps the *De doctrina* row for 2.27.41 (authorities, via `body-join+title`) and no row for the second locus. Nothing is mis-bound. The flag is one of the 540 unresolved anaphora; item 407 queues the shape as J-43.

**The ledger rows for the work (28).** 18 scripture rows, all `apparatus-explicit`, confidence A, all correct (including *Act. 23, 3* inside the bracket in n. 6); 8 crossrefs (the six `supra pag.` → their chunks, `supra pag. 331` → `bon-trib` with no `#fn-` anchor, the `ibid.` unresolvable); 2 `authority:Bonav.` rows `excluded` (p. 335 n. 10 *II. Sent. d. 7 …*, *d. 18 …*). **Measured absences** (nothing mis-bound): the bare-chapter notes (*Cap. 4. et deinde c. 6.*, *Cap. 10.*, *Cap. 23, 8*, *Cap. 2, 11*, *Cap. 29, 31*, *Cap. 1, 11*, *Cap. 5*: the book is in the body, not the note); *Ibid. 12, 3.* (n. 7); *Exod. 3, 22. et 12, 35.* (second locus); n. 12's second *De doctrina* locus; p. 333 n. 3 / n. 4 *Apologia pauperum c. 7 seqq.* / *c. 11. n. 6* and p. 335 n. 8 *Opusc. V … c. 1. n. 8* (work-plus-chapter forms the resolver has no row for; the last is J-18's inbound case); p. 336 n. 6 *notam 1* binds to the chunk with no `fn-` anchor (J-17's class, `notam` accusative). The three-step re-run is Pass 6.

## PASS 5 — English accuracy spot-read: the whole English against the Latin

Every paragraph and every note was read against its Latin: ¶¶ 1–13, nn. 1–61, the `tr-` note, the p. 336 n. 6 addition in full. The English is literal and complete; **no clause is omitted, no sentence paraphrased**, and the register holds (Pass 3). The *tu* is "thou / thee / thy" throughout, as in `bon-regim`. The sentences where the Latin invites paraphrase were checked word by word: ¶ 1 *lectitant, scriptitant … laniant, dissipant et aedificant* ("read, read again, write, write again … tear, scatter and build"; the frequentatives are kept, as in the scouting recommendation); *numismatum percussores* "coiners of money"; ¶ 3's *per tertiam manum … usque ad decimam manum* chain; ¶ 5's *Quis ita desipit, ut si dicam alicui …*; ¶ 8's *Mentior, nisi dominus Papa dicat* "I lie, unless …"; ¶ 9's *scirent et possent* and the *gratiam lacrymandi* analogy; ¶ 11's *ruminare tanquam munda animalia*; ¶ 12's *grana / paleae / triticum* and the *naturam temporis et materiae … exitus formarum … propaginem rerum* run; ¶ 13's *ut ostendat Deus*.

**Real errors (one):**

| # | place | English now | proposed |
|---|---|---|---|
| E1 | ¶ 6, across the p. 332 | 333 break: *Clamat Regula expresse imponens Fratribus auctoritatem et officium praedicandi* | "… expressly imposing the Friars the authority and office of preaching" → **"… expressly imposing on the Friars the authority and office of preaching"** (*imponens* + dative: the preposition was dropped at the page break) |

**Minor, recorded (not errors):** (i) ¶ 2 *communitatem status, de qua tu intelligis* → "of which thou speakest": the sense is "which thou hast in mind"; the apparatus n. 2 renders the variant *intelligis* / *iniungis* "thou meanest / thou enjoinest", so the English reads two ways. Defensible; ⭐ leave. (ii) p. 336 n. 6 "whitewashed wall" (Pass 3): "whited wall" on the Douay base (E2, item 402). (iii) ¶ 8 "pari ratione" "by like reason" is stiff but exact.

## PASS 6 — ledger: the three-step ledger (ruling 282), **BYTE-IDENTICAL**

Before / after hashes (md5) of `index/citations.tsv`, `index/authorities.tsv`, `manual-review/citation-qa-report.md`, the three `site/src/data/index-*.json`, `authorities-by-chunk.json`, and the whole `site/src/data/authorities/` + `scripture/` trees, taken around `python3.11 tools/build-citations.py` → `python3 tools/build-authorities.py` → `python3.11 tools/build-index-json.py`: **identical; `git status` clean.**

| | result |
|---|---|
| ledger | **53,588 records** (Apologia gate 53,560: +28, all this work's) |
| QA flags | **220** (unchanged); the work adds one row to the 540 unresolved-anaphora list: `bon-trib apparatus:p335-12 ibid.` (539 → 540; vol 8: 56 → 57) |
| printed slips (r. 57 C2) | 34 annotated, 0 stale (unchanged) |
| authorities | **89 authors, 445 works, 21,328 citations** (+5 this work: Justinian *Digesta* 41.1, Augustine *In Ioannis Evangelium* 28.9, Gregory *Moralia* 15.57.68, Bede *In epistolas catholicas*, Augustine *De doctrina christiana* 2.27.41) |
| crossref index | **2,001 chunks cited, 11,983 backlinks** (Apologia gate 11,980: +3); goto 2,528 chunks |

## PASS 7 — plates

`raw/vision/vol8/` holds **33 files, 45 MB**. **pp. 331–336 = 6 files, 12.7 MiB** are this work's build plates (gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). **Keep p. 337** (Opusc. XIII's head, for its mini-pilot) and everything the earlier gates kept (pp. 1, 2, 28, 68, 88, 99, 107, 128, 131, 152, 159, 229–233, 330, 579–583, 678, 679, 758, `plate-lignum-vitae.png`). This gate's crops, zooms and the Prolegomena leaf are in the session scratchpad only. **Not kept: p. 331**, although the Apologia gate kept the first and last leaf of its work; the sheet and this chunk's Notes carry everything read there, and Wilson's brief for this gate was to propose deleting 331–336. The command is Wilson's to OK (item 409).

---

## THE DOCKET: items 399–413 (each answerable in one word; ⭐ = recommendation)

### A. Printed text, Notes, English (399–402)

**399. The three silent normalisations in the Latin body: S1 p. 332 ¶ 2 *qna*, S2 p. 335 ¶ 12 *ct*, S3 p. 333 ¶ 6 *cuiuscun?que*.** *Options:* (a) **transcribe S1 and S2 as printed (`qna`, `ct`; the `*naturam temporis ct materiae*` italic kept) with a "(so printed)" sentence in the chunk's Notes stating the intended reading, and record S3 in the same sentence as damaged letters kept as the standard form** (*cuiuscunque*; the plate shows no single clean letter); the English is unchanged; the ruling-98 / 204 form; (b) record only, leave the Latin as built. ⭐ **(a).** The Apologia and Vitis gates both transcribed such slips as printed; a silent normalisation is the one thing the corpus convention forbids.

**400. The marginalia list in the chunk's Notes (S4, S5 and the counts).** Correct it to the plate: p. 331 L `[S]ecunda.` (first letter partly clipped); p. 332 R `Obiectio … / vita …` (second line legible); p. 333 L the first gloss is **four** lines; **p. 334 L `nnnm.` and `Notandnm.` transcribed as printed** (printed slips, so-printed note); p. 334 R `Notan[d]m.` / `Notao a` clipped; p. 335 L **five** clipped lines; "about 22" → **25**. *Options:* (a) **correct the Notes list as above**; (b) leave. ⭐ **(a)** (ruling 125's bracket form; marginalia are not in the body, so no text or apparatus changes).

**401. Three mechanical defects in the chunk's `## Notes`.** (1) "Any other printed slip is transcribed as printed and not corrected; **none is silently normalised**" (§ CORRIGENDA) is false (items 399, 400) and must become "S1–S5 are listed, so printed". (2) The Register paragraph says "(the Latin word is *magister*; the Latin word is *magister*, which the letter's title and body render 'master')": a doubled clause; keep one. (3) "For the Opusc. XII work-close gate" item (6) (marginalia carried from the scouting sheet) is now discharged; mark it so. *Options:* (a) **fix the three Notes sentences**; (b) leave. ⭐ **(a)** (Notes only, no text, apparatus or rendered change; the ruling-207 form).

**402. English edits: E1 and E2.** E1 ¶ 6 "imposing the Friars the authority" → **"imposing on the Friars the authority"**. E2 p. 336 n. 6 En. "whitewashed wall" → **"whited wall"** (Douay, Acts 23:3), the Latin *parietem dealbatum* unchanged. *Options:* (a) **both**; (b) E1 only; (c) neither. ⭐ **(a)** (two English-only edits, no Latin touched; the minor ¶ 2 "thou speakest" is left as built).

### B. Register and records (403–407)

**403. Ruling 397's provisional rows, ratified:** *magister* "master" / *magisterium* "the mastership" (II Tim. 1:11 "teacher of the Gentiles" disclosed); *Magister Ordinis* "the Master of the Order" with the editors' gloss rendered; *Minister Angliae* / *Minister generalis*; *cathedra* "the chair"; *doctor* "doctor" kept apart from *magister*; *philosophantes* "those who philosophize"; *curiositas / curiosus* against *studiosus*; the *conscientia Fratrum* refrain word for word; *nuntius* "messenger"; *numismatum percussores* "coiners of money"; *lectitant, scriptitant* "read and read again, write and write again"; *laniant, dissipant et aedificant* "tear, scatter and build"; *cedit solo* "yields to the soil" with its one Notes line; *ruminare tanquam munda animalia*; *zelus secundum scientiam*; *Vale in Domino / in Christo*; *Explicit* "Here ends the Letter on Three Questions." Every row conforms at every site (Pass 3). *Options:* (a) **ratify all as the Opusc. XII rows, binding Opusc. XIII–XV** (the ruling-89 / 116 / 145 / 171 / 200 form); (b) ratify with changes. ⭐ **(a).** **No standing note is needed for the *magister* / *magisterium* pun** (Pass 3).

**404. The Opusc. XI rows held, and the Douay class.** *dominium* "ownership" 2 / 2, *proprietas* "ownership" 4 / 4 (6 / 6 together), *dominus* "owner / lord" 17 / 17, *usus / appropriare* 4 / 6, *interposita persona* "interposed person" 3 / 3, *the Friars* 48 / 49 (the one extra is ¶ 7's understood subject), *otium* "idleness" 4 / 4. Douay adjusted to Quaracchi's Latin as a class (ruling 378); II Tim. 1:11 disclosed; "whited wall" after item 402. ⭐ **Record as checked; no edit** (nothing here needs a ruling beyond 399–403).

**405. p. 331 n. 1, `tr-corrigenda-p331`, p. 336 n. 6, and the eleven cross-references.** All verified (Pass 4): n. 1 as printed in both languages; the `tr-` note quotes the Prolegomena (p. LXVIII) and its elenchus entry n. 8 verbatim and reads the "pag. 332" misprint correctly (only "§ 2" not re-read); p. 336 n. 6 in full, both languages, apparatus only; all `supra pag. N, nota M` locators land on their targets. *Options:* (a) **ratify as built** (ruling 392 / 393); (b) promote n. 6 to the body (not recommended: ruling 393 settled it). ⭐ **(a).**

**406. The citation-QA `ibid.` at p. 335 n. 12.** It binds to Augustine, *De doctrina christiana* II (the spoils of Egypt, II. 40. 60); the tool leaves it unresolved and mis-binds nothing. *Options:* (a) **record; no chunk change**; (b) add a line to the chunk's Notes. ⭐ **(a).**

**407. J-43 queued (resolver; nothing built, nothing owed at the close).** One case with its test set: (1) an `ibid.` / `ibid. c. N` that follows a locus *Libr. N. c. M.* in the same note, where the body names the work (p. 335 n. 12), binds to the same work and book; and the *De doctrina christiana* row for the second locus (II. 40. 60); controls: the three unresolved `ibid.` rows that must stay unresolved. (2) The unrecorded loci this work shows: p. 335 n. 7 `Ibid. 12, 3` (Rom. 12:3); p. 335 n. 12 `[cfr. Exod. … et 12, 35.]`; p. 333 n. 3 / n. 4 *Apologia pauperum c. 7 seqq. / c. 11. n. 6*; p. 335 n. 8 *Opusc. V. … c. 1. n. 8* (J-18's inbound case). (3) The J-17 class: p. 336 n. 6 *notam 1* → `bon-trib` with no `#fn-p331-1`. Before / after byte comparison. ⭐ **Queue in the J-list tool job** (it needs its own approval); no chunk change.

### C. Registry, plates, close (408–411)

**408. `VOL8_WORKS`: add the `tribus-quaestionibus` row, `complete: true`; Classis II stays incomplete.** `site/scripts/build-progress.mjs` has **no row for the work** (it ends at `apologia-pauperum`, l. 224), so `build-progress` prints "WORK SLUG NOT IN THE VOL V/VI MAP: tribus-quaestionibus" and the work's pages count in the numerator only. The row (the ruling-215 / 381 form): `{ slug: "tribus-quaestionibus", title: "Letter on Three Questions to an Unnamed Master", first: 331, last: 336, complete: true, classis: CLASSIS_II }`, then a full site build checked in `site/out/`: the warning gone, `/tome/8` lists the work with the card **"One text · Quaracchi pp. 331–336"** (no `countLabel`), `/progress` Tome VIII as the build reports it, and the chunk page `/tribus-quaestionibus/…` serving the Explicit. **How the code treats a Classis:** `classis` is a heading string only, with no per-Classis complete flag; the volume turns `complete` only when every `VOL8_WORKS` row is `complete` **and** the rows reach p. 678, so **Classis II stays incomplete** (Opusc. XIII–XV and the Appendix follow) with no code change. *Options:* (a) **one code commit + site build**; (b) leave until Opusc. XIII begins. ⭐ **(a).**

**409. Plates: delete `raw/vision/vol8/p-331.png` … `p-336.png`; keep p-337.** Six files, 12.7 MiB, gitignored and regenerable (Pass 7). The command is Wilson's to OK:
```
ls raw/vision/vol8/p-33[1-6].png | wc -l        # expect 6
rm raw/vision/vol8/p-331.png raw/vision/vol8/p-332.png raw/vision/vol8/p-333.png raw/vision/vol8/p-334.png raw/vision/vol8/p-335.png raw/vision/vol8/p-336.png
ls raw/vision/vol8/p-337.png                    # expect 1: kept for Opusc. XIII
```
*Options:* (a) **delete the six, once items 399 and 400 are applied** (they reread p. 332, 333, 334, 335 once more; regenerate with `extract-pages.py` if a later session wants a plate); (b) keep p. 331 (the work's first leaf, the p. 233 / 330 precedent) and delete 332–336; (c) keep all. ⭐ **(a)** (33 → 27 files).

**410. Close Opusc. XII on the record.** ⭐ **Close Opusc. XII once 399–409 are ruled and applied.** The apply is small: **Latin** items 399 (two letters, `qna` / `ct`); **Notes** items 399, 400, 401 (one chunk, Notes only plus the two Latin letters); **English** item 402 (two edits); **code** item 408 (one row + site build); **plates** item 409; **ledger** a re-run after the Latin edits (byte comparison; the three-step ledger and `check-vol5-apparatus.py`, because the La text of two words changes and no apparatus count does). Everything else records or ratifies as built. J-43 is queued in the J-list job. **The next work is Opusc. XIII *Determinationes quaestionum circa Regulam Fratrum Minorum* (p. 337 onward; Classis II); it needs its own mini-pilot and its own "which model, and go?" before anything is built** (the Hard-stop-6 ask); ruling 388 approved nothing past Opusc. XII. *Options:* (a) **close once applied**; (b) hold. ⭐ **(a).**

**411. Burn note.** **Not measured per step** (no token counts were recorded for the build commit `f8923cd`, and none for this gate). From the record: the scouting `ff524ce` and the build `f8923cd` (one Sonnet agent, one chunk, 61 entries, ≈ 24 K Latin + English words) ran on 2026-12-05 against ruling 388's approved **≈ 0.68M tokens (range 0.53–0.87M) for the whole work (build + gate + apply)**. **This gate (read-only, Sonnet, 24 plate crops at 1× plus a dozen 3–10× zooms, the Prolegomena leaf, the ledger re-run) ≈ 0.4–0.6M tokens by estimate**, which is the larger share of the budget because the printed-slips and marginalia passes are plate work by design; the applying step (items 399–410, edits only) should be small, ≈ 0.1M. The total therefore sits at or just above the **top** of ruling 388's range and the gate is the reason: say so when sizing Opusc. XIII's gate. ⭐ **Record as estimated, not measured.**

### D. Push and deploy (412–413: Wilson's own OK each, no ⭐)

**412. ⛔ READY TO PUSH — Wilson's own OK, no ⭐; the push and the production deploy are SEPARATE hard stops (one deploy per OK).** **What the push would ship:** branch `master`; `origin/master` is `60191f3` (the Opusc. XI close, 2026-12-03, pushed and deployed); **`git rev-list --count origin/master..master` = 4 unpushed commits** before this gate's own commit (**5 after it**): `ff524ce` (Opusc. XII scouting) · `34d7af5` (rulings 362–385 by pointer, 388–398) · `f8923cd` (`bon-trib` + registry) · `7030249` (resume note), then this gate's commit. Merging is not deploying. `git push origin master` is a **protected action**: the exact command is below, and nothing happens on "no".
```
git push origin master
```
*Options:* **push / not yet.** No ⭐.

**413. ⛔ READY TO DEPLOY — Wilson's own OK, no ⭐; separate from 412; one deploy per OK; this site is NOT git-connected (push ≠ deploy).** The sequence (the Apologia gate item 387 form):
```
python3.11 tools/build-citations.py
python3 tools/build-authorities.py
python3.11 tools/build-index-json.py
cd site
node scripts/build-content.mjs
npx vercel build --prod
npx vercel deploy --prod --prebuilt --archive=tgz      # add --scope wilson-pruitts-projects on "Not authorized" (CLAUDE.md)
```
**What would ship:** Opusc. XII on top of what the last production deploy carried (the Apologia's, `dpl_CnN4gbdYdtoHM7AmNcKo3FyP4Gpn`, 2026-12-03; check `npx vercel ls` before, never re-run to "see if it worked"): `/tome/8` with the work's card, the chunk page, `/progress`, the export, the index data (28 new ledger rows, 5 authority rows, 3 new backlinks). **If items 399–402 and 408 are applied first, the build carries the two Latin letters, the corrected Notes, the two English edits and the `complete: true` row.** Verify by served content (`/tribus-quaestionibus/…`, `/tome/8` "One text", `/progress`), not by re-running the deploy. **Ruling 398: the deploy may wait for Opusc. XIII** (the close can ride with the next work's), so "not yet" costs nothing. *Options:* **deploy / not yet.** No ⭐.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. The defects found (S1–S5, the Notes sentences, E1, E2, the missing `VOL8_WORKS` row) are listed, not fixed. Nothing in the chunk, any tool, any site file, the ledger, the registry or the scouting sheet was changed. The ledger trio was re-run and its output is byte-identical.

## SUITE AT THE GATE (2026-12-05)

| check | result |
|---|---|
| marker pairing, ¶ sequence, page comments | 61 = 61 = 61 in order; ¶ 1–13 both languages; 6 page comments identical |
| `check-vol5-apparatus.py --volume vol8` | 68 chunks, 3,492 entries, all pass |
| `check-vol5-census.py` | vol8 68 / 68, 214 runovers (187 / 27), rosters agree |
| `validate-chunk.py vol8/bon-trib.md` | 1 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN (68) |
| `build-content.mjs` | 33 books, 2,528 / 2,528 |
| `tsc --noEmit` | clean |
| `build-citations.py` → `build-authorities.py` → `build-index-json.py` | byte-identical (53,588 records, 28 ours; QA 220; slips 34; authorities 89 / 445 / 21,328; crossref 2,001 / 11,983) |
| `build-progress.mjs` | warns: no `VOL8_WORKS` row (item 408) |

Nothing pushed; nothing deployed; no plate deleted; no chunk edited; no `git stash`. Unpushed: 4 commits before this record.

---

## APPLIED STATUS (2026-12-05, after Wilson's "approve all" = items 399–411 exactly as their star recommendations)

| item | status |
|---|---|
| 399 so-printed slips | APPLIED: Latin `qna` (¶ 2) and italic `ct` (¶ 12) transcribed as printed; CORRIGENDA Notes sentence lists S1–S5 with intended readings; S3 recorded as damaged letters, *cuiuscunque* kept; English unchanged. S1 re-read on `p-332.png` (turned *u*) before deletion |
| 400 marginalia | APPLIED: Notes list corrected to the plate (clipped `[S]ecunda.`, `vita …`, four / five clipped lines, `nnnm.` / `Notandnm.` so printed, `Notan[d]m.` / `Notao a`); "about 22" becomes 25 |
| 401 Notes fixes | APPLIED: false "none silently normalised" replaced; doubled *magister* clause reduced; Notes item (6) marked discharged |
| 402 English | APPLIED: "imposing on the Friars" (¶ 6, p. 333 line); "whited wall" (p. 336 n. 6) |
| 403 register rows | RECORDED (ratified, binding Opusc. XIII–XV) |
| 404 Opusc. XI rows / Douay | RECORDED (checked, no edit) |
| 405 n. 1 / `tr-` note / n. 6 / cross-refs | RECORDED (ratified as built) |
| 406 `ibid.` p. 335 n. 12 | RECORDED (no chunk change) |
| 407 J-43 | RECORDED: queued beside J-42 in `manual-review/vol8-apologia-pauperum-gate.md` (item 376); nothing built |
| 408 `VOL8_WORKS` | APPLIED: `tribus-quaestionibus` row, `complete: true`; Classis II stays incomplete; the build-progress warning is gone |
| 409 plates | APPLIED: `p-331.png` … `p-336.png` deleted (6 files); `p-337.png` kept; `raw/vision/vol8/` 33 → 27 files |
| 410 close | APPLIED: Opusc. XII CLOSED; next = Opusc. XIII (p. 337+), mini-pilot + its own "which model, and go?" |
| 411 burn note | RECORDED as ESTIMATED, not measured: build ≈ 0.18M, gate ≈ 0.17M, apply ≈ 0.1M |
| **412 push** | **NOT APPROVED; not pushed** |
| **413 deploy** | **NOT APPROVED; not deployed, vercel not run** |
