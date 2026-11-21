# Vol VII *Lucam* p. 604 WORK-CLOSE GATE (ruling 14's last gate): EVIDENCE SHEET

Compiled 2026-11-21 by a read-only agent, on Wilson's "run the gate". **Nothing here is settled. Wilson rules off this
sheet.** No file under `vol7/`, `tools/`, `site/`, `index/`, the manifest, the ruling file or the resume note was edited.
Nothing was pushed, deployed or stashed. No plate was looked at; nothing was deleted.

**Scope: two grounds.**
1. **The interval: the 13 chunks of pp. 540–604** (`bon-luc-c22-v1-13` → `bon-luc-c24-v44-53`; XXII 5 · XXIII 4 · XXIV 4;
   891 apparatus entries, 11 `tr-` notes; Pars III–IV).
2. **The whole work: all 132 *Lucam* chunks, pp. 3–604** (7,413 entries, 104 `tr-` notes), because ruling 14 makes this
   the last gate and whatever is uneven across the work is deployed uneven unless it is caught here.

Docket source: the consolidated items A–I at the top of `next-session-resume.md`, taken as a lead and checked against each
chunk's `## Notes` (builders' items (481)–(583), in square brackets below) and its text; every site count was re-taken by
script over `vol7/bon-luc-*.md`. Rulings 1–130 (`manual-review/vol7-pilot-setup.md`) and the repo `CLAUDE.md` bind; where a
builder's note says "the rule says", the ruling's own words were read. The passes draft
(`manual-review/vol7-lucam-p604-gate-passes-draft.md`) is folded in: its **N-1..N-7 are items 131, 148, 149, 150, 151, 146,
147; its W-1..W-5 are items 132, 133, 146, (the unlicensed splits, each under its own item), 154.**

**Every census is taken over the RENDERED region only:** the `## Latin` and `## English` bodies and the `**La.**` /
`**En.**` halves of `## Apparatus`. Frontmatter, `## Notes` and the `tr-` definitions are excluded (item 133 is the one
item about the definitions themselves). "¶" is the Quaracchi paragraph; "p. N n. M" an apparatus entry; "l. N" a line of
the chunk file. Douay checked against `~/douay-glossa/raw/DRC.json`. Scripts: scratchpad `g604/` (`regions.py`, `cen.py`,
`sm.py`, `ctx.py`, `parity.py`, `p3.py`, `ww.py`, `shape.py`, `ord.py`).

**The docket items are numbered 131–159, the numbers the rulings would take.** Each ends in a ⭐ recommendation and the
lines that would change. **"Approve all" changes 292 lines in 62 chunks:** 215 by one scripted conform run (item 132), 42
translator's-note definitions (item 133), 18 line joins (item 146) and 17 single English lines (items 131, 134, 137, 138,
148–151); one manifest cell; a new row and three scope clauses in ruling 32's table, and clauses in rulings 31, 47 and 95. No Latin
word, no `**La.**` half, no frontmatter field and no chunk boundary changes.

---

## THE FEW THAT MATTER

Seven items need Wilson's own judgment. The first three are the work-wide ones and they are the reason this gate is
larger than the p. 540 gate; none of the three was on the builders' docket.

| # | question | ⭐ recommendation | lines |
|---|---|---|---|
| **131** | The Eucharistic vocabulary, unruled: *conficere* "confect", *transsubstantiare* "transubstantiate", *eucharistia* "eucharist" lower case, *Sacramentum altaris* "the Sacrament of the altar", *Missa* "Mass", *calix* "chalice" | **ratify the set as the work's and the corpus's majority practice; "eucharist" lower case, as Quaracchi prints it; conform the one *confecit* "consecrated" in `c22-v1-13`** | 1 |
| **132** | Ten whole chunks of Cap. IX–XI, and three of Cap. XVII in part, cite Scripture as "John six" or "Romans the sixth" against the corpus rule "John, the sixth chapter" (`CLAUDE.md` l. 3501): ≈ 663 sites | **one scripted conform run, dry-run read first, before the deploy** (the Vol VI ruling 98 / 106 shape) | 215 |
| **133** | 42 of the 104 translator's notes tell the reader "(ruling 12 …)", "(rulings 50, 79)", "the `c4-v38-44` precedent" | **strike the ruling numbers and chunk ids from the reader-facing notes; keep each note's reason** | 42 |
| **134** | *fidei firmamentum* "the firmament of faith", in two rows' titles | **ratify "firmament" (the Douay's own word at Ps. 17:3); conform the one "firm support of faith" on old ground** | 1 |
| **135** | *probabilitas* "provability" in Cap. XXIV against "probable" at the work's 16 other sites | **ratify the split by sense, with a scope sentence** | 0 |
| **145** | The method question: three rows over 6 pp kept whole; the member-paragraph joint | **keep as built; do not rule the joint for Luke; hand the question to the Appendix scouting sheet** | 0 |
| **159** | What closing the work means: the deploy, the record, the Appendix | **close the work on the record; the deploy asked for separately, after items 132–133 and `authorities.tsv`; the Appendix is a pilot, not a continuation** | 0 |

---

### 131. The Eucharistic vocabulary ([489, 499, 508, 518, 523, 533, 540, 543, 545, 551, 558, 569, 576]) — ⭐ **ratify the set; "eucharist" lower case; *confecit* in `c22-v1-13` → "confected"** (1 line)

**No ruling covers it.** Ruling 12 has only "*mysterium* mystery / *sacramentum* sacrament". `CLAUDE.md` has no row for
*eucharistia*, *conficere*, *transsubstantiare*, *Sacramentum altaris* or *Missa* (grep: nothing in the key-terminology
or formulae tables). The renderings were set by `c22-v14-23`'s builder at item (489) and followed by every later chunk.

**The sites in Luke (all 132 chunks, rendered region):**

| Latin | La sites | English as built | off the set |
|---|---|---|---|
| *eucharistia* | 7: `c11-v1-4` ¶ 14, `c14-v12-15` ¶ 34, `c15-v25-32` ¶ 46 (old ground); `c22-v14-23` ¶¶ 19, 25, 30, p. 546 n. 8 | "eucharist", lower case, 7 of 7 | none |
| *conficere*, of the Sacrament | 10: `c22-v1-13` ¶ 10 ×2; `c22-v14-23` ¶ 25 ×5, ¶ 26, ¶ 28; `c23-v1-12` ¶ 14 | "confect" 8 | **`c22-v1-13` ¶ 10 ×2 "consecrated"** |
| *conficere*, other senses | 15 | "make up" (ointments, Ecclus. 38:7; a number; an opportunity; fables), the Douay's "wasted" (Lam. 1:13) | none (`c23-v44-56` ¶ 72 keeps the ointments off "confect", [543]) |
| *transsubstantiare* | 1: `c22-v14-23` ¶ 28 | "was transubstantiated" | none |
| *Sacramentum altaris* | 12 | "the Sacrament of the altar" 12 of 12 | none |
| *consecrare*, *consecratio* | 27 | "consecrate", "consecration" 27 of 27 | none (item 136) |
| *Missa* | 11 (the noun) | "Mass", capital, 11 of 11 | none |
| *calix* | 53 | "chalice" 38; "cup" 15, each a vessel in a verse the Douay has as "cup" (Matt. 23:25 / Luke 11:39; Mark 7:4; Ps. 10:7; Ps. 74:9; Prov. 23:30; Matt. 10:42; Apoc. 14:10) and Ambrose's gloss on it | none found |
| *Sacramentum / sacramentum* | 79 capital / 45 lower in the Latin | the English follows the print's capital at every site (three apparent mismatches are sentence-initial capitals inside a quotation) | none |

**Corpus practice, Vols I–VI (English bodies and **En.** halves, by script):**

| | Vol IV (*Sent.* IV, where d. 8–13 are the treatise) | Vol V | Vol VI | Vol VII |
|---|---|---|---|---|
| "Eucharist" / "eucharist" | 114 / 105 | 9 / 21 | 3 / 19 | 0 / 7 |
| Latin *Eucharistia* / *eucharistia* | 13 / 276 | 0 / 53 | 0 / 31 | 0 / 27 |
| "confect-" (for *confic-*) | 219 (284 La) | 7 | 8 | 10 |
| "transubstant-" / "transsubstant-" | 82 / 4 | 2 / 0 | — | 1 / 0 |
| "Sacrament of the altar" / "… of the Altar" / lower-case "sacrament of the altar" | 25 / 0 / 0 | 9 / 0 / 0 | 3 / 0 / 0 | 13 / 0 / 0 |
| "Mass" / "the mass" | 70 / 3 | 4 / 3 | 6 / 3 | 11 / 0 |
| "chalice" / "cup" | 65 / 5 | 4 / 2 | 38 / 12 | 38 / 15 |

So the corpus is settled on "confect", "transubstantiate" (one *s*), "the Sacrament of the altar" (capital S, lower-case
altar: 50 of 50), "Mass" and "chalice", and Luke agrees at every site but one. **The one thing the corpus has never
settled is the capital of "eucharist":** Vol IV, the treatise itself, is split almost evenly (114 / 105) although its
Latin is lower case 276 times in 289; Vols V–VII run two- or three-to-one lower case. Luke is 7 of 7 lower case, as
Quaracchi prints *eucharistia* in all 27 Latin occurrences of the volume.

