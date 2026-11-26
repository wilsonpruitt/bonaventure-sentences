# Vol VIII — Opusc. I *De triplici via* WORK-CLOSE GATE (ruling 17) — DOCKET OPEN FOR WILSON

**STATUS: PASSES 1–4 RUN 2026-11-26; DOCKET ITEMS 18–45 AWAIT WILSON.** Nothing in the text was changed on judgment. Zero-judgment mechanical fixes made by the gate are listed in § MECHANICAL FIXES. Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the 7 chunks of pp. 3–27** — `bon-trip-c1` (3–7, Prologus + Cap. I, ¶¶ 1–19) · `c2` (8–11, ¶¶ 1–12) · `c3` (11–18, ¶¶ 1–14) · `add1` (18, spurium, unnumbered) · `add2` (18–19, spurium, ¶¶ 1–2) · `add3` (19–23, compilatio, ¶¶ 1–15) · `add4` (23–27, compilatio, ¶¶ 16–33) — **248 numbered apparatus entries + 5 translator's notes**, zero `[?]`; and the site/registry code that labels them (`WORKS["triplici-via"]`, `TOMES[8]`, chunk-level `attribution` / `additamentum`).

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–17 (`vol8-pilot-setup.md`); this docket is numbered **18–45**.

---

## PASS 1 — live flags: **NONE**

`check-live-flags.py vol8` (vol8 added to its allow-list by this gate, § MECHANICAL FIXES) → **7 chunks scanned, LIVE [?] FLAGS: none.** The corpus-wide run still shows only Vol VII's one standing flag (`bon-luc-c5-v12-16` p. 122 n. 11, ruling 152).

## PASS 2 — mechanical suite: **CLEAN, with three tool gaps docketed (items 24–26)**

