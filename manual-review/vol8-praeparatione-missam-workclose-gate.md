# Vol VIII — Opusc. V *Tractatus de praeparatione ad Missam* WORK-CLOSE GATE (ruling 133) — DOCKET OPEN FOR WILSON

**STATUS: PASSES 1–4 RUN 2026-11-29; DOCKET ITEMS 145–157 AWAIT WILSON.** The gate changed nothing: no chunk text, no tool, no site file, no scouting sheet. No mechanical defect was found, so no fix is listed. The gate re-ran the mandatory ledger pair, and the output is byte-identical. Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the one chunk of pp. 99–106.** `bon-praep` (`ebf7677`, resume `f6ee0f1`) contains the display stack, the anchored `PROLOGUS¹`, Capitulum I (an unnumbered opener, §§ 1–4, ¶¶ 1–19, `Oratio.` before ¶ 11) and Capitulum II (¶¶ 1–5, `Oratio.` before ¶ 4) to *Amen* + `Explicit.`. That is **76 numbered apparatus entries + 4 translator's notes** (`tr-headings`, `tr-suavitas`, `tr-lumen`, `tr-invisceratio`), zero `[?]`. Also in scope: the registry wiring and the builder's one unruled site line in `site/src/components/tome-view.tsx` (item 154).

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–144 (`vol8-pilot-setup.md`), so this docket is numbered **145–157**.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **26 chunks, 987 entries, all checks passed**; p. 99 4 · 100 10 · 101 11 · 102 11 · 103 12 · 104 10 · 105 10 · 106 8 = **76**, matching `KNOWN_TOTALS_VOL8` 99–106 and the scouting's plate count |
| `check-vol5-census.py` | vol8 **26 / 26 in ledger; 75 runovers (65 gutter, 10 page); 24 positive / 2 negative; "Rosters agree"**. This work's share is **4 gutter** (p. 99 n. 1, p. 102 n. 7, p. 104 n. 6, p. 106 n. 4) = `vol8-runover-ledger.tsv` line 48 = the chunk's Notes, row for row |
| `validate-chunk.py vol8/bon-praep.md` | **1 checked, 0 failed** |
| `check-live-flags.py vol8` | 26 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN** (26 files). The resume's "11 issues / 6 chunks / 2,487 scanned, zero ours" is the corpus-wide figure, not vol8 |
| `cd site && npx tsc --noEmit` | **clean** |

### Marker pairing, ¶ sequences, display lines (gate script)

- **Each of the 76 numbered defs has exactly one Latin marker and one English marker, and the order is the same in both languages (76 = 76).** There are no duplicates, no orphans and no undefined markers, and every numbered def carries `**La.**` and `**En.**`. The four `tr-` notes stand in the English only, each with its def. The script first reported nine "orphan" defs (p101-5, p102-1/5/7, p103-1/2/10, p104-1/2). On reading, each is a marker followed by a colon (*scriptum est*[^n]: …), which the regex had excluded. That was an instrument artefact, as at the Opusc. IV gate, not a defect.
- **¶ numerals, Latin = English:** Cap. I **1–19**, Cap. II **1–5** (24 per language), and the Prologus and Cap. I opener are unnumbered. There is no `paragraphs:` field, correctly (rulings 112 / 144).
- **Page comments are identical in both languages and equal to `printed_pages:`** (99–106). **Paragraph blocks Latin = English (53 / 53). Headings Latin = English (14 / 14):** the display stack ×3, `Prologus` → "Prologue", `Capitulum I.` → "Chapter I." (with `tr-headings`), §§ 1–4, `Oratio.` → "Prayer." ×2, `Capitulum II.`, `Explicit.` → "Here it ends." (the `bon-fest-c1` form).
- **Per-page note runs are all contiguous from 1.** No page is shared with another chunk. p. 106 → 107 is a work boundary, and p. 107 opens Opusc. VI.

## PASS 2 — register census: **COUNTED, NOT SAMPLED** (items 145–147)