**The defect (passes N-1).** `c22-v1-13` ¶ 10 (l. 132): *Et ideo de azymo **confecit*** … *et ideo dicunt, quod
**confecit** de fermentato* is rendered "he **consecrated** from the unleavened … they say that he **consecrated** from
the leavened", and the same paragraph's *sacrificii sui **sacravit** exordium* is "he consecrated the beginning of his own
sacrifice". One English word for *conficere* and *sacrare* in one paragraph, where the next chunk holds *consecravit* and
*confecerit* apart in one sentence (`c22-v14-23` ¶ 25: "the Lord **consecrated** and instituted the form of
**consecrating** … But as to how he **confected**, the opinion is fourfold"). The chunk was built before (489) was set;
its Notes do not record the site.

| alternative | cost |
|---|---|
| **(a) Ratify the set as built, as one row for ruling 32's table: "*eucharistia* 'eucharist' (lower case, as printed) · *conficere* (the Sacrament) 'confect'; of anything else 'make up' · *transsubstantiare* 'transubstantiate' · *Sacramentum altaris* 'the Sacrament of the altar' · *Sacramentum / sacramentum* capitalised as printed · *Missa* 'Mass' · *calix* 'chalice' (the Douay's 'cup' where the Douay has it) · *testamentum* 'testament'." Conform `c22-v1-13` l. 132: "he **confected** from the unleavened … that he **confected** from the leavened" (*sacravit* stays "consecrated")** | **1 line** (`c22-v1-13` l. 132, two words); Notes answered in `c22-v1-13` and `c22-v14-23` |
| (b) As (a) but "Eucharist" capitalised | + 7 lines in 4 chunks (`c11-v1-4` l. 131, `c14-v12-15` l. 94, `c15-v25-32` l. 72, `c22-v14-23` ll. 80, 98, 114, 228); sets the English against the print and against the "as printed" rule the same chunks follow for *Sacramentum* |
| (c) Ratify everything as built, ¶ 10 included | 0 lines; "consecrated" then stands for three Latin verbs in Cap. XXII |

**⭐ (a).** The rule for the capital is the one the work already follows for *Sacramentum*, *Missa*, *Pontifex*: the
print's. It does not reach back into Vols IV–VI: their mixed capital is a corpus question for a corpus pass, not this gate.

### 132. The Scripture-citation form (passes W-1; on no builder's docket) — ⭐ **one scripted conform run to "Book, the Nth chapter", dry-run read first** (215 lines in 15 chunks)

**The rule, in its own words.** `CLAUDE.md` l. 3501 (the scholastic-formulae table): "*Isaiae vigesimo quarto* (ordinal
Scripture citation, Vol VI *Ioannem*) → 'Isaias, the twenty-fourth chapter', never the bare 'the twenty-fourth' (Vol VI
ruling 98; the conform run over the whole work done at the p. 532 gate, ruling 106). A Psalm number is 'the Nth Psalm'".
Vol VII ruling 11: "Register carried unchanged from Vols V and VI." No Vol VII ruling varies it.

**The census (all 132 English bodies; passes § W-1):**

| form | example | sites | where |
|---|---|---|---|
| **A**, the rule | "John, the sixth chapter[^…]: «" | ≈ 6,700 | the other 117 chunks |
| **B**, cardinal | "of which Genesis eight[^p221-4]: «"; "Wisdom sixteen"; "First Corinthians ten" | ≈ 426 on 134 lines | **7 whole chunks:** `c9-v10-17` (48 sites / 16 lines) · `c10-v4-16` (81 / 25) · `c10-v17-24` (55 / 16) · `c10-v25-37` (64 / 23) · `c10-v38-42` (44 / 15) · `c11-v1-4` (58 / 19) · `c11-v5-13` (76 / 20) |
| **C**, bare ordinal | "Romans the sixth:"; "Matthew, the twelfth[^…]" | ≈ 237 on 81 lines | **3 whole chunks:** `c9-v18-27` (58 / 17) · `c11-v14-26` (92 / 23) · `c11-v27-32` (45 / 15); **mixed into form A:** `c17-v1-4` (11 / 7) · `c17-v5-10` (12 / 9) · `c17-v11-19` (13 / 8); singles at `c9-v28-31` l. 75 ("in Mark, the ninth,") and `c9-v46-56` l. 96 ("in Matthew, the eighteenth,") |

**≈ 663 sites on 215 lines in 15 chunks.** From Cap. IX ¶ 18 to Cap. XI ¶ 62 (pp. 221–299) ten consecutive chunks have
not one rule-form citation; a reader going through Luke 9–11 meets "John six", then "Romans the sixth", then "John six"
again, between chapters that read "John, the sixth chapter". The Latin is the same form throughout (*Ioannis sexto*).
The ground passed the p. 288 and p. 381 gates, whose censuses were by house word, not by formula; neither gate's papers
mention it. With form B goes the book name: "First Corinthians", "First Peter" (33 sites in 6 chunks: `c9-v10-17` 10,
`c10-v17-24` 5, `c10-v25-37` 2, `c10-v38-42` 7, `c16-v1-8` 6, `c24-v1-12` 3) against the work's "the first to the
Corinthians" (871).

**Precedent.** The Vol VI John work-close gate met the same thing (755 bare ordinals in 45 chunks), ran it as one
scripted conform with a dry run read first (435 lines), and closed (Vol VI rulings 98, 106;
`manual-review/vol6-ioannem-workclose-gate-evidence-sheet.md` § 1).

| alternative | cost |
|---|---|
| **(a) Run it now, as one bounded scripted job: forms B and C → form A in the 15 chunks' English bodies; "First Corinthians ten" → "the first to the Corinthians, the tenth chapter" in the same lines; Psalms to "the Nth Psalm". The script prints every before / after line; the dry run is read whole before anything is written; `validate-chunk.py`, the style scan and `build-citations.py` re-run after (the ledger reads the Latin body, so 49,537 / QA 213 should not move).** | **215 lines in 15 chunks** (the dry run fixes the figure; three regex false positives are already out). A Sonnet-shaped job with the dry run read by eye, or Opus; not Fable work |
| (b) Conform form B only (the cardinals read as slips; the bare ordinals read as style) | 134 lines in 7 chunks; leaves the form `CLAUDE.md` names "never" at ≈ 237 sites |
| (c) Record and deploy as built | 0 lines; the work goes live with three citation forms and the corpus rule broken in a tenth of its chunks |

**⭐ (a).** It is the largest item on the sheet and the most mechanical. The 9 "First / Second X" sites in `c16-v1-8` and
`c24-v1-12` stand in rule-form lines otherwise and are offered with (a) as its last step (≤ 9 more lines; not in the
total until the dry run shows them).

### 133. Translator's notes that cite rulings and chunk ids to the reader (passes W-2; on no builder's docket) — ⭐ **strike the internal references; keep each note's reason** (42 definition lines in 37 chunks)

**What stands on the page.** A `tr-` note renders in the reader's apparatus as the translator's own note ("tr.";
`site/src/components/text-reader.tsx` ll. 278, 320). **42 of the work's 104 notes cite a Vol VII ruling by number:**

| note | count | what the reader sees |
|---|---|---|
| `tr-pietas` | all 28 | "*pietas* is rendered 'piety' throughout, and *pius* 'pious' **(ruling 12: the six mercy nouns stay six words)**"; five add "; ruling 86" (`c15-v1-7`, `c15-v8-10`, `c15-v11-20`, `c15-v20-24`, `c15-v25-32`), `c16-v1-8` "; rulings 31, 86", `c24-v44-53` a closing "(ruling 31)" |
| `tr-lumen` | 7 | "(ruling 50; the `c4-v38-44` precedent, p. 110 n. 8)" (`c12-v8-12`, `c14-v16-24`; `c19-v29-35` "rulings 50, 79"); "(the rule reaches the editors' quotations, ruling 50)" (`c12-v35-48`); "(rulings 50, 79)" (`c18-v9-14`, `c21-v28-38`); "(rulings 32, 50, 79)" (`c24-v44-53`) |
| `tr-evangelizare` | 3 | "(rulings 18 and 29: the Douay's 'good tidings' stands where the Douay itself has it)" (`c5-v1-11`, `c17-v31-37`); "(rulings 12, 18)" and "(ruling 29)" (`c9-v1-9`) |
| `tr-corrigenda` | 2 | "as ruling 8 directs for addenda" (`c1-v5-17`); "which is also this chunk's title (ruling 4)" (`c10-v1-3`) |
| `tr-vacare` | 1 | "(ruling 32's *vacare a*)" (`c11-v14-26`) |
| `tr-excessus` | 1 | "(the `c9-v28-31` note; ruling 67)" (`c21-v28-38`) |

Eleven notes also say "this chunk" / "the chunk's". The reader has no ruling 12, no chunk and no `c4-v38-44`. The other
62 notes (every `tr-praeceptor`, 22 of 29 `tr-lumen`, 11 of 12 `tr-vacare`) carry no such reference and read cleanly,
which is the proof that the reference is not needed. The notes for pp. 3–540 are live on the site now. No gate ruled on
it: rulings 31, 49, 50, 69, 99 and 110 fix where the notes go and what they claim, and ruling 110's own drafted note
(`c21-v5-11`) cites nothing.

| alternative | cost |
|---|---|
| **(a) In each of the 42 definitions strike the ruling number and the chunk id; keep the reason in plain words. The standard `tr-pietas` parenthesis becomes "(the commentary's six words for mercy stay six words in English)"; "; ruling 86" and "(ruling 31)" are struck; `tr-lumen`'s "(ruling 50; the `c4-v38-44` precedent, p. 110 n. 8)" becomes "(as at p. 110 n. 8, on Luke 4:38–44)"; "this chunk" becomes "this pericope"; the remaining notes are reworded one by one in the same way and listed line by line in the apply report.** | **42 lines in 37 chunks** (the 21 `tr-pietas` that carry only the standard parenthesis are one mechanical replacement; the other 21 are hand edits). Definition lines only: no anchor, no body, no count changes; `tr-` notes stay 104 |
| (b) Strike the numbers only where the note is otherwise unchanged; leave "this chunk" | same 42 lines; "this chunk" stays in 11 |
| (c) Leave as built | 0 lines; the internal register stays on the page |

