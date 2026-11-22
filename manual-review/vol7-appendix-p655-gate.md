# Vol VII — APPENDIX p. 655 GATE (the *Expositio Threnorum Ieremiae Prophetae*, pp. 607–651, and the *Expositio Orationis Dominicae*, pp. 652–655; ruling 170: the one gate for the whole Appendix) — CLOSED

**STATUS: CLOSED 2026-11-22.** Docket ruled by Wilson in one sitting ("Approve all", 2026-11-22: every ⭐ recommendation of the evidence sheet adopted as written) → Vol VII rulings 196–229 in `manual-review/vol7-pilot-setup.md` § APPENDIX p. 655 GATE (binding summary).

**VOL VII'S TEXT IS COMPLETE** (§ VOL VII TEXT COMPLETE).

**Procedure (the p. 604 gate's):** a read-only agent compiled the evidence sheet, `manual-review/vol7-appendix-p655-gate-evidence-sheet.md` (items 196–229), and ran Passes 1–4 into `manual-review/vol7-appendix-p655-gate-passes-draft.md` (both at `4e0009a`). Wilson ruled; the chunk edits, the one code commit, the build chain, the built-output checks and this record followed.

**Scope: the 11 chunks of pp. 607–655** (`bon-thren-prooem` → `bon-thren-c4-v1-22`, ten; `bon-orat`, one; 223 numbered paragraphs; 500 apparatus entries) **and the site code that labels the two works.**

---

## PASS 1 — live flags: **AS EXPECTED**

`check-live-flags.py vol7` → 143 chunks, **2 occurrences = one flag, La + En: `bon-luc-c5-v12-16` p. 122 n. 11** (*A C G E [?]*). Same after the edits. Stays open (rulings 152, 226). The Appendix adds none (ruling 219).

## PASS 2 — mechanical suite: **CLEAN** (figures in § CLOSE)

## PASS 3 — read-through / register census: items 196–218 as the evidence sheet; all ruled

## PASS 4 — plate re-reads done for the sheet (items 219–221); plate cleanup **REPORTED, NOTHING DELETED (deletion OWED, Wilson's OK)**

`raw/vision/vol7/p-605.png … p-657.png`: 53 files, ~201 MB, 300 dpi, gitignored, regenerable (`python3.11 tools/extract-pages.py --volume vol7 --pages N --dpi 300`; `pdf = printed + 26`). Deletable now (ruling 228); the command is Wilson's to say yes to (zsh: check the expansion against `ls` first). Still owed separately from ruling 158: pp. 88–471 (384 files, ~1.4 GB); `p-858.png` (the Corrigenda) with either.

---

## THE DOCKET — RULED 2026-11-22, "Approve all"

| # | item | ruling | lines applied |
|---|---|---|---|
| 196 | "Cite this" for a `dubium` work | ruling 181's wording; no unit for a one-chunk work | code |
| 197 | JSON-LD / reading-layer `author` | JSON-LD: no `author`, `disambiguatingDescription`; export: `author: null` + `author_note` + `attribution` | code |
| 198 | `/progress` work map | three rows, Luke complete, two labelled | code |
| 199 | *contritio* | "crushing" at the lemma; "contrition" for penance; `tr-contritio` | 5 + def |
| 200 | Cap. I ¶ 8, Cicero | as printed; `tr-condignatio` | 1 + def |
| 201 | exported `## Notes` | renamed `working_notes`; README sentence | code |
| 202 | `index/works.tsv` | written by `build-index-json.py`; README sentence | code + new file |
| 203 | reader-facing strings | ratified as built | 0 |
| 204 | regeneration chores | chain re-run; `citations.tsv`, `authorities.tsv` unchanged | 0 |
| 205 | *exinanitio* | split by sense ratified | 0 |
| 206 | `bon-orat` ¶ 5 *planctus* | "the laments" | 1 |
| 207 | "Sanctified be thy name" | ratified; ruling 175 amended in place | 0 |
| 208 | *dissipare / dissipatio* | row ratified; `c4` ¶ 13 conformed | 1 |
| 209 | *querimonia* | "complaint" ratified | 0 |
| 210 | *deprecatio*, *concessio* | ratified | 0 |
| 211 | *furor*; *subversio* | "fury" ratified; *subversio* → "overthrow" at 12 sites | 9 |
| 212 | the rest of the table; reports 183 / 186 | ratified; closed | 0 |
| 213 | lemma departures, quotation bounds | ratified as disclosed | 0 |
| 214 | letters and tags | ratified; ruling 166 amended in place | 0 |
| 215 | verse-quotation form | one rule, both as built | 0 |
| 216 | `c3-v1-18` ¶ 10 citation form | "in John, the sixth chapter" | 1 |
| 217 | stray » | English drops it at both sites (`c4` ¶ 10) | 0 (same line as 211) |
| 218 | `[so printed]` on apparatus slips | three marks | 3 |
| 219 | p. 633 n. 9 *n. 32* | stands, unmarked; Notes rewritten | 0 |
| 220 | p. 608 n. 7 *A C* | `[so printed: …]` in the English | 1 |
| 221 | the editors' Cicero pointers | all sound | 0 |
| 222 | marginalia re-reads | not done, not needed | 0 |
| 223–225 | ratification batches | ratified (less 206, 208, 211); ruling 169's sheet sentence amended | 0 |
| 226 | records | recorded | 0 |
| 227 | tool items | folded into J-1..J-12 + T-h; **QUEUED, NOT RUN** | 0 text |
| 228 | plates | pp. 605–657 deletable; **deletion owed, Wilson's OK** | — |
| 229 | closing Vol VII's text | closed on the record; push and deploy each asked separately; Vol VIII by a scouting sheet | — |

### Lines changed (English only; Latin untouched): **22 lines in 7 chunks + 2 `tr-` definitions** — the sheet's count exactly

| chunk | lines | items |
|---|---|---|
| `bon-thren-prooem` | 1 (l. 191) | 220 |
| `bon-thren-c1-v1-7` | 1 (l. 172) + `tr-condignatio` | 200 |
| `bon-thren-c2-v11-22` | 6 (ll. 116, 121, 125, 131, 133; 153) + `tr-contritio` | 199 (5), 211 (1) |
| `bon-thren-c3-v1-18` | 1 (l. 146) | 216 |
| `bon-thren-c3-v43-66` | 1 (l. 241) | 218 |
| `bon-thren-c4-v1-22` | 9 (ll. 116, 118, 120, 122, 149, 151, 154, 168; 158) | 211 (8, eleven sites), 208 (1), 217 (on l. 149) |
| `bon-orat` | 3 (ll. 98, 259, 287) | 206, 218 (2) |

Every target line was re-read and matched the sheet's "before" string exactly; no item was stopped. All eleven `## Notes` brought into line (each gate item tagged with its ruling; `c2-v11-22` (b) and prooem (c) rewritten per 219 / 220; the struck claims kept visible); `transcription_status` of the seven edited chunks records the gate and the new counts.

### Re-counts after the edits (English and Apparatus of the eleven)

"in the sixth of John" **0** · "dissipation" **0** (in the English; the word survives only struck in `c4`'s Notes) · "subversion" **0**; "overthrow" 25; "overturn" 7 (heart and justice, as ruled) · `c2-v11-22` "contrition" at exactly the three penance sites (¶ 22 *contritione vehementi*, ¶ 28 *dolor contritionis*, ¶ 40) · "zeal »" **0** · "mournings" **0** · `tr-` definitions **14** (12 + `tr-condignatio`, `tr-contritio`) · `[so printed` **11** (7 + three of 218 + one of 220) — the sheet's denominators.

### The code commit (rulings 196, 197, 198, 201, 202): five files changed, one new

`site/src/components/chunk-view.tsx` (196, 197) · `site/scripts/lib/reading-layer.mjs` (197, 201) · `site/scripts/build-export.mjs` (197, 201, 202; README scope corrected to "Vols. I–VII as far as translated") · `site/scripts/build-progress.mjs` + `site/src/app/progress/page.tsx` (198) · `tools/build-index-json.py` (202) → **`index/works.tsv`** (new, tracked). `site/vercel.json` was regenerated by `build-redirects.mjs` in the same build (the Appendix's `/browse/20`, `/browse/21` redirects, absent until now) and is committed with the code.

### Verified in the built output (`site/out/`, `export/`, after `next build` + `build-siblings.mjs`)

- `out/threnos/c1-v1-7.html` Cite: "*Expositio Threnorum Ieremiae Prophetae* (at the least doubtful, *saltem dubium*), Cap. 1, Vers. 1-7, in S. Bonaventurae *Opera Omnia* (Quaracchi, 1895), tom. VII, Appendix, pp. 610–616." JSON-LD: no `author`; `"disambiguatingDescription":"Printed in the Appendix of Tome VII of the Quaracchi Opera Omnia of St. Bonaventure as at the least doubtful (saltem dubium)."`
- `out/oratio-dominica/text.html` Cite: "*Expositio Orationis Dominicae* (at the least doubtful, *saltem dubium*), in S. Bonaventurae *Opera Omnia* (Quaracchi, 1895), tom. VII, Appendix, pp. 652–655." JSON-LD as above.
- `"author":{"@type":"Person"` on **0 of the 11** Appendix pages. A Luke page (`out/lucam/c1-v5-17.html`) keeps `"author":{"@type":"Person","name":"St. Bonaventure"}` and the genuine Cite form.
- `out/threnos/prooem.json`: `"author": null`, `author_note` (the sentence above), `"attribution": "dubium"`, `apparatus.working_notes`; `prooem.plain.txt` line 2 = the note; a Luke `.plain.txt` line 2 = "by St. Bonaventure".
- Export `bonaventure-2026-11-22.jsonl.gz`: `bon-thren-c1-v1-7` `author` null + `author_note` + `attribution` + `working_notes`; **0 lines contain `translators_notes`** (none in `out/` either); the txt mirror's line 2 is the note. `export/README.md` carries the `working_notes` sentence and the `index/works.tsv` / `author_note` sentence.
- `build-progress.mjs`: **no outside-work-map warning**; Tome VII **651 / 655, `complete`**; rows `lucam` 602 / 602 complete, `threnos` 45 / 45 complete `dubium`, `oratio-dominica` 4 / 4 complete `dubium`. `out/progress.html`: "Expositio Threnorum Ieremiae Prophetae · Appendix, at the least doubtful (saltem dubium) pp. 607–651 45 / 45 pp. · Complete"; likewise the *Oratio*; Luke "602 / 602 pp. · Complete".
- `index/works.tsv`: 21 rows, header `id_prefix slug book tome title attribution`; `bon-thren threnos 20 7 Expositio Threnorum Ieremiae Prophetae dubium` and `bon-orat oratio-dominica 21 7 Expositio Orationis Dominicae dubium`; the other nineteen blank.
- `npx next build`: **succeeded**, 3,285 static pages.
- ⚠ **For Wilson's look, not changed (outside the gate's spec):** `/progress`'s generic complete-volume note now shows for Tome VII as it already does for Tomes I, IV, VI ("The commentary is complete. 4 leaves of this volume carry no page record: … transcribed under a neighbouring page's number …"); for VII the 4 leaves are half-titles and blanks (pp. 1–2, 605–606). And the volume's own description line names only Luke ("Commentarius in Evangelium S. Lucae · The full commentary on the Gospel of Luke").

---

## CLOSE — suite re-run after the edits (2026-11-22), against the baseline

| check | after the edits | baseline (passes draft) | difference |
|---|---|---|---|
| live flags | **vol7 143 chunks, 2 occurrences = 1 flag** (`c5-v12-16` p. 122 n. 11) | same | none |
| `check-vol5-apparatus.py --volume=vol7` | **143 chunks, 7,913 entries, all checks passed** | same | none |
| `check-vol5-census.py --volume=vol7` | **143 / 143; 335 runovers (292 gutter / 43 page; 132 positive, 11 negative)**; "Rosters agree" | same | none |
| `polish-style-scan.py --volume 7` | **CLEAN (vol7, 143 files)** | same | none |
| `validate-chunk.py` (the eleven) | **11 checked, 0 failed** | same | none |
| `build-citations.py` | **50,009 records**; QA 213; anaphora 2,384 + 86, unresolved 483; coordinate ibid. 503 (393 / 110); printed slips 23, 0 stale | same | none (`citations.tsv` unchanged) |
| `build-authorities.py` | 20,364 records | same | none (`authorities.tsv` unchanged) |
| `build-content.mjs` → `build-index-json.py` → `build-content.mjs` | **21 books, 2,460 / 2,460 translated**; crossref 1,950 cited / 11,675 backlinks; authorities 89 / 444 / 20,364; works sidecar 21 / 2 `dubium` | — | + `index/works.tsv` |
| `next build` | 3,285 static pages | 3,285 | none |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`.

---

## VOL VII TEXT COMPLETE

**Tome VII is translated entire, pp. 3–655:** the *Commentarius in Evangelium S. Lucae* (**132 chunks**, pp. 3–604, closed at the p. 604 gate) + the Appendix's *Expositio Threnorum Ieremiae Prophetae* (**10 chunks**, pp. 607–651) and *Expositio Orationis Dominicae* (**1 chunk**, pp. 652–655), both printed by the editors as at the least doubtful (*saltem dubium*) and labelled so on every page, index, export record and the progress page = **143 chunks, 7,913 apparatus entries**, rulings 1–229.

- **One open `[?]`:** Luke p. 122 n. 11 (`bon-luc-c5-v12-16`, *A C G E [?]*), ruling 152; nothing but a second copy settles it.
- **Owed, each Wilson's own OK:** (1) `git push origin master`; (2) the ONE deploy (CLI, not git-connected: recipe in the repo `CLAUDE.md` § Build and deploy, `--scope wilson-pruitts-projects`; one deploy per OK, checked by served content, never re-run); (3) plate deletion pp. 605–657 (53 files, ~201 MB; and ruling 158's pp. 88–471). Also Wilson's own look in his browser at `/threnos`, a chunk page, `/oratio-dominica/text`, `/tome/7`, `/progress` (ruling 181's owed look at the status line).
- **Still queued:** the J-list tool job J-1..J-12 + T-h with the Appendix's sites (ruling 227), run on Wilson's word, report → fix → report. Optional, each on its own word: the export upload to R2; a verse-by-verse Douay re-comparison of the nine later Threni chunks (213); the optional clause on `/progress` (198).

**What's next (item 229):** no work after the Appendix is named anywhere in the repo. `build-progress.mjs` measures Tome VIII at 676 pp., Tome IX at 729, Tome X at 277 (not counted); none has a chunk, raw-text check or work map. **The next step is a Vol VIII setup-and-scouting session** (the volume's own index read, works and page ranges tabled, book ids from 22, the genre question per work, which rulings carry), a planning session ending in a written sheet, started only on Wilson's word.
