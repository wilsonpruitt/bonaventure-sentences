# Vol VIII — Opusc. XIV *Quare Fratres Minores praedicent et confessiones audiant* WORK-CLOSE GATE (pp. 375–385; rulings 441–452) — DOCKET 453–467 ANSWERED (APPLIED; 465–467 OPEN)

**STATUS: RUN 2026-12-06 (Sonnet, read-only).** Nothing was applied: no chunk, no Notes, no registry row, no tool, no ledger file, no plate, no `VOL8_WORKS` flag, no push, no deploy, no `git stash`, no deletion, no memory file. The three-step ledger was re-run and **changed nothing in git** (`git status` shows only the untracked `.claude/settings.local.json`, which is not ours). Files written: this record and the START HERE block of `next-session-resume.md`. **Scope:** `vol8/bon-quare.md` (body, pp. 375–381, ¶¶ 1–20, 69 entries, commits `54bb906c` + `d000be78`) and `vol8/bon-quare-add.md` (Additamentum, pp. 381–385, `spurium`, proem + ¶¶ 1–13, 26 entries, commit `b3df5eb6`); 95 entries in all, zero `[?]`.

**How to answer.** "Approve all" takes every ⭐ (items 466 and 467, push and deploy, carry no ⭐: each is Wilson's own OK, separately; the site is NOT git-connected, so a push never deploys, and one deploy per OK, ruling 398). Otherwise give the item number and the option letter. Vol VIII rulings run 1–452 (`vol8-pilot-setup.md`), so this docket is numbered **453–467**. The J-list runs to J-43.

**Result in one paragraph.** The mechanical suite is green and the structure is exact (69 + 26 = 95 entries, anchors in text order = definitions, page markers and ¶ numerals identical in Latin and English, every per-page count equal to `KNOWN_TOTALS_VOL8`). Every plate read (pp. 375, 378, 380, 381, 382, 385, plus Prolegomena p. LXXI and Tabulae p. CXX) agrees with the chunks, including the printed slips kept as printed. Register is consistent with ruling 430 and rulings 443–449. The `spurium` label renders correctly in all four places. **The `addresses.mjs` change of `b3df5eb6` alters no other chunk's address** (34 other books, 2,536 chunks, identical before and after; only `bon-quare-add` differs, and the old code threw on it). **Defects found: one real data defect** (four false cross-reference backlinks from Sbaralea's *Bullarium Franciscanum* page numbers, item 453), **one missing frontmatter key** (`paragraphs` on `bon-quare-add`, item 454), **stale statements in the Notes** (items 455–457), and the **`VOL8_WORKS` row still absent** (item 460). The cod. A shelfmark is **settled as printed: 550** on both plates (the text layer's 530 is OCR); the edition-name "discrepancy" is substantially explained by the Tabulae.

## Verdicts

| # | Pass | Verdict |
|---|---|---|
| 1 | Build / structure | PASS; one missing frontmatter key (D2) |
| 2 | Seam on p. 381 (two registers, one leaf) | PASS |
| 3 | Plate spot-checks, both chunks | PASS; slips as printed confirmed |
| 4 | Apparatus, census, ledger totals | PASS |
| 5 | Register (430, 443–449) | PASS; ratify as built |
| 6 | Printed slips kept as printed | PASS |
| 7 | Attribution label `spurium` (status line, JSON-LD, Cite, export) | PASS (static, see below; not yet built into `site/out`) |
| 8 | One-translation-one-home, open-corpus | PASS |
| 9 | Cross-reference edges in the ledger | **DEFECT D1** (4 false edges) |
| 10 | Ledger three-step re-run | PASS; nothing changes in git |
| 11 | `VOL8_WORKS` row | ABSENT; proposed (460) |
| 12 | cod. A shelfmark; edition names | SETTLED AS PRINTED / EXPLAINED; Notes wording proposed (455, 456) |
| 13 | `addresses.mjs` change (`b3df5eb6`) | PASS: no other address changes |
| 14 | Plates | pp. 337–385 deletable (49 files, 102 MB), keep p-386 |

## PASS 1 — build and structure

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **78 chunks, 3,941 entries, all checks passed**; `bon-quare` 69 (La 69 = En 69), `bon-quare-add` 26 (La 26 = En 26); p. 375 **8** · 376 **13** · 377 **8** · 378 **11** · 379 **10** · 380 **10** · 381 **9** · **381a 1** · 382 **7** · 383 **8** · 384 **6** · 385 **4** = `KNOWN_TOTALS_VOL8` |
| `check-vol5-census.py` | vol8 **78 on disk, 78 in ledger; 234 runovers (207 gutter, 27 page; 70 chunks positive / 8 negative); "Rosters agree"** (the two new lines: `bon-quare  p.375 n.4:gutter,p.381 n.9:gutter`; `bon-quare-add  p.381a n.1:gutter,p.382 n.5:gutter`; neither is a page-crossing, so the 27 page runovers are unchanged) |
| `validate-chunk.py` on both chunks | **2 checked, 0 failed** |
| `check-live-flags.py vol8` | **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN (78 files)** |
| `node site/scripts/build-content.mjs` | **35 books, 2,538 questions, 2,538 translated** |
| `cd site && npx tsc --noEmit` | **clean** (exit 0) |
| `build-progress.mjs` | Tome VIII 380 / 676 pp.; prints **"WORK SLUG NOT IN THE VOL V/VI MAP: quare-fratres-minores"** (item 460) |

**Own script (not covered by `validate-chunk`).** Latin and English page markers are identical in both chunks (`bon-quare` 375–381; `bon-quare-add` 381–385); ¶ numerals 1–20 and 1–13 in both languages in order; the 69 and 26 body anchors appear in the same order as the apparatus definitions in both languages. **`bon-quare-add` carries no `paragraphs:` key** (D2). Frontmatter otherwise as ruled: `bon-quare` `division: 1`, `type: opusculum`, no `attribution` (444); `bon-quare-add` `division: 2`, `type: additamentum`, `attribution: "spurium"` (445), `title_is_incipit: true`, `printed_pages` 381–385, `pdf_pages` 513–517 (= printed + 132).

**Registry.** `content.json` (regenerated): book 35, tome 8, `classis` II, `divisionLabel` "Treatise and Additamentum", `countLabel` "the treatise and an additamentum", `titleEn` "Why the Friars Minor Preach and Hear Confessions", genre Treatise, unit text/texts (443); chunk `bon-quare` pages 375–381, `paragraphs` [1, 20]; chunk `bon-quare-add` pages 381–385, `attribution: spurium`, `titleIsIncipit`, no `paragraphs`. `index/works.tsv` row 36 `bon-quare  quare-fratres-minores  35  8` with an empty attribution (the verdict is on the chunk, not the work, as for the other mixed works). `UNNUMBERED_ADDITAMENTUM` now lists the work (the Additamentum prints no numeral). Division 2 title is the incipit.

## PASS 2 — the shared leaf p. 381 and the seam

Read on the plate at 1× (p. 381, 0.50–1.00 of the leaf): the right column of the body ends *… Amen. Et sic est finis illius quaestionis.*; the centred small-caps `Explicit.` stands below it; then the full-measure `ADDITAMENTUM.`; then the unnumbered proem in two columns (*Sicut medicina, non, sicut expedit, aegro porrecta, … destruen-* | *dum sint repertae. « Cessante enim causa, cessat et effectus »¹ …*), which `bon-quare-add` carries exactly (anchor `p381a-1` on *effectus*). Below the rule, the main register (nn. 1–9, all `bon-quare`'s; n. 9's right-block paragraph in larger type, *Pro loco S. Bernardi cod. B et omnes editiones habent …*, is its own runover, ledgered `p.381 n.9:gutter`) and the `Notae ad additamentum` register (n. 1, `bon-quare-add`'s). Chunk texts for nn. 1–4 and the whole of n. 9 agree with the plate. The work's end on p. 385: `Explicit Additamentum.` at ≈ 0.45, register nn. 1–4, the ornamental rule, then white to the foot; p. 386 is the `OPUSCULUM XV.` leaf and is not in this work.

## PASS 3 — plate spot-checks (1× against the chunk, Latin and La notes)

| plate | read | result |
|---|---|---|
| p. 375 (display, ¶ 1 opening, marginale) | `OPUSCULUM XIV.` / `QUARE FRATRES MINORES PRAEDICENT` / `ET CONFESSIONES AUDIANT¹`; ¶ 1 *Quia plerique dubitant et quaerunt²*; ¶ 3 (*totam plenitudinem … ubique … ab ipso manat*) | agrees; anchor on `AUDIANT` |
| p. 378 (register nn. 1–10) | n. 3 prints **`Iacubus`** (u for o) in *Iacubus vi nominis sui* | agrees; kept as printed; English "James" |
| p. 380 (register nn. 1–10) | n. 1 (the three bulls, with the Sbaralea cites `pag. 2`, `pag. 214`, `pag. 29`); n. 9 prints **`sacc. XIII.`** | agrees; kept as printed; English "thirteenth century" |
| p. 381 (mid and foot) | see Pass 2; n. 9 `an. 1457` in the left block | agrees (the worn flat-topped 5) |
| p. 382 (middle 0.38–0.66, both columns) | ¶ 2, ¶ 3 close (*…ceptum caritatis Dei* after the hyphen break), ¶ 4 | agrees; the `praececeptum` line break is the p. 382 ¶ 3 slip as the Notes say |
| p. 385 (¶ 12 end, ¶ 13 end, `Explicit Additamentum.`, nn. 1–4) | n. 2 *an. 1717. col. 127*; n. 3 *anno Domini 1225, 4. idus Decembris … c. 13. tom. 13. concil. col. 1098*; n. 4 *Cod. B et ed. 1 addunt: Explicit tractatus determinans …* | agrees on every digit |
| Prolegomena p. LXXI (elenchus no. 1, 300 dpi) | **`cod. Helm. 550. chart. in 4.`**; colophon *Anno Domini 1457 scripsi die Palmarum …* | 550 and 1457: the same flat-topped 5 |
| Tabulae p. CXX (PDF 126, 400 dpi crop) | *Pro opusculo XIV. … A. Cod. Wolfenbuttensis (bibliotheca Ducalis) **550**. (num. 1.). B. » Romanus (olim bibl. Collegii sancti Isidori) (n. 2.). Editiones. 1. Veneta an. 1504. 2. Romana an. 1773.* | **550**, the 5s identical to the 5 of *1504* two lines below |

The two Prolegomena leaves were rendered from the PDF to the session scratch directory only; nothing was added to `raw/vision/`. A further five spot-checks of the English against the Latin (¶ 20, ¶ 3 of the Additamentum, n. 9, p. 385 ¶¶ 12–13, the Explicit lines) found no error. One reading is a choice, not a defect: n. 9's *quae n. 3. dicuntur de clericis « in Anglia vel Francia » melioribus non conveniunt* is rendered "what is said in n. 3 of the better clerics « in England or France » does not agree with …" (the Latin could also be read "does not suit the better ones"); the sense of the editors' third reason is the same either way, and no change is proposed.

## PASS 4 — register: ruling 430 and rulings 443–449 (counted Latin → English)

| row | Latin sites | English | finding |
|---|---|---|---|
| ***plebanus*** (449) | body 28, Additamentum 12 | "parish priest" 29 + 12 (the regex also catches "pastor" for *pastor*, which is held apart) | conform |
| ***pastor*** | 13 + 15 | "pastor" 12 + 15 | conform (the 13/12 in the body is one *pastor* of the Lord's flock, rendered by the verse's own word; read) |
| ***proprius sacerdos*** | 5 + 1 | "one's own priest" / "own priests" | conform |
| ***ratihabitio*** | 1 + 1 | "ratification" / "ratified" | conform |
| ***licentia*** | 6 + 6 | "leave" (the participle *licentiatus* "licensed", Notes line) | conform |
| ***idiota*** | 4 | "unlettered man" (no "idiot") | conform |
| ***in articulo necessitatis*** | 2 | "in the extremity of need" / "of utmost need" | conform (one *necessitatis extremae* is "utmost") |
| ***forum poenitentiae***, ***poenitentiarius***, ***tabula*** | 1, —, 1 | "forum of penance", "penitentiary", "plank" | conform |
| ***Religiosi*** (430) | 6 + 2 | "the Religious" / "regular Religious" (no "Religion" for a person) | conform; *Religio* by sense |
| Rows of 430 not occurring | *abditi loci*, *incurialis*, *quaterni*, *pro posse*, *dominium*, *proprietas* | 0 / 0 | not in this work |
| Explicits (447) | `### Explicit.` / `### Explicit Additamentum.` | `### Here it ends.` / `### Here ends the Additamentum.` | conform (430's "Here end the Determinations …" form) |

Scripture on the Douay-Rheims base adjusted to Quaracchi's Latin (378). The *Fratres* → "the Friars", *dominus Papa* → "the lord Pope", *Ordines praenotati* → "the aforementioned Orders" rows hold.

## PASS 5 — printed slips kept as printed

| # | place | printed | chunk | verdict |
|---|---|---|---|---|
| S1 | p. 380 n. 9 | `sacc. XIII.` (for *saec.*) | `sacc. XIII.`, "thirteenth century" | plate-confirmed above |
| S2 | p. 381 n. 9 | `c. 2. n. 5` with the worn 5 | as printed | agrees |
| S3 | p. 376 n. 13 | comma speck after *Reformatione* | comma | agrees (not re-read; Notes record it) |
| S4 | p. 378 n. 3 | `Iacubus` | `Iacubus` | plate-confirmed above |
| S5 | p. 381 n. 9 | `an. 1457` | `1457` (first build 1437, corrected on the second pass) | plate-confirmed above and on p. LXXI |
| add-S1 | p. 382 ¶ 3 | `praece- / ceptum` read as `praececeptum` | `praececeptum`, "precept" | plate agrees at the break |
| add-S3 | p. 384 n. 6 | `allegatus` | as printed | not re-read |
| add-S4 | p. 383 n. 1 | `Num. 3.` (paragraph number) | "Number 3." | not re-read |
| add-S6 | p. 382 ¶ 4 | `praeindicat` | `praeindicat`, "prejudices" | Notes record it at 12×; ¶ 4 not re-read in this gate |

Nothing was silently normalised on the pages read (the failure of the Opusc. XII gate). The Notes of `bon-quare` letter its slips S1, S2, S4, S5, S3 (the S3 follows S5, with no full stop before the bracket): cosmetic, folded into item 457.

## PASS 6 — label rendering, one home, open corpus

**Status line.** `chunk-view.tsx` → `ChunkAttributionStatus` → `CHUNK_STATUS.spurium.line`: *"An additamentum: the Quaracchi editors print this after the work and judge it spurious."* `bon-quare` (no attribution) renders no status line (444). **JSON-LD.** `chunkAttributionDescription` gives *"Printed by the Quaracchi editors after Quare Fratres Minores praedicent et confessiones audiant as an additamentum, judged spurious."* and the chunk names no `author`. **Cite.** `chunkAttributionCite` gives the parenthesis "judged spurious by the editors". **Work card / chunk list.** `chunkAttributionTag` gives the tag "spurious" beside the chunk. **Export.** `buildRecord` was run on both chunks from the regenerated `content.json`: `bon-quare-add` carries `author: null`, `author_note` (the same sentence), `attribution: "spurium"`, pagination "pp. 381-385", url `/quare-fratres-minores/add`; `bon-quare` carries `author: "St. Bonaventure"`, no attribution, pagination "pp. 375-381", url `/quare-fratres-minores/text`. No component or script change was needed (ruling 445's twin of ruling 14). All of this is a static check: the site has not been rebuilt with the work (`site/out` has no `quare-fratres-minores` directory); the served check follows the deploy (item 467).

**One translation, one home.** Grep of `~/open-corpus` for the title found nothing; no other Wroot Press site hosts this translation (the Bibliotheca / Press repos hold no Opusc. XIV); the only address is `bonaventure.wrootpress.com/quare-fratres-minores`. **Open corpus.** `robots.txt` and `llms.txt` are generic (all crawlers, the licence statement); the chunk records carry `license_source` Public Domain Mark 1.0 and `license_translation` / `license_apparatus` CC BY-NC 4.0; the Additamentum record names no author, as required. Nothing to change.

## PASS 7 — ledger three-step (ruling 282), re-run

`build-citations.py` → `build-authorities.py` → `build-index-json.py` re-run (python3.11 / python3 / python3.11): "printed slips (r.57 C2): 37 annotated, 0 stale"; **`git status` unchanged** (no tracked file moved; `index/citations.tsv`, `index/authorities.tsv`, `manual-review/citation-qa-report.md`, `index/works.tsv`, the runover ledger all as committed in `b3df5eb6`). The work contributes 65 citation rows (22 `crossref|chunk`, 3 `page-multi`, 1 `unresolvable`, 2 scripture-chapter, 31 scripture-verse, 5 excluded authority rows) and 15 authority rows.

**D1 — four false cross-reference edges (the one data defect).** The resolver read the page numbers of Sbaralea's *Bullarium Franciscanum* as pages of the Quaracchi edition and filed them to Sentences chunks:

| note | printed | wrongly bound to |
|---|---|---|
| p. 377 n. 7 | `Sbaralea, Bullar. Franciscan. tom. I. n. 46. pag. 58` | `bon-sent-I-d2-a1-q4` |
| p. 380 n. 1 | `tom. I. n. 2. pag. 2` | `bon-sent-I-proem` |
| p. 380 n. 1 | `loc. cit. n. 224. pag. 214` | `bon-sent-I-d11-a1-q2` |
| p. 380 n. 1 | `loc. cit. tom. II. n. 39. pag. 29` | `bon-sent-II-d1-p1-a2-q2` |

These would show as spurious "cited by Opusc. XIV" backlinks on four Sentences pages after the deploy. It is the class the Apologia and Determinationes gates retired with `CROSSREF_SLIPS` entries (J-40; rulings 431, 376). All other edges read correctly: p. 377 n. 3 and p. 378 n. 2 → `bon-det-p1-q1-6`; p. 382 n. 4 (*pag. 357, nota 7*, with its `ibid`) and p. 384 n. 6 and p. 379 n. 10 → `bon-det-p2-q1-3`, **and the inbound pair is closed: `bon-det-p2-q10-16` p. 369 n. 2 and `bon-quare-add` p. 382 n. 4 both bind to p. 357 n. 7 (`fn-p357-7`)**; p. 380 n. 7 *pag. 332, nota 13* → `bon-trib`, *pag. 318* → `bon-apol-c12-a`; p. 383 n. 3 *pag. 381, nota 8* → `bon-quare`; the self-references on p. 377 n. 7 and p. 380 n. 1; the tom. IV cites (p. 381 n. 9, p. 381a n. 1, p. 382 n. 5, p. 383 n. 4) and the *Comment. in Luc.* cite. The one `unresolvable` is p. 380 n. 1 `loc. cit.` (relative-bare, class J-42; fine).

Not bound by the tool, recorded for the J-list (item 462): p. 375 n. 7 `supra Opusc. VIII. de Sex alis Seraphim, c. 6. n. 19` (J-27's recorded inbound, already queued) and p. 376 n. 3 `supra Opusc. XI. Apologia pauperum, c. 12. n. 3` (the same by-title class); the `Bonav., IV. Sent. d. 17 …` cites are `authority`-class rows, not edges.

## PASS 8 — `addresses.mjs` (`b3df5eb6`): effect on every other work

**The change.** `site/scripts/lib/addresses.mjs`, when a chunk id starts with the work's prefix and the prefix carries no trailing dash (the bare-prefix body `bon-quare`), now also strips a leading dash from the suffix, so `bon-quare-add` gives the unit `add`, not the unsafe `-add`. Before, `UNIT_RE` rejected `-add` and the build threw.

**Method.** The pre-change file was taken from `git show b3df5eb6~:site/scripts/lib/addresses.mjs` and the current file copied, both into the scratch directory. A script loaded the regenerated `site/src/data/content.json` (35 books), and for **each book separately** deep-copied it, ran the OLD `assignAddresses` and the NEW one, and compared `slug`, book `path`, every division `path` and every chunk `path`. Then it ran the NEW function over all 35 books together (collision check) and compared every chunk path to the one stamped in `content.json`.

**Result.** **34 of 34 other books identical, 0 differences, 2,536 chunk addresses compared.** The only book on which the old function differs is `quare-fratres-minores`, where it **throws** (`bon-quare-add gives an unsafe unit "-add"`). New function on all books together: no collision, **0 mismatches** with the stamped paths. The new addresses: `bon-quare` → `/quare-fratres-minores/text`, `bon-quare-add` → `/quare-fratres-minores/add`; `bon-quare` alone (the state of `HEAD~`) gave the same `/text`, so the body's address does not move. Only works whose first chunk id is a bare prefix could ever reach the new branch, and none other has a sibling. Verdict: **safe, ratify (item 461)**. The one thing to know: a two-chunk work's body is `/text` and its Additamentum `/add`; once deployed these addresses are permanent (SITE-PLAN: an address is as permanent as its id).

## PASS 9 — plates

`raw/vision/vol8/` holds `p-337.png` … `p-386.png` (50 files); all are gitignored and regenerable with `extract-pages.py`. **Opusc. XV begins on p. 386** (the `OPUSCULUM XV. / EPISTOLA DE SANDALIIS APOSTOLORUM` display leaf), so p-386 stays. Rulings 436 / 440 held the deletion of pp. 337–374 until XIV closes; with XIV's own pp. 375–385 that is **pp. 337–385 = 49 files, 102 MB**. The earlier `rm` was blocked by the session permission guard, so the command is Wilson's to run (item 463).

## THE DOCKET: items 453–467 (each answerable in one word; ⭐ = recommendation)

### A. Defects (453–454)

**453. D1: retire the four false Sbaralea edges.** Add four `CROSSREF_SLIPS` entries to `tools/build-citations.py`, keyed `(chunk, section, raw_text)`: `("bon-quare", "apparatus:p377-7", "pag. 58", …)`, `("bon-quare", "apparatus:p380-1", "pag. 2", …)`, `("…", "pag. 214", …)`, `("…", "pag. 29", …)`, each with the reason "cites Sbaralea's *Bullarium Franciscanum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-…`; NOT a printed slip, a wrong `page` edge retired (bon-quare; J-40 class)". Then re-run the three-step ledger and commit `index/citations.tsv`, `index/authorities.tsv` (if it moves) and the QA report; `check-vol5-apparatus.py` and `build-content.mjs` unaffected. *Options:* (a) add the four entries and re-run; (b) leave the four backlinks. ⭐ **(a).**

**454. D2: `bon-quare-add` has no `paragraphs:` key.** The Additamentum numbers its own ¶¶ 1–13 after the unnumbered proem (scouting sheet, ruling 442; the Notes say `paragraphs` is "an unnumbered proem and ¶¶ 1–13"), `bon-trip-add2` / `add3` / `add4` carry theirs, and `content.json` shows `paragraphs` for the body only. One line in the frontmatter: `paragraphs: "1-13"`; then `validate-chunk.py`, `build-content.mjs`, `npx tsc --noEmit`. *Options:* (a) add `paragraphs: "1-13"`; (b) leave. ⭐ **(a).**

### B. Notes wording (455–457; Notes only, no Latin or English text changes)

**455. The cod. A shelfmark.** Both plates read **550**: the elenchus (p. LXXI, 300 dpi, no. 1) and the Tabulae (p. CXX, 400 dpi crop, *Pro opusculo XIV*), the 5s identical to the 5 of *1504* and *1457*. The scouting sheet's "the Tabulae read 530" was the IA text layer, which reads 530 at both places; it also reads the colophon *1457* as `14.37`: one worn flat-topped 5, misread as 3 each time. Proposed Notes line in `bon-quare` (replacing "the elenchus's digits, 530 or 550, belong to the Prolegomena and are for the work-close gate"): *"Cod. A is Wolfenbüttel, Ducal Library, cod. Helm. **550** as printed in the Prolegomena's elenchus (p. LXXI) and in the Tabulae (p. CXX), read on the plate in both places; the IA text layer's 530 is an OCR confusion of the same worn 5 that gives 1437 for the colophon's 1457. The shelfmark has not been checked against any outside catalogue (ruling 450); it is not named in the text or apparatus of either chunk."* Same one-line pointer in the Notes of `bon-quare-add`. *Options:* (a) state 550 as printed, with the flag that it is unchecked outside the volume; (b) state "550 or 530, unresolved". ⭐ **(a).**

**456. The edition names.** The Tabulae (p. CXX) list for Opusc. XIV exactly two collated editions: **1. Veneta an. 1504, 2. Romana an. 1773** (the same Tabulae print, for Opusc. XIII's second part, *1. Argentinensis an. 1495, 2. Veneta an. 1504, 3. Romana an. 1773*). § 4 (p. LXXI) names *editione Argentinensi an. 1495 et subsequentibus* as carrying the Additamentum. The two do not contradict: *ed. 1* and *ed. 2* are the Tabulae's Venice 1504 and Rome 1773 (p. 385 n. 3 quotes ed. 2 on *tom. 13. concil. col. 1098* and *ed. Venet. an. 1717*, consistent with Rome 1773's annotator); Strassburg 1495 is named only in § 4 as an early print of the Additamentum and is never collated, so it has no siglum. The reading is an inference from the Tabulae, not stated in the Prolegomena, so it stays flagged. Proposed Notes line in both chunks (replacing "the Prolegomena name the first edition *Argentinensis an. 1495* where the Tabulae name two editions … not reconciled in print"): *"The sigla stand as printed. The Tabulae (p. CXX) give two collated editions for this work, Venice 1504 (ed. 1) and Rome 1773 (ed. 2); the Prolegomena (§ 4) name the Strassburg edition of 1495 as an early print carrying the Additamentum, but no apparatus note cites it. The Prolegomena do not say in so many words which edition ed. 1 is; the identification with Venice 1504 is read from the Tabulae and is flagged, not settled (ruling 450)."* *Options:* (a) that wording; (b) keep the present "not reconciled" wording. ⭐ **(a).**

**457. Notes housekeeping (both chunks).** (1) `bon-quare` Notes, Registry paragraph: *"`"381a"` PENDING until `bon-quare-add`"* is stale (the entry is in `KNOWN_TOTALS_VOL8`); say it landed. (2) `bon-quare` Notes first paragraph, *"(chunk `bon-quare-add`, not built here)"*, and the "Hand-off to `bon-quare-add`" paragraph: reword to "built as a separate chunk". (3) `bon-quare-add` Notes, "Hand-off" paragraph: *"Remaining for the Opusc. XIV work-close gate: …"* → "Closed at the work-close gate (2026-12-06, `manual-review/vol8-quare-fratres-workclose-gate.md`)", and the Registry sentence *"`VOL8_WORKS` is NOT touched (the gate)"* → "added at the gate". (4) `bon-quare` Notes slips list: reorder S3 before S4 and put the full stop before it. (5) The two shelfmark / edition lines of items 455–456. *Options:* (a) apply; (b) leave. ⭐ **(a).**

### C. Ratifications (458–459, 461–462)

**458. Register ratified as built.** Rulings 443–449's rows (*plebanus* "parish priest", *proprius sacerdos* "one's own priest", *ratihabitio* "ratification", *licentia* "leave", *idiota* "unlettered man", *in articulo necessitatis* "in the extremity of need", *tabula* "plank", the two Explicits) on top of ruling 430's, which hold with no deviation (Pass 4). Binding on Opusc. XV. *Options:* (a) ratify; (b) rule otherwise. ⭐ **(a).**

**459. Printed slips kept as printed, ratified.** Latin `Iacubus`, `sacc. XIII.`, `praececeptum`, `praeindicat`, the worn 5 in `1457` and `c. 2. n. 5`, `Num. 3.`, `allegatus`; none emended, no Corrigenda row for pp. 375–385 (p. 758 has none). *Options:* (a) ratify; (b) emend. ⭐ **(a).**

**461. `addresses.mjs` change (`b3df5eb6`) ratified.** Verified in Pass 8: no other chunk's address changes (34 books, 2,536 chunks). Addresses `/quare-fratres-minores/text` and `/quare-fratres-minores/add` become permanent at the first deploy. *Options:* (a) ratify; (b) ask for a different unit name for the body before the first deploy (e.g. `/treatise`), which is a one-line registry change. ⭐ **(a).**

**462. J-items.** (i) **J-44 (new): outside-work page cites** (Sbaralea's *Bullarium Franciscanum* `tom. N. n. N. pag. N`; with J-40's Chartularium and the Analecta cases) read as pages of this edition: the four test cases of item 453, all on `bon-quare`. (ii) J-27's inbound list gains p. 376 n. 3 (`Opusc. XI. Apologia pauperum, c. 12. n. 3`) beside p. 375 n. 7. Nothing is built. *Options:* (a) record in the J-list, build nothing; (b) build now. ⭐ **(a).**

### D. Registry, plates, close (460, 463–465)

**460. `VOL8_WORKS`: add the `quare-fratres-minores` row, `complete: true`; Classis II stays incomplete.** `site/scripts/build-progress.mjs` has no row for the work (it ends at `determinationes-quaestionum`, l. 226), so `build-progress` prints "WORK SLUG NOT IN THE VOL V/VI MAP: quare-fratres-minores". The row (the ruling-215 / 435 form): `{ slug: "quare-fratres-minores", title: "Why the Friars Minor Preach and Hear Confessions", first: 375, last: 385, complete: true, classis: CLASSIS_II }, // Vol VIII rulings 441-452; complete: true at the work-close gate (item 460, 2026-12-06)`. Then `node scripts/build-progress.mjs` (the warning gone, Tome VIII 380 / 676) and a full site build checked in `site/out/` before the deploy. *Options:* (a) add with `complete: true`; (b) add with `complete: false`. ⭐ **(a).**

**463. Plate deletion: pp. 337–385, keep p-386.** Forty-nine files, 102 MB, gitignored and regenerable (`extract-pages.py`, PDF = printed + 132). Wilson runs it by hand (the session guard blocked the earlier `rm`):
```
ls ~/bonaventure-sentences/raw/vision/vol8/p-3{37..85}.png | wc -l      # expect 49
rm ~/bonaventure-sentences/raw/vision/vol8/p-3{37..85}.png
ls ~/bonaventure-sentences/raw/vision/vol8/p-386.png                    # expect 1: kept for Opusc. XV
```
Do it after items 453–457 are applied (no apply step reads these plates again: 453 is a tool entry, 454 and 457 are Notes, 455 and 456 rest on the two Prolegomena leaves, which are not in `raw/vision/`). *Options:* (a) delete; (b) keep p-375…385 for the apply and delete 337–374 only; (c) keep all. ⭐ **(a).**

**464. Close Opusc. XIV on the record.** ⭐ **Close Opusc. XIV once 453–463 are ruled and applied.** The apply is small: **tool** 453 (four `CROSSREF_SLIPS` entries) then the three-step ledger re-run and a diff (only `citations.tsv`, the QA report and the four backlinks should move); **chunk** 454 (one frontmatter line), 455–457 (Notes only, both chunks); **code** 460 (one row plus a site build); **plates** 463; then suite (apparatus, census, `validate-chunk`, `build-content`, `tsc`, `build-progress`). Everything else records or ratifies as built.

**465. Burn note and next work.** Next is Opusc. XV (*Epistola de sandaliis Apostolorum*, p. 386 onward), a new work needing its own mini-pilot and "which model, and go?" before it starts. This gate ran within ruling 452's ≈ 1.7M ceiling (reading about ten plate crops, two Prolegomena leaves, the ledger re-run and the address diff; no per-step token count was recorded). ⭐ **Which model, and go?** (ruling 438's form: Sonnet for the scouting, its decisions to Wilson before the first chunk is built).

### E. Push and deploy (466–467: Wilson's own OK each, no ⭐)

**466. ⛔ READY TO PUSH — Wilson's own OK, no ⭐; the push and the production deploy are SEPARATE hard stops.** Branch `master`; `git rev-list --count origin/master..master` = **41 unpushed commits** before this gate's two commits (**43 after them**), carrying Opusc. XII, XIII and XIV and their gates. Merging is not deploying, and a push never deploys this site. `git push origin master` is a **protected action**; the exact command, nothing happens on "no":
```
git push origin master
```
*Options:* **push / not yet.** No ⭐.

**467. ⛔ READY TO DEPLOY — Wilson's own OK, no ⭐; separate from 466; one deploy per OK; this site is NOT git-connected (push ≠ deploy).** Ruling 440 holds the deploy until XIV closes; **Opusc. XII, XIII and XIV then deploy together.** The sequence (as the earlier gates' items 413 / 440):
```
python3.11 tools/build-citations.py
python3 tools/build-authorities.py
python3.11 tools/build-index-json.py
cd site
node scripts/build-content.mjs
npx vercel build --prod
npx vercel deploy --prod --prebuilt --archive=tgz      # add --scope wilson-pruitts-projects on "Not authorized" (CLAUDE.md)
```
Run from `site/` for the two `vercel` commands. **What would ship:** Opusc. XII (`/tribus-quaestionibus`), XIII (`/determinationes-quaestionum`), XIV (`/quare-fratres-minores/text` and `/add`) on top of what the last production deploy carried; `/tome/8` cards, `/progress`, the export, the index data. **If 453–457 and 460 are applied first, the build carries the corrected backlinks, the Notes, the paragraphs label and the `complete: true` row.** Verify by served content (`/quare-fratres-minores/add` shows the "judged spurious" status line; `/tome/8` lists three new works; `/progress`; the four Sentences pages carry no Opusc. XIV backlink), never by re-running the deploy; check `npx vercel ls` before, and if output is cut off check there rather than deploy twice. *Options:* **deploy / not yet.** No ⭐.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. The defects (D1, D2, the Notes statements, the absent `VOL8_WORKS` row) are listed, not fixed. The ledger trio was re-run and moved nothing in git; `site/src/data/content.json`, `src/data/*` and the other generated site data are gitignored and were regenerated in place by the suite (no tracked file changed).

## SUITE AT THE GATE (2026-12-06)

Apparatus vol8 78 chunks / 3,941 entries · census 78 / 78, 234 runovers, "Rosters agree" · `validate-chunk` both chunks · live `[?]` none · polish-style CLEAN (78) · `build-content` 35 books, 2,538 / 2,538 · `tsc` 0 · `build-progress` warns only for the absent row · ledger three-step: no change in git.

## APPLIED STATUS (2026-12-06, after Wilson's "approve all" = items 453–462 and 464 as their star recommendations)

| Item | Status |
|---|---|
| 453 D1 | APPLIED: four `CROSSREF_SLIPS` entries; ledger re-run: slips 37 → 41 annotated, 0 stale; `citations.tsv` (4 rows) + QA report moved, authorities / index JSON unchanged |
| 454 D2 | APPLIED: `paragraphs: "1-13"` on `bon-quare-add` |
| 455 shelfmark | APPLIED: 550 as printed, flagged unchecked outside the volume (Notes, both chunks) |
| 456 edition names | APPLIED: Tabulae reading in Notes of both chunks, still flagged |
| 457 Notes | APPLIED: stale lines tidied, S3 before S4 |
| 458 register | RATIFIED as built |
| 459 slips | RATIFIED as printed |
| 460 VOL8_WORKS | APPLIED: row added, `complete: true` |
| 461 addresses.mjs | RATIFIED |
| 462 J-items | RECORDED (J-44; J-27 inbound) in `vol8-apologia-pauperum-gate.md`; nothing built |
| 463 plates | APPROVED; deletion carried out separately (not in this apply) |
| 464 close | CLOSED 2026-12-06 |
| 465 next work / model | NOT approved, unanswered |
| 466 push / 467 deploy | NOT approved, unanswered |
