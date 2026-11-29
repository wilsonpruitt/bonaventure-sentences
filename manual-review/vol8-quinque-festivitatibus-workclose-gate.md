# Vol VIII — Opusc. IV *De quinque festivitatibus pueri Iesu* WORK-CLOSE GATE (ruling 106) — DOCKET OPEN FOR WILSON

**STATUS: PASSES 1–4 RUN 2026-11-29; DOCKET ITEMS 116–132 AWAIT WILSON.** The gate changed nothing: no chunk text, no tool, no site file. No mechanical fix was needed. The gate re-ran the mandatory ledger pair (byte-identical output) and regenerated the gitignored `export/` record (see item 129). Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the 3 chunks of pp. 88–98.** `bon-fest-c1` (88–95: display stack, Prologus, Festivitates I–V, `Explicit.`; `dedbf58`) · `bon-fest-add1` (95–96, Additamentum I; `66ad104`, code `5d4c87c`) · `bon-fest-add2` (96–98, Additamentum II; `46c5549`). That is **107 numbered apparatus entries (68 + 9 + 30) + 2 translator's notes** (`tr-suavitas`, `tr-virtuosum`, both in c1), zero `[?]`. Also in scope: the site code added for this work, which is the `interpolatio` attribution value (ruling 109), `WORKS["quinque-festivitatibus"]` with divisions 1 "Festivitates" and 2 "Additamenta", and the `additamentum` sort key.

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–115 (`vol8-pilot-setup.md`), so this docket is numbered **116–132**.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `node site/scripts/build-content.mjs` | **25 books, 2,485 / 2,485 translated** |
| `validate-chunk.py vol8/bon-fest-*.md` (each) | **3 checked, 0 failed** |
| `check-live-flags.py vol8` | 25 chunks, **LIVE [?] FLAGS: none** (the `[?]` strings grep finds are the Notes' "zero `[?]`" sentences) |
| `polish-style-scan.py --volume 8` | **CLEAN** (25 files) |
| `check-vol5-apparatus.py --volume vol8` | **25 chunks, 911 entries, all checks passed**; c1 68 · add1 9 · add2 30, La = En in each |
| `check-vol5-census.py` | vol8 **25 / 25 in ledger; 71 runovers (61 gutter, 10 page); 23 positive / 2 negative; "Rosters agree"**. This work's share: **6** (c1 4 gutter; add1 1 page + 1 gutter; add2 negative) |
| `cd site && npx tsc --noEmit` | **clean** |

### Marker pairing, ¶ sequences, display lines (gate script, every chunk)

- **Every numbered def has exactly one Latin and one English marker, in the same order in both languages (c1 68 = 68, add1 9 = 9, add2 30 = 30), with no duplicate and no orphan.** Every numbered def carries `**La.**` and `**En.**`. The two `tr-` notes stand in the English only, each with its def. The script first reported eight "unmarked" defs (p89-7, p92-2, p94-9, p95-1/3/5, p97-5, p98-8). On reading, each is a marker followed by a colon (*dicens*[^n]: …), which the regex had excluded. That was an instrument artefact, not a defect.
- **¶ numerals, Latin = English:** Fest. I **1–7** · II **1–3** · III **1–3** · IV **1–4** · V **1–4** (21 per language), as ruling 112 recorded. There is no `paragraphs:` field, correctly. The Additamenta have no numbered ¶s.
- **Page comments are identical in both languages and equal to `printed_pages:`:** c1 88–95 · add1 95–96 · add2 96–98. **Paragraph blocks Latin = English** (34 · 5 · 6). **Headings Latin = English** (9 · 1 · 1).
- Frontmatter: c1 `division: 1`. add1 has `division: 2`, `additamentum: 1`, `attribution: "interpolatio"`, and add2 the same with `additamentum: 2`.

### Per-page note runs (built files): every run contiguous, no id in two chunks

p. 88 1–5 · 89 1–9 · 90 1–10 · 91 1–9 · 92 1–10 · 93 1–9 · 94 1–9 · **95 1–7 (c1, main register) + 95a 1–3 (add1, *Notae ad additamentum*)** · **96 1–6 (add1) + 7–11 (add2)** · 97 1–14 · 98 1–11. **68 + 9 + 30 = 107**, which matches `KNOWN_TOTALS_VOL8` rows 88–98 and `"95a"` (5 · 9 · 10 · 9 · 10 · 9 · 9 · 7 · 3 · 11 · 14 · 11) and the scouting's plate count.

### Boundaries: both sides of every hand-off agree (re-derived from the built files)

| seam | outgoing / incoming (by body anchor) | finding |
|---|---|---|
| **p. 95** | c1 main register nn. 1–7 (n. 7 Fest. V ¶ 4 *claritas*⁷ *paterna*, above `Explicit.`) / add1's **second** register p95a 1–3 (n. 1 *in te*¹) | ✓ **7 + 3, split by register** (ruling 26 ids). `ADDITAMENTUM I.` is unanchored. p95a n. 3 runs over the page onto the head of p. 96's left register (ledger `p.95 add n.3:page`) |
| **p. 96** | add1 nn. 1–6 (n. 6 *refectionem Angelorum*⁶) / add2 nn. 7–11 (n. 7 *doctoribus*⁷, Add. II's first sentence) | ✓ **6 / 5 by anchor**, on one register restarting at 1 with no heading. `ADDITAMENTUM II.` is unanchored. `KNOWN_TOTALS` 96 = 11 is entered whole |
| p. 98 → 99 | the work ends: *… aliquando cum regibus in diversorio.* No `Explicit`; an ornamental rule follows. p. 99 opens Opusc. V | ✓ |

### Runover ledger = the chunks' Notes, row for row

`bon-fest-c1` p.91 n.4, p.92 n.7, p.93 n.5, p.95 n.4 (all gutter) · `bon-fest-add1` p.95 add n.3 (page), p.96 n.4 (gutter) · `bon-fest-add2` `-`. These are `vol8-runover-ledger.tsv` lines 45–47 exactly.

## PASS 2 — register census: **COUNTED, NOT SAMPLED** (items 116–120)

Method: this is the Opusc. III gate's instrument (a session script, not committed). It works on the Latin body plus each def's **La.** against the English body plus each **En.**, with markers, page comments and line-end hyphens stripped, and it counts every lemma family over all three chunks. Every surplus or deficit was read. ⚠ The English apparatus quotes Latin lemmas in italics, so an English count can run high by the quoted Latin, and the script counted those quotations separately.

**Ruling 115's provisional rows: every one counted (item 116).**

| row | Latin | English | finding |
|---|---|---|---|
| *festivitas* → feast; `Festivitas N.` → "Feast N." (ruling 111) | 5 headings + title | Feast I.–V. 5/5 | conform. *festa* "feasts" in the Prologus |
| *solemnitas* → solemnity | 2 | 2 | conform (Fest. IV ¶ 1; add2) |
| *concipere / conceptus / conceptio* → conceive / conception | 20 | 20 + quoted lemmas | conform (*O felix conceptus* "O happy conception") |
| ***nativitas*** → "birth" (in the soul) / "Nativity" (feast, historical event) | c1 12 · add1 7 (body + app.) | c1 body **birth** at every site (*ista beatissima nativitate* "this most blessed birth", *hanc felicem nativitatem* "this happy birth"), apparatus feast names **Nativity** (*in Nativitate Domini*). add1 has **Nativity** ×4 for the historical event its signs attest (*in Christi nativitate*, *Istam beatissimam nativitatem* proclaimed by the Angels, *nativitas Salvatoris*) and **birth** ×2 in the soul (*de hac nativitate salutifera*, *istius nativitatis salutiferae* "this saving birth") | conform by sense. ⚠ The same phrase, *beatissima nativitas*, is "birth" in c1 (in the soul) and "Nativity" in add1 (the event). The row is doing its work there. One mixed site: item 117 |
| *praesepe* → manger | 5 | 5 | conform |
| *conversatio* → conduct | 7 | conduct 6 · "converse" 1 (Isidore, *socius conversationis*) | conform at 6. One site: item 118 |
| *propositum* → purpose | 9 | 10 (+1 elided-noun expansion) | conform |
| *spiritualiter* → spiritually | 20 | 20 | conform: never dropped |
| *hortus deliciarum / cella vinaria / cubiculum* → garden of delights / cellar of wine / bedchamber | 6 / 6 / 6 | 6 / 6 / 6 | conform, three places kept distinct throughout add2 |
| *Sunamitis* → Sulamitess | 1 | 1 | conform |
| *puer / infans* → child / infant | 16 / 10 | 15 / 10 | conform (one *puer* is inside a Latin title quoted in the English) |
| *impositio nominis* → the imposition of the name | 2 | 2 (+1 quoted) | conform |
| *mundialis / mundialiter* → worldly | 3 | 3 + quoted | conform |
| *consilium* → counsel(s) | 16 | 16 + quoted | conform |
| *Magi / reges* → the Magi / kings | — | as tabled | conform |
| the Holy-Name series (ruling 114) | 1 | "virtuous, gracious, joyous, delicious, glorious" + `tr-virtuosum` | conform |

**The ratified corpus rules: all conform (item 119).**

| rule | Latin | English | finding |
|---|---|---|---|
| *pietas* → piety (ruling 10) | 9 | piety 9 | conform, including Fest. V ¶ 4 *per tuam benedictam pietatem* and add2 *divinae pietatis*. No "godliness" anywhere in the work |
| *piissimus* → most pious / *impius* → impious (ruling 57) | 3 / 6 | 3 / 6 | conform |
| *Pater luminum* → "the Father of lights" (rulings 54, 66) | 1 | 1 | conform. ⚠ The family count's 10 *lumin-* hits are all *luminum* in that phrase or quoted in the English notes. **No *lumen* and no Ps. 35:10 in the work**, so ruling 86 is not engaged |
| *lux* → light | 6 | light | conform |
| *suavitas* beside *dulcedo* in one sentence → suave (ruling 58), alone → sweet (ruling 34) | body *suav-* 8 sentences | **2 pairs → "suavely" (Prologus *suavius delectat, dulcius inebriat*, `tr-suavitas`) and "most suave" (Fest. IV, the Magi, *gustavimus eius dulcedinem, quae est suavissima*)**, the other 6 → sweet | conform. ⚠ The scouting's flagged Fest. V ¶ 3 site was checked for sentence bounds: *fructus suavissimus et requies opulenta.* ends its sentence before *Iugum suum si quando dulcedinem exhibet*, so it is **not** a pair, and "a most sweet fruit" is right. add2's *suavissime fragrat* is lone, so "sweet" |
| *intellectus* → understanding | 2 | understanding 1 · "intellectual virtues" 1 | conform; no bare "intellect" |
| *sponsus* → the Bridegroom / *sponsa* → the bride (ruling 63) | 3 / 6 | 3 / 6 | conform |
| *dilectio* → dilection, *dilectus* → beloved | 25 | 25 | conform |
| *caritas* → charity | 8 | 8 | conform |
| *iucundus* → pleasant (ruling 59) | 8 | 8 | conform |
| *delectatio* → delight (ruling 40) | 7 | 7 + quoted | conform |
| *inebriare* / *iubilus* (ruling 63) | 4 / 4 | 4 / 4 | conform |
| *planctus* → lamentation (ruling 96) | 2 | 2 + marginale | conform |
| *requies / quies* → rest | 14 | 14 + quoted | conform (p. 95 *requies opulenta* "wealthy rest") |
| *vacare* (apparatus only, p. 91 n. 1, p. 92 n. 9 *non vacat mysterio*) | 2 | "is not without mystery" | conform. Never "rest" or "leisure" |
| *virtus* by sense (Vol VII ruling 47) | 27 | power / virtue as tabled | conform (Luc. 1:35 "power of the Most High") |
| *ratio* (faculty / causal only) | 6 | reason | conform; there is no exemplar *ratio*, so ruling 41 does not reach this work |
| *excessus, ecstasis, contuitus, charismata, lignum* | **0** | — | absent (a positive zero) |

**Italics (tracked, not verified):** the Latin and English italic-span counts differ slightly (c1 94 / 97, add2 46 / 45). Italics are the editor's call (the Opusc. III item 99 rule), so there is no pass.

## PASS 3 — plate re-reads: **EVERY CARRIED "SO PRINTED" SITE CONFIRMED ON THE PLATE**

These were read on `raw/vision/vol8/p-0NN.png` (300 dpi, 2130 × 3317). Each site was located through the PDF text layer's word boxes (`pdftotext -bbox`, page = printed + 132), then cropped and composited at 1.3× in the session scratchpad. No full leaf was sent.

| site | chunk | plate |
|---|---|---|
| p. 88 n. 1 *Bernard., Serm. 4. in Epiph.* | c1 | **Serm. 4.** ✓ It is a 4, set against *Meditat. 12* on the same line, whose 1 is plain |
| p. 96 n. 2 lemma *interierunt* / body *interierint* | add1 | **interierunt (ita G)** in the register ✓ · **aliqui interierint** in the body (p. 96, upper left) ✓ |
| p. 97 n. 4 *Marc. 66, 22.* | add2 | **Marc. 66, 22.** ✓ (*Esther 5, 3. et Marc. 66, 22.*) |
| p. 97 ¶ (b) *me dulcis Iesus solatiis* | add2 | **dulcis Iesus solatiis** ✓ |
| p. 98 ¶ (c) Act. 5:41 *digni habili sunt* | add2 | **habili** ✓ (italic, no crossbar) |
| p. 98 n. 6 anchor at *voluntatem* | add2 | **voluntatem ⁸** ✓ (a closed upper loop: the printed figure is 8, and the sequence makes it n. 6) |

The clipped marginalia (c1 on both edges; p. 95 *[D]e signis [n]ativitate [Chr]isti.*; p. 97's three inner-margin heads) are scan-edge losses, which a re-read cannot recover. They stand as the builders recorded them (item 125).

## PASS 4 — ledger: `build-citations.py` → `build-index-json.py` (the mandatory pair)

| | result |
|---|---|
| ledger | **50,920 records**, of which **98 `bon-fest-*`**. Re-run output is **byte-identical** to the committed `index/citations.tsv` (`git status` clean) |
| QA flags | **218**, of which this work has one: `bon-fest-add2` apparatus:p97-4 `Marc. 66, 22`, "chapter 66 exceeds Marc's 16" (item 123) |
| printed slips (r. 57 C2) | 23 annotated, 0 stale |
| site data | crossref **1,966 chunks cited / 11,771 backlinks**; authorities 89 authors / 444 works / 20,712 citations |

**The 15 crossref rows, each read:** p95a-1 *supra pag. 92, nota 1* → `bon-fest-c1#fn-p92-1` ✓ · p96-6 *tom. VII. pag. 47, nota 2* → `bon-luc-c2-v1-7#fn-p47-2` ✓ · p96-7 *supra pag. 94, nota 2* → `bon-fest-c1#fn-p94-2` ✓ · p96-10 *tom. VI. pag. 460* → `bon-ioan-c16-v5-15`, **no `fn-` anchor** (it prints *notas 10. et 11.*, plural) · p97-2 / p97-14 / p98-8 → `bon-sol-c2-n13-20#fn-p50-5 / p50-4 / p51-2` ✓ · p89-2 *Comment. in Luc. c. 8. n. 22* → `bon-luc-c8-v11-21` ✓ · p90-2 → `#fn-p46-7` ✓ · p91-6 *supra pag. 48[, notam 12]* → chunk, **no anchor** (J-17's class) · p91-7 → `#fn-p21-10` ✓ · p93-6 *supra pag. 66[, notam 4]* → chunk, **no anchor** (J-17's class) · p94-1 → `#fn-p50-4` ✓ · **p92-4: two rows**. The second is the defect.

**p. 92 n. 4, a silent mis-binding (item 126).** The note reads *Bernard., Serm. 15. in Cant. n. 6. (cfr. supra pag. 43, nota 1.); ibid. n. 5. est seq. locus …*. The *ibid.* means the Bernard sermon. The resolver binds it as `anaphor->page` to the parenthetical *supra pag. 43, nota 1* (`bon-sol-c1-n29-46`). The QA report does not show this. It belongs to J-16's family, where an anaphor binds to the wrong antecedent across a parenthesis.

**Unresolved by design (the J-13 class):** nine *Soliloq. c. N. n. M* pointers (c. 1 n. 37 · c. 2 nn. 8, 19 · c. 3 n. 10 ×2 · c. 4 n. 11 ×4) make no record. Also, p. 98 n. 8's trailing *et 15, 27* is not taken as a record.

---

## THE DOCKET: items 116–132 (each answerable in one word; ⭐ = recommendation)

### A. Register (116–120)

**116. Ruling 115's provisional rows** (Pass 2 table: *festivitas* "feast" / `Feast N.`; *solemnitas* "solemnity"; conceive / conception 20/20; *nativitas* "birth" in the soul and "Nativity" for the feast or event, held by sense across c1 and add1; *praesepe* "manger" 5/5; *propositum* "purpose"; *spiritualiter* 20/20; garden of delights / cellar of wine / bedchamber 6/6/6; "Sulamitess"; child / infant; the imposition of the name; worldly; counsels; Magi / kings; the Holy-Name rhyme). Every row conforms at every site, with the two sites below. ⭐ **Ratify all as the Opusc. IV rows, binding the later Classis I works** (the ruling-89 form).

**117. add1 ¶ (b) *illic post nativitatem a Matre reponitur* → "after the birth".** This is the one mixed site. The sentence narrates the historical manger (Mary lays the child there), but it does so inside the figure of the birth in the soul that the paragraph is building. "Birth" serves both readings, while "Nativity" would make the sentence about the feast. ⭐ **Ratify as built.** *Alt:* "after the Nativity" (1 word).

**118. Fest. I (p. 89) *in mundo mundialiter viventium societate et conversatione* → "the company and conduct of men still living in worldly fashion".** Paired with *societas*, *conversatio* here means association with the worldly, not their manner of life. The same chunk already renders Isidore's *socius conversationis* "a companion of their converse" (two sites, the body and its note). ⭐ **Amend to "the company and converse of men …"** (1 word in c1's English; the row stays "conduct" for manner of life). *Alt:* ratify as built.

**119. The ratified corpus rules** (Pass 2 table: *pietas* 9/9; *piissimus* / *impius*; *Pater luminum*; no *lumen*; *suavitas* with 2 same-sentence pairs → suave and 6 lone → sweet, the Fest. V ¶ 3 sentence-bound question settled as not a pair; *intellectus* with no bare "intellect"; *sponsus / sponsa*; *dilectio*; *caritas*; *iucundus*; *delectatio*; *inebriare* / *iubilus*; *planctus*; *requies*; *vacare* "is not without mystery"; *virtus* by sense; *ratio* non-exemplar; *excessus* etc. absent). Italic-span differences are tracked, not verified. ⭐ **Record as checked; no edit.**

**120. Two further *Vat. addit* notes besides ruling 113's five interpolations (p. 92 n. 7, p. 93 n. 2) carry whole sentences.** Both are rendered in full, Latin and English, in ruling 113's form (c1's Notes, gate item 3). ⭐ **Ratify** (ruling 113 reaches them).

### B. Printed text (121–125)

**121. p. 88 n. 1 *Bernard., Serm. 4. in Epiph.*** The plate prints an unambiguous 4 (Pass 3), while Bernard's Epiphany sermons are usually counted as three. This is an apparatus pointer to a patristic sermon, not scripture, so the ruling-57 C2 slip table does not apply. c1's Notes already say it. ⭐ **Record as printed; no edit.**

**122. Three "so printed" tokens, each confirmed on the plate:** p. 96 n. 2's lemma ***interierunt*** against the body's *interierint* (add1) · p. 97 ¶ (b) ***me dulcis Iesus solatiis … privo*** (the sense wants *Iesu*) · p. 98 ¶ (c) Act. 5:41 ***digni habili sunt*** (*habiti*) (add2). Each is transcribed as printed in the Latin, with a "(so printed)" sentence in its chunk's Notes and the English rendering the reading the edition intends. **This is ruling 70's form already, so nothing is owed.** ⭐ **Record as built.**

**123. p. 97 n. 4 *Marc. 66, 22.*** The plate confirms the slip; the verse is Mark 6:22, *Pete a me quod vis*. The Latin is as printed, the English gives "Mark 6:22", and Notes record it. It is QA line 218. *Options:* (a) **add one `PRINTED_SLIPS` tuple** (`bon-fest-add2`, `apparatus:p97-4`, filed as printed, the passage `Marc 6:22`, "ruling 123: p. 97 n. 4 prints `Marc. 66, 22`"). The ledger then annotates it, QA goes 218 → 217 and slips 23 → 24, and no other row moves; (b) leave it as a QA line. ⭐ **(a)**: this is exactly what ruling 57 C2's annotate-never-correct table is for.

**124. p. 98 n. 6's anchor is printed ⁸ at *voluntatem*** (confirmed: a closed upper loop). It is keyed `p98-6` by sequence and content, and Notes say so. ⭐ **Record as built.**

**125. Clipped marginalia.** c1 on both scan edges, with lost letters supplied in brackets; p. 95 *[D]e signis [n]ativitate [Chr]isti.* (a lost *in* is not excluded); p. 97's three inner-margin heads *[…] cella vinaria.*, *[…c]ubiculo.*, *[…]catio ad reges.*, unrecoverable (*Item, in …* / *[Appli]catio* likely, and not claimed). ⭐ **Record as built** (brackets for supplied letters; an unrecoverable head left as […]).

### C. Records and tools (126–130)

**126. p. 92 n. 4's *ibid. n. 5.* silently bound to the parenthetical *supra pag. 43, nota 1*** instead of Bernard's *Serm. 15 in Cant.* (Pass 4). It raises no QA flag. ⭐ **Queue as J-19 in the J-list tool job** (Vol VII ruling 227): a parenthesised page crossref (*cfr. supra pag. N, nota M*) must not stand as the antecedent of a following *ibid.*, which should bind past it to the work locus. Not a precondition of the close.

**127. The J-13 / J-17 classes recur:** *pag. 48, notam 12* (p. 91 n. 6) and *pag. 66, notam 4* (p. 93 n. 6) without an `fn-` anchor; p. 96 n. 10 ***notas** 10. et 11.* (the plural, which J-17's planned `notam?` would still miss); nine *Soliloq. c. N. n. M* pointers; p. 98 n. 8 *et 15, 27*. ⭐ **Widen J-17's pattern to `nota(m|s)?`** (the plural binds to the first note named) **and record the rest under J-13; nothing in this work's chunks changes.**

**128. J-18 (section-scoped `#fN-n-M` ¶ anchors, ruling 112).** State: c1 has no `paragraphs:` field, and its five ¶ runs (I 1–7 · II 1–3 · III 1–3 · IV 1–4 · V 1–4) are recorded in Notes and agree in both languages (Pass 1). ⭐ **Record; J-18 stays queued, nothing owed at the close.**

**129. The `interpolatio` attribution: checked in `site/out/` and `export/`.** In `site/out/quinque-festivitatibus/add1.html` and `add2.html` the status line ("… removed from the genuine work") and the tag "later interpolation" are present, and the JSON-LD has **no Person author**. `c1.html` keeps `"author":{"@type":"Person","name":"St. Bonaventure"}`. ⚠ The dated `export/bonaventure-2026-11-29.jsonl.gz` on disk had been written at 21:13 on 11-28, **before** add2 was committed (21:29), so it held c1 and add1 only. The gate re-ran `build-export.mjs` (gitignored output, 2,485 chunks). Now **both add1 and add2 carry `author: null`, `attribution: "interpolatio"` and the `author_note`**, and `export/README.md` documents the value. ⭐ **Record; no code owed** (the export is regenerated at release anyway).

**130. `VOL8_WORKS` owes its Opusc. IV row** (`site/scripts/build-progress.mjs` currently ends at `lignum-vitae` 68–87). ⭐ **One code commit at the close:** `{ slug: "quinque-festivitatibus", title: "De quinque festivitatibus pueri Iesu", first: 88, last: 98, complete: true, classis: CLASSIS_I }` (the ruling-103 form), then a full site build checked in `site/out/` (`/tome/8` lists four works under *Opuscula mystica*; `/progress` moves).

### D. Plates and close (131–132)

**131. Plates.** `raw/vision/vol8/` holds 30 files. **pp. 89–98 = 10 files, 22 MB**, are this work's build plates (gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). There are no `/tmp/colcrop/vol8-*` files, and this gate's crops are in the session scratchpad. **Keep p. 88** (the work's first leaf, the p. 68 precedent), **p. 99** (Opusc. V's first leaf, for its mini-pilot), p. 68, the reference set (pp. 1, 2, 28, 229–233, 579–583, 678, 679, 758) and `plate-lignum-vitae.png`. ⭐ **Delete pp. 89–98 after Wilson rules** (20 files kept). The command is Wilson's to OK; check the expansion first:
```
ls raw/vision/vol8/p-0{89..98}.png | wc -l   # expect 10
rm raw/vision/vol8/p-0{89..98}.png
```

**132. The close.** ⭐ **Close Opusc. IV on the record once 116–131 are ruled and applied.** Text: item 118 (1 English word, c1), if amended. Tool: item 123 (1 `PRINTED_SLIPS` tuple, then the mandatory pair). Code: item 130 (the `VOL8_WORKS` row plus a site build). Plates: item 131. Everything else in A–C records or ratifies as built, and J-19 and the widened J-17 are queued. **No deploy:** ruling 11's next proposed deploy boundary is after Opusc. X. Push and deploy stay Wilson's separate OKs. **Opusc. V *De praeparatione ad Missam* (p. 99–) needs its own mini-pilot and its own "which model, and go?"**, because ruling 106 approved nothing past Opusc. IV.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. Nothing in any chunk, tool or site file was changed. The ledger pair was re-run and its output is byte-identical. The only file written outside this record is the gitignored, regenerable `export/` (item 129).

## SUITE AFTER THE GATE (2026-11-29)

| check | result |
|---|---|
| `build-content.mjs` | 25 books, 2,485 / 2,485 translated |
| marker pairing, ¶ sequences, display lines, per-page runs, boundaries | clean (Pass 1) |
| `validate-chunk.py vol8/bon-fest-*.md` | 3 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN |
| `check-vol5-apparatus.py --volume vol8` | 25 chunks, 911 entries, all pass |
| `check-vol5-census.py` | vol8 25 / 25, 71 runovers, rosters agree |
| `build-citations.py` → `build-index-json.py` | 50,920 records (byte-identical); QA 218; slips 23 |
| `build-export.mjs` | 2,485 chunks; add1 / add2 `interpolatio`, `author: null` |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`.

## RULINGS APPLIED — CLOSED (2026-11-29)

Wilson approved docket 116–132 as recommended ("approve all"); recorded as Vol VIII rulings 116–132 (`3e16538`). Applied:

- **Ruling 118** (`85a1aaa`): `bon-fest-c1` English p. 89 "the company and **converse** of men still living in worldly fashion"; the Notes' *conversatio* row records the exception (the row stays "conduct" for manner of life). No other site in the chunk or the register carried the phrase.
- **Ruling 123** (`9281faa`): one `PRINTED_SLIPS` tuple (`bon-fest-add2`, `apparatus:p97-4`, filed `Marc 66:22`, meant `Marc 6:22`). Ledger **50,920 → 50,920, byte-identical**; slips **23 → 24 annotated, 0 stale**; the slips table gains its row. ⚠ **QA stays 218, not 217 as item 123 predicted:** the slips table annotates and does not suppress the chapter-out-of-range line (the `2Cor 15:53` row, ruling 113/145, stands in both tables the same way). No other QA line moved.
- **Rulings 126 / 127 / 128:** the J-list lives in the rulings record; J-19 queued, J-17 widened to `nota(m|s)?`, J-18 stays queued. No tool run (the J-list job is its own approval).
- **Ruling 130** (`ce30d22`): `VOL8_WORKS` row `quinque-festivitatibus` 88–98, `complete: true`, Classis I. Full site build passed (`next build` 3,315 static pages; pagefind 2,485 pages). `site/out/tome/8.html` lists four works under *Opuscula mystica* (… *De quinque festivitatibus pueri Iesu* pp. 88–98); `/progress` shows 88–98 "11 / 11 pp. · Complete", Tome VIII 96 / 676 pp.
- **Ruling 131:** `raw/vision/vol8/p-089…p-098.png` deleted (10 files); 20 kept (p. 88, p. 99, p. 68, the reference set, `plate-lignum-vitae.png`). No `/tmp/colcrop/vol8-*` crops existed.

Suite after the edits: apparatus vol8 25 chunks / 911 entries, all pass · census vol8 25 / 25, 71 runovers (61 gutter / 10 page), rosters agree · style CLEAN (25 files) · `validate-chunk.py` 3 / 3 · live flags none · citations 50,920 / QA 218 / slips 24 · crossref 1,966 cited / 11,771 backlinks · content build 2,485 / 2,485 · `next build` passes.

**Opusc. IV is closed.** No deploy (ruling 11's next boundary is after Opusc. X). Push and deploy stay Wilson's separate OKs. Opusc. V *De praeparatione ad Missam* (p. 99–) needs its own mini-pilot and its own "which model, and go?".
