# Vol VII — *Commentarius in Evangelium S. Lucae*, p. 604 WORK-CLOSE GATE (printed pp. 540–604, Cap. XXII – Cap. XXIV; and the whole work, pp. 3–604) — CLOSED

**STATUS: CLOSED 2026-11-21.** Docket ruled by Wilson in one sitting ("Approve all", 2026-11-21: every ⭐ recommendation of the evidence sheet adopted as written, including the seven the sheet marked as his own judgment, items 131–135, 145, 159) → Vol VII rulings 131–159 in `manual-review/vol7-pilot-setup.md` § *LUCAM* WORK-CLOSE GATE (p. 604). **307 lines changed in 67 chunks** against the sheet's **292 in 62**: 222 citation-form lines (item 132; sheet 215), 50 translator's-note definitions (item 133; sheet 42), 18 hyphen joins (item 146; as sheet), 17 single English lines (items 131, 134, 137, 138, 148–151; as sheet). The differences are all the same classes the sheet ruled, found by the dry run and the re-counts (§ Lines changed). One manifest cell (item 143). No Latin word changed (the 16 Latin joins remove a break hyphen and a newline only); no `**La.**` half, no frontmatter field and no chunk boundary touched. Notes records in 72 chunks. The tool job stays QUEUED, NOT RUN. The live `[?]` (p. 122 n. 11) stays open. **No push, no deploy, no plate deleted, no `git stash`.**

**THE COMMENTARY ON LUKE IS CLOSED** (§ WORK CLOSE).

**Procedure (the p. 540 gate's):** a read-only agent compiled the evidence sheet, `manual-review/vol7-lucam-p604-gate-evidence-sheet.md` (items 131–159), and ran Passes 1–4 into `manual-review/vol7-lucam-p604-gate-passes-draft.md` (both at `25b3510`). Wilson ruled; the edits, the re-run and this record closed the gate. **Item 132 was run first, as a script with a dry run** (below); items 133 and the singles were exact-match replacements, each target line re-read and the "before" asserted unique on its line; the joins asserted "line ends in letter + hyphen, next line not a page marker". **No item was stopped.** One "before" stood on a different line than the sheet gave (item 137, `c2-v1-7`: sheet l. 101, file l. 107; the text matched exactly and is the chunk's only site) — applied and recorded.

**Scope: the 13 chunks of pp. 540–604** (`bon-luc-c22-v1-13` → `bon-luc-c24-v44-53`; XXII 5 · XXIII 4 · XXIV 4; 891 entries, 11 `tr-` notes) **and the whole work, 132 chunks, pp. 3–604** (7,413 entries, 104 `tr-` notes).

---

## PASS 1 — live flags: **AS EXPECTED**

`check-live-flags.py vol7` → 132 chunks, **2 occurrences = one flag, La + En: `bon-luc-c5-v12-16` p. 122 n. 11** (*A C G E [?]*). Same after the edits. Stays open (ruling 152).

## PASS 2 — mechanical suite: **CLEAN** (figures in § CLOSE)

## PASS 3 — read-through / consistency: N-1..N-7 and W-1..W-5 as the passes draft; all ruled (items 131–154)

## PASS 4 — plate cleanup: **REPORTED, NOTHING DELETED (deletion OWED, Wilson's OK)**

`raw/vision/vol7/`: 456 plates, 1,781 MB. This interval's: **pp. 540–604, 65 files, ~245 MB**, deletable now (ruling 158). The command, for Wilson's yes: `rm raw/vision/vol7/p-{540..604}.png` (regenerable: `python3.11 tools/extract-pages.py --volume vol7 --pages N --dpi 300`). pp. 605–607 (the Appendix) and the four pilot / Corrigenda leaves stay; pp. 88–471 (384 files, 1,517 MB) also left to Wilson. This close read no plate.

---

## THE DOCKET — RULED 2026-11-21, "Approve all"

