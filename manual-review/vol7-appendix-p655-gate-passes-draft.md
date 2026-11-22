# Vol VII Appendix p. 655 GATE (ruling 170, the one gate for the whole Appendix): passes 1-4 DRAFT (read-only agent, 2026-11-22)

Phase 1 only. No chunk, ruling, tool, registry line, site file or resume note was edited; no plate was deleted. Nothing was pushed or deployed; no `git stash`. Scratch scripts, the two `build-citations.py` outputs, the `build-authorities.py` output, the `next build` log and the plate crops live in the agent's scratchpad (`g655/`), not the repo. The questions for Wilson belong to the evidence sheet (`vol7-appendix-p655-gate-evidence-sheet.md`); the findings here are cross-referenced to its item numbers (196–229). Model: `vol7-lucam-p604-gate-passes-draft.md`.

**Scope.** Eleven chunks, pp. 607–655: the *Expositio Threnorum* in ten (`bon-thren-prooem`, `-c1-v1-7`, `-c1-v8-11`, `-c1-v12-22`, `-c2-v1-10`, `-c2-v11-22`, `-c3-v1-18`, `-c3-v19-42`, `-c3-v43-66`, `-c4-v1-22`) and the *Expositio Orationis Dominicae* in one (`bon-orat`). **500 numbered apparatus entries** (7,913 − Luke's 7,413) **+ 12 `tr-` notes**, 223 numbered paragraphs (Prooemium 16 · Cap. I 60 · II 44 · III 68 · IV 22 = 210; Oratio 13).

Entries per chunk (numbered + `tr-`): prooem 42 + 4 · c1-v1-7 70 + 3 · c1-v8-11 31 + 1 · c1-v12-22 79 + 1 · c2-v1-10 46 + 1 · c2-v11-22 44 + 1 · c3-v1-18 41 · c3-v19-42 31 + 1 · c3-v43-66 31 · c4-v1-22 40 · bon-orat 45.

**Plates were looked at in this run** (pass 4, the owed re-reads): pp. 608, 612, 633 at 300 dpi from `raw/vision/vol7/`, and Prolegomena p. XIV (PDF 20) extracted to the scratchpad at 300 dpi. Cicero's *De inventione* I and II were read in a public online text (The Latin Library) for the three Cicero pointers.

## PASS 1: live flags. AS EXPECTED (one `[?]`, Luke's; zero in the Appendix)

`check-live-flags.py vol7` scanned 143 chunks. **LIVE [?] FLAGS: 2 occurrences = one flag counted in La and En:** `bon-luc-c5-v12-16` ll. 276 / 278 (`[^p122-11]`, *A C G E [?]*), the flag of rulings 59, 73, 90, 102, 124, 152. Nothing in the Appendix bears on it.

**No `[?]` stands in any Latin, English or apparatus of the eleven chunks** (the string occurs only inside their `## Notes`, in sentences that say "zero `[?]`").

**Every `[so printed]` in the eleven (rendered region; 7 at 7 sites, English only, Latin as printed):**
- `c1-v1-7` p. 614 n. 9 (`[so printed: *614* for *613*]`, ratified by ruling 192).
- `c1-v8-11` p. 617 n. 2 (`Ps. 82:15 [so printed: *15* for *17*]`).
- `c1-v12-22` p. 619 nn. 3, 7; p. 624 n. 2 (three).
- `c2-v1-10` ¶ 15 (`[so printed: *Santificationi* for *Sanctificationi*]`).
- `c2-v11-22` ¶ 25 (`[so printed: *sinu in* for *in sinu*]`).
None in `c3-*`, `c4`, `prooem`, `bon-orat`. The builders of the last five chunks left the same class of slip unmarked (sheet item 218).

**The Corrigenda.** The volume's 17th and last entry (p. 858: *624 col. 2. nota 9. adde …*) is applied in `c1-v12-22` as `tr-corrigenda`, anchored inside p. 624 n. 9's English half (ruling 169): **17 of 17 applied.**

## PASS 2: mechanical suite. CLEAN: every resume START-HERE figure reproduced; one divergence in the resume's favour (authorities), one tool warning no builder recorded (`build-progress`)

| tool | result | resume START HERE (2026-11-21) |
|---|---|---|
| `check-vol5-apparatus.py --volume=vol7` | **143 chunks, 7,913 entries**, every page 1..N; pp. 652–655 = 12 · 13 · 15 · 5; **no page PENDING**; **All checks passed** | 143 / 7,913 ✓ |
| `check-vol5-census.py --volume=vol7` | vol7 **143 on disk / 143 in ledger**; **335 runovers (292 gutter / 43 page)**; **132 positive, 11 negative**; "Rosters agree" | ✓ |
| `polish-style-scan.py --volume 7` | **CLEAN (vol7, 143 files)** | ✓ |
| `validate-chunk.py` on the eleven | **11 checked, 0 failed** | OK ✓ |
| `build-citations.py --out/--qa` to the scratchpad | 2,461 chunks scanned; **50,009 ledger records** (scripture 35,059 · crossref 13,783 · authority 1,167); **QA 213**; anaphora 2,384 within-chunk + 86 cross-chunk, **unresolved 483**; coordinate ibid. 503 (393 honoured / 110 unresolvable); printed slips (r.57 C2) 23 annotated, 0 stale. **Both outputs byte-identical (`cmp`) to the tracked `index/citations.tsv` and `manual-review/citation-qa-report.md`** | 50,009 / QA 213 / 483 ✓ |
| `build-authorities.py --slice all --out` to the scratchpad | 2,461 chunks · 49,706 apparatus entries · **20,364 authority records**. **Byte-identical (`cmp`) to the tracked `index/authorities.tsv`**, which already holds **66 Appendix rows** (prooem 6 · c1-v1-7 9 · c1-v8-11 5 · c1-v12-22 6 · c2-v1-10 7 · c2-v11-22 4 · c3-v1-18 7 · c3-v19-42 3 · c3-v43-66 2 · c4 4 · orat 13) and 443 rows for Luke XXII–XXIV | 20,364 ✓. **The resume's "authorities regeneration before the deploy" is ALREADY DONE** (sheet item 204) |
| `site/scripts/build-content.mjs` → `build-index-json.py` → `build-content.mjs` | **21 books, 2,460 questions, 2,460 translated** (both runs); crossref **1,950 chunks cited, 11,675 backlinks**; goto 2,460 chunks / 5,638 printed pages; authorities 89 authors / 444 works / 20,364 | 2,460/2,460; 1,950 / 11,675 ✓ |
| `cd site && npx next build` (once) | **exit 0; 3,285 static pages**; `out/threnos.html`, `out/threnos/{prooem,c1-v1-7,…,c4-v1-22}.html`, `out/oratio-dominica.html`, `out/oratio-dominica/text.html` written | 3,285 ✓ |
| `site/scripts/build-progress.mjs` (not in the resume's suite; run because `npm run build` runs it) | Tome VII **651 / 655 pp.**; 5,638 distinct printed pages, 79.7 %. **Prints: `WORK SLUG NOT IN THE VOL V/VI MAP: oratio-dominica, threnos — its pages are in the numerator but its extent is not in the denominator.`** `VOL7_WORKS` holds one row, `lucam`, **`complete: false`** | not in the resume; **sheet item 198 (a deploy blocker no builder listed)** |

Growth over the p. 604 figures: chunks +11 (132 → 143); entries +500; `tr-` +12 (104 → 116); runovers +12, all gutter (323 → 335; page-crossings unchanged at 43: the Appendix has none); citations +472; anaphora unresolved +31 (452 → 483), 17 of them `bon-orat`'s `Innocent., loc. cit.`; crossref +6 chunks / +14 backlinks; build +11; goto +49 printed pages.

**Generated files.** `git status --short` before, during and after the whole suite: `?? .claude/settings.local.json` only. `build-citations.py` and `build-authorities.py` were pointed at the scratchpad. `build-index-json.py`, `build-content.mjs`, `build-progress.mjs` and `next build` write only gitignored files (`site/src/data/*`, `site/public/goto.json`, `site/out/`). **Nothing tracked changed; no `git checkout` restore was needed or made.** Not run: `build-export.mjs`, `pagefind`, `build-siblings.mjs`, `build-page-stubs.mjs`, `vercel build` (the code that feeds the first and third was read instead; sheet items 197, 201).

## PASS 3: read-through / consistency over the eleven chunks

**How it was run.** By script over the rendered region of every chunk (Latin and English bodies aligned block for block; apparatus entry by entry), then eyes on every hit. Not a reader fleet. What a script cannot see (a mistranslation that keeps the right words; a Douay wording not compared verse by verse) is not covered beyond the register census; that is the pass's stated limit, as at p. 604.

### 3a. Parity (computed from the files)

| chunk | pp. | ¶¶ La = En | blocks La / En | anchors La / En (En adds `tr-`) | defs | « » La | « » En | `(Vers.)` La = En | `###` La / En |
|---|---|---|---|---|---|---|---|---|---|
| prooem | 607–610 | 1–16 ✓ | 20 / 20 | 42 / 46 | 42 + 4 | 47 / 47 | = | 0 | 2 / 2 |
| c1-v1-7 | 610–616 | 1–25 ✓ | 42 / 42 | 70 / 73 | 70 + 3 | 85 / 85 | = | 7 ✓ | 2 / 2 |
| c1-v8-11 | 616–619 | 26–37 ✓ | 14 / 14 | 31 / 32 | 31 + 1 | **39 / 40** | 39 / 39 | 4 ✓ | 0 |
| c1-v12-22 | 619–625 | 38–60 ✓ | 41 / 41 | 79 / 79 | 79 + 1 | 92 / 92 | = | 11 ✓ | 0 |
| c2-v1-10 | 625–631 | 1–21 ✓ | 38 / 38 | 46 / 47 | 46 + 1 | 43 / 43 | = | 10 ✓ | 1 / 1 |
| c2-v11-22 | 631–636 | 22–44 ✓ | 35 / 35 | 44 / 45 | 44 + 1 | 68 / 68 | = | 12 ✓ | 0 |
| c3-v1-18 | 637–640 | 1–20 ✓ | 33 / 33 | 41 / 41 | 41 | 85 / 85 | = | 18 ✓ | 1 / 1 |
| c3-v19-42 | 640–644 | 21–44 ✓ | 32 / 32 | 31 / 32 | 31 + 1 | 50 / 50 | = | 24 ✓ | 0 |
| c3-v43-66 | 644–647 | 45–68 ✓ | 35 / 35 | 31 / 31 | 31 | 62 / 62 | = | 24 ✓ | 0 |
| c4-v1-22 | 647–651 | 1–22 ✓ | 36 / 36 | 40 / 40 | 40 | **81 / 82** | **81 / 82** | 22 ✓ | 2 / 2 |
| bon-orat | 652–655 | 1–13 ✓ | 20 / 20 | 45 / 45 | 45 | 56 / 56 | = | 5 ✓ | 1 / 1 |

- **Anchors:** every numbered anchor stands once in each language, in the same order; every def is anchored; no duplicate, no orphan. The English-only surplus is exactly the `tr-` anchors. `tr-corrigenda` (c1-v12-22) is anchored inside p. 624 n. 9's English, not in the body, as ruled (169, Luke's 23).
- **Page markers:** identical sequences in both languages in all eleven; the eleven spans abut or share a page exactly as the manifest has it (610, 616, 619, 625, 631, 640, 644, 647 shared; 636 / 637 and 651 / 652 clean).
- **Guillemets:** two unbalanced paragraphs, both recorded by their builders as printed: `c1-v8-11` ¶ 35 (*In sanctuarium suum* », a closer with no opener) and `c4-v1-22` ¶ 10 (*… zeli inordinati* »). **They are handled two ways:** c1-v8-11's English drops the stray mark (39 / 39), c4's English reproduces it (81 / 82). Sheet item 217.
- **Line breaks:** no body or apparatus line ends in letter + hyphen (the p. 604 gate's class W-3: zero).
- **Headings:** as ruling 166: prooem `### Expositio Threnorum Ieremiae Prophetae.` + `### Prooemium.`; c1-v1-7 `### Incipit Expositio Threnorum.` + `### Capitulum I.`; `### Capitulum II. / III. / IV.` at c2-v1-10, c3-v1-18, c4; `### Explicit.` / "Here it ends." at the foot of c4; bon-orat `### Expositio Orationis Dominicae.`
- **Frontmatter:** `attribution: dubium` in all eleven; `source:` "S. Bonaventurae, Opera Omnia, Tomus VII (Quaracchi, 1895), Appendix, pp. …" in all eleven; the fixed **Attribution.** sentence is byte-identical in the ten Threni chunks; `bon-orat` carries its own (ruling 173's, Innocent III).

### 3b. Reader-facing internal references (the p. 604 gate's class W-2, struck by ruling 133): NONE came back

Searched the Latin, English and Apparatus sections of the eleven (which hold all twelve `tr-` definitions) for `ruling`, `rulings`, `chunk`, and any `bon-…-` id: **zero hits** apart from two false positives read by eye (*the persons ruling them*, c2-v1-10 ¶ 3; *rational distinction ruling*, c1-v1-7 p. 611 n. 10's gloss of *principante*). The `## Notes` blocks cite rulings throughout, as internal records do; whether a reader ever sees them is sheet item 201.

### 3c. The Scripture-citation form (ruling 132 / 188, procedure rule 4): ONE site out of form

Every ordinal + book / chapter phrase in the eleven English bodies was listed (77 hits: 43 "the Nth chapter", 34 "the Nth of Book"). 33 of the 34 are **book** ordinals, in form ("the fourth of Kings", "the first of Peter", "the second of Paralipomenon"). **One is a chapter ordinal in the struck form:** `c3-v1-18` l. 146 (¶ 10) *Ioannis sexto* "in the sixth of John" → "in John, the sixth chapter". Not in the builder's Notes. Sheet item 216.

### 3d. Letters and tags against ruling 166 / 187

- **132 verse heads tagged `(Vers. N.).` in the Threni** (Cap. I 22 · II 22 · III 66 · IV 22) and 5 in the Oratio; every tag is identical in Latin and English. Without the second point, as printed: `c2-v11-22` ¶ 36, `c4` ¶¶ 5, 20. A double-verse tag as printed: `c2-v11-22` ¶ 23 `(Vers. 11. 12.). **Caph, Lamed.**`
- **Letters, bold at the verse head, in both languages, the Douay's names in English.** Latin spellings as printed: *Theth* (not ruling 166's *Teth*) throughout, *Iod*, *Tau* once (`c1-v12-22` ¶ 58) against *Thau* everywhere else. English: **Teth**, **Jod**, **Thau**. So **three** printed names differ from the Douay's, not one: `tr-alphabetum`'s struck parenthesis "(only *Iod* becomes "Jod")" is **not borne out** and stays struck (sheet item 214). No point added where the print has none (`c1-v1-7` ¶¶ 7, 10 **Beth**, **Ghimel**).
- **Cap. III's triplets:** the letter stands at each of the three verses, often after a lead-in (*Sequitur:* **Aleph.**) and not directly after the tag. **Two verse heads carry no letter, as printed:** `c3-v1-18` ¶ 12 (v. 11) and `c3-v43-66` ¶ 64 (v. 62). **One prints it italic:** `c3-v1-18` ¶ 19 (*Vau.*), transcribed italic in both languages. All three recorded by their builders.
- *Phe* before *Ain* in Cap. II–IV, as printed, no note of ours.

### 3e. Register census against the item-195 table (every row counted; the splits are the sheet's items 199, 205–212)

Counts are Latin stems in body + apparatus against the English words standing in the aligned block; every block where the expected word was missing was read.

| row | Latin sites | built English | off-row sites |
|---|---|---|---|
| *planctus / plangere* | 61 | "mourning / mourn" 57 | prooem p. 608 n. 4 (variant-note glosses, "lament" for Vat.'s wording); Jer. 6:26, 9:20 the Douay (`tr-planctus`); `bon-orat` ¶ 5 "mournings" beside *luctus* "mourning" (item 206) |
| *luctus / lugere* | 34 | "grief / grieve" in the author's prose and the lemma | "mourn / mourning" only inside quoted verses (Jer. 6:26; Isa. 66:10; II Par. 35:24; Jer. 14:2; Joel 1:9; Jer. 31:15; Bar. 4:9; Matt. 9:15) **and in `bon-orat` ¶¶ 5, 10** (the beatitude, ruling 175) |
| *lugubris* · *luctuositas, luctuose* | 11 · 2 | "doleful" 11 · "grievousness / grievingly" | none |
| *lamentatio* etc. | 65 | "lament-" | Jer. 9:20 *lamentum* "wailing" (the Douay, quoted) |
| *fletus / flere* · *ploratus / plorare* · *deplorare* | 19 · 67 (incl. 39 *deplor-*, 6 *implor-*) | "weep" · "weep" · "deplore" · "implore" | none; the two are never set against each other outside Jer. 31:15 (item 212) |
| *gemitus / gemere* | 31 (4 more are *geminus*) | "groan" 31 | none |
| *ululare* · *eiulare* | 2 · 1 | "howl" · "wail" | none |
| *dolor / dolere* | 49 | "sorrow" 48 · "grieve" (verb) | none |
| *tristitia* | 14 | "sadness / sad" in prose | "sorrow / sorrowful" inside John 16:20, Prov. 17:22, Matt. 26:38 (the Douay) |
| *moestitia* | 2 | "sadness" | none |
| *moeror / moerere* | 12 | "dejection" 10 | Heb. 12:11 "sorrow", Jer. 8:18 "mourneth" (the Douay, quoted) |
| *lacrymae* | 56 | "tears" 55 | 1 apparatus gloss |
| *desolatio* · *tribulatio* · *afflictio* · *amaritudo* | 67 · 44 · 34 · 26 | on the row | none |
| *consolatio / consolari* · *solatium* | 75 | "consolation / console"; "comfort" at the lemma and in the Douay | counted, not read site by site (rule 178 was the check's control) |
| *hostis / adversarius* · *inimicus* | 41 / 30 · 59 | "adversary" · "enemy" | none |
| *quies* family · *otium* · *vacatio* | 18 · 2 · 2 | "rest" · "leisure" · "freedom" + `tr-vacare` at both chunks that have it | none |
| *saltus / saltare* · *salire* | 34 | "dance" 17 · "leap" 12 | none (Prooemium only, `tr-saltus`) |
| *conquestio, questio, conqueri* · *querimonia* | 25 · 5 | "complaint / complain" · "complaint" | they never meet (item 209) |
| *deprecatio* · *concessio* | 3 · 3 | "deprecation" · "concession" | none (item 210) |
| *furor* | 25 | "fury" 23 | Ezech. 21:31 "rage", Ezech. 7:19 "wrath" (the Douay, quoted) |
| *subvertere / subversio* | 37 | **five forms**: "overthrow" 12 · "subversion" 13 · "overturn" 7 · "turned upside down" (Lam. 3:9) · "turned aside" (Lam. 3:11) | item 211 |
| *contritio / conterere* | 45 | **"contrition" 19 · "crushing / crush" 14 · the Douay's "break / broken / destroy" in lemma and quotation** | item 199 |
| *exinanitio* | 7 | "emptying" 5 (Christ's) · "wasting" 2 (the children's) | item 205 |
| *dissipare / dissipatio* | 30 | "lay waste" 28 | Isa. 3:12 "destroy" (the Douay); **`c4` ¶ 13 "dissipation"** (item 208) |
| *captivatio* · *depopulatio* · *deiectio* · *vilipensio* · *rememoratio* · *exaggerare* | 1 (+2 verbs) · 5 · 23 · 3 · 4 · 9 | on the row | none |
| *pietas* | 20 | "piety" 20; `tr-pietas` in the four chunks where it is God's | `c4` ¶ 7 the religious' *affectus pietatis*, no note (recorded) |
| *interpretatur* · *synagoga* · *Glossulae* | 66 · 27 · 2 | on the row | none |
| *Allegorice* · *Moraliter* · *Spiritualiter* · *mystice* · *ad litteram* | 38 · 34 · 17 · 5 · 39 | on the row, every site | none |

**Result:** the table held across nine builders. The open splits are the ones the builders reported, plus **two no builder put on the list: `c4` ¶ 13 "dissipation" and the five English forms of *subvertere / subversio*.**

### 3f. Translator's notes: 12, every def anchored once, every anchor defined

prooem `tr-planctus`, `tr-saltus`, `tr-conquestio`, `tr-dissolutio` · c1-v1-7 `tr-alphabetum`, `tr-pietas`, `tr-vacare` · c1-v8-11 `tr-pietas` · c1-v12-22 `tr-corrigenda` · c2-v1-10 `tr-vacare` · c2-v11-22 `tr-pietas` · c3-v19-42 `tr-pietas`. None in c3-v1-18, c3-v43-66, c4, bon-orat. None cites a ruling or a chunk id.

### 3g. Verse quotations

Two: `c3-v19-42` ¶ 42's distich (*Sperma prius …*), a two-line `>` block with a hard break; `bon-orat` ¶ 10's Horace line, one own-line paragraph. Luke has both forms (`>` blocks in `c16-v19-22`, `c18-v1-8`, `c18-v9-14`, `c23-v44-56`; the ¶ 144 stanza as own lines). Sheet item 215.

## PASS 4: plates. REPORTED, NOTHING DELETED; the owed re-reads DONE

**On disk in `raw/vision/vol7/` (gitignored, regenerable):** 438 files, 1.6 GB.
- **`p-605.png … p-657.png`: 53 files, 201 MB, all 300 dpi** (pHYs read on each). The Appendix's 49 text pages 607–655, the half-title 605, its blank verso 606, the blank 656 and the index's first leaf 657.
- `p-088.png … p-471.png`: 384 files, 1.4 GB (Luke's closed intervals; ruling 158's alternative (b), still owed on Wilson's OK). pp. 472–604 are already gone.
- `p-858.png` (the Corrigenda leaf).

**Deletable after this gate closes:** all 53 of pp. 605–657 (nothing in the Appendix is left to read once items 219–222 are ruled). Keep `p-858.png` only if a Corrigenda look is wanted again; it is one file. Sheet item 228.

### The owed re-reads

1. **p. 633 n. 9, the damaged digit (`c2-v11-22` (b)).** Read at 4× on the 300 dpi plate. The note's second line begins *3▯. sumta est ex Hugone a S. Vict.* The first digit is a clean 3. Of the second only the upper stroke survives: an arc that opens left and turns down to mid-height, with a detached speck below it; the lower half of the sort did not print. **The surviving stroke fits a 2 and a 3 equally in this face** (both begin with that arc); it excludes 0, 1, 4, 6, 7 and 9. **The plate does not decide between *n. 32* and *n. 33*.** Sense: the anchor stands in ¶ 31 (*sicut praedixit Ieremias*⁹), and *haec expositio et quae sequitur n. 3▯* names the paragraph that follows; ¶ 32 is the *Moraliter* of the same verse, ¶ 33 opens the next verse (v. 16). *n. 32* is the natural reading and no second copy of Tom. VII is on disk. Sheet item 219.
2. **p. 608 n. 7, *A C* (`prooem` (c); ruling 192).** The footer line reads, clean at 1×: *⁷ Cap. 66, 10, ubi A C Gaudete in ea pro gaudete cum ea.* Both sigla are certain. **Prolegomena p. XIV, § 5, read on the plate (PDF 20, 300 dpi):** *Duobus tantum codicibus uti licuit, Parisiensi et Pragensi. 1. Parisiis, biblioth. Nationalis, cod. 14260 … Sign. litt. A. 2. Pragae in Bohemia, biblioth. Metropolitana, cod. A. CVIII … Sign. litt. B.* The sigla table of the Prolegomena (text layer, not re-read on a plate) lists the same two under *II. Adhibiti pro Commentario in Lamentationes*: A, B. **The Threni has no codex C; *A C* is a printer's slip, almost certainly for *A B*** (C is a Luke siglum, in use on the 600 pages before). Sheet item 220.
3. **The Cicero check (ruling 185; `c1-v1-7` (k)).**
   - **`c1-v1-7` ¶ 8, p. 612L, re-read at 2.2×:** *Et est hic locus quintus indignationis, per quem tum condignationem conquerimur, cum ab iis, a quibus minime conveniat, male tractamur.* The transcription is exact. **Cicero, *De inventione* I, 109 (c. 55 in the editors' numbering), the THIRTEENTH place of *conquestio*:** *Tertius decimus, per quem cum indignatione conquerimur, quod ab iis, a quibus minime conveniat, male tractemur, propinquis …* **The identification in ruling 185 is confirmed against the text.** The print's *tum condignationem* is a corruption of *cum indignatione*; the editors leave it without a note. The count "fifth place of indignation" is not Cicero's (his fifth place of *indignatio*, I, 102, is *per quem ostendimus ceteras res perperam constitutas … corrigi posse*); the same plate of Prolegomena p. XIV says where the counts come from: the places are taken *ex libris Rhetoricis Ciceronis* through Gilbert's gloss, printed in Lyra's *Prothemata in Threnos* (so too p. 609 n. 6). Sheet item 200.
   - **p. 617 n. 11 (`c1-v8-11` (e)):** the editors' two quotations are Cicero's: *Primus locus sumitur ab auctoritate* (the first place of *indignatio*, I, 101) and *Quartus decimus, qui per obsecrationem sumitur; in quo orantur modo illi, qui audiunt, humili et supplici oratione, ut misereantur* (the fourteenth of *conquestio*, I, 109; the note omits *modo*). The note is sound. Its *I. Rhetoric. c. 54* for the first place of indignation was not checked against a chapter-numbered edition (the online text has section numbers only).
   - **p. 623 n. 8 (`c1-v12-22` (f)):** the body's *quintus locus conquestionis, ubi res ipsae quasi sensibiliter explicantur, ut iudex ad misericordiam inflectatur* answers Cicero's fifth place of *conquestio* (I, 107: *Quintus, per quem omnia ante oculos singillatim incommoda ponuntur, ut videatur is, qui audit, videre et re quoque ipsa … ad misericordiam ducatur*). **The editors' *quintus* against the codices' *decimus quartus* is right**, and their quotation of the fourth place (*per quem res turpes et humiles … proferentur et indigna aetate, genere*) is Cicero's I, 107.
   - **p. 623 n. 1:** *II. Rhetor. c. 34*: *De inventione* II, 104 defines *deprecatio* (*Deprecatio est, in qua non defensio facti, sed ignoscendi postulatio continetur*), under *concessio* (II, 94). Consistent with the note; chapter numeral not checked.
   Sheet item 221.

**Not re-read (the resume's list C, marginalia):** *Trimiter.* 637L; *[V]ox Christi.* 641L; 644R's three edge-completed marginalia; 652R's two clipped at the binding edge; `c4` ¶ 10's guillemets. None bears on the body, the apparatus or any item below; each is recorded in its chunk's Marginalia list as printed or as completed. Sheet item 222.

## Summary

- **Pass 1:** as expected. One live `[?]` (Luke's p. 122 n. 11); zero in the Appendix.
- **Pass 2:** clean; every figure reproduced. `index/authorities.tsv` is already current. `build-progress.mjs` warns that the two Appendix works are outside its work map and still calls Luke unfinished.
- **Pass 3:** parity clean; no reader-facing ruling number; one citation out of form; one inconsistency in the handling of a stray guillemet; the register table held, with two splits no builder listed (`c4` ¶ 13 "dissipation"; *subversio*).
- **Pass 4:** 53 Appendix plates on disk, deletable after the close. Re-reads: p. 633 n. 9 undecidable on the plate (*n. 32* stands on sense); p. 608 n. 7 *A C* is a slip (the work has two codices, A and B); Cicero confirmed at all four pointers, ¶ 8's sentence being the thirteenth place of *conquestio* with *cum indignatione* corrupted in the print.
