# Vol VIII — Opusc. III *Lignum vitae* WORK-CLOSE GATE (ruling 76) — DOCKET OPEN FOR WILSON

**STATUS: PASSES 1–4 RUN 2026-11-27; DOCKET ITEMS 89–105 AWAIT WILSON.** Nothing in the text was changed on judgment; one English italic was removed as a zero-judgment fix (§ MECHANICAL FIXES). The gate regenerated the ledger files. Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the 5 chunks of pp. 68–87** — `bon-lv-prol` (68–70, Prol. ¶¶ 1–6, + the tree plate, PDF 199) · `bon-lv-m1` (71–75, ¶¶ 1–16) · `bon-lv-m2` (75–80, ¶¶ 17–32) · `bon-lv-m3` (80–86, ¶¶ 33–49) · `bon-lv-add` (86–87, the Additamentum) — **183 numbered apparatus entries (13 + 48 + 61 + 58 + 3) + 4 translator's notes** (`tr-lignum`, `tr-corrigenda-p72`, `tr-lumen`, `tr-editors`), zero `[?]`; and the site code added for this work: the `adauctum` attribution value (`9bae7bc`), `WORKS["lignum-vitae"]` with its `plate` and `PlateFigure` + the verse line-break fix (`aff924d`), the `Myst. N` / unnumbered-`Additamentum` title branches.

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–88 (`vol8-pilot-setup.md`); this docket is numbered **89–105**.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `node site/scripts/build-content.mjs` | **24 books, 2,482 / 2,482 translated** (+5 chunks, +1 book against the *Soliloquium* close) |
| `validate-chunk.py vol8/bon-lv-*.md` (each) | **5 checked, 0 failed** |
| `check-live-flags.py vol8` | 22 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN** (22 files) |
| `check-vol5-apparatus.py --volume vol8` | **22 chunks, 804 entries, all checks passed** (621 + *Lignum vitae* 183); every page 68–86 and `86a` `ok` |
| `check-vol5-census.py` | vol8 **22 / 22 in ledger; 65 runovers (56 gutter, 9 page); 21 positive / 1 negative; "Rosters agree"** — the *Lignum vitae*'s share: **14, all gutter, all 5 chunks positive** |
| `cd site && npx tsc --noEmit` | **clean** (exit 0) |

### Marker pairing, ¶ sequences, display lines (gate script, every chunk)

- **Every numbered def has exactly one Latin and one English marker, same order in both languages, no duplicate, no orphan; every def carries `**La.**` + `**En.**`.** The four `tr-` markers stand in the English only, each with its def.
- **¶ numerals, Latin = English = frontmatter `paragraphs:`** — prol **1–6** · m1 **1–16** · m2 **17–32** · m3 **33–49** (the tractatus 1–49 contiguous across the three mysteria) · add none (no `paragraphs:`, correctly: nothing in it is numbered). Page comments identical in both languages and equal to `printed_pages:` in all five.
- **Paragraph blocks Latin = English** in every chunk (43 · 51 · 51 · 45 · 27), so every unnumbered hortatory continuation stands as its own paragraph in both languages; **headings Latin = English** (20 · 5 · 5 · 7 · 3, same levels); **italic display versicles 16 / 16** in each mysterium (¶ 49 under its `####` *Oratio* heading).
- **Every anchor on a display line the scouting named is there, in both languages:** p. 71 n. 1 (Fructus I heading) · versicles p. 71 n. 8, p. 72 n. 4, p. 73 n. 2, p. 74 n. 3, p. 82 n. 2, p. 83 n. 1, p. 84 n. 8 · p. 70 n. 1 on the table's last verse · p86a-1 on `Additamentum`.

### Per-page note runs (built files) — every run contiguous, no id in two chunks

p. 68 1–5 · 69 1–7 · 70 1 (prol) · 71 1–10 · 72 1–12 · 73 1–11 · 74 1–11 · **75 1–4 (m1) + 5–13 (m2)** · 76 1–10 · 77 1–10 · 78 1–13 · 79 1–9 · **80 1–10 (all m2)** · 81 1–10 · 82 1–9 · 83 1–10 · 84 1–12 · 85 1–13 · **86 1–4 (m3) + 86a 1–3 (add)** · 87 none. **13 + 48 + 61 + 58 + 3 = 183**, the scouting's plate count exactly.

### Boundaries — both sides of every hand-off agree (re-derived from the built files and both chunks' Notes)

| seam | outgoing / incoming (by body anchor) | both chunks' Notes |
|---|---|---|
| p. 70 → 71 | prol n. 1 (*finis optatus*¹, the table) / m1 opens p. 71 n. 1 (Fructus I heading) | ✓ leaf edge, **none** forwarded |
| p. 75 | m1 nn. 1–4 (¶ 16, n. 4 *Deus*⁴ Ps. 41:2) / m2 nn. 5–13 (n. 5 ¶ 17 *Iesu*⁵) | ✓ **4 / 9**; `DE MYSTERIO PASSIONIS.` and Fructus V unanchored in both |
| p. 80 | m2 nn. 1–10 (n. 10 ¶ 32 *illud*¹⁰) / m3 none (opens p. 81 n. 1) | ✓ **10 / 0** — ¶ 33's three lines stand on the leaf unanchored; the anchor decides, not the body |
| p. 86 | m3 main register nn. 1–4 (¶ 49) / add second register p86a 1–3 | ✓ **4 + 3, split by register**; ids `p86-N` / `p86a-N` (ruling 26) |
| p. 87 → 88 | work end; no register on p. 87; p. 88 opens Opusc. IV | ✓ |

**Four of four seams as the scouting mapped, each re-derived by both builders on the plate.** No in-flight correction this time.

### Runover ledger rows = the chunks' Notes, row for row