| # | item | ruling | lines applied |
|---|---|---|---|
| 131 | Eucharistic vocabulary (N-1) | **set ratified** as ruling 32's row; "eucharist" lower case as printed; `c22-v1-13` ¶ 10 *confecit* ×2 → "confected" | 1 |
| 132 | citation form (W-1) | **scripted conform run, dry run read first** | 222 (sheet 215) |
| 133 | `tr-` notes citing rulings (W-2) | **ruling numbers, chunk ids, "this chunk" struck; reasons kept** | 50 (sheet 42) |
| 134 | *fidei firmamentum* | **"firmament" ratified**; row in ruling 32; `c16-v22-31` p. 424 n. 6 conformed | 1 |
| 135 | *probabilitas* "provability" | ratified by sense; row in ruling 32 | 0 |
| 136 | *consecrare*, *sacrare* | "consecrate" ratified (in 131's row) | 0 |
| 137 | *divulgatio / divulgare* | **"spread abroad"** at `c24-v1-12` ¶ 1 and `c2-v1-7` ¶ 1 | 2 |
| 138 | *comprehensio* of the arrest | **scope clause in ruling 32**; `c22-v1-13` ¶ 2 → "apprehended" | 1 |
| 139 | *virtuosus* | split by sense ratified; sentence in ruling 47 | 0 |
| 140 | *poena* "pain" `c23-v13-31` ¶ 30 | ruling 95's fourth region; *punitio* stands | 0 |
| 141 | `tr-pietas` in the apparatus | ratified; clause in ruling 31; no note at `c22-v39-46` ¶ 51 | 0 |
| 142 | other single questions | ratified; *potentia* under *virtus* "might" into ruling 47 | 0 |
| 143 | `c22-v47-71` `headings` cell | **corrected** (the 559L t3 added) | manifest |
| 144 | five promotions, three `low` decisions | ratified as built | 0 |
| 145 | method question (rows over 6 pp) | **kept whole; no joint ruled for Luke; to the Appendix sheet** | 0 |
| 146 | hyphen-broken hard lines (N-6, W-3) | **18 joined** | 18 |
| 147 | stray breaks (N-7) | recorded, ruling 121's shape | 0 |
| 148 | *incredulitas* "incredulity" (N-2) | **"unbelief"** ×3, `c24-v1-12` | 3 |
| 149 | *benignitas* "benignity" (N-3) | **"kindness"** ×2, `c23-v32-43` | 2 |
| 150 | *infidelitas* (N-4) | **"faithlessness"** at the six lines | 6 |
| 151 | *informatio* "informing" (N-5) | **"formation"**, `c22-v39-46` ¶ 51 | 1 |
| 152 | the live `[?]` | **stays open** | 0 |
| 153 | records | recorded; setup table's last-¶ column amended in place (1,975) | doc |
| 154 | heading ordinal (W-5) | recorded; no conform | 0 |
| 155–156 | batches A, C–H | ratified (E–G as transcribed; H banked) | 0 |
| 157 | tool items | folded into J-1..J-12 + T-h; **QUEUED, NOT RUN** | 0 text |
| 158 | plates | pp. 540–604 deletable; **deletion owed, Wilson's OK** | — |
| 159 | closing the work | **closed on the record; deploy asked separately; Appendix a pilot** | — |

### Item 132 — the scripted run and its dry run

Script (session scratchpad `g132/conform.py`, kept in the sidecar's description): the `## English` body of each of the 15 chunks only; a book-name whitelist (+ *above* / *below*) followed by a bare cardinal (form B, with or without a comma) or a bare ordinal (form C, with or without a comma or "in"), not already followed by "chapter"; output "Book, the Nth chapter", the footnote anchor kept after "chapter"; "First / Second / Third / Fourth X" → the house name; *above / below* keep their printed separator ("above in the ninth chapter", "below, in the fifteenth chapter"). **The dry run printed every site with its context and was read whole; the whole before / after list is `manual-review/vol7-lucam-p604-gate-item132-dryrun.md`.** Iterations before the apply:

1. First pass, books only: 656 sites on 215 lines — the sheet's line count by coincidence: it held the sheet census's two false positives and one of its own, and lacked ten genuine lines.
2. **False positives found and excluded:** `c11-v1-4` l. 109 *whence Matthew puts seven, Luke five, but in these five* and l. 115 *according to Luke as well as Matthew one petition is made* (counts of the Lord's Prayer's petitions; **these are the sheet census's two extra lines for `c11-v1-4`**, 19 → 17); `c9-v28-31` l. 90 *the first in Peter, the second in James, the third in John* (an enumeration of persons).
3. **Genuine sites the census missed, added:** the *above / below* cross-references within Luke with a bare number ("above in nine", "below, in the fifteenth", "above, six"), and the comma-cardinal form ("the first to the Thessalonians, five", "to the Colossians, one", "the first to Timothy, four"). Against the sheet's per-chunk figures, nine lines carried only these or a page-split citation (`c10-v4-16` +1, `c10-v25-37` +1, `c10-v38-42` +2, `c11-v14-26` +3, `c11-v27-32` +1, `c17-v5-10` +1); with `c11-v1-4`'s −2, 215 + 9 − 2 = 222.
4. **By hand, in the script:** three citations split by a page marker (`c9-v10-17` "and John ⏎ three"; `c10-v4-16` "Isaias fifty- ⏎ two", the page-turn hyphen kept; `c10-v25-37` "Ecclesiasticus ⏎ thirteen") and `c11-v1-4` "James at the last" (*Iacobi ultimo*) → "James, the last chapter".
5. Quotations: a guillemet / italic guard flagged eight sites; read, they were Bonaventure's citation form inside a Father's quotation (Bernard, Chrysostom; the Latin has *Matthaei vigesimo sexto*, *Tobiae duodecimo*) or an unbalanced-asterisk artefact of the guard — not verses, not titles; converted. No numbered Psalm stands in the 15 chunks.

**Applied: 734 sites on 222 lines in 15 chunks** (the applied run reproduced the dry run exactly). Per chunk (lines): `c9-v10-17` 16 · `c9-v18-27` 17 · `c9-v28-31` 1 · `c9-v46-56` 1 · `c10-v4-16` 26 · `c10-v17-24` 16 · `c10-v25-37` 24 · `c10-v38-42` 17 · `c11-v1-4` 17 · `c11-v5-13` 20 · `c11-v14-26` 26 · `c11-v27-32` 16 · `c17-v1-4` 7 · `c17-v5-10` 10 · `c17-v11-19` 8. **Re-count: 0 form-B/C sites remain in the 15** (the residual census returns five hits: the four excluded non-citations and one false residual inside a converted citation, `c10-v38-42` "blessed Peter, the second of Peter, the first chapter"). Not run (not in the sheet's total): the ≤ 9 "First / Second X" names in rule-form lines of `c16-v1-8` and `c24-v1-12`. The census also surfaced, outside the run's chunks and outside its ruling, `c3-v23-38` l. 82 (*Matthew the first, Luke the second*, the two genealogies — not citations) and `c4-v22-30` l. 112 / `c5-v12-16` l. 110 / `c6-v1-11` l. 117 (rule-form citations split by a line or joined by "and"): recorded, no edit.

### Item 133 — the 50 definitions

Line numbers are the pre-edit ones (the sheet's). Lines 1–42 are the sheet's list; 43–50 are the same class found by the re-count (`grep` of every `tr-` definition for "ruling N", a backticked chunk id, `bon-luc-`, "this chunk" / "the chunk").

| # | chunk : line | struck → written |
|---|---|---|
| 1 | `c1-v46-56`:293 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 2 | `c2-v25-35`:366 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 3 | `c7-v1-16`:606 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 4 | `c7-v17-23`:348 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 5 | `c7-v36-50`:458 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 6 | `c8-v40-48`:340 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 7 | `c9-v37-45`:320 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 8 | `c12-v35-48`:564 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 9 | `c13-v10-17`:386 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 10 | `c13-v31-35`:316 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 11 | `c17-v11-19`:349 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 12 | `c18-v1-8`:330 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 13 | `c18-v9-14`:442 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 14 | `c19-v1-10`:401 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 15 | `c22-v1-13`:418 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 16 | `c22-v39-46`:246 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" |
| 17 | `c15-v8-10`:218 | "(ruling 12: the six mercy nouns stay six words; ruling 86)" → "(the commentary's six words for mercy stay six words in English)" |
| 18 | `c15-v11-20`:403 | "(ruling 12: the six mercy nouns stay six words; ruling 86)" → "(the commentary's six words for mercy stay six words in English)" |
| 19 | `c15-v20-24`:321 | "(ruling 12: the six mercy nouns stay six words; ruling 86)" → "(the commentary's six words for mercy stay six words in English)" |
| 20 | `c15-v25-32`:300 | "(ruling 12: the six mercy nouns stay six words; ruling 86)" → "(the commentary's six words for mercy stay six words in English)" |
| 21 | `c15-v1-7`:427 | "(ruling 12: the six mercy nouns stay six words; ruling 86)" → "(the commentary's six words for mercy stay six words in English)" ; "adjusted as at `c1-v46-56` ¶ 93" → "adjusted as at Cap. I ¶ 93" |
| 22 | `c16-v1-8`:378 | "(ruling 12: the six mercy nouns stay six words; rulings 31, 86)" → "(the commentary's six words for mercy stay six words in English)" |
| 23 | `c19-v29-35`:352 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" ; "which the following chunk opens at v. 41" → "which the following pericope opens at v. 41" |
| 24 | `c19-v41-48`:450 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" ; "(the 487R divisio of `bon-luc-c19-v29-35`)" → "(the divisio at p. 487, on Luke 19:29–35)" |
| 25 | `c22-v47-71`:616 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" ; "In this chunk the piety" → "In this pericope the piety" |
| 26 | `c23-v13-31`:476 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" ; "In this chunk the word" → "In this pericope the word" ; "Elsewhere in the chunk" → "Elsewhere in the pericope" |
| 27 | `c23-v32-43`:474 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" ; "In this chunk the word" → "In this pericope the word" |
| 28 | `c24-v44-53`:304 | "(ruling 12: the six mercy nouns stay six words)" → "(the commentary's six words for mercy stay six words in English)" ; "In this chunk the word" → "In this pericope the word" ; "crucified the Son of God (ruling 31)." → "crucified the Son of God." |
| 29 | `c12-v8-12`:231 | "(ruling 50; the `c4-v38-44` precedent, p. 110 n. 8)" → "(as at p. 110 n. 8, on Luke 4:38–44)" |
| 30 | `c14-v16-24`:398 | "(ruling 50; the `c4-v38-44` precedent, p. 110 n. 8)" → "(as at p. 110 n. 8, on Luke 4:38–44)" |
| 31 | `c19-v29-35`:354 | "(rulings 50, 79; the `c4-v38-44` precedent, p. 110 n. 8)" → "(as at p. 110 n. 8, on Luke 4:38–44)" |
| 32 | `c12-v35-48`:562 | "(the rule reaches the editors' quotations, ruling 50)" → "(the rule reaches the editors' quotations)" |
| 33 | `c18-v9-14`:444 | "where Bernard's own prose carries the word (rulings 50, 79)." → "where Bernard's own prose carries the word." |
| 34 | `c21-v28-38`:338 | "so *lux* keeps "light" and *lumen* "lumen" (rulings 50, 79)." → "so *lux* keeps "light" and *lumen* "lumen"." |
| 35 | `c24-v44-53`:302 | "So *lumen* keeps "lumen" and *lux* "light" (rulings 32, 50, 79)." → "So *lumen* keeps "lumen" and *lux* "light"." ; "*Intelligentia* is "intelligence" by the same table," → "*Intelligentia* is "intelligence" by the same rule of this translation," |
| 36 | `c5-v1-11`:474 | "(rulings 18 and 29: the Douay's "good tidings" stands where the Douay itself has it, with this note at the chunk's first site)" → "(the Douay's "good tidings" stands where the Douay itself has it, with this note at its first site in the pericope)" |
| 37 | `c17-v31-37`:325 | "(rulings 18 and 29: the Douay's "good tidings" stands where the Douay itself has it, with this note at the chunk's first site)" → "(the Douay's "good tidings" stands where the Douay itself has it, with this note at its first site in the pericope)" |
| 38 | `c9-v1-9`:345 | " (rulings 12, 18)." → "." ; "is kept (ruling 29); the chunk's other sites" → "is kept; the pericope's other sites" |
| 39 | `c1-v5-17`:409 | "as ruling 8 directs for addenda." → "as this translation does for addenda." |
| 40 | `c10-v1-3`:202 | "which is also this chunk's title (ruling 4)." → "which is also this pericope's title." |
| 41 | `c11-v14-26`:612 | " (ruling 32's *vacare a*)" → "(struck)" |
| 42 | `c21-v28-38`:340 | "(the `c9-v28-31` note; ruling 67)" → "(as in the note on Luke 9:28–31)" |
| 43 | `c1-v39-45`:265 *(re-count)* | "Ruling 18 lets the Douay's "bring good tidings" stand where the Douay itself has it, with this note at the chunk's first site;" → "The Douay's "bring good tidings" stands where the Douay itself has it, with this note at its first site in the pericope;" |
| 44 | `c1-v5-17`:407 *(re-count)* | "In this chunk the angel's message" → "In this pericope the angel's message" |
| 45 | `c12-v1-7`:286 *(re-count)* | "(the shape of Matt. 10:27, `c8-v11-21` ¶ 24)" → "(the shape of Matt. 10:27, Cap. VIII ¶ 24)" |
| 46 | `c6-v32-38`:322 *(re-count)* | "kept as "lumen" on the `c4-v38-44` precedent (p. 110 n. 8), the first `tr-lumen` set inside an apparatus note." → "kept as "lumen" as at p. 110 n. 8 (on Luke 4:38–44), where the rule was first applied inside an apparatus note." |
| 47 | `c9-v28-31`:352 *(re-count)* | "two senses in this chunk," → "two senses in this pericope," |
| 48 | `c9-v32-36`:344 *(re-count)* | "the chunk's one *praecipere*" → "the pericope's one *praecipere*" |
| 49 | `c10-v38-42`:393 *(re-count)* | "The chunk's own word for the state" → "The pericope's own word for the state" |
| 50 | `c14-v1-6`:322 *(re-count)* | "in `bon-luc-c13-v10-17` (*Vers. 3." → "in the pericope on Luke 13:10–17 (*Vers. 3." |

### Lines changed (git diff)

| item | lines | chunks | region |
|---|---|---|---|
| 132 | 222 | 15 (`c9-v10-17` … `c17-v11-19`, above) | `## English` body only |
| 133 | 50 | 44 | `[^tr-…]` definition lines only (the sheet's 42 in 37 chunks + 8) |
| 146 | 18 joins (36 lines → 18) | 13 | 16 Latin body, 2 English body |
| 131 | 1 | `c22-v1-13` l. 132 | English |
| 134 | 1 | `c16-v22-31` l. 406 | **En.** half |
| 137 | 2 | `c24-v1-12` l. 102; `c2-v1-7` l. 107 (sheet: 101) | English |
| 138 | 1 | `c22-v1-13` l. 108 | English |
| 148 | 3 | `c24-v1-12` ll. 136, 154, 374 (**En.**) | English / En. |
| 149 | 2 | `c23-v32-43` ll. 88, 98 | English |
| 150 | 6 | `c22-v24-38` 328 · `c7-v24-35` 119, 121 · `c8-v34-39` 233 · `c7-v17-23` 90 · `c1-v18-25` 134 | English / En. |
| 151 | 1 | `c22-v39-46` l. 62 | English |
| **total** | **307** | **67** | |

Classified from `git diff -U0 -- vol7`: **325 removed / 379 added non-blank lines = 307 modified lines + the 18 continuation lines removed by the joins + 72 appended Notes paragraphs.** Script checks against `HEAD` over all 72 touched files: **frontmatter identical; every `**La.**` half identical; every `## Latin` body identical once the 16 break hyphens are rejoined** (no other Latin difference). Line numbers above are pre-edit (the sheet's); the joins shift the later lines of their 13 chunks up by one each.

**Also changed (doc):** `manual-review/vol7-pilot-setup.md` (rulings 131–159 appended; ruling 32's table gains the Eucharistic, *firmamentum* and *probabilis* rows and the *comprehendere* scope clause; rulings 31, 47 (two sentences), 95 amended in place, struck text kept; the setup table's last-¶ column carries the measured figures, superseded cells struck); `manual-review/lucam-chunk-manifest.tsv` (the one `headings` cell, item 143); `manual-review/vol7-lucam-p604-gate-item132-dryrun.md` (new, the dry-run list). **`CLAUDE.md` not changed:** item 159 (1) proposed a closing line for "`CLAUDE.md`'s Vol VII block", but `CLAUDE.md` has no Vol VII (or Vol VI) work block; none was invented (recorded for Wilson). Regenerated and tracked: `index/citations.tsv` and `manual-review/citation-qa-report.md` (one new record, § CLOSE).

### Re-counts after the edits (rendered region)

- **Item 132:** form-B/C citation sites in the 15 chunks' English bodies **0** (residual census: the four excluded non-citations + one false residual, as above).
- **Item 133:** reader-facing "ruling N" / "Ruling N" in all 104 `tr-` definitions **0**; backticked chunk ids **0**; `bon-luc-` ids **0**; "this chunk" / "the chunk" **0**. `tr-` notes **104** (unchanged; every anchor still defined once).
- **Item 146:** body lines (Latin or English) ending in letter + hyphen with a non-marker next line, all 132 chunks: **0** (was 18).
- **Singles:** above `## Notes`, "incredulity" in `c24-v1-12` **0**; "informing of the disciples" in `c22-v39-46` **0**; "consecrated from the" in `c22-v1-13` **0**; "was laid hold of" there **0**; "firm support of faith" in `c16-v22-31` **0**; "divulged" in `c2-v1-7` **0**; "divulg-" in `c24-v1-12`'s English **0** (the two remaining hits are the frontmatter status string and the Latin *divulgatione*); "benignity" in `c23-v32-43` **0** in the rendered region (the one hit is the frontmatter `transcription_status`, kept by ruling 103's practice); English "infidelity" in all 132 rendered regions **0** (the six remaining *infidelit-* hits are the Latin words themselves, in the apparatus).

### Records (items 152–154; no text effect)

- **The one live `[?]`** (`c5-v12-16` p. 122 n. 11) **stays open** (ruling 152).
- **Setup table:** last ¶ per capitulum, measured: I 144 · II 111 · III 63 · IV 98 · V 85 · VI 111 · VII 84 · VIII 99 · IX 111 · X 80 · XI 102 · XII 88 · XIII 76 · XIV 69 · XV 52 · XVI 61 · XVII 62 · XVIII 66 · XIX 75 · XX 56 · XXI 60 · XXII 84 · XXIII 72 · XXIV 66 = **1,975**; the ten stale cells struck in place (VI, VIII, IX, X, XII, XIII, XV, XX, XXI, XXIII).
- Three leaf-edge seams on old ground (pp. 152/153, 224/225, 361/362); all other 128 seams share their page.
- `tr-` notes 104: lumen 29 · pietas 28 · corrigenda 15 + 1 · vacare 12 · evangelizare 8 · praeceptor 7 · excessus 2 · annuntiare 2; 92 in a body, 12 in an **En.** half. Corrigenda 16 of 16 Luke entries applied (the 17th, p. 624, the Appendix's).
- `transcription_status` strings keep each build's wording (`c23-v32-43` "benignity", `c24-v1-12` "divulgatio" etc.; frontmatter, not rendered).
- The heading ordinal (item 154) recorded; the Appendix sheet fixes the form once.

### Tool job (rulings 76, 92, 104, 129, 157): recorded, NOT run

J-1..J-12 with the stage-7 sites folded in (ruling 157), plus **T-h** (`validate-chunk.py`: fail a body line ending in letter + hyphen when the next line is not a page marker; warn on a `tr-` definition containing "ruling" or a backticked chunk id). Report → fix → report, on Wilson's word. The one reader-visible item is J-3's wrong edge (p. 603 n. 5, Jerome's *Comment. in Eccle.* filed to `bon-eccl-c3-v2-8`). Baseline after this close: **49,538 records, QA 213, anaphora unresolved 452.**

---

## CLOSE — suite re-run after the edits (2026-11-21), against the baseline

| check | after the edits | baseline (passes draft) | difference |
|---|---|---|---|
| live flags | **vol7 132 chunks, 2 occurrences = 1 flag** (`c5-v12-16` p. 122 n. 11) | same | none |
| `check-vol5-apparatus.py --volume=vol7` | **132 chunks, 7,413 entries, all checks passed** | same | none |
| `check-vol5-census.py --volume=vol7` | **132 / 132; 323 runovers (280 gutter / 43 page; 125 positive, 7 negative)**; "Rosters agree" | same | none |
| `polish-style-scan.py --volume 7` | **CLEAN (vol7, 132 files)** | same | none |
| `validate-chunk.py` (all 132) | **132 checked, 0 failed** | same | none |
| `build-citations.py` | 2,450 chunks; **49,538 records** (scripture 34,640 · crossref 13,731 · authority 1,167); **QA 213**; anaphora 2,379 + 86, **unresolved 452**; coordinate ibid. 495 (390 / 105); printed slips 23, 0 stale | 49,537 (scripture 34,639) | **+1 scripture record: `c15-v11-20` *Iob trigesimo primo* → Job 31 (body-ordinal, C)**, a citation the ledger could not read while its ordinal was split *trige- ⏎ simo* (item 146's join). Correct (Job 31:12 *Ignis est usque ad consumptionem devorans*). `index/citations.tsv` +1 row, `citation-qa-report.md` count line; **both committed** |
| `build-content.mjs` → `build-index-json.py` → `build-content.mjs` | **19 books, 2,449 / 2,449 translated** (both runs); crossref **1,944 cited / 11,661 backlinks**; authorities 89 / 441 / 19,855 | same | none |

The sheet expected the ledger unchanged "since the ledger reads the Latin"; the Latin joins are what moved it, by the one record above. Only `site/src/data/*` and `site/public/goto.json` (gitignored) were otherwise rewritten. `index/authorities.tsv` was **not** regenerated (0 rows for Cap. XXII–XXIV; owed before the deploy, ruling 159). `vercel build` not run; nothing deployed or pushed; no plate deleted; no `git stash`.

---

## WORK CLOSE — *Commentarius in Evangelium S. Lucae*, pp. 3–604

**The commentary on Luke is complete and closed.** 132 chunks (2 of division 0 — the Prologus and the Prooemium — and 130 pericopes over 24 capitula), pp. 3–604; **1,975 numbered paragraphs**; **7,413 apparatus entries**; **104 translator's notes**; **16 of 16 Corrigenda applied**; **323 runovers ledgered (280 gutter / 43 page)**; **28 `[so printed]`**; **one open `[?]`**: `bon-luc-c5-v12-16` p. 122 n. 11, the siglum list *A C G E [?]* (ruling 59; closable only from a second copy of Tom. VII, F or H). Eight gates, rulings 1–159; no `low` manifest row; `lucam.divisions` 0–24 and `KNOWN_TOTALS_VOL7` complete. The work ends at ¶ 66, p. 604R ~0.39, on *… in saecula saeculorum. Amen.*, no `EXPLICIT`; p. 605 is the Appendix half-title.

**Owed — each on Wilson's own OK, none done here:**

1. **`index/authorities.tsv` regeneration for Cap. XXII–XXIV** (0 rows today; ruling 38 D1): `python3 tools/build-authorities.py` → `python3.11 tools/build-index-json.py` → `cd site && node scripts/build-content.mjs`, then commit the regenerated `index/authorities.tsv`.
2. **Plates pp. 540–604 deletable** (ruling 158): `rm raw/vision/vol7/p-{540..604}.png` (65 files, ~245 MB); optionally pp. 88–471 too (384 files, 1,517 MB; check names against `ls` first).
3. **Push:** `git push origin master` (carries every unpushed commit; count in the resume note).
4. **Deploy** (after 1, a local build and Wilson's look at one Cap. XXII page, `c24-v44-53`'s last page and one `tr.` note): `npx vercel build --prod`, then `npx vercel deploy --prod --prebuilt --archive=tgz`; **one deploy per OK** (check with `npx vercel ls` before any second attempt).
5. The tool job J-1..J-12 + T-h (ruling 157), on Wilson's word; optional before the deploy for J-3's wrong edge only.

**Next work: the Appendix (ruling 7) — and it needs its scouting sheet first.** The *Expositio Threnorum* (~pp. 607–651; plates 605–607 on disk) opens with its own scouting sheet, a decisions-that-compound session (Fable-shaped): the chunk unit and its joints (item 145's question lands there, with Luke's four long rows as evidence), the title rule, the authorship framing (*saltem dubia*), which Luke rulings carry (register rows, the Corrigenda convention with p. 624's addendum, the `tr-` notes as ruling 133 leaves them, the citation form as ruling 132 leaves it, the heading ordinal), and whether the ruling numbering continues. Then the *Expositio Orationis Dominicae* (~pp. 652–655), shorter sheet. **No Appendix chunk before its sheet is ruled.**