**⭐ (a).** The 42 lines (file : line): `c1-v46-56`:293 · `c1-v5-17`:409 · `c2-v25-35`:366 · `c5-v1-11`:474 ·
`c7-v1-16`:606 · `c7-v17-23`:348 · `c7-v36-50`:458 · `c8-v40-48`:340 · `c9-v1-9`:345 · `c9-v37-45`:320 · `c10-v1-3`:202 ·
`c11-v14-26`:612 · `c12-v8-12`:231 · `c12-v35-48`:562, 564 · `c13-v10-17`:386 · `c13-v31-35`:316 · `c14-v16-24`:398 ·
`c15-v1-7`:427 · `c15-v8-10`:218 · `c15-v11-20`:403 · `c15-v20-24`:321 · `c15-v25-32`:300 · `c16-v1-8`:378 ·
`c17-v11-19`:349 · `c17-v31-37`:325 · `c18-v1-8`:330 · `c18-v9-14`:442, 444 · `c19-v1-10`:401 · `c19-v29-35`:352, 354 ·
`c19-v41-48`:450 · `c21-v28-38`:338, 340 · `c22-v1-13`:418 · `c22-v39-46`:246 · `c22-v47-71`:616 · `c23-v13-31`:476 ·
`c23-v32-43`:474 · `c24-v44-53`:302, 304. Vols V–VI were looked at for scale only: two `tr-` definitions in Vol VI cite
a ruling, none in Vol V; not this gate's ground.

### 134. *fidei firmamentum* "the firmament of faith" ([567, 577]) — ⭐ **ratify "firmament"; *firmitas* "firmness" beside it stands; conform `c16-v22-31` p. 424 n. 6** (1 line)

**The sites.** *firmamentum* stands at 10 La sites in the work:

| site | Latin | English | |
|---|---|---|---|
| `c24-v33-43` ¶ 42 (l. 77) | *apparitionis infallibilitas in fidei firmamentum* | "for the firmament of faith" | the dividing sentence |
| `c24-v33-43` p. 598 n. 4 (l. 125) | *Codd. hic fidei fundamentum pro fidei firmamentum* | "*fundamentum* ('the foundation of faith') for *firmamentum* ('the firmament of faith')" | the variant needs two English words |
| `c24-v44-53` ¶ 56 (l. 72), `title_la` / `title_en` | *infallibilitatem in fidei firmamentum. Est autem firmitas apparitionis per duo* | "their infallibility, for the firmament of faith. Now the firmness of the apparition" | the row's title |
| **`c16-v22-31` p. 424 n. 6 (l. 406)** | ***vetus testamentum esse fidei firmamentum*** | "**the firm support of faith**" | the same phrase, old ground |
| `c2-v21-24` ¶ 49 | *ad firmitatem spei, in qua factum fuit firmamentum* | "the firmness of hope, on which the firmament was made" | the second day; "firmament" |
| `c21-v25-27` ¶ 41 ×2 | the sky | "firmament" | |
| `c8-v11-21` ¶ 19, p. 194 n. 6 | Wis. 4:3 *stabile firmamentum* | "fast foundation" | the Douay's verse |
| `c15-v25-32` ¶ 44 | I Tim. 3:15 *columna et firmamentum veritatis* | "the pillar and ground of the truth" | the Douay's verse |

The builder's worry was that *firmamentum* "firmament" and *firmitas* "firmness" break one root in ¶ 56. They do not:
"firm-ament" and "firm-ness" show the root as *firm-amentum* and *firm-itas* do. *firmitas* is "firmness" at 18 of 18
sites in the work. The real question is whether English "firmament" can mean a thing that makes firm. **The Douay uses it
so:** Ps. 17:3 *Dominus firmamentum meum* "The Lord is my **firmament**, my refuge". And the variant note at p. 598 n. 4
needs a word that is not "foundation".

| alternative | cost |
|---|---|
| **(a) Ratify "the firmament of faith" at the four interval lines and both titles; conform `c16-v22-31` l. 406 "the firm support of faith" → "the firmament of faith". Scope sentence for ruling 32's table: "*firmamentum* 'firmament' (the sky; and a thing that makes firm, the Douay's sense at Ps. 17:3); the Douay's word at a verse (Wis. 4:3 'foundation', I Tim. 3:15 'ground'); *firmitas* 'firmness'; *fundamentum* 'foundation'."** | **1 line** (`c16-v22-31` l. 406) |
| (b) "the strengthening of faith" (or "the mainstay") at the interval's sites | 4 lines + 1 `title_en` in 2 chunks + `c16-v22-31`; loses the visible *firmamentum / firmitas* pair in ¶ 56 and reads *in fidei firmamentum* as an action noun, which it may be |
| (c) Ratify the interval, leave `c16-v22-31` | 0 lines; one phrase, two renderings, undisclosed |

**⭐ (a).** (b) is the more natural English and is Wilson's to prefer; the work's register (lumen, contuit, dilection) has
gone the other way every time.

### 135. *probabilitas / probabilis* "provability / provable" ([567, 577]) — ⭐ **ratify the split by sense, with a scope sentence** (0 lines)

**Census, all 132:** *probabilis*, *probabiliter*, *probabilitas* at 20 La sites. Sixteen on old ground, every one an
opinion or a reading weighed (*probabile est*, *probabilius*, *probabiliter*): "probable", "more probable", "probably",
16 of 16. Four in Cap. XXIV: `c24-v33-43` ¶ 42 *apparitionis probabilitas in argumentum* "the provability of the
apparition, as an argument"; ¶ 49 *apparitionis probabilitatem et certitudinem probabilem. Dupliciter autem **probari**
habet* "the provability of the apparition and a provable certitude. Now body and spirit can be **proved**"; p. 599 n. 10
(the variants, glossed "provable"); `c24-v44-53` ¶ 56 "their provability as an argument" (and its `title_en`).

¶ 49 decides it: Bonaventure sets *probabilitas* beside *certitudo* and explains it at once by *probari*. "A probable
certitude" would say the opposite of what he says, and "the probability of the apparition" would make the risen Christ
likely. (*approbabilis* "approvable", three old-ground sites, is another word.)

| alternative | cost |
|---|---|
| **(a) Ratify as built. Scope sentence for ruling 32's table: "*probabilis* 'probable' of an opinion or a reading; 'provable' / *probabilitas* 'provability' where the thing is what can be proved (*probari*) (Cap. XXIV ¶¶ 42, 49, 56)."** | **0 lines** |
| (b) "probability / probable" throughout | 3 lines + 1 `title_en`; "a probable certitude" |
| (c) "demonstrability" | 3 lines + 1 title; a word the work uses nowhere, and it drifts from *probari* "prove" |

**⭐ (a).**

---

## UNRULED REGISTER QUESTIONS (items 136–142)

### 136. *consecrare*, *sacrare* ([558, 576]) — ⭐ **ratify "consecrate" for both** (0 lines)