`bon-lv-prol` p.69 n.7, p.70 n.1 · `m1` p.71 n.3, p.72 n.7, p.73 n.6 · `m2` p.75 n.7, p.77 n.5, p.78 n.9, p.80 n.4 · `m3` p.81 n.5, p.82 n.3, p.84 n.6, p.86 n.4 · `add` p.86 add n.1 — **all gutter**. All five `vol8-runover-ledger.tsv` lines (40–44) match exactly. **No page-crossing runover in the work**, as the scouting found on all 20 leaves.

### `KNOWN_TOTALS_VOL8` = the plate counts

`tools/check-vol5-apparatus.py` rows 68–86 and `"86a"` read **5 · 7 · 1 · 10 · 12 · 11 · 11 · 13 · 10 · 10 · 13 · 9 · 10 · 10 · 9 · 10 · 12 · 13 · 4 · 3** — identical to the scouting's leaf-by-leaf count and to the built files; each row carries its builder's plate-count comment.

### Registry

`WORKS["lignum-vitae"]` (book 24, tome 8, initial `C`, `divisionLabel: "Mysteria and Additamentum"`) carries divisions **0 "Prologus" · 1 "De mysterio originis" · 2 "De mysterio passionis" · 3 "De mysterio glorificationis" · 4 "Additamentum"**, each with its in-place reading comment; `WORK_FACTS` "The Tree of Life" / "Mystical treatise"; `buildWorkChunkTitle` returns `Myst. N` for 1–3, "Additamentum" for the unnumbered division 4 (`UNNUMBERED_ADDITAMENTUM`); `CHUNK_ATTRIBUTIONS` admits `adauctum`, wired through `ChunkAttribution`, `attribution-status.tsx` (status, tag, JSON-LD, Cite), the export's `author_note` and the README sentence. **The verse fix** (`text-reader.tsx`): a blockquote renders one line per verse only when its lines end in a Markdown hard break; a corpus grep finds exactly three such files (`bon-lv-prol` 90 lines, `bon-lv-add` 120, `bon-thren-c3-v19-42` 2 — the Threni couplet, also verse), so no Conclusio or apparatus intro changes.

## PASS 2 — register census: **COUNTED, NOT SAMPLED** (items 89–98)

Method: the *Soliloquium* gate's per-segment instrument (`gate`-session script, not committed): each body paragraph of the Latin against the same paragraph of the English (the two languages have equal paragraph counts in all five chunks, Pass 1), each apparatus def's **La.** against its **En.**, the four `tr-` notes counted on the English side only; markers, page comments and line-end hyphens stripped; every lemma family below counted Latin → English over all five chunks, every mismatched segment listed and read by eye. Counts are body + apparatus. ⚠ The English apparatus quotes Latin lemmas in italics, so an English count can run high by the quoted Latin (e.g. "suav-" ×7 in the English is 1 rendering + 6 quoted lemmas); every such surplus was read.

**The ratified corpus rules and the Opusc. I / II rows: all conform (item 97).**