Method: the Opusc. III / IV gate instrument (a session script, not committed), run in two ways. First, over the whole Latin body plus each def's **La.** against the English body plus each **En.**, with markers, page comments and line-end hyphens stripped. Second, **block by block** over the 53 aligned paragraph blocks, so that every surplus or deficit is located and read. English italics (quoted Latin lemmas, scripture) were counted separately.

**Ruling 143's provisional rows (item 145): every one counted.**

| row | Latin | English | finding |
|---|---|---|---|
| ***hostia*** by sense | body 9 | **host 2** (¶ 1 *in calice quam in hostia* ×2) · **victim 6** (¶ 10 ×4, ¶ 11 *hostiam hanc*, ¶ 15 *hostiam placationis*) · Ps. 115:17 "sacrifice the sacrifice of praise" 1 | conform; apparatus *hostias* / *hostiam placationis / oblationis* → "victim(s)" |
| *probare / probatio* → prove / proving | 9 (excluding *probabili*) | 9, block for block | conform; *examina* "examine" kept apart |
| ***accedere*** → approach | 21 | 21, **every block equal** | conform at every site (¶ 9 *accedere indigne / non accedere* audible) |
| *percipere / perceptio* / *sumere* → receive / reception | 5 | "reception" ×2 (Prologus, Cap. II ¶ 4), "receive" at every *sumere* | conform. The English surplus (+5) is *accipere* / *suscepto* / *Deus recipit*, which also go to "receive" (no other row claims them) |
| *manducare* / *comestio* → eat / eating | 10 | 13 | conform. The surplus is *comestibilem cibum* "eatable food" and Douay "He that eateth" expansions in ¶¶ 12–13 |
| *cibatio* → feeding / *refectio* → refection | 2 (+ *cibat/cibaret* 2) / 6 body | feeding 2 (+ feed 2) / refection 6 | conform |
| *invisceratio* → invisceration | 2 (¶ 13, ¶ 15) | 2 + `tr-invisceratio` | conform |
| *ruminare / ruminatio* | 3 | 3 | conform |
| *sacrilegi* → "sacrilegious men" | 1 | 1 (¶ 6, parallel "not Christians but heretics" kept) | conform |
| *res Sacramenti* → "the reality of the Sacrament" | 1 (¶ 5) | 1 | conform; *Sacramentum* 15 / "Sacrament" 15 |
| *mensa caelestis convivii* | 1 | "the table of the heavenly banquet" | conform |
| *Oratio.* → "Prayer." | 2 | 2 | conform |

**Governed rows and ratified corpus rules (item 146): all conform.** Each Latin/English figure below is a count of occurrences.

| rule | Latin / English | finding |
|---|---|---|
| *latria* / *dulia* (ruling 27) | 4 / 4 + *dulia* 1 | conform. The block-48 "surplus" is *latrinam* ("latrine", Cap. II ¶ 4), a false hit |
| *charismatum dona* (ruling 85) | 1 | "the gifts of such great charisms" ✓ |
| *excessivae caritatis* (ruling 93) | 1 | "excessive charity" ✓ |
| *caritas* / *dilectio* | 9 / 1 | 9 / "dilection" ✓ |
| *pietas* → piety (rulings 10, 57) | 2 | 2 (¶ 11, Cap. II ¶ 4); no "godliness" |
| *propositum* → purpose (ruling 116) | 8 | 8 + 3 elided-noun expansions |
| *devotio*, *affectus*, *mens*, *contritio*, *celebrare*, *immolare*, *oblatio*, *incorporatio*, *tepidus* | 8 / 5 / 14 / 5 / 11 / 5 / 2 / 5 / 2 | equal block for block (devotion +1 = an adjectival expansion) |
| *communio*, *sacerdos*, *requies* | — | each one-block deficit is a false hit (*communior*, the incipit *Summe Sacerdos* kept in Latin, *requiruntur*) |
| **suave pair (rulings 34, 58, 140)** | ¶ 12 *cibationem dulcissimam … quam bonus et suavis* | "the most sweet feeding … how good and suave", with `tr-suavitas`; the only *suav-* in the work; lone *dulc-* 4 → sweet 4 |
| ***lumen* (rulings 86, 142)** | ¶ 12 *fonte luminis* | "fount of lumen", with `tr-lumen`; no *lux*; *luminarium* "lights" (candles), *illuminatio* "illumination" |
| ¶ 11 *hostiam hanc* (ruling 139) | 1 | "I offer thee this victim" ✓ |
| Mass incipits (ruling 141) | *Quam dilecta … De profundis, Summe Sacerdos, Memento, Qui pridie, In Communione* | Latin italics untranslated; "the holy canon"; "At the *Communion*" ✓ |
| Douay scripture | I Cor. 11:28–29, Luke 22:19, Ps. 77:25 | "prove thyself", "He eateth and drinketh judgment to himself", "Do this for a commemoration of me", "Man ate the bread of Angels" ✓ |
| *ratio* | faculty / cause only | ruling 41 not reached ✓ |
| *intellectus* | 1 | "understanding" ✓ |
| *Explicit.* | 1 | "Here it ends." (the `bon-fest-c1` form) ✓ |

