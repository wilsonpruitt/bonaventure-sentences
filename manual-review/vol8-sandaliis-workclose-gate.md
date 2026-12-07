# Vol VIII — Opusc. XV *Epistola de sandaliis Apostolorum* WORK-CLOSE GATE (pp. 386–390; rulings 468–476) — DOCKET 477–488 AWAITS WILSON

**STATUS: RUN 2026-12-07 (Sonnet, read-only; ruling 468).** Nothing was applied: no chunk, Notes, registry row, tool, ledger file, plate, `VOL8_WORKS` flag, push, deploy, stash, deletion or memory file. The three-step ledger WAS re-run and **it changes git**: `index/authorities.tsv` gains **+35 rows, all `bon-sand`, no row removed, no other work moved** (the per-chunk pair never writes `authorities.tsv`; this is the ruling 282 effect). To keep the gate read-only the file was restored with `git checkout -- index/authorities.tsv` after the diff was saved (scratch copy `/private/tmp/claude-501/s/868124263538/scratchpad/authorities-35rows.patch`); committing it is item 480. `citations.tsv`, the QA report, `works.tsv` and the runover ledger did not move. **Scope:** `vol8/bon-sand.md` (pp. 386–390, ¶¶ 1–16, 50 entries, commit `2f58db52`), zero `[?]`.