**Census, all 132:** 32 La forms. *consecrare / consecratio* "consecrate / consecration" at all 27 (the Sacrament:
`c22-v14-23` ¶¶ 19, 25, 28, 30; `c22-v1-13` ¶ 8; `c24-v13-32` ¶ 18 and p. 597 n. 2 *Christum hic consecrasse* "that Christ
consecrated here"; of persons, temples, days elsewhere). *sacrare*: `c22-v1-13` ¶ 10 *sacravit* and `c24-v44-53` ¶ 66
Augustine's *Dominicus dies … sacratus* "consecrated"; `c8-v1-10` p. 193 n. 4 *sacrata* "consecrated". The adjectives
*sacratissimus*, *sacratior* are "most sacred", "more sacred" (`c7-v36-50` ¶ 65, `c11-v42-54` p. 309 n. 4). No site sets
*sacrare* against *consecrare*.

**⭐ Ratify; one clause in item 131's row: "*consecrare*, *sacrare* 'consecrate'; *sacratus* as a plain adjective
'sacred'."** With item 131's one line the three verbs of Cap. XXII ¶ 10 are then two English words, as they should be
(*conficere* apart; *sacrare* with *consecrare*).

### 137. *divulgatio / divulgare* ([550, 578]) — ⭐ **"spread abroad" at the two off-row sites** (2 lines)

**The row.** Ruling 32's table: "*divulgare* … 'spread abroad'". **Census, all 132:** 28 La sites; "spread abroad /
spreading abroad" at 23, Luke 1:65 "noised abroad" ×2 (the Douay's lemma, `c1-v57-66` ¶ 117), and two off the row:

- `c24-v1-12` ¶ 1 (l. 102): *de divulgatione certitudinis veritatis* "the **divulging** of the certitude of the truth",
  which names the very member that `c24-v44-53`'s 602L heading then calls "the spreading abroad of the truth already
  known". One member of Pars IV, two names, three chunks apart. The builder recorded it [550].
- **`c2-v1-7` ¶ 1 (l. 101):** *per pastores manifestata et divulgata* "manifested and **divulged** by the shepherds",
  where the next chunk's heading and ¶¶ 32, 37, 39 read "spread abroad" for the same *divulgata* (`c2-v15-20`). Old
  ground; in no Notes; found by the census.

**⭐ Conform both:** `c24-v1-12` l. 102 "the **spreading abroad** of the certitude of the truth"; `c2-v1-7` l. 101
"manifested and **spread abroad** by the shepherds". **2 lines in 2 chunks.**

### 138. *comprehensio* of the arrest against ruling 32's row ([517, 524]) — ⭐ **a scope clause for the arrest; conform `c22-v1-13` ¶ 2** (1 line)

**The row** reads "*comprehendere* … 'lay hold of'" (ruling 32, the p. 88 gate; its sites are Simeon's taking the Child, `c2-v25-35`
¶¶ 64–65, and Phil. 3:12 at `c18-v28-43` ¶ 48). **Census, all 132, 67 La forms of the verb and noun:**

| sense | English | sites |
|---|---|---|
| the mind's grasp | "comprehend / comprehension" | 30 (`c10-v17-24`, `c11-v1-4`, `c17-v20-30` …) |
| laying hold (Simeon; Phil. 3:12; I Cor. 9:24) | "lay hold of" | 6 |
| **the arrest of Christ, Cap. XXII–XXIII** | **"apprehend / apprehension"** | **23**, from the lemma Luke 22:54 *Comprehendentes autem eum* (the Douay: "And apprehending him") through the two 559L headings, ¶¶ 59, 60, 64, 67, 75 and the back-references of `c23-v1-12` ¶ 1, `c23-v13-31` ¶ 16, `c23-v32-43` ¶ 37, `c23-v44-56` ¶¶ 53, 60 |
| the same arrest, announced | "he was **laid hold of**" | **1: `c22-v1-13` ¶ 2 (l. 108)** *in sero diei Iovis comprehensus* |
| other seizures, old ground | "seize" | 5 (`c5-v17-26` ¶ 56 the Douay's Luke 5:26; `c11-v42-54` ¶ 95 Peter; `c20-v19-26` p. 509 n. 12 and `c20-v27-40` ¶ 46, of Christ; `c21-v20-24` ¶ 31) |

The noun follows the Douay's lemma, which is the work's standing practice (ruling 53: "an echo of the lemma follows it";
ruling 108). `c23-v1-12` saw the conflict with the row and recorded it without resolving it [524].

| alternative | cost |
|---|---|
| **(a) Add the clause to ruling 32's row: "*comprehendere* 'lay hold of'; of the mind 'comprehend'; the arrest of Christ in Cap. XXII–XXIII 'apprehend / apprehension', the Douay's word at Luke 22:54." Conform `c22-v1-13` l. 108: "he was **apprehended**".** | **1 line**; the two Cap. XX "seized" stay (they stand before the lemma and are ordinary English; recorded) |
| (b) As (a), and the two Cap. XX sites of Christ's seizure to "apprehend" | 3 lines in 3 chunks |
| (c) Conform the 23 to the row: "the laying hold of Christ" | ~14 lines in 5 chunks and two headings; against the Douay lemma the prose is expounding |

**⭐ (a).**

### 139. *virtuosus*: "powerful" / "virtuous" ([528, 535]) — ⭐ **ratify the split by sense; one sentence in ruling 47** (0 lines)

**The docket's framing is too narrow.** It sets `c23-v13-31` ¶ 36 *Quia virtuosum* "Because *powerful*" (the green wood:
*lignum vitae*, Apoc. 22:2 "the leaves of the tree for the healing of the nations") against `c23-v32-43` ¶ 48 *Hoc enim
virtuosum est* "For this is virtuous" (to bless those who curse). **Census, all 132: *virtuosus* at 20 La sites, "virtuous"
12, "powerful" 6, five of them already on old ground** (`c13-v10-17` ¶¶ 21, 25 and p. 343 n. 1; `c14-v1-6` ¶ 7;
`c17-v11-19` ¶ 34; not re-read site by site here: they passed the p. 381 and p. 472 gates). The adjective has been split by sense since
Cap. XIII and passed two gates so.

**⭐ Ratify both sites. One sentence added to ruling 47: "*virtuosus* follows its noun: 'powerful' where the *virtus* is
power, 'virtuous' where it is the moral virtue."** 0 lines.

### 140. *poena* "pain" at `c23-v13-31` ¶ 30; *punitio* beside *poena* ([529]) — ⭐ **ratify "pain" as ruling 95's fourth region; *punitio* "punishment" stands** (0 lines)

**Ruling 95, in its own words:** "*poena* → 'pain(s)' stands in those three regions only" (`c13-v22-30` ¶¶ 59–60 *poena
sensus / poena damni*; `c16-v19-22` p. 417 n. 12, Lazarus's sores: "bodily …, no penal sense").

**The new site.** `c23-v13-31` ¶ 30 (l. 138): Simon of Cyrene figures *accidiosos, qui crucem portant cum murmure, poena
et violentia* "those given to acedia, who carry the cross with murmuring, **pain** and violence". The three nouns name how
the slothful man carries: grumbling, painfully, under compulsion. Nothing is punished; "with murmuring, punishment and
violence" is not what the Latin says. It is ruling 95's exception exactly (no penal sense). Job 16:11 *satiati sunt poenis
meis* "they are filled with my pains" (`c22-v47-71` ¶ 75) is the Douay's verse and needs no ruling. Every other *poena*
of the interval is "punishment" (ruling 119's three sites in `c23-v32-43` among them).

***punitio.*** Nine La sites in the work, "punishment" at 9 of 9; in `c23-v13-31` at ¶¶ 20 and 26, with *poena*
"punishment" at ¶¶ 25 and 27. **No sentence in the work sets the one against the other**: they share a paragraph once (`c6-v32-38` ¶ 91: *sempiterna manet
punitio … poenam comminatur aeternam*), as synonyms, both "punishment". Nothing leans on the difference and no reader is misled. "Penalty" is *supplicium*'s (ruling 94) and is not free.

| alternative | cost |
|---|---|
| **(a) Ratify both. Ruling 95's sentence becomes "… stands in those four regions only", adding `c23-v13-31` ¶ 30 (carrying the cross *cum poena*: toil, no penal sense). Record: *punitio* "punishment" (the act), sharing the word with *poena*; if a later text sets them in one sentence, "punishing" is the reserve.** | **0 lines** |
| (b) ¶ 30 → "punishment" | 1 line; wrong sense |
| (c) *punitio* → "punishing" at the nine sites | 9 lines in ~6 chunks, for a collision that occurs in no sentence |

**⭐ (a).**

### 141. `tr-pietas` inside an apparatus note (`c24-v44-53` p. 602 n. 4); ¶ 51's *mons pietatis* ([575, 507]) — ⭐ **ratify the reach; no note at ¶ 51** (0 lines)

**The site.** `c24-v44-53` has one *pietas*, and it is in the editors' quotation of the Gloss (from Bede) at p. 602 n. 4:
*hoc maxime indicio **divinae pietatis** ad spem veniae provocentur* "by this token of the divine piety[^tr-pietas]". The
builder anchored the note in the **En.** half. **It is the only `tr-pietas` of the work's 28 not anchored in a body.**

**The rulings.** Ruling 31: the note "goes at the first site of ANY chunk where the *pietas* is God's". It does not say
"in the body". Ruling 50 took `tr-lumen` into the apparatus in terms ("the *lux* / *lumen* rule reaches the editors'
quotations in the apparatus"; six `tr-lumen` stand so), ruling 68 did the same for `tr-vacare`, ruling 23 for the
Corrigenda. The work-wide scan finds no chunk where an explicit divine *pietas* stands only in the apparatus and has no
note, so the practice has no counter-example to conform to; this is the first such site.

`c22-v39-46` ¶ 51 (l. 62): the Mount of Olives *mons erat Olivarum et unctionis et pietatis, ex qua debet Deus orari* "the
mount of Olives, and of anointing, and of piety, out of which God ought to be prayed to". The *pietas* is the disposition
out of which a man prays: the pray-er's. The chunk's own `tr-pietas` stands at ¶ 58, its first divine site.

**⭐ Ratify both as built. One clause for ruling 31: "the first site, in the body or in an editors' quotation in the
apparatus (ruling 50's reach)."** 0 lines. (The note's "(ruling 31)" goes under item 133.)

### 142. The other single questions (resume item 10) — ⭐ **ratify each as built** (0 lines)

Each was read at its site; none needs an edit, and none needs more than a line of record.

| site | as built | why it stands |
|---|---|---|
| `c22-v24-38` ¶¶ 34–35 *contentio* [497] | "strife" in the prose; "contention(s)", "contentious", "quarrels" in the four adduced verses | Luke 22:24 is the Douay's "And there was also a strife", and the prose echoes its lemma (ruling 53); the four verses keep the Douay where nothing leans (ruling 28). Work-wide *contentio* is "contention" 17 / "strife" 14, each by its verse |
| `c24-v1-12` ¶¶ 1–2 Luke 24:1 *Una Sabbati* [549] | "on one of the sabbath", with Matt. 28:1 and Mark 16:9 "the first of the sabbath" | ¶ 2 expounds the *una* and Theophylact's note (p. 587 n. 9) glosses it; ruling 20. `c9-v46-56` p. 246 n. 8 keeps the Douay's "the first day of the week" at Mark 16:2, in an apparatus quotation where nothing leans: ruling 28's split, now recorded |
| `c23-v1-12` ¶ 12 II Tim. 3:8 *Ioannes et Mambres* [522] | "Joannes and Mambres" | Quaracchi prints *Ioannes*; ruling 35 gives the Douay's spelling "at" a name the Douay has, and the Douay's "Jannes" is another reading, not another spelling. Recorded |
| `c23-v13-31` ¶ 36 *lignum* [528] | "wood" (Luke 23:31 *in viridi ligno*, the lemma, and its exposition); "tree" (*lignum vitae*, the Douay's verses) | work-wide "tree" 62 / "wood" 22, each by its verse; ruling 28 |
| `c23-v44-56` ¶ 64 *sindon* / *byssus* [543] | "fine linen" / "byssus" | the distich sets the two words in one line; elsewhere *byssus* keeps the Douay's "fine linen" (Luke 16:19). Ruling 28 |
| `c24-v33-43` ¶ 51 *per potestatem … per virtutem* [568] | "by power … by power" | ruling 47 as written; no verse supplies a pair. Recorded as the rule's cost |
| `c22-v47-71` ¶ 64 *potentia* beside *virtus* [517] | *virtus Salvatoris* "the power of the Saviour"; *eius potentia* "his *might*" | ruling 47's tie-break covers only the faculty ("potency"); here three *virtutes* (*potentiae, patientiae, beneficentiae*) are divided and "the power of power" will not do. **One clause for ruling 47: "*potentia* as a member under *virtus* 'might'."** |
| `c22-v1-13` ¶ 2, `c23-v44-56` ¶ 66 *dies Iovis*, *dies veneris* [543] | "the day of Jove", "the day of Venus"; *dies dominicus* "the Lord's day" | ¶ 66 explains *parasceve* by *dies veneris*; the planetary name is the Latin's. (The hymn rubric *pro die Dominica* "for Sunday", p. 562 n. 11, is liturgical usage in an apparatus note.) |
| `c23-v32-43` *pontifex* [536] | "pontiff" in the prose; the Douay's "high priest(s)" in verses | work-wide "pontiff" 20, "high priest" 11 (counts only; the old-ground sites were not re-read) |
| `c23-v44-56` ¶ 54 `tr-lumen` at the eclipse [544] | "lumen" + note | ruling 32's row is "*lumen* in Bonaventure's prose"; the sun's *lumen* failing is his prose and *lux* stands by. No sense exception is wanted |
| `c22-v47-71` Luke 22:56 *ad lumen* [516] | "light" | the verse, nothing leans (the Vol V test; ruling 78) |
| `c24-v44-53` ¶ 58 Ps. 118:18 *Revela oculos meos* [574] | "Open thou my eyes" | ¶ 58's own word is *aperuit* / *aperiat*, which "Open" serves; Dan. 2:22's *revelat* follows as "revealeth" |
| `c22-v14-23` ¶ 27 Lam. 3:20 *Memoria memor ero* [491] | "I will be mindful and remember" | the Douay; "memory" stands in the sentence that introduces it |
| `c22-v14-23` Wis. 2:19 *tormento* [492] | "tortures" | the Douay |
| `c22-v24-38` *sollicitare ad cautelam* [497] | "stir up to caution" | ruling 111's "caution" |

---

## STRUCTURAL / MANIFEST (items 143–145)

### 143. The `headings` cell of `c22-v47-71` ([513]; passes 3a) — ⭐ **add the 559L t3** (the gate's manifest edit; 0 chunk lines)

The chunk has five `####` headings (ll. 29, 34, 38, 60, 88): the 558R italic t2, **the 559L t3 *De comprehensione Christi
dicuntur duo.***, the 559L t4 *De modo comprehensionis quatuor.* (the title), the 561L t4, the 563L t3. The manifest cell
reads `t2@558R (italic);t4@559L;t4@561L;t3@563L`: the t3 is missing. The span, the title (the lowest heading of the
stack, ruling 22) and the END are unaffected.

**⭐ Correct the cell to `t2@558R (italic);t3@559L;t4@559L;t4@561L;t3@563L`** (ruling 34 / 100: the gate's edit). The
other twelve `headings` cells equal their chunks' heading counts.

### 144. Ruling 39's five promotions and the three `low` decisions ([481, 488, 513, 565, 573]) — ⭐ **ratify all five as built; no alternative taken** (0 lines)

Stage 7 drew five rows `low` in three decisions (`lucam-chunk-manifest-notes.md` § Stage 7, "`low` rows (5, three
decisions)"). Each builder read both boundary plates, found them as drawn and promoted its own `confidence` cell. **No
`low` row remains anywhere in the manifest.**

| decision | rows | as built (est. pp) | alternatives recorded | why the built cut stands |
|---|---|---|---|---|
| 1 Cap. XXII | `c22-v1-13` · `c22-v14-23` | ¶¶ 1–18 · 19–33 (4.7 + 5.1) | (a) ¶¶ 1–7 · 8–33 (2.2 + 7.6): the two headings exactly; (b) three rows (2.2 / 2.6 / 5.1) | ¶ 19 is ¶ 8's own named second member and opens on its lemma; (a)'s first piece is under 2.7 and its second over 6, (b) has two under |
| 2 Cap. XXII | `c22-v47-71` | ¶¶ 59–84 whole (~7.1) | (a) cut at the 563L t3, ¶ 75 (4.5 + 2.6); (b) a member-paragraph cut at ¶ 69 (3.0 + 4.1) | (a) is under the test by less than the estimate's error; (b) is the joint item 145 asks about |
| 3 Cap. XXIV | `c24-v33-43` · `c24-v44-53` | ¶¶ 42–55 · 56–66 (2.9 + 3.5) | (a) ¶¶ 42–59 · 60–66 (4.1 + 2.3): the two t2s exactly; (b) ¶¶ 42–66 whole (~6.4) | ¶ 56 is ¶ 42's named third member on its lemma and ¶ 60 confirms it; (a) leaves the work's last piece under the test |

The one alternative with something to be said for it is **2(a)**: 4.5 + 2.6 at a real heading, Bonaventure's own two
*concomitantia*. Against it: both pieces are built as one chunk of 99 entries with its seams, ledger rows and `section`
numbers, and 2.6 is under the rule's 2.7. Taking it now means splitting a built chunk, two manifest rows, the census and
runover ledgers, sections 5 → 5–6 in Cap. XXII, and re-running the suite.

**⭐ Ratify the five promotions and all three decisions as built.** 0 lines.

### 145. THE METHOD QUESTION: three rows over 6 pp kept whole (stage-7 notes; `c24-v13-32`'s block) — ⭐ **keep as built; do not rule the member-paragraph joint for Luke; the Appendix scouting sheet takes the question** (0 lines)

**What happened.** Every stage of the manifest cut only at headings and at lemma + *Post …* divisio paragraphs. In stage
7 the headings stand close together, so few cuts were licensed and three rows came out over the 6 pp line with no licensed
joint leaving two pieces ≥ 2.7: `c23-v32-43` (~6.0 est.; 84 entries), `c23-v44-56` (~6.2; 84), `c24-v13-32` (~6.5 est.,
**built at ~7.5**; 82), beside `c22-v47-71` (~7.1; 99, item 144). All four are under ruling 1's cap of 8. The stage-7
drafter listed, for each, a cut at a **member paragraph** of an un-numbered subdivisio (*Secundo quantum ad …*), which
would give two pieces over 2.7, and said in terms that this is "a new `opens_on` kind and a title rule for it … his call,
not the drafter's."

**What is actually at stake.** Not correctness: all four chunks pass every check, and a 7-page chunk reads on the site as
one long page. The cost of a long chunk is to the builder (context, the incremental-append discipline) and to the reader's
page weight; the cost of a member-paragraph cut is a chunk whose title is not a heading or a lemma sentence but "Secondly,
as to the honour of the burial, he subjoins …", and a boundary Quaracchi does not mark typographically at all.

| alternative | cost |
|---|---|
| **(a) Keep all four as built. Rule nothing for Luke: the work is closed and its 132 boundaries are Bonaventure's printed joints throughout. Carry the question, with these four rows as its evidence, to the Appendix scouting sheet (ruling 7 leaves "nothing about their chunking … ruled"), where the genre's own joints are read first.** | **0 lines** |
| (b) Rule the member-paragraph joint now as a general licence (new `opens_on` kind; title = dividing words + lemma) and leave Luke as built | 0 lines now; a rule made without its first application in view, on a different genre than the one it will next meet |
| (c) Rule it and re-cut the four rows | 4 chunks → 8; 4 manifest rows → 8; ids, sections, ledgers, citations, the site index; a re-run of this gate's passes over them |

**⭐ (a).** The *Expositio Threnorum* is ~45 pp of a different kind of text (verse-by-verse on an alphabetic poem); whether
it has member paragraphs at all is for its plates to say.

---

## DEFECTS IN BUILT CHUNKS, FOUND BY THE SHEET (items 146–151; none is on the builders' D-list, which is empty)

The resume says "DEFECTS IN ALREADY-BUILT CHUNKS: none recorded by the stage-7 builders beyond item 12's manifest cell."
The passes found seven in the interval (N-1..N-7; N-1 is item 131) and, on the work-wide half, three classes (W-1..W-3;
W-1 and W-2 are items 132 and 133). Three of the interval's stand in their chunks' Notes as "house words": the builder
disclosed the rendering, and the ruling it contradicts was not read.

### 146. Hyphenated words broken across a hard line (passes N-6, W-3) — ⭐ **join all eighteen** (18 joins in 13 chunks)

**The shape.** A line of a body ends on a hyphen and the next line carries the rest of the word, with **no
`<!-- page N -->` between** (the page-turn hyphen, `word-` / marker / `rest`, is the house form and the site rejoins it;
that shape is not counted here). These are column breaks the builder left in. The site's data file keeps the newline
(`content.json`: `mu-\nlierem`, `significa-\ntur`), and a browser shows a newline inside a paragraph as a space:
**"mu- lierem"**.

| chunk | line | as built | joined |
|---|---|---|---|
| **`c24-v1-12`** (interval) | La 80 / 81 | *non privat mu-* ⏎ *lierem laude* | *non privat mulierem laude* |
| `c1-v5-17` | La 80 | *significa-* ⏎ *tur* | *significatur* |
| `c2-v36-39` | La 41 | *hono-* ⏎ *randa* | *honoranda* |
| `c5-v12-16` | La 56 · La 71 · **En 129** | *no-* ⏎ *cere* · `*mor-` ⏎ `*bum leprae;*` · `*dis-` ⏎ `*ease of leprosy;*` | *nocere* · `*morbum leprae;*` · `*disease of leprosy;*` (the stray second asterisk goes with the join) |
| `c6-v39-49` | La 80 | *Fo-* ⏎ *dere* | *Fodere* |
| `c8-v34-39` | La 51 | *Sal-* ⏎ *vatori* | *Salvatori* |
| `c9-v1-9` | La 58 | *fer-* ⏎ *rent* | *ferrent* |
| `c10-v4-16` | La 77 · 90 | *enar-* ⏎ *rari* · *mira-* ⏎ *cula* | *enarrari* · *miracula* |
| `c11-v27-32` | La 60 | *col-* ⏎ *ligitur* | *colligitur* |
| `c11-v42-54` | La 36 · 49 · 82 | *prima-* ⏎ *tus* · *contumelio-* ⏎ *sum* · *Chrysosto-* ⏎ *mus* | *primatus* · *contumeliosum* · *Chrysostomus* |
| `c12-v8-12` | La 41 | *misericor-* ⏎ *diam* | *misericordiam* |
| `c12-v49-59` | **En 105** | "the twenty-" ⏎ "sixth chapter" | "the twenty-sixth chapter" (the hyphen is the word's own and stays) |
| `c15-v11-20` | La 45 | *trige-* ⏎ *simo* | *trigesimo* |

Sixteen Latin, two English; one in the interval, seventeen on old ground that `validate-chunk.py`, the style scan and six
gates passed (the gates' parity checks compare La with En, and here the two usually agree in having the break or the
English simply has none). **Not seen in a browser** (this machine's browser tools are out); the evidence is the newline in
the built data and the site's paragraph code, which joins only at page markers (`site/src/lib/paragraphs.ts`).

**⭐ Join all eighteen: each pair of lines becomes one line, the break hyphen dropped (kept at "twenty-sixth").** 18 joins
in 13 chunks; no word changes. **Tool item:** a `validate-chunk.py` check for "line ends in a hyphen and the next line is
not a page marker" would have caught every one (item 157, T-h).

### 147. Stray hard line breaks inside a Latin paragraph (passes N-7) — ⭐ **record, ruling 121's shape** (0 lines)

`c24-v1-12` Latin ll. 53/54 (¶ 5: *… nomen, quod est* ⏎ *super omne nomen »*); `c24-v44-53` Latin ll. 45/46 (the
un-numbered member below ¶ 60), 54/55 (¶ 63), 63/64 (¶ 66); and `c24-v44-53` l. 69, a blank line between `## English` and
its first page marker. A single newline renders as a space, so nothing shows on the page. Ruling 121 recorded the same
shape in four English lines of Cap. XIX / XXI and left them. Old ground has 68 such Latin and 42 English breaks in 27 and
21 chunks (the passes' count), all mid-paragraph.

**⭐ Record.** If item 146's joins are scripted, the same pass can join these four at no further review cost (not in the
total; Wilson's to add).

### 148. *incredulitas* "incredulity" in `c24-v1-12` (passes N-2) — ⭐ **"unbelief"** (3 lines)

**Ruling 55:** "*credulitas* → 'belief', WORK-WIDE; *incredulitas* 'unbelief'." Census, all 132: 50 La sites, "unbelief"
at 47. The three others are this chunk's: ¶ 9 (l. 136) the angels *arguunt incredulitatem* "reprove **incredulity**";
¶ 14 (l. 154) Gregory's *non tam illorum incredulitas quam nostra … futura firmitas* "not so much their **incredulity**";
p. 591 n. 1 **En.** (l. 374) the variant glossed "their **incredulity**" (the anchor of ¶ 14's own quotation). None is a
Douay verse. The chunk's Notes list "*incredulitas* 'incredulity'" among its house words.

**⭐ Conform:** l. 136 "reprove **unbelief**"; l. 154 "not so much their **unbelief**"; l. 374 "('their **unbelief**')".
**3 lines.**

### 149. *benignitas* "benignity" in `c23-v32-43` (passes N-3) — ⭐ **"kindness"** (2 lines)

**Rulings 12, 32, 45:** *benignitas* "kindness", "into quotations too". Census, all 132: 66 La sites, "kindness" at 63.
The others: `c23-v32-43` ¶ 37 (l. 88) the divisio's third member *benignitas crucifixi* "the **benignity** of the
Crucified" and ¶ 41 (l. 98) its resumption (the marginale *Benignitas Crucifixi.* is in the Notes, not rendered); and `c12-v1-7`
¶ 2 *videndam benignitatem* "seeing the kindliness" (old ground; the same root, recorded, no edit asked). The chunk's Notes list "*benignitas* 'benignity'; *rapacitas* 'rapacity';
*malignitas* 'malignity'": the builder kept the six members' *-itas* rhyme.

| alternative | cost |
|---|---|
| **(a) "the **kindness** of the Crucified" at both lines** | **2 lines**; the divisio then reads "the atrocity of the penalty, the kindness of the Crucified, the rapacity of the soldiers …, the malignity of the rulers" |
| (b) Ratify as a scoped exception (the *benignitas / malignitas* pair in one divisio) | 0 lines; ruling 12's "six mercy nouns stay six words" would then have a seventh word at the Crucifixion, of all places |

**⭐ (a).** The pair *benignitas / malignitas* is two members apart in a list of six and nothing in ¶¶ 41–43 plays on it.

### 150. *infidelitas* "infidelity" / "unbelief" (passes N-4; ruling 103's carried docket) — ⭐ **"faithlessness" at the six lines** (6 lines in 5 chunks)

**Ruling 71** set *infidelitas* "faithlessness" beside *incredulitas* "unbelief"; ruling 96 applied it; **ruling 103
found five more old-ground lines "while applying, not on the docket, not edited … for a later docket under ruling 71."**
The work close is the last docket there is. Census, all 132: 22 La sites, "faithlessness / unfaithful" at 16; the six
lines off the row:

| chunk | line | Latin | as built | conformed |
|---|---|---|---|---|
| **`c22-v24-38`** (interval) | 328, p. 553 n. 7 **En.** | *infidelitatis frigus* | "the cold of infidelity" | "the cold of **faithlessness**" |
| `c7-v24-35` | 119, ¶ 57 | *Notat enim eos de infidelitate* | "he marks them for *infidelity*" | "for *faithlessness*" |
| `c7-v24-35` | 121, ¶ 57 | *notam infidelitatis in cogitatione* | "the mark of *infidelity in thought*" | "of *faithlessness in thought*" |
| `c8-v34-39` | 233, p. 207 n. 11 **En.** | *propter infidelitatem* (a variant) | "('on account of infidelity')" | "('on account of faithlessness')" |
| `c7-v17-23` | 90, ¶ 37 | Ambrose, *non ex infidelitate* | "not from unbelief" | "not from faithlessness" |
| `c1-v18-25` | 134, p. 18 n. 6 **En.** | *infidelitatis … poena* | "the punishment of unbelief" | "the punishment of faithlessness" |

`c7-v24-35` ¶ 57 is the one that matters: the same sentence has *perfidiam incredulitatis* "the perfidy of unbelief", so
"unbelief" and "infidelity" there are two Latin words and the row exists to keep them two.

**⭐ Conform the six.** 6 lines in 5 chunks; the Notes of `c7-v24-35` and `c1-v18-25` (which record the old renderings)
answered in place.

### 151. *informatio* "informing" in `c22-v39-46` (passes N-5; [509]) — ⭐ **"formation"** (1 line)

**Ruling 12:** "*informatio*, *informare* → 'formation', 'to form'." Census, all 132: *informatio / informativus* 65 La forms; the
noun is "formation" at every site but one (the adjective stands at three: below). The one
noun off the rule is `c22-v39-46` ¶ 51 (l. 62): *et informationem discipulorum* "and the **informing** of the disciples",
looking back at the 549R section. Its builder's item [509] offers "informing" as kept apart from *eruditio* "erudition";
"formation" is equally apart from it and is the ruled word. (*informare* the verb: "form" throughout, 118 La forms.)

**⭐ Conform:** l. 62 "and the **formation** of the disciples". **1 line.** Recorded, no edit: the adjective *informativus*
is "informing" at `c11-v5-13` ¶¶ 18, 25 (*eruditio informativa* "the informing erudition") and "forming" at `c16-v9-18`
¶ 25; ruling 12 names the noun and the verb only.

---

## RECORDS (items 152–154; no text effect)

### 152. The one live `[?]`: `bon-luc-c5-v12-16` p. 122 n. 11 — ⭐ **it stays open; the work-close record names it** (0 lines)

`check-live-flags.py vol7`: one flag, counted in La and En (ll. 279, 281): *[ita cum Septuaginta A C G E [?]]*. Ruling
59: "STAYS OPEN — not a deploy blocker; settled only by a second copy of Tom. VII (F or H), never by a guess"; confirmed
at every gate since (rulings 73, 90, 102, 124). Nothing in pp. 540–604 bears on it; `raw/` holds one Vol VII PDF; no
ground was found to close it.

| alternative | cost |
|---|---|
| **(a) It stays open. The work-close record says so in one sentence: the *Commentary on Luke* closes with one open reading, a single siglum in an apparatus note, visible to the reader as `[?]`.** | **0 lines** |
| (b) Before the deploy, one bounded check of p. 122's footer in a second digitisation of Tom. VII, if Wilson has or can name one (none is on this machine; none was looked for outside it) | one plate read; closes it or confirms it cannot be closed from scans |

**⭐ (a)**, with (b) open to Wilson at any time: it needs no gate.

### 153. Records and docket corrections — ⭐ **record in the gate file; amend the setup table in place**

- **The setup table's last-¶ column is stale in ten cells** (`vol7-pilot-setup.md` ll. 55–68): VI "109" (built 111, ruling
  41's correction), VIII "98" (99), and the eight "~" estimates (IX, X, XII, XIII, XV, XX, XXI, XXIII). Each was
  corrected in a stage note or a gate ruling; the table was amended only for II and XIV. **At the work close the table
  should carry the measured column:** I 144 · II 111 · III 63 · IV 98 · V 85 · VI 111 · VII 84 · VIII 99 · IX 111 ·
  X 80 · XI 102 · XII 88 · XIII 76 · XIV 69 · XV 52 · XVI 61 · XVII 62 · XVIII 66 · XIX 75 · XX 56 · XXI 60 · XXII 84 ·
  XXIII 72 · XXIV 66 = **1,975 numbered paragraphs** (predicted ≈ 1,950), superseded figures struck and kept visible.
- **The resume's consolidated list is right in its site lists where checked**, with these additions the builders did not
  have: item 8 (*divulgatio*) has a third site on old ground (`c2-v1-7`); item 4 (*comprehensio*) has a fourth English
  for the same arrest inside the interval (`c22-v1-13` ¶ 2); item 3 (*firmamentum*) has the phrase once before
  (`c16-v22-31`); item 5 (*virtuosum*) is an old split, not a new one; item 16's "*informatio* 'informing'" [509] and the
  Notes' "*incredulitas* 'incredulity'", "*benignitas* 'benignity'" are against rulings 12, 55 and 45 (items 151, 148,
  149); the "⚠ DEFECTS … none" line is superseded by items 131, 146–151.
- **Three leaf-edge seams** stand on old ground (pp. 152 / 153, 224 / 225, 361 / 362); every other of the 131 seams
  shares its page. Recorded for the work-close record's seam count.
- **`tr-` notes at the close: 104** (lumen 29 · pietas 28 · corrigenda 15 + 1 · vacare 12 · evangelizare 8 · praeceptor 7
  · excessus 2 · annuntiare 2); 92 anchored in a body, 12 in an **En.** apparatus half.
- **The Corrigenda: 16 of 16 Luke entries applied**; the 17th (p. 624) is the Appendix's.
- The status strings (`transcription_status`) keep each build's wording where an item above changes the English
  (ruling 103's practice; frontmatter, not rendered).

### 154. The ordinal of a heading series (passes W-5) — ⭐ **record; no conform** (0 lines)

Of the 48 `####` headings that open *Primo / Secundo / Tertio / Quarto, de …*: "First," 17 · "Second," 11 / "Secondly," 10
· "Third," 2 / "Thirdly," 5 · "Fourth," 1 / "Fourthly," 2; *de* "of" 9 / "on" 15. The forms change inside a series: Pars
III's four t3s are "First, of … / Second, of … / Third, of … / Fourth, of …" (`c22-v1-13` … `c22-v39-46`), Pars IV's four
t2s "First, of the revelation" · "Secondly, …" · "Thirdly, on the certitude" · "Fourthly, on the spreading abroad"
(`c24-v1-12` … `c24-v44-53`). No ruling fixes "Second" against "Secondly" or "of" against "on", in headings or in the
body's *Secundo quantum ad*, and both are right English.

| alternative | cost |
|---|---|
| **(a) Record. No rule is made for a closed work** | **0 lines** |
| (b) One line for the eye: `c24-v1-12` l. 104 "*First, on the revelation of the resurrection, in three ways.*", so Pars IV's four read alike in *de* | 1 line; not in the total |
| (c) A work-wide conform of the 48 headings to one form | ~25 lines in ~20 chunks, several of them `title_en` |

**⭐ (a)**; (b) is harmless and Wilson's to add. For the Appendix and later volumes the scouting sheet should fix the form
once ("Secondly, on …" is the majority where the adverb is used).

---

## RATIFICATION BATCHES (items 155–156; 0 lines each)

### 155. Batch A: boundaries, manifest, titles, shared leaves, runovers, registry (resume items 11, 13, 14) — ⭐ **ratify as built**

- **All 13 stage-7 rows built as drawn in span.** Every chunk's `verses`, `paragraphs`, first and last page and
  `title_la` equal its manifest row (passes 3a); the 13 seams each share exactly their seam page and every hand-off is
  one contiguous 1..N register confirmed by the apparatus checker. Two hand-off details were corrected at build from the
  plate (p. 555 n. 12's *Vat.* [505]; p. 569 n. 12's anchor *iudice* [527]).
- **Last ¶ per capitulum: XXII 84 · XXIII 72 · XXIV 66**, each closing on Luke's last verse (71 · 56 · 53).
- **The work close is fixed positively** by its builder [573]: ¶ 66 ends 604R ~0.39 on *… in saecula saeculorum. Amen.*;
  no `EXPLICIT`, no ornament; p. 605 the Appendix half-title. (Not re-read on the plate here.)
- **Titles:** eleven lowest-heading titles and two sentence titles (`c22-v14-23`, `c24-v44-53`), rulings 22, 33, 40.
- **Runovers:** +38 in the interval (33 gutter, 5 page: p. 541 n. 14 · 554 n. 16 · 556 n. 15 · 575 n. 11 · 595 n. 12), all
  ledgered; the census agrees (323 = 280 + 43).
- **Registry:** `lucam.divisions` 22, 23, 24 added; 0–24 complete.
- **The five `low` → `high` promotions:** item 144. **The `headings` cell:** item 143.

### 156. Batches C–H (resume items 15–22) — ⭐ **ratify C, D and the notes as built (rulings 43, 71, 117's shape); E–G as transcribed (rulings 36, 57); H banked**

**What was and was not checked.** These batches are the builders' own lists, which stand in the 13 chunks' Notes. The
sheet did not re-read each verse. It ran the censuses that would show a batch item colliding with a ruling, and those are
the items above. What the censuses confirm for the batches:

- **C, the ruling-20 Douay adjustments** [482, 490, 498, 506, 514, 521, 528, 537, 542, 549, 557, 566, 574]. *tradere*
  "deliver (up)" at 96 of 108 La forms work-wide, "betray" 24 in the Douay's verses; *monumentum* "monument" carried into
  Luke 23:53 / 55 and 24:1–12 under ruling 87 (35 "monument" / 22 "sepulchre" by verse); the *peregrinus* chain "stranger"
  (37) with the Douay's "pilgrim" / "sojourner" at its verses; *annuntiare* "announce"; Luke 24:1 (item 142). No
  adjustment was found that a ruling forbids.
- **D, the interval's house words** [484, 509, 517, 524, 530, 536, 543, 550, 559, 567, 578]: ratified as listed in the
  Notes, **less the three that items 148, 149 and 151 conform** (*incredulitas*, *benignitas*, *informatio*) and the two
  that items 137 and 138 conform (*divulgatio* at `c24-v1-12`; *comprehensus* at `c22-v1-13`). *contuendam* "contuiting"
  (`c24-v1-12`) is the Vol V *contueri* ruling's first *Lucam* site and is right by it.
- **The interval's eleven `tr-` notes** [483, 507, 510, 515, 516, 531, 538, 544, 575]: each at its chunk's first site;
  six `tr-pietas` (one in the apparatus, item 141; one on the adjective, ruling 99), four `tr-lumen`, one `tr-vacare`. No
  new id. Their wording goes under item 133.
- **E, Quaracchi's citation slips and editors' notes** [495, 500, 525, 546, 552, 560]: transcribed as printed (r.57 class;
  ruling 36); they feed item 157 (J-3).
- **F:** the two `[so printed]` (p. 546 n. 11; p. 551 n. 6) ratified; neither is a Corrigenda entry; zero new `[?]`.
- **G, readings as printed and plate evidence** [486, 493, 502, 532, 539, 546, 552, 560, 570, 580]: ratified as recorded
  (ruling 36), `c23-v32-43` ¶ 51's unclosed Ambrose quotation among them (the passes' one guillemet imbalance).
- **H, collection change** [561, 571, 581]: banked, no ruling.

---

## TOOL ITEMS (item 157; QUEUED, NOT RUN)

### 157. Fold the interval's sites into the ONE tool job J-1..J-12 (rulings 76, 92, 104, 129), and add T-h — ⭐ **queue; run after the gate on Wilson's word, report → fix → report**

Baseline unchanged: 49,537 records, QA 213, anaphora unresolved 452 (442 at the p. 540 gate). The stage-7 additions, as
the builders list them (only the first J-3 row was re-derived here, from `index/citations.tsv`):

- **J-3 (author guard / printed slips): a WRONG EDGE.** p. 603 n. 5 *Comment. in Eccle. 3, 7.* (Jerome's commentary, as
  the body names him) is filed `crossref / eccle / chunk → bon-eccl-c3-v2-8`, Bonaventure's own (ledger row confirmed)
  [583]. With it the slips of batch E: p. 548 n. 3 *Vers. 23* for Heb. 9:22 [495]; p. 552 n. 5 [500]; p. 566 nn. 6, 10
  [525]; p. 588 n. 4 *III. Sent. 22. q. 3.* with no *d.* [552]; p. 596 nn. 8, 10 and p. 597 nn. 2 / 10 [560].
- **J-1 (wrong *ibid.* edges):** `c22-v14-23` ¶ 31 [495]; `c22-v24-38` ¶ 37 [504]; p. 557 n. 1 *ibid. dub. 4* [512].
- **J-4:** two accusative *notam* page-multi [504].
- **J-6 (no record):** the continuation loci of pp. 602–603 [583].
- **J-9 (unresolvable anaphors, +10 in the interval):** the sites named at [504, 533, 555, 564] and p. 581 n. 11.
- **T5:** in-work *supra / infra n.* (no record) [583].
- **NEW, T-h (`tools/validate-chunk.py`, not the citation job):** fail a body line that ends in a letter + hyphen when the
  next line is not a `<!-- page N -->` marker (item 146's eighteen), and warn on a `tr-` definition that contains
  "ruling" or a backticked chunk id (item 133's forty-two). Two small checks; they would have made both classes
  impossible.

The job itself stays queued as rulings 76 and 129 left it. It is not a precondition of the gate's close. It is worth
running before a deploy only for the wrong edge (one reader-visible link from Jerome's commentary to Bonaventure's).

---

## PLATES (item 158)

### 158. Pass 4, plate cleanup — ⭐ **delete pp. 540–604 after the gate closes; keep 605–607 and the four pilot leaves** (Wilson's own OK; nothing deleted)

`raw/vision/vol7/` holds 456 plates, 1,781 MB (passes § 4): pp. 88–471 (384 files, 1,517 MB, four closed intervals never
cleared), **pp. 540–604 (65 files, ~245 MB, this interval's)**, pp. 605–607 (the Appendix's first leaves), pp. 652, 655,
657, 858 (pilot and Corrigenda leaves). All gitignored and regenerable (`python3.11 tools/extract-pages.py --volume vol7
--pages N --dpi 300`).

| alternative | command | effect |
|---|---|---|
| **(a) this interval only** | `rm raw/vision/vol7/p-{540..604}.png` | 65 files, ~245 MB |
| (b) every closed interval | `rm raw/vision/vol7/p-{088..471}.png raw/vision/vol7/p-{540..604}.png` (the file names are to be checked against `ls` before running) | 449 files, ~1,762 MB |

**⭐ (a) at least; (b) is the natural end of the work** if item 152(b) is not wanted (p. 122 would be re-extracted for
it). A hard stop either way: the exact command is Wilson's to approve, after the close.

---

## WHAT CLOSING THE WORK MEANS (item 159)

### 159. The work-close record, the deploy question, and the Appendix — ⭐ **close on the record; ask the deploy separately, after three things; the Appendix opens with its own scouting sheet**

**(1) The work-close record.** Phase 2 of this gate writes `manual-review/vol7-lucam-p604-gate.md` as the gate file and,
in it, the work's closing statement. Proposed contents: the *Commentarius in Evangelium S. Lucae* is built entire, pp.
3–604, **132 chunks** (2 of division 0 + 130 pericopes over 24 capitula), **1,975 numbered paragraphs**, **7,413 apparatus
entries**, **104 translator's notes**, **16 of 16 Corrigenda applied**, **323 runovers ledgered (280 / 43)**, **28
`[so printed]`**, **one live `[?]`** (item 152); eight gates, rulings 1–159; the manifest has no `low` row; `lucam.divisions`
0–24 complete; `KNOWN_TOTALS_VOL7` complete, nothing PENDING. The resume note's front then moves off Luke. `CLAUDE.md`'s
Vol VII block gains the closing line (as each Vol V / VI work has one).

**(2) The deploy question.** Ruling 14: "ONE deploy by default, at p. 604; every gate is a legitimate deploy boundary
Wilson may call, per action." The live site carries *Lucam* pp. 3–540 (the resume; not verified against the live site
from here); a deploy now would add Cap. XXII–XXIV and complete the work online. `origin/master` is at `feea248`; **29
commits are unpushed** (30 with this sheet's). What should stand between the gate's close and that deploy:

| step | why | whose |
|---|---|---|
| a. the gate's edits applied and the suite re-run (phase 2) | the 17 single lines and 18 joins | on "approve" |
| b. **item 132's conform run** | otherwise the work goes live whole with three citation forms; pp. 221–299 are already live so | on "approve" (its own dry run first) |
| c. **item 133's 42 notes** | the ruling numbers are on the live page now | on "approve" |
| d. `python3 tools/build-authorities.py` → `index/authorities.tsv` (0 rows for Cap. XXII–XXIV today) → `tools/build-index-json.py` → `site/scripts/build-content.mjs` | ruling 38 (D1); the Vol V lesson that `build-citations.py` alone does not update the site | one bounded run, Wilson's go |
| e. a local `npm run build` and a look at one Cap. XXII page, `c24-v44-53`'s last page and one `tr.` note | ruling 38 (D5, D7) | Wilson drives the browser |
| f. `git push origin master` | carries all unpushed commits | **Wilson's own OK** |
| g. the deploy (`npx vercel build --prod`, then `npx vercel deploy --prod --prebuilt --archive=tgz`; `CLAUDE.md` § deploy) | one deploy per OK; check with `npx vercel ls` before any second attempt | **Wilson's own OK** |

The tool job (item 157) is not on the path, except the one wrong edge if Wilson wants it gone first. **No recommendation
is made on whether to deploy; the recommendation is on the order: b and c before g,** because both are reader-visible,
both are cheap, and after g the work is advertised as finished.

**(3) The Appendix (ruling 7).** "IN SCOPE, AFTER Luke closes, as two separate small works (*Expositio Threnorum*,
*Expositio Orationis Dominicae*), each labelled as the editors label it (*saltem dubia*), each with its own registry entry
and its own short scouting sheet when it comes up. Nothing about their chunking is ruled." So the next job after this gate
is **not** a chunk: it is the *Expositio Threnorum* scouting sheet (~pp. 607–651; plates 605–607 on disk), a
decisions-that-compound session: the chunk unit and its joints (item 145's question lands there), the title rule, the
authorship framing on the page, which Luke rulings carry (the register rows, the Corrigenda convention with p. 624 n. 9's
addendum, the `tr-` notes as item 133 leaves them, the citation form as item 132 leaves it, the heading ordinal of item
154), and a fresh ruling numbering or a continued one. The *Expositio Orationis Dominicae* (~pp. 652–655) follows with its
own, shorter sheet. No Appendix chunk before its sheet is ruled.

---

## WHAT "APPROVE ALL" DOES

| item | chunks | lines | change |
|---|---|---|---|
| 131 | `c22-v1-13` | 132 | *confecit* "consecrated" ×2 → "confected" |
| 132 | `c9-v10-17` · `c9-v18-27` · `c9-v28-31` · `c9-v46-56` · `c10-v4-16` · `c10-v17-24` · `c10-v25-37` · `c10-v38-42` · `c11-v1-4` · `c11-v5-13` · `c11-v14-26` · `c11-v27-32` · `c17-v1-4` · `c17-v5-10` · `c17-v11-19` | 215 (the dry run fixes the figure) | "John six", "Romans the sixth" → "John, the sixth chapter"; "First Corinthians" → "the first to the Corinthians" in the same lines; one scripted run, dry run read first |
| 133 | 37 chunks (listed under the item) | 42 definition lines | ruling numbers, chunk ids and "this chunk" struck from the translator's notes |
| 134 | `c16-v22-31` | 406 | "the firm support of faith" → "the firmament of faith" |
| 137 | `c24-v1-12` · `c2-v1-7` | 102 · 101 | "divulging" / "divulged" → "spreading abroad" / "spread abroad" |
| 138 | `c22-v1-13` | 108 | "he was laid hold of" → "he was apprehended" |
| 146 | `c1-v5-17` · `c2-v36-39` · `c5-v12-16` · `c6-v39-49` · `c8-v34-39` · `c9-v1-9` · `c10-v4-16` · `c11-v27-32` · `c11-v42-54` · `c12-v8-12` · `c12-v49-59` · `c15-v11-20` · `c24-v1-12` | 18 joins | a hyphen-broken word rejoined on one line (16 Latin, 2 English) |
| 148 | `c24-v1-12` | 136, 154, 374 | *incredulitas* "incredulity" → "unbelief" |
| 149 | `c23-v32-43` | 88, 98 | *benignitas* "benignity" → "kindness" |
| 150 | `c22-v24-38` · `c7-v24-35` · `c8-v34-39` · `c7-v17-23` · `c1-v18-25` | 328 · 119, 121 · 233 · 90 · 134 | *infidelitas* "infidelity" / "unbelief" → "faithlessness" |
| 151 | `c22-v39-46` | 62 | *informatio* "informing" → "formation" |
| | **62 chunks** | **292 lines** | 215 + 42 + 18 + 17 |

**Documents, no chunk text:** `## Notes` gate paragraphs in the 13 interval chunks and in each old-ground chunk an item
touches (each item answered in place, struck wording kept); **one manifest cell** (`c22-v47-71` `headings`, item 143);
ruling 32's table (one new row for the Eucharistic set with *consecrare*; scope clauses on *comprehendere*,
*firmamentum*, *probabilis*); ruling 47 (two sentences: *virtuosus*; *potentia* under *virtus* "might"); ruling 95 ("four
regions"); ruling 31 (the apparatus clause); the setup table's last-¶ column (item 153); rulings 131–159 written into
`vol7-pilot-setup.md`; the gate record `vol7-lucam-p604-gate.md` with the work-close statement; `CLAUDE.md`'s Vol VII
block. Afterwards: the suite re-run (apparatus 132 / 7,413 unchanged; `tr-` notes 104 unchanged; citations rebuilt and
expected unchanged at 49,537 / QA 213, since the ledger reads the Latin; build 2,449 / 2,449).

**Zero lines:** items 135, 136, 139–145, 147, 152–159. **Not recommended and so not in the total:** 131(b) "Eucharist"
capitalised (7 lines), 134(b) "the strengthening of faith" (6), 138(b) the two Cap. XX "seized" (2), 144's alternative
2(a) and 145(c) (re-cut rows), 147's four Latin joins (4), 154(b) (1), 132's nine "First X" sites outside the run's
chunks (≤ 9).

**Where the 292 lines fall:** 18 in the 13 interval chunks (10 single lines and 1 join in 5 of them + 7 note definitions
in 6); 274 on old ground: the citation run's 215, 35 note definitions, 17 joins and 7 single lines. The interval alone is a gate
of the p. 540 gate's size; the work-wide half is what makes this one large, and all of it is mechanical once ruled.

**After the gate:** the deploy question on its own (item 159 (2)); `index/authorities.tsv` first; plates on Wilson's OK
(item 158); then the *Expositio Threnorum* scouting sheet (ruling 7). Push and deploy are each Wilson's own OK.