**The `tr-` notes against their rulings (item 147).** `tr-headings` (on "Chapter I.") states that the two-chapter division and all chapter and section titles are the editors' and cites p. 99 n. 1. That is ruling 138 in ruling 18's form ✓. `tr-suavitas` (¶ 12) is ruling 140 and names it "the work's only such pair", which the count confirms ✓. `tr-lumen` (¶ 12) states ruling 142's test (prose, not a quoted verse; Ps. 35:9 belongs to *ubertate domus Dei*). Its paragraph references (*luminarium* ¶ 17, *illuminatio* ¶ 9) were checked against the built ¶ numbering ✓. `tr-invisceratio` (¶ 13, naming ¶ 15) is ruling 143's row ✓.

**Italics (tracked, not verified):** italics are the editor's call (the Opusc. III item 99 rule). There is no pass.

## PASS 3 — plate re-reads: **EVERY "SO PRINTED" SITE CONFIRMED; THE SCOUTING'S *insolita* IS A MISQUOTE**

These were read on `raw/vision/vol8/p-NNN.png` (300 dpi). Each site was located through the PDF text layer's word boxes (`pdftotext -bbox`, PDF page = printed + 132) and cropped in the session scratchpad. No full leaf was sent.

| site | plate | chunk |
|---|---|---|
| p. 103 Cap. I ¶ 12 *similitutinem* | **convenientem similitutinem panis ad panem** ✓ (a clear *t*) | Latin as printed, English "likeness" ✓ |
| p. 104 Cap. I ¶ 15 *ob omni adversitate* | **ob omni adversitate citius libereris** ✓ | as printed, "from all adversity" ✓ |
| p. 104 Cap. I ¶ 15 *spiri-* \| *ritualis* | **vel spiri-** (line end) / **ritualis beneficii** ✓ (the syllable is doubled across the break) | Latin *spiriritualis*, English "spiritual" ✓ |
| p. 106 Cap. II ¶ 4 *ponitentiae* | **lacrymarum anni et ponitentiae⁶** ✓ (no *e*) | as printed, "penance" ✓ |
| p. 99 n. 3 (the scouting's *insolita*) | **non est inusitata similis membrorum divisionis inversio** | the chunk reads ***inusitata*** ✓. The scouting sheet, line 70, reads *insolita* (item 149) |

The clipped marginalia (both scan edges: the rectos' inner glosses and the versos' outer right glosses) are scan-edge losses that a re-read cannot recover. They stand as the builder recorded them (item 150).

## PASS 4 — ledger: `build-citations.py` → `build-index-json.py` (the mandatory pair)

| | result |
|---|---|
| ledger | **50,960 records**, of which **40 `bon-praep`**. The re-run output is **byte-identical** to the committed `index/citations.tsv` (`git status` clean) |
| QA flags | **218**, of which **none is this work's** (`citation-qa-report.md` has no `bon-praep` line) |
| printed slips (r. 57 C2) | 24 annotated, 0 stale |
| site data | crossref **1,967 chunks cited / 11,773 backlinks**; authorities 89 authors / 444 works / 20,712 citations; goto 2,486 chunks |

**The rows read:** 4 body-ordinal rows (*ad Corinthios undecimo* → 1Cor 11; *Numerorum nono* → **Num 9:13**, the work's real Numbers citation; *Lucae vigesimo secundo* → Luc 22:19; *Ioannis decimo septimo* → Ioan 17) ✓ · p100-6 *ibid. v. 53* → Ioan 6:53 ✓ · **2 crossref rows:** p100-9 *Breviloq. p. VI. c. 9* → `bon-brev-p6-c9` ✓; p103-4 *supra pag. 79[, n. 29 … nota 6]* → `bon-lv-m2`, **no `fn-` anchor** (J-17's class, item 152).

**Measured absences:** **p105-8 makes no record** (no `Num 10` row; item 151). **p103-6 *I. Sent. p. 82. nota 8* makes no record** (item 152).

---

## THE DOCKET: items 145–157 (each answerable in one word; ⭐ = recommendation)

### A. Register (145–147)

**145. Ruling 143's provisional rows** (Pass 2 table: *hostia* by sense, host 2 / victim 6; prove / proving; approach 21/21; receive / reception; eat / eating; feeding / refection; invisceration; ruminate / rumination; "sacrilegious men"; "the reality of the Sacrament"; "the table of the heavenly banquet"; `Oratio.` → "Prayer."). Every row conforms at every site. ⭐ **Ratify all as the Opusc. V rows, binding the later Classis I works** (the ruling-89 / 116 form).

**146. The governed rows and ratified corpus rules** (Pass 2 table: latria / dulia; charisms; excessive charity; piety; purpose; the one suave pair; lumen; "this victim"; the Mass incipits; Douay scripture; *ratio*; *intellectus*; "Here it ends."). Every apparent deficit was read and is a false hit (*latrinam*, *communior*, *Summe Sacerdos*, *requiruntur*). ⭐ **Record as checked; no edit.**

**147. The four `tr-` notes** (`tr-headings` ruling 138, `tr-suavitas` 140, `tr-lumen` 142, `tr-invisceratio` 143) each state their ruling correctly, and their cross-references to ¶ numbers match the built text. ⭐ **Ratify as built.**

### B. Printed text (148–150)

**148. The four "(so printed)" sites, all confirmed on the plate** (Pass 3): p. 103 *similitutinem*, p. 104 *ob omni adversitate*, p. 104 *spiri-*|*ritualis* (line-break dittography), p. 106 *ponitentiae*. Each is transcribed as printed with a "(so printed)" sentence in Notes, and the English renders the intended reading. This is **ruling 70's form already, so nothing is owed.** ⭐ **Record as built.**

**149. The scouting sheet's p. 99 n. 3 *insolita*** (`manual-review/praeparatione-missam-pilot-scouting.md` line 70) misquotes the plate, which reads ***inusitata***. The chunk is right. *Options:* (a) **correct the one word in the sheet**, with a bracketed "[*inusitata* on the plate; corrected at the gate, ruling 149]"; (b) record it here only. ⭐ **(a)**: the sheet is a source later builders read, and a silent misquote there is the kind that propagates.

**150. Clipped marginalia** (both scan edges). Letters supplied from the text layer and the sense are bracketed, and `[…]` marks what neither preserves. The least certain are p. 100 R *Mens ca[pti]vanda [sub] iugo fid[ei]* and p. 102 R *Sacrifici[um] Christi [uni]cum*. p. 103 R *Est maxime congrua* is set in 5-pt type. ⭐ **Record as built** (ruling 125's form).

### C. Records, tools and code (151–155)

**151. p. 105 n. 8 *Num. 10.* = ¶ 10 above, not Numbers** (ruling 144). It is rendered "No. 10 [above]: the reference is to ¶ 10 of this chapter … not to the Book of Numbers". **Measured: the resolver makes no record of it** (no `Num 10` row, and QA stays 218), so the false line the scouting predicted does not exist. *Options:* (a) **record it**, with a watch: if a later ledger run ever produces a `bon-praep apparatus:p105-8` `Num 10` row, that row is a defect to be ruled then; (b) queue a preventive J-list barrier now (a bare *Num. N.* with no verse, in an apparatus that cites its own ¶s). ⭐ **(a)**: a barrier for a record that is not made costs a tool change and a byte-comparison for no output, and the English already carries the reading.

**152. p. 103 n. 4 *Cfr. supra pag. 79, n. 29. in fine et ibi nota 6*** resolves to `bon-lv-m2` with no `fn-` anchor. It is a page + ¶ + note pointer, J-17's class, and ⚠ its `n. 29` is a ¶ while `nota 6` is a note. **p. 103 n. 6 *I. Sent. p. 82. nota 8*** (Vol I page + note) makes no record. ⭐ **Record both as J-17 test cases in the queued J-list job** (the *n. 29* ¶-not-note case is the one a widened `nota(m|s)?` must not mis-take); no chunk change.

**153. J-18 generalised to section-scoped `#cN-n-M` anchors** (ruling 144). This chunk is its second customer: three ¶ runs (Cap. I opener unnumbered, Cap. I 1–19, Cap. II 1–5), recorded in Notes and agreeing in both languages (Pass 1). Its inbound customer is Opusc. XII's *c. 1. n. 8*. ⭐ **Record; J-18 stays queued, nothing owed at the close.**

**154. The builder's unruled site line, `site/src/components/tome-view.tsx`.** The line now reads `work.distinctions.length > 1 || work.countLabel ? divisionCountLabel(work) : "One text"`. Before the change, "One text" printed on every one-division card, so ruling 136's `countLabel` could never show on `/tome/8`. **Verified:** only four works carry a `countLabel` (`build-content.mjs`), and the other three (*De triplici via*, *Lignum vitae*, *De quinque festivitatibus*) are multi-division, so their cards take the same branch as before. `site/out/tome/8.html` shows five cards, the first four unchanged ("3 capitula and 4 additamenta · pp. 3–27", "4 capitula · pp. 28–67", "3 mysteria and an additamentum · pp. 68–87", "5 feasts and 2 additamenta · pp. 88–98") and the new "a prologue and 2 capitula · Quaracchi pp. 99–106". The one-division cards elsewhere still read "One text" (`/tome/5` pp. 319–325, `/tome/7` pp. 652–655). `tsc` is clean. ⭐ **Ratify as built** (the rule is that an explicit `countLabel` wins, on any card).

**155. `VOL8_WORKS` owes its Opusc. V row.** `site/scripts/build-progress.mjs` currently ends at `quinque-festivitatibus` 88–98, line 213. ⭐ **One code commit at the close:** `{ slug: "praeparatione-missam", title: "Tractatus de praeparatione ad Missam", first: 99, last: 106, complete: true, classis: CLASSIS_I }` (the ruling-130 form), then a full site build checked in `site/out/` (`/tome/8` lists five works under *Opuscula mystica*; `/progress` moves to Tome VIII 104 / 676 pp.).

### D. Plates and close (156–157)

**156. Plates.** `raw/vision/vol8/` holds 28 files. **pp. 100–106 = 7 files, 15 MB**, are this work's build plates (gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). There are no `/tmp/colcrop/vol8-*` files, and this gate's crops are in the session scratchpad. **Keep p. 99** (the work's first leaf, the p. 68 / p. 88 precedent), **p. 107** (Opusc. VI's first leaf, for its mini-pilot), pp. 68 and 88, the reference set (pp. 1, 2, 28, 229–233, 579–583, 678, 679, 758) and `plate-lignum-vitae.png`. ⭐ **Delete pp. 100–106 after Wilson rules** (21 files kept). The command is Wilson's to OK; check the expansion first:
```
ls raw/vision/vol8/p-10{0..6}.png | wc -l   # expect 7
rm raw/vision/vol8/p-10{0..6}.png
```

**157. The close.** ⭐ **Close Opusc. V on the record once 145–156 are ruled and applied.** Text: none. Sheet: item 149, one word if (a). Code: item 155 (the `VOL8_WORKS` row plus a site build). Plates: item 156. Everything else records or ratifies as built, and J-17's test cases and J-18 are queued. **No deploy:** ruling 11's next proposed deploy boundary is after Opusc. X. Push and deploy stay Wilson's separate OKs. **Opusc. VI *De perfectione vitae ad Sorores* (p. 107–) needs its own mini-pilot and its own "which model, and go?"**, because ruling 133 approved nothing past Opusc. V.

---

## MECHANICAL FIXES MADE BY THIS GATE

None, and no mechanical defect was found. Nothing in the chunk, any tool, any site file or the scouting sheet was changed. The ledger pair was re-run and its output is byte-identical.

## SUITE AFTER THE GATE (2026-11-29)

| check | result |
|---|---|
| marker pairing, ¶ sequences, display lines, per-page runs | clean (Pass 1): 76 = 76 in order, ¶ 1–19 / 1–5, 14 / 14 headings, 53 / 53 blocks |
| `validate-chunk.py vol8/bon-praep.md` | 1 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN (26 files) |
| `check-vol5-apparatus.py --volume vol8` | 26 chunks, 987 entries, all pass |
| `check-vol5-census.py` | vol8 26 / 26, 75 runovers, rosters agree |
| `build-citations.py` → `build-index-json.py` | 50,960 records (byte-identical); QA 218 (0 ours); slips 24 |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`. Unpushed: 26 commits before this record.

## RULINGS APPLIED — CLOSED (2026-11-30)

Wilson approved docket 145–157 as recommended ("approve all"); recorded as Vol VIII rulings 145–157 (`e7be39c`). Applied:

- **Ruling 149** (`45d17fd`): `manual-review/praeparatione-missam-pilot-scouting.md` l. 70, p. 99 n. 3 *insolita* → ***inusitata*** with the bracket "[*inusitata* on the plate; corrected at the gate, ruling 149]". Nothing else in the sheet touched; the chunk was already right.
- **Rulings 151 / 152 / 153:** the J-list lives in the rulings record; p. 105 n. 8 recorded with its watch (no barrier); p. 103 nn. 4, 6 recorded as J-17 test cases; J-18 stays queued. No tool run (the J-list job is its own approval).
- **Ruling 155** (`85ceb52`): `VOL8_WORKS` row `praeparatione-missam` 99–106, `complete: true`, Classis I. Full site build passed (`next build` 3,317 static pages; pagefind 2,486 pages). `site/out/tome/8.html` lists five works under *Opuscula mystica* (… *Tractatus de praeparatione ad Missam*, "a prologue and 2 capitula · Quaracchi pp. 99–106"); `/progress` shows 99–106 "8 / 8 pp. · Complete", Tome VIII 104 / 676 pp. `site/vercel.json` unchanged by the build (nothing derived to commit).
- **Ruling 156:** `raw/vision/vol8/p-100…p-106.png` deleted (7 files); 21 kept (p. 99, p. 107, pp. 68 and 88, the reference set, `plate-lignum-vitae.png`). No `/tmp/colcrop/vol8-p10[0-6]*` crops existed.
- Rulings 145–148, 150, 154: record / ratify as built; no edit.

Suite after the edits: apparatus vol8 26 chunks / 987 entries, all pass · census vol8 26 / 26, 75 runovers (65 gutter / 10 page; 24 positive / 2 negative), rosters agree · style CLEAN (26 files) · `validate-chunk.py` 1 / 1 · live flags none · citations 50,960 (byte-identical) / QA 218 / slips 24 / anaphora unresolved 486 · crossref 1,967 cited / 11,773 backlinks · authorities 89 / 444 / 20,712 · content build 2,486 / 2,486 translated, 26 books · `next build` passes.

**Opusc. V is closed** (ruling 157). No deploy (ruling 11's next boundary is after Opusc. X). Push and deploy stay Wilson's separate OKs. Opusc. VI *De perfectione vitae ad Sorores* (pp. 107–127) needs its own mini-pilot and its own "which model, and go?".