| check | result |
|---|---|
| `node site/scripts/build-content.mjs` | **22 books, 2,467 / 2,467 translated** (before and after the gate's edits) |
| marker pairing (gate script, per chunk: Latin / English / Apparatus) | every numbered def has exactly one Latin and one English marker, **same order in both languages, no duplicate, no orphan, every def carries `**La.**` + `**En.**`** in all 7. `tr-` markers in the English only (5); `tr-corrigenda`'s marker stands inside p. 24 n. 2's **En.** (the 24-file Vol VI precedent) |
| ¶ sequences | c1 **1–19** · c2 **1–12** · c3 **1–14** · add1 none (one unnumbered ¶, as printed) · add2 **1–2** · add3 **1–15** · add4 **16–33**; Latin and English identical; frontmatter `paragraphs:` agrees; page comments identical in both languages |
| per-page note runs (built files) | p. 3 1–6 · 4 1–10 · 5 1–12 · 6 1–10 · 7 1–8 · 8 1–11 · 9 1–12 · 10 1–15 · **11 1–7 (c2) + 8 (c3)** · 12 1–14 · 13 1–13 · 14 1–12 · 15 1–11 · 16 1–13 · 17 1–12 · **18 work 1–2 (c3) + add. 1 (add1) + add. 2–4 (add2)** · **19 1–12 (add2) + 13 (add3)** · 20 1–5 · 21 1–10 · 22 1–12 · **23 1–5 (add3) + 6–8 (add4)** · 24 1–8 · 25 1 · 26 1–11 · 27 1–7. Every run contiguous; **no id in two chunks; 46 + 45 + 78 + 1 + 15 + 33 + 30 = 248** |
| `validate-chunk.py vol8/*.md` | **7 checked, 0 failed** |
| `polish-style-scan.py --volume 8` (vol8 added) | before the fix: 4 × V5NOTES (literal `[^` in `## Notes`; fixed, § MECHANICAL FIXES) + 2 × **V5LABEL** on the `p18a-N` ids (item 26). After: **2 issues, both V5LABEL** |
| `build-citations.py` (vol8 wired: `VOLUME_COMPLETE[8] = False`, item 22) | **2,468 chunks, 50,224 records (+215, all `bon-trip-*`; the other 50,009 rows byte-identical to before)**; QA flags 214 (+1: p. 17 n. 9, item 43); unresolved anaphora 486 (+3); forward 6 (+1: add4's corrigendum *supra pag. 41*, correct, item 43) |
| `build-index-json.py` (⛔ the site sees the ledger only through this) | works sidecar **22 works** (`bon-trip triplici-via 22 8 De triplici via`, attribution blank — item 19); scripture 35,188; goto 2,467 chunks; crossref 1,953 chunks cited / 11,721 backlinks. `site/src/data/` is gitignored (regenerated, not committed) |
| `build-progress.mjs` | Tome VIII **25 / 676 pp.** (pp. 3–27); no work-map row for Tome VIII (item 20) |
| `npx tsc --noEmit` (site, `node_modules` present) | **clean** |
| `check-vol5-census.py` | does not know vol8; **a draft vol8 ledger run in scratch passes**: 7 / 7 chunks, **19 runovers (17 gutter, 2 page: p. 3 n. 6, p. 19 n. 13), 6 positive / 1 negative**, "Rosters agree" (item 24) |
| `check-vol5-apparatus.py` | not run: vol8 needs a `KNOWN_TOTALS_VOL8` plate table, real work (item 25) |

### Boundaries re-derived from the built files (and the four shared registers on the plate)

| seam | owner by body anchor | plate |
|---|---|---|
| c1 \| c2, p. 7/8 | clean crossing: p. 7 nn. 1–8 all c1; c2 opens p. 8 n. 1 | (builders') |
| c2 \| c3, **p. 11** | nn. 1–7 → c2; **n. 8** (*Exodi*, Cap. III ¶ 1) → c3 | **8 notes on the leaf ✓** |
| c3 \| add1 \| add2, **p. 18** | work register nn. 1–2 → c3; *Notae ad additamenta* n. 1 → add1, nn. 2–4 → add2 (ids `p18a-N`) | **two registers, 2 + 4 ✓** (heading *Notae ad additamenta.* read) |
| add2 \| add3, **p. 19** | nn. 1–12 → add2; **n. 13** (on Add. III's subtitle) → add3; its text runs over to the head of p. 20's left block | **13 ✓; p. 20's register opens unnumbered with n. 13's tail (*haec additamenta postea in codice Cusano…*), then nn. 1–5 ✓** |
| add3 \| add4, **p. 23** | nn. 1–5 → add3; nn. 6–8 → add4 (n. 6 on ¶ 16's *Septem*) | **8 ✓** |

No note lost, none doubled. Every chunk's Notes agree with these figures.

## PASS 3 — read-through / register census: **COUNTED, NOT SAMPLED** (items 27–42)

Method: a per-paragraph instrument (each numbered ¶ and the pre-¶ heading block of Latin against the same unit of English; markers and page comments stripped) for every lemma family below, all seven chunks; every mismatched segment read by eye. Counts are Latin → English.

**The work's own terms (item 27): all consistent.**

| term | Latin | English | form |
|---|---|---|---|
| *stimulus (conscientiae)* | 13 | 13 | "goad of conscience" ×10 + "goad(s)" in *stimulis*, *stimulus cupiditatis* ("goad of cupidity"), "goads of penance" |
| *radius (intelligentiae)* | 11 | 11 | "ray of intelligence" ×7 (+ one elliptical), "ray of truth" |
| *igniculus (sapientiae)* | 6 | 6 | "little flame of wisdom" ×4, "little flame of uncreated…" |
| *latria* | 7 | 7 | "latria" |
| *synderesis* | 4 | 4 | "synderesis" |
| *sopor (pacis)* | 5 | 5 | "slumber of peace" |
| *deploratio / imploratio / exhibitio latriae* | 7 / 10 / 12 | 7 / 10 / 12 | "deploring of misery", "imploring of mercy", "showing of latria" / "latria is shown" |
| *dilectio* | 12 | 12 | "dilection" (Vol VI ruling) |

**The ratified corpus rules (item 28): all conform, except where items 37, 38 say.**

| rule | count | finding |
|---|---|---|
| *vacare* → keep leisure / *quies*, *requies* → rest | *vacare* 1 (c2 ¶ 9, `tr-vacare`); *quies/requies/requiescere* 6 → "rest" | conform. The extra English "rest"s are "the rest" (*ceteris*) and II Mach. 12:45 *dormitionem acceperant* "had taken their rest" (add3 ¶ 15) |
| *intellectus* → understanding / *intelligentia* → intelligence | *intelligentia* 18 → 18; *intellectus* 13 → "understanding" 8, "intellect" 5 | the 5 are add3's six-powers list (item 37); c1 ¶ 1 *intellectus spiritualis* "spiritual understanding" (the `q3` precedent) |
| *pietas* → piety, into Scripture | *pietas / pius / impius* 70 → piety / pious / impious 75, no "godliness" | conform, incl. II Par. 30:9, Ecclus. 2:13, Apoc. 16:7 "pious", I Tim. 4:8 "Piety avails". Surplus English = elided-noun expansions (add3 ¶¶ 10, 11, 15) |
| *lux* → light / *lumen* → lumen, Ps. 35:10 test | *lux* 12 → light 11 + c3 ¶ 6 Ps. 62:2 *de luce vigilo* "I watch at break of day" (Douay; adverbial, not the noun); *lumen* 2: add3 ¶ 4 → "lumina" (`tr-lumen`), c3 ¶ 5 John 8:12 → "light of life" | item 36 |
| *excessus* → transport (mental) / excess (measure), Vol VII ruling 67 | 8 | "transport" ×7 (c2 ¶¶ 4, 5; c3 ¶¶ 3 ×2, 14; add3 ¶ 3 ×2), add4 ¶ 27 *excessum nec excedens* "exceeded nor exceeding" (measure, correct) — **but add3 ¶ 3's first *per excessum* is item 38** |
| *caritas* → charity, into quotations (Vol VII ruling 52) | 28 → "charity" 28 | conform (item 30) |

The logged strains are items 29–42; each was checked against other chunks of the corpus before the recommendation was written.

## PASS 4 — plate re-reads: **EVERY LOGGED SLIP CONFIRMED AS PRINTED; the corrigendum confirmed; 12 sampled digit groups all agree**

Read on `raw/vision/vol8/p-NNN.png` (300 dpi) through PIL crops at 1.2–3×.

| site | chunk reads | plate |
|---|---|---|
| p. 9 n. 12 | *Tunc enim hamo perfectionem* | **hamo** ✓ (and *Epist. II. Cor. 12, 15* ✓) |
| p. 11 n. 6 | *qualibet epistolae suae salutatiane* | **salutatiane** ✓ |
| p. 13 body (c3 ¶ 3, the fourth item) | *Qnarto, qua de causa* | **Qnarto** ✓ (turned *u*) |
| p. 13 n. 6 | *Pauci codd. rationatis* | **rationatis** ✓ (3×) |
| p. 13 n. 8 | *Plures codd. rationalis, I rationatis sive intelligibilis* | ✓, both forms in one line |
| p. 15 n. 11 | *S adminicutatio* | **adminicutatio** ✓; *cfr. infra additamentum II. n. 2.* ✓ |
| p. 19 n. 8 (right-block runover) | *Duo seqq. luci sunt I. Cor. 15, 28 … Rom. 8, 18* | **luci** ✓ (3×), digits ✓ |
| p. 19 n. 12 | *(cfr. Isai. 28, 2. et 9.)*; *Luc. 18, 27*; *Matth. 19, 26. et Marc. 10, 27* | ✓ all |
| p. 23 ¶ 15 | *Item., pietas tria facit* | **Item.,** ✓ (3×) |
| p. 23 ¶ 14 | *Ministrate in scientia pietatem, in pietate amorem fraternitatis* | ✓ as printed (the Vulgate's II Pet. 1:5–7 chain is compressed in the print) |
| p. 26 n. 7 | *Luc. 1, 47. Sequuntur Ps. 76, 4; 15, 11; 76, 3.* | ✓ (2.2×) |
| p. 758, "24 nota 2" (applied at p. 24 n. 2) | *… cfr. Scala Claustralium (inter opera Bernardi), c. 13. n. 15. Vide supra pag. 41 in nota lineam 4.* | **c. 13. n. 15.** ✓; p. 24 n. 2's printed first half (*Matth. 28, 20. — Locus Bernardi tam imperfecte indicatus, accuratius determinari non potuit.*) ✓ |

**Two further reads this gate needed:** p. 18 *Notae ad additamenta* n. 2 *Cfr. supra pag. 11, nota 1.* ✓ (not *nota 7*, which add2's p. 19 nn. 2–3 cite; both are right: p. 11 n. 1 records the codices' endings and the additamenta, n. 7 the Mass meditations and the four debtors) · p. 17 n. 9 *cfr. tom. I. pag. 589, nota 2.* ✓ as printed (item 43).

**Random digit sample (12 groups across c1, c2, c3, add2, add3, add4), all agree with the chunks:** p. 5 n. 8 (*tom. I. pag. 713, nota 2*; *tom. IV. pag. 356, nota 6*) · p. 5 n. 10 (*Mich. 6, 8*; *Luc. 12, 35*) · p. 9 n. 12 (*II. Cor. 12, 15*) · p. 17 n. 3 (*Itinerar. … c. 3. n. 5*) · p. 17 n. 4 (*d. 2. q. 4.*; *d. 10. a. 2. q. 2.*) · p. 17 n. 5 (*c. 5. n. 5*; *d. 3. p. I. dub. 3. et 4; d. 31.*) · p. 19 n. 9 (*Matth. 24, 33*; *Ps. 120, 2*) · p. 19 n. 12 (above) · p. 23 n. 1 (*Cap. 3, 11; II. Tim. 3, 12; Eccli. 44, 10*) · p. 23 n. 2 (*Cap. 6, 5 … 6, 10 … 2, 10*) · p. 24 n. 5 (*c. 46. n. 86; in Iob 5, 2*) · p. 26 nn. 5–6 (*Psalm. 144, 9; Sap. 12, 1; Ps. 33, 9*; *Psalm. 16, 15; 35, 9*). **No new defect.**

### Plates — REPORTED, NOTHING DELETED (item 44)

- `raw/vision/vol8/`: **43 files, 72.2 MB** (300 dpi, gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). Of them **pp. 3–27 = 25 files, 54.5 MB** (this work); the other 18 (17.6 MB) are scouting plates: pp. 1, 2, **28** (the *Soliloquium*'s first leaf), 68, 69, 229–233, 579–583, 678, 679, **758** (Corrigenda).
- `/tmp/colcrop/vol8-p003…p018-{L,R}-{0..2}.png`: **96 files, ≈ 224 MB** (pp. 3–18 only; the additamenta chunks were read from whole-width crops).
- This gate's own crops are in the session scratchpad, outside the repo.

---

## THE DOCKET — items 18–45 (each answerable in one word; ⭐ = recommendation)

### A. What a reader, a search engine or a corpus user is told (18–21)

**18. The editors'-headings note is not reader-facing.** p. 3 n. 1 says every capitulum and § title is the editors' (*unde a nobis aliae aptiores textui additae sunt*). The scouting sheet asked for "a translator's note … once". `bon-trip-c1` carries it **once, but only in `## Notes`** (l. 407), which the site does not render and the export ships as `working_notes`; no `tr-` def exists. The English p. 3 n. 1 does translate the sentence, so a reader who opens that note sees it. ⭐ **Add one `tr-headings` translator's note in c1, its marker on the English `### Chapter I.` heading: "The chapter and section titles of this work are the Quaracchi editors' (p. 3 n. 1), not the author's; they are given as printed."** (1 line + 1 def.) *Alt:* leave it to p. 3 n. 1.

**19. Chunk-level attribution stops at the page's status line.** `attribution-status.tsx` labels add1–add4 correctly ("An additamentum: … judge it spurious" / "… a later compilation from passages of Bonaventure's own works"). But: **JSON-LD** (`chunk-view.tsx` l. 59) keys only on `book.attribution === "dubium"`, so all four additamentum pages emit `author: St. Bonaventure`; **Cite this** (l. 146) gives the genuine form "St. Bonaventure, *De triplici via*, Additamentum I, …"; the **reading layer / export** (`reading-layer.mjs` l. 68) sets `author: AUTHOR`; **`index/works.tsv`** is work-level and shows `triplici-via` blank. This is the Vol VII items 196–197 class, one level down. ⭐ **Extend 196/197 to the chunk field before the first Vol VIII deploy:** for `spurium` chunks no JSON-LD `author` + a `disambiguatingDescription` ("Printed by the Quaracchi editors after *De triplici via* as an additamentum, judged spurious"), export `author: null` + `author_note` + `attribution`; for `compilatio` the same with "compiled by a later hand from Bonaventure's works"; Cite this: "*De triplici via*, Additamentum I (judged spurious by the editors), in S. Bonaventurae *Opera Omnia* …"; `works.tsv` unchanged (it is per work) with one README sentence pointing to the chunk field. Code only, ~3 files.

**20. Tome VIII on `/tome/8` and `/progress`.** The work renders under `TOMES[8]` with **no Classis heading** (ruling 6 promised *Classis I / II* and *Appendix* headings; `build-content.mjs` l. 239 says not designed yet), and `build-progress.mjs` has **no `VOL8_WORKS` map**, so `/progress` shows Tome VIII only as 25 / 676 pp. A reader of `/tome/8` today sees one bare work and no sign it opens a class of ten. ⭐ **Owed before the first Vol VIII deploy (ruling 11's boundary after Opusc. III), not now:** a `VOL8_WORKS` row per finished opusculum (`triplici-via` 3–27 `complete: true`) and the Classis I heading on both pages, built in one code commit at that boundary. Nothing to deploy before then.

**21. How the additamenta present.** (a) The four sit under the work's `divisionLabel: "Capitula"`; (b) add2 and add4 have **no printed subtitle**, so their `title_la` / `title_en` are **incipits** ("Nota, quod in Missa cogitandum est" / "Note that at Mass one is to think"; "Septem sunt gradus proficiendi in amorem Dei"), which a listing shows as if they were titles; (c) the English keeps "Additamentum I." in Latin (ruling 16's logic for "Opusculum"). ⭐ **(a)** relabel the division list "Capitula and Additamenta" (one string); **(b)** keep the incipits but render them in the listing as "*Nota, quod…* (incipit)" — ⚠ needs a frontmatter flag (`title_is_incipit: true`) read by `book-view.tsx`; **(c)** ratify, extending ruling 16 to *Additamentum* for all seven works that have them.

### B. Tools and records (22–26)

**22. The ledger now sees Vol VIII.** `build-citations.py` had no `8` in `VOLUME_COMPLETE` (the setup sheet listed it as owed "when the first chunk lands"); the gate added **`8: False`** and `8` to `--volumes`' default (§ MECHANICAL FIXES): +215 vol8 records, the other 50,009 byte-identical. Separately, **`VOLUME_COMPLETE[7]` is still `False`** although Vol VII closed 2026-11-22. ⭐ **Ratify the vol8 wiring; flip 7 → `True` at the next ledger run, after the Vol VI-style measure** (ledger, QA report, authorities and site data byte-compared before/after).

**23. Inbound citations to the work do not resolve.** Three apparatus sites cite it as *Incendium amoris, c. N* (`bon-sent-I-d2-dubia`; `bon-luc-c7-v36-50` and `bon-luc-c16-v1-8`, both *c. 2*), and the editors' own Tome VIII form will be *cap. N. n. M*. The ledger has **0** records naming the work. ⭐ **Queue into the J-list tool job (Vol VII ruling 227):** a resolver row mapping *Incendium amoris* / *de Triplici via* `c. N [n. M]` → `bon-trip-cN` (¶ via `paragraphs:`). Not a precondition of the close.

**24. A vol8 runover ledger.** None exists; the census checker's `VOLUMES` stops at vol7. It is a **new file, not an append**, so the gate did not create it. The draft, from the seven chunks' Notes, ran clean in scratch (7 / 7, 19 runovers, 17 gutter + 2 page, 6 positive / 1 negative):
```
bon-trip-c1	p.3 n.6:gutter, p.3 n.6:page, p.4 n.1:gutter, p.5 n.6:gutter, p.6 n.6:gutter, p.7 n.3:gutter
bon-trip-c2	p.8 n.7:gutter
bon-trip-c3	p.13 n.4:gutter, p.14 n.7:gutter, p.15 n.5:gutter, p.16 n.7:gutter, p.17 n.8:gutter, p.18 n.2:gutter
bon-trip-add1	-
bon-trip-add2	p.18 add n.3:gutter, p.19 n.8:gutter
bon-trip-add3	p.19 n.13:page
bon-trip-add4	p.23 n.6:gutter, p.25 n.1:gutter, p.26 n.8:gutter
```
⭐ **Create `manual-review/vol8-runover-ledger.tsv` with these seven lines (the vol7 header comment adapted) and add `("vol8", "manual-review/vol8-runover-ledger.tsv", "bon-trip-")` to `check-vol5-census.py`.** ⚠ The census treats `p.3 n.6` gutter and page as two events, as vol7 does.

**25. `check-vol5-apparatus.py` for vol8.** Needs `KNOWN_TOTALS_VOL8` — one plate-counted entry per page with its block/anchor comment — and must accept p. 18's second register. Real work, not an allow-list change. Draft totals from the built files: 3 = 6 · 4 = 10 · 5 = 12 · 6 = 10 · 7 = 8 · 8 = 11 · 9 = 12 · 10 = 15 · 11 = 8 · 12 = 14 · 13 = 13 · 14 = 12 · 15 = 11 · 16 = 13 · 17 = 12 · 18 = 2 + 4 · 19 = 13 · 20 = 5 · 21 = 10 · 22 = 12 · 23 = 8 · 24 = 8 · 25 = 1 · 26 = 11 · 27 = 7 (**this gate confirmed the register count on the plate at pp. 5, 11, 13, 17, 18, 19, 20, 23, 24, 26**). ⭐ **Queue it with item 24 as one tool commit, before the *Soliloquium*'s first chunk; the remaining 15 pages counted on the plate then.**

**26. The `p18a-N` ids.** p. 18 carries two registers (the work's nn. 1–2 and *Notae ad additamenta* nn. 1–4), so c3 proposed `[^p18a-N]` for the second and add1/add2 used it. `polish-style-scan.py` flags it V5LABEL. ⭐ **Ratify `p<page>a-<n>` as the corpus form for a page's second register, and widen the scan's label regex to `p\d+a?-\d+`** (one line, in the item 24 commit).

### C. Register (27–42)

**27. The work's own terms** (Pass 3 table: goad of conscience 13/13, ray of intelligence 11/11, little flame of wisdom 6/6, latria 7/7, synderesis 4/4, slumber of peace 5/5, deploring / imploring / showing of latria 7/10/12, dilection 12/12). ⭐ **Ratify all as the Opusc. I rows, binding the later Classis I works** (the *Soliloquium* and *Lignum vitae* reuse them).

**28. The ratified corpus rules** (Pass 3 table) — conform throughout except as items 36–38 say. ⭐ **Record as checked; no edit.**

**29. *complacentia* → "complacency"** (c2 ¶¶ 4, 5, 8 ×3, 12; c3 ¶¶ 6 ×2, 8: 9/9). Corpus: in chunks with *complacentia*, "complacency" 83 · "complacence" 3 · "good pleasure" 6. ⭐ **Ratify.**

**30. Rom. 8:35 *caritas Christi* → "the charity of Christ"** against the Douay's "love" (c2 ¶ 11; again add4 ¶ 21; and Rom. 8:39 "the charity of God", c2 ¶ 11). *caritas* → "charity" 28/28 in the work. Vol VII ruling 52: *caritas* "charity", **into quotations too**. ⭐ **Ratify (ruling 52 governs).**

**31. *affectio* and *affectus* both → "affection"** (c1, 8 + 14 = 22 Latin → 22 English across the work). The only paragraphs with both (c1 ¶¶ 15–16: *reductionem affectionis … ab affectu … conversione affectionis … affectum supernorum civium*) use them interchangeably; no sentence sets one against the other; Vol VII ruling 17 already pairs *in affectu* with "in the affection". ⭐ **Ratify; reopen only where a text contrasts them.**

**32. *exasperare* → "exasperate"** (c1 ¶¶ 3 ×2, 6, 7; c2 ¶ 12: 5/5). Its object is always the *stimulus*: *exasperare, exacuere, rectificare* the goad — the image is roughening, whetting, straightening a goad, and the English "exasperate" now chiefly means "irritate a person". Corpus (10 files, all about provoking persons/God): "provoke" 9, "exasperat-" 4. *Options:* (a) ratify "exasperate" (the Latin's own root, consistent 5/5, no corpus row it conflicts with); (b) "roughen" at all five. ⭐ **(a)**, with the image explained in one clause of a `tr-exasperare` note in c1 (1 def + 1 marker).

**33. Cant. 5:16 *totus desiderabilis* → "wholly desirable"** against the Douay's "all lovely" (c1 ¶ 17, three times: the *-bilis* series *non sensibilis … non imaginabilis … sed totus desiderabilis*). The series is the point. ⭐ **Ratify (the *pietas* reasoning: the Latin's distinction outranks the received wording; no body prose leans on "lovely").**

**34. *dulcor*, *dulcedo* — and *suavitas* — all → "sweetness"** (4 + 11 + 13 = 28 → 28; *dulcis / suavis* → "sweet"). *suavitas* → "sweetness" is the Itinerarium's frozen row; *dulcor / dulcedo* have no row. **No sentence in the work has two of the three nouns** (checked sentence by sentence). ⭐ **Ratify; reopen at the first text that contrasts them.**

**35. *excedentia* → "going-beyond"** (c3 ¶¶ 6 ×2, 7, 8: 4/4; the ascent *fiducia → concupiscentia → excedentia → complacentia*). It keeps *excessus* → "transport" free. The corpus's few *excedentia* (Vols I–II) are measure-sense and do not meet this one. ⭐ **Ratify as a new row.**

**36. John 8:12 *habebit lumen vitae* → "shall have the light of life"** (c3 ¶ 5, the chapter's only *lumen*) under the Ps. 35:10 test. Precedent: Vol VII exempted **the same verse** at `bon-luc-c18-v28-43` ¶ 66 (vol7-pilot-setup l. 1026). ⚠ Record: Vol VI renders it "the lumen of life" ×3 (`bon-ioan-c8-v12-20`, `bon-cioan-c10`, `bon-cioan-app`), built before the test existed. ⭐ **Ratify; the Vol VI sites stay as built (not reopened here).**

**37. *intellectus* → "intellect" in add3's six powers** (add3 ¶¶ 1–4: *sensus, imaginatio, ratio, intellectus, intelligentia, apex mentis*, 5 sites) against "understanding" elsewhere (add4 ¶ 27 *intellectus hominis* "the understanding of man"). add3 ¶¶ 1–4 is the Itinerarium c. 1 text, and `bon-itin-c1` renders the same list "*intellect*, *intelligence*"; Vol VII ruling 17 already has *in intellectu* "in the intellect". The rule's purpose (keep *intelligentia* distinct) is met: it stands beside as "intelligence". ⭐ **Ratify, scoped to the named faculty in the ladder of powers (the Itinerarium's list), aligned to its source; elsewhere "understanding".**

**38. *amor excessivus* → "a transporting love" (add3 ¶ 3) — and the *per excessum* before it.** The closing *per amorem excessivum* is the mental sense; Luke `c17-v31-37` already has "transporting". ⭐ **Ratify that.** ⚠ **But the same paragraph's first site is different:** *mystica, quae loquitur de Deo … per excessum, unde nominat Deum optimum, superoptimum, superessentiale* is the Dionysian naming by eminence — God named by what exceeds every measure — and is rendered "**by way of transport**". The corpus renders *per excessum* "by excess" / "through excess" / "by way of excess" at 10 Latin sites in 6 chunks (Sentences I d. 35 ×2, d. 43; III d. 27 ×3; IV d. 31; `bon-qsc-q7` ×2, "by way of excess"; Luke `c21-v28-38`) and "by transport" only in the Itinerarium c. 7 / capitula, where the sense is the mind's. Vol VII ruling 67: the measure-exceeded sense takes "excess". *Options:* (a) "by way of excess" at this one site; (b) ratify "transport". ⭐ **(a)** (1 line, add3 English ¶ 3).

**39. *virtus* → "virtue" everywhere in add4, Scripture included** (`tr-virtus`; ¶¶ 24–33; 77 Latin → 76 "virtue" across the work). Against: Vol VII ruling 47 (*virtus* "power"; the moral virtue "virtue"), Vol VI ruling 80 (split by sense), the Itinerarium's "power" for the same passage, and the corpus's *Deus/Dominus virtutum* "of hosts" 48 / "of virtues" 0 — while **c3 ¶ 6 renders Ps. 83:2 *Domine virtutum* "O Lord of hosts" and add4 ¶ 33 renders Ps. 79:20 *Domine Deus virtutum* "O Lord God of virtues".** For: the passage turns on the word against *potentia* (¶¶ 25–26 *virtus agentis … potentiam patientis*; ¶ 32 *Virtus est ultimum de potentia*), so "power" for *virtus* would make ¶ 32's definition read "power is the uttermost of power"; ¶ 33 gathers verses *because* each says *virtus*. *Options:* (a) ratify as built, scoped by `tr-virtus` to add4; (b) (a) but "God of hosts" at Ps. 79:20; (c) "power" by ruling 47 outside ¶¶ 25–26 and 31–33. ⭐ **(a)** — the *pietas* case (one Latin word carrying the argument against a neighbour); c3 ¶ 6's "Lord of hosts" stands (no argument there).

**40. *delectatio* → "delight"** (add4 ¶¶ 18–29; 21 Latin → "delight" across the work). The Itinerarium's frozen rows are *delectatio* "delight" and *oblectatio* "delectation"; add4 condenses the Itinerarium's *oblectatio* passage but its compiler wrote *delectatio*, and the English keeps that difference visible. ⭐ **Ratify.**

**41. *ratio* → "reason" where the corpus says "account".** Faculty *ratio* (add3's powers, add4 ¶ 33 *ratio rectificetur*, c1 ¶¶ 18–19, c3's *assensus rationis*) and the causal formula (*Ratio huius est* "The reason of this is", add3 ¶ 13 ×3; add4 ¶ 17 *ratione diligendi* "the reason for loving", ¶ 18 *haec est ratio*) are rightly "reason". But the exemplar / formal *ratio* of add4 ¶¶ 27–30 (*per suas rationes*, *ista ratio aequalis*, *immutabilis ratio*, *omni ratione rerum*, *ratio rei*, *rationes rerum*, *rationum viventium*, *illa ratio … Deus*, *rationem infallibilem*, *ratio omnium rerum*, *rationes aeternas*) and add3 ¶ 10 *aeternarum rationum* "eternal reasons" are also "reason(s)". Corpus: "eternal accounts" 40 vs "eternal reasons" 9; "accounts of things" 5 vs 0; `bon-itin-c2` (the source of add4 ¶¶ 25–28) "the account of equality"; the term table: *ratio* "account, ground, formal character". *Options:* (a) conform the exemplar sites to "account(s)" (≈ 14 sites on 5 English lines: add3 l. 112; add4 ll. 112, 114, 120; plus add3 ¶ 2 (l. 90) *una ratione* "by one account" if wanted), faculty and causal sites unchanged; (b) ratify "reason". ⭐ **(a).** *ratione materiae* "by reason of matter" (add4 l. 122) stays (idiom).

**42. *otium* → "idleness"** (add1, *Non enim in otio advenit mihi affluentia amoris*). Corpus *otium* (55 sites): "rest" 58 · "idleness" 33 · "leisure" 26 (counts are of words in the same chunks, indicative only). "Leisure" is the ratified word for *vacare*, and the sense here is the slack life the prologue's author disowns. ⭐ **Ratify.**

### D. Records, plates, close (43–45)

**43. Records.** (a) Every Quaracchi slip the chunks transcribed as printed is **confirmed on the plate** (Pass 4): *hamo*, *salutatiane*, *Qnarto*, *rationatis* ×2, *adminicutatio*, *luci*, *Isai. 28, 2. et 9.*, *Item.,*, *in scientia pietatem*, *Ps. 76, 4; … 76, 3*; the three italic *t*-for-*l* sorts on pp. 13–15 recorded as one class (c3's Notes). The "(*…,* so printed)" English mark on the four word slips stands. (b) The applied corrigendum at p. 24 n. 2 reads ***c. 13. n. 15.*** on p. 758 ✓. (c) **p. 17 n. 9 *cfr. tom. I. pag. 589, nota 2*** is printed so and resolves `dangling` because **`vol1/bon-sent-I-d34-a1-q1.md` has `printed_pages: [588, 590, 591]`**, skipping 589 — a Vol I frontmatter gap, not a Vol VIII defect; queue a Vol I plate check (outside this gate). (d) add4's corrigendum *Vide supra pag. 41* points forward into the *Soliloquium*: right as written from p. 758; the ledger's `forward` is correct. ⭐ **Record; no edit.**

**44. Plates.** pp. 3–27 (25 files, 54.5 MB) and `/tmp/colcrop/vol8-p003…p018-*` (96 files, ≈ 224 MB) are this work's and regenerable. ⭐ **Delete both after Wilson rules; keep p. 1, 2, 28, 68, 69, 229–233, 579–583, 678, 679, 758 (17.6 MB) for the coming mini-pilots and the Corrigenda.** The command is Wilson's to OK: `rm raw/vision/vol8/p-0{03..27}.png /tmp/colcrop/vol8-p0*.png` (zsh brace range; check the expansion with `ls` first).

**45. The close.** ⭐ **Close Opusc. I on the record once 18–44 are ruled and applied (text items 18, 32, 38, 41: ≈ 8 English lines + 2 defs in c1/add3/add4; code items 19, 21 owed before the first Vol VIII deploy; tool items 22–26 one commit).** No deploy now (ruling 11: deploys at group boundaries, the first after Opusc. III). The *Soliloquium* needs its own mini-pilot and its own "which model, and go?" (ruling 17).

---

## MECHANICAL FIXES MADE BY THIS GATE (zero-judgment)

1. **Literal `[^…]` tokens removed from `## Notes` prose** (polish-scan V5NOTES; they are footnote syntax inside working notes): `bon-trip-c1` 2, `c2` 1, `c3` 5, `add1` 8 — each `[^label]` → `label`; where the token was glued to a word (c1's `### Prologus[^p3-1].` quotations) → `… (anchor p3-1)`. No Latin, English or apparatus touched.
2. **`tools/check-live-flags.py`**: `ALL_VOLUMES` += `"vol8"`. **`tools/polish-style-scan.py`**: `DIRS` += `"vol8"`, and `vol8` added to the work-chunk tuple beside vol5–vol7.
3. **`tools/build-citations.py`**: `VOLUME_COMPLETE` += `8: False` (with a dated comment); `--volumes` default += `8` (ratification is item 22). Regenerated: `index/citations.tsv` (+215 rows), `manual-review/citation-qa-report.md` (+1 dangling, +3 unresolved anaphora), `index/works.tsv` (+1 row), and the gitignored `site/src/data/` index JSON and `content.json`.

## CLOSE — suite after the fixes (2026-11-26)

| check | result |
|---|---|
| `build-content.mjs` | 22 books, 2,467 / 2,467 translated |
| marker pairing, ¶ sequences, per-page runs | unchanged, clean (Pass 2) |
| `validate-chunk.py vol8/*.md` | 7 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | 2 × V5LABEL (item 26) |
| `build-citations.py` → `build-index-json.py` | 50,224 records; QA 214; works sidecar 22 |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`.

---

## RULINGS APPLIED (2026-11-26)

Wilson, 2026-11-26: "Approve all" — every docket item ruled as its ⭐ recommendation (binding summary: `manual-review/vol8-pilot-setup.md` § "Vol VIII rulings 18–45", `f75fa26`). Applied as follows.

| item | what was done | commit |
|---|---|---|
| 18 | `tr-headings` def in `bon-trip-c1`, marker on the English `### Chapter I.` heading, wording as the docket | `0ce2d74` |
| 19 | Chunk-level `attribution` (spurium / compilatio): JSON-LD omits `author` and gives a `disambiguatingDescription`; Cite this reads "*De triplici via*, Additamentum I (judged spurious by the editors), in S. Bonaventurae *Opera Omnia* …" (compilatio: "compiled by a later hand from Bonaventure's works, per the editors"); `reading-layer.mjs` emits `author: null` + `author_note` + `attribution`; one sentence in the export README (`build-export.mjs`, the README that documents `works.tsv`) pointing to the chunk field; `works.tsv` unchanged | `3348127` |
| 20 | Owed before the first Vol VIII deploy (after Opusc. III); not done now, by the ruling | — |
| 21 | (a) `divisionLabel` "Capitula and Additamenta"; (b) `title_is_incipit: true` on add2 and add4, carried to `content.json` and shown in the work listing (`distinction-content.tsx`, rendered by `book-view.tsx`) as "*…* (incipit)"; (c) ratified, no edit | `3348127` |
| 22 | `VOLUME_COMPLETE[7]` → `True` after the measure (baseline re-run at `False` first, byte-identical to HEAD): `site/src/data/*`, `goto.json`, `works.tsv`, `authorities.tsv` byte-identical; one ledger row changed — `bon-luc-c12-v13-34` p. 320 n. 3 *pag. 860* (Buffon, the known J-2 / T-c false positive) `forward` → `dangling`, QA 214 → 215 — and one slip annotation's "was" field. The flag's designed effect; kept | `d42cc5a` |
| 23 | J-13 queued in `vol7-pilot-setup.md` after ruling 92 (QUEUED, NOT RUN) | `33e522d` |
| 24 | `manual-review/vol8-runover-ledger.tsv` created (7 / 7; 19 runovers, 17 gutter + 2 page; 6 positive / 1 negative); vol8 in `check-vol5-census.py`; rosters agree | `2293862` |
| 25 | `KNOWN_TOTALS_VOL8` (pp. 3–27 + `"18a"`); the checker keys `p<page>a-<n>` separately. The 15 pages not counted at the gate were counted on the plates: 3 = 6 · 4 = 10 · 6 = 10 · 7 = 8 · 8 = 11 · 9 = 12 · 10 = 15 · 12 = 14 · 14 = 12 · 15 = 11 · 16 = 13 · 21 = 10 · 22 = 12 · 25 = 1 · 27 = 7 — **all agree with the built files.** vol8: 248 entries, all checks pass | `2293862` |
| 26 | `polish-style-scan.py` label regex → `p\d+a?-\d+` (both the label and the page check); `--volume 8` CLEAN | `2293862` |
| 27–31, 33–37, 39, 40, 42 | Ratified as built; no edit | — |
| 32 | "exasperate" kept; `tr-exasperare` def + one marker at c1 ¶ 3's first English *exasperate* | `0ce2d74` |
| 38 | add3 ¶ 3 *per excessum* → "by way of excess" (one site); "transporting love" stands | `0ce2d74` |
| 41 | Exemplar / formal *ratio* → "account(s)" at **15** sites, each checked against the Latin: add3 ¶ 2 *una ratione*, ¶ 10 *aeternarum rationum* (2); add4 ¶ 27 ×10, ¶ 30 ×3 (13). Faculty *ratio*, the causal "reason", "the reason for loving" and "by reason of matter" unchanged | `0ce2d74` |
| 43 | Recorded; the Vol I p. 589 plate check queued beside J-13 | `33e522d` |
| 44 | Plate deletion approved; done by the coordinator after this pass (not in this pass) | — |

Mechanical, with item 25: the literal `[^tr-…]` token in four vol8 apparatus intros (read by the checker as an unpaired anchor) reworded to "`tr-…` labels". Each touched chunk's `## Notes` carries a dated line citing its ruling.

Checks after: `build-content.mjs` 2,467 / 2,467; `validate-chunk.py vol8/*.md` 7 / 0 failed; `check-vol5-apparatus.py` vol5–vol8 all pass; `check-vol5-census.py` rosters agree; `polish-style-scan.py --volume 8` clean; `tsc --noEmit` clean. Nothing pushed; nothing deployed; no plate deleted; no `git stash`.

### ✅ OPUSC. I *DE TRIPLICI VIA* IS CLOSED (item 45, 2026-11-26).

Next: the *Soliloquium* (Opusc. II, pp. 28–67) mini-pilot and its own "which model, and go?" (ruling 17). Owed before the first Vol VIII deploy: ruling 20.