| rule | Latin | English | finding |
|---|---|---|---|
| *pietas* → piety (ruling 10) | 18 | piety 18 | conform, Fructus IV title and the tender-mercy sites (¶¶ 14, 19, 27, 32) included; no "godliness", no "mercy" for *pietas* |
| *pius / pie / piissimus* → pious / piously / most pious (ruling 57) | 15 | pious 15 | conform (¶ 18 *pius pastor*, ¶ 13 *piissimi pastoris*, ¶ 22 *O verax et pie Iesu*, ¶ 34 *piis*) |
| *impius / impie / impietas* → impious / impiously / impiety | 18 | 18 | conform, incl. I Petr. 4:18 in ¶ 42 "the impious" against the Douay's "ungodly" (ruling 57's logic) |
| *benignus / benignitas* → kind / kindness | 5 | 5 | conform; "kind" never stands for *pius* (the other six "kind"s are "mankind", "of what kind", "kindled") |
| *intellectus* → understanding | 6 | understanding 6, **"intellect" 0** | conform; Prol. ¶ 1's triad with *intellectus* "memory … understanding … will"; ¶ 46 *in intellectibus angelicis* "understandings" (no doctrine named, the narrow exception not reached); ¶ 49 *donum intellectus* |
| *intelligentia* → intelligence (ruling 53) | 4 | intelligence 4 | conform |
| *lux* → light / *lumen* → "lumen" (ruling 86) | *lux* 17 / *lumen* 9 | light 17 / "lumen(s)" 8 + "the Father of lights" 1 | conform; ruling 86 applied at ¶ 47 (Ps. 35:10 "in thy lumen we shall see lumen", *lux omne lumen illuminans* "light illuminating every lumen"), one `tr-lumen`; ¶ 46 *luminum* "lumens"; ¶ 23 / p. 83 n. 5 "bring to light" is *illuminabit* (I Cor. 4:5, Douay), not *lux* |
| *Pater luminum* → "the Father of lights" (rulings 54, 66) | 1 | 1 | conform (¶ 47, Iac. 1:17) |
| *caritas* → charity | 8 | 8 | conform |
| *dilectio* → dilection | 3 | 3 | conform |
| *affectus / affectio* → affection | 16 | 16 | conform (¶ 39's dative *affectui* included) |
| *suavitas* beside *dulcedo* in one sentence → "suave / suavity" (ruling 58), alone → "sweet(ness)" (ruling 34) | *suav-* 21 / *dulc-* 28 | **"suavity" 1** (Prol. ¶ 4 *saporem suavitatis … dulcemque nativitatem*, the one same-sentence pair, as the scouting found) · "sweet(ness)" at the other 20 | conform at 21 of 21; every other sentence checked: no second pair |
| *iucundus* → pleasant (ruling 59) | 1 | 1 | conform (¶ 16 *recubitum iucundum*) |
| *charismata* → gifts (ruling 62) / ¶ 40 → "the gifts of the charisms" (ruling 85) | 3 | gifts 2 · "charisms" 1 | conform (Prol. ¶ 4; p. 82 n. 6; ¶ 40) |
| *sponsus* → the Bridegroom (Christ) / *sponsa* → the bride (ruling 63) | 14 / 9 | **Bridegroom 9 · bridegroom 4 · spouse 1** / bride 9 (+ "bride chamber", Ps. 18:6 *thalamo*) | conform: lower case by sense at Ps. 18:6 (¶ 4 simile), Matth. 25:10 (¶ 44, the parable, the *Soliloquium* Matt. 25:6 precedent), Isai. 61:10 (p. 82 n. 3) and p. 82 n. 9; **¶ 4 *Ioseph, Virginis sponsus* "the spouse of the Virgin"** (not Christ; item 96); p. 82 n. 9 *amicis sponsi* "friends of the bridegroom" and p. 83 n. 4 *amicus Sponsi* "friend of the Bridegroom" follow Quaracchi's own case |
| *inebriare / ebrietas* (ruling 63) | 6 | 6 + 3 quoted lemmas | conform |
| *iubilus / iubilare* (ruling 63) | 4 | 4 | conform |
| *quies / requies / requiescere / quietus* → rest / quiet | 6 | rest 5 · quiet 1 | conform (¶ 14 Lam. 2:18; ¶ 34 *sacrae quietis*; ¶ 44 Isai. 32:18; ¶ 49 *requievit*); ¶ 4 Wis. 18:14 *quietum silentium* "quiet silence" |
| *vacare / vacatio* | **0** | — | absent from the work; no `tr-vacare` (positive zero) |
| *contuitus* → contuition (*scientia Christi* ruling 3) | 1 + 1 variant | 1 + 1 | conform (¶ 49 "contuitions"; p. 71 n. 2's variant *contuitu*) |
| *delectatio / delectamentum* → delight (ruling 40) | 3 | 3 | conform (Wis. 16:20 at Prol. ¶ 3 and ¶ 16 worded alike) |
| *radius* → ray (ruling 27) | 7 | 6 (+1 elided, p. 85 n. 3) | conform |
| *virtus* by sense (Vol VII ruling 47) | — | "power" / "virtue" / "strength" | conform at every site the builders listed (I Cor. 1:24 "power" ¶¶ 1, 34; Fructus III "Virtue") |

**Ruling 87's provisional rows (item 89) — every one counted.**

| row | Latin | English | finding |
|---|---|---|---|
| ***lignum*** → tree, *lignum crucis* "the tree of the cross" (ruling 84) | 19 | tree 19, **"wood" 0** (the two "wood"s are inside `tr-lignum`) | conform; one `tr-lignum` (Prol. ¶ 3) |
| ***arbor*** → tree | 8 (Prol. 6, m1 1 Latin book title *Arbor vitae crucifixae* kept, add 1) | tree 7 | **the collision** — item 90 |
| tree parts: *radix / stipes / ramus / ramusculus / frondes / folium / flos / fructus / sapor* | *stipes* 4 | **trunk 4** (Prol. ¶ 3; ¶ 28 *stipiti crucis affixam*; p. 79 n. 1; add) | one-to-one at every site; *stipes crucis* "trunk of the cross" — item 91 |
| *versiculus / versus* → verse, *stropha* → strophe | 30 / 14 | verse 30, **"versicle" 0** / strophe 14 | conform; p86a-2 keeps the Latin words because the note is about them |
| *decor* → comeliness / *pulcritudo* → beauty | 20 / 4 | comeliness 19 (+ *decoratum* "adorned", p. 82 n. 3) / beauty 4 | conform; **held apart in one sentence at ¶ 44** (*omni pulcritudine electorum … omni decore ornatus*) |
| *speciosus / pulcher / formosus* (not in the row) | 4 / 2 / 4 | "beautiful" 6 (Douay) / "lovely" 4 | ¶ 35 sets *pulcherrimus*, *pulcritudinem*, *speciosior* (Sap. 7:29) and *decor* in one paragraph — item 92 |
| *fons* → fount / *fontalis* → fontal | 20 / 5 | fount 19 · **"fountains" 1** / fontal 5 | the Douay test — item 94 |
| *devotio / devotus* → devotion / devout(ed) | 23 | 23 | conform (*anima Christo devota* "the soul devoted to Christ" ×4) |
| *compassio* / *compunctio* | 11 / 3 | 11 / 3 | conform; ¶ 21 pairs them, ¶ 29 sets them in one series with *pietate*, all three held apart |
| *meditatio*, *contemplatio*, *mysterium*, the Fructus and mystery titles | — | as tabled | conform; the four versicle sets of each mysterium agree word for word with the `bon-lv-prol` table and the tree plate transcription |
| ***excessus*** — ¶ 16 *mirus emicuit dilectionis excessus* → "excess of dilection" | 1 body + 2 apparatus | excess 1 · "departure" 1 (p. 79 n. 3, Threni) · "excessive" 1 (p. 80 n. 7) | measure sense; **no mental *excessus* anywhere in the work**, so ruling-67 "transport" is never engaged — item 93 |
| *ecstasis* → ecstasy, *sopor* → slumber | 1 | 1 | conform (¶ 12) |
| *ratio* exemplar → "accounts" (ruling 41) | ¶ 46 *viventibus plena rationibus et aeternis* | "full of living and eternal accounts" | item 95; the other five *ratio* sites (faith to *reason*, *ratione* "by reason of" ×3, *ratio* of an omission) are not the exemplar sense |

**New words outside every table (logged by the builders, read here; item 96):** *formositas / formosus* "loveliness / lovely" (4 / 4, kept off *pulcritudo*) · *virtuositas* "potency" · *amoenitas* "charm" (kept off *iucunditas*) · *morose* "lingeringly" · *claritas* "brightness" (8 / 8, kept off *lux*) · *miseratio* "mercy" (7, kept off *compassio*) · *frutex* "shrub" · *planctus* "lamentation" (add, kept off *fletus* "weeping") · *Ioseph … sponsus* "spouse".

## PASS 3 — plate re-reads: **EVERY LOGGED SLIP CONFIRMED AS PRINTED; EVERY READ-THROUGH CONFIRMED AS THE BUILDERS DESCRIBE IT; THE p. 72 CORRIGENDA ROW CONFIRMED AND APPLIED; 18 SAMPLED NOTE GROUPS ALL AGREE**

Read on `raw/vision/vol8/p-NNN.png` (300 dpi, 2130 × 3317). Each site was located through the PDF text layer's word boxes (`pdftotext -bbox`, page = printed + 132; p. 68 + 130) and cropped with PIL at 1–6× in the session scratchpad; no image over ~1 MB sent, no full leaf read.

### Quaracchi slips the builders transcribed as printed

| site | chunk | plate |
|---|---|---|
| ¶ 39 *Septem quoqne* (turned *u*) | m3 | **quoqne** ✓ |
| ¶ 46 *per totnm regnum* (turned *u*) | m3 | **totnm** ✓ |
| p. 82 n. 7 *vide Act. 1, 1-4.* (for 2:1–4) | m3 | **Act. 1, 1-4.** ✓ (both *1*s carry the fount's flag, as in *Act. 1, 9* two lines away) |
| p. 74 n. 6 *Luc. 7. 37* (full stop for comma) | m1 | **7. 37;** ✓ |
| p. 78 n. 2 *Luc 23, 26.* (no stop after *Luc*) | m2 | **Luc 23, 26.** ✓ |
| p. 79 n. 4 *Luc. 23, 43-48* (for 44–48) | m2 | **23, 43-48.** ✓ (the comma read at 4×) |
| p. 79 versicle *Iesus, sol morte pallidus:* (colon) | m2 | **pallidus:** ✓ |
| add preface *quartum quantum ad fructificationem* | add | **quartum** ✓ |
| add refrain *Fructus fecundat gratius* (the reworking, not a slip) | add | **Fructus fecundat gratius.** ✓ |

### Type defects the builders READ THROUGH — confirmed as described; the classification is item 98

| site | chunk | plate | transcribed |
|---|---|---|---|
| p. 75 versicle *panis sacrutus* | m1 | the fifth letter is an open italic *u*; *panis* beside it has the closed *a* | *sacratus* (table p. 70 and the tree plate agree) |
| p. 78 n. 7 *(E F moleficos)* | m2 | a closed round *o*, against the tailed *a* of *maledicos* on the same line | *maleficos* |
| p. 82 n. 2 *resurrectionem suom peractis* | m3 | an *o*-shape, *peractis* beside it with the tailed *a* | *suam* |
| p. 83 n. 3 *Q legit grotiam tribuit* | m3 | an *o*-shape; *gratiam* twice two lines above | *gratiam* |
| p. 83 n. 10 *in line Q* | m3 | roman *ﬁ* with the head of the *f* uninked (a broken stroke is visible) | *in fine* |
| p86a-1 *codd. Lat. n. 90S4.* | add | the third figure an open **S**-shaped *8* (read at 6×) | 9084 |
| p86a-1 *coll. 1159-1¦62* | add | the second figure of the second number carries a slanted left flag (the fount's flagged *1*, or a *4*); **the glyph alone does not settle it**; the sense does (four columns of Bonelli's Supplement, not three hundred) | 1162 |
| p86a-1 *Plut. X!X.*, *Urbinate n. 12!.*, *fol. 206 r. col. 1.* | add | broken middle *I*; flagged final *1*; flagged *1* | XIX · 121 · 1 |

⚠ **The p. 75, p. 78, p. 82 and p. 83 (*grotiam*) glyphs are clean-looking letters, not visibly broken ones.** An italic *a* is an *o*-bowl plus a stem, so a sort whose stem broke prints as *o*, and one whose bowl-top failed prints as *u*: the builders' "worn or broken *a*" is a sound reading. But a wrong sort (a compositor's *o* or *u* from the wrong box) would print the same. *quoqne* / *totnm* are unambiguous turned sorts and were transcribed as printed; these four were read through. Item 98.

### Corrigenda, p. 758 — the one row for pp. 68–87

| row (p. 758, read at 1.3×) | printed site | applied in |
|---|---|---|
| **72** *col. II. lin. 4. pro in cuno iacentem lege in cunis iacentem* | p. 72 right column, line 4: *milem Deum in cuno iacentem adora, confitere* ✓ (lines 1–3 *gis declina malitiam …* / *Christum regem ut*⁸ *…* / *et cum primitiis gentium …* read above it) | `bon-lv-m1` ¶ 6, Latin *in cunis iacentem*, English "lying in the cradle", `tr-corrigenda-p72` ✓ |

### Random digit sample — 18 note groups over all five chunks, all agree with the chunks

p. 68 n. 5 (*Apoc. 22, 1. 2*) · p. 71 n. 7 (*Canticum Magnificat*, *Luc. 1, 46-55*) · p. 73 n. 8 (*Psalm. 71, 18*, flagged *1*s) · p. 74 n. 4 (*Isai. 40, 11*) · p. 76 (*Matth. 26, 59-68*) · p. 77 n. 8 (*Isai. 53, 4. et 3.*) · p. 77 n. 9 (*Hebr. 6, 6.*) and its left-block neighbour (*II. Cor. 5, 21*; *Isai. 53, 7*) · p. 78 n. 12 (*Thren. 3, 15.*) · p. 80 n. 4 (*cfr. pag. 78, n. 13.* … *supra pag. 79,*) · p. 81 n. 1 (*Col. 2, 15*; *Iob 40, 20. 21*) · p. 83 n. 9 (*supra pag. 53, notam 12.*) · p. 84 n. 4 (*Psalm. 57, 11*; *Ps. 109, 1*) · p. 85 n. 2 (*Prov. 8, 35*) · p. 85 n. 6 (*Anselm. loc. cit. circa finem*) · p. 85 n. 7 (*Ps. 44, 8*; *Ps. 45, 5; 35, 9*) · p. 85 n. 11 (*Ps. 5, 12*) · p. 85 n. 13 (*Ioan. 1, 16*) · p86a-1 (above). **No new digit defect.**

### By-product of the plate reads: one English italic the Latin does not have (MECHANICAL FIX 1)

¶ 47 (p. 85, left column): Quaracchi sets *qui, cum sit unus, omnia potest, et in se permanens omnia innovat* (Sap. 7:27) **in roman** (read on the plate), and the chunk's Latin has it roman; the English italicised it ("*being but one, can do all things, and remaining in himself reneweth all things*"). The English now mirrors the Latin (roman), the italics of the next sentence (*emanatio quaedam …*, italic on the plate and in both languages) untouched. A segment count of italic spans (Latin vs English, every body paragraph) finds 13 other paragraphs where the counts differ; the one read (¶ 45) is the Latin's emphasis italics on *rex / regno / rege*, which the English does not carry. **Not a pass** — italics are the editor's call, tracked, never verified (item 99).

### Plates — REPORTED, NOTHING DELETED (item 104)

- `raw/vision/vol8/`: **38 files**. Of them **pp. 69–87 = 19 files, 47 MB** (this work's build plates; gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). The other 19: p. 68 (the work's first leaf), **p. 88** (Opusc. IV's first leaf), `plate-lignum-vitae.png` (1.6 MB, the tree plate's source, PDF 199; the site's WebP crops are committed under `site/public/images/`), and the reference set pp. 1, 2, 28, 229–233, 579–583, 678, 679, 758.
- `/tmp/colcrop/vol8-p0{72,78,84}-*`: **18 files, 43 MB** (the scouting sheet's gutter bands).
- This gate's own crops are in the session scratchpad, outside the repo.

## PASS 4 — ledger: `build-citations.py` → `build-index-json.py` (the mandatory pair)

| | before | after |
|---|---|---|
| chunks scanned | 2,478 | **2,483** (+5) |
| ledger records | 50,530 | **50,822 (+292, all `bon-lv-*`: 281 scripture + 11 crossref)** |
| rows of other chunks | — | **byte-identical** (diff of every non-`bon-lv` row: 0 lines) |
| QA flags | 217 | **217 (+0)** — the report's only change is its header line |
| unresolved anaphora / forward / printed slips (r. 57 C2) | 486 / 4 / 23 | **486 / 4 / 23** |
| works sidecar (`index/works.tsv`) | 23 works | **24** (`bon-lv	lignum-vitae	24	8	Lignum vitae`, attribution blank — genuine; the Additamentum's `adauctum` is chunk-level, ruling 19's "works.tsv unchanged") |
| site data (`build-index-json.py`) | — | scripture 35,722 citations; goto 2,482 chunks / 5,723 pages; crossref **1,964 chunks cited / 11,760 backlinks**; authorities 20,364 |

**The 11 crossref rows, each read:** p. 79 n. 1 *pag. 80, nota 4* → `bon-lv-m2` `fn-p80-4` ✓ · p. 80 n. 4 *pag. 78* → `bon-lv-m2` ✓ (the scouting's trap held: *n. 13* was not read as a ¶; it was simply not anchored) and *supra pag. 79, nota 1* → `fn-p79-1` ✓ · **p. 83 n. 9 *supra pag. 53* → `bon-sol-c3`** ✓ (the outward *Soliloquium* reference) · p. 84 n. 5 *Breviloq. p. VII. c. 7* → `bon-brev-p7-c7` ✓ · p. 85 n. 1 *Breviloq. p. I. c. 8.* → `bon-brev-p1-c8` ✓ · p. 85 n. 8 *pag. 84* → `bon-lv-m3` ✓ · p. 86 n. 4 *supra pag. 69* ×2 → `bon-lv-prol` ✓ · p. 69 n. 6 *Itinerar.* → `work:itinerarium` ✓ · **p86a-1 *loc. cit.* → `bon-lv-prol` ✗** (below).

**Two tool defects that raise NO flag (item 101), neither a precondition of the close:**
1. **A silent cross-chunk mis-binding.** p86a-1 ends *de quo plura vide in nostris Prolegomenis **loc. cit.*** — the antecedent is the same note's *cfr. Prolegom. c. I. § 3.* four lines up. The resolver does not see *Prolegom.* as a locus, finds no antecedent in the note, and binds the *loc. cit.* **cross-chunk to `bon-lv-m3`'s last locus, *pag. 69***, so the ledger says the Additamentum's note points to `bon-lv-prol`. It is wrong and the QA report does not show it. → **J-16**: a `Prolegom.` locus (unresolvable, out-of-corpus) that stands as an antecedent barrier for a following *loc. cit.* in the same note.
2. **`pag. N, notam M` never gets its note anchor, corpus-wide.** The page-locus regex (`build-citations.py` l. 805–812) takes `nota` only, so the accusative `notam` is cut off and the link lands on the chunk without `fn-pN-M` (here p. 83 n. 9 *pag. 53, notam 12* and p. 85 n. 8 *pag. 84, notam 8*). A corpus grep finds **205** such sites; 0 ledger rows carry a `notam` anchor. The landing chunk is right at all of them; only the deep link is lost. → **J-17**: `nota` → `notam?`, with the Vol VI-style before/after byte comparison (it will add anchors to ~205 rows of other chunks).

`site/src/data/` is gitignored (regenerated, not committed). Committed: `index/citations.tsv`, `index/works.tsv`, `manual-review/citation-qa-report.md`.

---

## THE DOCKET — items 89–105 (each answerable in one word; ⭐ = recommendation)

### A. Register (89–98)

**89. Ruling 87's provisional rows** (Pass 2 table: *lignum* "tree" 19/19 with no "wood"; the tree parts one-to-one, *stipes* "trunk" 4/4; *versiculus / versus* "verse" 30/30, "versicle" 0, *stropha* "strophe" 14/14; *decor* "comeliness" / *pulcritudo* "beauty" held apart in one sentence at ¶ 44; *fons* "fount" / *fontalis* "fontal"; *devotio* "devotion" 23/23; *compassio* / *compunctio* 11 / 3, apart in ¶¶ 21 and 29; the Fructus and mystery titles; *dilectionis excessus* "excess of dilection"; *ecstasis* "ecstasy"; *contuitus* "contuitions"). Every row conforms at every site. ⭐ **Ratify all as the Opusc. III rows, binding the later Classis I works** (the ruling-63 form).

**90. *arbor* and *lignum* both → "tree"** (8 *arbor* sites: Prol. ¶¶ 2–3 ×3, p. 69 n. 7 *in arbore delineata*, p. 70 n. 1 ×2, add preface *sub typo cuiusdam arboris*; the Latin book title *Arbor vitae crucifixae*, p. 71 n. 8, kept in Latin). The English cannot show where the Latin passes from the figure Bonaventure draws (*arbor*) to the cross-as-tree (*lignum*). `tr-lignum` (Prol. ¶ 3) already names the cost and the reason (the merger is the work's own point: the *arbor* he describes *is* the *lignum vitae*). There is no second English word for a tree that would not read as a different thing. ⭐ **Record; no edit** (`tr-lignum` carries it). *Alt:* none proposed.

**91. *stipes crucis* → "the trunk of the cross"** (¶ 28's continuation *stipiti crucis affixam*, p. 79 n. 1 *stipiti crucis affixari*), stiff for the upright of the cross, kept one-to-one with the Prologue's tree (Prol. ¶ 3 *stipes*; add preface). In a work that identifies the cross with the tree, "trunk" is the point, as "tree" is at *lignum crucis* (ruling 84). ⭐ **Ratify.** *Alt:* "upright of the cross" at the two cross sites (2 lines), the tree's *stipes* staying "trunk".

**92. ¶ 35's *pulcherrimus* / *speciosior* → "most beautiful" / "more beautiful", beside *pulcritudinem* "beauty" and *decor* "comeliness" in one paragraph** (and ¶ 39 *speciosa nimis* "exceedingly beautiful"; p. 79 n. 5). Ruling 87's row governs *decor* and *pulcritudo* only. *speciosus* cannot take the Itinerarium's "comely" here, because *decor* holds "comeliness" in the same paragraph (*decor praecipuus*); the Douay's "beautiful" (Sap. 7:29, Ps. 44) leaves *pulcritudo* and *pulcher* sharing one English root with *speciosus*, while *decor*, the word the versicle turns on, stays distinct. ⭐ **Ratify as built** (row scoped to *decor / pulcritudo*; *speciosus / pulcher* "beautiful" by the Douay). *Alt:* *speciosus* "comely" at ¶¶ 35, 39 (2 lines), which collides with *decor*.

**93. *excessus* — ¶ 16 *Mirus … emicuit dilectionis excessus* (on *in finem dilexit*, Ioan. 13:1) → "excess of dilection"**, against ruling 67's "transport" for the mental *excessus*. The sense here is measure (love beyond measure), Vol VII ruling 67's own scope line; p. 79 n. 3 *excessum dilecti Filii* (Threni, the Son's going-out) → "departure" and p. 80 n. 7 *excessivi moeroris* → "excessive grief" likewise. **No mental *excessus* occurs anywhere in the work**, so "transport" is never engaged. ⭐ **Ratify all three.**

**94. The Douay's "fountain(s)" against the row's "fount(s)" — the ruling-86 test applied to *fons*.** Ps. 41:2 at ¶ 16 *ad fontes aquarum* keeps the Douay's **"fountains"** (quoted as a verse; no body echo); Isai. 12:3 at ¶ 30 *de fontibus Salvatoris* → **"the Saviour's founts"** (the next sentence leans on the word: *Hic enim est fons …*); Ps. 35:10 at ¶ 47 *apud te est fons vitae* → **"the fount of life"** (the body has *Ad hunc fontem vitae* four lines above; `tr-lumen` says so). One test, three sites, two outcomes, each by the test. ⭐ **Ratify all three.**

**95. ¶ 46 *viventibus plena rationibus et aeternis* → "full of living and eternal accounts"** (the Word as the book in the supreme Artificer's mind). This is ruling 41's exemplar *ratio* (add3 / add4's "accounts") exactly; it reads stiffly, as the builder logged. The work's other five *ratio* sites are faculty or causal (*fidem rationi* "faith to reason", *ratione* "by reason of") and are untouched. ⭐ **Ratify** (ruling 41 reaches ¶ 46).

**96. New words outside the tables** (Pass 2): *formositas / formosus* "loveliness / lovely" (kept off *pulcritudo*), *virtuositas* "potency", *amoenitas* "charm" (kept off *iucunditas*), *morose* "lingeringly", *claritas* "brightness" (8/8, kept off *lux*), *miseratio* "mercy" (kept off *compassio*), *frutex* "shrub", *planctus* "lamentation" (add, kept off *fletus* "weeping"), *Ioseph … Virginis sponsus* "the spouse of the Virgin" (not Christ, so not ruling 63's "Bridegroom"). ⭐ **Ratify as Opusc. III rows.**

**97. The ratified corpus rules** (Pass 2 table: *pietas*, *pius*, *impius*, *benignus*, *intellectus* with no "intellect", *intelligentia*, *lux / lumen* with ruling 86 at ¶ 47, *Pater luminum*, *caritas*, *dilectio*, *affectus*, *suavitas* 1 pair / 20 lone, *iucundus*, *charismata* incl. ruling 85, *sponsus / sponsa*, *quies*, *contuitus*, *delectamentum*, *radius*, *virtus*; *vacare* absent). ⭐ **Record as checked; no edit.**

**98. Four clean-looking wrong letters were READ THROUGH as broken type; two turned sorts were transcribed AS PRINTED** (Pass 3). Read through: p. 75 versicle *sacrutus* → *sacratus* (`m1`), p. 78 n. 7 *moleficos* → *maleficos* (`m2`), p. 82 n. 2 *suom* → *suam*, p. 83 n. 3 *grotiam* → *gratiam* (`m3`). As printed: ¶ 39 *quoqne*, ¶ 46 *totnm* (`m3`). The builders' line (a turned sort is the compositor's act and is kept; a broken sort is the metal's damage and is read through) is principled, and an italic *a* that loses its stem or its bowl-top does print as *o* or *u*. But **on the plate the four glyphs look like whole letters, not damaged ones**, so the line rests on a call the plate cannot settle; and the corpus's nearest precedent, the *Soliloquium*'s p. 50 n. 5 *tac* (for *lac*), was transcribed as printed (ruling 70). Not affected either way: *in fine* (p. 83 n. 10, the broken *f* stroke is visible), the digits *9084* and *1162* (read by sense, the Vol V digit discipline), the English (unchanged at all four). *Options:* (a) **transcribe the four as printed** (*sacrutus*, *moleficos*, *suom*, *grotiam*) with the "(so printed)" mark in each chunk's Notes and the reading the edition intends stated there (4 Latin tokens, 4 Notes sentences; the versicle *sacrutus* then differs from the table and the tree plate, which is what the leaf prints); (b) record as built. ⭐ **(a)** — it is the rule that does not depend on an undecidable call, and it is ruling 70's.

### B. Display, records and code (99–103)

**99. Italics.** ¶ 47's English italic on Sap. 7:27 (*qui, cum sit unus …*, roman on the plate and in the Latin) was removed as a mechanical fix (§ MECHANICAL FIXES). A by-product count finds 13 other body paragraphs whose Latin and English italic-span counts differ (m1 ¶¶ 1, 9, 11 and the ¶ 4 versicle *Iesus, Maria*⁸ *natus*, split around its anchor; m2 ¶¶ 21, 24, 28, 31; m3 ¶¶ 33, 38, 39, 43, 45); the one read (¶ 45) is the Latin's emphasis italics on *rex / regno / rege*, which the English does not carry. ⭐ **Record; no pass** (italics are the editor's call, tracked, not verified).

**100. The export's `author: null` for `adauctum`** (`bon-lv-add`; `reading-layer.mjs` l. 81 nulls the author for every chunk-level attribution and gives the `author_note` "the genuine verses as reworked and expanded by later hands"). The core verses are Bonaventure's (*Genuinus rhythmus*), but the chunk's text is the reworking: its strophes are the later recension (*mutatus et adauctus*), its prose preface is an anonymous writer's (*a fratre Bonaventura … facta*, said of him), and its bridge paragraph and specimen heading are the editors'. *Options:* (a) **keep `author: null` with the `author_note`**, as built; (b) `author: "Bonaventure"` with the `author_note` naming the reworking (a new case in `reading-layer.mjs`). ⭐ **(a)** — naming Bonaventure as the author of a text the editors print as other hands' reworking overclaims; the note already says the verses are his at the core.

**101. Two tool defects that raise no QA flag** (Pass 4): the p86a-1 *Prolegomenis loc. cit.* silently bound cross-chunk to `bon-lv-prol`; `pag. N, notam M` loses its note anchor at 205 corpus sites. ⭐ **Queue as J-16 (a `Prolegom.` antecedent barrier) and J-17 (`nota` → `notam?`, with the before/after byte comparison) in the J-list tool job (Vol VII ruling 227); not a precondition of the close.**

**102. The editors' bridge paragraph (p. 87) is marked only by `tr-editors`**, a translator's note on the English: the paragraph stands in the text block between *Expliciunt LXXII operationes* and the Munich specimen, in both languages, with nothing in the Latin column or the page furniture to say it is the editors'. Ruling 83 asked for it "rendered and marked as theirs"; the note does mark it, but only for a reader who opens it. ⭐ **Record as built** (the note is ruling 83's mark; a visible in-text label is new display machinery for one paragraph in the corpus). *Alt:* an italic bracketed English lead-in "[The Quaracchi editors:]" before the paragraph (1 line, no code), or a styled editorial block (new code).

**103. Deploy readiness — ruling 11 puts the first Vol VIII deploy after this gate.** State of what is owed before it:

| owed | state |
|---|---|
| ruling 19 — chunk-level attribution to JSON-LD, Cite, export | **done** (`3348127`), extended to `adauctum` (`9bae7bc`) |
| ruling 68 — unanchored apparatus notes parsed, rendered, exported, indexed | **done** (`e41027c`) |
| ruling 78 / 88 — the tree plate's image machinery | **done** (`aff924d`: `WORKS["lignum-vitae"].plate`, `PlateFigure` on `bon-lv-prol` and the landing page, export `plate`) |
| the verse line breaks (`bon-lv-prol`'s builder's request) | **done** (`aff924d`) |
| **rulings 20 + 73 — `VOL8_WORKS` and the Classis I heading** | **NOT DONE.** `build-progress.mjs` has `VOL5_WORKS`, `VOL6_WORKS`, `VOL7_WORKS` and `WORKS_BY_VOL = { 6, 7 }`, no `VOL8_WORKS`; `build-content.mjs` l. 281 still says the Classis headings "are NOT designed here"; no `Classis` string in either script |

⭐ **One code commit before the deploy:** `VOL8_WORKS` rows `triplici-via` 3–27, `soliloquium` 28–67, **`lignum-vitae` 68–87**, all `complete: true`; `WORKS_BY_VOL[8]`; the Classis I heading (*Opuscula mystica*, Vol VIII ruling 6) on `/tome/8` and `/progress`; then a full site build verified in `site/out/` — the tree plate and its two tables at phone width, the brace table (add) at phone width, the verse blocks, `bon-lv-add`'s attribution line, and `/tome/8`'s three works under the heading. **Then the deploy, on Wilson's own OK (hard stop 2); push separately (hard stop 1).** Nothing deploys from this gate.

### C. Plates and close (104–105)

**104. Plates.** pp. 69–87 (19 files, 47 MB) and `/tmp/colcrop/vol8-p0{72,78,84}-*` (18 files, 43 MB) are this work's, gitignored and regenerable. **Keep p. 68, the reference set pp. 1, 2, 28, 229–233, 579–583, 678, 679, 758, and `plate-lignum-vitae.png`** (the tree plate's source for the committed WebPs; PDF 199 cannot be pulled by `extract-pages.py`). **p. 88** is Opusc. IV's first leaf (`OPUSCULUM IV.` / *De quinque festivitatibus pueri Iesu*): ⭐ **keep p. 88** for Opusc. IV's mini-pilot, as p. 68 was kept for this one. ⭐ **Delete the rest after Wilson rules** (19 files kept). The command is Wilson's to OK (zsh brace range; check the expansion with `ls` first):
```
ls raw/vision/vol8/p-0{69..87}.png /tmp/colcrop/vol8-p0{72,78,84}-*.png | wc -l   # expect 37
rm raw/vision/vol8/p-0{69..87}.png /tmp/colcrop/vol8-p0{72,78,84}-*.png
```

**105. The close.** ⭐ **Close Opusc. III on the record once 89–104 are ruled and applied** — text item 98 (4 tokens + 4 Notes sentences, under (a)); everything else in A records or ratifies as built; code item 103 owed before the first Vol VIII deploy, which ruling 11 places here; tool item 101 queued. **The deploy is not part of the close and is Wilson's own OK.** Opusc. IV (*De quinque festivitatibus pueri Iesu*, from p. 88) needs its own mini-pilot and its own "which model, and go?" (ruling 76: nothing past Opusc. III is approved).

---

## MECHANICAL FIXES MADE BY THIS GATE (zero-judgment)

1. **`bon-lv-m3` ¶ 47 English: italics removed from "being but one, can do all things, and remaining in himself reneweth all things."** — Quaracchi sets the Latin (Sap. 7:27) in roman (plate p. 85, left column) and the chunk's Latin has it roman; the English now mirrors it. One line; no other text touched.

Otherwise none to any chunk, tool or site file: every tool already knew `bon-lv-` (wired by the builders), `polish-style-scan.py` was CLEAN, and both tool defects found (item 101) change rows of other chunks, so they are queued, not applied. Regenerated by the mandatory pair: `index/citations.tsv` (+292 rows, all `bon-lv-*`), `index/works.tsv` (+1 row), `manual-review/citation-qa-report.md` (header line), and the gitignored `site/src/data/` JSON and `content.json`.

## CLOSE — suite after the gate (2026-11-27)

| check | result |
|---|---|
| `build-content.mjs` | 24 books, 2,482 / 2,482 translated |
| marker pairing, ¶ sequences, display lines, per-page runs, boundaries | clean (Pass 1; re-run after mechanical fix 1) |
| `validate-chunk.py vol8/bon-lv-*.md` | 5 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN |
| `check-vol5-apparatus.py --volume vol8` | 22 chunks, 804 entries, all pass |
| `check-vol5-census.py` | vol8 22 / 22, 65 runovers, rosters agree |
| `build-citations.py` → `build-index-json.py` | 50,822 records; QA 217; works sidecar 24 |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`.

## CLOSED (2026-11-28)

Wilson approved docket 89–105 as recommended ("Approve"); recorded as Vol VIII rulings 89–105 (`99d3ad3`). Applied: ruling 98, the four tokens transcribed as printed (`0f80d9a`; ledger 50,822 → 50,822, QA 217 → 217); ruling 103, `VOL8_WORKS` + `WORKS_BY_VOL[8]` + the Classis I *Opuscula mystica* heading on `/tome/8` and `/progress` (`bb9bdcb`; volume-complete test now also requires the listed works to reach the volume's last page, so Vol VIII reads in progress; full build passed, checked at 390 px in `site/out/`). Ruling 104: pp. 69–87 plates and 18 colcrops deleted; p. 68, p. 88, reference set and `plate-lignum-vitae.png` kept. **Opusc. III is closed.** Push and the first Vol VIII deploy (ruling 11) await Wilson's separate OKs. Opusc. IV needs its own mini-pilot and burn ask.