**How to answer.** "Approve all" takes every ⭐ (items 486, 487, 488, the next work, push and deploy, carry no ⭐: each is Wilson's own OK, separately; the site is NOT git-connected, so a push never deploys, and one deploy per OK). Otherwise give the item number and option letter. Vol VIII rulings run 1–476 (`vol8-pilot-setup.md`), so this docket is numbered **477–488**. The J-list runs to J-44; this gate proposes J-45.

**Result in one paragraph.** Mechanically green and structurally exact: 50 entries (La 50 = En 50), page markers 386–390 identical in both languages, ¶ numerals 1–16 in order in both, 50 body anchors in text order = the 50 definitions, per-page counts 8/12/8/13/9 = `KNOWN_TOTALS_VOL8`. Rulings 470, 471, 473, 474, 476 are rendered as ruled. The footwear register holds at every site (no mixing). **Defects found: (D1) two false cross-reference edges to Vol XI p. 497 (Bollandist pagination); (D2) the worn-type class is under-recorded and silently normalised against the Opusc. XII/XIII rule: at least eight non-word sites at ≤ 2× on the plate are normalised, and the Notes' "not slips" paragraph contradicts rulings 204/399 and the Opusc. XIII practice; (D3) one false slip in the Notes (S3 `expo- / sitio.` is ordinary hyphenation of *expositio*); (D4) Notes housekeeping (counts, two unregistered footwear words, one under-read marginal, stale gate lines); (D5) two misfiled authority rows (`origen` p387-6, `plato` p389-3); and the `VOL8_WORKS` row is absent.** The sigla reading (Tabulae p. CXXI) is confirmed on the leaf.

## Verdicts

| # | Pass | Verdict |
|---|---|---|
| 1 | Build / structure / suite | PASS |
| 2 | Plate spot-checks (Latin, La notes, marginalia, digits) | PASS except the worn-type class (D2) and the S3 claim (D3) |
| 3 | Worn-type vs printed-slip line | **DEFECT D2**; consistent treatment proposed (478) |
| 4 | Apparatus, census, ledger totals | PASS |
| 5 | Register: 430, 443–449, 470–476; footwear (474) | PASS; two unregistered words (479) |
| 6 | Ruling 471 (numbered salutation, unnumbered *Quoniam*) | PASS |
| 7 | Latin kept as printed | PASS on the printed slips; FAIL on worn-type normalisation (D2) |
| 8 | One-translation-one-home, open corpus | PASS |
| 9 | Ledger three-step (ruling 282) | **CHANGES GIT** (+35 rows, 480); edges **D1**; authority rows **D5** |
| 10 | `VOL8_WORKS` row | ABSENT; proposed (483) |
| 11 | Sigla / Tabulae | CONFIRMED on the leaf |
| 12 | Plates | pp. 386–390 deletable AFTER 478 is applied; keep p-391 |

## PASS 1 — build and structure

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **79 chunks, 3,991 entries, all checks passed**; `bon-sand` 50 (La 50 = En 50); p. 386 **8** · 387 **12** · 388 **8** · 389 **13** · 390 **9** |
| `check-vol5-census.py` | vol8 **79 on disk, 79 in ledger; 236 runovers (209 gutter, 27 page; 71 chunks positive / 8 negative); "Rosters agree"** (the two new lines `p.387 n.8:gutter`, `p.388 n.6:gutter`; no new page-crossing) |
| `validate-chunk.py` | 1 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN (79 files) |
| `node site/scripts/build-content.mjs` | 36 books, 2,539 questions, 2,539 translated; `content.json`: book 36, `paragraphs` [1, 16], path `/sandaliis-apostolorum/text`, 50 apparatus |
| `cd site && npx tsc --noEmit` | exit 0 |
| `build-progress.mjs` | Tome VIII **385 / 676 pp.**; prints "WORK SLUG NOT IN THE VOL V/VI MAP: sandaliis-apostolorum" (item 483) |

**Own script.** Latin and English page markers `386…390` identical; ¶ numerals `1…16` in both; the 50 anchors in the Latin = in the English = the 50 definitions in order. The display stack's anchor is on the fourth line (`incesserunt discalceati`). Frontmatter as ruled (`division: 1`, `type: opusculum`, `paragraphs: "1-16"`, no `attribution`, `pdf_pages` 518–522). `index/works.tsv` row 37 `bon-sand sandaliis-apostolorum 36 8`.

**Ruling 471.** Latin and English both carry `1. Talis lector tali lectori spiritum intelligentiae sanioris.` / `1. Such a reader to such a reader, the spirit of a sounder understanding.` as numbered ¶ 1, then the *Quoniam* / "Since, according to the Apostle John" paragraph with NO numeral, then `2. Ait enim Chrysostomus` / `2. For Chrysostom says`; ¶¶ 1–16 total. Rulings 470 (title "Letter on the Sandals of the Apostles"; display stack "Or, That Christ and the Apostles and His Disciples / Went Unshod", anchor on the last line), 473 (sigla Notes paragraph) and 476 ("Here ends the Letter on the Sandals of the Apostles."; "Farewell in the Lord.") hold.

## PASS 2 — plate spot-checks (300 dpi leaves, crops at 1.6–9×)

| plate | read | result |
|---|---|---|
| p. 386 ¶ 1 (lines 1–5, right of salutation) | *Quoniam, secundum Apostolum Ioannem², Deus veritas est … cuius Christus specialiter auctor est* | agrees; `secundum` and `Deus` sound; *cuius* printed with a worn first *u* (class D2) |
| p. 386 ¶ 2 (right column) | *coepit enim facere et **doccre**, Actuum primo⁷* | the italic *docere* prints **`doccre`** (e with the eye filled, reads *c*); chunk normalises (D2) |
| p. 387 ¶ 6 / margin (p. 387 right) | *Calcea te caligas tuas* (the Vulgate's two words, so printed); margin `Textos Scri- / pturae expli- / cantur.` | agrees; **`Textos` confirmed at 8×** (S1); the *u* of *pturae* / *cantur* is the small bold type's box-shaped *u*, distinct from the round *o* of *Textos* |
| p. 388 margin | `Confirmator / imagiuibus.` | **`imagiuibus` confirmed at 6×** (S2: open-topped glyph, a turned *n*) |
| p. 388 n. 6 | `supra pag. 285, nota 5`; `Homil. 9. in Epist. ad Phil. n. 6` | **285 confirmed**, not 283 |
| p. 389 ¶ 10 (head) | *… patet ex **anctoritatibus** praedictis …* | **`anctoritatibus` confirmed at 6× and 9×** (the second glyph is an arched *n*, no cup) |
| p. 389 ¶ 10 | `hodiernum`, `superius`, `Marcus` | sound at ≤ 7× (the *u* is cupped, pixel-marginal in `superius`/`Marcus`) |
| p. 389 ¶ 11 | line 1 *per **gloriosnm** Christi*; line 3 *iuxta litteralem **intellectnm***; end of ¶ 11's first sentence *et **inxta** hunc **intellectnm*** | **`gloriosnm`, `intellectnm` (×2) and the second `inxta` confirmed at 1.7× and 7×**; the FIRST *iuxta* of ¶ 11 prints with a sound *u*; `suum`, `Spiritu`, `hunc` in the same lines are sound |
| p. 389 n. 4 (foot) | `Ili sunt enim pedes, quos lavit …`; and `non **habcbimus** partem` | **`Ili` confirmed** (S4); **`habcbimus`** (e printed as c) is a further site the Notes do not list |
| p. 389 left margins | `[H]ic verba / ad litteram / […]igenda.`; `[Ex]emplum / [F]rancisci.`; `ad argu- / […]entam.` (second line reads `eatam`/`entam` at 6×; the first letter clipped; intended *argumentum*, so *u* again printed as *a*) | the third marginal has two letters legible before *tam.*; the Notes' `[…]tam.` under-reads it (D4) |
| p. 390 left margin | `Alia expo- / sitio.` | agrees letter for letter; **not a slip** (D3) |
| p. 390 ¶ 16 | *Doceat ergo te **nnctio** veritatem*; `Sanctorum quam vulgarem facetiam populorum. Vale in Domino.` | **`nnctio` confirmed at 1.6×**; `Sanctornm` not decisive at 1.6× (the builder read it at 6–7×; left as the builder's reading); *Vale in Domino.* and the centred small-caps Explicit agree |
| Tabulae p. CXXI (PDF 127, 220 dpi) | **Pro opusculo XV: Cod. Monacensis (bibliotheca Universitatis) 15. Editiones. 1. Editio sine loco, probabiliter an. 1484. 2. Veneta an. 1504.** | agrees with the Notes' sigla paragraph exactly |

Rendered to the scratch directory only (nothing added to `raw/vision/`). Five further English-against-Latin reads (¶ 4 Eusebius, ¶ 6 the Papias etymology, ¶ 8 Luke 22 Gloss, ¶ 10 Plato / the Master, ¶ 15 Jerome) found no error. Two readings are choices, not defects: ¶ 11's *per se ad providentiam signis praecedentibus confirmationem meruit obtinere* ("deserved to obtain by himself, for providence, confirmation, signs going before") keeps the Latin's loose syntax (the ablative *signis* is instrumental: "confirmation by preceding signs"); and ¶ 7 *Nec videtur authenticum* is plain. No change proposed.

## PASS 3 — the worn-type vs. printed-slip line (**D2**)

**What the builder did.** Logged S1–S4 (`Textos`, `imagiuibus`, `expo-/sitio`, `Ili`) as printed slips KEPT in the Notes' marginalia and apparatus, but read `anctoritatibus`, `inxta`, `intellectnm`, `Sanctornm`, `nnctio`, `doccre` as "worn *u* / *e*" and transcribed the Latin **normalised**, declaring them "not slips" because "the wear is scattered over two pages."

**What the corpus already ruled.** The class is the same one the earlier works recorded as printed and *never normalised*:
- **Opusc. XII** (ruling 399; gate PASS 2): `qna` (a turned *u*, "no cup", 10×), italic `ct` for *et* (the eye filled), marginal `nnnm`, `Notandnm`: the gate found the chunk had **silently normalised** them and ruled "transcribed as printed", stating the intended reading in a "(so printed)" sentence. The Notes' sentence "none is silently normalised" was called false and replaced.
- **Opusc. XIII** (`bon-det-p1-q20-27`, Notes "⚖ Printed slips (transcribed as printed, never normalised)"): `aliornm`, `suot`, `Denm`, `quue`, `odinnt`, apparatus `clatio`, `divilem`, `eteemosyna`, marginalia `Notandom.`, `Primom.`, `Secuodom.`, `toales.`: the same *u*/*n*/*o*, *e*/*c* class, kept as printed, **cause never the test** (the Notes even say "perhaps a worn italic *t*").
- Regim (ruling 204): `conspcctu`, `Dolc`, `tc`, kept.

**Why the builder's line does not hold.** (1) Worn versus turned versus broken sorts cannot be told apart at 300 dpi and was never the criterion; the criterion is what the plate prints. (2) The wear is **sort-selective, not page-wide**, which is the signature of individual damaged types: in one line of ¶ 11 *gloriosnm* and *intellectnm* print an *n* while *suum*, *Spiritu*, *hunc*, *signis* print sound *u*; the first *iuxta* of ¶ 11 is sound and the second is `inxta`. (3) The class is not confined to pp. 389–390: *cuius* (p. 386 ¶ 1), `doccre` (p. 386 ¶ 2), `Textos` (p. 387). (4) The Notes' list is incomplete: **`gloriosnm` and `habcbimus` are not listed at all**, and the first sentence's claim to "pp. 389–390" understates it.

**Sites confirmed on the plate by this gate (non-words at ≤ 2×):** `anctoritatibus` (p. 389 ¶ 10), `gloriosnm` (¶ 11), `intellectnm` (¶ 11, twice), `inxta` (¶ 11, the second *iuxta*), `nnctio` (p. 390 ¶ 16), `doccre` (p. 386 ¶ 2, italic), `habcbimus` (p. 389 n. 4); and the builder's `Sanctornm` (p. 390 ¶ 16, not decisive at 1.6×). **Eight sites, five of them in the Latin body of ¶¶ 10–11 and 16.** This is a floor, not a count: only the places the builder named, plus what the gate's crops happened to cross, were examined; `cuius` (p. 386) and the pixel-marginal `superius` / `Marcus` (p. 389) are the borderline of the class.

**Proposed consistent treatment (item 478), the Opusc. XII/XIII rule:**
1. **Test:** a letter the plate prints as another letter so that the word is a non-word **at ≤ 2×** is transcribed as printed (`anctoritatibus`, `gloriosnm`, `intellectnm`, `inxta`, `nnctio`, `doccre`, `habcbimus`, and `Sanctornm` if it reads so at 6×) and listed in the Notes "(so printed)" with its intended reading, whatever the cause. A glyph that reads as the sound letter at ≤ 2× (`hodiernum`, `superius`, the first `iuxta`) is read as sound; no 6–9× hunt for pixel-marginal glyphs (the XII gate's S3 `cuiuscun?que` is the model for a genuinely undecidable one: say so, keep the sensible form).
2. **Bound:** one bounded Sonnet re-read of the Latin body, every La note and the marginalia of pp. 386–390 at ≤ 2×, against the chunk, listing every visible non-word of this class. It is the same job as the XII gate's printed-slips pass (≈ 0.05–0.08M, no API; five leaves, ten column crops, ten footer crops).
3. **Notes:** replace the "Worn *u* (not slips)" paragraph with a "(so printed)" list in the Opusc. XIII form; S1–S4 keep their letters but **S3 is dropped** (D3).
4. **English unchanged** (the English never carried the slips). **Ledger:** no `PRINTED_SLIPS` row is needed unless a *locus* digit is affected; none is.

**Cost of the alternative (b),** a declared wear-class convention ("a *u* printed as *n* is read *u*"): it would be a new convention against rulings 204/399 and the XIII chunk, it would normalise XIII's `aliornm`/`Denm`/`odinnt` retroactively by the same logic, and it hands the reader a Latin text that no longer says what the plate says. Not recommended.

## PASS 4 — register: rulings 430, 443–449, 474–475 (counted Latin → English)

**Footwear register (ruling 474), every site, Latin body vs English body, display stack included:**

| Latin | English | Latin sites | English sites | finding |
|---|---|---|---|---|
| *calceamentum / calceus / calceus* | **shoe(s)** | 36 | 36 | conform |
| *calceatus / calceari* (not *dis*-) | **shod** | 10 | 10 | conform |
| *discalceatus* | **unshod** | 3 (the display line, ¶ 1, ¶ 2) | 3 | conform |
| *nudis pedibus / vestigiis*, *nudis incedens pedibus*, *nuditas pedum* | **bare feet / barefoot / bare footsteps** | 10 (by ¶: 2·1, 3·2, 4·2, 5·2, 6·1, 11·1, 16·1) | 10 | conform; the Notes' per-¶ table has no barefoot column (D4) |
| *sandalium* | **sandal(s)** | 18 (the display line + 17) | 18 | conform; the Notes' "17" omits the display stack |
| *solea* | **sole(s)** | 8 | 8 | conform |
| *peron(es)* | **rustic boots** | 2 | 2 | conform |
| *caliga / caligula* | **boot(s)** | 11 | 11 | conform |

`Calcea te` (Acts 12:8, the imperative, 2 sites) is "Put on thy boots" in both places (the Vulgate's *caligas*). The Latin/Greek identification (¶ 6 "where the Latin interpreter says *boots*, the Greek says *sandals*"; ¶ 7 "*sandals* are boots") is carried as it stands. **Zero mixing:** no "buskin", "clog", "footwear", "slipper" for a registered word; the only English footwear words outside the table are the apparatus's, below. **Apparatus sites** (La vs En, note by note): the registered words agree at every site read (p. 387 nn. 4, 8, 9, 10; p. 388 nn. 2, 4, 6, 7; p. 389 nn. 3, 5, 12; p. 390 n. 8); Isidore's *rustica calceamenta* is "rustic shoes" (the literal *calceamentum* → shoe, kept distinct from *perones* → "rustic boots", which is the register working as ruled, not a mix); *calcei* → shoes; *excalceatis* → "unshod" (a second Latin word onto one English word, allowed).

**Two unregistered footwear words** (p. 388 n. 2, Isidore): *socci* → "slippers" (*socci non ligantur, sed tantum intromittuntur*), *sculponeae* → kept in Latin italic ("rustic shoes" is its gloss). Neither is in ruling 474's table; item 479 records them.

**Other rows (rulings 359, 360, 365–374, 395, 403, 430, 443–449, 458, 475):** *magister* → master (the *magister in Historia* "the Master in the *Historia*", with p. 388 n. 2's Comestor identification), *magistrale* "magisterial", *doctor* kept apart, *sectator* "follower", *intelligentia* "understanding", *peritia / prudentia* "learning / prudence", *pelles mortuae* "dead skins", *unctio* "unction", *margarita* "pearl", *apostolici* "apostolic", *lapides clamant* "the stones cry out", *Vale in Domino* "Farewell in the Lord", Douay for Scripture adjusted to Quaracchi. `proprietas` / `dominium` / `abditi loci`: not in this work. Direct address "thou/thee/thy" as Opusc. XII. All conform.

## PASS 5 — apparatus, census, ledger totals

The 50 entries and per-page counts as in Pass 1. Greek kept as printed (σανδάλια, ὑποδημάτων, ὑποδεδέσθαι, δεδέσθαι, κονίποδας). Two gutter runovers (p. 387 n. 8, p. 388 n. 6), no page-crossing runover. The Notes' marginalia count of 25 equals the scouting sheet's; the p. 389 left clipped marginals read `[H]ic verba / ad litteram / […]igenda.` and `[Ex]emplum / [F]rancisci.` on the plate (agree), the third see D4.

## PASS 6 — one translation, one home; open corpus

Grep of `~/open-corpus`, `~/patrologia` and the Press repos for the title or *Epistola de sandaliis*: no other host. The only address will be `bonaventure.wrootpress.com/sandaliis-apostolorum/text`. `robots.txt` is generic (all crawlers, the licence statement); `license_source` Public Domain Mark 1.0, `license_translation` / `license_apparatus` CC BY-NC 4.0 by the chunk records; no attribution label, so the export record carries `author: "St. Bonaventure"` and no `author_note`. Nothing to change.

## PASS 7 — ledger three-step (ruling 282), re-run

`build-citations.py` (python3.11) → `build-authorities.py` → `build-index-json.py`: "printed slips (r.57 C2): 41 annotated, 0 stale". **`git status`: `M index/authorities.tsv` only** (+35 `bon-sand` rows, 0 removed). `index/citations.tsv` did not move: the work's 76 rows were already committed by the per-chunk pair.

**D1 — two false cross-reference edges.** `bon-sand` contributes 25 `crossref` rows. Every `supra pag. 275 / 285 / 293 / 306 / 307` binds correctly to the Apologia chunks (`bon-apol-c7-a`, `c7-b`, `c8`, `c10`), the self-references to `bon-sand` (p. 388 nn. 3, 5; p. 389 nn. 2, 3) are right, and `tom. VII. pag. 244, nota 2` (p. 386 n. 8) correctly binds `bon-luc-c9-v46-56` (p. 244 n. 2 there does discuss Martial), so J-44's worry did not fire. But **two edges are false**, to the unbuilt Vol XI:

| note | printed | wrongly bound to |
|---|---|---|
| p. 387 n. 1 | `Bolland. tom. XI. 25 Octobris, pag. 497 seqq.` (the *Acta Sanctorum* life of Fronto) | `tom11:p497` (forward) |
| p. 387 n. 4 | `[cfr. nota praecedens cum Glossa ibid. allegata]` (the *ibid.* points to the Gloss of n. 3, not to a page) | `tom11:p497` (coordinate-ibid. inheriting the Bollandist page) |

These would show as spurious forward edges to Vol XI. It is the J-44 class (outside-work page numbers) plus a cross-note `ibid.`; the XIV gate retired the same shape with `CROSSREF_SLIPS` (ruling 453). The one `unresolvable` is p. 388 n. 2 `loc. cit.` (J-42, fine).

**D5 — two misfiled authority rows** (from the 35 new `authorities.tsv` rows): `bon-sand p387-6 origen … Cap. 3.` (the note's locus is Eusebius, *Hist. eccl.* VI c. 3, whose chapter is titled *De laudibus Origenis*; the body-join took *Origenis*) and `bon-sand p389-3 plato … Cap. 50.` (the locus is Peter Comestor, *Historia scholastica* c. 50; the body-join took *Plato* from the sentence before). The other 33 rows read correctly (Jerome *epist.* 22 / 123 / 125 and *contra Iovinianum*, Augustine *contra Faustum* XXII c. 77 and *De consensu* II c. 30, Isidore *Etymologiae* XIX c. 34, the Glosses, Bede *in Marcum*, Gregory *Moralia*). The resolver cannot be told these are not Origen/Plato; the remedy is a J-item, as for the earlier misfilings (`authority:Magister`); nothing is built.

## THE DOCKET: items 477–488 (each answerable in one word; ⭐ = recommendation)

### A. Defects (477–479)

**477. D1: retire the two false Bollandist edges.** Add two `CROSSREF_SLIPS` entries to `tools/build-citations.py` keyed `(chunk, section, raw_text)`: `("bon-sand", "apparatus:p387-1", "pag. 497", …)` and `("bon-sand", "apparatus:p387-4", "ibid.", …)`, reasons "cites the Bollandists' *Acta Sanctorum* tom. XI (an outside work); the scanner read the page as a page of this edition and filed it to `tom11:p497`; NOT a printed slip, a wrong `page` edge retired (bon-sand; J-44 class)" and "the *ibid.* means the Gloss of n. 3 (`nota praecedens`), not the Bollandist page; wrong coordinate-ibid. edge retired". Then the three-step ledger, commit `citations.tsv`, QA report and `authorities.tsv` (item 480). *Options:* (a) add the two entries; (b) leave. ⭐ **(a).**

**478. D2: printed non-words transcribed as printed, the Opusc. XII/XIII rule (Pass 3).** (1) Apply the ≤ 2× test; the eight confirmed sites (`anctoritatibus`, `gloriosnm`, `intellectnm` ×2, `inxta`, `nnctio`, `doccre`, `habcbimus`; `Sanctornm` only if it reads so at 6×) go into the Latin body / La note as printed. (2) One bounded Sonnet re-read of pp. 386–390 (Latin body, 50 La notes, 25 marginalia) at ≤ 2× for the rest of the class (≈ 0.05–0.08M, needs the plates: so item 484 waits). (3) Notes: replace the "Worn *u* (not slips)" paragraph with a "(so printed)" list with intended readings. (4) English and ledger unchanged. Then `validate-chunk`, the apparatus and census checks, `build-content`, `tsc`. *Options:* (a) as above; (b) a declared wear-class convention (normalise, record as a class; not recommended); (c) keep as built. ⭐ **(a).**

**479. D3 + D4: Notes housekeeping (Notes only; no English or Latin change beyond item 478).** (1) Drop **S3** `expo- / sitio.` from the slips list and from the marginalia's "so printed" tag: the plate reads *expo-sitio* = *expositio* hyphenated, nothing to record. (2) Footwear counts: add the display stack (*sandal* 18, *unshod* 3) and a **barefoot** column (10 sites; per-¶ 2·1, 3·2, 4·2, 5·2, 6·1, 11·1, 16·1). (3) Register paragraph gains the two apparatus words: *soccus* → "slipper", *sculponea* kept in Latin italic (p. 388 n. 2; the two are Isidore's). (4) Marginalia: p. 389 left third line `ad argu- / […]entam.` reading re-read once at the apply and the ellipsis narrowed to what is legible (two letters before *tam.* are legible). (5) Cross-references paragraph adds the Bollandist `pag. 497` (outside work) and the `ibid.` of p. 387 n. 4. (6) "For the gate" and "Registry" paragraphs: "`VOL8_WORKS` is NOT flipped" → "added at the gate (item 483)"; "citation QA" → "closed at the gate". (7) The sigla paragraph is confirmed by Tabulae p. CXXI (no change). *Options:* (a) apply; (b) leave. ⭐ **(a).**

### B. Ledger, ratifications (480–482)

**480. Commit `index/authorities.tsv` (+35 `bon-sand` rows).** The per-chunk pair never writes it (ruling 282). After 477's ledger re-run, commit it together with `citations.tsv` and the QA report. *Options:* (a) commit; (b) leave out. ⭐ **(a).**

**481. J-45 recorded, nothing built.** Authority misfiles by body-join from a neighbouring author name: `bon-sand p387-6 origen` (Eusebius VI c. 3 under the chapter title *De laudibus Origenis*) and `p389-3 plato` (Comestor, *Historia scholastica* c. 50). Test cases only, in the J-list beside J-44 (`vol8-apologia-pauperum-gate.md`). *Options:* (a) record; (b) build a fix now. ⭐ **(a).**

**482. Register ratified as built, with 479's two rows.** Footwear rows (ruling 474: shoe / shod / unshod / barefoot / sandal / sole / rustic boots / boot, no mixing, zero deviation at 36 / 10 / 3 / 10 / 18 / 8 / 2 / 11 sites), the ruling 475 rows, plus *socci* "slippers" and *sculponeae* kept. **Binding on Opusc. XVI** (which treats the same verses in c. 2 n. 16 ff.). *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

### C. Registry, plates, close (483–485)

**483. `VOL8_WORKS`: add the `sandaliis-apostolorum` row, `complete: true`; Classis II stays incomplete.** `site/scripts/build-progress.mjs` ends at the `quare-fratres-minores` row (l. 227): `{ slug: "sandaliis-apostolorum", title: "Letter on the Sandals of the Apostles", first: 386, last: 390, complete: true, classis: CLASSIS_II }, // Vol VIII rulings 468-476; complete: true at the work-close gate (item 483, 2026-12-07)`. Then `node scripts/build-progress.mjs` (warning gone, Tome VIII 385 / 676) and a full build checked in `site/out/` before any deploy. *Options:* (a) add with `complete: true`; (b) `complete: false`. ⭐ **(a).**

**484. Plate cleanup: delete pp. 386–390, KEEP p-391.** Exactly five files, 13 MB, gitignored and regenerable (`extract-pages.py`, PDF = printed + 132):
```
raw/vision/vol8/p-386.png   (1.8 MB)
raw/vision/vol8/p-387.png   (2.4 MB)
raw/vision/vol8/p-388.png   (2.5 MB)
raw/vision/vol8/p-389.png   (2.3 MB)
raw/vision/vol8/p-390.png   (1.9 MB)
```
**Keep `p-391.png`** (200 dpi, 1.3 MB; Opusc. XVI starts there; re-pull at 300 dpi in XVI's scouting). Wilson runs it by hand, **after items 477–479 are applied** (478's re-read needs the plates):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-38{6..9}.png ~/bonaventure-sentences/raw/vision/vol8/p-390.png | wc -l   # expect 5
rm ~/bonaventure-sentences/raw/vision/vol8/p-38{6..9}.png ~/bonaventure-sentences/raw/vision/vol8/p-390.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-391.png                                                                # expect 1
```
(The older, unrelated plates p-001/002, p-028 … p-233, p-330, p-580–583, p-678/679, p-758 and `plate-lignum-vitae.png` are not touched.) *Options:* (a) delete after the apply; (b) keep all. ⭐ **(a).**

**485. Close Opusc. XV on the record.** ⭐ **Close once 477–484 are ruled and applied.** The apply is small: tool 477 → three-step ledger → diff (only `citations.tsv`, the QA report and `authorities.tsv` should move); chunk 478 + 479 (Latin body, La notes, Notes); code 483 + a site build; plates 484; then the suite (apparatus, census, `validate-chunk`, `build-content`, `tsc`, `build-progress`). *Options:* (a) close after the apply; (b) hold. ⭐ **(a).**

### D. Next work, push, deploy (486–488: Wilson's own OK each, no ⭐)

**486. Opusc. XVI (*Expositio super Regulam FF. Minorum*, pp. 391–437): which model, and go?** No ⭐. It is a long work (47 pp.; the Tabulae, p. CXXI, give **seven codices A–G and two editions, 1. Brixiensis an. 1502, 2. Veneta an. 1504**, so the sigla differ from XIV's and XV's again) and needs its own mini-pilot first: a scouting sheet (Sonnet) with the manifest and decisions before any chunk is built. Rough burn, at the corpus rate of ≈ 0.075–0.09M per printed page: **≈ 3.5–4.5M for the whole work, to be restated in the scouting sheet** (hard stop 6: this is a volume run; state the figure and ask). The footwear register (item 482) binds its c. 2 n. 16 ff. *Options:* Sonnet go / hold / other model.

**487. ⛔ READY TO PUSH: Wilson's own OK, no ⭐; separate from 488.** Branch `master`; `git rev-list --count origin/master..master` = **6 unpushed commits** before this gate's two (**8 after them**): `cb54cc33` (rulings 465–467), `81ca567e`, `ae32c268`, `70eaeaf1`, `2f58db52`, `666d865b`, plus this gate's two. Merging is not deploying and a push never deploys this site. `git push origin master` is a protected action; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* push / not yet.

**488. ⛔ READY TO DEPLOY: Wilson's own OK, no ⭐; separate from 487; one deploy per OK; this site is NOT git-connected.** Opusc. XII–XIV deployed today (`dpl_CnYY5h5P…`, 2026-12-07); Opusc. XV is not live. At five pages it can ride with Opusc. XVI's close (the one-or-two-deploys-per-day habit) rather than deploy alone. If deployed after 477–483 are applied, the build carries the corrected edges, the `(so printed)` Latin, the Notes and the `complete: true` row. Sequence (from `site/` for the two `vercel` commands; `--scope wilson-pruitts-projects` on "Not authorized"):
```
python3.11 tools/build-citations.py
python3 tools/build-authorities.py
python3.11 tools/build-index-json.py
cd site
node scripts/build-content.mjs
npx vercel build --prod
npx vercel deploy --prod --prebuilt --archive=tgz
```
Verify by served content (`/sandaliis-apostolorum/text` shows the display stack and ¶ 1 salutation; `/tome/8` lists the work; `/progress` Tome VIII 385), never by re-running the deploy; `npx vercel ls` first if output is cut off. *Options:* deploy now / ride with XVI / not yet.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. The defects are listed, not fixed. The ledger trio moved `index/authorities.tsv` (+35 rows); the file was restored to HEAD to keep the gate read-only (item 480 commits it). `site/src/data/*` (gitignored) was regenerated in place.

## SUITE AT THE GATE (2026-12-07)

Apparatus vol8 79 chunks / 3,991 entries · census 79 / 79, 236 runovers, "Rosters agree" · `validate-chunk` 1 / 0 failed · live `[?]` none · polish-style CLEAN (79) · `build-content` 36 books, 2,539 / 2,539 · `tsc` 0 · `build-progress` warns only for the absent row (Tome VIII 385 / 676) · ledger three-step: `authorities.tsv` +35 (restored).


## APPLIED STATUS (2026-12-07, after Wilson's "approve all" = items 477-483 and 485 as their star recommendations)

| Item | Status |
|---|---|
| 477 D1 | APPLIED: two `CROSSREF_SLIPS` entries; ledger re-run: slips 41 -> 43 annotated, 0 stale; `citations.tsv` (2 rows) + QA report moved |
| 478 D2 | APPLIED: nine worn-type forms as printed (`anctoritatibus`, `gloriosnm`, `intellectnm` x2, `inxta`, `nnctio`, `doccre`, `habcbimus`, `Sanctornm`); Notes "(so printed)" list; bounded re-read of pp. 386-390 at <=2x found no further decisive non-word (six pixel-marginal sites listed as undecidable, read sound); English unchanged |
| 479 D3 + D4 | APPLIED: S3 dropped; counts (display stack, barefoot 10); *socci* / *sculponeae*; `[...]entam.`; Bollandist + `ibid.` in cross-references; gate / registry lines closed |
| 480 authorities | APPLIED: `index/authorities.tsv` +35 `bon-sand` rows committed |
| 481 J-45 | RECORDED in `vol8-apologia-pauperum-gate.md`; nothing built |
| 482 register | RATIFIED as built, with *socci* / *sculponeae*; binding on Opusc. XVI |
| 483 VOL8_WORKS | APPLIED: row added, `complete: true` |
| 484 plates | APPROVED; deletion carried out separately (not in this apply) |
| 485 close | CLOSED 2026-12-07 |
| 486 Opusc. XVI model / go | NOT approved, unanswered |
| 487 push / 488 deploy | NOT approved, unanswered |
