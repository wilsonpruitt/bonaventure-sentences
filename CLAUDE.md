# Bonaventure Sentences — Project Guide for Claude

You are working on an English translation of **St. Bonaventure's *Opera Omnia*** (Quaracchi edition, 1882–1902). ⭐ **Current front (2026-10-04): Vol VI (Commentary on Ecclesiastes); Vol V is closed and deployed. Sessions follow § "VOL VI — SESSION WORKFLOW": build chunks one subagent at a time, continuously, and check in only at a stop.** Older status (2026-09-06): **Books I–IV are complete and published** (Vols I–IV, all Tier 2). The active front is **Vol V**, where the Breviloquium, Itinerarium, De reductione, the Collationes in Hexaemeron, the *Collationes de septem donis*, the *Collationes de decem praeceptis* and the **QD de scientia Christi** (pp. 3–43, seven quaestiones, shakedown + work-close gates closed, **pushed and DEPLOYED 2026-09-05**) are ALL COMPLETE. **The next work is the *QD de mysterio Trinitatis*, pp. 45–115** — its **mini-pilot is FROZEN 2026-09-05** (§ MYSTERIO TRINITATIS below; evidence in `manual-review/mysterio-trinitatis-pilot-scouting.md`): **fifteen chunks, one per articulus** (`bon-qmt-q{1..7}-a{1,2}` + `bon-qmt-q8`), settled on Quaracchi's own 26 internal `q. N. a. N.` cross-references. **ALL FIFTEEN are BUILT (pp. 45–115, 519 apparatus entries, zero `[?]` in all fifteen): `bon-qmt-q1-a1` (45–51, 54) · `bon-qmt-q1-a2` (51–58, 53) · `bon-qmt-q2-a1` (59–63, 29) · `bon-qmt-q2-a2` (63–68, 40) · `bon-qmt-q3-a1` (68–73, 34) · `bon-qmt-q3-a2` (73–78, 35) · `bon-qmt-q4-a1` (78–84, 44) · `bon-qmt-q4-a2` (84–87, 24) · `bon-qmt-q5-a1` (87–92, 35) · `bon-qmt-q5-a2` (93–96, 30) · `bon-qmt-q6-a1` (96–102, 44) · `bon-qmt-q6-a2` (102–106, 28) · `bon-qmt-q7-a1` (106–109, 28) · `bon-qmt-q7-a2` (109–112, 19) · `bon-qmt-q8` (112–115, 22). The SHAKEDOWN GATE IS CLOSED at p. 68 (2026-09-06, `manual-review/vol5-mysterio-trinitatis-shakedown-gate.md`) — ZERO defects in scope, both carried questions ruled. ⭐⭐⭐ ***vacatio*/*quies* IS RULED at `q5-a2` on the *quies* side ONLY — and one of the two predicted sites was a hyphenation artefact** (below). ⚠ **`q7-a2` met the *vacatio* site and found it textually insecure (its own note: *D potius legi deberet vetando*) — the pair was APPLIED, not ratified; for the work-close gate.** **The work is COMPLETE and its WORK-CLOSE GATE IS CLOSED (2026-09-15, `manual-review/vol5-mysterio-trinitatis-workclose-gate.md`); owed: push + deploy (each a hard stop), then the *De perfectione evangelica* mini-pilot.** Deploy boundary is the work close at p. 115. The live site is https://bonaventure.wrootpress.com. Always defer to `next-session-resume.md` for the exact current position.

This file is loaded into every Claude Code session in this repo. Read it before making changes to translation files or the build pipeline.

## Project structure

- `vol1/bon-sent-I-d{N}-*.md` — Bonaventure text chunks. One file per logical unit (littera, divisio, quaestio, dubia). **This is where 95% of the work happens.**
- `raw/bonaventure_vol1_raw.txt` — OCR'd full text of Quaracchi Vol. I, used to extract chunk content.
- `raw/doctorisseraphic11bona.pdf` — source PDF, 54 MB, **gitignored** (request separately).
- `raw/vision/vol1/p-NNN.png` — page images at 200 dpi. Generate with `python3.11 tools/extract-pages.py --volume vol1 --pages 48-51`.
- **Read plates from the archive's page JPEGs (`tools/fetch-leaves.py`; Vol VIII: `tools/vol8-recheck-locate.py`), never from the PDF or `extract-pages.py`:** PDF compression drops thin strokes and invents "worn" letters (Vol VIII ruling 815).
- `tools/` — Python utilities (apparatus translation, page extraction, chunk scaffolding).
- `site/` — Next.js 16 App Router site that renders the chunks. Static export, deployed to Vercel. **Only the project owner deploys to production.**
- `translation-prompt.md` — original LLM translation prompt. Partly outdated (see "Translation depth" below).

## What a "Tier 2" chunk looks like

Every chunk is a single Markdown file with this structure:

```markdown
---
id: "bon-sent-I-d{N}-{pars-if-any}-{articulus-if-any}-{q}"
volume: 1
book: 1
distinctio: N
pars: 1 | 2       # omit if the distinction has no pars division
articulus: N      # omit for divisio, littera, dubia
quaestio: N       # only for type: quaestio
type: quaestio | littera | divisio | dubia
title_la: "Utrum veritas sit proprietas divini esse"
title_en: "Whether truth is a property of the divine being"
printed_pages: [150, 151, 152]
pdf_pages: [252, 253, 254]
source: "S. Bonaventurae, Opera Omnia, Tomus I (Quaracchi, 1882), pp. 150–152"
has_scholion: true
has_apparatus: true
transcription_status: "Phase C Tier 2 complete — Latin body, English body, scholion (I–IV), 10-footnote apparatus (YYYY-MM-DD)"
format_version: 1
---

# Short breadcrumb (not rendered on the page — page composes its own title)
## *Title in italic*

---

## Latin
<!-- page 150 -->

### Articulus I. *De veritate Dei.*
### Quaestio I. *Utrum veritas sit proprietas divini esse.*

Quod veritas sit proprietas divini esse, ostenditur...

1. *Primo* modo sic: Hieronymus ad Marcellam[^1], ...

2. Item, Augustinus *de Vera Religione*[^2]: ...

**Contra:**
1. Si veritas est Dei proprietas, ...

> **Conclusio.** Veritas, quatenus opponitur falsitati, ...

**Respondeo:** Dicendum, quod veritas ...

**Ad argumenta pro parte affirmativa:**
*Ad 1, 2, 5, 6.* Et sic procedunt ...

### Scholion
**I.** Sensus quaestionis est, ...
**II.** ...

---

## English

### Article I. *On the truth of God.*
### Question I. *Whether truth is a property of the divine being.*

That truth is a property of the divine being is shown from authorities and reasons.

1. *First*, thus: Jerome to Marcella[^1], ...

[...parallel structure...]

### Scholion
**I.** The sense of the question is whether truth belongs to God as something proper...
**II.** ...

---

## Apparatus

[^1]: **La.** Hieron., *Ep. ad Marcellam*. In nostra ed. c. 1 circa medium.
    **En.** Jerome, *Letter to Marcella*. In our edition, c. 1, near the middle.

[^2]: **La.** August., *de Vera Religione* c. 36, n. 66. ...
    **En.** Augustine, *On True Religion* c. 36, n. 66. ...
```

**A chunk is Tier 2 when**:
- Latin body fully cleaned of OCR artifacts, preserving Quaracchi's punctuation and italics for formulae
- English body parallel paragraph-for-paragraph, literal (not paraphrase) — especially for scholia and apparatus
- Scholion translated (both languages)
- Apparatus entries use `[^N]: **La.** ... **En.** ...` format with a blank line between La and En — `build-content.mjs` parses this exactly
- `[^N]` markers present in both Latin and English bodies at matching positions
- Page breaks as `<!-- page N -->` HTML comments at the right paragraph boundaries

## Tier-2 verification workflow (CRITICAL — read before doing any verification or rebuild)

**This workflow is the result of multiple costly false-starts. DO NOT improvise an alternative.**

> ### ⚠ VOL II OVERRIDE — read this first if `volume: 2`
>
> The recipe below was written for **Vol I** (single-column, near-perfect ABBYY OCR). **Vol II is two-column and the IA djvu OCR cascade-shatters the Respondeo, Solutio, scholion, and *every* page-footer** (diagonal one-token-per-line fragmentation + two-column bleed). For Vol II the OCR-vs-PDF priority is **inverted** in the damaged regions. Proven across d.1 sessions 5–12 (all 17 chunks): every quaestio was a full PDF re-set. Apply these overrides:
>
> 1. **The PDF is authoritative wherever the OCR is cascade-fragmented** — i.e. essentially every Respondeo + Solutio + footer. The OCR remains the base only for clean running prose (videtur/contra args) and for exact footnote-marker spacing. (This inverts the "canonical source of truth" rule and anti-pattern #1 below — for Vol II damaged regions the column-band PDF read *is* authoritative.)
> 2. **Standard per-quaestio procedure:** `python3.11 tools/extract-pages.py --volume vol2 --pages <printed> --dpi 450`, then `python3.11 tools/colcrop.py vol2 <printed-page> [split_x=1660] [n_bands=3] [scale=1.8]` → reads to `/tmp/colcrop/vol2-pNNN-{L,R}-{0..n}.png`. Read each page **Left column top→bottom, then Right column**; body bands then footer bands. Reflow column-by-column, not raw-line order. **Never `Read` a full-page extract (`raw/vision/vol2/p-NNN.png`) directly — at 450+ dpi it is ~4.6 MB on disk → >5 MB base64, which the Anthropic API rejects with `messages.N.content.M: 400`. Always read the `colcrop` bands (capped under the limit by `save_under_cap`); `extract-pages.py` prints an `⚠ Oversized` warning for any page that is too big to send.**
> 3. **Offset `pdf = printed + 22`.** Running-head page numbers are routinely OCR digit-mangled (`80`=50, `34`=54; `DISTmCTIO 11.`=DISTINCTIO II). Trust the +22 offset and running-head *text*, never the OCR'd digits.
> 4. **Cross-chunk footer split (recurring — every chunk boundary that falls inside a printed page):** a printed page's footer notes split by *body anchor*, not by which chunk physically holds the footer block. Before promoting a chunk, verify the prior chunk captured its share of any shared page footer; document the split in `## Notes`. Reading a shared footer in printed order once lets you populate the new chunk *and* retire a prior chunk's parked `[?]` in the same pass (session 10 did this for a2-q2's [^12]).
> 5. **Chunking convention (locked d.1 sessions 8/10/11):** a short ARTICULUS opener (`Consequenter … quaeruntur duo …`) is folded into that article's **q1** — no standalone `dN-pM-aK-divisio` chunk. The pars-level divisio chunk holds the pars DIVISIO TEXTUS + TRACTATIO QUAESTIONUM (+ the first article's sub-divisio). A quaestio with **no scholion is normal** if the article's q1 scholion says `pro quaest. seq.` — check the sibling before treating a missing scholion as an error.
> 6. **Mechanical checks:** the three guard-rail audits now support Vol II via `--volume 2` (added 2026-05-15) — run them before commit alongside `node site/scripts/build-content.mjs` (chunk count + parse + marker pairing). For Vol II the audits are coarser than for Vol I (see the Vol II audit-calibration notes under "Required guard-rail audits"): paraphrase reliably separates done-vs-skeleton, apparatus-count flag logic holds, but the header audit only catches gross dropouts. Manual confidence + the column-band PDF discipline still carry the fine-grained quality bar.
> 7. **`[?]` flags:** tracked in the chunk's own `## Notes` + the in-repo `next-session-resume.md`, cleared in the d.10-style **decade polish-blocker** (600 dpi pass over d.1–d.10). There is no per-chunk `manual-review/tier2-ambiguities*.md` discipline for Vol II.
>
> Steps 1, 3, 4, 7–10 of the recipe below still apply as written. Steps 2/5/6 apply but with the PDF-priority inversion above.

### The canonical Latin source of truth is the IA djvu.txt OCR — NOT eyes-on-PDF reads

`raw/bonaventure_vol1_raw.txt` is a verbatim copy of `doctorisseraphic11bona_djvu.txt` from Internet Archive (likewise pt2). This is ABBYY-quality OCR and is dramatically more accurate than reading small-set Quaracchi printed text at any reasonable PDF dpi. Reading the printed page directly will produce errors (e.g. `bonus` misread as `utens`, `homo` as `bonum`, `proceditur` reversed to `procedam`) that the OCR gets right.

### Per-chunk recipe (lock to this exactly)

For any chunk that needs to be promoted to Tier 2 — whether re-verifying a "first-pass" chunk like d.1's, or building from a skeleton like d.13+:

1. **Find the OCR line range** for the chunk in `raw/bonaventure_vol1_raw.txt` (or `_pt2_raw.txt`). Use `grep -n` for the chunk's distinctive headings (e.g. `ARTICULUS I.`, `QUAESTIO I.`, the title in `title_la` frontmatter). Verify against the chunk's `printed_pages` frontmatter — line ~13380 corresponds roughly to printed page 30 in pt1.

2. **Transcribe Latin verbatim from OCR**, NOT from PDF. Preserve Quaracchi's italics and punctuation. Where OCR has obvious garbles (e.g. `QLI.ESTIO` for `QUAESTIO`, `8` for `S`, `1` for `I` inside Roman numerals), silently correct **only** when context makes the intent unambiguous; otherwise mark `[?]`.

3. **Place footnote anchors at OCR positions** — the OCR preserves footnote-marker spacing as `boniis ²`, `decimo  de  Trinitate ³`, etc. Move `[^N]` markers in the chunk Latin to those exact positions, not end-of-clause. The English `[^N]` then mirrors the Latin position.

4. **Translate English literally**. Match the corrected Latin paragraph for paragraph. Use the scholastic-formulae and key-terminology tables further down in this file for consistency.

5. **Apparatus from OCR text directly** — the OCR includes the full Quaracchi apparatus block. **Quaracchi restarts footnote numbering on each printed page**, so a multi-page chunk has multiple per-page footer sequences. Render every numbered Quaracchi footer entry in the raw range, page by page; ~10 entries per printed page is normal. Do NOT reuse the apparatus block from the existing chunk if you find any divergence — Tier-1 chunks frequently dropped or paraphrased apparatus entries.

   **Lesson 9 (2026-05-09 wave 5):** when rebuilding from a target count derived from `audit-apparatus-count.py`, the heuristic *undercounts* — it misses garbled OCR openers (`'*` for 14, `1»` for 10, `1'` for 17, `-"` for 20). Walk the raw range yourself; do not stop at the heuristic count. The regex was hardened 2026-05-09 but is still not perfectly faithful (~10% noise either direction). Ground-truth is the printed page footer, not the audit script. See `manual-review/d1-d4-tier2-promotion-log.md` Lesson 9.

6. **PDF (`raw/doctorisseraphic1{1,2}bona.pdf`) is consulted only for** *(Vol I only — for Vol II the PDF is the routine source for every Respondeo + footer; see the Vol II Override above)*:
   - OCR garbles flagged with `?` glyphs or impossible Latin (extract via `tools/extract-pages.py --volume vol1 --pages N --dpi 400`)
   - Footnote-anchor positions when OCR-marker spacing is ambiguous
   - Scholion opening words (OCR fragments these heavily because the SCHOLION header breaks up text mid-sentence)

7. **Log ambiguities** in `manual-review/tier2-ambiguities.md`. Use `[?]` flags inline in the chunk file; never silently guess. Format: `**chunk-id, location**: garble or question. Currently rendered X. → Resolve with Y.`

8. **Backup before rebuild**: `cp bon-sent-I-dN-*.md _backup-d{N}-pre-rebuild-{YYYYMMDD}/` so the prior version is recoverable for diff.

9. **Update `transcription_status` frontmatter** to `Phase C Tier 2 complete — Latin re-set verbatim from IA djvu OCR (raw lines NNNN–NNNN), fresh literal English translation, full apparatus from raw OCR (N entries), scholion from OCR with [?] flags on ambiguous spots ({YYYY-MM-DD})`.

10. **Smoke-test the build**: `cd site && node scripts/build-content.mjs` and confirm chunk count + parses cleanly.

### Pace and scope

At this depth: realistic 1–2 chunks per first session, 2–4 chunks once patterns are familiar.

Vol I has ~436 chunks total. Of these (per audit on 2026-05-01): ~56 Tier-2 complete, ~7 partial, ~368 skeleton. Many of the existing "translated" chunks (especially d.1, d.2) are paraphrased rather than literally transcribed and need full rebuild from OCR.

## Efficient single-chunk subagent dispatch (Vol II cadence, 2026-05-25)

The 2026-05-25 session shipped **59 chunks in one day** (d.14 through d.19 inclusive, manual-rescue list cleared) using strict one-chunk-per-subagent dispatch. This is ~6× the prior best cadence. **Use this pattern by default for Vol II promotion sessions.**

**Main thread = coordinator only.** Never reads PDFs, never translates, never greps raw OCR. It only: reads `next-session-resume.md`, briefs the next subagent, displays the subagent's report, repeats.

**Per-dispatch prompt template** (~10 steps, in order):
1. Pin the target chunk + today's date + pars-split status.
2. Quote the **cross-chunk hand-off** from the prior subagent's report (e.g. "p.NNN L-2 footers X–Y migrate to this q's body") so the next agent doesn't re-read the prior chunk.
3. Page span: grep raw for the next header + cross-check running heads + next semantic boundary.
4. **Verify the opener's "Primo/Secundo/Tertio quaeritur…" alignment. STOP and report if misaligned** — the auto-chunker has known q-swap bugs (d.15-a2 q2/q3 was caught + fixed in one user turn this way).
5. Generate any missing PDF crops (`extract-pages.py` + `colcrop.py`).
6. Backup: `mkdir -p _backup-{chunk}-pre-promote-{YYYYMMDD} && cp ...`.
7. Re-set Latin column-by-column from PDF (Vol II PDF-priority inversion). Build apparatus continuously, leading with the hand-off. Translate literally per the formula tables above.
8. Frontmatter Tier-2 + `## Notes` block (provenance, page-split map, hand-offs picked-up/forwarded, any `[?]` flags).
9. Audits (`--volume 2 --min-d N --max-d N`) + smoke build.
10. **Two commits**: (a) chunk + content.json; (b) `next-session-resume.md` advanced to next chunk. Do NOT deploy.

**Cap the report at 200 words**: page span, apparatus count + page-split map, hand-offs, `[?]` flags, audit status, both commit SHAs.

**Subagent crash recovery:** if the API socket drops, `git log --oneline -5 && git status --short`. Clean? Re-dispatch with the same prompt — the backup step makes the work idempotent.

**Decade-polish gate:** when a chunk closes at d.{N0}, the next dispatch is the three-pass polish-blocker (see "Polish-blocker cadence" above), not the next distinction's littera.

---

**Anti-patterns to avoid (NEW):**
- ❌ Don't bundle multiple chunks per dispatch — the per-chunk recipe is the safety mechanism (alignment check, backup, audit, two-commit cadence).
- ❌ Don't omit the "verify Primo/Secundo/Tertio quaeritur" alignment check — the auto-chunker mis-aligned d.15-a2 q2/q3 silently.
- ❌ Don't read the PDF in the main thread — the subagent will do it; main-thread reads burn context for no benefit.

### What NOT to do (anti-patterns from past sessions)

- ❌ Don't read the PDF and treat your reading as authoritative. The OCR is more accurate. *(Vol I only. For Vol II's cascade-shattered Respondeo/footers the column-band PDF read IS authoritative — see the Vol II Override at the top of this section.)*
- ❌ Don't trust the existing chunk's Latin or apparatus. Many were generated by AI translation rather than literal transcription. Diff against OCR.
- ❌ Don't silently leave half-verified chunks. Either complete to Tier 2, or revert to skeleton with the original status string. Never an in-between.
- ❌ Don't skip the ambiguities log. Every `[?]` you write goes in the log.

## Required guard-rail audits (before commit)

After ANY chunk promotion, scaffold rebuild, or apparatus edit affecting one or more distinctions, run all three audit scripts and address findings before committing:

```bash
# Vol I (default):
python3.11 tools/audit-paraphrase.py --min-d N --max-d N
python3.11 tools/audit-headers.py --min-d N --max-d N
python3.11 tools/audit-apparatus-count.py --min-d N --max-d N

# Vol II — add --volume 2 (single raw file, no pt1/pt2; header ranges from
# chunk frontmatter since DISTINCTIO headers are OCR-garbled):
python3.11 tools/audit-paraphrase.py --volume 2 --min-d N --max-d N
python3.11 tools/audit-headers.py --volume 2 --min-d N --max-d N
python3.11 tools/audit-apparatus-count.py --volume 2 --min-d N --max-d N
```

**Vol II audit calibration (verified 2026-05-15 against d.1's 17 Tier-2 chunks):**
- `audit-paraphrase --volume 2` cleanly partitions done from not-done: the 17 d.1 Tier-2 chunks land in **OK**; auto-chunked skeletons land in HIGH/CRITICAL (the `auto-chunked skeleton` smell + skeleton-vs-raw low Jaccard). A large HIGH bucket = "many skeletons remain", not a regression. Writes `manual-review/vol2-paraphrase-audit.md`.
- `audit-apparatus-count --volume 2` flag logic is unchanged (SKELETON-SUSPECT / INCOMPLETE-SUSPECT); real Tier-2 chunks with apparatus don't flag. The raw-vs-chunk *diff* column is noisier than Vol I (two-column cascade footers) — triage signal only, expect ±10–18.
- `audit-headers --volume 2` uses author-verified frontmatter line ranges, but the raw-side marker regexes undercount Vol II's garbled headers and global numeral-dedup collapses per-pars repeats, so Vol II diffs run **positive** (chunk ≥ raw). The LOSS flags still fire on a gross body dropout (a whole chunk's worth of headers missing); finer dropout detection on Vol II still relies on the per-session column-band PDF discipline, not this audit.

These three scripts are guard rails against the failure modes caught in the 2026-05-08 cleanup campaign:

1. **`audit-paraphrase.py`** — word-prefix Jaccard + length ratio + status-string smell detection. Catches paraphrase suspects via low overlap with raw OCR. Smell-flag column is the reliable signal; non-smell low-Jaccard on pt2 chunks is mostly OCR-garble noise.
2. **`audit-headers.py`** — counts unique semantic headers (DUB., QUAESTIO, ARTICULUS roman numerals) in raw OCR per distinction vs chunk body headers. Catches silent body dropouts (the d.27 entire-DUB-V-missing class of failure that `[?]`-flag walks miss because no flag is ever placed). Flag = chunk has fewer headers than raw.
3. **`audit-apparatus-count.py`** — counts raw OCR footer-note patterns vs chunk `[^N]:` defs. Catches vestigial skeleton chunks (auto-chunked with no apparatus despite raw OCR having footer notes — d.3 / d.8 / d.9-dubia-v2 vestigial cleanup pattern) and incomplete promotions (NOT-Tier-2 chunks with high diff). **Heuristic regex hardened 2026-05-09** to catch garbled OCR openers (prior regex undercounted by ~50%; see Lesson 9 in `manual-review/d1-d4-tier2-promotion-log.md`). The hardened audit then surfaced ~23 already-"Tier-2 complete" chunks with diff +20 to +48 — those are tracked as Wave 9b and have status strings downgraded to `Phase C Tier 2 apparatus-incomplete —` pending rebuild.

**The audits are noisy** — they're triage signals, not absolute truth. Investigate flagged chunks against the raw OCR; only act after eyes-on confirmation. But never commit a chunk-promotion or scaffold-rebuild that leaves a flag without dispositioning it (resolve, document, or accept-with-reason in the per-distinction sweep audit log).

The 2026-05-08 cleanup campaign's per-distinction audit logs at `manual-review/d{N}-scaffolds-sweep-audit-log.md` are the format reference.

## Re-chunking before translating

**The auto-generated chunk files have boundary bugs.** Raw text was split by line count, not by semantic boundary, so every chunk leaks content mid-fundamentum. **Always verify and re-chunk from raw text before translating a new distinction.**

1. Grep raw text for semantic markers:
   ```bash
   awk 'NR>=START && NR<=END' raw/bonaventure_vol1_raw.txt | grep -nE "QUAESTIO|QU.ESTIO|QU\.ESTIO|QU\^STIO|QUAEST\. [IVX]+\.|ARTIGULUS|ARTICULUS|DUBIA CIRCA|COMMENTARIUS"
   ```
2. **OCR garbles headings**. Use broad regex. Known variants: `QU^STIO`, `QU.ESTIO`, `QU.flSTIO`, `ARTIGULUS`, `QUAEST. JI` (for Q II), `QU.ESTIO II`. **Test your pattern** against the full raw range before trusting boundaries.
3. **Running heads ≠ semantic headers**. `DIST. VIII. P. I. ART. I. QUAEST. I.` in the middle of a file is a page-top running head, not a chapter start. Look for the bare `QUAESTIO I`, `ARTICULUS II`, or `DUB. I` lines on their own.
4. **`TRACTATIO QUAESTIONUM`** (the listing of questions) belongs in the **divisio** chunk, not a1-q1.
5. **Multi-pars distinctions** (p1, p2): each pars has its own `COMMENTARIUS`, `DIVISIO TEXTUS`, and `TRACTATIO QUAESTIONUM`. Make separate `d{N}-p1-divisio.md` and `d{N}-p2-divisio.md` chunks.

   **5a. SECTIO — Vol IV d.49 Pars II ONLY (frozen convention, 2026-07-18).** `SECTIO` appears exactly once in the whole corpus: Vol IV d.49 P.II (raw `bonaventure_vol4_raw.txt`, Sectio I at ~L107664, Sectio II at ~L108777). It is **not Bonaventure's division** — the Quaracchi editors added it, and say so in their own footnote on the Sectio I page: *"Auctor hic duo, quae principaliter quaeruntur, iterum distribuit, et primum membrum in tria… **Ad confusionem in citando vitandam primae divisioni nomen sectionis superscripsimus.**"* They then cite by it themselves elsewhere in Vol IV (`a. 2. sect. 2. n. 49`; `de quo vide infra sect. 2`).

   **The convention: sectio is a real slug level, inserted between pars and articulus** — `bon-sent-IV-d49-p2-s{1,2}-a{N}-q{N}.md`, with a `sectio: N` frontmatter field alongside `pars:`.

   - **Why not flatten** (renumber P.II's articles 1–7): d.49 P.II contains **two `Articulus I`s**, so `IV-d49-p2-a1-q1` names two different chunks — the id collides. Renumbering would also break the Quaracchi citation match, which is the corpus's whole value proposition.
   - **Why not promote sectio to a pars** (`p2`/`p3`): the littera itself prints only Pars I and Pars II, and pars is authorial while sectio is editorial. Collapsing them erases exactly the distinction the editors drew.
   - **One divisio per pars still holds — but the two sectio prologues land differently** (corrected 2026-07-18 when the chunks were actually built; the first draft of this rule was wrong). P.II has a single `DIVISIO TEXTUS` + `TRACTATIO QUAESTIONUM` at L107630–107663. **Sectio I's header + prologue (L107664–107690) are contiguous with it and go in `IV-d49-p2-divisio`.** **Sectio II's header + prologue (L108777–108790) sit ~1,100 lines downstream**, between `s1-a3-q2` and `s2-a1-q1`, so they cannot go in the divisio without a non-contiguous range — **they fold into `IV-d49-p2-s2-a1-q1`**, per the established "short opener folds into that unit's q1" rule (Vol II Override step 5). Either way: **no `-sN-divisio` chunks.**
   - **Do not generalize.** `-sN-` exists nowhere else. If you meet another editorial sub-division, come back and decide it deliberately — don't pattern-match off d.49.

   **d.49 shape** (raw ~L106123–109979): **P.I** = littera + divisio + Quaestio I–VI (no articles). **P.II** = divisio, then **Sectio I** *De gloria corporis in generali* (Art. I–III, 2 q. each) and **Sectio II** *in speciali* / the four dotes (Art. I–IV).

   **Tooling:** `tools/seam-screen.py` and `tools/audit-style-formatting.py` parse chunk ids with regexes that assumed `-p\d-a\d` adjacency; both were extended with an optional `-s\d` group on 2026-07-18. Any **new** id-parsing tool must tolerate the sectio segment or it will silently skip d.49.
6. **Littera Magistri** (Lombard's text) for any multi-chapter distinction should be its own big Tier-2 chunk, separate from the Bonaventure commentary. See `vol1/bon-sent-I-d8-littera.md` as the template.
7. Write a re-chunking script per distinction (see `/tmp/rechunk_d8.py` pattern). Preserve frontmatter, replace only the `## Latin` body.

## VOL V (Tome V — Opuscula theologica) — pilot conventions, frozen 2026-07-28

Tome V is the first non-Sentences volume: **ten independent works, no distinctions.** The
Fable pilot session (2026-07-28) settled the data model, the Breviloquium conventions, and
the first Tier-2 chunk (`vol5/bon-brev-p1-c1.md` — **the format reference for all Vol V
work**). Each remaining genre gets ONE mini-pilot before its grind (register + chunking
freeze); the Breviloquium grind itself is Opus one-chunk-per-subagent per the established
cadence. **Tier 2 everywhere — Wilson rejected the tracker's old Tier-3-draft idea for
Vols V–X (2026-07-28).**

### Work map (page ranges verified against the volume's own index; ~580 body pp.)

| # | Work | Printed pp. | Slug (frozen) | Book id | Status |
|---|---|---|---|---|---|
| 1 | Prolegomena | I–XL+ | — | — | NOT chunked (editorial apparatus, like INDEX QUAESTIONUM) |
| 2 | QD de scientia Christi | **3–43** | `scientia-christi` | 8 | **COMPLETE 2026-09-05 — all 7 quaestiones Tier 2; shakedown + work-close gates CLOSED, pushed and DEPLOYED (verified live).** Mini-pilot frozen 2026-08-31 (7 quaestiones, no articuli, no scholia; p. 1 half-title covers all THREE QD, p. 2 blank 0.0013 %, p. 44 blank 0.0008 %, **no `EXPLICIUNT` colophon**). |
| 3 | QD de mysterio Trinitatis | **45–115** | `mysterio-trinitatis` | 9 | **ACTIVE — mini-pilot FROZEN 2026-09-05** (§ MYSTERIO TRINITATIS below). **8 quaestiones / 14 articuli / Q. VIII undivided → FIFTEEN chunks, one per articulus**; no half-title (p. 44 blank 0.0007 %), no scholia, no Summarium, **no colophon** (ends p. 115, p. 116 blank). **ALL 15 built (pp. 45–115); shakedown gate CLOSED at p. 68, zero defects. Next = the WORK-CLOSE gate at p. 115.** |
| 4 | QD de perfectione evangelica | **117–198** | `perfectione-evangelica` | 10 | **COMPLETE 2026-09-17 — all TEN chunks Tier 2, pp. 117–198, zero `[?]` in every one; **WORK-CLOSE GATE RUN AND CLOSED 2026-09-17, zero text defects** (`manual-review/vol5-perfectione-evangelica-workclose-gate.md`); the front is PUSH then DEPLOY, each Wilson's separate OK. Mini-pilot run 2026-09-15** (§ PERFECTIONE EVANGELICA below; evidence `manual-review/perfectione-evangelica-pilot-scouting.md`). No half-title (confirmed); body 117–198, ends on p. 198 with NO colophon, p. 199 = Breviloquium half-title. **10 chunks, one per articulus** (Q. I undivided). |
| 5 | **Breviloquium** | 199–291 | `breviloquium` | 5 | **COMPLETE — gated + deployed 2026-08-01** |
| 6 | **Itinerarium mentis in Deum** | 293–316 | `itinerarium` | 6 | **COMPLETE 2026-08-14 — all 10 chunks Tier 2; work-close gate + deploy due** |
| 7 | **De reductione artium** | 319–325 | `de-reductione` | 7 | **COMPLETE 2026-08-14** |
| 8 | **Collationes in Hexaemeron** | 327–454 | `hexaemeron` | 11 | **COMPLETE 2026-08-23 — 23 collationes + Scholion; gated + deployed 2026-08-24.** (It is in Vol V, not Vol VII as the old tracker claimed.) |
| 9 | **Coll. de septem donis** | 455–**503** | `septem-donis` | 12 | **COMPLETE 2026-08-29 — all 9 collationes Tier 2; work-close gate CLOSED CLEAN and DEPLOYED 2026-08-29.** End fixed positively from `EXPLICIUNT` on p. 503. |
| 10 | **Coll. de decem praeceptis** | **505–532** | `decem-praeceptis` | 13 | **COMPLETE 2026-08-31 — all 7 collationes Tier 2; work-close gate CLOSED CLEAN, pushed and DEPLOYED to production 2026-08-31 (verified live: `/browse/13/d/7/q/bon-praec-c7` serves the `EXPLICIUNT`).** Half-title 505, blank 506, body 507–532, all plate-verified. |
| 11 | Sermones selecti | **533–579** | `sermones-selecti` | 14 | **✅ COMPLETE 2026-09-19 — all FIVE chunks Tier 2; WORK-CLOSE GATE RUN AND CLOSED, zero text defects (`manual-review/vol5-sermones-selecti-workclose-gate.md`). THIS CLOSES VOL V. Front = PUSH then DEPLOY, each Wilson's separate OK.** Mini-pilot run 2026-09-18 (§ SERMONES SELECTI below; evidence `manual-review/sermones-selecti-pilot-scouting.md`). 533 half-title, 534 blank, **body 535–579 (45 pp), ends on `EXPLICIUNT SERMONES SELECTI.`**, 580 blank, 581 index. ⛔ **FOUR sermons + ONE annexed *Tractatus de plantatione Paradisi* = FIVE chunks** — not "dozens." ✅ **All five pilot decisions RULED (Wilson, 2026-09-18); the front is `bon-serm-s1` (pp. 535–538).** |

Order as actually run: Breviloquium → Itinerarium → De reductione → **Hexaemeron** (taken
ahead of the QD, Wilson's call) → **septem donis** (complete) → **decem praeceptis** (COMPLETE, deployed) → the
three QD → Sermones. The two remaining Collationes sets follow the Hexaemeron because the
reportatio register is freshly proven; the QD register carries over from the Sentences
almost unchanged and keeps.

### Data model (implemented in `site/scripts/build-content.mjs` — `WORKS` registry)

- A Vol V chunk declares **`work: <slug>`** in frontmatter, **no `book:` field** — the
  registry maps slug → book id, title, Illumination initial, division label, division
  titles. Adding a work = adding its registry entry (ids pre-assigned above).
- **`division: N`** (int) is the distinctio-equivalent grouping key. `division: 0` is a
  prologue and is NOT skipped (the vols 1–4 "skip distinctio 0" rule doesn't apply to
  work chunks). Ordering keys inside a division: `section:` (prologue §§), `capitulum:`.
- New `type:` values: `prologus`, `capitulum` (later: `collatio`, `sermo`).
- Site: `Book.divisionLabel/initial/tome` are optional fields; pages fall back to the
  Sentences rendering when absent. URLs stay `/browse/{bookId}/d/{division}/q/{chunkId}`.

### Breviloquium chunking (frozen)

- **One chunk per capitulum** (~0.5–1.5 printed pp. — the capitulum IS Quaracchi's
  citation unit: "Breviloq. p. V. c. 6"). ~72 capitula across 7 partes; verify each
  pars's cap count against the index (raw L93746–93940) at chunk time, per-pars.
- **Prologue = 7 chunks**: `bon-brev-prol` (intro, type `prologus`, division 0,
  capitulum 0) + `bon-brev-prol-s{1..6}` (`section: 1..6`). Prologue spans printed
  201–208; the capitula table (209–210 top) is NOT chunked (editorial, like an index).
- File/id naming: `bon-brev-p{1..7}-c{N}` in `vol5/`.
- Body pp. 201–291; part openings (`PARS PRIMA` + subtitle) fold into that pars's c1,
  per the established short-opener rule.

### ITINERARIUM — mini-pilot conventions (frozen 2026-08-11; format reference = `vol5/bon-itin-prol.md`)

Flat work, no partes: prologue + 7 capitula + Quaracchi's work-level Scholion,
printed pp. 293–316 (p. 293 half-title VERIFIED, p. 294 MEASURED BLANK, body opens
p. 295). English title: **"The Journey of the Mind into God."**

- **TEN chunks:** `bon-itin-prol` (division 0, pp. 295–296, ✅ done — the pilot) ·
  `bon-itin-capitula` (division 0, `section: 1`, `type: capitula`, p. 296) ·
  `bon-itin-c{1..7}` (divisions 1–7, `type: capitulum`, `capitulum: N`) ·
  `bon-itin-scholion` (division 8, `type: scholion`, pp. 313–316). The build's
  title builder is type-first (`capitula` → "Capitula", `scholion` → "Scholion")
  and renders flat-work divisions as `Cap. N`.
- **★ THE CAPITULA TABLE IS TRANSMITTED TEXT — the Breviloquium precedent does NOT
  port.** Its `EXPLICIUNT CAPITULA` line carries anchor ⁵ whose note records which
  codices transmit the table in place vs. in-text, and § 5 claims the titles as
  authorial (*praemittendo titulos*). It is chunked; the Breviloquium's editorial
  capitula table (pp. 209–210) was not. Do not re-decide this per work by analogy —
  **look for apparatus ON the table**; that is the test.
- **Quaracchi's paragraph numbers (`1.`, `2.` …) are the citation unit**
  ("Itin. c. N n. M") and are preserved verbatim at paragraph heads in BOTH
  languages. Chapters have no interior headings; the numbers are the only
  fine-grained address the work has.
- **Index page claims (all unverified until closed on the band):** c1 296–299 ·
  c2 299–303 · c3 303–306 · c4 306–308 · c5 308–310 · c6 310–312 · c7 312–313 ·
  Scholion 313–316. Every end fixed positively from the NEXT `Cap. N.` heading
  (c7 from the Scholion heading; Scholion from the work's end — *De reductione*'s
  half-title stands at p. 317/319, span to be verified). The Breviloquium index
  was right seven times out of seven at Pars VII and that run carries NO licence.
- **⚠ Cap. VII's title differs between the volume index and the capitula table**
  (index: *affectu totaliter in Deum per excessum transeunte*; table: *affectu in
  Deum per excessum totaliter transeunte*). Settle at c7 time against the in-place
  `Cap. VII.` heading; until then the registry carries the table's form.
- **Two display headings fold into their chunks:** `INCIPIT PROLOGUS…` → prol;
  **`INCIPIT SPECULATIO PAUPERIS IN DESERTO.`** → c1 — the second is the work's
  TRANSMITTED alternate title (n. 5 names its codices), render it, don't drop it
  as furniture.
- **Register (exercised in the pilot, locked):** *speculatio* → "speculation" ·
  *speculum* → "mirror" (one image in this work; the pun documented once, in the
  pilot's Notes) · *contemplatio* → "contemplation" · *excessus* → "transport"
  (NEVER "excess"; "ecstasy" is blocked by § 3's *ecstaticos excessus*; ⚠ scope, Vol VII
  ruling 67: this is the MENTAL / contemplative *excessus* — the word's measure-exceeded sense takes
  "excess", as in Vol VI and *Lucam* `c9-v28-31` ¶ 54) ·
  *raptus* → "rapt/rapture" · *suspensio* → "uplifting" · *vestigium* → "vestige" ·
  *gradus* → "steps" · *illuminationes scalares* → "ladder-like illuminations" ·
  *mens* → "mind". Scripture on the Douay-Rheims base adjusted to Quaracchi's
  actual Latin, as throughout the corpus.
- **Census/ledger:** non-Breviloquium rows are written as FULL slugs
  (`bon-itin-prol	-`); `check-vol5-census.py` normalizes. **This work has THREE
  suffix-less slugs** (prol, capitula, scholion) — the census blind-spot class,
  now ×3.
- **Gutters measured:** 295 = 1162 · 296 = 1387 · 299 = 1172 · 300 = 1364 ·
  301 = 1228 · 302 = **1346** (colcrop's 1344 on a 55 px run REJECTED under the
  sub-60 floor) · 303 = 1196.
- **★★ WHY THE WINDOW CONSENSUS COLLAPSES IN THIS WORK — THE CENTRE RULE SPLITS THE
  GUTTER INTO TWO SUB-BANDS (found 2026-08-11 across pp. 300–303).** The frozen Vol V
  rule already says the in-gutter obstruction IS Quaracchi's printed column rule and
  that a narrow run means the rule inked heavily. **This is the next fact after that:
  on these leaves the rule leaves a zero-ink band on EITHER side of itself, each
  ~26 px, inside a true band of ~60 px.** Every row window therefore lands on one
  sub-band or the other and reports it as the whole gutter — which is why only 1–5 of
  15 windows come back "sound" and why the sound ones still disagree. **The reading
  that is right is the FULL band's midpoint, taken from the direct per-column ink
  profile over the whole body+footer height** (step 3), never the window vote. Attested
  p. 300 (band 1334–1393, rule 1365) · p. 301 (1198–1259, rule 1229 at 1078 rows) ·
  p. 302 (1317–1376, rule 1349 OFF-centre — which is what dragged the default low) ·
  p. 303 (1166–1225, rule 1198 at 1518 rows). **Corollary: a default that "looks
  healthy" at 60+ px can still be the rule's position rather than the band's centre**
  (pp. 300 and 303 both). Go to the profile on every Itinerarium leaf; it costs nothing.
  Separately, on a leaf with STACKED REGIONS (p. 296 has five) the narrow-window
  300–450 px "runs" are the min-collection artifact — scattered equal minima reported
  as one span, not a wide band.
- **★ BLOCK STRUCTURE AND ANCHOR STRUCTURE COME APART AS THE NORM HERE, NOT THE
  EXCEPTION.** The left footer block overran the column division on **three consecutive
  leaves** — p. 300 by TWO notes (nn. 4–5 print left, anchor right), p. 301 by one
  (n. 5), p. 302 by one (n. 4) — on top of c1's p. 297 n. 6. Read anchors, only anchors,
  and state the block split and the anchor split separately in every `## Notes`.
- **Cadence:** 24 pp → ONE gate, at the work close (per the frozen table); deploy
  boundary = work close. Reverts to the standing per-structural-unit rule, the
  Breviloquium's work-close hold does not carry over.
- **★★★ A GUTTER IS A PROPERTY OF A REGION, NOT OF A PAGE — AND `colcrop.py` SILENTLY
  RETURNS THE WRONG ONE (earned at `bon-itin-c7`, p. 313, 2026-08-14). THIS BELONGS TO
  VOL V MECHANICS AND GENERALIZES TO VOLS VI–X; it is recorded here because the
  Itinerarium is where it was paid for.** p. 313 stacks **three regions set to different
  measures** — Cap. VII's body (two columns), then a full-width `SCHOLION` display
  heading with the scholion's body in a **smaller type**, then the footer register.
  **The two body regions do not share a gutter:**
  - Cap. VII body: zero band **1137–1195** (59 px), centre rule 1165–1170 → **1166**
  - Scholion body: zero band **1129–1194** (66 px), centre rule 1160–1162 → **1161**
  - footer register: band reads **149 px** and is unusable — the left footer block is
    narrower than the column, so the "band" runs on into white space

  **The default 45–92 % row window straddles both bodies and reports 1161 on a 49 px
  run — the scholion's value, not the chapter's.** The run width is the tell, but a
  5 px error survives a glance at the crop and would silently pad one column and
  truncate the other. **The frozen three-step method assumes ONE MEASURE PER PAGE.
  That assumption fails on any leaf where a work or unit ends and the next begins in a
  different type. Profile the region you are transcribing, not the page.** Expect it at
  **every work close in Vols VI–X**, and constantly in the **Sermones**, where short
  pieces end mid-leaf as a matter of course. This is the third distinct member of the
  bad-window family, after the display-heading case (p. 201) and the in-column
  `Cap. N.` heading case (p. 263) — but unlike those two it does **not** blow the run
  width out, which is exactly why it is the dangerous one.
- **★★ DIVIDE THE FOOTER BY ANCHOR EVEN ACROSS WORK-UNITS — a page's WHOLE register can
  belong to a unit that occupies only the top of the page (same leaf, same session).**
  Cap. VII fills barely the upper two-fifths of p. 313 and the work-level Scholion fills
  the middle, yet **all six of p. 313's footer notes are Cap. VII's**: each answers to a
  Cap. VII anchor, and the Scholion's own text carries **no footnote anchors at all**,
  citing its authorities inline instead. A reader dividing the register by *where the
  text sits on the page* would hand three notes to the wrong chunk. The standing rule
  ("read anchors, only anchors") already covers it — **but note that here the anchors are
  not merely in a different column, they are in a different work-unit.**
- **★ TRANSCRIBE A COLOPHON EXACTLY, EVEN AGAINST THE WORK'S OWN TITLE.** The Itinerarium
  ends **`EXPLICIT ITINERARIUM IN DEUM`** — *without* **mentis** — set three inches below
  a running head reading `ITINERARII MENTIS IN DEUM SCHOLION.`, in a work whose half-title
  and prologue both give *Itinerarium mentis in Deum*. Quaracchi prints no note on it.
  **Not normalised, not flagged.** The same discipline as the *est est* / *dicitur
  dicitur* dittographies at c5.
- **★ REGISTER FOR cc. II–VII — FROZEN AT c2 (2026-08-13). Reuse it; do not re-decide it.**
  - **The three operations, one-to-one, never blended:** *apprehensio* → "apprehension" ·
    *oblectatio* → **"delectation"** · *diiudicatio* → **"adjudication"** (*diiudicare* →
    "to adjudge"; *indiiudicabilis* → "unadjudicable"). **"Adjudication" and not
    "judgement" because *iudicare* / *iudicium* / *numeri iudiciales* must stay separately
    available** — c2 § 9 sets *diiudicamus* and *iudicamus* in one sentence, and § 10 makes
    *iudiciales* the proper name of a class of numbers.
  - **The threefold delight:** *speciositas* → **"comeliness"** (*speciosus* → "comely") ·
    *suavitas* → "sweetness" · *salubritas* → "wholesomeness". **"Comeliness" and not
    "beauty" because *pulcritudo* defines *speciositas* in the same sentence** (*pulcritudo
    nihil aliud est quam aequalitas numerosa*); collapsing them makes the definition
    circular in English where it is not in Latin.
  - **Augustine's seven kinds of number:** *sonantes* → "sounding" · *occursores* →
    "encountering" · *progressores* → "advancing" · *sensuales* → "sensual" · *memoriales*
    → "memorial" · *iudiciales* → "judicial" · *artificiales* → "artificial".
  - **The rest:** *macrocosmus* → "macrocosm" · *minor mundus* → "the lesser world" (the
    editions' gloss *microcosmus* → "microcosm", kept distinct from Bonaventure's own
    phrase) · *proportionalitas* → "proportionality" · *species* → "species" (technical,
    throughout) · *delectatio* → "delight" · *exemplatum* → "exemplate" · *sensibilia
    particularia / communia* → "particular / common sensibles".
- **★ REGISTER ADDITIONS FROM c3 (frozen 2026-08-13):** *illatio* → "inference" · *terminus* →
  "term" · *propositio* → "proposition" · *dignitates* → **"axioms"** (the apparatus itself
  glosses the word with Boethius's *communis animi conceptio*, so "axiom" is what the note
  is already saying; "dignities" is empty in English) · *habitudo* → **"relation"** ·
  *virtus electiva* → "the elective power" · *consilium / iudicium / desiderium* → "counsel /
  judgement / desire" · *deliberativa* → "the deliberative power" · *circumincedentes* →
  "mutually interpenetrating one another" (the noun *circumincessio* → "circumincession").
  **★ *iudicium* takes "judgement" — which is the whole reason c2's *diiudicatio* took
  "adjudication".** The two words meet on p. 305 and must stay apart in English.
- **★★ THE BLOCK OVERRUN REVERSES DIRECTION — DO NOT INFER THE NEXT LEAF FROM THE RUN
  (earned at c3, 2026-08-13).** The left footer block overran the column division on **five
  consecutive leaves** (pp. 300, 301, 302, 303, 304) and then **p. 305 UNDERRAN it** (n. 4
  prints RIGHT, anchors LEFT). A long same-direction run is exactly what tempts a reader to
  stop checking. Read anchors, only anchors, on every leaf, and state the two splits separately.
- **★ A SUB-60 px GUTTER RUN IS A TRIGGER TO GO AND LOOK, NOT A VERDICT.** c2 rejected
  p. 302's 55 px default (1344 → true 1346); c3's three defaults all came in at **58–59 px and
  all three were CONFIRMED** at the direct profile (304 = 1330, 305 = 1229, 306 = 1325). Both
  outcomes are normal. What is not optional is printing the profile.
- **★★ A WIDE GUTTER RUN IS A FAILURE SIGNAL TOO — AND THE BODY-ONLY WINDOW IS WHAT PRODUCES
  IT (fresh instance at c4, p. 308).** Profiled over the body rows alone, p. 308 returns a
  **161 px** "band" because Cap. V's heading and subtitle sit inside the left column at ~40 %
  depth; the **body + footer** profile gives the true 64 px band. This is the same species as
  p. 263's 375 px and p. 252's ~330 px: **far above the sound 58–64 px band is as much a
  failure as far below it.** Expect it on every leaf where a capitulum opens mid-column — in
  this work, most leaves. **Profile over body+footer, not body alone, whenever a heading falls
  inside a column.**
- **★★ A FOOTER BLOCK DOES NOT ALWAYS OPEN NUMBERED — PAGE-CROSSING RUNOVERS EXIST, AND NO
  HAND-OFF WILL WARN YOU (earned at c4, 2026-08-13).** p. 306 n. 9 breaks at the foot of the
  page and continues **unnumbered at the head of p. 307's LEFT footer** — the sixth
  page-crossing runover in all of Vol V. `bon-itin-c3`'s hand-off was correct in every
  particular and silent about it, because c3 owned only p. 306 n. 1 and never read p. 307's
  footer. **This is the concrete argument for the standing rule that a hand-off tells you
  which notes are yours and never where they land.** A reader assuming every block opens
  numbered will either mis-assign the fragment to n. 1 or lose it outright.
- **★ REGISTER ADDITIONS FROM c4 (frozen 2026-08-13):** the five spiritual senses take the
  ordinary English words (*auditus · visus · olfactus · gustus · tactus* → hearing · sight ·
  smell · taste · touch), since Bonaventure's point is that they are the bodily five recovered
  spiritually. **The nine hierarchic acts are GERUNDS, not -tion nouns** — *nuntiatio ·
  dictatio · ductio · ordinatio · roboratio · imperatio · susceptio · revelatio · unctio* →
  announcing · dictating · leading · ordering · strengthening · commanding · receiving ·
  revealing · anointing; "dictation" and "unction" carry the wrong sense for acts answering to
  the nine angelic orders. *Hierarchicus* → "hierarchic" (never "hierarchical"), *hierarcha* →
  "hierarch". ★ *excessus* → **"transport"** is load-bearing here: c4 § 3's *ecstaticus amor*
  takes "ecstatic love", which is exactly why *excessus* cannot also have it.
- **✅ THE ITINERARIUM IS COMPLETE — all TEN chunks Tier 2 (`prol` · `capitula` · `c1`–`c7` ·
  `scholion`), pp. 295–316, zero `[?]` flags in every one.** Cap. VII closed on the
  `EXPLICIT ITINERARIUM IN DEUM` colophon, there being no `Cap. VIII.` to close against
  (the Breviloquium `p7-c7` shape); the work-level Scholion then closed on p. 316, with
  p. 317 verified as *De reductione*'s half-title. ▶ **The front is now the four-pass
  work-close polish gate AND the deploy, which fire together at p. 316** — after which
  `de-reductione` (pp. 319–325) is the next work.
- **★★ A CHUNK CAN CARRY NO APPARATUS AT ALL — `bon-itin-scholion` is Vol V's first, and
  the tooling was VERIFIED against it rather than assumed (2026-08-14).** pp. 314–316 have
  **no footer register whatsoever**, and p. 313's six notes all belong to Cap. VII (see the
  divide-the-footer-by-anchor rule above). The chunk therefore carries `has_apparatus:
  false`, no anchors and no defs — and **`build-content.mjs` still counts it translated
  (2022/2022), `check-vol5-apparatus.py` still passes with its entry total UNCHANGED at
  831, and `KNOWN_TOTALS` needs no new entry.** The runover ledger takes a **negative**
  line: no runover is possible on a chunk with no footers. **Expect this shape at editorial
  scholia and short prefatory matter throughout Vols VI–X; do not read a zero entry count
  as a failed read.**
- **★ AT A WORK'S LAST PAGE BOTH COLUMNS END LEVEL AND THE WHITE SPACE BELOW THEM IS NOT A
  BOUNDARY QUESTION.** p. 316's left column ends mid-word at *…et quan-* and the right a
  few lines lower, both ~62 % down, the lower two-fifths of both columns blank. The frozen
  rule ("blank space at a column foot is NEVER a boundary") is satisfied not by reading the
  white space but by fixing the end **positively from p. 317's half-title**. ★ **Confirm the
  layout against a downscaled whole-page view before trusting column extents** — band
  overlap makes a bottom band's blank region easy to misjudge as a short column. A 5× PIL
  downscale is cheap and is well under the API's image cap, unlike the raw 450 dpi page.
- **★ DO NOT NORMALISE THE GREEK ARTICLE.** The Scholion prints *conceptu* **τοῦ** *esse*
  (genitive) twice; the English keeps **τοῦ** even though the English "of" then duplicates
  the genitive. Rendering it τό would be a silent emendation of Quaracchi — the same
  discipline as the colophon and the dittographies.
- **✅ Cap. VII's TITLE IS SETTLED (c7, 2026-08-14): the in-place heading on p. 312 carries
  the VOLUME INDEX's form** — *…affectu **totaliter** in Deum per excessum transeunte* —
  and the `WORKS` registry has been corrected to it. The capitula table's transposition
  (*…per excessum totaliter transeunte*) is recorded at `bon-itin-capitula` as transmitted
  text. **Do not restore the table's form.**
- **✅ `bon-itin-c3` and `bon-itin-c4` ARE WRITTEN** (pp. 303–306, 17 entries; pp. 306–308,
  19 entries; zero `[?]` in both).
- **✅ `bon-itin-c2` IS WRITTEN** (pp. 299–303, 26 entries, zero `[?]`). Its plate scouting
  survives at `manual-review/itin-c2-plate-scouting.md`; the chunk's own `## Notes` is now
  the fuller record.
- **★★ HOW TO WRITE AN ITINERARIUM CHUNK WITHOUT LOSING IT TO THE CONTENT FILTER (earned
  2026-08-11/13, and it is the difference between finishing and not).** Five runs across c1–c3
  died on `API Error: 400 Output blocked by content filtering policy` — three subagents, the
  main thread, and once mid-c3. The material is not the cause and suppressing narration does
  not help. **The fix is the Péguy strategy: build the chunk through MANY SMALL INCREMENTAL
  `Edit` APPENDS — one or two paragraphs per call — rather than emitting the file in one or two
  large outputs.** A kill then costs a single paragraph and is retried immediately; c3 absorbed
  one mid-Latin and lost nothing. **Apply it to every remaining chunk, and to any chunk in
  Vols VI–X that has died once.** See also the vision-plate content-filter note in global memory.


### HEXAEMERON — mini-pilot conventions (frozen 2026-08-14; evidence in `manual-review/hexaemeron-pilot-scouting.md`)

*Collationes in Hexaëmeron sive Illuminationes Ecclesiae*, work 8, book id 11, slug
`hexaemeron`. **A reportatio — the first in the corpus.** p. 326 MEASURED BLANK ·
**p. 327 half-title** (the title prints **HEXAËMERON**, with a diaeresis, and carries the
transmitted alternate title *sive Illuminationes Ecclesiae*) · p. 328 MEASURED BLANK ·
**body opens p. 329**, not 327 as the old work map implied. English title:
**"Collations on the Hexaëmeron."**

- **TWENTY-FOUR CHUNKS: `bon-hex-c{1..23}` (divisions 1–23) + `bon-hex-scholion`
  (division 24)** — the same shape as the Itinerarium, whose work-level Scholion the
  volume index likewise lists after the last chapter. Ids are `bon-hex-…`; the scholion
  slug is **suffix-less-adjacent** and belongs to the census blind-spot class.
- **★ THE CHUNK IS THE COLLATIO, and the frozen test decided it: `COLLATIO I.` CARRIES
  APPARATUS ANCHOR ¹** (the note documents the work's title in the codices). It is also
  Quaracchi's citation unit — `Hexaem. coll. N. n. M` — and the volume index lists exactly
  these twenty-three and nothing finer. ~5.5 printed pp per chunk.
- **⛔ NEVER CHUNK ON THE *VISIONES*.** The index describes the collationes as *tractationes*
  of four visions (*De prima visione tractatio prima*…), and **a grep of the whole work
  returns ZERO `VISIO` headings in the body**. They are a description of the matter, not a
  printed division — the same class as `de-reductione`'s marginal `Pars`, and the same
  answer: record them in `## Notes`, never in the structure.
- **★★ EACH COLLATIO OPENS WITH A `SUMMARIUM` AND IT IS RENDERED, NOT TRIMMED.** It is a
  full-measure editorial synopsis in small italic, keyed to the collatio's paragraph
  numbers (*…tripliciter divisa, numero 1. — Pars I. In auditoribus tria requiruntur, 2. —
  De his tribus specialiter, 3-5. — …*), and **it carries no apparatus anchor** (verified at
  magnification on p. 329). The reflex is to treat it as editorial matter and trim it like
  a marginal gloss. **That is wrong, and the corpus already shows why: Quaracchi's scholia
  are equally editorial and are rendered in full, in both languages.** The rule the corpus
  actually follows is **marginal glosses are trimmed; display matter set in the text block
  is rendered** — and the Summarium is display matter, and the reader's only map of a
  five-page reportatio. Render it as **`### Summarium`** at the head of each language block,
  paragraph references preserved verbatim, body following it.
  - ⚠ **Parser note, checked:** an `### Summarium` at h3 does NOT terminate
    `extractLanguageBlock` (only `## Latin|English|Apparatus|Notes|Scholion|---` do), so it
    is captured as part of the body and needs no sentinel change. **`### Scholion` must
    still be LAST in a language block** — that rule is unaffected.
  - ⚠ **The `SUMMARIUM` header garbles as badly as `SCHOLION` did** — a case-tolerant grep
    over the whole work returns only ~12 recognizable spellings (`SuMMARiuM`, `SuMMARKJM`,
    `SuMMARiUiM`, `SuMMARiiiM`) against 23 collationes. **Find it by CONTENT — the
    em-dash-and-paragraph-number synopsis shape — never by header grep.**
- **Marginalia are present AS WELL as the Summarium** (five in p. 329's first column alone)
  and are trimmed to the Marginalia list per the standing Vol V convention. The synopsis
  does not replace the glosses; both are transcribed, in different places.
- **Division titles go into the `WORKS` registry ONE AT A TIME as each chunk is built, each
  verified against the IN-PLACE printed subtitle**, never bulk-copied from the volume index.
  The Itinerarium's Cap. VII title question is the reason. (Collatio I's index text and
  in-place subtitle were compared and agree.)
- **Header hazards:** the running head `IN HEXAËMERON COLLATIO N.` fires far more often than
  the real header and garbles hard (`IN HEXAiiMERON`, `IN IIKX/VKMEKON`, `IN HEWKiMERON`);
  the real header is the bare `COLLATIO N.` on its own line, itself garbled (`COLLATIO L` =
  I, `IL` = II, `IIL` = III, `lY` = IV, `VL` = VI). **Fix every span from the next real
  `COLLATIO N.` header on the band, never from a running head.**
- **Raw range L57174 → ~L76290** (~19,100 lines, ~17× `de-reductione`). Collationes I–XXIII
  run pp. 329–~449 and the Scholion ~450–454; *de septem donis* opens at **p. 457**, which
  bounds the far end. Every span still gets fixed positively on the band.
- **Cadence: THREE gates**, not the two page count alone would give (~128 pp), **plus a
  shakedown gate ~15–25 pp in — i.e. after roughly Collatio IV.**
- **⚠ Plates: extract PER COLLATIO, never in bulk.** 128 leaves at 450 dpi is ~600 MB of
  scratch for images only one collatio needs at a time.

### SEPTEM DONIS — mini-pilot conventions (frozen 2026-08-27; evidence in `manual-review/septem-donis-pilot-scouting.md`)

*Collationes de septem donis Spiritus Sancti*, work 9, book id 12, slug `septem-donis`.
**The second reportatio.** p. 455 half-title (**no alternate title**, unlike the
Hexaemeron) · p. 456 MEASURED BLANK (0.084 % dark px) · **body opens p. 457**.
English title: **"Collations on the Seven Gifts of the Holy Spirit."**

- **NINE CHUNKS: `bon-don-c{1..9}` (divisions 1–9), `type: collatio`.** The volume index
  lists exactly nine and nothing finer. **NO work-level Scholion** — a real difference
  from both the Itinerarium and the Hexaemeron, whose indexes list one after the last
  chapter. The work ends `EXPLICIUNT COLLATIONES DE DONIS SPIRITUS S.` and *De decem
  praeceptis*'s half-title follows. **This work has no suffix-less slug** — the first Vol V
  work to which the census blind-spot class does not apply.
- **⛔ THE HEXAEMERON'S DECISIVE TEST COMES OUT THE OTHER WAY HERE: `COLLATIO I.` CARRIES
  NO APPARATUS ANCHOR.** Read at 10× and compared side by side with p. 329, which does:
  p. 329's is a well-formed superscript standing **after** the period, answered by a footer
  note documenting the work's title in the codices; p. 457's only mark is a comma-shaped
  speck **between** `COLLATIO` and `I.`, of no digit shape, and nothing stands after the
  period. All seven of p. 457's notes are body-anchored. **The collatio is still the chunk
  unit — but settled by the index and by Quaracchi's citation practice (`de donis coll. N.
  n. M`), not by an anchor. Do not go looking for one, and do not carry the Hexaemeron's
  sentence forward.** ⚠ The raw cannot answer this: both headings render as
  `COLLATIO<double space><numeral>` because Vol V's OCR has no footnote numerals at all.
  **The anchor question is only ever answerable on the plate.**
- **Everything else in the Hexaemeron block ports** — the `### Summarium` at the head of
  each language block (verified unanchored on p. 457; the header garbles, `SuM.MARiiiM`
  there, so **find it by content**), marginalia trimmed to `## Notes` *as well as* the
  Summarium, division titles added to the registry ONE AT A TIME against the in-place
  subtitle, and **count the body every time** (the c6/c14 short-Summarium mechanism is a
  property of the genre; Collatio I's `17. 18.` and its 18 numbered paragraphs agree).
- **Header hazards:** running head `DE DONIS SPIRITUS S. COLLATIO N.` (garbles `SPIRITLS`,
  `SI>1RITUS`, `SPIR[TUS`, `DOiMS`, `COLLATIO LX` = IX); the real header is the bare
  `COLLATIO N.` (`IL` = II, `in.` = III, `YL` = VI, `VIL` = VII, `VIIL` = VIII).
  **Fix every span from the next real header on the band.**
- **Raw band L76284 → L83157** (~6,875 lines, ~⅓ of the Hexaemeron). Real headers:
  I L76291 · II L77022 · III L77899 · IV L78670 · V L79563 · VI L80138 · VII L80980 ·
  VIII L81635 · IX L82381 · `EXPLICIUNT` L83126. **Index page claims:**
  457 · 462 · 468 · 473 · 479 · 483 · 489 · 493 · 498 — **ALL NINE are now VERIFIED on the plate;
  473, 479, 483, 489, 493 and 498 are all SHARED heading pages.** **The work ends on p. 503**, fixed
  positively at c9 from the full-measure `EXPLICIUNT COLLATIONES DE DONIS SPIRITUS S.` line
  (raw L83126) set beneath both columns. *Decem praeceptis* Coll. I is at **p. 507** per the index,
  so **its half-title's "~505" is the only estimate left** — fix it positively when that work opens.
- **★ EVERY COLLATIO OPENING THROWS THE SKEW SCREEN — BUT THE DEFAULT IS NOT ALWAYS WRONG
  (revised 2026-08-27 at `bon-don-c2`; this section previously read "defeats").** Each opens with a
  full-width heading + subtitle + Summarium stacked across the gutter, so `colcrop`'s
  default lands on the stack. p. 457: default **1203 on a 51 px run**, skew screen reports
  **166 px drift** and names the outlying slices (0.08, 0.17, 0.25) itself — that is the
  work-opening case, **not** skew. Profiling below the Summarium (rows 0.36–0.95) gives a
  stable **band 1181–1229 (49 px), centre rule 1195–1215, midpoint → 1204**, three windows
  agreeing at 1202–1205. **Adopt 1204 for p. 457; profile below the Summarium on all nine
  openings.**
  ★★ **p. 462 threw the identical signature and the default held.** 321 px drift, the screen naming
  slices 0.08/0.17/0.25 itself; below the Summarium all three windows returned **1402 on a 64 px
  band** with the ink island at 1401–1404 — which is precisely what `colcrop` had already measured
  on a healthy 62 px run. **The discriminator is the RUN WIDTH, not the opening:** p. 457's default
  sat on 51 px, under the 60 px floor, and had to be corrected; p. 462's sat above it and only had
  to be confirmed. So: profile below the Summarium at every opening, and let the profile arbitrate —
  but do not assume the default is wrong there, and do not discard a default the profile reproduces.
- **★★ THE INDEX GIVES A HEADING PAGE, AND A HEADING PAGE MAY BE SHARED (added 2026-08-27
  at `bon-don-c3`).** The index's page for `COLLATIO N.` is the page that collatio's
  **display heading** falls on — not the first page it owns outright. `COLLATIO IV.`
  stands **mid-leaf on p. 473**, below Collatio III's ¶¶ 18 and 19, so Collatio III
  runs **468–473** and not 468–472 as the index pair implies. **Never derive a span's
  last page by subtracting one from the next collatio's index page; close every span
  positively on the plate.** The shared leaf also splits its footer register: p. 473's
  eight notes number straight through, nn. 1–5 anchoring in Collatio III and nn. 6–8 in
  Collatio IV, so **c4 must pick up p. 473 nn. 6–8 and must not restart that page at 1.**
- **★★ THE DEFAULT ROW WINDOW ALSO STRADDLES THE BODY/FOOTER GAP, AND THAT IS THE THIRD
  BAD-WINDOW MECHANISM IN THIS WORK (added 2026-08-28 at `bon-don-c5`, p. 482).** On a leaf with a
  large footer register the body ends well above the foot (~72 %) and the register begins below the
  gap (~78 %), so the default 45–92 % window profiles across white space and returns a **448 px
  run** — the blown-out failure signature, not the narrow one. The window consensus is useless
  there too (it drifts 1288–1366 with the window). **The per-column ink profile settles it**: four
  of six windows returned the identical band 1369–1433 (65 px), midpoint **1401**, against
  `colcrop`'s default of 1317. **A default you would otherwise adopt can be ~85 px wrong on a leaf
  with an ordinary two-column body and no heading at all** — the tell is the run width and nothing
  else. Fire step (3) whenever the run leaves the 58–64 px band in EITHER direction.
- **★★★ A SPAN CAN BE SHARED AT BOTH ENDS, and the display-heading gutter failure is about the
  WINDOW, not the leaf (added 2026-08-28 at `bon-don-c4`; c5 confirmed it at p. 483, whose
  `COLLATIO VI.` stack clips the top of the window and did fail, needing a below-the-Summarium
  profile).** Collatio IV runs **473–479**: it opens
  mid-leaf on p. 473 below Collatio III's ¶¶ 18-19 and closes mid-leaf on p. 479 above `COLLATIO V.`
  Its footer register is therefore discontinuous at **both** ends — it begins at p. 473 n. 6 and ends
  at p. 479 n. 1 — so a chunk may both receive a runover hand-off and make one. ⭐ And the two
  mid-leaf headings behaved **differently** under `colcrop`: p. 473's sits at ~40 % of the leaf,
  inside the default 45-92 % window, and destroyed the run (16 px); p. 479's sits at ~22 %, **above**
  the window, and the default measured cleanly on a healthy 60 px run. **So profile above and below
  only when the heading falls inside 45-92 %.** A shared leaf as such is not the trigger.
- **★★★ A SHARED LEAF FORWARDS A RUNOVER ONLY WHEN THE INCOMING UNIT'S *BODY* REACHES IT
  (added 2026-08-29 at `bon-don-c8`, p. 498).** Five shared leaves in a row (473, 479, 483, 489,
  493) each split their footer register between two collationes, and the reflex that forms is
  "shared leaf ⇒ hand-off." **p. 498 breaks it: `COLLATIO IX.`'s display heading, subtitle and
  full-measure Summarium all stand on the leaf, yet ALL NINE of its notes are Collatio VIII's**,
  because Collatio IX's ¶ 1 does not begin until p. 499 and the Summarium is unanchored. So c8
  forwards nothing. **The test is not whether the next unit's HEADING is on the leaf; it is
  whether its numbered BODY is.** Read anchors, only anchors — the rule already says it, and this
  is the case that shows the heading is not one.
  ⭐ **CONFIRMED FROM THE RECEIVING SIDE at `bon-don-c9` (2026-08-29):** c9 opened p. 498 expecting
  nothing, read none of that leaf's nine notes as its own, and restarted p. 499's register at 1
  legitimately. The rule is now attested from both ends of one seam. ⭐ The same leaf shows a
  second first: **a Summarium can span two leaves** — Collatio IX's begins on p. 498 and finishes
  at the head of p. 499 above the body, and neither half is anchored.
- **★ A RUN *ABOVE* THE 58–64 px BAND IS A TRIGGER TOO, AND THE DEFAULT MAY STILL BE RIGHT WHEN
  THE RUN IS NARROW (both attested on one span, `bon-don-c8`).** p. 495's default sat on a **74 px**
  run and was ~6 px off (1154 → profile band 1129–1191, midpoint **1160**); p. 494's sat on a
  **54 px** run and the profile **reproduced** it (1352), finding a 14 px centre-rule island inside
  the band — the frozen rule-5 "heavily inked rule" case. **Escalate on either side of the band, and
  let the profile arbitrate in both directions.**

- **★ The Vol I cross-reference digit class is LIVE in the Vol V raw, and only the plate catches it.**
  `bon-don-c4` corrected two Quaracchi digits the OCR had wrong: p. 473 n. 6 is `III. Sent. d. 35`
  (raw `33`) and p. 478 n. 7 is `Psalm. 118, 125` (raw `123`). Both were caught at 2.2x and the
  second is confirmed independently by sense. **Never adopt a digit from the raw.**
- **★ `Libr. <roman>. <ch>, <v>` — the book-number-only citation is a GENRE TRAIT here.**
  The reportatio names the book aloud (*dicitur in libro Machabaeorum*) and the editor's
  note gives only `Libr. II. 3, 1.` **Ten are attested** across c2–c8 (c2 p. 467 n. 5;
  c3 p. 472 n. 4 and p. 473 n. 5; c4 p. 474 n. 5 and p. 478 n. 6; c5 p. 480 n. 2, p. 482 n. 5
  and p. 482 n. 10; c7 p. 493 n. 4; c8 p. 498 n. 2). `build-citations.py` now emits an explicitly **unresolvable barrier** for
  the shape, because without it a following `ibid.` in the same note bound to the previous
  note's verse and named the wrong BOOK silently — verified firing on all three of c5's.
  ⚠ **A COUSIN SHAPE `Epist. <roman>. <ch>, <v>` exists and the barrier does NOT cover it**
  (c4 p. 474 n. 3, c5 p. 482 n. 6, where the body names John aloud and the note gives only
  `Epist. I. 2, 14.`). It currently produces **no ledger record at all** rather than a wrong
  one, so nothing is silently mis-bound; but the note's own primary citation is invisible to
  the index. Transcribe as printed and expect it again in c6–c9.
- **★★ REGISTER SETTLED AT THE WORK-CLOSE GATE (2026-08-29, Wilson's ruling — the work's two
  carried-forward questions, decided once for the whole work and binding on *De decem praeceptis*).**
  1. ***pietas* → "piety" EVERYWHERE, body prose and inside scripture quotations alike.** The gift
     keeps one visible English root across the work, so the Douay's "godliness" is adjusted at
     **Isaias 11:2** (c2 ¶ 2) and **I Tim. 4:8** (c7 ¶ 17). This is the frozen corpus rule —
     *"Scripture on the Douay-Rheims base **adjusted to Quaracchi's actual Latin**"* — doing its job:
     Quaracchi prints *pietatis* and the collatio is titled *De dono pietatis*. Applied at the gate:
     c2's four sites were changed (⚠ the resume note had the split backwards — **three of the four
     were body prose**, only one was the Isaiah quotation); c3, c6 and c7 already conformed.
  2. ***intellectus* → "understanding", *intelligentia* → "intelligence" in BODY PROSE; inside a
     scripture quotation the Douay's "understanding" stands.** c8's distinction is the work rule,
     because its ¶ 11 divides *intelligentia* into *memoria praeteritorum, intelligentia praesentium,
     circumspectio futurorum* and that division collapses if both words share one English root.
     **Zero edits were needed:** c7's four sites are a Quaracchi *summarium*, the Douay quotations of
     **Job 28:12** and **Ecclus. 37:20**, and one body echo of the Ecclesiasticus quotation it
     glosses — the printed text's own pun, deliberately preserved. ⚠ **The two rules pull opposite
     ways on purpose:** *pietas* has ONE Latin word and needs one English root, so the Douay yields;
     *intelligentia* has a CONTRASTING Latin word beside it, so the contrast is what must survive and
     the quotation is left alone. Do not flatten either into "always follow the Douay."
- **Cadence: ONE gate, at the work close** (49 pp, per the frozen table); deploy boundary =
  work close. **The shakedown trigger does not fire separately** — this is not a new
  register but the one the Hexaemeron just exercised over 128 pages, and its single
  divergence (the heading anchor) is settled above. ~5.2 printed pp and ~35 apparatus
  entries per chunk. **Plates per collatio, never in bulk.**

### DECEM PRAECEPTIS — mini-pilot conventions (frozen 2026-08-29; evidence in `manual-review/decem-praeceptis-pilot-scouting.md`)

*Collationes de decem praeceptis*, work 10, book id 13, slug `decem-praeceptis`.
**The third reportatio.** English title: **"Collations on the Ten Commandments."**
p. 505 half-title (**plate-verified — no longer an estimate**; no alternate title, foot
carries `S. Bonav. — Tom. V.` and signature `64`) · p. 506 MEASURED BLANK (0.047 % dark
px) · **body opens p. 507** · **work ends p. 532**, fixed positively on the plate from
`EXPLICIUNT COLLATIONES DE DECEM PRAECEPTIS.` (raw L86881) set full-measure beneath both
columns. **Body extent pp. 507–532 = 26 printed pages.** Raw band **L83158 → L86893**.

- **SEVEN CHUNKS: `bon-praec-c{1..7}` (divisions 1–7), `type: collatio`.** The volume
  index (raw L94252–L94270) lists exactly seven and nothing finer; seven bare
  `COLLATIO N.` headers stand on the band. **NO work-level Scholion** (index and plate
  agree). **No suffix-less slug** — no prologue, no scholion, so the census blind-spot
  class does not apply, as in the *septem donis*.
- **⛔ `COLLATIO I.` CARRIES NO APPARATUS ANCHOR** — read at 4× on p. 507; nothing stands
  after the period, and none of the leaf's notes documents the title or the codices.
  **Two works running now answer this way, so the Hexaemeron's anchored heading is the
  EXCEPTION in Vol V, not the rule.** The collatio is the chunk unit on the index and on
  Quaracchi's citation practice, not on an anchor. Do not go looking for one.
- **The `SUMMARIUM` is present, full-measure and UNANCHORED** (verified at 3× on p. 507);
  it prints cleanly there but the raw gives `SuMMARiuM` — **find it by content, never by
  header grep.** Render as `### Summarium` at the head of each language block. **Count the
  body every time** — Collatio I's ends at `23. 24.`
- **★★★ SIX INTERIOR BOUNDARIES, SIX SHARED PAGES — and it was PREDICTED, not discovered.**
  The unit is **~3.7 printed pp**, thoroughly non-integral, so the *septem donis*' closing
  rule (*boundary shape is a function of unit size against page size*) was used forwards
  for the first time and paid out six for six. **There is no clean crossing in this work.**
  Frozen spans, each inclusive of its shared last page:
  **c1 507–510 · c2 510–515 · c3 515–519 · c4 519–522 · c5 522–525 · c6 525–529 · c7 529–532.**
  (Display headings at raw L83170 · 83700 · 84397 · 85022 · 85435 · 85883 · 86407.)
  Consequences: **every interior chunk both receives a runover hand-off and makes one**
  (only c1 makes without receiving, only c7 receives without making) — **but the p. 498
  rule still governs each one individually**: a shared page forwards a runover only when
  the incoming collatio's numbered BODY reaches it. Expect a hand-off at all six and
  **verify it at all six.** ⚠ **Never derive a span's last page by subtracting one from
  the next collatio's index page.**
  ⛔ **MEASURED AT BOUNDARY 1 (`bon-praec-c1`, 2026-08-29): p. 510 FORWARDS NOTHING.**
  All seven of p. 510's footer notes are Collatio I's (n. 1 answers ¶ 20's *octo partes
  orationis,* n. 7 answers ¶ 24's *carnis et oculorum*), because **Collatio II's heading
  and Summarium stand on p. 510 but its ¶ 1 does not begin until p. 511** — and its
  Summarium spans the two leaves, as Collatio IX's did at p. 498. So the pilot's
  "expect a hand-off at all six" is **already wrong at the first one.** ⭐ The
  transferable correction: **the prediction was of SHARED PAGES, and that held; whether
  a shared page hands off is a SEPARATE question the p. 498 rule answers, and it must
  be re-asked on the plate at each of the remaining five.** Do not let "six shared
  pages" harden into "six hand-offs" — that is a tally copied forward, the exact defect
  the *septem donis* work-close gate caught.
  ⭐⭐ **MEASURED AT BOUNDARY 2 (`bon-praec-c2`, 2026-08-30): p. 515 FORWARDS. The two
  boundaries answer OPPOSITE ways under ONE test, and that settles how the remaining four
  are to be read.** p. 515's register splits — **nn. 1–3 are Collatio II's** (n. 1 answers
  ¶ 28's *dicit Ieremias,* n. 3 answers ¶ 29's *dicit Propheta*), **nn. 4–5 are Collatio
  III's** — because Collatio III's numbered ¶ 1 *does* begin on that leaf, where Collatio
  II's did not begin on p. 510. **Same p. 498 rule, opposite outcomes, and the heading was
  present on both leaves.** ⛔ So neither answer may be copied forward: **re-ask it on the
  plate at pp. 519, 522, 525, 529**, and read anchors, only anchors. ⭐ c2 also confirmed
  the p. 498 rule from the RECEIVING side at boundary 1: it opened p. 510 expecting
  nothing, read none of that leaf's seven notes as its own, and restarted at p. 511 n. 1
  legitimately.
  ⭐⭐⭐ **MEASURED AT BOUNDARY 3 (`bon-praec-c3`, 2026-08-30): p. 519 FORWARDS.** That leaf
  carries eight footer notes; **nn. 1–7 are Collatio III's** (n. 1 answers ¶ 25's *ad
  Titum,* n. 7 ¶ 27's *in Levitico*) and **n. 8 — `Exod. 20, 8. — Seq. locus est Ps. 102,
  17. et 18. Cfr. III. Sent. d. 37. dub. 3.` — is Collatio IV's**, because Collatio IV's
  numbered ¶ 1 (*Memento, ut diem Sabbati sanctifices*) begins on the leaf and carries the
  anchor. c3 also re-derived the boundary-2 hand-off rather than adopting it, and verified
  p. 515 nn. 4 and 5 **for POSITION and COLUMN, not merely ownership** (n. 4 anchors left,
  n. 5 right, both entries printed in the right block).
  ⭐⭐⭐⭐ **MEASURED AT BOUNDARY 4 (`bon-praec-c4`, 2026-08-31): p. 522 FORWARDS.** That
  leaf carries eight footer notes; **nn. 1–7 are Collatio IV's** (n. 1 answers ¶ 14's
  *volatilia,* n. 7 ¶ 16's *dicit Psalmus*) and **n. 8 — `Exod. 20, 12: Honora... dabit
  tibi. — Seq. locus est Eccli. 3, 22. Cfr. III. Sent. d. 37. dub. 4.` — is Collatio V's**,
  because Collatio V's numbered ¶ 1 (*Honora patrem tuum et matrem tuam*) begins on the
  leaf, below the `COLLATIO V.` heading and Summarium, and carries the anchor. c4 also
  re-derived the boundary-3 hand-off rather than adopting it, verifying p. 519 n. 8 **for
  POSITION and COLUMN** (anchor at ¶ 1's *sanctifices,* head of the left column; entry
  printed last in the right footer block).
  ⭐ **AND THE LEAF-SHAPE ARGUMENT IS NOW POSITIVELY DEAD.** p. 522 is structurally the
  SAME shape as p. 510, which forwarded nothing — heading + subtitle + Summarium set
  full-measure mid-leaf, outgoing collatio above. The difference is one line of body:
  Collatio V's ¶ 1 begins below the Summarium on p. 522 where Collatio II's did not on
  p. 510. **Leaf shape does not decide it; the body anchor does.**
  ⭐⭐⭐⭐⭐ **MEASURED AT BOUNDARY 5 (`bon-praec-c5`, 2026-08-31): p. 525 FORWARDS.** That
  leaf carries only **four** footer notes; **nn. 1–3 are Collatio V's** (n. 1 answers
  ¶ 20's *episcopus Parisiensis,* n. 2 ¶ 21's *tenellis,* n. 3 ¶ 21's closing *mortuus est
  ille*) and **n. 4 — `Exod. 20, 13-15. — Seq. locus est Ps. 118, 6; tertius Iac. 2, 10…`
  — is Collatio VI's**, because Collatio VI's numbered ¶ 1 (*Non occides. Non moechaberis.
  Non furtum facies*) begins on the leaf, below the `COLLATIO VI.` heading and Summarium,
  and carries the anchor at *facies.* c5 also re-derived the boundary-4 hand-off rather
  than adopting it, verifying p. 522 n. 8 **for POSITION and COLUMN** (anchor at ¶ 1's
  *daturus est tibi,* third and last line of the **left** column of that leaf's lowest
  region; entry printed last in the **right** footer block).
  ⛔ **The tally now stands at one "no" and FOUR "yes," and it STILL may NOT be summed.**
  Four consecutive "yes" answers are not a pattern and a majority is not evidence; the
  discriminator is still the p. 498 rule and nothing else. ⭐ **Only p. 529 is left, and it
  is the work's LAST boundary — there is no later chunk to catch a wrong answer there, so
  it is the one place where copying the tally forward would be both cheapest to do and
  most expensive to keep. Re-ask it on the plate.**
  ⭐ **p. 525 is also the sharpest block-vs-anchor case the work has produced, in BOTH
  directions on one leaf:** not one of Collatio V's three anchors stands in the left
  column (all three are in the right), yet the **left** block carries n. 1 — six lines
  long, it opened the block; meanwhile Collatio VI's n. 4 anchors in the **left** column
  and prints last in the **right** block. **Read anchors, only anchors.**
  ⭐⭐⭐⭐⭐⭐ **MEASURED AT BOUNDARY 6 (`bon-praec-c6`, 2026-08-31): p. 529 FORWARDS — the
  work's LAST boundary, and all six are now closed.** Collatio VI's own ¶ 20 does not
  finish on p. 528; it crosses the gutter and runs three lines into p. 529, ending at
  *Rogemus ergo Dominum Iesum Christum etc.,* immediately before the full-measure
  `COLLATIO VII.` heading, subtitle and Summarium. **Collatio VII's ¶ 1
  (*Non loqueris contra proximum tuum falsum testimonium…*) begins on that same leaf and
  carries the anchor at *eius*²** (n. 2 answers *Nec desiderabis uxorem eius*), so
  `bon-praec-c6` closes its own register at p. 529 n. 1 and `bon-praec-c7` opens at n. 2.
  c6 also re-derived the boundary-5 hand-off rather than adopting it, confirming p. 525
  n. 4 anchors ¶ 1's *facies*⁴ exactly as `bon-praec-c5` predicted.
  ⛔⛔ **THE TALLY OVER ALL SIX SHARED LEAVES IS NOW CLOSED: FIVE "YES," ONE "NO" (p. 510
  alone forwards nothing).** Every one of the six was re-asked on the plate independently
  — none was ever copied forward, including this last one, where a copied "yes" would
  have been cheapest to write and impossible to catch afterward. **The p. 498 rule —
  a shared page forwards a runover only when the incoming unit's numbered BODY reaches
  it, never merely its heading or Summarium — is the only discriminator that held across
  all six, and it held every time.**
  ⭐ **Self-caught error, not a printer's one:** c6 first misread p. 529 n. 1 as
  `Matth. 24, 13` at low zoom; a 4× re-crop showed `Matth. 21, 13` clearly, the verse the
  note is citing and the one the body's own *speluncam latronum* echoes. Disclosed in
  `bon-praec-c6`'s Notes as the transcriber's own error, not the compositor's — the first
  time in this work the digit-correction discipline caught a mistake on that side of the
  boundary rather than the printer's.
- **⚠ NEW HAZARD CLASS, found at `bon-praec-c2`: A FOOTNOTE CAN RUN OVER ONTO THE NEXT
  PAGE'S FOOTER BLOCK, AND THAT IS NOT A HAND-OFF.** p. 512 n. 8 (Augustine, *Enarrat. in
  Ps.* 69) begins in p. 512's register and its last two lines are set at the head of
  **p. 513's** footer block, above p. 513's own n. 1. The note belongs to p. 512's sequence
  throughout; reading the runover as p. 513's would have invented a spurious tenth entry
  there and shifted every subsequent number on the leaf. **Distinguish the two: a hand-off
  moves OWNERSHIP between chunks and is decided by the body anchor; a register runover is
  one note's TEXT continuing across a page break and changes no numbering at all.**
  Ledgered as `p.512 n.8:page`.
- **⚠ A MARGINALE CAN BE PRINTED INCOMPLETE.** p. 512's marginale at ¶ 9 reads **`Duplex
  no-`** and nothing follows — read at 3× and 4×, the line beneath is blank and the
  marginale sits well inside the trimmed edge, so it is the printing, not the scan or the
  crop. The intended reading is evidently *Duplex notitia.* **Record it as printed and say
  so; do not silently complete it.**
- **The `~26–30 apparatus entries` figure is an ESTIMATE, not a gate.** `bon-praec-c2`
  returned **32**, and legitimately: the band was derived as ~7 notes × ~3.7 printed pages,
  while c2 spans six leaves and owns register on five of them. `bon-praec-c4` returned
  **23**, three BELOW the band, by the same arithmetic read the other way: it spans four
  leaves and owns a full register on only three, contributing a single note from p. 519.
  **The band is now attested wrong in both directions.** `bon-praec-c5` returned **20**,
  six below — the lowest the work has produced, and by the same arithmetic pushed one step
  further: four leaves, a full register on only two of them, one note from p. 522 and three
  from p. 525. A count outside it is a prompt to recount on the plate, never a defect on
  its own. `bon-praec-c6` returned **26** (25 numbered plus one unanchored editorial note
  on p. 526's Introductio) — inside the band for the first time since c1, spanning five
  leaves and owning a full register on three of them (526, 527, 528).
- **⚠ A STALE, LOW-DPI EXTRACTION CAN SIT SILENTLY IN `raw/vision/` AND BE READ AS IF IT
  WERE THE 450 DPI PLATE.** Found and corrected at `bon-praec-c6`: `extract-pages.py`
  skips any page whose output file already exists, **regardless of the dpi it was
  extracted at** — it does not check the existing file's actual resolution against the
  requested one. pp. 526–529 had been pulled once at the volume's low default dpi before
  a `--dpi 450` request was made for the same range; the request silently skipped all four
  as "already existed," and two of them were read and partially transcribed at 1143×1699
  before `PIL.Image.open(...).size` caught the mismatch (vol5 pages at 450 dpi run
  ~2500×3800). Re-extracted with `--force` and every line re-verified before commit.
  **Check the actual pixel size of a freshly-touched page before trusting it, especially
  early in a chunk when an earlier default-dpi pull may already have populated the
  directory.** ✅ **FIXED 2026-09-19 (`434b6f1`): the skip now compares the existing PNG's
  OWN dpi — pdftoppm writes it into the pHYs chunk, so the test is exact and costs one
  `open()` — and a file at the wrong dpi is reported `⛔ STALE` with the `--force` command
  to re-pull it, never counted as a correct skip.** ⚠ The habit stays worth keeping: the
  check protects a file this tool wrote, and says nothing about one that arrived any other
  way (a hand-copied plate, a mirror-flipped leaf, a crop saved into `raw/vision/`).
- **★★ THE RUNNING HEAD NAMES THE COLLATIO THAT BEGINS MID-PAGE — NEW HERE, AND IT IS THE
  PRINTING, NOT THE OCR.** On all six shared pages the running head is already set to the
  *incoming* collatio while the top of the page is still the outgoing one's text (p. 510's
  head reads `COLLATIO II.` above four columns of Collatio I). **A running head is not
  evidence of who owns the top of a page.** This is the case that shows why the frozen rule
  says *fix every span from the next real bare `COLLATIO N.` header, never from a running head*.
- **Header hazards:** running head `DE DECEM PRAECEPTIS COLLATIO N.` garbles as `DE DF.CEM`,
  `DE DFXEM`, `DE DFrEM`, `DE DECEM PRAECEPTES`, `DE DECEM PKAECEPTIS`, `DE DECEM PRAECEFnS`,
  `COLL\TIO`, `C0LL\T10`, `COIJ.ATK)`, `COLLATIO K.`/`\l` (= II), `COLLATIO 1.` (= I),
  `COLLATIO 111.` (= III). Real bare headers: `COLLATIO L` (= I), `IL`, `IIL`, `VL`, `VIL`.
- **A page map exists and is cross-checked twelve times, but it is a PREDICTION TABLE.**
  Running heads give page → raw line for all 26 pages; twelve standalone page numerals
  survive in the OCR and agree with it, zero disagreements, and both ends are closed on
  the plate. ⚠ **A surviving page numeral is still a raw digit — p. 508's prints as `308`.**
  **Every chunk still closes its own span positively on the plate.** Full table in the
  scouting doc.
- **Index page claims (all seven agree with the band; none yet closed on a plate):**
  507 · 510 · 515 · **519** · 522 · 525 · **529**. ⚠ The index OCR prints `SI9` for 519 and
  `.529` for 529 — **those are the band's answers, not the raw's.** Division titles, to be
  verified in place ONE AT A TIME before entering the registry: I *De quatuor motivis ad
  observantiam divinorum praeceptorum inducentibus et de decalogo in genere* ✅ **verified
  in place on p. 507, word for word** · II *De primo praecepto decalogi in specie* ·
  III *De secundo praecepto decalogi* · IV *De tertio praecepto decalogi* ·
  V *De quarto praecepto* · VI *De quinto, sexto et septimo praecepto* ·
  VII *De octavo, nono et decimo praecepto*.
- **Gutter, p. 507: ADOPT 1157.** `colcrop.py vol5 507` gives **1178 on a 15 px run** — the
  loud failure, and the expected one (heading + subtitle + Summarium stacked across the
  gutter). The skew screen's 41 px walk with three empty slices is **the stack, not skew**.
  Below the Summarium four windows return the identical band **1127–1186 (57–59 px),
  midpoint 1156–1157**, centre-rule island 1151–1160 — the frozen rule-5 case, a heavily
  inked rule truncating the zero-ink run. **Profile below the Summarium at every opening,
  and at every mid-page opening too** (which here is all six); per the p. 473/p. 479
  precedent, **profile above and below only when the mid-page heading falls inside the
  default 45–92 % window.**
  ⚠ **Two more leaves in this work defeat the default, and in two different ways
  (`bon-praec-c2`).** p. 513's 48 px run is the frozen **inked-rule** case — the profile
  finds a 13 px centre-rule island (peak 466) inside band 1186–1238, midpoint 1212, and
  24 windows agree within 3 px, so the default **1213** is confirmed, not corrected.
  p. 514's 52 px run is **SKEW** — the screen shows the gutter walking 15 px down the leaf;
  one split still suffices (max left 1262 < min right 1309) and **1290** stands. **Escalate
  on a narrow run, then let the skew screen say WHICH failure it is before adopting
  anything.** p. 515 is the stacked-region case again — a **1 px** run, corrected to
  **1258** by profiling only the rows above the mid-leaf `COLLATIO III.` block; ⛔ note that
  c3's region is *below* that block, so **c2's value must be re-measured, not reused.**
  ⭐ **`bon-praec-c3` re-measured it and the two halves of p. 515 differ by 4 px, BOTH
  right:** the lower region (rows 0.75–0.93, the columns beneath the `COLLATIO III.` block)
  gives a clean 63 px band 1223–1285, midpoint **1254**, against c2's 1258 above. A gutter
  is a property of a region; a 4 px difference across a mid-leaf heading is the region rule
  working, not a correction. **c3's further measurements:** p. 516 = **1336** — the
  default's 1327 sits on an 8 px run because the centre rule inked heavily (island
  1333–1342, peak 510) and every wide window agrees with the band's midpoint; ⚠ the skew
  screen's reported 45 px drift there is the head slice catching the running head, not
  skew. pp. 517 (**1209**, 61 px) and 518 (**1363**, 58 px) clean as returned. p. 519 =
  **1177**, the stacked-region case again — the default returns 1164 on a **1 px** run
  because the `COLLATIO IV.` heading, subtitle and Summarium occupy roughly 45–60 % of the
  leaf; profiling rows 0.10–0.40 gives a 62 px band 1146–1207. **Five of the eleven leaves
  this work has measured defeat the default, and the stacked region is the reason on three
  of them.**
  ⭐ **`bon-praec-c4` (2026-08-31) added three more, by three DIFFERENT mechanisms in one
  four-leaf span.** p. 519's lower region (below the `COLLATIO IV.` block) profiles to
  **1178** on band 1164–1193 — **within 1 px of c3's 1177 for the upper region**, where
  p. 515's two regions differed by 4 px; ⚠ **both outcomes are the region rule working, and
  a region value is checkable against the other region but never predictable from it.**
  p. 520 is the **inked-rule** case at its loudest: default **1347 on an 8 px run**, a heavy
  5 px island (peak 582) sitting off centre inside a clean 63 px band 1289–1351, midpoint
  **1320**; the skew screen reports 61 px of drift but six of its eight slices read
  1283–1351 and only the two head slices fork — **let the screen say WHICH failure it is
  before adopting anything.** p. 521 is the **narrow-but-sound** case: **1255 on a 51 px
  run**, under the 60 px floor, so escalated — 23 of 24 windows agree within 4 px and the
  band's midpoint is 1255, so the default is **confirmed, not corrected** (its screen's
  185 px "drift" is two head slices catching the running head and the body/footer gap).
  p. 522 is the **stacked region** again, and here the tell is a run far ABOVE the sound
  band: default **1374 on a 326 px run**, because the `COLLATIO V.` block fills the lower
  half; profiling rows 0.15–0.45 gives band 1300–1334, **1316 adopted.**
  **Eight of the fourteen leaves this work has measured now defeat the default.**
  ⭐⭐ **`bon-praec-c5` (2026-08-31) found a MECHANISM THE FROZEN RULE DOES NOT NAME, and it
  is the exact INVERSE of the inked-rule case: THE CENTRE RULE CAN PRINT TOO LIGHT FOR THE
  `ink<110` THRESHOLD, and then the profile reports NO ISLAND and a run that is too WIDE.**
  The frozen rule reads a *narrow* run as a heavily inked rule truncating the blank band.
  Two leaves in c5's span do the opposite: p. 524's island registers **peak 7** and
  p. 522's lower region shows none at all, so the zero-ink run walks straight through where
  the rule stands and comes back **wider** than the sound 58–64 px band — **75 px** on
  p. 524, **101 px** on p. 522. Re-profiled at **threshold 150–180** the rule appears at
  once and the band's true edges with it: p. 524's rule stands isolated at **1360–1364**,
  four separate row regions all return band 1332–1392, **1362 adopted** against the
  default's 1356; p. 522's lower region closes at 1284 and 1345 with an island at
  **1313–1316** (peak 142), **1314 adopted**, 2 px from c4's 1316 for the upper region.
  ⚠ **The tell is a wide run with NO island**, on a volume where the island is on
  essentially every leaf — the standing instruction to print the per-column profile even
  when the windows agree is what makes the absence legible. ⚠ On p. 524 the same faintness
  is visible in the **type** of the right column (*intelligitur, debilitantur, adiutorio*
  print grey), so this is ONE physical fact about the forme — rule and type inked together
  — not two coincidences. **Diagnose from the ink, not from the run width alone.**
  ⚠ **c5 also hit the first region TOO THIN for the window loop.** p. 522's lower region —
  the three lines of Collatio V's ¶ 1 between the Summarium and the footer rule — is 0.04
  of the leaf deep, and `gutter-profile.py`'s consensus loop needs 0.12 and returns
  nothing. **Step 3 alone decides there, and the tool was hardened to say so instead of
  crashing on an empty window list.** The number is licensed only by the other region's
  agreeing value: **a region value is checkable against the other region and never
  predictable from it.**
  **Eleven of the eighteen leaves this work has measured now defeat the default.**
- **★ REGISTER: THE TWO *SEPTEM DONIS* RULINGS BIND, UNCHANGED** — *pietas* → "piety"
  everywhere; *intellectus* → understanding / *intelligentia* → intelligence in body prose,
  with the Douay's "understanding" left standing inside a quotation. Stated in full in
  § SEPTEM DONIS above. **The discriminator is whether the English is carrying a Latin
  distinction — not whether the sentence is a quotation.**
  ⚠ **Expect a third question of the same shape and CARRY IT TO THE GATE, do not settle it
  chunk by chunk:** the decalogue vocabulary (*praeceptum* / *mandatum* / *lex*) is under
  continuous Douay pressure across all seven collationes, and Collatio I ¶ 20 enumerates
  the ten. Settle it once, for the work, the way *pietas* was settled.
  ▶ **`bon-praec-c1` set the working rendering and CARRIED it, unsettled: *praeceptum* →
  precept · *mandatum* → commandment · *lex* → law.** It keeps all three Latin words
  visibly distinct and costs nothing inside the quotations, because Quaracchi prints
  *mandata* wherever the Douay reads "commandments." **The collision it creates is with
  the work's own English title:** *De decem praeceptis* is "Collations on the Ten
  **Commandments**" while ¶ 20 and the Summarium read "the ten **precepts**." Follow c1
  for now; the gate decides. ⚠ **A second datum for the gate, from the same chunk:** the
  *intellectus* / *intelligentia* ruling had **visible cost for the first time** — ¶ 8's
  *intelligentia sacrarum Scripturarum* became "the **intelligence** of the sacred
  Scriptures" against ¶ 10's *intellectum veri* → "understanding," with the Douay's
  "understanding" standing untouched in the Psalm 118:100 quotation two lines above.
  The rule worked exactly as written; it is simply the first place where the required
  word is the less idiomatic one. **c1 made no edit and did not reopen it.**
  ⛔ **`bon-praec-c2` (2026-08-30) made ONE DISCLOSED DEPARTURE from the *intellectus*
  ruling, and the gate must ratify or reverse it.** ¶ 25's *ponere, quod unus intellectus
  sit in omnibus* is the Averroist unity-of-the-intellect thesis, which has a fixed English
  name; "one understanding in all" would not name the doctrine Bonaventure is condemning,
  so it is rendered **"one intellect in all."** ¶¶ 24 and 26's *perverso intellectu sacrae
  Scripturae* — the act, not the faculty — keep **"understanding"** on the rule, and ¶¶ 2
  and 5's *intelligentia* keep **"intelligence"** at the usual idiomatic cost.
  ⭐ **The justification is the frozen discriminator itself:** the rule exists so that a
  Latin *distinction* survives in English, and in ¶ 25 there is no *intelligentia* anywhere
  near, so nothing is being carried and the rule's purpose is not engaged. ⚠ **This is the
  first place where following the rule would produce not a cost but an ERROR** — c1's ¶ 8
  cost idiom, this would cost the doctrine's name. **The rule was NOT reopened and no other
  site was touched. Follow c2 for consistency until the work-close gate rules.**
  ▶ **`bon-praec-c3` followed the rule at every site and made NO departure**, which is the
  datum that shows where c2's line falls. *Intelligentia* does not occur in the collatio;
  *intellectus* occurs four times as a noun and is rendered **understanding** each time —
  ¶ 5's *perverso intellectu sacrae Scripturae* (the same phrase c2 rendered so at its
  ¶¶ 24 and 26), ¶ 21's *fides in intellectu,* and ¶¶ 23/24's *intellectus verborum
  litteralis* / *spiritualis intellectus,* where "sense" would have been the idiomatic
  English. ⭐ **That is a COST, not an error, and so it is not c2's case.** c2 departed
  because "understanding" would have failed to *name* the Averroist doctrine; here it names
  the thing correctly and merely reads less naturally. **The exception the gate has to rule
  on is narrow, and c3 is the control that shows it stayed narrow.**
  ⚠ The *praeceptum*/*mandatum*/*lex* pressure is heaviest so far in c3, whose ¶ 2 puts all
  three words in one clause (*decem sunt mandata decalogi, quae sunt fundamenta omnium
  legum*) while its title says *praecepto.* c3 followed c1 and c2 and carried it.
  ▶ **`bon-praec-c4` followed the rule at every site and made NO departure, and it is the
  first place in this work where the *intellectus*/*intelligentia* rule visibly PAYS
  rather than costs.** Both words stand within one argument: ¶ 7 sets the world's being
  *in intelligentia creata* → **intelligence** against the *mentes angelicae* that receive
  the eternal art, and p. 520 n. 8 glosses the same passage *de intellectu angelico* →
  **understanding.** The note and the body are about two different things and one English
  root would have flattened them together. **This is the c8 case the *septem donis* gate
  named, arriving in a second work.** c2's exception was not extended.
  ▶ **`bon-praec-c5` followed every rule at every site and made NO departure, and it is
  the first place in this work where the *pietas* ruling visibly PAYS.** The word occurs
  three times in one argument at ¶ 10 and its apparatus: the body says that when parents
  command against our salvation *non est ipsis in talibus pietas exhibenda,* and three
  sentences later Jerome's quotation closes *Solum enim pietatis genus est in hoc esse
  crudelem,* which p. 524 n. 2 then quotes again in its fuller text. **The passage turns on
  the one word going over between the two clauses** — the piety owed a parent, and the
  piety that consists in refusing it — and a second English root in the body would have
  destroyed the turn. It costs idiom in the body clause, **and the cost is the price of the
  pun, which is the trade the rule was written to make.**
  ⚠⚠ **c5 ALSO CARRIES THE STRONGEST COUNTER-DATUM YET AGAINST THE *intellectus* /
  *intelligentia* RULING, AND IT IS A NEW SPECIES OF COST.** ¶ 1 makes *intelligentia* the
  precious faculty (*dissipant intelligentiam nostram… nihil in nobis est pretiosius
  intelligentia*), where "intelligence" is right and easy. But ¶¶ 4 and 19 then use
  *litteralis intelligentia* for the literal construing of a text while ¶ 10 uses
  *intellectus verborum secundum sensum litteralem* **for the same thing**, so the English
  reads "the literal intelligence" twice and "the understanding of the words" once.
  ⭐ **The Latin makes NO distinction here at all, and the rule still forces two English
  roots.** That is neither c2's case (following the rule would have been an *error,*
  failing to name the Averroist doctrine) nor quite c3's (a cost where the distinction is
  real and worth paying for): **it is a cost where there is no distinction to protect.**
  c5 followed the rule and did not reopen it — a chunk does not get to suspend a work rule
  locally — **but this is the site on which the gate has to decide whether the ruling is a
  work rule or a passage rule.**
  ⭐ **c5 also supplies the *praeceptum*/*mandatum*/*lex* rule's best evidence so far, and
  it is in a quotation:** Quaracchi prints Ephesians 6:2 as *quod est mandatum primum in
  promissione* and the Douay reads "the first commandment with a promise" — **Latin and
  Douay agree exactly on the word the rule assigns,** so the rendering costs nothing at the
  one place a clash would have been most visible.
  ⚠ **A FOURTH REGISTER QUESTION OPENED AT c4 AND IS CARRIED, NOT SETTLED: *vacatio* /
  *vacare* → "leisure" / "to keep leisure," against *quies* / *requies* → "rest."**
  ⛔ **Neither word occurs anywhere in c5, so the question was carried UNTESTED there** —
  and `bon-praec-c6` (pp. 525–529, killing/adultery/theft) does not use either word
  either. **Untested across three consecutive chunks now (c4, c5, c6); only `bon-praec-c7`
  remains to test it before the work-close gate.** The
  collation the question first arose in is about the Sabbath, so "rest" is the idiomatic
  English for all four words there — but ¶ 7 puts *quietem animarum,* *quietem Domini in
  sepulcro,* *cum vacatione et contemplatione Dei* and *quietationem* in one span, and ¶ 12
  names *divina vacatio* as the first of the three requisites. Collapsing *vacatio* into
  "rest" destroys the distinction the paragraph is built on. **Same discriminator as the
  *intellectus* ruling — the English is carrying a Latin distinction — so it goes to the
  work-close gate with the other three, not settled chunk by chunk.**
  ⭐ **`bon-praec-c6` gives the *praeceptum*/*mandatum*/*lex* rule its heaviest sustained
  run yet, and it cost nothing new:** ¶¶ 2–3 use *mandatum/mandata* nine times describing
  the two tables of the Decalogue, ¶¶ 6–7 turn *lex* over repeatedly in the technical sense
  of positive law and its minister across six consecutive paragraphs, and the subheads
  *Sextum praeceptum.* / *Septimum praeceptum.* keep *praeceptum* visible at the
  chapter-division level throughout — the longest stretch of continuous three-way pressure
  the rule has faced, offered to the gate as a density test rather than a cost test.
- **Cadence: ONE gate, at the work close** (26 pp — well under the ~100 pp trigger); deploy
  boundary = work close. **The shakedown trigger does not fire separately** — the register
  is the one the Hexaemeron and the *septem donis* have exercised over 177 pages, and its
  two open questions were settled at the *septem donis* gate. ~3.7 printed pp and **~26–30
  apparatus entries per chunk** (~7 footer notes per page; ~180 for the work).
  **Plates per collatio, never in bulk.**
  ★★★ **GATE RUN 2026-08-31 (`manual-review/vol5-decem-praeceptis-workclose-gate.md`):
  CLEAN, zero corpus defects, no edits to any `bon-praec-c*` file.** The gate's three
  register rulings: (1) *praeceptum*→precept / *mandatum*→commandment / *lex*→law
  **RATIFIED** as the work rule — seven chunks, zero corrective edits. (2)
  *intellectus*→understanding / *intelligentia*→intelligence **RATIFIED**, and c2's ¶ 25
  Averroist-unity departure **RATIFIED as a correctly-scoped exception** (applies only
  when the rule would misname a fixed philosophical doctrine, never a general escape
  hatch). (3) *vacatio*/*vacare*→leisure vs *quies*/*requies*→rest **CLOSES OPEN, NOT
  SETTLED** — opened at c4, never recurred in c5/c6/c7, so there is no second data point
  either way; the next work that uses either family is where this actually gets tested.
  ★★★ **PUSHED AND DEPLOYED 2026-08-31.** `origin/master` is at the gate commit
  `71a5470`; production serves all seven collationes (verified live at
  `/browse/13/d/7/q/bon-praec-c7`). **The work is closed end to end — nothing is owed.**
- **Registry:** add `decem-praeceptis` to `WORKS` in `site/scripts/build-content.mjs`
  (book 13, tome 5, `divisionLabel: "Collationes"`) **and to the collatio branch of
  `buildWorkChunkTitle`** beside `hexaemeron` and `septem-donis`, so the breadcrumb reads
  `Coll. N`. Do it when c1 lands, with division 1 only. **Both went in with c1; each later
  chunk adds only its own `divisions` line**, after verifying the printed subtitle in
  place word for word (c2's *De primo praecepto decalogi in specie* verified on p. 510; c3's *De secundo
  praecepto decalogi* verified on p. 515; c6's *De quinto, sexto et septimo praecepto*
  verified on p. 525, the shorter form without *decalogi*, as V, VI and VII all carry it).

### SCIENTIA CHRISTI — mini-pilot conventions (frozen 2026-08-31; evidence in `manual-review/scientia-christi-pilot-scouting.md`)

*Quaestiones disputatae de scientia Christi*, work 2, book id 8, slug `scientia-christi`,
id prefix **`bon-qsc-`**. **The first *quaestio disputata* in Vol V — and the genre Vols I–IV
already know.** English title: **"Disputed Questions on the Knowledge of Christ."**
**p. 1 half-title · p. 2 MEASURED BLANK (0.0013 %) · body opens p. 3 · work ends p. 43 ·
p. 44 MEASURED BLANK (0.0008 %).** Body extent **pp. 3–43 = 41 printed pages.**
Raw band **L10048 → L16033**.

- **SEVEN CHUNKS: `bon-qsc-q{1..7}` (divisions 1–7), `type: quaestio`.** The volume index
  (raw L93588–L93610) lists exactly seven and nothing finer. **NO articuli** — confirmed
  negatively on the band (a grep for `ARTICULUS` over the whole work returns zero), against
  *de mysterio Trinitatis* in the same index, whose every question divides into `Art. I`/`II`.
  **NO scholia anywhere in the work** (grep zero; index lists none) — Quaracchi's editorial
  matter goes into the footer register instead. **No suffix-less slug**, so the census
  blind-spot class does not apply.
- **⭐⭐ p. 1's HALF-TITLE COVERS ALL THREE QD** (*de scientia Christi, de mysterio SS.
  Trinitatis, de perfectione evangelica* on one leaf, foot `S. Bonav. — Tom. V.`).
  **Consequence: works 3 and 4 have NO half-title leaf of their own.** p. 44 is blank and
  **p. 45 opens directly with a `QUAESTIONES DISPUTATAE / DE MYSTERIO TRINITATIS` display
  heading of p. 3's kind.** Expect the same at p. 117. The reflex formed over four works
  ("each work opens on a half-title + blank verso") is wrong for the next two — do not
  predict a half-title that is not there.
- **⛔ THE WORK DOES NOT END ON A COLOPHON.** No `EXPLICIUNT` line, unlike all three
  Collationes sets. p. 43's body ends level in both columns at ~19 % of the leaf, the
  register follows, and an **ornamental squiggle rule** stands beneath it. The end is fixed
  positively from three facts, none of them white space: the ornament, p. 44 at 0.0008 %,
  and p. 45's display heading. **Expect the no-colophon close at the other two QD.**
- **⛔ `QUAESTIO I.` CARRIES NO APPARATUS ANCHOR** — read at 2.2× on p. 3; nothing after the
  period, and the italic subtitle is unanchored too. ⭐ **And this is the sharpest form of
  the lesson: a note of exactly the Hexaemeron's kind EXISTS** — p. 3 n. 1 documents the
  question and its codices (`…Haec quaestio deest in cod. C.`) — **but it is anchored in the
  BODY**, at the opening sentence's *ad infinita*¹. **The presence of such a note is not
  evidence of an anchored heading.** Three works running now answer this way.
- **⛔ THERE IS NO `SUMMARIUM`** (verified on pp. 3 and 6). That is a reportatio convention
  and does not port. Do not look for one; do not emit the heading.
- **★ WHAT DOES PORT: the Sentences quaestio conventions, essentially entire.** *Quaeritur…*
  opener · numbered affirmative arguments · `CONTRA:` series · full-measure small-cap
  `CONCLUSIO.` rendered as a `> **Conclusio.**` blockquote · `Respondeo:` · the replies.
  `vol1/bon-sent-I-d1-a1-q1.md` is the shape. ⚠ **`CONCLUSIO` garbles — 4 recognizable
  spellings for seven questions. Find it by content, never by header grep**, exactly as
  `SUMMARIUM` needed in the reportationes.
- **Marginalia are DENSE** (~one per argument — p. 6 alone has `Aliter.`, `Comparatio
  duplex.`, `Notandum.`, `Distinctio.`, `Fundamenta.`) and are trimmed to the `## Notes`
  Marginalia list per the standing Vol V convention. The raw splices them mid-word
  (`Fmdamenta.Civitate`).
- **Index spans (index pages, all confirmed on the band; only the two ENDS are closed):**
  q1 **3–6** · q2 **6–10** · q3 **10–17** · q4 **17–27** · q5 **27–32** · q6 **32–37** ·
  q7 **37–43**. ⛔ **AND q3's TRUE EXTENT IS pp. 10–16, NOT 10–17 — measured 2026-09-03.**
  The "17" is Q. IV's heading page, and Q. IV opens at the very HEAD of it. This is the frozen
  warning below paying off: **an index span's last page is the next question's heading page, and
  that leaf may or may not be shared.** Real `QUAESTIO N.` headers at raw L10063 · 10554 · 11131 · 12047 · 13607 ·
  14368 · 15153. ⚠ **The index gives a HEADING page and a heading page may be SHARED —
  never derive a span's last page by subtracting one from the next question's index page.**
  ⭐ **BOUNDARY 1 (p. 6) MEASURED: it FORWARDS.** Q. I's replies fill the upper ~60 %, then
  `QUAESTIO II.` stands full-measure mid-leaf and **Q. II's numbered body begins on the same
  leaf**; the leaf's nine notes split **nn. 1–6 Q. I / nn. 7–9 Q. II** (n. 7 answers Q. II's
  opening *essentiam*⁷). ⛔ **The other five boundaries (pp. 10, 17, 27, 32, 37) are
  UNMEASURED — re-ask the p. 498 rule on the plate at each.** *De decem praeceptis* answered
  "no" at its first boundary and "yes" at five; one measurement licenses nothing.
  ⭐ **UPDATE 2026-09-04: ALL SIX boundaries measured — pp. 6, 10, 27, 32 and 37 FORWARD, p. 17 does NOT.
  ⛔ THERE IS NO BOUNDARY LEFT TO MEASURE IN THIS WORK.** ⭐⭐ **And no two of the six split alike:**
  6/3 · 7/1 · leaf edge · 1/7 · 1/8 · **3/4**. p. 37 repeats p. 27's and p. 32's shape for a THIRD time
  and moved the ratio again. ⭐⭐ **AND A REPEATED SHAPE DOES NOT PREDICT A RATIO** — p. 32 has p. 27's exact
  shape (a closing reply across the top band of BOTH columns, then a full-measure `QUAESTIO` heading
  mid-leaf) yet its nine notes split **1/8** against p. 27's eight splitting **1/7**, p. 6's 6/3 and
  p. 10's 7/1. **Count the register; never infer the split from the shape.** p. 27 forwards in a shape not seen before here: Q. IV's close fills the
  **top band of BOTH columns**, running left-then-right across the full measure, before `QUAESTIO V.`
  stands full-measure mid-leaf.
- **⛔ `bon-qsc-q4` IS THE LARGEST SINGLE CHUNK VOL V HAS ATTEMPTED — 11 printed pp.**
  (against the Hexaemeron's ~5.5 and the *decem praeceptis*' ~3.7). It is the illumination
  question (*Utrum quidquid a nobis certitudinaliter cognoscitur cognoscatur in ipsis
  rationibus aeternis*), the most heavily read text in the work. **It is NOT split** — the
  quaestio is Quaracchi's citation unit and splitting it breaks the citation match that is
  the corpus's whole value proposition. **Build it with the small-incremental-append
  content-filter discipline from the START**, not after a first kill.
- **Apparatus density:** p. 3 = 9 notes, p. 6 = 9, p. 43 = 3. ~9/page × 41 pp ≈ **370 for
  the work** is a PLANNING figure only — p. 43's **n. 3 is a full editorial dissertation**
  filling half the leaf, three note numbers over a page of small type. A count outside the
  band is a prompt to recount on the plate, never a defect.
- **Gutter, p. 3: ADOPT 1130.** `colcrop.py vol5 3` gives **1103 on an 8 px run** — the
  work-opening failure (the `QUAESTIONES DISPUTATAE`/`DE SCIENTIA CHRISTI` stack crosses the
  gutter); the skew screen's 135 px drift is that stack, not skew. Rows 0.34–0.62 give eleven
  windows at **1129**, band **1100–1160 (61 px)**, centre-rule island 1129–1133 (peak 447).
- **Page map:** running heads (verso `QUAESTIONES DISPUTATAE`, recto `DE SCIENTIA CHRISTI
  QUAEST. N.`) plus **thirty surviving page numerals, zero disagreements**, median ~148 raw
  lines per page; full table in the scouting doc. ⚠ **p. 35's numeral prints `33`** — the
  same class as *decem praeceptis*' p. 508 printing `308`. It is a PREDICTION table.
- **Registry:** add `scientia-christi` to `WORKS` (book 8, tome 5, `divisionLabel:
  "Quaestiones"`) **and a new branch in `buildWorkChunkTitle` returning
  `Quaest. ${meta.division}`** for the QD slugs, beside the existing `Coll. ${meta.division}`
  branch. Do it when q1 lands, division 1 only; each later chunk adds its own `divisions`
  line after verifying the printed subtitle in place word for word.
- **Cadence: TWO gates.** ONE at the work close (41 pp), and the shakedown at p. 27.
  ★★★ **SHAKEDOWN GATE RUN 2026-09-04 — `manual-review/vol5-scientia-christi-shakedown-gate.md`.
  THREE defects, all in scope, ALL REPAIRED; the first gate in Vol V to find a real defect.**
  **★★★ ALL SEVEN CHUNKS ARE BUILT (2026-09-04).** **Plates per quaestio, never in bulk**
  — and Pass 4 deleted them, so **re-extract before any plate work**.
  ★★★ **WORK-CLOSE GATE RUN 2026-09-05 — `manual-review/vol5-scientia-christi-workclose-gate.md`.
  ONE defect, found and REPAIRED (ruling 5 below); all four frozen rulings verified across all seven
  chunks and all four HOLD; all six boundaries re-derived from the built files and matching the frozen
  record digit for digit; 0 dangling citations from 41 pp.; corpus QA total 201, unchanged.**
  ⚠ **Pass 4 is the ONE thing still owed** — `raw/vision/vol5/p-037..043.png` (7 files, 23 MB) and
  `/tmp/colcrop/*` (62 files, 115 MB), ~138 MB, all q7 leftovers, gitignored and regenerable. The
  deletion was refused by the session permission classifier and is **awaiting Wilson**.
  ✅✅ **PUSHED AND DEPLOYED 2026-09-05.** `origin/master` = the gate commit, 0 ahead; prod aliased to
  bonaventure.wrootpress.com, **verified by served content** (all 7 quaestiones 200, ruling-5 repair
  live on q3/q5/q7, inbound backlinks live). ⛔⛔ **THE TRAP THIS DEPLOY FOUND —
  `build-citations.py` DOES NOT UPDATE THE SITE.** The ledger reaches the site only through
  **`tools/build-index-json.py` → `site/src/data/index-*.json`**; that step was missed and the first
  deploy shipped an `index-crossref.json` dated OLDER THAN `bon-qsc-q1`, with zero `bon-qsc` records —
  no error, no failed build. **Run `python3.11 tools/build-index-json.py` after any ledger rebuild,
  before building the site.** Regenerating it gave the work **37 inbound backlinks**, ~30 from
  already-deployed works. ⚠ Live-state claims are DATED and expire.
  **The four register rulings, which are now the work's rules and are NOT to be re-litigated:**
  1. ***intellectus agens* → "the agent intellect" RATIFIED** — not an extension of the narrow
     exception but **the same instance of it** (the exception was founded at `bon-praec-c2` on the
     Averroist unity of the intellect; this is that doctrine's own name). ★ It stayed narrow, and
     mechanically so: `q4` has **57 Latin `intellect-` nouns** and English "intellect" occurs **9
     times, every one inside *intellectus agens* or *intellectus possibilis*, with zero bare
     "intellect."** The control is p. 19's *circa **intellectum** intelligere oportet, quod est
     **intellectus agens** et **intellectus possibilis*** → "concerning the **understanding**… an
     **agent intellect** and a **possible intellect**." **The exception is scoped to the PHRASE,
     never to the word.**
  2. ***lux* → light / *lumen* → "lumen" HELD APART** (Wilson, 2026-09-04), 18 sites repaired in
     `q4`. **Cost accepted: it is a transliteration and at this frequency conspicuous** — disclose
     it in a translator's note. ⚠ **ONE STANDING EXEMPTION: Ps. 35:10 *In lumine tuo videbimus
     lumen* keeps "In thy light we shall see light"** (received Psalter wording at a scriptural
     quotation boundary). It is the only *lumen* in the work rendered "light"; **do not "fix" it.**
     ★★ **THE EXEMPTION NOW HAS A TEST (mysterio Trinitatis shakedown gate, Wilson 2026-09-06):**
     *a received scriptural wording is exempt only where the verse is quoted AS A VERSE and no
     surrounding body prose leans on the term.* ▶ **Applied: Ps. 4:7 *Signatum est super nos lumen
     vultus tui* KEEPS "lumen"** at both its attestations (`bon-qmt-q1-a1` p. 50 n. 2 and
     `bon-qmt-q1-a2` p. 55 n. 9), **although the Douay wording is just as recognisable as
     Ps. 35:10's** — because at p. 55 n. 9 the note is the anchor for the body's own *lumen divini
     vultus* five words later, on which the whole *Respondeo* turns. Exempting it would either split
     the note from its own body text or push "light" into doctrinal prose. ⛔ **Ruled at two
     attestations with the load-bearing one in view; do not re-raise it in a later chunk.**
  3. **The `contuit-` family RATIFIED for `q4`** (*contuita* → "contuited", *contuibilis* →
     "contuitable"); **the `q1` repair was DECLINED** — `bon-qsc-q1` keeps *contuitum* →
     "intuition." ⚠ **Consequence, recorded so it is not re-found as a new defect:** the work still
     has one site where *contuitum* and *intuitionem* both go to "intuition." **Known and ruled
     upon.** Follow `q4`, leave `q1` alone; p. 43 may revisit it, it is not open before then.
  4. **"Quotation boundary" NOT RATIFIED as a licence class** — `q3`'s *novit divinus intellectus*
     was repaired to "the divine **understanding** knows." One instance, no control, and no test
     that stops it generalising, since Bonaventure quotes constantly. ⚠ The Ps. 35:10 exemption
     survives because **a received English wording exists that a reader will recognise**; Dionysius'
     clause has none. **That, not "it is a quotation," is the line.**
  5. ★ **NEW at the work-close gate (2026-09-05): IN THE APPARATUS, `fundam. N` → `fundamentum N` /
     `fundamenta N`** — retain the Latin, per the corpus convention (~135 apparatus sites in Vols I–IV
     against 4 exceptions, ~97 %). The work had rendered it **five ways at five sites, one per chunk**
     ("ground 1" · "fundamentum 8" · "fundamenta 2 and 3" · "first ground" · "4th/2nd ground"), two of
     the forms with **zero precedent anywhere in the corpus apparatus**; three sites repaired, q4's two
     were already correct. ⚠ **SCOPED TO THE APPARATUS.** The English **body** register is genuinely
     mixed corpus-wide (~22 retained vs ~20 Englished) — there is no convention there to conform to, no
     body text was touched, and this ruling must not be extended to it.
- **✅✅✅ `bon-qsc-q7` IS BUILT (pp. 37–43, 39 entries, zero `[?]`, 2026-09-04) — THE WORK'S LAST
  QUAESTIO, AND THE BODY pp. 3–43 IS COMPLETE.** Twenty-one affirmative arguments, twelve `Cᴏɴᴛʀᴀ`,
  `CONCLUSIO`, a *Respondeo* on the *exemplar factivum* / *exemplar expressivum* distinction with the
  four differences of *comprehensio* and *excessus*, twenty-one replies in fifteen paragraphs (three
  combined: `1. 2. 3.`, `15. 16.`, `19. 20. 21.`), and the **epilogue of the whole treatise**
  (*Epilogus omnium huius tractatus quaestionum.*). **Work total 323 apparatus entries over 41 pp.**,
  inside the pilot's ~370 planning band. Six things it settles:
  **(a) ⛔ THE WORK CLOSE AT p. 43 IS EXACTLY AS THE PILOT FIXED IT** — no `EXPLICIUNT`, body level in
  both columns at ~20 % of the leaf, register to ~48 %, ornamental rule at ~64 %, p. 44 blank, p. 45's
  display heading. ⚠ **But the pilot's one over-estimate is worth keeping:** p. 43 n. 3 was budgeted as
  "a dissertation filling half the leaf" and fills **a quarter**, ~20 lines across both columns. The
  **count** of 3 was exact; the **extent** was a guess. **A planning figure for an entry's LENGTH is not
  a measurement, even when the same note's COUNT was measured.**
  **(b) ⭐⭐ THE `q6` WORN-`5`-READS-AS-`3` RULE PAID FIVE TIMES IN ONE CHUNK** and is the most productive
  single rule the work produced: p. 39 n. 1 `35`→raw `33` · p. 39 n. 7 `15`→raw `1.3` · p. 39 n. 8
  `59`→raw `39` · p. 39 n. 8 `765`→raw `763` · body p. 41 reply numeral `5`→raw `3`. ⚠ **Three of the
  five are inside a `pag. N` / `c. N` / `text. N` reference where NO sequence exists to catch them** —
  the rule has to be applied to references, not only to numbered series.
  **(c) ⭐ THE 1-vs-4 CALIBRATION GOT ITS CONTROL INSIDE ONE LINE.** p. 40 n. 1 prints *Quaest. **1**, in
  cuius **4**. fundam.* — both glyphs, four words apart, same size, same ink; **the raw read the 4 as a
  1**, the reverse of `q5`'s failure direction. Second control: p. 38's register sets n. 5's `q. 1.`
  four lines from n. 8's `q. 4.` **Settled twice over; not open again.**
  **(d) ⭐ RULING 4 WAS APPLIED, NOT QUIETLY DROPPED.** The Dionysius quotation in the *Respondeo*
  (*nostrum intellectum… intellectus naturam*) is exactly `q3`'s disputed case — a quotation rendering
  Greek νοῦς — and it goes to **"understanding"**, because "quotation boundary" was NOT ratified as a
  licence class. **The one place the rejected licence would have applied, and it was refused.**
  Meanwhile the ratified narrow exception IS reached for the first time since `q4` and stayed scoped to
  the PHRASE: ten Latin `intellect-` nouns, five → "understanding", five → bare "intellect", **every one
  inside *intellectus agens* or *intellectus possibilis*.**
  **(e) ⛔ *vacatio* / *quies* CLOSES AS UNTESTABLE ON THIS WORK, not as untested.** `q7` has **zero** of
  the family — not merely the noun absent, as in `q2` and `q4`–`q6`, but verb and verbal noun too.
  **Six consecutive chunks; *quies* never once occurred and *vacatio*/*vacare* never occurred in the work
  at all.** Carry it to *de mysterio Trinitatis* / *de perfectione evangelica*; do not re-open it against
  a text with no data for it. ⚠ Same class, recorded so the gate is not misled: ***lumen* does not occur
  in `q7` at all**, so the *lux*/*lumen* ruling is absent here rather than broken, and Ps. 35:10 is not
  reached for a third consecutive chunk; ***notitia* does not occur either**, a first for the work.
  **(f) FINAL TALLIES FOR THE WORK, all of which retire their rules by closing the work, not by being
  disproved:** the opposing formula ran **four `Cᴏɴᴛʀᴀ` (q1, q2, q6, q7), two `Sᴇᴅ ᴄᴏɴᴛʀᴀ` (q3, q5), one
  none (q4) — in no series whatever**; `CONCLUSIO` was found **by content seven times out of seven** and
  garbled in the raw every time; and marginalia density belonged to the **solution** in all five chunks
  that could test it — `q7`'s pp. 37–39 carry 21 arguments, 12 *contra* and the conclusio and hold
  **three** marginalia, while pp. 40–42 hold **twenty-three**, and **p. 38 is the work's second wholly
  empty margin** (thirteen arguments, none), after `q3`'s p. 11 (thirteen arguments, none).
  ⭐ Gutters: p. 37 **1147** · 38 **1446** · 39 **1155** · 40 **1398** · 41 **1139** · 42 **1368** ·
  43 **1172** — and **p. 43 is the leaf the `bon-itin-c7` region rule was written for**: a whole-leaf
  window returns a 199–720 px "band" (the blank-leaf signature, not a gutter), while body rows
  0.05–0.19 and register rows 0.25–0.47 profiled separately intersect at **1172**. The two regions here
  *do* share a measure — **a result of the measurement, not an assumption that licensed skipping it.**
- **✅ `bon-qsc-q6` IS BUILT (pp. 32–37, 39 entries, zero `[?]`, 2026-09-04).** Three things it
  settles for the rest of the work. **(a) A DEGENERATE GUTTER BAND IS EVIDENCE, NOT A FAILED
  MEASUREMENT** — p. 37's upper region (rows 0.20–0.50) returned fifteen windows all ~249 px wide
  and a 5 px band, which is neither noise nor skew but the signature of a region **that is not in
  two columns**: the full-measure `QUAESTIO VII.` heading standing mid-leaf. **The profile predicted
  the boundary before a column was read.** **(b) A WORN `5` READS AS A `3` IN THIS SCAN** — two of
  the chunk's three raw-vs-plate defects are that one failure (p. 36 n. 1's raw `ad 3. scri.` →
  plate **ad 5. seq.**, and the body's second reply paragraph, raw `3.` → plate **5.**, where the
  raw's numeral would have duplicated a reply number and left a gap at 5); the third is p. 32 n. 5's
  raw `c. 8. ct H.` → plate **c. 8. et 9.** ⚠ **Check any `3` that sits where a `5` belongs in a
  sequence.** ★ Same class: **p. 35's numeral is NOT the predicted misprint `33`** — at 5× the second
  glyph is a `5` whose upper arm failed to ink (p. 33 prints two identical `3`s one leaf earlier).
  A scan defect on the leaf, **not** a Quaracchi misprint of the p. 508 class; the prediction table's
  other thirty numerals stand. **(c) THE `q5` 1-vs-4 CALIBRATION GOT ITS CONTROL** — p. 33 nn. 6–7
  read as `c. 4. n. 4` / `d. 4. a. 3. q. 4` at 3.2× and settle at 5.5× to **c. 1. n. 1** and
  **d. 1. a. 3. q. 1.**, while p. 37 n. 2's `III. de Anima, text. 7. (c. 4.)` **is** a 4, one line
  under n. 1's `ad 1.` **The two glyphs are distinguishable at 5×; they are not at 2–3×.**
  ⭐ ***contueri* → "to contuit" EARNS RULING 3 HERE**: *contuendo* is the **fourth of the six named
  modes** of being borne into the infinite, set between *admirando* and *excedendo*, and the
  solution's own formula is *contuetur divinam sapientiam et* contuendo *excedit in ipsam*.
  "Behold" would collapse three distinct acts into one. ⚠ ***vacatio*/*quies* untested for a FIFTH
  consecutive chunk** — the *quiet-* family present every time, the noun absent every time.
  ⚠ **The opposing formula reverted to `Cᴏɴᴛʀᴀ:`** (q1, q2, q6) against `Sᴇᴅ ᴄᴏɴᴛʀᴀ:` (q3, q5) and
  q4's none. **Three forms in six questions, in no series. Find the opposing series by content.**
- **✅ `bon-qsc-q1` IS BUILT (pp. 3–6, 31 entries, zero `[?]`, 2026-08-31).** Four pilot claims
  confirmed on its own plates: the unanchored `QUAESTIO I.`, the body-anchored p. 3 n. 1, the
  absent `SUMMARIUM`/scholia, and **boundary 1 at p. 6 re-derived and FORWARDING** (nn. 1–6
  Q. I / nn. 7–9 Q. II). Two things the pilot could not have known: **(a) the default gutter
  window is unsafe on any leaf carrying a mid-leaf `QUAESTIO` heading** — p. 6's default gave
  1398 on a 2 px run *and* ~1242 on a 315 px run at once; profiling rows 0.20–0.50 (above the
  heading) locks to **1424** on a 1 px spread. Gutters: p. 3 **1130** · p. 4 **1417** ·
  p. 5 **1152** · p. 6 **1424**. **(b) ⚠ THE OCR'S DIGITS LIE IN THIS WORK, and the raw is
  otherwise clean enough to lull you** — five apparatus defects caught on pp. 3–5 alone
  (`III. Sent. j. U` → **d. 14** · `pag. 683` → **685** · `text. 2-3. (I.V. c. 1.)` →
  **2-5. (IX. c. 1.)** · `Psalm. 146, 3` → **146, 5** · `d. 43. a. 1. q. 2` → **d. 45**).
  **Read every `pag. N` and every `d. N. a. M. q. K` off the plate.** Also: p. 5's marginale
  prints defectively as `tinctio.` (margin blank above it at full threshold) — transcribed
  **Distinctio.** on plate evidence, recorded in the chunk's Notes, not carried as a flag.
- **✅ `bon-qsc-q2` IS BUILT (pp. 6–10, 34 entries, zero `[?]`, 2026-09-01).** Eleven arguments,
  **thirteen** `CONTRA`, `CONCLUSIO`, `Respondeo`, thirteen replies (Quaracchi prints replies 3 and
  4 combined as a single `3. 4.` paragraph — preserved, not split). **BOUNDARY 2 (p. 10) MEASURED:
  it FORWARDS** — Q. II's replies fill ~63 % of the leaf, then `QUAESTIO III.` stands full-measure
  and Q. III's numbered body begins on the same leaf; the leaf's eight notes split **nn. 1–7 Q. II /
  n. 8 Q. III**. ⚠ **Two boundaries measured, two "yes" — still not a pattern; pp. 17, 27, 32, 37
  remain UNMEASURED.** Three things this chunk settled that a later one should not re-derive:
  **(a) ⭐ THE DEFAULT GUTTER WINDOW IS UNSAFE ON THIS WORK'S LEAVES GENERALLY, not only under a
  mid-leaf heading.** pp. 8 and 9 carry no heading and the default still returns 2–3 px runs
  (p. 8 → 1418/2 px, p. 9 → 1226/3 px). **Profile rows 0.20–0.50 on every leaf in this work and
  treat the default as advisory.** Gutters: p. 7 **1141** (the one leaf where the default is safe) ·
  p. 8 **1397** · p. 9 **1214** · p. 10 **1354**. **(b) A footnote DOES run over the gutter here**
  (p. 9 n. 4, left-column register into right) — so `q1`'s "no entry runs over a boundary or the
  gutter" is a *chunk* observation, **not** a work-level rule; do not carry it forward.
  **(c) ⚠ A Quaracchi-side digit slip, transcribed as printed and logged:** p. 8 n. 7 reads
  *cfr. supra pag. **1**, nota 2*, but p. 1 is the shared half-title and carries no notes — the
  locus is **p. 3 n. 2**, which records this very Augustine text and says *Idem locus occurrit infra
  q. 2. in corp.* Disposed like `bon-praec-c6`'s dangling cross-ref: **transcribe as printed, log,
  non-blocking.** Also settled for the register: ***notitia*→knowledge / *cognitio*→cognition** held
  apart where the *Respondeo* turns on *notitia causans res* vs *causata a rebus* (cost disclosed:
  *scientia* in the work's title is also "knowledge"); and ***Ad intelligentiam ipsius quaestionis*
  → "for the understanding of the question,"** following `q1`'s identical formula — the ordinary
  idiom, **not** a departure from *intelligentia*→intelligence, which governs the term of art.
  ⚠ The *quietans* family DOES occur (reply 8, *quietantis ipsum cognoscentem*) and is **still not**
  a datum on the open *vacatio*/*quies* question.
- **✅ `bon-qsc-q3` IS BUILT (pp. 10–16, 48 entries, zero `[?]`, 2026-09-03).** Twenty-one arguments,
  **sixteen** `SED CONTRA`, `CONCLUSIO`, `Respondeo`, twenty-one replies. **⭐⭐ BOUNDARY 3 (p. 17)
  MEASURED: IT DOES NOT FORWARD — the work's first "no."** `QUAESTIO IV.` stands full-measure at the
  very head of p. 17 with its subtitle and its own numbered body on the same leaf; Q. III closes on
  **p. 16** at ~14 % of the leaf under an **ornamental rule**, lower third blank. So **q3 = pp. 10–16
  and `bon-qsc-q4` opens clean at p. 17 and inherits NOTHING.** Three boundaries measured, two "yes"
  and one "no" — pp. 27, 32, 37 stay UNMEASURED. Seven things this chunk settled:
  **(a) ⭐ A FORWARDED NOTE IS EXPOSED DOWN TO ITS DIGITS, not merely its ownership.** `q2` recorded
  "no new digit defect in my own eleven cross-refs" as a negative result, not a licence — and the one
  note it forwarded (p. 10 n. 8) carried **two**: raw `Quacsl. i6` → **Quaest. 46**, raw `d. 33` →
  **d. 35**. Eight OCR digit defects in this chunk overall (`text. 36`→**56** · `§ 3`→**§ 5** ·
  `pag. 333`→**355** · two `(c. i.)`→**(c. 4.)** · `q. t. ad I.`→**q. 4. ad 1.**). **Re-derive an
  inherited note's digits on the plate like any other.**
  **(b) THE GUTTER RULE IS SETTLED FOR THIS WORK — profile rows 0.20–0.50 on every leaf; the
  `colcrop.py` default is advisory.** Three of seven leaves would have been mis-split by it. Gutters:
  p. 11 **1209** · p. 12 **1359** · p. 13 **1103** · p. 14 **1406** · p. 15 **1145** · p. 16 **1454** ·
  p. 17 **1203** (measured ahead for q4). p. 11 needed the third step: the printed centre rule inks on
  the lower half only and drags every low window left (true band 1175–1247).
  **(c) ⚠ THE CONTRA HEADING VARIES WITHIN THE WORK — p. 12 prints `SED CONTRA`, not `CONTRA`.** Read
  it on the plate; assume neither form. Rendered `**Sed contra:** 1.`
  **(d) `CONCLUSIO.` printed correctly a SECOND time — and NOT at full measure** (inside p. 13's right
  column, against q2's full-measure setting). Still rendered as the `> **Conclusio.**` blockquote,
  which encodes the unit and not the measure. **The "find it by content, never by header grep" rule
  is NOT retired** — four questions remain.
  **(e) ⚠ THE REPLY SERIES ANSWERS WHICHEVER SIDE THE `Respondeo` REJECTS.** q1 and q2's replies
  matched the `CONTRA` series; here the conclusion goes against the affirmative side, the sixteen
  *sed contra* arguments are conceded wholesale (*Et ideo concedendae sunt rationes, quae factae sunt
  ad partem istam*), and the **twenty-one replies answer the twenty-one affirmative arguments.**
  Never assume the pairing; read which side is conceded.
  **(f) ⛔ AN ORNAMENTAL RULE IS NOT A WORK-CLOSE SIGNAL.** The pilot read the ornament under p. 43 as
  one of three positive facts fixing the work's end; Quaracchi sets the same rule under **any** question
  that ends high on its leaf. Gutter runovers are likewise now ordinary here — four in eleven leaves
  (p. 9 n. 4, p. 13 n. 5, p. 14 n. 3, p. 15 n. 3); no page-crossing runover yet.
  **(g) MARGINALIA DENSITY BELONGS TO THE SOLUTION, NOT THE ARGUMENT SERIES.** p. 11 carries thirteen
  arguments and **zero** marginalia — the work's first empty margin — while pp. 14–16 carry 21 of the
  chunk's 25. The pilot's "~one per argument" impression, formed on p. 6, does not generalise.
  Register: ***ratio*→account** carried its heaviest load yet (the *secundum rem*/*secundum rationem*
  axis survives intact in English); ***lux*→light / *lumen*→lumen** held apart because p. 14 sets both
  in one phrase and the apparatus records a variant turning on the pair (**cost: "lumen" is a
  transliteration**); ***status*→stopping-place** at *sed contra* 5. ⚠ **One disclosed departure from
  *intellectus*→understanding:** Dionysius' *novit divinus intellectus* → "the divine intellect knows,"
  a **quotation-boundary** judgment (the clause renders Greek νοῦς and Bonaventure is quoting, not
  using) — **the ratified narrow exception was NOT invoked**; offered to the work-close gate as a
  distinct class. *vacatio*/*quies* stays untested; unlike q2, even the *quietans* family is absent.
- **✅ `bon-qsc-q4` IS BUILT (pp. 17–27, 93 entries, zero `[?]`, 2026-09-03)** — the illumination
  question, eleven printed pages, the largest single chunk Vol V has attempted, built without
  splitting. Thirty-four affirmative arguments, twenty-six opposing arguments, `CONCLUSIO`, a
  *Respondeo* in **three modi**, twenty-six replies. **BOUNDARY 4 (p. 27) MEASURED: it FORWARDS** —
  Q. IV's last reply closes across the TOP BAND OF BOTH COLUMNS (running left-then-right across the
  full measure), then `QUAESTIO V.` stands full-measure mid-leaf with its subtitle and Q. V's own
  args 1–3 on the same leaf. ⚠ **Four boundaries measured, three "yes" and one "no"; pp. 32 and 37
  remain UNMEASURED.** **It forwards p. 27 nn. 2–8 to `bon-qsc-q5`** (p. 27's whole LEFT register is
  n. 1, a full-column editorial dissertation belonging to Q. IV; n. 2 anchors Q. V's arg. 1).
  Eight things this chunk settled:
  **(a) ⭐⭐ THE WORK'S FIRST PAGE-CROSSING RUNOVERS — TWO, BACK TO BACK.** p. 24 n. 9 breaks at the
  foot of p. 24's right register and completes at the HEAD of p. 25's left register; p. 25 n. 9 breaks
  at the foot of p. 25's right register and completes in **the whole of p. 26's left register**, so
  p. 26's own seven numerals all stand in its RIGHT register. Each is counted on the leaf where it
  OPENS. ⚠ **A leaf whose register opens mid-sentence is not defective and its first numbered note is
  not missing — look at the previous leaf's foot.**
  **(b) ⭐⭐ THE OPPOSING SERIES IS NOT A DISPLAY HEADING HERE — IT IS A RUNNING ITALIC FORMULA.**
  `q1`/`q2` printed `CONTRA:`, `q3` printed `SED CONTRA:`, and `q3` said to assume neither form. This
  question prints **neither**: p. 21 runs straight on from argument 34 into *Sed contra hoc obiicitur*
  primo *auctoritate*, deinde *ratione* — italic, in the text measure, with a footnote anchor on it
  and the marginale `Ad oppositum.` beside it — and the second half opens the same way at *Item
  obiicitur contra rationes Augustini sic:*. Transcribed as the running sentences they are, **not
  lifted into a `**Sed contra:**` label**. ⭐ **The `CONTRA` unit in this work may not be a heading at
  all; find it by content, exactly as `CONCLUSIO` and `SUMMARIUM` must be found.**
  **(c) ⭐ THE REPLIES ANSWER THE OPPOSING SIDE HERE** — the conclusion goes WITH the affirmative, so
  the thirty-four *fundamenta* are conceded and the twenty-six replies dispose of the twenty-six
  opposing arguments. That is the reverse of `q3`. **Never assume the pairing.** Three replies print
  combined (`5. 6.`, `7. 8. 9.`, `23. 24. 25. 26.`) and are preserved, not split — the `q2` `3. 4.`
  precedent; twenty numbered paragraphs carry twenty-six replies.
  **(d) `CONCLUSIO.` printed correctly a THIRD time and at full measure** (p. 22's right column,
  centred, conclusion in indented italic). Three undamaged spellings in four questions **does not
  retire** the find-it-by-content rule; three questions remain.
  **(e) ⭐ A BLOWN-OUT GUTTER RUN CAN MEAN A CLEAN LEAF, NOT A DAMAGED ONE.** pp. 19 and 22 return
  **426–463 px** runs on every window — nonsense by the frozen rule — *because* their inter-line white
  bands run nearly to zero ink across the full measure and flood the window search. Step 3 settles
  both from the per-column ink band. Gutters: p. 17 **1203** · p. 18 **1366** · p. 19 **1180** ·
  p. 20 **1405** · p. 21 **1105** · p. 22 **1403** · p. 23 **1139** · p. 24 **1415** · p. 25 **1164** ·
  p. 26 **1389** · p. 27 **1169**. Rows 0.20–0.50 held on all eleven leaves.
  **(f) ⚠ A SECOND QUARACCHI-SIDE SLIP, transcribed as printed and logged.** p. 17 n. 4 prints
  *…non de ipsa, sed per ipsam de ceteris* ***iudices***, where the same Augustine sentence quoted in
  the BODY of argument 3 **on the same leaf** reads *iudicant*. Read at 5× to be sure. Disposed like
  `q2`'s p. 8 n. 7 *pag. 1*: transcribe as printed, log, non-blocking. Also p. 23's first marginale is
  cropped by the scan's binding edge (only *…eprobatur.* survives); resolved **Reprobatur.** from
  plate + djvu raw + sense, recorded, **not** flagged — the p. 5 `tinctio.` precedent.
  **(g) MARGINALIA DENSITY BELONGS TO THE SOLUTION — confirmed decisively on a long span.** Forty-nine
  across eleven leaves: pp. 17–22 carry **sixty arguments and eleven marginalia**; pp. 23–26 carry the
  *Respondeo* and the replies and hold **thirty-seven**.
  **(h) ⚠ *vacatio*/*quies* STILL UNTESTED — and this chunk shows why the distinction matters.** The
  *quiet-* family is heavier here than anywhere yet (*quietantes*, *quietativae*, *quiescat*), but
  *quiescat* is one of the two **VERB** hits the pilot measured, not the noun; neither *vacatio* nor the
  noun *quies* occurs. Register: ***intellectus*→understanding held under the work's heaviest pressure
  (~40 occurrences), with ONE disclosed departure — *intellectus agens* → "the agent intellect,"
  offered to the gate as an invocation of the ratified narrow exception, the corpus's second candidate
  after the *praeceptis* c2 Averroist case.** ***lumen*→"lumen" exercised ~20× (cost: a transliteration,
  conspicuous at that rate)**; ***contueri*→"to contuit" / *contuibilis*→"contuitable"** new and
  load-bearing twice. All three are handed to the shakedown gate as questions, not answers.
  ⚠ **A PRE-EXISTING LEDGER DEFECT FIXED IN PASSING:** `manual-review/vol5-runover-ledger.tsv` is
  **comma-separated**, and `bon-qsc-q3`'s line used semicolons, so its three gutter runovers parsed as
  **one** and the corpus count was understating by two. Both lines are now comma-separated; the census
  reads **184 runovers (163 gutter-crossing, 21 page-crossing)** after `q5`'s two. **The checker swallows a semicolon
  line silently — append with commas.**
- **✅ `bon-qsc-q5` IS BUILT (pp. 27–32, 39 entries, zero `[?]`, 2026-09-04)** — the wisdom-of-Christ's-soul
  question. Eighteen affirmative arguments (7 general, then a declared turn *Sed* specialius *de anima
  Christi* and 11 more), **ten** `SED CONTRA`, `CONCLUSIO`, `Respondeo` in one continuous exposition
  (no *modi*), eighteen replies. **It PICKED UP p. 27 nn. 2–8 and re-derived every digit; it FORWARDS
  p. 32 nn. 2–9 to `bon-qsc-q6`.** Five things this chunk settled:
  **(a) ⭐⭐ BOUNDARY 5 (p. 32) MEASURED: it FORWARDS — and THE SHAPE REPEATED WHILE THE RATIO DID NOT.**
  Q. V's reply 18 closes across the top band of BOTH columns (3 lines left, 3 right), then `QUAESTIO VI.`
  stands full measure mid-leaf with its subtitle and its own arg. 1 — p. 27's shape exactly. **But p. 32's
  register holds nine notes splitting 1/8**, against p. 27's eight splitting 1/7, p. 6's nine splitting 6/3
  and p. 10's eight splitting 7/1. ⛔ **p. 37 is the last unmeasured boundary in the work.**
  **(b) ⭐ THE OPPOSING SERIES IS A DISPLAY FORMULA AGAIN — letter-spaced small-cap `Sᴇᴅ ᴄᴏɴᴛʀᴀ:`** on
  p. 29's left column with the marginale `Fundamenta.`, rendered `**Sed contra:** 1.` **Three forms in five
  questions** (`CONTRA` · `SED CONTRA` · none · `SED CONTRA`). The find-it-by-content rule is not retired.
  **(c) ⭐ THE REPLIES ANSWER THE AFFIRMATIVE SIDE — the reverse of `q4`, the same as `q3`.** The *Respondeo*
  concedes the *sed contra* (the soul is wise by BOTH wisdoms), so the eighteen replies answer the eighteen
  *fundamenta*. Three print combined (`2. 3.`, `4. 5.`, `6. 7.`) and are preserved. `CONCLUSIO.` printed
  correctly a FOURTH time and **in-column**, not full measure; two questions remain, rule not retired.
  **(d) ⭐⭐ A GLYPH CALIBRATION THAT PREVENTS MANUFACTURED DEFECTS: in this scan Quaracchi's digit `1`
  carries a heavy top flag and reads as a `4` at 2.2×.** Five register digits turn on it. Settled at **5×**
  on p. 28's left register, where `q. 1. fundam. 1.` sets directly above `Vers. 19. — I. Cor. 13, 9` and the
  glyphs match. **Read a 1-vs-4 at 5× in this volume, never at 2×.** Three genuine raw-vs-plate digit
  defects were caught and resolved to the plate: p. 28 n. 2 `nota 5` (raw `h`), p. 29 n. 1 **Luc. 2, 52**
  (raw `32`), p. 30 n. 6 `pag. 562` (raw `362`). **No Quaracchi-side slip in this span** — unlike `q2`/`q4`.
  Gutters: p. 27 **1169** (independently re-derived, matching `q4`) · p. 28 **1441** · p. 29 **1172** ·
  p. 30 **1381** · p. 31 **1197** · p. 32 **1398**; `colcrop`'s defaults sat under the 58–64 px floor on
  **all six** leaves. Two gutter runovers (p. 28 n. 5, p. 29 n. 6), no page-crossing.
  **(e) ★★ THE GATE'S PER-SEGMENT INSTRUMENT WAS RUN AND EVERY REGISTER CLAIM IS DERIVED FROM IT**, which
  is the discipline the gate added: 39/39 anchors in the same order in both halves; ***lux* 14 → 14 and
  *lumen* 5 → 5 with ZERO mismatched segments** (arg. 17 / reply 17's *lumina materialia* are the
  load-bearing pair; the dative *luci* of arg. 14 is in the pattern; **Ps. 35:10 does not occur, so the
  standing exemption is neither exercised nor extended**); **six Latin `intellect-` nouns and ZERO bare
  "intellect"**, with *intellectus agens*/*possibilis* absent, so the narrow exception is not reached for
  at all; *sapientia* 153 → 156 with three mismatches, **all confirmed by eye as elided-noun expansions**.
  *contueri* → "to contuit" exercised once and load-bearing (reply 8, *ad contuendam lucem*).
  ⚠ ***vacatio*/*quies* STILL UNTESTED, now for a FOURTH consecutive chunk** — *fine quietante*,
  *quietativi*, *quiescat* all occur, the NOUN does not, and *vacatio*/*vacare* are absent from the work.
  **Four chunks with the *quiet-* family present and the noun absent is the strongest negative result the
  question has; it carries forward untested for a second work.**
- **★ REGISTER: the Sentences key-terminology and scholastic-formulae tables govern** — this
  is the genre they were written for. Both *septem donis* rulings continue to bind.
  ⚠ ***intellectus*/*intelligentia* is under MAXIMUM pressure here** — the work is about
  knowing, *intellectus divinus* and *intellectus humanus* stand in one argument on p. 3 ¶ 8,
  and q4 is the illumination question. Expect the ratified narrow exception (a fixed
  philosophical doctrine the rule would misname) to be reached for; **it is narrow — the
  *praeceptis* c2 Averroist case is the only instance the corpus has ratified.**
  ⛔ ***vacatio*/*quies* CANNOT BE TESTED HERE, and it was measured at the pilot so no chunk
  has to re-ask it:** *vacatio*/*vacare*/*vacat* occur **zero** times on the band; *quies*
  returns two hits, **both the verb *quiescat***, not the noun. **The question carries
  forward untested for a second work.** ⚠ The *quietans*/*quietativus*/*quietatio* family
  that IS present (~7 occurrences) is a different word and is **not** a datum on it.

### MYSTERIO TRINITATIS — mini-pilot conventions (frozen 2026-09-05; evidence in `manual-review/mysterio-trinitatis-pilot-scouting.md`)

*Quaestiones disputatae de mysterio Trinitatis*, work 3, book id 9, slug
`mysterio-trinitatis`, id prefix **`bon-qmt-`**. **The second *quaestio disputata*.** English
title: **"Disputed Questions on the Mystery of the Trinity."**
**NO half-title leaf** (p. 1's covers all three QD — the work-2 prediction, confirmed) ·
**p. 44 MEASURED BLANK (0.0007 %)** · **body opens p. 45** on a `QUAESTIONES DISPUTATAE /
DE MYSTERIO TRINITATIS` display heading + ornamental rule · **work ends p. 115, NO colophon**
(the genre's no-`EXPLICIUNT` close, as predicted) · **p. 116 blank** — ⚠ it measures **0.1333 %**,
far above p. 44's, and **the excess is the scan's dark gutter edge, identified by READING the
plate**; a blankness number is a screen, the plate is the evidence.
**Body extent pp. 45–115 = 71 printed pages.** Raw band **L16037 → L26475** (~147 lines/page).

- **FIFTEEN CHUNKS, ONE PER ARTICULUS: `bon-qmt-q{1..7}-a{1,2}` + `bon-qmt-q8`**,
  `division: <quaestio 1–8>`, `articulus: <1|2>`, `type: quaestio`. **Eight quaestiones,
  fourteen articuli, Q. VIII undivided** — volume index and a header grep over the band agree
  exactly. ⭐⭐ **The unit was settled by QUARACCHI'S OWN INTERNAL CROSS-REFERENCES: of 27
  `supra`/`infra q. N.` references inside the work, 26 carry `a. N.`** (the single bare one is
  `infra q. 7.`), plus two intra-question `supra a. N`. **Splitting on the quaestio would break
  the citation match at 26 sites in this work alone.** ★ The frozen anchor test was still run
  and returned nothing (below) — which is what freed the decision to rest on the citations, a
  *stronger* warrant than an anchor, not a weaker one.
- **⛔ NO APPARATUS ANCHOR ON ANY DIVISION HEADING — the FOURTH work running.** Read at 2.2× on
  p. 45: nothing after `QUAESTIO I.`, nothing after `ARTICULUS I.`, **and both italic subtitles
  unanchored.** The Hexaemeron's `COLLATIO I.`¹ stays the only anchored heading in Vol V.
  ✅ **Re-confirmed on p. 59 (`QUAESTIO II.` + `ARTICULUS I.`) and p. 63 (`ARTICULUS II.`), 2026-09-06.**
  ⚠ **The headings are set FULL MEASURE across both columns** and the column text resumes below
  them, so they must be read from a **full-width crop**, never from the L/R `colcrop` bands — a
  band read returns half a heading and no anchor either way.
- **⛔ NO scholia · NO `SUMMARIUM` · NO `EXPLICIUNT`** — grep zero for all three over the band.
  The reportatio conventions still do not port; the Sentences quaestio conventions do, entire.
- **▶ THE WORK-LEVEL PROEMIUM FOLDS INTO `bon-qmt-q1-a1`.** p. 45 carries seven lines between
  the display heading and `QUAESTIO I.` (*Volentes circa mysterium Trinitatis aliquid indagare…*
  plus the two *praeambula*, which are q. 1's two articulus subtitles). **Unanchored.** It folds
  under the frozen short-opener rule; a `division: 0` prologus chunk was **rejected** — the
  Breviloquium prologue is 8 pp in six cited sections, this is seven lines nothing cites.
  ⚠ *De perfectione evangelica* opens the same way (L26479) — **a prediction to check on p. 117,
  not a rule already made.**
  ⚠⚠ **CORRECTED 2026-09-06 by `bon-qmt-q2-a1`: "unanchored" is true of p. 45's proemium and is
  NOT a property of this work's short openers.** Q. II's opener on p. 59 carries **n. 1**, the long
  editorial note on the seven questions. The folding rule is unaffected — it turns on length and on
  nothing citing the passage — but **the anchor must be looked for at every opener, and the working
  expectation is now that it is THERE.**
- **⚠ A chunk that opens an articulus I also carries its QUAESTIO heading** (both stand on
  consecutive lines, each with an italic subtitle).
- **Index-derived spans, EVERY END PROVISIONAL** (an index span's last page is the next unit's
  heading page and that leaf may or may not be shared): q1-a1 **45–51** · q1-a2 **51–58** ·
  q2-a1 **59–63** · q2-a2 **63–67** · q3-a1 **68–73** · q3-a2 **73–78** · q4-a1 **79–84** ·
  q4-a2 **84–85** · q5-a1 **86–93** · q5-a2 **93–96** · q6-a1 **97–102** · q6-a2 **102–105** *(measured **102–106**)* ·
  q7-a1 **106–109** *(measured **106–109**, shared both ends)* · q7-a2 **109–111** *(measured **109–112**, shared both ends)* · q8 **112–115** *(measured **112–115**; end fixed from p. 117's heading)*. Headers at raw L16054/16058 · 17009 ·
  18089/18107 · 18701 · 19462/19477 · 20251 · 21029/21063 · 21831 · 22322/22336 · 23105 ·
  23648/23685 · 24533 · 25101/25119 · 25571 · 26000.
  ⚠⚠ **AND THE INDEX'S LAST PAGE IS NOT THE UNIT'S LAST PAGE — MEASURED 2026-09-06 at q2-a2.**
  The index gives `q2-a2 63–67` and `q3-a1 68–73`; **q2-a2 in fact runs to p. 68**, whose first
  fifth carries replies 18–20 before `QUAESTIO III.` stands full measure on the same leaf. The
  index's last page is the page on which the NEXT unit's heading falls, which says nothing about
  where the previous unit ends. **A span wrong by one leaf silently loses a page of body AND its
  share of a footer register, and the chunk still parses clean.** Re-derive the END of every span
  on the plate; the raw band is the reliable half of the prediction, the page range is not.
  ⭐ **BOUNDARY 1 (p. 51) MEASURED: it FORWARDS, split 5/1.** Art. I's replies 9–13 fill both
  columns to ~72 %, then `ARTICULUS II.` stands full-measure mid-leaf and Art. II's opening plus
  arg. 1 begin on the same leaf; n. 6 answers Art. II's *Matthaei ultimo*⁶.
  ⭐ **BOUNDARY 2 (p. 58) MEASURED: it does NOT forward — the only LEAF EDGE so far.** Art. II closes
  two-fifths down p. 58's right column, the rest of the leaf is white, and `QUAESTIO II.` opens on
  p. 59 (raw L18089); `q1-a2` owns all seven of p. 58, `q2-a1` all five of p. 59, nothing inherited.
  ⭐ **BOUNDARY 5 (p. 73) MEASURED: it FORWARDS, split 4/2** — nn. 1–4 are `q3-a1`'s (n. 1 anchors at
  the leaf's FIRST WORD), nn. 5–6 forward to `q3-a2`, and n. 2 runs over the gutter. ★ **The span end
  was fixed on the plate BEFORE the plates were pulled, per the order `q2-a2` left, and the index was
  right this time — being right is not the same as being known to be right.**
  ⭐ **BOUNDARY 3 (p. 63) MEASURED: it FORWARDS, split 2/8.** ⭐ **BOUNDARY 4 (p. 68) MEASURED: it
  FORWARDS, split 1/4** — n. 1 is `q2-a2`'s, nn. 2–5 forward to `q3-a1`, and n. 5 (Avicenna/Algazel)
  runs over the gutter into `q3-a1`'s ledger line. **The split was taken by BODY ANCHOR, not by block
  position** — p. 68's whole left footer block sits under Quaestio III's opening columns.
  ⭐⭐ **BOUNDARY 6 (p. 78) MEASURED: it FORWARDS IN THE BODY ONLY, split 4/0.** `QUAESTIO IV.`, its
  subtitle and the two-column opener stand on p. 78 and belong to `q4-a1`; **all four of that leaf's
  register entries stay with `q3-a2`**, because the opener is unanchored and all four notes pair with
  replies 10, 13, 14 and 16. ⚠ **The index shape here was the dangerous one** — `q3-a2 73–78` against
  `q4-a1 79–84`, non-overlapping, which is exactly the shape that was WRONG at `q2-a2` — and it is
  right only because p. 78 was extracted alone and read before the rest of the span was pulled.
  ⭐⭐ **BOUNDARY 7 (p. 84) MEASURED: it FORWARDS, split 1/6.** Art. I closes **five lines into the
  right column**; `ARTICULUS II.` then stands full measure and Art. II fills the leaf. Only **n. 1**
  of the leaf's seven entries is `q4-a1`'s — and ⭐ **n. 1 is the FIRST entry of the LEFT footer
  block while its anchor is in the RIGHT body column**, the sharpest demonstration yet of why the
  split is taken by anchor and never by block position.
  ⭐⭐ **BOUNDARY 8 (p. 87) MEASURED: it FORWARDS, split 3/2 BY ANCHOR against 1/4 BY BLOCK.** Art. II
  closes *— Et ex his patet solutio ad totum.* two-fifths down p. 87's RIGHT column; `QUAESTIO V.` then
  stands full measure and Q. V's opener, *praeambula*, `ARTICULUS I.` and first arguments fill the leaf.
  nn. 1–3 are `q4-a2`'s, nn. 4–5 forward — **and the left footer block holds n. 1 ALONE**, so block and
  anchor divide differently on the same leaf for the third time in this work. ⭐ **n. 3 is the cleanest
  anchor confirmation the work has produced: it is `B E regula`, a variant whose own lemma IS the anchor
  word** (reply 10's *declinandi a via*³ *veritatis*). **A variant note tells you where its anchor is.**
  ⭐⭐ **BOUNDARY 9 (p. 93) MEASURED: it does NOT forward — the work's SECOND LEAF EDGE.** Art. I fills
  p. 92 to the **foot of both columns**, closing *— Et per hoc patet responsio ad praehabitam quaestionem.*,
  and `ARTICULUS II.` stands at the **very head of p. 93**, whose register opens numbered and indented at
  n. 1; `q5-a1` owns all six of p. 92's entries and **forwards NOTHING, body or register.** ⚠⚠ **The index
  line `q5-a1 86–93` is wrong at BOTH ENDS** — `q4-a2` measured its first page wrong by two leaves and
  `q5-a1` measures its last wrong by one — **the first index line in the work to fail on both sides.**
  ⭐ The raw band was exact a second time: `L22322 → L23104` ends at the article's last word and
  `ARTICULUS II.` opens at L23106. ⛔ **The page range is the unreliable half of an index line and the
  raw band is the reliable half; that is now attested at both ends of ONE line.**
  ⛔ **The other FIVE boundaries are UNMEASURED — re-ask the p. 498 rule on the plate at each.** Work 2
  answered "yes" five times and "no" once, and no two of its six splits were alike; this work is
  **7 forwarding / 2 leaf edges**, with split ratios 5/1, 2/8, 1/4, 4/2, 4/0, 1/6 and 3/2 — **seven shapes
  in nine boundaries. The ratio carries no rule.**
  ★★ **A LEAF-EDGE SEAM IS THE DANGEROUS CLASS, AND BEING MEASURED IS WHAT MAKES IT SAFE**
  (shakedown gate, 2026-09-06): p. 58 is the exact shape the index gets wrong, and it is right here
  only because `q1-a2` put the p. 498 rule to the plate rather than to the index.
- **⛔⛔⛔ THE INDEX'S *FIRST* PAGE CAN BE WRONG TOO, NOT ONLY ITS DERIVED LAST (`q4-a2`, 2026-09-06).**
  The banked span `q4-a2 84–85` is wrong by **TWO leaves**: Art. II runs to p. 87. ⚠⚠ **And the mechanism
  is NOT `q2-a2`'s.** `q2-a2` failed because an index span's last page is the *next* unit's heading page —
  a failure of derivation. Here **Quaracchi's own printed number is wrong**: the volume index (printed
  p. 582, PDF 657; read at 8× on the plate, not from the raw) gives `Art. I. Utrum divinum esse sit
  aeternum … 86` for Quaestio V, and **Quaestio V opens on 87**. The leaves run 84·85·86·87 with every
  numeral surviving and Art. II's text continuous across all four. ⭐ **The raw band was exact where the
  page numbers were not** — the banked `L21831 → L22321` ends at the article's last word, and
  `QUAESTIO V.` opens at L22322. ▶ **`q5-a1` therefore opens on 87, not 86, and its index end of 93 is
  doubly untrustworthy.** ⛔ **NEITHER NUMBER IN AN INDEX LINE IS EVIDENCE. The raw band is.** ★ The
  standing order (extract the span's last leaf ALONE and read it first) has now paid a FIFTH time and
  this is the first miss of two leaves rather than one.
- **⚠⚠ A RULING CARRIED IN FROM ANOTHER WORK IS TRACKED BY THE CHUNKS THAT DON'T MEET IT AND DROPPED BY
  THE ONE THAT DOES (`q4-a2` on `q3-a2` and `q4-a1`, 2026-09-06).** Ruling 5 — *in the apparatus,
  `fundam. N` is RETAINED as `fundamentum N` / `fundamenta N`* — was ratified at the *scientia Christi*
  work-close gate. Four chunks of this work with **no** `fundam.` site each wrote *"Ruling 5 is not
  reached"* into their Notes. **The two chunks that actually met the site — `q3-a2` pp. 75 n. 5 and
  77 n. 5, `q4-a1` p. 79 n. 11 — Englished it as "foundation N" and dropped the tracking line.** All
  three repaired at `q4-a2`. ⛔ **A line asserting a ruling was NOT exercised is cheap when true and is
  silently omitted by exactly the chunk that has to obey it.** ▶ **Turn it round: a chunk that MEETS a
  reserved site must say so in its Notes and quote its own rendering.** Expect this failure for every
  cross-work ruling, not just this one.
- **⚠ A PUNCTUATION MARK THAT MAKES THE SENTENCE UNGRAMMATICAL IS A ZOOM PROBLEM, NOT A DEFECT
  (`q4-a2` p. 86, 2026-09-06).** Reply 7 reads *…cum duae tantum sint origines***.** *distinctae et
  distinctivae…* at ⅓ scale and in a 1.7× column band, and **the raw agrees** (`origines. distinctae`).
  At **7×** the mark carries a descending tail identical to the comma after *essentia* two lines above:
  it is a **comma** and the sentence is unbroken. ⛔ Same lesson as `q3-a2`'s `Ethic.`/`Ethic:` — **the
  raw and a mid-zoom plate read agreeing are ONE witness read twice**, because the OCR is reading the
  same ink at the same resolution.
- **⚠⚠ THE SCAN CLIPS THE GUTTER-SIDE MARGINALIA ON SOME LEAVES (found `q3-a1`, 2026-09-06; ⛔ SCOPED
  BY `q3-a2` AND AGAIN BY `q4-a1` (79–84 clean) THE SAME DAY — it happens on leaves 69–73 and NOT on 73–78, where full-image-width strips
  of both margins of all six leaves show every gloss complete. It is a property of particular leaves,
  not of the work. Check it on every leaf; the failure mode is silent).** Quaracchi sets a marginal gloss outside each column: the
  wide outer margin for one, the narrow gutter-side margin for the other. **The narrow one is cut by the
  edge of the scanned image.** On rectos it costs one letter (`[A]d oppositum.` · `[A]pplicatio.` ·
  `[C]orollarium.`); on p. 70 **eight right-hand glosses lose their line-ends** and three lose more than
  a letter. ⭐ **The `bon-brev-p7-c7` test governs — restore only what is determinate from matter printed
  on the same page** — and it must be applied strictly: on p. 70 six glosses were restored (each either
  a standing form this work uses elsewhere, or a word-for-word summary of the sentence it stands against)
  and **two were deliberately left incomplete**, because the body beside them makes a guess easy and
  that is precisely the reason to refuse it. ⚠⚠ **CROP TO THE FULL IMAGE WIDTH when you check.** A crop
  that stops even 40 px short of the edge produces the identical symptom and will make you record a
  clipping that is your own.
- **⚠⚠ A THIRD DEFECT CLASS: AN INK SMEAR — ink ADDED, not lost (found `q3-a1` p. 71, 2026-09-06).**
  The shakedown gate's two-part rule covers *missing* letters. **A smear is neither branch.** A heavy
  stroke lay across two lines of p. 71's left register, and the raw returned garbage at exactly those
  two places. **The type is present under the ink, not absent from the page**, so **nothing is bracketed
  and nothing is reproduced as a gap** — the letters are read through the ink where they can be, and
  where they cannot, **the reading is taken from the target the note cites, not from the type.**
  ⭐ The gate's diagnostic still works, read the other way: **the neighbours are DARKER than their line,
  not lighter.** ⭐⭐ **And a digit no eye can read is still recoverable:** p. 71 n. 1's `d. 27. p. I. q. 3`
  had its final digit blotted out entirely, and `q. 3` was fixed because it is **the only one of d. 27
  p. I's four questions that contains *quo est* at all** (five hits against zero, zero, zero); the same
  note's `d. 23` overturned the raw's `d. 33` because **I. Sent. d. 23. a. 1. q. 3** is the
  *essentia/subsistentia* question and carries *quo est* nine times.
- **⭐ A FOURTH ATTESTATION OF THE COMPOSITOR'S-BLANK CLASS, AND THE FIRST WITH TWO IN ONE PARAGRAPH
  (`q3-a2` p. 78, 2026-09-06).** Reply 16 prints *…sed relati〈blank〉Unde dici potest, vel quod ratio
  illa non con〈blank〉aut quod propositio illa…*, where the sense plainly wants *relativa.* and
  *concludit,*. **Neither is supplied.** ⭐ **The ratified rule was applied by MEASUREMENT, not by
  eye**, and that is the transferable part: the letters flanking each blank run to a minimum grey of
  **13–36** with the same dark fraction as their line's opening words — full strength on both sides,
  so the first branch governs and the gap is reproduced. Three checks ruled out the alternatives:
  the lines above and below run unbroken through the same pixel column (not a stain, a paper repair
  or a scanner artefact); the paper inside the blanks measures **min 141 and min 228** against a text
  minimum of 13 (no ghost of a failed impression); and the raw shows the same two gaps. English
  carries `[*sic*]` at each, on the p. 59 *eandem* precedent.
- **⛔ A RAW MARKER GLYPH IS NOT EVIDENCE OF AN ANCHOR (`q3-a2` p. 77, 2026-09-06).** The raw prints a
  marker after *…a sua proprietate personali* and reply 4 in fact carries none; trusting it pushed
  every later anchor on the leaf down one and produced a **seventh anchor on a six-note leaf**, which
  `check-vol5-apparatus.py` refused as *anchored but undefined*. ⭐⭐ **The correction was then
  confirmed from the TARGETS rather than from the type**, and this is the cleanest such confirmation
  the work has produced: `I. Sent. d. 19. p. II` has four questions dividing the ground exactly —
  **q. 2 *Utrum sit ponere totum universale*** (n. 1 → reply 3, on *commune*/*universale*), **q. 1
  *Utrum in divinis sit ponere totum integrale*** (n. 3 → reply 6, on part and whole) — and n. 3's own
  closing *Ibid. q. 4. insinuatur solutio seq.* points at **q. 4 *Utrum in divinis sit differentia
  secundum numerum*, which is reply 7, the very next reply.** ⚠ Its companion, from the same chunk's
  p. 74 n. 2: the raw's `Ethic:` and a 3× plate read agreeing are **one witness read twice**, not two
  — at 22× the mark is a baseline point plus a wedge-shaped blot, and the note reads `Ethic.`
- **⛔⛔ A RUNOVER LEDGER LINE READING `-` IS AN ASSERTION NOTHING RE-DERIVES (`q4-a1` on `q3-a2`, 2026-09-06).**
  `bon-qmt-q3-a2` recorded p. 78 as forwarding no runover and stated it positively — *zero runovers,
  neither gutter-crossing nor page-crossing*. **p. 78 n. 4 in fact runs over onto p. 79**, where the
  footer opens with an unnumbered, **flush-left** paragraph before n. 1 (*Distinctio opponitur
  identitati…*), continuing n. 4's own subject and present in the raw as well. Repaired in place; the
  ledger line went from `-` to `p.78 n.4:page`. ⛔ **`check-vol5-census.py` checks that every chunk
  APPEARS in the ledger, never that a negative is true**, so a false negative survives every audit.
  ▶ **THE ONLY THING THAT CATCHES ONE IS THE NEXT CHUNK READING THE INCOMING LEAF'S REGISTER FROM THE
  TOP, BEFORE ITS FIRST NUMERAL. Do it on every leaf.** The typographic signature is decisive: a
  runover's first line is set **flush left**, where every numbered entry is indented under a superscript.
- **⭐⭐ WHEN A HIGH-ZOOM PLATE READ RETURNS A NON-WORD, MEASURE THE INK BEFORE BELIEVING IT
  (`q4-a1` p. 79 n. 7, 2026-09-06). Corpus-general.** The note ends *Augustini* **sementia** at 12×,
  and the raw independently gave *seinentia*; neither is a Latin word. **Measurement settled it**: the
  word runs to a minimum grey of **58** with dark fraction **0.040**, against **6 / 0.109** for
  *Augustini* immediately before it and **2 / 0.106** for *nota 5.* on the same line — the ratified
  rule's **second branch**, *the type was set and this copy failed to take it*. A contrast-stretched
  read at 14× then shows a **t whose stem and ascender are present and whose crossbar is not**: the
  word is ***sententia***. ⭐ **Transcribed plain, NOT bracketed** — the precedent restorations
  (*rebu[s]*, *plura[lit]as*) bracket letters that are *absent*, and here the letter is present minus
  one stroke; the disclosure goes in the chunk's Notes instead. ⛔ **A dropped crossbar turns `nt` into
  `m` and hands you a plausible string no dictionary contains.**
- **⚠ THE DIGIT-MULTISET CHECK HAS A FALSE-POSITIVE CLASS: SPELLED-OUT CHAPTER NUMBERS (`q4-a1`, 2026-09-06).**
  Quaracchi writes *tertio Regum octavo*, *Sapientiae undecimo*, *Isaiae quadragesimo*; the house form
  set at `q1-a2` (*Genesis, chapter 18*) renders these with numerals, so the English section carries
  digits the Latin does not and the multiset disagrees **for a reason that has nothing to do with page
  markers**. ▶ **Compare the `<!-- page N -->` markers DIRECTLY — same list, same order, each at a word
  boundary in both languages. The multiset is a SCREEN, not the test.**
- **⚠ THE MARGINALIA-CLIPPING CHECK IS SYMMETRICAL, AND THE FALSE POSITIVE IS AS EASY AS THE FALSE
  NEGATIVE (`q4-a1`, 2026-09-06).** At ⅓ scale p. 79's `Fundamenta.` appeared to have its `F` cut by
  the image edge, and a column-crop read agreed; **at 9× on a full-image-width strip the `F` is intact
  with ~60 px of clean paper before the scan's dark gutter band.** A dark edge band beside a gloss
  reads as a clipped letter at low magnification. ▶ **Only a full-width strip read at high
  magnification decides it, in either direction.**
- **⚠ FIVE OF SIX PAGE BREAKS ON A SPAN CAN FALL MID-WORD.** Set the `<!-- page N -->` marker **at the
  word boundary immediately before the split word**, so the word is carried whole into the new page, and
  mark **both languages at the same place**. Splitting a word across the marker parses and passes every
  audit, and leaves a fragment either side of a comment that a later reader cannot tell from a typo.
  ★ The cheap check that catches a mismatch: **the digit multiset of the Latin section and of the English
  section must be identical** once `[^pNN-N]` labels are stripped — a page marker present in one language
  and not the other shows up there immediately.
- **⛔ p. 51 n. 1 PRINTS WITHOUT ITS NUMERAL, and the plate and the raw agree.** The register's
  first entry (`Cfr. III. Sent. d. 23. a. 1. q. 4.`) is indented like any entry and carries no
  superscript at 3×; the raw likewise gives it no marker glyph where all five others have one.
  **The anchor exists** — p. 51's opening sentence ends *…consideranti apparet*¹ (raw L16909).
  ⚠ **The leaf carries six entries, nn. 1–6; do not renumber the register, and do not assume an
  unnumbered entry is a runover from the previous page** — that hypothesis was tried here and
  killed by finding the body anchor. This is the inverse of the digit class the last two works
  fought (glyph misread) and it is caught the same way: **pair every footer entry with a body
  anchor, never read the register alone.**
- **⚠ THE RUNNING HEAD NAMES THE UNIT THAT *OPENS* ON THE LEAF, NOT THE ONE THAT FILLS IT.**
  p. 51's reads `…QUAEST. I. ART. II.` over three-quarters of a leaf of **Art. I**. Verso heads
  are the flat `QUAESTIONES DISPUTATAE`. **Never derive ownership from a running head** — and it
  matters more here than anywhere, since `ART. N` appears nowhere else outside the headings.
- **Page map: 49 surviving numerals over 71 leaves, strictly monotonic, ZERO disagreements** — no
  repeat of work 2's p. 35 → `33`. ⚠ **It is a PREDICTION table**; every chunk fixes its own
  pages on the plate. Full list in the scouting doc.
- **Apparatus density:** p. 45 = **6** (n. 4 runs over the gutter), p. 51 = **6**. ~7/page × 71 pp
  ≈ **500 for the work** — a PLANNING figure only, of the kind work 2's p. 43 n. 3 punished.
  ⭐ p. 45 n. 1 is *Similis quaestio solvitur I. Sent. d. 8. p. I. a. 1. q. 2.* — **an outbound
  citation into our own deployed Vol I on the work's first leaf.**
- **Gutter, p. 45: ADOPT 1159.** `colcrop.py vol5 45` gives **1129 on a 1 px run** — the
  work-opening failure at its purest (display heading, proemium and two heading stacks all cross
  the gutter). Body rows 0.53–0.82 give six windows at **1159–1160 on 62–65 px runs** against six
  at 1133/12 px; band **1128–1189 (62 px)**, centre-rule island **1155–1161** (peak 614).
  ⚠ Work 2's p. 3 adopted **1130** on a leaf of the same kind — 29 px away. **Measure every leaf.**
- **REGISTER — measured at the pilot, so no chunk has to re-ask the census:**
  1. ***intellect-* occurs 96 times and `intellectus agens`/`possibilis` occur ZERO times.**
     ⭐⭐ **The ratified narrow exception is UNREACHABLE in this work**, so all 96 go to
     **understanding** and **any bare English "intellect" in a built chunk is a defect by
     construction** — work 2's mechanical control, with a cleaner denominator.
  2. ***lux* 26 / *lumen* 15 — ruling 2 is LIVE**; the translator's note is needed again.
     ⚠ **The Ps. 35:10 exemption is UNREACHED**: *In lumine tuo videbimus lumen* does not occur.
     The psalm IS quoted — p. 115's last note gives Ps. 35:10 *Apud te est fons vitae* — **a
     different clause carrying no *lumen*. The exemption is scoped to the WORDING, not the verse
     number.**
  3. **`contuit-` occurs ZERO times — ruling 3 is absent, not broken.**
  4. ⭐⭐⭐ ***vacatio*/*quies* IS FINALLY TESTABLE, and the decisive site is known.** Open since
     `bon-praec-c4` and closed as *untestable* on work 2, the question meets both families here:
     the noun *quietis* twice in **`q5-a2`** (raw L23636, L23645) and *vacando*/*vacabimus* in
     **`q7-a2`** (raw L25824, L25900) — **and L25824 holds both in one clause**: *non **quiescit**
     nisi in summe amabili **vacando***. ⛔⛔ **CORRECTED 2026-09-07 BY `q5-a2` ON THE PLATE: L23636 IS
     NOT THE NOUN.** It is *…silentium **quietis-***, the first half of ***quietissimum*** broken across
     a line by Quaracchi's own hyphenation. **A stem census over two-column OCR counts line-broken
     half-words as hits, and the failure is silent because the fragment is a real Latin string** — the
     same class as the near-miss below, caught by the opposite error. `q5-a2` therefore holds **ONE**
     noun site, **L23645** (*in libertatem supercaelestis quietis plenius elevetur*), **ruled → "rest"**,
     with *quietissimum* kept adjectival → "most quiet". ▶ **That settles the *quies* side and NOT the
     pair; the families meet only at `q7-a2` L25824, which is now the sole deciding site.**
     ⚠ **DO NOT SETTLE IT AT THE PILOT.** It is settled in
     `q5-a2` and `q7-a2` with the plate in view; **the pilot's job was to establish that it CAN be
     settled and where**, so the chunk that meets it knows it is the deciding chunk. **A pilot's
     term census is a MAP, not a ruling.**
     ⚠⚠ **The near-miss, worth more than the finding:** the first census ran
     `vacatio|vacare|vacat` and returned **zero** — it misses *vacando* and *vacabimus*, which are
     the only two sites in the work, and the question would have closed "untestable" a third time
     on a pattern bug. **Run a stem census on the STEM (`vaca`), never on a list of inflections**,
     and when a search comes back empty while the text is plainly doing the thing, **the search is
     wrong.**
     ⛔⛔ **MET AT `q7-a2` (2026-09-15) — AND THE SITE IS TEXTUALLY INSECURE.** p. 111 prints the clause as banked, but
     its note n. 1 argues about the word: *D potius legi deberet **vetando**. Fortasse originale habuit **amabili et
     amativo**…* — the one witness reads rather *vetando*, and the editors suspect the original lacked the gerund. The
     `bon-praec-c4` pair was **APPLIED, not ratified** (*quiescit* → "rest", *vacando* → "keeping leisure", Augustine's
     *vacabimus* → "we shall keep leisure"); the English keeps the families apart, but **a distinction confirmed at a
     site whose word the editors doubt is weak evidence. The work-close gate (Wilson) decides whether to ratify.**
     ⚠⚠ **SUPERSEDED THE SAME DAY (Wilson): *vacatio*/*vacare* is now CONTEXTUAL under the dikaisune rule, with a
     translator's note — see § PERFECTIONE EVANGELICA. What survives below is the NEGATIVE half: never "rest".**
     ✅✅ **RATIFIED (Wilson, 2026-09-15, at the work-close gate): *vacatio*/*vacare* → "leisure" / "to keep leisure" against
     *quies*/*requies* → "rest" is now the CORPUS RULE**, closing the question open since `bon-praec-c4`. Ratified knowing the one
     meeting site is textually insecure; no text edit was needed anywhere.
     ▶ **A pilot's "deciding site" is a MAP entry until its apparatus has been read — a note can argue the word away.**
- ★★ **FAILING IMPRESSION vs COMPOSITOR'S BLANK — a two-part rule, RATIFIED (Wilson, 2026-09-06 at
  the shakedown gate). Corpus-general, not this work's.** When letters are missing from a printed
  line, **locate the defect by the FLANKING letters, not by the gap**:
  · flanking letters at **full strength** on either side = the forme never carried the letters
  (dropped or broken type) → **reproduce the gap and NEVER fill it** (p. 58 n. 6's blank inside a
  Vulgate quotation; p. 59's *ean-dem* in body text);
  · flanking letters **lighter than the rest of their own line**, sloping off and recovering across a
  few characters = the type was set and **this copy** failed to take it → **restore in square
  brackets, disclosed, where the reading is determinate from evidence on the same page**
  (`q2-a2`'s *rebu[s], si[mili]a* · *plura[lit]as* · *excl[ud]it*).
  ⚠ **Determinacy is the limit of the restoration:** the em-dash that failed to print before
  `tom. III.` on p. 63 was correctly NOT supplied, because only house usage would supply it. Restore
  what the surviving traces plus a same-page control decide; reproduce everything else.
  ⛔ **This class is NOT new — `bon-brev-p7-c7` p. 291 n. 7 (deployed) ruled it first**, restoring
  `sit plenu[m]`, `[M]ulti codd.`, `[origin]alis` on the same reasoning: *a defect in the photograph
  is not a defect in Quaracchi.* **Before naming a defect class new, sweep the corpus for it.**
- **Marginalia DENSE, one per argument or reply** (p. 45: `Triplex via.`, `Via prima.`,
  `Fundamenta.`; p. 51: `Certitudo duplex.`, `Notandum.` ×3, `Tres gradus in notitia.`,
  `De ratione meritorii in fide Dei.`, `De debito credendi.`, `Fundamenta.`) — trimmed from the
  body, transcribed to the `## Notes` Marginalia list in body order, per the standing convention.
- **Registry:** add `mysterio-trinitatis` to `WORKS` (book 9, tome 5, `divisionLabel:
  "Quaestiones"`) **and a NEW branch in `buildWorkChunkTitle`, because this is the first Vol V
  work whose chunk is finer than its division** — return **`Quaest. N, Art. M`** when
  `meta.articulus` is present and **`Quaest. N`** when it is not (Q. VIII). Leave the
  `scientia-christi` branch alone. **Ordering inside a division already works**: `build-content.mjs`
  sorts on `articulus` ahead of `section`/`capitulum`. Divisions go in ONE AT A TIME as each chunk
  lands, subtitle verified word for word on the plate.
- **Cadence: TWO gates.** **Shakedown at the close of q. 2 (p. 68 — measured, NOT p. 67; four chunks / 24 printed pp.)**
  — trigger 3's 15–25 pp seam; and the **work-close gate at p. 115** — trigger 2, unconditional.
  Trigger 1 (~100 pp) does not fire inside the work. ⚠ **Carry in from work 2's gate:** *a prior
  gate's false-positive list is not a filter for the next work's*, and **`build-citations.py` does
  not update the site — run `python3.11 tools/build-index-json.py` after any ledger rebuild,
  before building the site.**
- **⛔ Plates per articulus, never in bulk**, and they are deleted at each gate's pass 4 —
  **re-extract before any plate work.** Extracted at the pilot: 44, 45, 51, 115, 116.
- **✅ `bon-qmt-q1-a1` IS BUILT (pp. 45–51, 54 entries, zero `[?]`, 2026-09-05)** — the work's first
  chunk, carrying the display heading, the proemium and both headings. Twenty-nine affirmative
  arguments in three *viae*, a fourteen-argument opposing series in two runs, `CONCLUSIO`,
  `Respondeo`, fourteen replies in twelve paragraphs (`1. 2. 3.` combined, preserved). Registry
  division 1 + the new `buildWorkChunkTitle` branch went in with it. **Boundary 1 (p. 51)
  re-derived: FORWARDS, split 5/1; n. 6 forwarded to `q1-a2`.** Five things it settles:
  **(a) ⭐⭐ THE PLATE CAN BE READ WRONG WHERE THE RAW IS RIGHT, AND THE FIX IS A SAME-LINE CONTROL.**
  p. 46 n. 7 sets a true `4` (*text. 47. (c. 4.)*) four words from a true `1` (*I. de Trin. c. 1. n. 1.*):
  **at 1.6× the plate-read gave `c. 4. n. 4.` and the RAW was right**; at 4.2× the `4`s show a closed
  bowl with a crossbar, the `1`s a bare upright with a top flag. Same correction at n. 8 (`tr. 1.`,
  not `tr. 4.`). ⚠ **The rule is not "the plate always wins" — it is "settle the digit at 5× against a
  control in the same line."** Second control: p. 51 n. 1's `d. 23. a. 1. q. 4.` **Nine raw-vs-plate
  defects in all**, the rest ordinary 3/5 and glyph-loss (`pag. 390`→**590**, `pag. 183`→**153**,
  `text. 3o.`→**35**, `nola H`→**nota 5**, `Psalm. I.S, I.`→**13, 1**).
  **(b) ⛔ THE OPPOSING SERIES IS A RUNNING ITALIC FORMULA, TWICE, NOT A DISPLAY HEADING** — p. 48's
  *Sed e contrario obiicitur…* with the marginale `Ad oppositum.`, and mid-column *Item, ostenditur,
  quod Deum esse sit verum dubitabile.* `bon-qsc-q4`'s shape in a second work. **Find it by content.**
  ⭐ **And the replies answer the OPPOSING side** — the *Respondeo* concedes the affirmative, so the
  fourteen replies dispose of the fourteen opposing arguments. **Never assume the pairing.**
  `CONCLUSIO.` printed correctly and **in-column**, not at full measure; the find-it-by-content rule
  is NOT retired at one chunk of fifteen.
  **(c) ⚠ TWO PRINTING DEFECTS RECORDED AS PRINTED, NOT COMPLETED:** p. 51 n. 1 carries **no numeral**
  (plate and raw agree; the anchor is in the body at *apparet*¹, so it IS n. 1 and the register is
  **not** renumbered, and it is **not** a runover from p. 50 — that hypothesis was tried and killed by
  finding the anchor); and **argument 21 prints without a period after its numeral** (`21 Nam
  Anselmus…`), on the `bon-praec-c2` `Duplex no-` precedent.
  **(d) ⚠ A REGISTER SITE CARRIED TO THE SHAKEDOWN GATE, NOT SETTLED: p. 50 n. 2's Psalm 4:7
  *Signatum est super nos lumen*** — a **second scripture site of the Ps. 35:10 class**, in a work
  where Ps. 35:10 itself is unreached. Ruling 2 was **followed, not suspended** (*lumen* → "lumen"),
  and the question handed on, because ruling 4's line — *a received English wording a reader will
  recognise* — is arguable here in a way it was not for the Dionysius clause. ⭐ Meanwhile
  *intellectus* → "understanding" at all ~30 sites with **zero bare "intellect"**, which in this work
  is mechanical: *intellectus agens*/*possibilis* occur nowhere in its 71 pages.
  **(e) MARGINALIA DENSITY BELONGS TO THE SOLUTION, and this is the sharpest split yet** — pp. 45–48
  carry **forty-three arguments and nine marginalia**, pp. 49–51 carry the *Respondeo* and replies and
  hold **twenty-seven**; **p. 46's entire left column is an empty margin.** Thirty-six in all.
  ⭐ Gutters: 45 **1159** · 46 **1385** · 47 **1139** · 48 **1438** · 49 **1208** · 50 **1384** ·
  51 **1182**; the default was rejected on p. 49 (2 px run) and p. 51 (39 px). Three gutter runovers
  (p. 45 n. 4, p. 47 n. 5, p. 49 n. 4), none page-crossing — ⚠ on p. 49 the `S. Bonav. — Tom. V.`
  signature line and the gathering signature `7` sit **between the runover's two halves** and are not
  apparatus. ⭐ The chunk is already a citation TARGET: **10 inbound backlinks**, two from the
  deployed *septem donis*.

- **✅ `bon-qmt-q4-a1` IS BUILT (pp. 78–84, 44 entries, zero `[?]`, 2026-09-06) — QUAESTIO IV IS OPENED.**
  Thirteen arguments that the divine *esse* is most infinite (marginale `Fundamenta.`), a **`Contra`
  series of fifteen** (marginale `Ad oppositum.`), `CONCLUSIO` in-column, a *Respondeo* whose whole
  work is a **double distinction** (*infinitum privative* / *negative*; *finis-terminus* /
  *finis-complementum*; under the first terminus *quantitas molis* / *quantitas virtutis*), and
  **fifteen replies**, which answer the **`Contra`** series — checked from the replies' own quoted
  lemmata, since `q3-a2`'s answered the *opening* series. Registry **division 4** went in with it,
  subtitle *Utrum trinitas stet cum summa infinitate* verified word for word on p. 78. **Boundary 7
  (p. 84) MEASURED: FORWARDS, split 1/6.** Five things it settles beyond the three conventions above:
  **(a) THE STANDING ORDER PAID A FOURTH TIME** — p. 84 extracted alone and read first; index span
  79–84 right. ⚠ The shape was *overlapping* this time, the safe-looking one, and that predicts nothing:
  `q3-a2` was right on a non-overlapping span and `q2-a2` wrong on one.
  **(b) ⭐ `colcrop.py`'s DEFAULT WAS RIGHT ON ALL SIX LEAVES — the first clean span in this work**
  (79 **1151** · 80 **1360** · 81 **1178** · 82 **1335** · 83 **1198**), ⚠⚠ **and p. 84 still needed the
  REGION treatment**: the five-line block above `ARTICULUS II.` gives **1351/63 px**, Art. II's region
  below it **1358/60 px**, and a window straddling the heading collapses to **5 px**. **A right default
  on five leaves is not a licence to skip the sixth.**
  **(c) ⚠ SIX RAW-VS-PLATE DEFECTS, ALL DIGITS, five of them the 1↔4 and 3↔5 pairs `q1-a1` isolated:**
  `ad i.`→**`ad 4.`** · `pag. 3C0`→**`360`** · `(p. 6.)`→**`(c. 6.)`** · `pag. 13`→**`15`** ·
  `pag. 288`→**`258`** · `a. 4.`→**`a. 1.`**, each settled at 5× or better **against a control in the
  same line**.
  **(d) ⭐ TWO NEAR-MISS MARKS, and the p. 78 one is load-bearing:** a raised mark before *ineffabili*
  (p. 79 arg. 5) and one after *trinitas* in **Quaestio IV's opener** (p. 78, the raw returns
  `trinitas]`). Neither has a seat in its register — p. 78's four entries are all `q3-a2`'s — **so the
  quaestio opener is UNANCHORED, against the working expectation `q2-a1` created.** ⛔ *A mark is not an
  anchor until the register has a seat for it*, and here the register's arithmetic is the whole proof.
  **(e) ⭐ `Aristot., V. Metaph. text 16.` prints with NO point after *text***, against *Metaph.* on the
  same line and `text. 15.`/`text. 12.` on p. 80 — third attestation of the missing-abbreviating-point
  class. ⭐ Also: **p. 80 n. 11 carries an editorial ARGUMENT, not a citation** — the *Respondeo*'s
  opening stretch was already printed at **tom. I, p. 769 n. 7** from **cod. M of Monte Cassino** as an
  additamentum, *ex quo novum arg. insinuatur pro genuitate huius quaestionis*, so the same words stand
  twice in the *Opera omnia* and this project has already published one of them. ⚠ ***quietatur* occurs
  in reply 7 and the *vacatio*/*quies* ruling is LEFT OPEN** — it is a verb; the reserved sites in
  `q5-a2`/`q7-a2` are the noun and the gerund. ⭐ Ten cross-references opened as controls, **all ten
  land**, three of them landing on the *premiss itself* rather than on a gloss (p. 79 n. 10 → `q3-a1`
  p. 72 n. 3 · p. 83 n. 3 → `q3-a2` p. 75 n. 8 · p. 81 n. 7 → `q3-a2` p. 75 n. 4), and **one of them is
  INTERNAL and closes inside this chunk** (p. 79 n. 7 → p. 81 n. 5, argument 7 wired to its own answer
  two pages later).

- **✅✅ `bon-qmt-q4-a2` IS BUILT (pp. 84–87, 24 entries, zero `[?]`, 2026-09-06) — QUAESTIO IV IS COMPLETE.**
  **Four printed pages, not the two the index promised.** Ten arguments that trinity and infinity are
  incompossible (marginale `Ad oppositum.`), a **`Cᴏɴᴛʀᴀ:` series of ten** in letter-spaced small caps
  in-column (marginale `Fundamenta.`), `CONCLUSIO` in-column, a *Respondeo* in **three declared moves**
  (`Ratio 1.` infinity as excess not defect · `Rursus` the singleness of paternity, filiation, procession ·
  `Postremo` gathering the six perfections), and **nine reply paragraphs for ten arguments** (5 and 6
  printed combined). Registry untouched — division 4 was already in. Five things it settles beyond the
  three conventions above:
  **(a) ⛔⛔ THE REPLIES ANSWER THE *OPENING* SERIES, AND THE TWO ARTICLES OF ONE QUESTION DISAGREE.**
  The *Respondeo* closes *Et ideo concedendae sunt rationes ad partem istam*, conceding the `Contra` side,
  and reply 1 quotes argument 1 word for word. `q4-a1`'s replies answered its `Contra` series. ⭐ **And the
  two marginalia have SWAPPED SIDES between the two articles** — `Fundamenta.` stood on `q4-a1`'s opening
  series and stands here on the `Contra`. **Find the series by content; the marginale names the side, and
  the side changes inside a single quaestio.**
  **(b) ⚠⚠ `colcrop.py`'s DEFAULT WAS WRONG ON ALL FOUR LEAVES, AND p. 86 IS THE WORST FAILURE IN THE
  WORK: 1297 against a true 1369, 72 px out.** The tell was the run WIDTH — **362 px**, six times the
  sound band, the same species of nonsense as a 5 px run. Direct profile: blank band **1338–1401 (64 px)**,
  midpoint 1369, centre rule inside it at 1368–1371 peaking at only **15**. Gutters: 84 **1358** (Art. II's
  region; 1351 above the heading) · 85 **1126** (default 1129 on a 45 px run; band 1097–1155, rule at
  1121–1128 peak **467**) · 86 **1369** · 87 **1168** (default failed outright at 1171/**3 px**, because
  `QUAESTIO V.` stands full measure mid-leaf; profiled by region, rows 0.06–0.43 give 1168 on 61 px with
  twenty windows agreeing).
  **(c) ⚠ FOUR RAW-VS-PLATE DEFECTS, ALL DIGITS:** `et i.`→**`et 4.`** · `fundam. I.`→**`fundam. 1.`** ·
  `pag. 36`→**`pag. 56`** · `d. 14. a. 2. q. I.`→**`q. 1.`** ⭐ **The third was settled by the TARGET:**
  p. 85 n. 8 and p. 84 n. 6 cite the same place for the same *duplex modus productionis*, and p. 84 n. 6
  prints *tom. I. pag. 56, nota 6* unambiguously — **Quaracchi's own doubled citation is a free control.**
  **(d) ⭐⭐ AN INTERNAL CROSS-REFERENCE CLOSES INSIDE THE CHUNK FOR THE SECOND TIME IN TWO CHUNKS:**
  p. 86 n. 5's *Cfr. supra pag. 84, nota 5* lands on p. 84 n. 5, **Hebr. 1, 3** — the very verse reply 4 is
  quoting (*splendor Patris*), and both ends are ours. Twenty-three citation records, **ZERO dangling,
  ZERO unresolvable, ZERO ambiguous.**
  **(e) ⭐ RULING 2 EXERCISED ON ONE SIDE ONLY, FOR THE FIRST TIME IN THE WORK:** *lux/lucis* **seven**
  sites, *lumen* **ZERO**, so all seven go to "light" and nothing is transliterated. **Record it, or a
  later reader finds seven bare "light"s and takes them for a lapse.** ⭐ *intellect-* **twenty-one**
  occurrences with **zero bare "intellect"** in the English — the heaviest such span in the work. ⛔
  *vacatio*/*quies* and *contuit-* absent; `q5-a2` and `q7-a2` remain the deciding chunks.
  ⭐ **ZERO runovers, gutter or page — and the negative was ESTABLISHED, not assumed**: the head of each
  incoming register (pp. 85, 86, 87) was read before its first numeral and each opens numbered and
  indented. **Marginalia 19, none clipped** (third scoping of the 69–73 clipping); the solution-heavy
  split is total again — twenty arguments carry **two** glosses, the *Respondeo* and replies **seventeen**.
  ⚠ **Raw grade moves inside the span: p. 85's body is BADLY degraded** (*gennanitas suniina* for
  *germanitas summa*) and was re-set from the plate; pp. 84, 86, 87 clean, footers clean throughout.

- **✅✅ `bon-qmt-q5-a1` IS BUILT (pp. 87–92, 35 entries, zero `[?]`, 2026-09-06) — QUAESTIO V IS OPENED.**
  Carries `QUAESTIO V.`, its subtitle, its opener, its two *praeambula* and `ARTICULUS I.` with its
  subtitle, all set full measure on p. 87 below Article II's close. Twelve arguments that the divine
  *esse* is eternal (marginale `Fundamenta.`), a **`Cᴏɴᴛʀᴀ:` series of seventeen** in letter-spaced small
  caps in-column (marginale `Ad oppositum.`), `Cᴏɴᴄʟᴜsɪᴏ` in-column, a *Respondeo* whose whole work is
  that **simplicity and infinity taken together yield eternity** — Boethius' *interminabilis vitae
  possessio tota simul* resolved into *simultas* from simplicity and *interminabilitas* from immensity,
  with two corollaries, a simile in God and a twofold simile in the creature — and **seventeen replies in
  fifteen paragraphs** (`1. 2.`, `7. 8.`, `15. 16.` combined). Registry **division 5** went in with it,
  subtitle *Utrum personarum trinitas simul stet cum summa aeternitate* verified word for word on p. 87.
  **Boundary 9 (p. 93) MEASURED: LEAF EDGE** (above). Five things it settles:
  **(a) ⭐⭐ A SPURIOUS ANCHOR MARK KILLED BY THE REGISTER'S OWN BACK-REFERENCE — a NEW instrument for
  `q3-a2`'s p. 77 class.** p. 89's body carries **EIGHT** raised marker glyphs against **SEVEN** register
  entries, and the raw shows the same eight, so the two witnesses are one reading. **n. 3's own text
  settles it**: `A Boethio supra in arg. 9. datam` cannot itself stand at argument 9, so it stands at
  **Contra 11** (`per definitionem`), which fixes the sequence 7/9/11/13/14/16/17 and leaves **Contra 4's
  mark with no seat.** All seven were then confirmed independently from content (n. 1 pairs the short
  Boethius with Aristotle on circular motion, against Contra 7's *interminabilitas → circularitas*;
  n. 2's bare repeat pairs with Contra 9's **fuller** quotation adding *tota simul*; n. 4 is the variant
  `G cum toto nunc` on Contra 13; n. 5 is Aristotle on the indivisibility of the *instans*, Contra 14's
  *punctus*/*nunc*; n. 6 is divine simplicity, Contra 16's *substantia, virtus et operatio*; n. 7 is the
  *ante mundi constitutionem* locus, Contra 17's own phrase). ▶ **A note that names an argument number is
  a free control on the anchor sequence of its whole leaf.**
  **(b) ⭐ A FIFTH COMPOSITOR'S BLANK, AND THE FIRST INSIDE A WORK'S TITLE.** p. 88 n. 1 prints Boethius'
  *De hebdomadibus* as `in lib. Quomodo substantiae in 〈 〉o, quod sint…` — the *e* of *eo* absent. All
  three controls run: flanking letters **at full strength** (*n* min 51, *o* min 31, against a line whose
  text minima run 28–100), gap paper **min 136 / dark fraction 0.001** against a text minimum of 28, the
  lines below **unbroken through the same pixel column**, and the raw independently giving `in  o,`.
  **First branch: the gap is reproduced and NOT filled**; English carries `[*sic*]`. ⚠ **That it falls
  inside a TITLE is exactly why it had to be refused** — the reading is determinate from outside evidence
  (anyone who knows the treatise supplies *eo*) and **the rule turns on the ink, not on the reader's
  learning.**
  **(c) ⭐⭐⭐ FIVE DIGITS SETTLED BY THE TARGET RATHER THAN THE TYPE, AND ONE 1-vs-4 GOING BOTH WAYS ON
  ADJACENT LINES OF ONE NOTE.** `pag. 47, nota 11` (raw `pag. il, nota II`) → our own `q1-a1` p. 47 n. 11,
  the *Soliloquia* note, **which cites Anselm *Monolog.* c. 18 — this leaf's own n. 9**, so one target
  confirms two entries · `pag. 79, nota 9` → `q4-a1` · `supra q. 4. a. 1.` → `q4-a1`, whose `title_la` IS
  the note's subject · `q. 4. a. 1. in corp. et ad 2.` (raw `q. i. a. I.`) → the target's *Respondeo* IS
  the *quantitas molis*/*virtutis* distinction reply 9 turns on · `supra pag. 21, nota 8` → **`bon-qsc-q4`
  p. 21 n. 8, the Aristotle the body quotes verbatim**, so the 1-vs-4 never reached the plate at all.
  ⭐⭐ **p. 92 n. 4:** `pag. 447` (raw `ii7`) corrected at **4×** against `(c. 4.)` and `text. 12.` on the
  same line, and `pag. 81` (raw right) confirmed at **12×** against `nota 4.` three words later — **two
  digits of one note, one line apart, answering opposite ways.**
  **(d) ⭐ A THIRD INTERNAL CROSS-REFERENCE CLOSES INSIDE THE WORK IN THE THIRD CONSECUTIVE CHUNK**
  (p. 92 n. 3's `Quaest. 3. a. 1.` → `bon-qmt-q3-a1`, *Utrum divinum esse sit simplicissimum*, against
  reply 13's *quae in Deo idem sunt… secundum quod praetactum est supra*). ⭐ And **`II. Sent. d. 2. p. I.
  a. 1. q. 1.` = *Utrum spiritualia habeant propriam mensuram* is cited THREE TIMES ACROSS TWO LEAVES**
  (p. 88 nn. 7 and 10, p. 89 n. 7) — **Quaracchi checking his own digits for us**, and settling p. 89
  n. 7's roman `d. II.` against p. 88's arabic `d. 2.`, both left as printed. **29 citation records, ZERO
  dangling, ZERO unresolvable, ZERO ambiguous.**
  **(e) ⚠⚠ THE GUTTER DEFAULT WAS WRONG ON THREE LEAVES OF SIX, AND p. 87 IS A SECOND REGION ON A LEAF A
  NEIGHBOUR CHUNK HAD ALREADY MEASURED.** `q4-a2` gives p. 87 **1168** and is right — for the region
  ABOVE the full-measure `QUAESTIO V.` stack; Article I's region below it profiles to band 1131–1192
  (62 px), rule island 1155–1162 (peak 153), **1161**. ⭐ **A neighbour's measurement of the same leaf is
  a thing to check against, never to adopt.** Gutters: 87 **1161** · 88 **1381** · 89 **1157** ·
  90 **1380** · 91 **1152** (default 1130 on a 15 px run, **22 px out**) · 92 **1406** (default 1442 on a
  **2 px** run, **36 px out**). pp. 89 and 90 escalated under the 60 px floor and were **confirmed**;
  p. 89's centre-rule island peaks at **991**, the most heavily inked in the work.
  ⭐ **Two gutter runovers (p. 91 n. 1, p. 92 n. 4), ZERO page-crossing — the negative ESTABLISHED**, the
  head of every incoming register read before its first numeral, p. 93's included. **Marginalia 31, none
  clipped** (fourth scoping of the 69–73 clipping); the solution-heavy split is **total** a sixth time —
  the twenty-nine arguments of the two series carry **two** glosses, the *Conclusio*, *Respondeo* and
  seventeen replies **twenty-nine**, and **pp. 88 and 89 have wholly empty left margins.**
  ⚠ **Register:** *simultas* → "simultaneity" (corpus precedent) and *interminabilitas* →
  "interminability", **which DIVERGES from `bon-brev-p7-c6`'s "endlessness" — and that chunk scoped its
  own choice to its own capitulum**, where the word stood in a chain of like-shaped nouns; here the pair
  *simultas*/*interminabilitas* is the *Respondeo*'s hinge and must sound like a pair. **Neither is a
  correction of the other.** ⭐⭐ ***intelligentia* → "intelligence" PAYS at the sharpest site the work has
  offered** — p. 90's *memoria praeteritorum, **intelligentia** praesentium et praevidentia futurorum*, a
  three-term division standing eleven lines from *intelligi* and thirty from *intellectus noster*; **the
  *septem donis* c8 case arriving in a third work.** *intellect-* → "understanding" with **zero bare
  "intellect"**. ⛔ ***lux*/*lumen* do not occur on the span at all**, so ruling 2 is unexercised and the
  Ps. 4:7 site unreached; **`fundam.` occurs in none of the 35 entries, so ruling 5 is NOT reached, and
  that is stated positively in the chunk's Notes.** ⛔ ***vacatio*/*quies* returns ZERO on a stem census
  (`vaca`, `quie`) over the whole band** — and `q5-a2`, the very next chunk, holds the noun *quietis*
  twice (raw L23636, L23645) and is **the first of the two deciding chunks.**

- **✅✅ `bon-qmt-q5-a2` IS BUILT (pp. 93–96, 30 entries, zero `[?]`, 2026-09-07) — QUAESTIO V IS COMPLETE.**
  Eleven arguments that trinity and eternity are incompossible (marginale `Ad oppositum.`), a **`Sᴇᴅ ᴄᴏɴᴛʀᴀ`
  series of ten** (marginale `Fundamenta`, **printed without its final point**), `Cᴏɴᴄʟᴜsɪᴏ` in-column, a
  *Respondeo* in **three declared moves** (*ex parte conditionum essentialium* · *emanationum originalium* ·
  *relationum personalium*, marginalia `Ratio 1.` / `Ratio 2, trimembris.` / `Ratio 3.`), and **eleven replies
  for eleven arguments, none combined**, answering the **OPENING** series — the reverse of `q5-a1` inside one
  quaestio, exactly as Quaestio IV did. Registry untouched. Five things it settles:
  **(a) ⭐⭐⭐ *VACATIO*/*QUIES* RULED, AND A STEM CENSUS COUNTED A HYPHENATED HALF-WORD AS A HIT.** See the
  register note above. ▶ **When a census hit is load-bearing, put it on the plate before believing it** — the
  pilot's near-miss was a pattern that returned too little, this is the same pattern returning too much.
  **(b) ⭐⭐ BOUNDARY 10 (p. 96) MEASURED: it FORWARDS IN THE BODY ONLY, split 5/0** — `QUAESTIO VI.`, its
  subtitle and its **unanchored** opener stand on p. 96 and belong to `q6-a1`; all five register entries anchor
  in Art. II's replies 8, 9, 9, 11, 11. **Same shape as boundary 6 (p. 78), the second body-only forward.**
  ▶ **Ten boundaries, EIGHT shapes: 5/1 · LEAF EDGE · 2/8 · 1/4 · 4/2 · 4/0 · 1/6 · 3/2 · LEAF EDGE · 5/0**
  — 8 forwarding / 2 leaf edges. ⭐⭐ **And the index line `93–96` is right at BOTH ENDS, the first in this work
  verified sound on both sides** — a measurement only because p. 96 was extracted ALONE and read first, the
  standing order paying a **seventh** time. ⛔ **A line being right is a fact about that line, not about the index.**
  **(c) ⭐⭐ TWO FREE CONTROLS, BOTH INTERNAL, BOTH BEATING THE GLYPH:** p. 96 n. 1's `pag. 14` (raw `pag. 1i`)
  → **`bon-qsc-q3` p. 14 n. 5, the *Sophistici Elenchi* locus for *figura dictionis***, the note's own phrase;
  p. 96 n. 5's `pag. 71` → **`bon-qmt-q3-a1` p. 71 n. 2, Augustine *de Trin.* VII.4.7 *Verius cogitatur Deus,
  quam dicitur***, word for word what the body echoes — **a fourth internal cross-reference closing inside the
  work in the fourth of five consecutive chunks.** ⚠ Five raw-vs-plate digit defects, and p. 93 n. 2's own last
  line (`taph. tr. 4. c. 1.`) sets a true `4` and a true `1` **four words apart**, correcting n. 3's `(c. 1.)`
  and n. 8's `c. 4. et 5.` **in opposite directions**.
  **(d) ⭐ RULING 5 IS MET FOR THE THIRD TIME IN THE WORK AND THE RENDERING IS QUOTED:** p. 94 n. 5's
  `fundam. 10.` → *fundamentum 10*, the first such site outside `q3-a2` and `q4-a1`. ⛔ **Ruling 2 exercised on
  ONE SIDE ONLY for the second time**: *lux* **four** times (all in `Sed contra` 5's *lux increata*/*lux creata*),
  *lumen* **ZERO** — all four → "light", nothing transliterated; **record it, or a later reader finds four bare
  "light"s and takes them for a lapse.** *intellect-* → "understanding" with zero bare "intellect";
  *intelligentia* and *contuit-* absent.
  **(e) ⚠⚠ GUTTERS WRONG ON THREE OF FOUR, AND p. 93 CARRIES THE WORK'S MOST HEAVILY INKED CENTRE RULE.**
  93 **1188** (default 1214 on a **4 px** run, 26 px out; rule island peaks at **1242**, beating p. 89's 991) ·
  94 **1338** (the only sound default, 61 px, reproduced) · 95 **1138** (default 1163 on a 3 px run, 25 px out) ·
  96 **1391** for Art. II's REGION — the whole-leaf default gave 1381 on a 3 px run with a **203 px** window
  spread, the leaf stacking three regions. ⭐ **One gutter runover (p. 95 n. 3), ZERO page-crossing — the negative
  established by reading p. 97's register head**, which opens numbered. **Marginalia 19, none clipped** (fifth
  scoping of the 69–73 clipping); the solution-heavy split is total a **seventh** time — twenty-one arguments
  carry **two** glosses, the *Conclusio*, *Respondeo* and eleven replies **seventeen**. ⚠ **p. 95's body raw is
  degraded and was re-set from the plate.** ⚠ **Three `build-citations.py` RESOLVER artefacts are named in the
  chunk's Notes and reserved for the work-close gate** — a bare `pag. N` inherits the *volume*, not the note's own
  last-named tome (p. 93 n. 2, twice), and `ibid.` is carried by **cross-note** anaphora (p. 94 n. 8). **24 records,
  ZERO dangling, ZERO unresolvable, ZERO ambiguous.**

- **✅ `bon-qmt-q6-a1` IS BUILT (pp. 96–102, 44 entries, zero `[?]`, 2026-09-13) — QUAESTIO VI IS OPENED.**
  Registry **division 6** went in with it. Ten arguments, a `Sᴇᴅ ᴄᴏɴᴛʀᴀ:` series of seventeen along a *via
  septiformis*, seventeen replies in eleven paragraphs answering the `Sed contra`. **Boundary 11 (p. 102)
  FORWARDS, split 3/1 — eleven boundaries, NINE shapes** (…5/0 · 3/1), 9 forwarding / 2 leaf edges; n. 4
  forwards to `q6-a2` and runs on to p. 103. Four transferable things:
  **(a) ⭐ A NOTE'S VARIANT SEATS ITS ANCHOR, a second time:** p. 102's raw shows a mark after reply 15's *quod*
  and another after *divina*; n. 2 reads `G addit potentia vel`, which can stand only after *divina* — and the
  *quod* mark sits below the baseline at 5×. ▶ **Read a variant note's lemma before choosing between two marks.**
  **(b) ⭐ WRONG SORTS ARE A CLASS DISTINCT FROM FOULED ONES.** *compa-**rattonis*** (two crossed t's for *ti*,
  7×) and `p. J.` (a real J with a descender for roman *I*, 5×) are letters the forme carried wrongly →
  **transcribed as printed, never emended**, English gives the sense. A letter PRESENT under a stray stroke
  (*stare*, *S.*) is a fouled sort → read plain. ⚠ **A wrong sort inside a citation coordinate breaks the
  resolver** (`p. J.` resolves only to distinctio level) — a resolver matter for the work-close gate, not an edit.
  **(c) ⭐ `vide IV. d. N` after a `II. Sent.` chain is flagged DANGLING by `build-citations.py` though the
  target exists** — a book numeral without `Sent.` is not taken as a new book. The work's second named resolver
  class (after `q5-a2`'s bare `pag. N` tome inheritance); **both for the work-close gate.**
  **(d) Ruling 5 MET a fourth time** (p. 100 n. 4 `fundam. 2.` → *fundamentum 2*, quoted in Notes); a **fifth
  internal cross-reference** closes inside the work (p. 101 n. 4 → `q4-a1` p. 81 n. 3); gutters wrong on 3 of 7
  (97 **1131** · 99 **1205** · 102 **1419** by region). *quiescunt*/*quietari* are verbs — `q7-a2` still decides.

- **✅ `bon-qmt-q6-a2` IS BUILT (pp. 102–106, 28 entries, zero `[?]`, 2026-09-14) — QUAESTIO VI IS COMPLETE.**
  Twelve arguments (`Ad oppositum.`), a `Sᴇᴅ ᴄᴏɴᴛʀᴀ:` series of seven (`Fundamenta.`), `Cᴏɴᴄʟᴜsɪᴏ` in-column, a
  *Respondeo* on eternity + simplicity with an *alia argumentatio* from actuality, twelve replies answering the
  **OPENING** series (the reverse of `q6-a1`, as in Quaestiones IV and V). Registry untouched. **Boundary 12 (p. 106)
  FORWARDS, split 4/4 — twelve boundaries, TEN shapes** (…3/1 · 4/4), 10 forwarding / 2 leaf edges; **the index's
  `102–105` is wrong at its end by a leaf** (the `q2-a2` mechanism), caught first by the raw band. Five transferable things:
  **(a) ⭐⭐ QUAESTIO VII'S OPENER IS ANCHORED (p. 106 n. 5) — seven quaestio openers, two anchored (pp. 59, 106).**
  Recounted from the chunks' own Latin. The instruction to look at every opener is the rule; neither expectation is.
  **(b) ⭐⭐ FROM p. 104 n. 4 THE TEXT RESTS ON CODEX D ALONE** (*Hic desinunt omnes codd., excepto D … coniectura
  corrigenda nobis erant*); Quaracchi's conjectures then show note by note (p. 104 nn. 5, 7; p. 105 nn. 1, 3, 4; p. 106
  nn. 1, 2, 4), and p. 106 n. 5 shows D still alone at Q. VII. **Expect a one-witness text for the rest of the work.**
  **(c) ⭐ A LETTER NEVER SET, FIXED BY MEASUREMENT AT A PAGE TURN:** p. 102 n. 4's runover opens p. 103 as *opor-* |
  ***et…*** — first ink x=155 vs flush margin 146, paper min 229, *e* min 67 → the first branch; *oporet* reproduced,
  English `[*sic*]`. The same runover's `de Pradicam.` is an omitted letter with no room for it (control: n. 9's
  `de Praedicam.`), as printed. **A fault exactly at a page turn has no same-register evidence; only the ink decides.**
  **(d) ⭐ A DESCENDER IS NOT A *j* UNTIL THE FOOT IS CHECKED:** p. 105's raw `aljis` and a 4× read both say *j*; at
  10× the *i* has its full foot serif and a detached blob below → fouled *aliis*, read plain (vs `q6-a1`'s real `p. J.`).
  **(e) ⚠ THE GUTTER-SIDE CLIPPING RECURS OUTSIDE 69–73:** p. 106's `In Deo ne[c] pars nec to[-]tum.`, restored under
  `bon-brev-p7-c7` from the gloss's own *nec… nec* and the body. ⚠ **Resolver:** `q5-a2` p. 93 n. 2's bare `pag. 103,
  nota 10` now resolves to THIS chunk — wrong, and now it looks resolved; p. 103 n. 2's `Magister loc. cit.` carried by
  cross-note anaphora; its `S. Bonav. I. Sent. d. 7. dub. 4.` misfiled `authority:Magister`. **All for the work-close gate.**
  Gutters 102 **1409** (Art. II region) · 103 **1129** · 104 **1371** · 105 **1140** (rule peak **1304**, the work's
  heaviest) · 106 **1421** (Art. II region; default 1435 on 2 px). Ruling 5 not reached; *vacatio*/*quies* zero on a
  stem census — **`q7-a2` decides**.

- **✅ `bon-qmt-q7-a1` IS BUILT (pp. 106–109, 28 entries, zero `[?]`, 2026-09-15) — QUAESTIO VII IS OPENED.**
  Registry **division 7** went in with it (*Utrum possit stare trinitas cum summa necessitate*, verified on p. 106). Six
  arguments (`Fundamenta.`), a `Cᴏɴᴛʀᴀ:` series of nine (`Ad oppositum.`), a *Respondeo* on a threefold necessity, nine
  replies answering the `Cᴏɴᴛʀᴀ`. **Boundary 13 (p. 109) FORWARDS, split 6/1 — thirteen boundaries, ELEVEN shapes**
  (…4/4 · 6/1), 11 forwarding / 2 leaf edges; **index `106–109` right at both ends.** Four transferable things:
  **(a) ⚠ A SORT THAT CANNOT BE NAMED IS NOT A "WRONG SORT":** p. 109 *~~n~~ecessarium* prints two arch-less strokes (the
  second a dotted *i* set ~4 px low) that match no letter on the line; the `q6-a1` as-printed rule needs an identifiable
  sort, so it was **read plain and disclosed with pixel-map controls** — reserved for the work-close gate to re-decide.
  **(b) ⭐ A FORWARD REFERENCE FROM ANOTHER WORK CLOSES — AND ANOTHER LANDS WRONGLY:** `bon-itin-c5` p. 309 n. 2's `supra
  pag. 109, nota 5` now resolves here to the owl's-eye Aristotle it itself cites (right); `bon-hex-c5` p. 355 n. 1's
  `tom IV. pag. 107, nota 5` resolves here too (wrong — unpointed `tom` not read as a tome). **Building a chunk changes
  what OTHER chunks' citations resolve to; read the citations.tsv diff for inbound lines, not just the chunk's own.**
  **(c) ⚠ `ibid.` after an author's name inside a note is carried by anaphora to the last cross-reference** (p. 107
  nn. 1, 8, 10) — five sites of this class in the work now, all for the gate. **(d) Ruling 5 MET a fifth time**
  (p. 108 n. 2 `fundam. 13. et 20.`); *quiescentis* (participle) met once → "resting", not deciding; *lux* once, *lumen*
  zero. Gutters 106 **1409** · 107 **1145** · 108 **1390** (default 1412/13 px) · 109 **1162**. **`q7-a2` decides *vacatio*.**

- **✅✅ `bon-qmt-q7-a2` IS BUILT (pp. 109–112, 19 entries, zero `[?]`, 2026-09-15) — QUAESTIO VII IS COMPLETE.**
  Nine arguments (`Ad oppositum.`), a `Cᴏɴᴛʀᴀ:` series of six (`Fundamenta.`), `Cᴏɴᴄʟᴜsɪᴏ` in-column, a *Respondeo* on a
  **threefold will** (*accedens* / *antecedens* / *concomitans et acceptans*) set against Art. I's threefold necessity,
  three *rationes* and a `Corollarium`, nine replies answering the **OPENING** series (the reverse of `q7-a1`, as in
  Quaestiones IV–VI). Registry untouched. **Boundary 14 (p. 112) FORWARDS, split 3/2 — fourteen boundaries, TWELVE
  shapes** (…6/1 · 3/2), 12 forwarding / 2 leaf edges; **the index's `109–111` is wrong at its end by a leaf** (the
  `q2-a2` mechanism); the raw band exact a fifth time. Four transferable things:
  **(a) ⭐⭐⭐ THE *vacatio* DECIDING SITE'S OWN NOTE DOUBTS THE WORD** — see the register note above. **Read the
  apparatus of a banked deciding site before treating it as evidence.**
  **(b) ⭐ AN OBJECTION CAN BE MISSING FROM THE BODY AND SUPPLIED ONLY IN A NOTE:** reply 1 answers *de auctoritate
  Augustini et Hilarii*, but only the Augustine stands among the arguments; p. 111 n. 2 supplies the Hilary from
  I *Sent.* d. 6 q. 1 arg. 2 — **in the apparatus, not the body**, which was left as printed. *Nine replies for nine
  arguments* is therefore true of the numbering and not of the authorities.
  **(c) ⭐ A GREEK SORT FOR A LATIN LETTER is an identifiable wrong sort:** p. 111 n. 2 `[η. 58. XXV.]` (η for *n*),
  transcribed as printed (the `q6-a1` `p. J.` rule); `58` fixed by the target `bon-sent-I-d6-a1-q1` n. 5. And a **printed
  dittography** across a line-break, `simi-`|`militer`, transcribed *simimiliter*.
  **(d) Ruling 2 exercised on BOTH sides** (*lucis* → light, *luminis* → lumen); Ruling 5 not reached — **but p. 112 n. 4
  (`q8`'s) carries `fundam. 6.`**. Gutters 109 **1162** (Art. II region) · 110 **1387** (default 1363/16 px) · 111 **1194**
  (default 1161/**2 px**) · 112 **1380** (Art. II region). Q. VIII's opener unanchored by count (five marks, five seats).

- **✅✅✅ `bon-qmt-q8` IS BUILT (pp. 112–115, 22 entries, zero `[?]`, 2026-09-15) — THE WORK'S LAST CHUNK; THE *DE MYSTERIO
  TRINITATIS* IS COMPLETE.** Registry **division 8** went in with it (*Utrum possit simul stare trinitas cum summa primitate*,
  read on p. 112). Seven arguments (`Ad oppositum.`), a `Sᴇᴅ ᴄᴏɴᴛʀᴀ:` series of eight (`Fundamenta.`), `Cᴏɴᴄʟᴜsɪᴏ` in-column,
  a *Respondeo* on supreme actuality / fontality / fecundity and a `Corollaria.` gathering Questions II–VII, seven replies in
  six paragraphs answering the **OPENING** series. **The work ends on p. 115 with an ornamental rule and NO colophon**, fixed
  positively from p. 117's `DE PERFECTIONE EVANGELICA` heading (p. 116 blank, read on the plate). Four transferable things:
  **(a) ⭐ Q. VIII's opener is UNANCHORED on the plate, as `q7-a2` predicted by count — eight openers, two anchored (pp. 59, 106).**
  **(b) ⭐⭐ Ruling 5 MET TWICE and both quoted** (p. 112 n. 4 *fundamentum 6*; p. 113 n. 10 *fundamentum 12 ff.*) — seven sites
  in the work. **(c) ⭐ p. 117's proemium *Volentes¹* IS ANCHORED** — the work-4 prediction answered, the opposite of p. 45.
  **(d) ⚠ A sixth anaphora artefact for the gate:** p. 114 n. 3's *contra Faustum, loc. cit.* resolves by cross-note anaphora to
  I *Sent.* d. 19. Gutters 112 **1387** (Q. VIII region) · 113 **1156** (default 1127/3 px) · 114 **1403** · 115 **1185**
  (default 1156/9 px). Wrong sort *jnaequale*, `Joan.`, Quaracchi's *Manifestum omissionem* — all as printed.

- **✅ `bon-qmt-q1-a2` IS BUILT (pp. 51–58, 53 entries, zero `[?]`, 2026-09-05) — QUAESTIO I IS COMPLETE.**
  Fourteen affirmative arguments in two runs (*debitum* 1–8, *congruum* 9–14), a **thirteen-argument
  `SED CONTRA` series** in two runs, an **incidental question** on the motive of faith, `CONCLUSIO`,
  a *Respondeo* on the three books (*liber creaturae / Scripturae / vitae*), and **twelve replies**.
  Registry untouched — division 1 was already in. **Boundary 2 (p. 58) MEASURED: it does NOT
  forward** (Art. II closes two-fifths down the right column, rest of the leaf white, no part of
  Quaestio II on it). Five things it settles:
  **(a) ⛔⛔ THE REPLIES ARE PRINTED OUT OF ORDER — 10, 12, 11 — AND QUARACCHI SAYS SO.** p. 58 n. 2
  ends `— Nota inversionem ordinis argg.` Transcribed as printed. ⭐ **The lesson is the direction of
  the catch:** a gap in a numbered series (…10, 12…) reads as a *dropped unit* — the d.27 failure
  mode — and the reflex is to hunt for missing text; here the unit was on the next column, out of
  order, and the register two inches below named the anomaly. **Read the page's register before
  concluding a numbered series has lost a member.**
  **(b) ⚠⚠ `colcrop.py`'s DEFAULT ROW WINDOW FAILED ON p. 55 IN A NEW WAY, AND p. 58 SHOWS THE
  MIRROR.** p. 55: the script's own body window (rows 0.45–0.92) gave **1227 on a 3 px run**;
  rows **0.20–0.50** gave **1199 on a 62 px run**, stable across three overlapping windows — 1199
  adopted, and the crops confirm it. The leaf's *lower* half is what closes the gutter up. p. 58:
  body windows all agree at **1294–1297** (adopted 1296), but rows 0.60–0.90 return **1389 on a
  247 px run** — that is the **white space below the article's close**, not a gutter, and a wider
  window would have taken it. **Two leaves, two opposite reasons the default window is the wrong
  window. Profile; do not just re-run the default and read its number.**
  **(c) ⭐⭐ A QUARACCHI BACK-REFERENCE IS A FREE, DECISIVE CONTROL ON ITS OWN PAGE NUMBER.**
  p. 54 n. 4 (*Gregor. supra pag. 53, nota 3*) and p. 56 n. 4 (*cfr. supra pag. 52, nota 7*) were
  both OCR'd with a `3` for the `5`. Neither was settled by the glyph: **p. 53 n. 3 IS the Gregory
  homily and p. 52 n. 7 IS the II Cor. 10, 5 note**, both inside this same chunk. Open the named
  note before straining at the type. Six raw-vs-plate digit defects in all (`p. X. c. S.`→**c. 5.** ·
  `pag. 33`→**53** · `d. II. c. i.`→**c. 4.** · `Psalm. i, 1`→**Psalm. 4, 7** · `pag. 32`→**52** ·
  `q. L ad 2`→**q. 4. ad 2.**). ⚠ The 1-vs-4 calibration was **re-run, not inherited**, at 3.0–3.2×
  against same-line controls, and held every time — including on the inherited p. 51 n. 6, where
  `Vers. 19` and `Marc. 16, 16` both read as `4`s at 1.6×.
  **(d) ⚠ THE OPPOSING-SERIES HEADING IS NOW THREE SHAPES IN VOL V, AND TWO CONSECUTIVE CHUNKS OF
  THIS WORK DISAGREE.** `bon-qsc-q1`/`q2` print `Cᴏɴᴛʀᴀ:` · `bon-qsc-q3` prints `Sᴇᴅ ᴄᴏɴᴛʀᴀ:` ·
  `bon-qmt-q1-a1` prints **no heading at all** (running italic formula) · `bon-qmt-q1-a2` prints
  `Sᴇᴅ ᴄᴏɴᴛʀᴀ:` in letter-spaced small caps, in-column. **The find-it-by-content rule is not
  retired.** ⭐ And the reply series again answers the OPPOSING side (the *Respondeo* concedes the
  affirmative), **twelve replies for thirteen arguments**: 5 and 6 are printed combined, and
  argument 13 is answered by the incidental question, not by a reply — Quaracchi's own marginale
  says so (`Ad arg. 13. circa quaestionem incid.`). **Never assume the reply count matches.**
  **(e) ⚠ TWO PRINTING DEFECTS RECORDED AS PRINTED:** p. 57 n. 7 prints **`Cfc. Ioan. 3, 16.`** —
  `Cfc.`, not `Cfr.`, with plate and raw agreeing (two independent witnesses); and **p. 58 n. 6
  carries a blank gap of about a dozen characters inside its scripture quotation**, where the
  Vulgate has *Christi et*. Both reproduced, neither completed.
  ⭐ Register: **ruling 2 does its heaviest work in the work so far** — *lumen inditum/infusum*,
  *lumen divini vultus*, *lumen aeternum* against *lux vera*, *lux hominum*, *influentia lucis*,
  *lux desuper infusa*, and **the pair stands in one sentence** (*liber iste vitae est lux vera…
  Illuminat autem dupliciter, scilicet per lumen inditum et per lumen infusum*). ⚠⚠ **The Psalm 4:7
  site RECURS at p. 55 n. 9** — same verse as p. 50 n. 2, and here it is the **anchor for the body's
  own *lumen divini vultus***, so note and body must agree; ruling 2 was **followed, not suspended**,
  and the site is handed to the shakedown gate **now attested twice and load-bearing the second
  time**. **Do not settle it in a chunk.** *intellectus* → "understanding" at every site, zero bare
  "intellect". Ruling 5 not reached; *vacatio*/*quies* not testable here.
  ⭐ Gutters: 51 **1182** (carried) · 52 **1396** · 53 **1140** · 54 **1382** · 55 **1199** ·
  56 **1389** · 57 **1183** · 58 **1296**. One gutter runover (p. 53 n. 4), none page-crossing.
  ⚠ On p. 57 the `S. Bonav. — Tom. V.` signature line and the gathering signature `8` are not
  apparatus and interrupt nothing. **Marginalia 52 in all, and the solution-heavy split repeats and
  sharpens:** pp. 51–53 carry twenty-seven arguments and **six** marginalia; pp. 54–58 carry the
  incidental question, the *Respondeo* and the replies and hold **forty-six**.
- **✅ `bon-qmt-q2-a1` IS BUILT (pp. 59–63, 29 entries, zero `[?]`, 2026-09-06) — QUAESTIO II IS OPEN.**
  Opens `QUAESTIO II.` as well as `ARTICULUS I.` and carries both display headings, both italic
  subtitles, the short quaestio-level opener and its two *praeambula*. Ten affirmative arguments
  from the six divine properties, an opposing series in **two declared runs** (`Ad oppositum …
  primo`, args 1–3, marginalia `Ad oppositum.`/`Primo.`; `Ex se ipsis obiicitur contra ipsas`,
  args 4–10, marginale `Secundo.`), `CONCLUSIO` **in-column**, a *Respondeo* in two proofs (*ex se*
  / *ex testimonio creaturae*) closing on the circle-and-centre simile, and ten replies.
  **Registry division 2 went in with it** (`Quaestio II: Utrum possit simul stare trinitas
  personarum cum naturae unitate`, from the volume index at raw L93628, verified on the plate);
  `buildWorkChunkTitle` needed nothing. Five things it settles:
  **(a) ⭐⭐ THE SHORT OPENER IS ANCHORED, AND THE PILOT PREDICTED IT WOULD NOT BE.** The frozen
  note above says the openers of this work are unanchored, on `q1-a1`'s proemium. **p. 59's is
  not**: the plate shows *…cum naturae unitate*¹ at 2.2×, and p. 59 n. 1 is the long editorial note
  on the seven questions — a work-level note hung on a quaestio-level sentence. ⚠ **The heading
  rule is untouched** (nothing after `QUAESTIO II.`, nothing after `ARTICULUS I.`, neither subtitle
  anchored, and the same at p. 63's `ARTICULUS II.`); it is the *opener* generalisation that was
  wrong. **A shape attested four times is a thing to look at, not a thing to know.**
  **(b) ⭐⭐⭐ THE FREE CONTROLS RUN BOTH WAYS, AND ON THIS SPAN THEY BEAT THE GLYPH.** `q1-a2`
  established the back-reference control; `q2-a1` adds **three** (p. 61 nn. 1, 6, 8 → `bon-qsc-q3`
  pp. 13 nn. 5–6 on relation, `bon-qmt-q1-a1` p. 50 n. 7 on the very phrase quoted here,
  `bon-qsc-q4` p. 23 n. 2) **and TEN OUTBOUND citations into the deployed Vols I–III, every one
  landing on a chunk whose own `title_la` is the note's subject** — `I. Sent. d. 2. q. 1.` =
  *Utrum sit unus tantum Deus* (this article's own question in the Sentences), `d. 4. q. 3.` =
  *Utrum congrue … dici possit: plures dii*, `d. 36. a. 3. q. 1.` = *Utrum mala sint in Deo*,
  `d. 37. p. I. a. 1. q. 1.` = *Utrum Deus sit in omnibus rebus*, `d. 45. a. 2. q. 2.` = *Utrum
  voluntas Dei sit causa prima et immediata*, and five more. ⭐ **p. 62 n. 1's `d. 4.` was settled
  by the TARGET'S TITLE, not by the glyph** (the raw gives `d. i.`). **When a citation names a
  target you hold, open it — that is a stronger warrant than any reading of the type.**
  **(c) ⚠⚠ ONE SITE WHERE THE PLATE-READ WAS WRONG AND THE RAW WAS RIGHT.** p. 59 n. 3's
  `Cfr. ibid. VII. c. 1.` reads as a `4` at 2.2× and resolves to a `1` at **10×**. `q1-a1`'s p. 46
  n. 7 finding, recurring two chunks later. **The rule is not "the plate always wins" — settle at
  5× or better against a control, and a mid-zoom plate read is not a control.** Two digits here
  were settled *externally* instead and are worth more than either witness: **Damascene, *de Fide
  orthod.* I.5 is the chapter *That God is one*** (so `c. 5`), and **Richard's *de Trin.* Book II
  has 25 chapters**, so the raw's `c. 49.` is impossible before it is improbable.
  **(d) ⚠⚠ ALL FIVE LEAVES RETURNED SUB-60 px RUNS FROM `colcrop.py`'s DEFAULT, AND FOUR OF THEM
  WERE FINE.** p. 59 failed outright — **1242 on a 4 px run** — and profiling split the leaf: rows
  **0.20–0.70 agree at 1223–1225 on 59–63 px**, everything from 0.45 down gives 1242/4–5 px,
  because the blank band is **1191–1244** with **the printed centre rule inside it at 1211–1225,
  peak 535**. `tools/gutter-profile.py --skew` returns **1223**; adopted. Against that, 60/61/62/63
  returned 52/57/55/54 px and every one held (p. 61 spread 5 px across fourteen windows, p. 62
  7 px). **A narrow run is a reason to profile, never by itself a reason to reject.** Gutters:
  59 **1223** · 60 **1358** · 61 **1138** · 62 **1387** · 63 **1135**.
  **(e) ⭐ BOUNDARY 3 (p. 63) MEASURED: IT FORWARDS, AND THE REGISTER SPLITS 2/8.** Art. I closes
  *…ad omnia obiecta.* about a third of the way down; `ARTICULUS II.` then stands full measure on
  the same leaf with its subtitle, opener and args 1–2. The split was taken **by body anchor**:
  p. 63 nn. 1–2 are `q2-a1`'s, **nn. 3–10 forward to `q2-a2`**. ⚠ **p. 63's running head already
  reads `QUAEST. II. ART. II.`** over a leaf whose first third is Art. I — the work's trap firing a
  second time after p. 51, and it would have handed two entries to the wrong chunk.
  ⚠ **Two printing defects recorded as printed:** p. 59 sets *eandem* as a **blank plus `n-dem`**
  while the same word prints in full six lines below (the p. 58 n. 6 rule applied to BODY text for
  the first time), and **p. 59 n. 2 sets Quaracchi's elision with two points, not three** (raw
  agrees, so it is the print). ⭐ Three gutter runovers (p. 59 n. 2, p. 60 n. 5, p. 61 n. 5), none
  page-crossing. ⭐ **p. 61 n. 3 is a genuine editorial emendation, not a citation** — `Codd. contra
  contextum *Scripturae*`, where Quaracchi prints *creaturae* and the next paragraph expounds it.
  ⛔ *lux*/*lumen* do not occur in these five leaves, so ruling 2 is not exercised and **the Ps. 4:7
  question stands at two attestations, still the shakedown gate's to settle.**

- **✅ `bon-qmt-q2-a2` IS BUILT (pp. 63–68, 40 entries, zero `[?]`, 2026-09-06) — QUAESTIO II IS COMPLETE.**
  Twenty arguments that unity of nature and trinity of persons are incompossible (one marginale for
  the whole run, `Ad oppositum.`), an opposing series in **one** declared run (`Sed obiicitur in
  contrarium auctoritate et ratione; auctoritate sic`, marginale `Fundamenta.`, ten arguments),
  `CONCLUSIO` **in-column**, a *Respondeo* in **two declared notanda** (how *persona* and *natura*
  are notified; how each is related to production), and twenty replies. Registry untouched —
  division 2 was already in. Five things it settles:
  **(a) ⚠⚠⚠ THE INDEX SPAN WAS SHORT BY A LEAF, AND THE RAW BAND WAS NOT.** See the boundary note
  above. `q2-a2` = **63–68**, `q3-a1` opens on the shared p. 68. The banked raw range
  (L18701→L19461) was exact; the page range was not, because an index span's last page is the next
  unit's *heading* page. **Fix the END of a span on the plate before extracting plates for it** —
  this one cost a second `extract-pages` run and would have cost a whole page of body and a footer
  entry if the raw had not been walked to its end.
  **(b) ⭐⭐⭐ THE TARGET'S TITLE BEAT THE GLYPH FIVE TIMES.** Nine outbound citations resolve into
  the deployed Vols I and III and every one lands on a chunk whose own `title_la` is the note's
  subject: `I. Sent. d. 26. q. 1.` = *Utrum in divinis ponendae sint proprietates personarum* on an
  anchor reading *sine pluralitate proprietatum*; `d. 25. a. 1. q. 1.` = *Utrum nomen persona in
  divinis dicatur secundum substantiam, an secundum relationem*, **which is argument 9's own
  question**; `III. Sent. d. 24. a. 1. q. 3.` = *Utrum fides sit circa complexum, an circa
  incomplexum* on a reply that turns on nothing else. **Five raw readings were overturned by the
  target rather than by the type** (`d. 23`→**25**, `d. 3`→**5** twice, `d. o.`→**5**,
  `d. 26 … ad i.`→**d. 25 … ad 3.**), and a sixth by opening our own p. 32 n. 5 (`nota 3`→**5**).
  ⭐ `build-citations.py` returns **34 records from this chunk, ZERO dangling, ZERO unresolvable,
  ZERO ambiguous** — the cleanest resolution profile of any chunk in the work.
  **(c) ⚠⚠ A NEW DEFECT CLASS: THE IMPRESSION FAILS, AND IT IS NOT A COMPOSITOR'S BLANK.** Three
  sites lose letters — p. 63 n. 10 (*rebu[s], si[mili]a*, plus a broken `0` in `nota 10.` and an
  em-dash that did not print at all), p. 64 arg. 19 (*plura[lit]as*), p. 66 reply 3 (*exclᵘᵈit*,
  only the ascenders of *ud* surviving). **The diagnostic is the NEIGHBOURS, not the gap**: on
  p. 59 the letters flanking the gap printed at full strength, which is dropped type; here they are
  visibly lighter than the rest of their own line, which is a failing impression. **The two call for
  opposite treatment** — a compositor's blank is reproduced and never filled; a failing impression
  *did* set the letters, and the honest rendering restores them **in square brackets** with the
  evidence stated. Both are disclosed, neither is silent.
  **(d) ⭐ BOUNDARY 4 (p. 68) MEASURED: IT FORWARDS, AND THE REGISTER SPLITS 1/4.** p. 68 n. 1
  (`In codd., A excepto, desideratur cum`) anchors at *…cum*¹ four words into the leaf's first line,
  inside reply 18; nn. 2–5 forward to `q3-a1`. ⚠ **The split was taken by body anchor, not by block
  position** — the whole left footer block sits under Quaestio III's columns.
  **(e) ⚠⚠ `colcrop.py`'s DEFAULT RETURNED A SUB-60 px RUN ON ALL SIX LEAVES AND WAS WRONG ON TWO.**
  p. 66 default **1334/35 px**, true **1327**; p. 67 default **1262/39 px**, true **1253** (its
  centre rule peaks at **487**, the most heavily inked on the span). The other four agree within
  2 px. Gutters: 63 **1135** (carried) · 64 **1440** · 65 **1192** · 66 **1327** · 67 **1253** ·
  68 **1342**. **Profiling accepted four and corrected two — a narrow run is a reason to profile,
  never by itself a reason to reject.**
  ⚠ **Three smaller printing defects recorded as printed:** p. 65 n. 1 sets `I. Homil in Evang.`
  without its abbreviating point while the second *homil.* on the same line has one; **p. 67 n. 8
  ends on an em-dash with nothing after it** (and it is NOT a page-crossing runover — p. 68 opens
  with a fresh n. 1); and the marginale `Alia solutio` on p. 66 prints without its final point,
  alone among the span's thirty-two. ⭐ **The opener prints *personae* where the subtitle prints
  *personarum*, and p. 63 n. 8 records a variant of exactly that shape** (`In fine arg. cum G
  posuimus personarum pro personae`) — so neither was harmonised to the other.
  ⭐ Two gutter runovers (p. 66 n. 4, p. 67 n. 4), none page-crossing. **Marginalia 32, and the
  solution-heavy split is now total:** pp. 63–64 carry thirty arguments and **two** marginalia;
  pp. 65–68 carry the *Conclusio*, the *Respondeo* and the twenty replies and hold **thirty**.
  ⛔ *lux*/*lumen* do not occur in these six leaves either, so **the Ps. 4:7 question reaches the
  shakedown gate at exactly the two attestations `q1-a1` and `q1-a2` gave it.**


### PERFECTIONE EVANGELICA — mini-pilot run 2026-09-15 (evidence + full detail in `manual-review/perfectione-evangelica-pilot-scouting.md`)

*Quaestiones disputatae de perfectione evangelica*, work 4, book id 10, slug
`perfectione-evangelica`, id prefix **`bon-qpe-`**. English title: **"Disputed Questions on
Evangelical Perfection."** **Body pp. 117–198 (82 pp), raw L26470 → L38635 (measured at the close).**
✅✅✅ **THE WORK IS COMPLETE (2026-09-17): all TEN chunks Tier 2, zero `[?]` in every one. The front is
the WORK-CLOSE GATE at p. 198** — its full carry-list is the START HERE block in `next-session-resume.md`.

- **Structure (plate-verified):** no half-title; p. 117 display heading + ornament + proemium
  (**anchored**, n. 1 = the work's textual note: codex **E** chiefly, with D and I); no scholia,
  no Summarium, **no colophon** — p. 198 ends under an ornament and **p. 199 is the Breviloquium
  half-title**. Q. I undivided; Qq. II–IV three articuli each. ⭐ Q. II's opener says *quaeruntur
  **duo*** and the question has three (Art. III presents itself as a supplement) — transcribe as
  printed.
- **TEN CHUNKS:** `bon-qpe-q1` (117–124, **measured**) · `q2-a1` 124–134 · `q2-a2` 134–155 (**measured**) ·
  `q2-a3` 156–165 (**measured**) · `q3-a1` 166–171 · `q3-a2` 171–175 · `q3-a3` 175–179 · `q4-a1` 179–183 ·
  `q4-a2` 183–189 (**measured**) · `q4-a3` 189–198 (**measured**, both ends). **All ten spans are now measured.** Interior ends were index-derived and
  provisional; raw bands in the scouting doc are the reliable half. The unit is settled by the
  corpus's own citations into the work (4 of 5 name `q. N. a. M.`).
- **Boundary 1 (p. 124) MEASURED: body-only forward, split 5/0** (Q. II heading + opener on 124,
  unanchored; `ARTICULUS I.` at the head of 125). **No division heading anchored — fifth work
  running;** openers still looked at one by one.
- **Gutter p. 117: 1164** (default confirmed on a 56 px run; band 1135–1192, rule 1160–1168).
- **Carried rulings, census over the band:** *intellect-* 4 (bare "intellect" = defect) ·
  *lux* 4 / *lumen* 6 (Ps. 4:7 and Jas. 1:17 *Patri luminum* recur — apply the *mysterio* verse
  test at each) · *contuitio* 1 → "contuition" · ***fundam.* 15 — ruling 5 met repeatedly; each
  chunk quotes its rendering** · *pietas* → piety · *praeceptum* → precept against *consilium* →
  counsel (the work's backbone).
- ✅ **RULED (Wilson, 2026-09-15): *vacatio*/*vacare* falls under the DIKAISUNE RULE — CONTEXTUAL,
  not fixed, and NOTED in the translation.** Wilson's rule (from δικαιοσύνη = righteousness *and*
  justice; first stated for `~/jeong-theology`): when a Latin word holds together senses English
  divides, **choose the English by context each time and footnote the word** — say what the Latin
  holds together and which side the English took. Here *vacare* holds "leisure / being free /
  being free FOR / being free FROM / idleness" together: *qui divinis vacant* → "who are free for
  divine things" · *ab occupationibus vacant* → "are free from occupations" · absolute *vacatio* →
  "leisure" · pejorative *licentia vacationis* → "licence of idleness" · Augustine's *vacare manibus
  … omnino vacarent* pun keeps ONE English root across both halves. ⛔ **The ratified *vacatio*/
  *quies* distinction still binds: no `vaca-` word is ever rendered "rest".** This SUPERSEDES the
  fixed "leisure / keep leisure" gloss of the 2026-09-15 *mysterio* gate (the deployed sites,
  `bon-praec-c4` and `bon-qmt-q7-a2`, are already contextually right and need only the note).
  Sites: 9 in `q2-a2`, 3 in `q2-a3`. ⛔ **The note needs a mechanism that does not exist yet** —
  every footnote in the corpus is Quaracchi's; see OWED WILSON (1b).
- ✅ **TRANSLATOR'S NOTES — APPROVED (Wilson) AND BUILT 2026-09-15. The corpus's first note in OUR
  voice; every other footnote is Quaracchi's.** Convention:
  - Label **`[^tr-<word>]`** (e.g. `[^tr-vacare]`; a second in one chunk `[^tr-vacare-2]`), anchored
    in the **ENGLISH ONLY** — never in the Latin — right after the rendered word.
  - ⭐ **EXTENDED 2026-09-20 (Vol VI Cap. I shakedown gate): the anchor may stand in an APPARATUS
    entry's `**En.**` half**, for the case where the word being noted occurs only there and has no
    site in `## English` at all (first site: `bon-eccl-c1-v12-15` p. 18 n. 1, *nec vacare ad hoc
    potest*, inside a quotation of the Vatican edition's addition). `polish-style-scan.py` and
    `check-vol5-apparatus.py` both now accept an apparatus-region anchor **for `tr-` labels only**;
    Quaracchi's numbered entries still require an anchor in both bodies. The renderer needed no
    change — `renderInline` already runs over an entry's `en` half, so the marker resolves to the
    Translator's Notes block. ⛔ **Before the extension the note could not be written at all**: `tr-`
    was exempt from the Latin anchor requirement but not from the English one, and `## Apparatus` is
    outside the English region — **a gap in the mechanism, not a builder's lapse.**
  - Def in `## Apparatus`, after Quaracchi's entries: `[^tr-vacare]: **En.** Translator's note: …`
    — no `**La.**` half. Say what the Latin holds together and which side the English took.
  - The reader shows it as italic **"tr."** in a separate **Translator's Notes** block beneath the
    Apparatus Criticus (`text-reader.tsx` `isTranslatorNote`). `check-vol5-apparatus.py` excludes
    `tr-` from entry counts, KNOWN_TOTALS and page ownership, requires English-only pairing, and
    FAILS a `tr-` anchor in the Latin; `polish-style-scan.py` likewise. ⛔⛔ **"`build-citations.py` reads
    only `**La.**` halves, so notes never enter the index" WAS WRONG AND IS CORRECTED 2026-09-20** (Vol VI
    Cap. I shakedown gate). A `tr-` note that NAMES a scripture reference in its English prose is parsed like
    any apparatus text: `bon-serm-s3`'s `tr-lumen` contributes **three** ledger records (Ps 106, Ps 37, Ps 4)
    and `bon-serm-tract`'s one (Rom 13) — all pre-existing, all confidence C at chapter level, all in
    DEPLOYED Vol V. The records are correct about what the note says; what nobody decided is that **our own
    editorial voice is indexed alongside Quaracchi's.** ✅ **RULED 2026-10-11 (Vol VI work-close gate, ruling 24): `tr-`
    notes are NEVER indexed — `build-citations.py` skips `tr-` apparatus labels (ledger −11 records, all `tr-`).** ⭐ The general lesson: **a claim that a tool "never" does something is a claim about
    a denominator, and this one was never measured.** Tested positive and negative 2026-09-15.
  - **Where:** at the first occurrence per chunk, and wherever the sense leans to the other side.
  - ✅ **THE MODEL NOTE, APPROVED BY WILSON 2026-09-16** (`bon-qpe-q2-a2` p. 137, on *qui divinis
    vacant* → "who are free for divine things"). Follow its shape: what the Latin holds together ·
    which construction governs HERE · which side the English took and why, tied to the passage's own
    point · the standing negative constraint. Plain English, no jargon, 2–4 sentences, and it argues
    from the sentence in front of the reader rather than lecturing on the word:
    > Translator's note: the Latin *vacare* holds together several senses that English has to split:
    > being at leisure, being free, being free *for* something (with a dative, as here, *divinis
    > vacant*) and being free *from* something (with *ab*). Here the dative governs, so the English
    > takes the side of being free *for* divine things: the point of the Gloss is what these poor are
    > given over to, not what they are released from. No *vaca-* word is rendered "rest" in this
    > translation, because *quies* and *requies* take that word.
  - ✅ **DONE — committed `65a73d3` (2026-09-17)**, verified at the Vol V deploy-batch clearance
    2026-09-19 (first occurrence, oblique stems, one per chunk). ~~OWED at the next deploy boundary:~~ add the note to the two deployed *vacatio* sites
    (`bon-praec-c4`, `bon-qmt-q7-a2`), and the *lumen* ruling's owed translator's note (first
    *lumen* in `bon-qsc-q3`/`q4`, `bon-qmt` chunks). Deploy-only work — batch it, don't ship alone.
- ✅ **APPROVED (Wilson, 2026-09-15): building `q2-a2` (~21 pp).** ONE chunk (citation unit), built
  in **three sequential subagent passes into one uncommitted file** — A: heading, arguments,
  opposing series (~134–139); B: *Conclusio*, *Respondeo*, replies to ~p. 147; C: remaining replies,
  audits, both commits — each pass briefed with the previous pass's hand-off; committed only when
  pass C closes it at Tier 2.
- ✅ **NO SHAKEDOWN GATE (Wilson, 2026-09-15): the working register below, plus `q1`'s and `q2-a1`'s
  choices (*vilificare se* → "to make oneself vile", *dominium* → ownership, *abrenuntiare*/*renuntiare*
  → renounce, *egenus* → needy vs *pauper*, *largitas* → largesse vs *liberalitas*), IS THE WORK'S
  REGISTER GOING FORWARD — follow it; do not re-litigate chunk by chunk. Items the chunks carried
  "for the gate" (the p. 131 *ab [ip]so* restoration, resolver artefacts) go to the WORK-CLOSE gate.**
- **New register — ADOPTED (formerly working):** *mendicitas*/*mendicatio* →
  mendicancy/begging (kept apart) · *abrenuntiatio* → renunciation · *usus*/*dominium* → use /
  ownership (⚠ "lordship" the alternative — ruling at shakedown) · *castitas*/*pudicitia* both
  occur (23/30), so they cannot share "chastity" · *vilificare se* ≠ *humiliare* (open, settle at
  `q1`) · *votum* → vow · *praelatus* → prelate · *opera manualia* → manual labour. Table in the
  scouting doc.
- ⛔ **CORRECTED AT `q4-a3` (2026-09-17): the 1890s editorial dissertation on papal primacy/infallibility
  is NOT p. 198 n. 3** (which is three lines long). It is **UNNUMBERED**, and is rendered literally and in
  full under the frozen closing-note label `p198-nota`. See the `q4-a3` bullet.
- **Registry (when `q1` lands):** `WORKS` entry (book 10) + add the slug to the
  `mysterio-trinitatis` branch of `buildWorkChunkTitle` (`Quaest. 1` for undivided Q. I). ✅ Done with `q1`.
- **✅ `bon-qpe-q1` IS BUILT (pp. 117–124, 69 entries, zero `[?]`, 2026-09-15).** Transferable findings only:
  **(a) THE SOLUTION IS PRINTED `Sᴏʟᴜᴛɪᴏ:`, not *Respondeo*** — keep the printed label; find every series by content.
  Q. I's replies answer the `Cᴏɴᴛʀᴀ` (checked from their lemmata — p. 117 n. 1 warns cod. I writes a bare *ad 1.
  dicendum*). **(b) *vilificare se* → "to make oneself vile" / *vilificatio sui* → "the making of oneself vile"
  (WORKING, to the shakedown gate)**, kept apart from *humiliare* → humble / *humiliatio* → humiliation and from
  *abiectio* → abjection; the whole *vil-* family stays "vile" (*vilescere* grow vile, *vilitas* vileness). Modern
  "vilify" = slander, rejected. **(c) Boundary 1 re-derived: body-only forward 5/0** — `q2-a1` takes p. 124's Q. II
  heading + opener and nothing from the register. **(d) p. 117 subtitle *ch[r]istianae* = failing impression** (flanking
  *h* stroke min 86–102 vs line 17–40; ghost in the gap at 125) → bracketed in the Latin heading, plain in title fields.
  **(e) Raw body grade: pp. 121 and 123 badly degraded; footers usable.** Five gutter runovers, zero page-crossing; the
  default gutter was within 6 px on seven leaves, but the shared leaf p. 124 needed its region (1379 vs default 1389/17 px).
  Ruling 5 met once (p. 122 n. 6, an INTERNAL `supra fundam. 9.`); ruling 2 unreached; `vaca-` zero. Resolver artefacts
  for the gate: cross-note `ibid.` (p. 119 nn. 1–2), `loc. cit. in praeced. nota` (p. 118 n. 3), `ibid. d. N` after a
  `tom. II. pag.` locus unresolvable (p. 119 n. 3), and `Quaest. de mysterio Trin. q. N. a. M.` NOT PARSED (p. 123 n. 1).
  ⚠ **Never `git stash` in this repo** — it emptied `.git/index` once (repaired with `git read-tree HEAD`).
- **✅ `bon-qpe-q2-a1` IS BUILT (pp. 124–134, 74 entries, zero `[?]`, 2026-09-15).** Transferable findings only:
  **(a) Boundary 2 (p. 134) FORWARDS THE WHOLE REGISTER, split 0/8** — Art. I's replies 9 (tail)–10 carry no anchor; **Art. II's
  SUBTITLE *De paupertate quoad mendicitatem*¹ IS ANCHORED** (n. 1 = Art. II's textual note, codd. A D E K M + the L *reportatio*) —
  **the first anchored division heading in this work.** `q2-a2` opens on p. 134 at n. 1. Raw band exact (L28998/L28999).
  **(b) Labels vary inside one work: `q1` printed `Sᴏʟᴜᴛɪᴏ`/`Cᴏɴᴛʀᴀ`, this articulus `Rᴇsᴘᴏɴᴅᴇᴏ`/`Sᴇᴅ ᴄᴏɴᴛʀᴀ`** — find by content.
  Replies answer the `Sᴇᴅ ᴄᴏɴᴛʀᴀ` (lemmata checked). **(c) Three Quaracchi verse slips transcribed as printed** (p. 126 n. 4
  `Matth. 19, 15` for 19:21; p. 132 n. 1 `II. Cor. 6, 13` and p. 133 n. 2 `8, 10` for 8:13) — in range, so the resolver cannot see
  them. **(d) p. 131 n. 1 *ab [ip]so*** restored as a failing impression by measurement (flanking 77–103 vs line 46–59, no ghost) —
  borderline, for the gate. **(e) Forced register choices for the SHAKEDOWN GATE (p. 134, recommended, NOT yet ruled on by Wilson):**
  *dominium* → ownership (reply 3's *usum… non dominium*); *ab-/renuntiare* both → renounce vs *relinquere* → leave; *in privato* /
  *in speciali* kept apart; *mendicitas* → mendicancy inside Prov. 30:8 (Douay adjusted); *egenus/egestas* → needy/need vs
  *pauper* (II Cor. 8:9 Douay adjusted); *largitas* → largesse vs *liberalitas*; *lumen* → "lumen" once (Cyprian). Ruling 5 met
  3× (all internal). Resolver: `ed. Maurin. tom. 3. pag. 448` resolves into our p. 448 (wrong); bare `supra q. 1.` not parsed.
- **✅✅ `bon-qpe-q2-a2` IS BUILT (pp. 134–155, 170 entries, zero `[?]`, 2026-09-16) — VOL V'S LARGEST SINGLE CHUNK, AND THE CORPUS'S
  FIRST MULTI-PASS BUILD.** Transferable findings only:
  **(a) ⭐⭐⭐ SOMETHING FOLLOWS THE REPLIES, AND A NOTE ON THE FIRST LEAF SAID SO 21 PAGES EARLIER.** After reply 20 and an *Epilogus*
  a second unit opens on p. 149: `Rᴇᴘʟɪᴄᴀᴛɪᴏ ᴀᴅᴠᴇʀsᴜs ᴏʙɪᴇᴄᴛɪᴏɴᴇs ᴘᴏsᴛᴇᴀ ꜰᴀᴄᴛᴀs`, in-column letter-spaced small caps, **UNANCHORED**
  (its opening sentence carries p. 149 n. 1), running pp. 149–155 in **five censurae** and closing *Amen.* **p. 134 n. 1 named it**
  (*replicatio ad obiectiones denuo factas, quae immediate post hanc quaestionem sequitur*), and p. 148 n. 5 and p. 155 n. 8 name it
  again. ▶ **When a chunk's own first note forecasts a unit, that forecast is a thing to MEASURE before closing the chunk, not a
  gloss to read past** — a reply series that ends at *n* looks complete, and this one would have closed seven printed pages short.
  **(b) ⭐⭐ THE THREE-PASS BUILD HELD, AND THE HAND-OFF IS WHY.** One uncommitted file, three agents, small incremental `Edit` appends
  throughout; **no content-filter kill in any pass and nothing lost.** What the hand-off had to carry was the resume **POINT**, not the
  resume page: pass C opened **mid-leaf on p. 147** with all nine of that leaf's register already written, no new page marker owed and
  one marginale explicitly reserved — and the hand-off said so in exactly those terms, per note, not in a summary. ⛔ **What nearly went
  wrong is the rule to keep:** pass B banked *"reply 20 answers arg. 20"* and *"whether anything follows the replies is UNMEASURED"* as a
  **labelled prediction**. Both were then checked and one of them was wrong in a way no audit could catch. **Had the prediction been
  written as a finding, the chunk would have been short by a whole structural unit and would have parsed clean.** ▶ **A hand-off states
  measurements as measurements and predictions as predictions, and the receiving pass measures every prediction.** ⭐ **The three-pass
  build was for this 21-page outlier only; `q2-a3` onward is the normal one-agent cadence.**
  **(c) ⭐⭐ BOUNDARY 3 (p. 156) IS A LEAF EDGE, split 0/5** — `ARTICULUS III.` stands at the very head of p. 156 with its subtitle and its
  own numbered opener, and all five of that leaf's notes anchor in its body, so `q2-a2` owns nothing of it and **`q2-a3` inherits
  NOTHING.** p. 156 was extracted ALONE and read first (the standing order, paying again); ⚠ **the raw prints p. 156's numeral `136`** —
  the worn-`5`-reads-as-`3` class — so the raw alone would have left the heading's leaf ambiguous.
  **(d) ⭐⭐ NUMERAL SIGLA FOR THE PRINTED EDITIONS ARE REAL IN THIS WORK.** p. 150 n. 2's `M et 5` was doubted as a damaged letter until
  p. 152 nn. 5 and 9 and p. 154 nn. 3 and 5 settled it (`Ex D et 1, 2, 3`, `cum 1, 2, 3, 4`, `M 1, 2, 3, 4`): Quaracchi sigles this work's
  printed editions by arabic numerals beside the letter sigla for the codices. **Transcribed as printed, expanded in the English only.**
  ⛔ **Do not read a bare numeral in this work's apparatus as a damaged letter.**
  **(e) ⭐ A THIRD SIDE OF *vacare*, AND THE THIRD TRANSLATOR'S NOTE.** p. 154 has two sites governing **`ab` + ablative**
  (*ab ecclesiasticis occupationibus vacant,* Augustine's and then Bonaventure's own) — "free FROM", which neither `tr-vacare` (dative,
  free FOR) nor `tr-vacare-2` (absolute, at leisure) covers. **`tr-vacare-3` written, anchored in the ENGLISH ONLY**, keeping the same
  English root as the "free for" sites so the reader sees one Latin word turning on its preposition. **Three `tr-` notes in one chunk,
  a corpus first.** ⚠ `polish-style-scan.py` was fixed to exempt `tr-` labels from its V5LABEL page-qualified check, which they were
  always meant to be. ⚠ **A `[^…]` token written literally in `## Notes` prose trips V5NOTES — quote the label in backticks.**
  **(f) ⛔ AN *ADDITAMENTUM* THAT STRADDLES THE BOUNDARY IS NOT THIS CHUNK'S TO DECIDE.** p. 155 n. 8 records nine authorities the editors
  judge *non genuinum* and relegate *ad calcem.* Measured: it opens below p. 155's register under its own marginale, continues in
  **p. 156's LEFT footer block beneath Articulus III's body**, and **breaks off mid-clause at p. 156's foot**; pp. 157–158 carry none.
  **NOT transcribed** — the editors' *ad calcem* is not this articulus's foot, a 134–155 span cannot own p. 156, and the corpus's one
  precedent (`bon-hex-c23`, an anchored apparatus entry) was **Wilson's own ruling on a case that closed on its own leaf.** Nothing is
  lost meanwhile: n. 8 states its existence, extent and the editors' reasoning verbatim. **`q2-a3` reads p. 156's left block; the
  work-close gate settles it.**
  **(g) ⚠ BUILDING A CHUNK CHANGES WHAT OTHER CHUNKS' CITATIONS RESOLVE TO — AND ONE OF THE NEW ONES IS PROVABLY WRONG.**
  `bon-hex-c7`'s `supra pag. 149, nota 8` now lands here, **but p. 149 carries six notes**, so it is the bare-`pag. N` tome-inheritance
  artefact now *looking* resolved; `bon-don-c8`'s `pag. 154` is the same shape with no arithmetic check. **Read the citations.tsv diff
  for INBOUND lines, not only for your own.** Gutters 148 **1352** · 149 **1169** · 150 **1381** (the chunk's only genuine SKEW leaf,
  ~21 px monotonic drift — the stacked-region signature is outlying slices against a stable rest) · 151 **1160** · 152 **1376** (the
  default sat on the right sub-band alone) · 153 **1144** · 154 **1420** · 155 **1158**. Also: p. 148's marginale prints
  `Determinator.` and p. 153's beside section **V.** prints `Censura quarta.` — both as printed, neither normalised.
- **✅ `bon-qpe-q2-a3` IS BUILT (pp. 156–165, 82 entries, zero `[?]`, 2026-09-16).** Transferable findings only:
  **(a) ⭐⭐ THE `q2-a2` ADDITAMENTUM RECORD WAS WRONG IN ONE PARTICULAR, AND THE GUTTER IS WHY.** It does not break off at p. 156's foot:
  it continues at the **head of p. 156's RIGHT footer block** and closes there (*Ex his igitur … veritas probatur.*), above that leaf's nn. 1–5.
  `q2-a2` read the left block's foot and stopped at the white under it. ▶ **A footer passage that "breaks off" at a left-block foot must be
  looked for at the head of the right block before it is called truncated** — the same test as a gutter runover. Disposition still the
  work-close gate's; not transcribed. **(b) Replies answer the OPENING series** (16 for 16, every lemma checked) — which here argues the thesis
  the *Respondeo* rejects; the `Cᴏɴᴛʀᴀ` is conceded. Score in this work: `q1` Contra, `q2-a1` Sed contra, `q2-a2` opening, `q2-a3` opening.
  **(c) Boundary 4 (p. 166) LEAF EDGE 0/10**; the raw prints p. 165 as `163`. **(d) *vacare*: five sites** (dative ×3 incl. reflexive
  *sibi vacando*, `ad` + acc. ×1, absolute *vacatio* ×2) — **all covered by `tr-vacare`/`tr-vacare-2`; no fourth note.** A new construction
  (*ad ista vacari*) on an already-noted SIDE does not earn a note. *otium* likewise contextual ("idleness" / "spiritual leisure").
  **(e) Gutters** 156 **1392** · 157 **1208** · 158 **1343** · 159 **1229** · 160 **1334** · 161 **1237** · 162 **1361** · 163 **1181** · 164 **1339** ·
  165 **1143** — on 158/160/164/165 the `colcrop` default sat on ONE sub-band of a heavy centre rule (160 and 164 with tight 1–2 px window
  spreads, i.e. confidently wrong); band midpoint adopted. Ruling 5 met once (p. 158 n. 11, internal). Inbound `bon-brev-p2-c10`
  `supra pag. 161, nota 2` now resolves here and is right.
- **✅ `bon-qpe-q3-a1` IS BUILT (pp. 166–171, 55 entries, zero `[?]`, 2026-09-17).** Transferable findings only:
  **(a) ⭐⭐ BOUNDARY 5 (p. 171) IS A SHARED LEAF, split 3/5** — the first mid-leaf articulus break in this work since boundary 1. Art. I closes in
  p. 171's right column; `ARTICULUS II.` stands full measure below with an UNANCHORED subtitle (*De continentia viduali servanda et vovenda*)
  and an unanchored opener; nn. 1–3 are Art. I's, nn. 4–8 Art. II's fundamenta 1–5. **The footer block break (6/2) is not the ownership break** —
  anchors only. `q3-a2` opens at the heading, no runover in. Extracted alone and read first (the standing order, paying again).
  **(b) Replies answer the `Cᴏɴᴛʀᴀ`** (15 for 15; numbered `2. 3.` jointly); the *Respondeo* concedes the fundamenta. Score: `q1` Contra,
  `q2-a1` Sed contra, `q2-a2` opening, `q2-a3` opening, `q3-a1` Contra — **no pattern; keep checking lemmata.** p. 167 n. 4: the editors
  ORDERED the arguments by the order of the replies (the codices disagree).
  **(c) ⭐ Q. III REGISTER, as applied (no collision here):** *pudicitia* → purity · *castitas* → chastity · *continentia* → continence
  (*continere* → "to contain oneself", one root because Contra 15 argues from the pair) · *sanctimonia* → holiness. ***puritas*/*munditia*
  absent**, so "purity" was not forced. Reply 15 is Bonaventure's own definition of the pair (*pudicitia … castum usum, continentia … castam
  cessationem ab usu*) and calls Art. I's *continentia coniugalis* *magis proprie coniugalis pudicitia*; the English keeps "conjugal continence"
  where it is printed — for the WORK-CLOSE gate. Also: *coniugium* wedlock / *matrimonium* matrimony / *nuptiae* marriage; *libido* lust;
  *indulgentia* indulgence vs *venia* pardon; *quies ordinata* "ordered rest".
  **(d) No *vacare*, no tr- note. Ruling 5 once (p. 168 n. 12, internal `fundam. 3`).** p. 168 n. 3 prints `Vers. 8.` for Gen. 1:28 — a Quaracchi
  slip transcribed as printed. Resolver artefacts: `II. Sent. pag. 671` → `tom5` forward; `ibid. a. 2` after a d. 26 → d. 31 chain misattached;
  `II. Sent. d. 30. seq. et IV. d. 31.` → II:d31. Inbound `bon-brev-p3-c6` / `bon-red` now resolve here, both right.
  **(e) Gutters** 166 **1373** · 167 **1158** · 168 **1443** · 169 **1155** · 170 **1377** · 171 **1155** — defaults within 5 px on every body leaf.
- **✅ `bon-qpe-q3-a2` IS BUILT (pp. 171–175, 35 entries, zero `[?]`, 2026-09-17).** Transferable findings only:
  **(a) ⭐⭐ BOUNDARY 6 (p. 175) IS A SHARED LEAF, split 1/9** — the second consecutive mid-leaf articulus break. Reply 9 heads both columns and
  closes with n. 1 (*apparebit*); `ARTICULUS III.` full measure, subtitle *De sanctimonia virginali* UNANCHORED, opener unanchored; nn. 2–10 are
  Art. III's, **n. 5 runs over the gutter** (Art. III's to log). Extracted alone and read first (the standing order, paying again). Hand-off p. 171
  (3/5) re-derived and right in every particular.
  **(b) Replies answer the `Sᴇᴅ ᴄᴏɴᴛʀᴀ`** (9 for 9 against 10 fundamenta); an *Epilogus* and *Concedendum est igitur* concede the fundamenta before
  the replies. Score: `q1` Contra, `q2-a1` Sed contra, `q2-a2`/`a3` opening, `q3-a1` Contra, `q3-a2` Sed contra — still no pattern; the reply COUNT
  matching one series is the fastest first test, the lemmata the proof.
  **(c) ⭐ THE Q. III REGISTER COLLIDES, AS PREDICTED: *munditia* → "cleanness"** (p. 173, once, FORCED — "purity" is *pudicitia*'s). **And *puritas*
  appears twice in Art. III's arguments on p. 175** — `q3-a3` needs a third word ("pureness" the named candidate); the WORK-CLOSE gate should rule
  *pudicitia / munditia / puritas* as one triple. Also new and kept apart: *commodum* → the advantageous, *iucundum/iucunditas* → the joyful/joyfulness
  (the Epilogus's *honesti / commodi / iucundi* against the *Respondeo*'s *honestum / conferens / delectabile*); *dictamen naturale* → "the dictate of nature".
  **(d) No *vacare*, no tr- note. Ruling 5 once, EXTERNAL** (p. 174 n. 4 `II. Sent. d. 9. q. 5. fundam. 3` → "*fundamentum* 3"). *Patri luminum* in
  Augustine → "Father of lights" (Douay, as `bon-don-c1`). p. 174 n. 3's Greek (τὸ πάθος ἐγκεχρωσμένον τῷ βίῳ) is garbage in the raw — plate only.
  p. 174 n. 4 prints an editors' `[? A terrenae]` — transcribed, not our flag. Raw misnumbers reply 5 as `3.` and p. 173 as `178`.
  **(e) Resolver artefacts for the gate:** a Scripture `ibid. v. 35` inherits a preceding `IV. Sent.` crossref (p. 173 n. 1); `ibid. c. 8` after an
  Aristotle locus inherits the preceding `pag. 167` (p. 174 n. 3); `quaest. praeced.` / `art. praeced.` / `infra a. 3. solut. ad 11.` not parsed.
  Inbound `bon-hex-c5` `supra pag. 174, nota 3` now resolves here and is right. **(f) Gutters** 171 **1155** · 172 **1381** (default 1371 on a
  14 px run on the left sub-band — midpoint adopted) · 173 **1173** · 174 **1364** · 175 **1169**.
- **✅ `bon-qpe-q3-a3` IS BUILT (pp. 175–179, 40 entries, zero `[?]`, 2026-09-17) — CLOSES QUAESTIO III.** Transferable findings only:
  **(a) ⭐⭐ BOUNDARY 7 (p. 179) IS A SHARED LEAF, split 4/5** — the third consecutive mid-leaf break, and the first mid-leaf QUAESTIO break. Replies 8–11
  close in both upper blocks (nn. 1–4); `QUAESTIO IV.` + subtitle *De obedientia* (UNANCHORED) + a two-column three-part opener (unanchored) + `ARTICULUS I.`
  + subtitle (UNANCHORED) follow full measure; nn. 5–9 are Q. IV Art. I's (n. 5 = its textual note), **n. 6 runs over the gutter**. `q4-a1` takes the
  heading + opener and **adds division 4 to the registry**. On a leaf that opens a quaestio the default gutter is wrecked (1197/40 px) — **measure each region**
  (1201 above, 1192 below). Hand-off p. 175 (1/9, n. 5 gutter) re-derived and right in every particular.
  **(b) Replies answer the `Sᴇᴅ ᴄᴏɴᴛʀᴀ`** (11 for 11 against 12 fundamenta, whose opener announces *auctoritate, exemplo et ratione*). Score: `q1` Contra,
  `q2-a1` Sed contra, `q2-a2`/`a3` opening, `q3-a1` Contra, `q3-a2`/`a3` Sed contra. **The labelled prediction (reply 11 per p. 174 n. 4) MEASURED TRUE.**
  **(c) ⭐ *puritas* → "pureness" at all four sites (FORCED)** — and p. 179 reply 8 (*ratione tamen puritatis et munditiae maior est in virginitate*, against
  *pudicitia coniugali*) is the sentence that proves the triple must stay three words. *munditia* → cleanness ×3, *immunditia* → uncleanness. Also kept apart:
  *decor* comeliness / *pulcritudo* beauty; *coitus* coition (vs *concubitus* intercourse); *per interemptionem solvenda* "to be solved by destruction";
  I Tim. 1:5 *de corde puro* left in Douay ("pure heart", adjective *purus*) — for the gate with the triple.
  **(d) No *vacare*, no tr- note, ruling 5 not met.** p. 177 reply 1 prints `oum` (failing `c`) → *cum*.
  **(e) ⚠ BOTH NEW INBOUND RESOLUTIONS ARE WRONG:** `bon-hex-c9` `(tom. 12. pag. 178)` is Surius (bare-`pag. N` tome artefact); `bon-itin-c1`
  `supra pag. 179, nota 9` is the right page but **Q. IV's note** — the resolver cannot tell which chunk on a shared leaf owns note *n*; `q4-a1` re-reads it.
  Own artefacts: `loc. cit.` (p. 175 n. 4) → IV Sent. crossref; `ibid. q. 1` → q. 2 (p. 178 n. 2); `Seq. locus ibid. c. 7` → Matt. 12:50 (p. 178 n. 3).
  **(f) Gutters** 175 **1169** · 176 **1356** (default 1361 on 48 px on the right sub-band — midpoint adopted) · 177 **1166** · 178 **1418** · 179 **1201**.
- **✅ `bon-qpe-q4-a1` IS BUILT (pp. 179–183, 36 entries, zero `[?]`, 2026-09-17) — OPENS QUAESTIO IV.** Transferable findings only:
  **(a) ⭐⭐ BOUNDARY 8 (p. 183) IS A SHARED LEAF, split 1/7** — the fourth consecutive mid-leaf break. Reply 10 closes both upper blocks (n. 1); `ARTICULUS II.`
  full measure, subtitle UNANCHORED (prints *se astringat* where the opener prints *astringat se* — as printed), opener unanchored; nn. 2–8 Art. II's, **n. 4 runs over
  the gutter**. Extracted alone and read first. Hand-off p. 179 (4/5, n. 6 gutter) re-derived and right in every particular. **Registry division 4 added.**
  **(b) Replies answer the `Sᴇᴅ ᴄᴏɴᴛʀᴀ`** (`1. 2. 3.` jointly, then 4–10). ⚠ **Both series number TEN, so the count test is SILENT here** — only the lemmata decided.
  Score: `q1` Contra, `q2-a1` Sed contra, `q2-a2`/`a3` opening, `q3-a1` Contra, `q3-a2`/`a3` Sed contra, `q4-a1` Sed contra. The opener's *de humilitate* is exact (Q. I).
  **(c) ⭐ FORCED — *ius* and *lex* INTERLEAVE and are kept apart: *ius naturale* → "natural right", *ius naturae* → "the right of nature", *ius gentium* → "the right of
  nations"; *lex naturalis* → "the natural law", *lex naturae* → "the law of nature".** The article does not mark a distinction (fund. 9 argues from *legis naturae* for a
  *ius* thesis); the English keeps the Latin visible without inventing one. ⚠ **"*dominium potentiae seu praesidentiae*" → "ownership of power or presidency" KEPT per register
  but STRAINED** — the first site in the work where *dominium* plainly means political rule; for the WORK-CLOSE gate with `q2-a1`'s ownership/lordship item. Also: *praelatio*
  prelacy · *subiectio* subjection · *imperare/imperium* command · *regimen* government · *gubernatio* governance · *obtemperare* comply · *dictamen* dictate · *gradus* rank ·
  *arduum* the arduous · *servus* servant (Exod. 21:20 Douay "bondman" adjusted).
  **(d) No *vacare* (*evacuare* is not *vacare*), no tr- note. Ruling 5 once, EXTERNAL** (p. 181 n. 2 `II. Sent. d. 44. a. 2. q. 2. fundam. 5`). **Ruling 2: Ps. 4:7 keeps "lumen"**
  (p. 180 n. 16). p. 182 n. 6 prints `Iob 24, 5` for Job 26:5 — a Quaracchi slip, confirmed at 2.5×, transcribed as printed. p. 182's raw body is near-useless; set from the plate.
  **(e) ⭐ ONE PAGE-CROSSING RUNOVER** (p. 181 n. 7 → head of p. 182's left block, unindented) plus four gutter runovers. **Inbound:** `bon-itin-c1` `pag. 179, nota 9` is now
  `page-multi` (q3-a3+q4-a1 — right chunk in the set, owner unpicked); `bon-brev-p7-c6` / `bon-itin-c5` `pag. 180` right; ⚠ `bon-brev-p4-c1` `pag. 183, nota 3` → here but is
  **`q4-a2`'s** (Anselm); `bon-hex-c6` `(pag. 180)` = Jourdain (artefact). Own artefacts: cross-note `ibid.` inherits body Scripture (p. 179 n. 6 → Deut. 17) or a preceding
  *Sent.* crossref (p. 181 n. 4, p. 182 n. 2 → II d. 44). **(f) Gutters** 179 **1192** (Q. IV body) · 180 **1427** (default 1425; midpoint) · 181 **1208** · 182 **1401** · 183 **1195** (Art. I rows) / **1190** (Art. II).
- **✅ `bon-qpe-q4-a2` IS BUILT (pp. 183–189, 51 entries, zero `[?]`, 2026-09-17).** Transferable findings only:
  **(a) ⭐⭐ BOUNDARY 9 (p. 189) IS A SHARED LEAF, split 1/5 — and Art. III's OPENER IS ANCHORED, which no other articulus opener in this quaestio is.**
  Replies 18–20 close in both upper blocks (n. 1 at *gubernantis*); `ARTICULUS III.` full measure, subtitle *De obedientia summo Pontifici debita* UNANCHORED, but the opener
  *Ultimo quaeritur … quod omnes obediant uni*² carries the article's textual note (*Hic articulus exhibetur a codd. D E.*). ▶ **"The opener is unanchored" had held for four consecutive boundaries in this work and is
  NOT a rule — read the opener's own line each time.** `q4-a3` owns p. 189 nn. 2–6; no runover crosses that leaf's gutter. Extracted alone and read first. Hand-off p. 183 (1/7, n. 4 gutter) re-derived and right in every particular.
  **(b) ⭐⭐ REPLIES ANSWER THE OPENING SERIES, 20 for 20 — and here the COUNT TEST and the lemmata agree** (20 arguments *quod non*, 13 *fundamenta* conceded). ⚠ **The run-head marginalia SWAP SIDES with the argument's polarity:**
  `Ad opposi-tum.` stands beside the OPENING series here and `Fundamenta.` beside the `Sᴇᴅ ᴄᴏɴᴛʀᴀ`, the mirror of `q4-a1` one articulus earlier — **the marginale names the series' ROLE, not its position, so it is a witness to
  which series is which and never to which one the replies answer.** Score: `q1` Contra, `q2-a1` Sed contra, `q2-a2`/`a3` opening, `q3-a1` Contra, `q3-a2`/`a3` Sed contra, `q4-a1` Sed contra, `q4-a2` opening.
  **(c) ⭐ THE *replicatio* FORECAST CHECK PAID AND CAME BACK EMPTY.** Every forward-pointing note in the chunk (p. 183 n. 4, p. 185 n. 8, p. 187 n. 3) points inside this article's own body; measured on the plate, nothing
  stands between reply 20 and `ARTICULUS III.` ▶ **A negative measurement is a finding worth writing** — it is what makes the next chunk's silence readable.
  **(d) ⭐ FORCED: *necessitas coactionis* vs *necessitas tentionis* → "necessity of coercion" / "necessity of holding"** (reply 1; the printed word is *tentionis*, read at 2.5×, not *retentionis*). Also strained: *ordo dignativus*
  → "the order of deigning". ***dominium* does not occur in this chunk**, so `q4-a1`'s strained *dominium potentiae* site gains no second witness; *proprietas* → property is kept off "ownership". **No *vacare*, no *lumen*, no tr- note.**
  Ruling 5 once, EXTERNAL (p. 184 n. 2 `II. Sent. d. 21. a. 3. q. 2. fundam. 2`). p. 183 arg. 5 prints `5 Item` with no point after the numeral (as printed, normalised in the body and recorded).
  **(e) ⚠ A LOUD GUTTER FAILURE AND FOUR QUIET ONES.** p. 188's `colcrop` default was **1376 on a 7 px run** — rejected outright; the two flanking low-ink runs put the rule island at 1349–1353 → **1352**. On pp. 184, 185 and 187
  the default sat on one sub-band and the band midpoint was taken. Gutters 183 **1190** (Art. II) · 184 **1330** (~6 px skew) · 185 **1145** · 186 **1397** · 187 **1141** · 188 **1352** · 189 **1162** (Art. III's body).
  **(f) Inbound:** ⭐ `bon-brev-p4-c1` `pag. 183, nota 3` (Anselm) went from a false `chunk` on `q4-a1` to **`page-multi` q4-a1+q4-a2** — right chunk in the set, owner unpicked, exactly as `q4-a1` predicted; `bon-brev-p3-c1`
  (p. 188 n. 6), `bon-brev-p5-c9` (p. 186 n. 1) and `bon-praec-c1` (p. 187 n. 2) land here and are RIGHT; ⚠ `bon-qsc-q4`'s two bare `pag. 186` lines are the tome-inheritance artefact and are WRONG. Own: 49 records,
  zero dangling, zero unresolvable, zero QA flags of ours; QA 201 unchanged. Unparsed: `supra q. 2. a. 3. ad 12.` (verbal back-reference) and the Benedictine `In regula c. 68`.
- **✅✅✅ `bon-qpe-q4-a3` IS BUILT (pp. 189–198, 77 entries, zero `[?]`, 2026-09-17) — THE WORK'S LAST CHUNK; THE *DE PERFECTIONE EVANGELICA* IS COMPLETE (pp. 117–198).** Transferable findings only:
  **(a) ⭐⭐⭐ THE WORK ENDS ON p. 198 UNDER AN ORNAMENT WITH NO COLOPHON, AND p. 199 IS THE BREVILOQUIUM HALF-TITLE — RE-VERIFIED ON THE PLATE BEFORE THE SPAN WAS PULLED.** Reply 16 closes at ~⅓ of the leaf, register to ~68 %,
  ornamental squiggle rule, rest white. Fixed POSITIVELY from p. 199, never from white space — the frozen rule observed at the one place in the work where breaking it would have been irrecoverable. p. 198's running head is a
  **fifth, shorter variant** (`QUAEST. DISP. DE PERFECT. EVANG. Q. IV. A. III.`), as printed.
  **(b) ⛔⛔ THE MINI-PILOT'S "p. 198 n. 3 is the 1890s dissertation" WAS WRONG IN ITS LABEL, AND THE CONTENT CLAIM WAS EXACT.** n. 3 is three lines (*Respicitur Ioan. 10, 16, et superius Matth. 18, 10, una cum Cant. 3, 11.*),
  answering reply 16's *ad ovile summi Pastoris*³. The dissertation begins **below it as a fresh indented paragraph carrying NO superscript** (read at 4× against n. 3's clear ³), fills the rest of the left block and closes at
  the head of the right. It is therefore the frozen `bon-sent-II-proem` class and is rendered under **`p198-nota`, anchored after the body's final word in BOTH languages**, literally and in full. ▶ **A planning note that names
  an entry by its NUMBER has not measured the number** — the pilot read the leaf's last numeral and inferred the label. ⚠ `polish-style-scan.py` was extended to exempt `p<page>-nota` from V5LABEL exactly as it already exempts
  `tr-`; `check-vol5-apparatus.py` needs nothing (its ownership scan keys on numerals, so the nota is counted as an entry and owns no footer number). **`KNOWN_TOTALS[198] = 3`, not 4.**
  **(c) ⭐ THE REPLIES ANSWER THE `Sᴇᴅ ᴄᴏɴᴛʀᴀ`, 16 for 16, with the COUNT TEST DECISIVE** (24 fundamenta against 16) **and the lemmata agreeing.** ⚠ The run-head marginalia swap BACK — `Fundamenta.` on the opening series and
  `Ad oppositum.` on the `Sed contra`, the mirror of `q4-a2` and the same as `q4-a1`: **three consecutive articuli of one quaestio, labels alternating.** **FINAL SCORE FOR THE WORK: q1 Contra · q2-a1 Sed contra · q2-a2/a3 opening ·
  q3-a1 Contra · q3-a2/a3 Sed contra · q4-a1 Sed contra · q4-a2 opening · q4-a3 Sed contra — ten chunks, NO PATTERN, and the work closes without one. Keep checking lemmata in Vols VI–X.**
  **(d) ⭐ THE *replicatio* FORECAST CHECK PAID A SECOND TIME AND CAME BACK EMPTY** — p. 192 n. 3's *supra Quaest. de Paupert. pag. 155, in fine replicationis* points BACKWARD at `q2-a2`'s own unit; nothing stands between reply 16
  and the ornament. **A negative measurement is what licenses a work-close gate to treat the corpus as complete.**
  **(e) ⭐ FORCED: *ius canonicum* → "canon right", because the Epilogus builds the *ius*/*lex* figure deliberately** — p. 195 sets *legi naturae et legi scriptae* against *iuri pontificio et iuri canonico* in one four-member chain,
  so `q4-a1`'s *ius*→right / *lex*→law ruling cannot be relaxed for the phrase that has a fixed English name. Cost conspicuous (opener, transition, Epilogus). STRAINED: ***Antistes* → "Prelate"** (Conclusio, once; *praelatus* absent
  there). ***dominium* and *proprietas* do not occur**, so `q4-a1`'s strained *dominium potentiae* site closes the work with NO second witness. Ruling 5 met **twice**, both inside `p198-nota`, both quoted. **Ruling 2 met on BOTH
  sides in one sentence** (p. 195 Cyprian: *multi radii… sed unum* **lumen** against *Ecclesia Dei* **luce** *perfusa*) — one bare "lumen" in ten printed pages; record it. *intellect-* ZERO on the span; `vaca`/`quie`/*otium* ZERO.
  **(f) ⚠ GUTTERS: one loud failure and one skew leaf.** p. 195's default was **1137 on a 13 px run**, sitting on the LEFT sub-band alone (1125–1145) of a rule peaking 696 — true band 1125–1179, midpoint **1152**, 15 px out.
  p. 196 is **SKEW, 17 px** (slices 1371–1432 head, 1388–1451 foot), so its whole-body default 1418 is the FOOT's value; one split suffices → **1410**. Others 189 **1162** · 190 **1345** · 191 **1170** · 192 **1347** · 193 **1106** ·
  194 **1410** · 197 **1165** · 198 **1350**. **Seven runovers, all gutter-crossing** (incl. **`p.198 nota:gutter`, the first non-numeric ledger label in Vol V**), **zero page-crossing**; ⚠ p. 196 does NOT forward.
  **(g) ⭐⭐ AT A WORK'S LAST CHUNK THE INBOUND CHANGES ALL RUN ONE WAY: `forward` → `chunk`.** Three records changed and **all three are right**, all citing p. 195 n. 7 (`bon-brev-p5-c5`, `bon-brev-p6-c12`, `bon-hex-c22`); the
  Hexaemeron one names *in fine* and the end of that note IS Ambrose applying the ark's summit to the human head, which is exactly what a note on *De partibus animalium* wants. Own: 89 records, zero dangling/unresolvable/ambiguous,
  zero QA flags of ours; QA 201 unchanged, build **2113**. ⭐ **`p198-nota` is itself a citation source and eight of its loci resolve.** ⚠ New resolver class for the gate: **a NAMED-WORK reference to a chunk we hold is not parsed**
  (*Breviloquium p. VI. c. 10. et c. 12*, *Hexaëmeron sermo 22* → `bon-brev-p6-c10/c12`, `bon-hex-c22`, all deployed, all silent). ⭐ Negative result: Gratian's `Dist. 21.`/`Dist. 22.` and sixteen `C. <incipit> (N.)` canons
  produced **no false Sentences crossrefs** — the one place this work's canon-law density could have manufactured them.


- **⭐⭐⭐ THE WORK-CLOSE REGISTER RULINGS — WILSON, 2026-09-17. All seven ruled in one sitting off a single evidence sheet; SIX HELD WHAT THE CHUNKS BUILT, ONE CHANGED THE TEXT. These are now the work's settled register; do not re-open them.**
  **(1) THE PURITY TRIPLE STANDS AS BUILT: *pudicitia* → purity · *puritas* → pureness · *munditia* → cleanness** (*castitas* → chastity, separately attested in all three `q3` chunks). Decided on `q3-a3` p. 179 reply 8, where *munditia*, *pudicitia coniugalis* and *puritatis et munditiae* stand in ONE sentence: three Latin words in one clause force three English words, and the natural-English swap (*puritas* → purity, *pudicitia* → chastity) collides with *castitas*. "Pureness" is the price of the parallel and Wilson paid it knowingly. ▶ ***purus* (I Tim. 1:5) → "pure heart"** in Douay's shape — the ADJECTIVE does not join the triple. 0 lines changed.
  **(2) ⭐ *dominium* IS SPLIT BY SENSE — THE ONLY RULING THAT CHANGED TEXT: "ownership" for the property sense (`q2-a1` p. 131 *usum… non dominium*), "LORDSHIP" for political rule (`q4-a1` p. 181 *dominium potentiae seu praesidentiae* → "lordship of power or presidency").** ▶ **The argument that decided it was the CENSUS, not the sense: two sites in 82 printed pages, one per sense**, so the one-word rule was being kept for a word the work barely uses. A split that costs 2 Latin + 2 English lines is cheaper than a strained rendering standing in a *Respondeo*. ⛔ **The general lesson: before defending a one-word rule, COUNT THE SITES — the cost of a split is a function of n, and at n=2 the rule is protecting nothing.** Applied 2026-09-17 in `q4-a1` (body + status line + Notes bullet).
  **(3) *ius*/*lex* → "right"/"law" HELD, INCLUDING *ius canonicum* → "canon right".** 83 *ius*-forms; only the eight *ius canonicum* read unidiomatically, and `q4-a3` p. 195's Epilogus chains all four members (*legi naturae* · *legi scriptae* · *iuri pontificio* · *iuri canonico*). **The carve-out was refused because it would flatten the one sentence the distinction was built for** — contrast (2), where no such sentence existed. 0 lines changed.
  **(4) "CONJUGAL CONTINENCE" LEFT AS PRINTED, NO NOTE:** `q3-a1`'s title follows *pudicitia*, its ~14 argument sites follow *continentia*, and **reply 15 reconciles them in Bonaventure's own voice** (*quae magis proprie coniugalis pudicitia dicitur*). ▶ **Where the text explains its own asymmetry, a translator's note is redundant** — the `tr-` mechanism is for what the Latin holds together, not for what the author already unpacks.
  **(5) *Antistes* → "Prelate" (capitalised) KEPT** at its one site (`q4-a3` p. 194 Conclusio, *summum et primum Antistitem*); *Pontifex*/*sacerdos*/*episcopus*/*hierarcha*/*primates* are all taken, and the capital carries the distinction against the chunk's eight lower-case *praelatus* sites.
  **(6) *necessitas tentionis* → "necessity of holding" and *ordo dignativus* → "the order of deigning" KEPT, no notes** (`q4-a2` p. 186). ▶ **The strain is Bonaventure's coinage, not a translation artefact, and a literal rendering is the honest one**; "condescension" was rejected as importing a word he did not use and a modern pejorative.
  **(7) THE pp. 155–156 ADDITAMENTUM IS NOT TRANSCRIBED — LEFT AS `q2-a2` p. 155 n. 8 DESCRIBES IT.** ▶ **The distinguishing fact against the `bon-hex-c23` precedent is the LEAF, not the content**: hex-c23's additamentum closed on the leaf it opened on, this one straddles the Art. II / Art. III boundary and belongs to neither chunk. ▶ **What licensed leaving it: n. 8 already prints, in both languages on the live site, the addition's existence, its extent (nine authorities), its contents and the editors' *non genuinum* reasoning** — the reader loses the nine texts, not the knowledge that they exist. ⛔ Not a precedent for suppressing an editorial appendix that has NO such note.
  ▶ **PROCEDURE THAT MADE THIS CHEAP, and worth repeating at every work-close gate: one read-only agent compiled an evidence sheet FIRST — per item, the site count by chunk, the decisive quoted sentence in both languages, the realistic alternatives with their one-line cost, and whether the change is mechanical or per-site. Wilson then ruled seven items in one sitting without opening a file.** The sheet's most useful column was the census: three rulings turned on how many sites there were, not on what the words meant.
- **✅ WORK-CLOSE GATE RUN AND CLOSED 2026-09-17 — ZERO TEXT DEFECTS** (`manual-review/vol5-perfectione-evangelica-workclose-gate.md`; ten chunks, pp. 117–198, **689 apparatus entries**, ONE gate since the shakedown was declined). All eleven boundaries match the frozen record digit for digit and **every page 117–198 is owned exactly once with a contiguous 1..N register, derived from the files**; all seven of Wilson's rulings verified present as ruled; carried rulings 1/2/3/5 and `contuit-` all hold. One repair (`q3-a3` p. 179 n. 3: a **bare `[?]` in an English gloss** of the editors' own `[*?*]` query — the corpus's one live flag in the work; **238 → 237**, ours ZERO) and one stale Notes line in `q2-a1`. Suite: apparatus **162/3,984 all passed** · census rosters **162/162** · style scan **11/6, zero in scope** · **QA 201** · index **1,674 cited / 10,193 backlinks** · build **2,113/2,113**. Pass 4 deleted 83 plates + 60 crops, **~420 MB**. ⚠ **Ruling 3's "eight *ius canonicum* sites" is a whole-FILE count — three are rendered**, all reading "canon right"; ▶ **take every evidence-sheet census over the LIVE REGION.** Committed locally; **NOT pushed, NOT deployed** (both Wilson's hard stops).

### SERMONES SELECTI — mini-pilot run 2026-09-18 (evidence + full detail in `manual-review/sermones-selecti-pilot-scouting.md`)

*Sermones selecti de rebus theologicis*, work 11, book id 14, slug `sermones-selecti`, id prefix
**`bon-serm-`**. English title: **"Selected Sermons on Theological Matters."** **The last work in
Vol V.** p. 533 half-title · p. 534 MEASURED BLANK (0.0005 %) · **body 535–579 (45 pp)** · ends on
**`EXPLICIUNT SERMONES SELECTI.`** set full measure on p. 579 · p. 580 MEASURED BLANK (0.0016 %) ·
p. 581 the unnumbered volume index. Raw band **L86894 → L93513**.
✅✅ **ALL FIVE PILOT DECISIONS RULED (Wilson, 2026-09-18, off the evidence sheet before a chunk
existed — full reasoning in the scouting doc's rulings section). The front is `bon-serm-s1`.**

- ⛔ **THE WORK MAP WAS WRONG: FOUR SERMONS + ONE ANNEXED *TRACTATUS DE PLANTATIONE PARADISI* = FIVE
  CHUNKS**, all spans measured at both ends on the plate: `bon-serm-s1` 535–538 · `s2` 539–553 ·
  `s3` 553–566 · `s4` 567–574 · **`bon-serm-tract` 574–579** (`type: sermo` / `tractatus`,
  `division: 1..5`). **`bon-serm-tract` is a suffix-less slug — census blind-spot class; roster = 5.**

- **⭐⭐⭐ THE FIVE RULINGS — WILSON, 2026-09-18, taken in one sitting off the evidence sheet BEFORE A
  CHUNK EXISTED. These are the work's settled conventions; do not re-litigate them chunk by chunk.**
  **(1) THE TRACTATUS IS THE WORK'S FIFTH DIVISION**, not its own work — decided by p. 574 n. 8's own
  sentence (*Quatuor praecedentibus sermonibus **annectimus** hunc tractatulum, secundum formam valde
  similem sermonibus*), with the shared colophon and the index placement agreeing; the
  *Index alphabeticus*' separate **DPL** siglum was overruled. ▶ **When the edition says in words what
  a unit IS, that outranks how its own back-matter files it — an index is a finding aid, a note is a
  claim.** ⚠ It is a **one-witness text** (*ex unico cod. Tudertino*) collated against Bonelli with
  ~35 improved readings, so expect conjectures note by note (the `bon-qmt-q6-a2` shape) and
  **printed-edition variants named in words** (*Bonelli: …*), not by siglum.
  **(2) *magister* → "teacher" THROUGHOUT SERMO IV, INCLUDING INSIDE Matt. 23:10** — the Douay's
  *"one is your master, Christ"* adjusted to *"one is your teacher, Christ"* on the frozen
  Douay-adjusted-to-Quaracchi rule and the *pietas* precedent, because the sermon argues throughout
  from *docere*/*doctrina*/*discipulus* and quotation and expounding prose must carry one English
  word. *magisterium* → "teaching office"/"mastership" by context. ⛔ **Lombard stays "the Master"**
  corpus-wide; the two never meet in this work. ⚠ **"Teacher in the body, master in the quotation"
  was REFUSED** — it is the shape the *scientia Christi* gate rejected when it declined "quotation
  boundary" as a licence class.
  **(3) SERMO II (15 pp) AND SERMO III (14 pp) ARE BUILT IN TWO SEQUENTIAL PASSES EACH**, one
  uncommitted file per sermon, `q2-a2` hand-off discipline (**measurements as measurements,
  predictions as predictions, resume POINT not resume page**): pass A heading + Summarium + Pars I,
  pass B the rest + audits + both commits, committed only when B closes it at Tier 2. Sermones I, IV
  and the Tractatus take one agent each. ⛔ **Splitting either sermon was refused** — Quaracchi cites
  these pieces whole and by name.
  **(4) ONE GATE, AT THE CLOSE (p. 579). NO SHAKEDOWN.** ▶ **The reason generalises: a shakedown is
  worth firing only where it can SEE the work's register loads, and both of this work's — Sermo IV's
  *magister*, the Tractatus's twelve *lumina* — fall after the p. 553 seam.** The register was ruled
  instead, before the first chunk. Deploy boundary = work close = **the end of Vol V**.
  **(5) RULING 2 STANDS UNCHANGED AT ALL ~45 SITES** — see the register bullet below.
- **Form = the reportatio shape** (display heading + italic subtitle + full-measure unanchored
  `SUMMARIUM` + numbered paragraphs + dense marginalia; no *Sed contra*/*Conclusio*), so the whole
  Hexaemeron/*donis*/*praeceptis* block ports. Sermo II's Summarium announces *quinque quaestiones*
  inside Pars I — quaestio-shaped paragraphs with no display heading; find by content.
  ⛔⛔ ~~**Sermo II, IV and the Tractatus close on a printed `— Explicit.`**~~ **— MEASURED OUT,
  2026-09-19. THE TRUTH IS FOUR OF FIVE: SERMONES I, II, III AND IV CARRY IT; THE TRACTATUS DOES
  NOT.** Sermo I's and Sermo III's were found by `s1` and `s3` and the pilot had never claimed them;
  the Tractatus's was claimed by the pilot and **read at 4× across the whole column foot of p. 579 by
  `bon-serm-tract`, which found nothing.** The work ends on the colophon `EXPLICIUNT SERMONES
  SELECTI.` alone. ▶ **The lesson is the shape of the error, not the count: the pilot asserted the
  Explicit for three units and was wrong about the one nobody re-checked, while being silently right
  about two it never mentioned.** An unverified claim that happens to hold for its checked members
  buys no credit for its unchecked ones — **and an absence is only a finding once it has been read
  for; `tract` recorded the negative at a stated magnification, which is what makes it usable.**
- **Boundaries, ALL FOUR MEASURED:** p. 539 LEAF EDGE · **p. 553 SHARED 2/1** (n. 3 = Sermo III's
  anchored subtitle note, runs over the gutter; Sermo III's Summarium fills the leaf and continues on
  554) · p. 567 LEAF EDGE · **p. 574 SHARED 7/2** (n. 8 = the Tractatus's anchored title, n. 9 = ¶ 1).
  ⭐ **p. 553 is a NEW CASE for the p. 498 rule: the incoming body does NOT reach the leaf, yet it
  forwards, because the SUBTITLE is anchored** — restate the rule as *a shared leaf forwards whatever
  the incoming unit anchors on it: body, subtitle or opener*. Subtitle anchors run I no · II yes ·
  III yes · IV no · Tract yes — read the line every time. Both shared leaves' running heads name the
  INCOMING unit.
- ⛔ **`SERMO I.` carries no apparatus anchor — the SIXTH work running.**
- ⛔⛔ **FOOTNOTE NUMERALS FAIL TO PRINT THROUGHOUT THIS WORK — SIX SO FAR, AND THE DEFECT IS NOT
  CONFINED TO ONE SORT.** `s3` met four and all four were an **`n. 4`** (p. 558's wholly blank, the
  entry standing indented between nn. 3 and 5 with no numeral at all; pp. 560 / 563 / 566 a glyph
  fragment), which looked like one defective sort. **`s4` then met `n. 7` at p. 570 and `n. 13` at
  p. 573 — so the `4`-only reading was an artefact of a four-item sample, and the real class is ANY
  numeral.** ⚠ **Corrected 2026-09-19; the narrower claim stood for one chunk.** Each was settled by
  content plus sequence on the plate. ▶ **It is invisible to every tool, because Vol V's raw has no
  footnote numerals to begin with** — only the band shows it. **When a register seems to skip a
  number, look for an unnumbered or fragmentary indented entry in the sequence position before
  concluding a miscount.** ⭐ And the correction is itself the lesson: *a run of defects sharing one
  value is evidence about the run, not yet about the mechanism* — four of a kind out of four is a
  sample, not a pattern. Cf. the `II`→`H` flattening, a genuine typeface fact one glyph over.
- ✅ **`check-live-flags.py --volume 5` USED TO SCAN ZERO CHUNKS AND PRINT A CLEAN VERDICT — FIXED
  2026-09-19 (`434b6f1`), after being recorded as live TWICE and worked around both times.** The
  script takes a **bare positional volume name**: `check-live-flags.py vol5` → 165 chunks; bare, with
  no argument → the whole corpus. It now validates every argument against the volume list and dies on
  a flag-shaped one, so `--volume 5` can no longer report success on nothing. ⭐ **The lesson outlives
  the fix, and the fix is the proof of it: READ THE DENOMINATOR ON EVERY RUN.** Two other tools were
  caught the same day with the identical shape — `build-citations.py`, whose corpus range was a
  literal `(1,2,3,4,5)` independent of its own `--volumes` flag (adding a volume emitted ZERO records
  for it and still printed a clean summary; the only tell was an unmoved ledger total), and
  `check-vol5-apparatus.py`, whose `--volume vol6` with a SPACE silently scanned vol5 — **the wrong
  volume, not an empty one, with 167 plausible chunks of output.** ⛔ **A tool that takes a volume in
  two places will one day be given it in only one. When a verdict is clean, look at what it counted.** ⚠ And the counter
  counts occurrences **BY LINE**: `s3`'s four new `[?]` flags moved the corpus total 237 → **239**,
  not 245, because all four share one paragraph per language. **A flag delta smaller than the flag
  count is not a discrepancy.**
- ⛔⛔ **THE p. 535 PLATE IS SCANNED MIRROR-REVERSED, and its OCR (raw L86902–87020) is reversed-letter
  garbage.** `ImageOps.mirror()` restores the leaf exactly; the flipped image was written over
  `raw/vision/vol5/p-535.png` at the pilot, and **any `--force` re-extraction brings the mirror back —
  the `s1` builder flips first and says so.** The leaf is set from the plate alone. **Gutter p. 535
  (flipped): 1356**, 63 px band, 24 windows at 0 px spread — a verso-range value on an odd leaf
  because the mirror moves the gutter; right for the image you read, no evidence about the leaf.
  Only p. 535 is affected (checked by numerals and running heads from 536 on).
- **Register, census over the band:** *intellect-* 9 (bare "intellect" = defect) · *vaca-* ZERO and
  ~~noun *quies* ZERO (only verbs and *quietudo*)~~ **— CORRECTED 2026-09-19: noun *quies* is ONE
  site, not zero** — `bon-serm-tract`'s Summarium, p. 574, *anima collocari potest in paradisi
  **quiete*** → "the rest of paradise" (found by the `tract` build; the pilot's raw-side census missed
  it). **The *vacatio*/*quies* pair nonetheless REMAINS UNTESTED in this work, because *vaca-* is
  still ZERO** — one side of a pair cannot test the distinction; record it, do not reopen it ·
  *contuitum* 1 → "contuition" ·
  ⛔⛔ ***fundam.* IS NOT ZERO — THE PILOT'S CENSUS WAS WRONG, and `s2` pass A repeated it before
  pass B caught the site on the plate: p. 552 n. 4 prints `fundam. 3`** (retained as *fundamentum* 3
  under ruling 5, quoted in `bon-serm-s2`'s Notes). ▶ **THE MECHANISM, and it generalises past this
  work: the census was run over the RAW, and Vol V's raw is cascade-fragmented precisely in the
  APPARATUS — which is where ruling 5 lives.** A raw-side census is therefore structurally blind to
  the register items that occur only in footers. **Re-run the `fundam.` census over the BUILT FILES
  for every remaining chunk, and never report a ruling-5 zero off the raw again.** (Same species as
  the `check-live-flags.py --volume 5` finding: a tool's verdict is worthless until you read its
  denominator.) ·
  *pietas* 3 → piety · Collationes rulings bind (*praeceptum*/*mandatum*/*lex*;
  *intellectus*/*intelligentia*).
- **⭐⭐ RULINGS 6 AND 7 — WILSON, 2026-09-19, off a live-region evidence sheet after all five chunks
  were built. BOTH COST ZERO TEXT CHANGES.**
  **(6) THE *DE PERFECTIONE EVANGELICA* PURITY TRIPLE IS RELEASED OUTSIDE ITS OWN WORK — *puritas*
  → "purity" STANDS** at this work's one site (`bon-serm-s2` p. 546, Bonelli's variant *innocentia
  et puritas sive castitas*). **Decided on the census: ONE site, and *pudicitia* — the word the
  triple reserved "purity" for — is ZERO across all five chunks.** At n=1 with the competing word
  absent, the rule protects nothing; this is the *dominium* test, not the *ius*/*lex* test. ⛔ **The
  triple still binds INSIDE *De perfectione evangelica***, where it was forced at four sites against
  a live *pudicitia* — so *puritas* reads "pureness" there and "purity" here, **deliberately, and the
  scope limit is recorded so no later work inherits a phantom rule.** ⭐ The rest of the triple is
  followed here anyway, by the text's own behaviour: *munditia* → "cleanness" at all four sites
  (`s3` ×3, `s4` ×1), *castitas* → "chastity" at three (`s2`).
  **(7) *praeceptor* → "PRECEPTOR" CONFIRMED** at its two sites, both in `bon-serm-s1` (Isa. 55:4
  *ducem ac praeceptorem gentibus* and the exposition glossing *testem*/*ducem*/*praeceptorem*).
  Douay's "master" stays refused: **"the Master" is Lombard's corpus-wide, and ruling 2 spent
  "teacher" on *magister*** — which is the same sermon-cycle. Archaic but exact, and it collides with
  nothing.
  ⭐ **THE GATE'S FINDING, AND IT IS THE *PERFECTIONE* FINDING A THIRD TIME: a work whose register is
  ruled before its first chunk arrives with nothing to change.** Both items the chunks raised were
  already built the way Wilson ruled them. ▶ **The evidence sheet's value is not that it finds
  defects — it is that it converts a builder's judgement call into a recorded decision before the
  call hardens into precedent by default.**
  ⭐⭐ ✅ ***lux* ~37 / *lumen–lumina* ~45 — RULING 2 AT ITS HEAVIEST IN VOL V AND IT STANDS
  UNCHANGED (ruling 5).** All ~45 sites take "lumen"/"lumina"; the **`tr-lumen` note goes at the
  first occurrence of each chunk**, per the frozen convention; the verse test runs at every
  scriptural site (**Ps. 4:7 keeps "lumen"**, **Jas. 1:17 *Patri luminum* → "Father of lights"**,
  `bon-don-c1`). ⛔ **The *lumina* → "lights" carve-out for the Tractatus was REFUSED** — *lux*
  stands in the same treatise (*veritatis lumina et caritatis solatia* against the closing *arma
  lucis*), so it would collide at exactly the sites the ruling protects. **Cost accepted knowingly:
  a transliteration ~45 times in 45 printed pages.**
  **ADOPTED (the work's own vocabulary):** ***magister* → "teacher"** (ruling 2) · *testimonium* →
  testimony / *testis* → witness · *regnum Dei* → the kingdom of God, *parabola* → parable ·
  *corpus Christi* → the Body of Christ, *figura* → figure · *plantatio* → planting, *plantula* →
  little plant, *paradisus* → paradise (never "garden" unless *hortus* is printed), *lignum vitae* →
  the tree of life · *contemplatio*/*meditatio*/*devotio* as the Itinerarium, *excessus* →
  transport · *sapientia* → wisdom.
- **✅ WORK-CLOSE GATE RUN AND CLOSED 2026-09-19 — ZERO TEXT DEFECTS; VOLUME V IS CLOSED** (`manual-review/vol5-sermones-selecti-workclose-gate.md`). Five chunks, pp. 535–579, **456 entries**; boundaries 4/4 digit for digit, every page owned once, registers contiguous; all seven rulings verified as applied (*magister* re-derived over the live region: 45 → teacher 38 / teaching office 4 / master 0). Repairs were documentation only: `s3`/`s4`'s forwarded "five of five on the Explicit" withdrawn (**four of five**), `s3`'s *lumen* count 5 → 7. ⚠ **Ruling 6's "one site" was a LOW count** — *puritas* has two noun sites + *impuritas*, all p. 546, all "purity"; ruling unaffected. ⚠ **The second named-work reference to the Tractatus is in `bon-hex-scholion`, not `bon-don-c1`.** Pass 4 reclaimed ~621 MB; **p. 535's mirror-flipped plate is now deleted — any re-extract brings the mirror back.** ▶ **A sentence about the WHOLE work in a chunk's Notes is a claim for the gate to re-derive, never a finding** — four such sentences said "five of five" and one "closed the question so the gate would not re-open it." Committed locally; NOT pushed, NOT deployed.
- **Registry (when `s1` lands):** `WORKS["sermones-selecti"]` (book 14, `divisionLabel: "Sermones"`,
  initial "S"), a `Sermo ${division}` branch in `buildWorkChunkTitle` and a type-first
  `tractatus → "Tractatus"` beside `capitula`/`scholion`/`opusculum`. Divisions one at a time,
  subtitle verified in place.
- **Plates per unit, never in bulk**; extracted at the pilot: 533, 534, 535 (flipped), 539, 553, 567,
  574, 579, 580, 581.

### Vol V mechanics

- **Offset `pdf = printed + 76`** (verified at printed 174/176/201/320/507/530; PDF
  690 pp). Wired into `tools/extract-pages.py` (`--volume vol5`).
- Two-column → **VOL II OVERRIDE recipe applies.**

  **★ GUTTER RULE (frozen 2026-07-28 — a measurement, never a constant).**
  `colcrop.py vol5 <page>` now **auto-measures** the gutter; vol5 defaults to `auto`,
  and `auto` is accepted explicitly on any volume. It prints the measured `split_x`
  and the width of the low-ink run it found. Pass an explicit split only to override
  a measurement you have already checked.
  1. **Never let the 1660 default stand on Vol V.** Vol V pages are **2571 px** wide at
     450 dpi, so 1660 sits deep inside the *right* column: it pads L with the gutter plus
     right-column text and truncates R to ~970 px. (Vol IV had the mirror-image problem at
     1660 — see the Vol IV bootstrap note.)

     **★★ THE ODD/EVEN PARITY MODEL IS SPENT — DO NOT PREDICT A GUTTER FROM PARITY
     (retired 2026-07-29; this section previously said parity held).** It held for eleven
     pages and then collapsed: p.221 (odd) 1233, p.222 (even) **1319** — below the even
     floor — p.223 (odd) **1241** — above the odd ceiling. The clusters overlap at
     ~1230–1320, and Pars III–IV pushed the range wider still in both directions (p.251 =
     **1160**, 22 px below the old odd minimum; p.252 = **1403**, 12 px above the old even
     maximum). Every one of those measurements is sound. **Judge each page on the low-ink
     run `colcrop.py vol5 <page>` reports, and on nothing else.**
  2. **Measurement is restricted to the BODY ROWS (~45–92% of page height), by design.**
     A page that opens a work, a part, or a distinction carries a **full-width display
     heading that crosses the gutter** and destroys the blank-column run; profiling the
     whole page height then returns *no usable run at all*. Hit on p.201 (prologue), p.219
     (`PARS SECUNDA`), p.241 (`PARS QUARTA`) and p.252 (`PARS QUINTA` — where all four
     upper-page windows failed at 1245–1257 on ~330 px runs while nine body windows agreed
     at 1399–1405). Footer registers and running heads are excluded for the same reason.
     Expect this at **every work and part opening in Vols V–X**.
     **★★ AND A SECOND, SMALLER FORM THIS RULE DOES NOT NAME — found on p. 263, 2026-07-30
     (`p5-c9`): AN ORDINARY `Cap. N.` HEADING SET *INSIDE* A COLUMN WRECKS ANY WINDOW THAT
     LANDS ON IT.** p. 263's `Cap. X.` heading sits ~55 % down the right column — squarely
     inside the default body band — and the 47–60 % window returned **1349 on a 375 px
     run** against a true 1195. The heading is only one column wide, so it does not cross
     the gutter and does not destroy the run outright the way a display heading does; it
     simply floods one side and drags the apparent centre. **Consequence: the 45–92 % body
     window is not a safe default on a leaf where a capitulum opens mid-column — which in
     the Breviloquium is most leaves.** Re-profile over several windows and discard any
     whose run width blows out; the surviving windows will agree. **A ~375 px run is the
     same species of nonsense as p. 248's 251 px and p. 252's ~330 px: far ABOVE the sound
     58–64 px band is as much a failure signal as far below it.**
  3. **★★ A RUN UNDER ~60 px IS SUSPECT EVEN THOUGH THE TOOL ONLY FLAGS UNDER ~15 px
     (added 2026-07-30 — the single most valuable gutter rule learned in Pars IV).** The
     15 px threshold catches loud failures; it does **not** catch the quiet ones, which
     are the dangerous kind because they return a plausible number and no warning.
     Attested: p.241 default **1218 on a 39 px run**, true **1228** · p.243 default
     **1180/50 px**, true **1186** · p.245 default **1206/56 px**, adopted **1201** ·
     p.248 default **1391/54 px** · p.249 default **1182/55 px**. Against these, a
     *trustworthy* measurement looks like p.246 (1345, fourteen windows spread 4 px, runs
     58–63 px) or p.247 (1209, spread 2 px, runs 60–64 px). **Run width is the confidence
     signal, not the value itself.**
  4. **★ THE THREE-STEP METHOD. Escalate only as far as you need.**
     **(1)** `colcrop.py vol5 <page>` with **no constant**. **(2)** If the run is under
     ~60 px or the value sits far off its neighbours, **re-profile over several row
     windows and take the consensus** — a tight spread (≤5 px across a dozen windows) is
     the tell that the answer is real. **(3)** When the windows *disagree*, **read the
     per-column ink profile directly**: find the blank band and the ink island inside it,
     and take the band's midpoint. That settled p.248 (blank band x=1365–1418, island at
     1385–1394 → **1391**) and p.249 (band 1155–1209, island 1176–1187 → **1182**).
     **Never hand-roll a separate measuring script** — profile the columns the tool
     already gives you.
  5. **★★ THE IN-GUTTER OBSTRUCTION IS QUARACCHI'S PRINTED COLUMN RULE — IDENTIFIED
     2026-07-30 (`bon-brev-p5-c6`), and this supersedes the old "marginal glosses set low"
     explanation, which was wrong and prescribed the wrong remedy.** Direct crops on three
     leaves (pp. 258, 259, 260) confirm it: the ink island standing inside the blank band
     **is the centre rule itself**. Consequences:
     - **It is on essentially every leaf** — attested pp. 240, 248, 249, 250, 251, 253, 254,
       255, 256, 257, 258, 259, 260. **Assume it. Its absence is the thing worth remarking.**
     - **It runs the FULL column height, so moving the window UP cannot escape it.** That
       remedy belongs only to the genuine marginal-gloss case (pp. 240, 244). Do not reach
       for it here.
     - **Whether it corrupts the measurement depends on WHERE IN THE BAND it sits, and on
       how heavily it inked on that leaf.** Centred (pp. 250, 251, 253) → every window
       agrees and the default is right. Off centre (pp. 248, 249, 254, 255, 257) → the
       windows fork or drift. **Heavily inked → it truncates the zero-ink run outright**,
       which is what produced p. 260's default of 1386 on a **20 px** run (rejected; true
       value 1398, found by forking the windows against a 60 px run).
     - **So a narrow run is now positively diagnostic, not merely suspect:** it usually
       means the rule printed heavily on that leaf, not that the gutter is narrow.
     **Print the per-column ink profile even when the windows agree** — it is how you learn
     *why* they agreed, and it costs nothing.
  6. **This is not pedantry.** Vol IV's `transumtum` misreading was a real corpus error
     traced directly to a wrong gutter (see the d.41–d.50 gate notes). A wrong split
     silently truncates one column and pads the other, and the chunk built from it will
     parse clean and pass every audit.
- **⚠⚠ THE RAW HAS NO FOOTNOTE NUMERALS.** Vol V's IA OCR renders every superscript as
  a punctuation glyph (`^` `'` `"`). Anchor POSITIONS survive in the raw; numbers and
  footer-entry openers do NOT. Consequences, all mandatory:
  1. **Apparatus is bands-only.** Every footer is read from the 450 dpi bands; the
     per-chunk `## Notes` records the band-derived count. Bands-first is not a
     safety-net here — it is the only source.
  2. **`audit-apparatus-count` is blind to Vol V** (its raw-side regex has nothing to
     match). Do not trust its diff column. **Use `tools/check-vol5-apparatus.py`
     instead** — it checks label pairing, duplicate defs, and per-page footer ownership
     without touching the raw, and distinguishes a legitimately forwarded PENDING note
     from a real interior GAP (the failure mode that cost Vol IV three whole registers).
     Keep its `KNOWN_TOTALS` map fed as each page is read off the bands. Extending the
     other audits with `--volume 5` (paraphrase + headers work as-is; the apparatus
     audit would need a symbol-glyph mode) is **required before the Pars I gate**, not
     before the chunks.
  3. `seam-screen.py` / `audit-style-formatting.py` parse `bon-sent-…` ids and will
     silently skip `bon-brev-…` files until extended — same requirement.
- **★★ BLANK SPACE AT A COLUMN FOOT IS NOT A BOUNDARY (learned the hard way, 2026-07-28).**
  Quaracchi's footnote blocks expand **upward**, shortening the body column to
  make room. A page with a large footer register therefore ends its body text
  well above the foot, leaving white space that looks exactly like the end of a
  capitulum. **It is not.** `bon-brev-p2-c4` was written short by a whole
  paragraph and two apparatus entries on precisely this inference ("blank paper
  below — positive evidence that Cap. V opens on the next page"); the chapter
  actually carried over to the head of the next page's left column, above the
  next heading. **Establish every unit's end positively, from the NEXT heading
  in the following column or page — never from white space.** This is the same
  failure family as the Vol IV cascade-merge: the chunk looked complete, parsed
  clean, and passed every audit, because no tool knows what a page ought to
  contain. Vol V is especially exposed because a single editorial *Additamentum*
  can fill most of a page's footer (p.222 n. 2).
- **Marginal glosses are DENSE** (one per paragraph in the Breviloquium, one per
  chunk-sized unit elsewhere) — Quaracchi's editorial running outline in the outer
  margin. They splice into pdftotext output mid-word but stand as separate line-blocks
  in the djvu raw. Convention: **trim from the body** (they are not Bonaventure's text,
  consistent with vols I–IV) **but transcribe them into a "Marginalia" list in
  `## Notes`**, body order. No literal `[^` tokens in Notes prose.
- **Per-page footer splits are the NORM, not the edge case** — capitula are sub-page
  units, so nearly every printed page's footer divides between 2–3 chunks by body
  anchor. Every dispatch leads with the incoming hand-off and forwards the outgoing one
  (Vol II Override step 4 discipline, now constant).
- **★★ READING THE PLATE: DIGITS AND SIGLA (consolidated 2026-07-30 from Partes III–IV,
  ~25 corrections).** Quaracchi's serif makes two distinct confusion classes, and **both
  are live** — assume neither is settled until seen at 450 dpi.
  1. **The `1`/`4` class.** The serif `1` prints like `4` (`120`→"420", `11`→"41"/"44").
  2. **The `3`/`5` class**, equally common and easier to miss. Fixes: `c. 55` (raw `c. 33`)
     · `c. 5-7` (raw `3-7`) · `pag. 205` (raw `203`) · `alias 59` (raw `39`) ·
     `IV Sent. d. 15` (raw `13`) · `Marc. 15,28` · `I Cor. 15,54`.
  3. **Which class dominates varies leaf to leaf** — one page's four fixes were all `3/5`,
     the next leaf's four were all `1/4`. Don't calibrate on the previous page.
  4. **Where the band can't decide, settle from Quaracchi's own parallel citation elsewhere
     in the corpus, or from sense.** `Eccli. 10, 15` (raw `10, 13`) was settled from the
     same citation in Vol II; `c. 55` because *De vera religione* has 55 chapters and the
     note's `n. 110` falls in the last; `q. 1` because the flagged `1` and a true `4` stood
     touching in `d. 14.` on the same line. **A digit is evidence only once something
     independent agrees with it.**
  5. **SIGLA — four rules, all earned.** **(a) ONE UPRIGHT IS NEVER `H`.** A single bare
     upright is `I`; only *two* uprights can be a crossbar-less `H`. **(b) Use the
     ALPHABETICAL ORDER of a siglum run as the disambiguator** — the glyph alone will not
     decide it. **(c) Settle by STROKE COUNT** (`H N`, `I N`), and beware a two-upright
     roman numeral that is not a siglum at all (`II. Sent.`). **(d) The raw corrupts
     siglum letters outright** — fixes include `H nobilitatis virtutis` (raw `U`),
     `B C I L M O Q` (raw `D…0…`), and the chronic raw `R` for `K`.
  6. **The `II`→`H` flattening is a TYPEFACE fact, not an OCR artifact** — it prints with
     no crossbar at 900 dpi, and **the plate is inconsistent within a single page**: a
     flattened `H` and a properly crossbarred one stood fourteen lines apart on p.238, and
     p.246 printed the codex `H` both ways four times inside one nine-note register.
     Raising the dpi will not resolve it; the siglum set and the run order will.
  7. **A single note can carry TWO different siglum sets one clause apart**, which the raw
     flattens into one (p.228 n.3: `pro per I O U V et` … `post sapientissimum L U V addunt`).
     Likewise the edition-siglum `1` and the codex-siglum `I` print as different sorts
     inside one clause and the raw merges them.
- **★★ A HAND-OFF IS A CLAIM TO RE-DERIVE, NEVER A FACT TO ADOPT (frozen 2026-07-30).**
  Because per-page footer splits are the norm, every chunk inherits notes from its
  predecessor. **State for each forwarded note whether you verified its POSITION, its
  COLUMN, or only its OWNERSHIP** — this convention was introduced mid-Pars IV and it
  works. It caught p.242 n.4 handed over with the wrong column, and a wrong digit
  (`q. 4` → `q. 1`) sitting inside an otherwise careful predecessor's hand-off. **A
  hand-off tells you which notes are yours. It never tells you where they land.**
  Corollary for the ledger: **render an inherited runover joined, but never re-log a
  runover a prior chunk already logged** — that is the double-count the ledger exists
  to prevent.
  **★★ AND A SECOND FAILURE MECHANISM, FOUND 2026-07-30 (`p5-c7` on `p5-c6`): THE SCOPED
  HAND-OFF CAN BE RIGHT IN EVERY PARTICULAR WHILE THE NARRATIVE SUMMARY BESIDE IT IS
  WRONG.** `p5-c6`'s per-note hand-off correctly placed p. 260 n. 4's anchor in the LEFT
  column; the prose summary in the same `## Notes` — and the comment it wrote into
  `KNOWN_TOTALS` — said the anchors divided 3/4 and that "all three lines coincide for the
  first time in Pars V." They divide 4/3 and the lines do not coincide. **The claim
  contradicted its own data, one paragraph away.** Every chunk in this corpus carries both
  forms side by side, and the summary is the one that gets quoted forward — into the resume
  note, into the next brief, and into reports to Wilson. **Rules: (a) when the two disagree,
  the PER-NOTE data wins and the summary is withdrawn, not reconciled; (b) never carry a
  neighbour's summary sentence forward without checking it against the per-note list it
  sits beside; (c) a structural generalisation ("first time", "all three coincide", "the
  Nth occurrence") is exactly the kind of sentence that is written once and never
  re-derived — treat it as the LEAST reliable line in any `## Notes`, not the most
  quotable.**
- **★ THE RAW-QUALITY GRADE MOVES *WITHIN* A PAGE — grade per page, per region, AND per
  column-run.** p.234's body was clean above the `Cap. V` heading and degraded below it;
  p.237's improved *upward* across a chapter heading. **Always give the verdict for body
  and footer separately** — p.231's body was clean while its footer was wrong in two
  places. "The raw is usable" is never a page-level fact, let alone a volume-level one.
  The raw also **cascade-drops short phrases at anchors** and shatters headings
  (`Cap. IV.` → `Cah. IV.`).
- **★ THE RUNNING HEAD IS AN ASYMMETRIC WITNESS — IN BOTH DIRECTIONS.** It has named a
  chapter that merely *ends* on the page, named one that barely *starts* there (p.237
  reads `C. IX.` though Cap. VIII fills the page), and run a full unit *ahead* (p.248's
  band reads `PARS IV. C. VIII` where the raw suggested `C. VI`). **Never set or
  corroborate a boundary from it. Find the `Cap. N.` heading on the band.**
- **★ THE FOOTER BLOCK'S EXTENT TELLS YOU NOTHING ABOUT WHICH COLUMN A NOTE'S ANCHOR IS
  IN.** The left block fills first and can **overrun** the column division (pp.220, 221,
  226, 233, 239) or **underrun** it (pp.234, 237). The block break has twice fallen two
  notes *above* the anchor break (pp.244, 245 are exact mirrors). **A capitulum boundary
  can also fall inside a footer block** (p.247: anchors split 4/4 matching a 4/4 block
  split, yet the Cap. VI/VII boundary fell between nn. 5 and 6 inside the right block).
  Block structure, column structure and capitulum structure are three independent things.
  **Read anchors, only anchors.**
- **★ A UNIT'S BREAK CAN FALL ANYWHERE — a grammatically complete tail is NOT evidence
  that a unit ended.** Attested across Pars IV alone: mid-word hyphenated (`in-`/`fecerat`),
  mid-word inside a scriptural quotation (`Non mea vo-`/`luntas`), mid-Vulgate-verse, at a
  comma, at a paragraph boundary, splitting a work's title (`Enarrat.`/`in Ps. 149, 6`),
  stranding an adjective, stranding a correlative, and **three consecutive capitula
  breaking on a stranded preposition governing nothing**. Twice both halves read as
  complete sentences on their own.

- **★★ NEVER HAND-CARRY A CORPUS-WIDE COUNT. DERIVE IT. (frozen 2026-07-28.)**
  Any number that describes the whole corpus — chunk counts, runover tallies,
  apparatus totals, `[?]` flag counts — must be **derived by a tool that walks the
  directory, at the moment it is cited**. Never copy last session's number and add
  one. A hand-carried counter cannot notice that it skipped something, and it will
  not be re-derived for months because it *looks* authoritative.

  **What this rule is made of.** The Vol V runover tally forked: the resume note
  said "eleven runovers in twenty chunks," `bon-brev-p2-c7`'s Notes said
  "fourteenth runover in twenty-three chunks," and the truth was **fifteen in
  twenty-four**. The counts were exact through `p1-c8`, then went **−1 on both
  counters at `prol-s2` and stayed there** — whoever resumed the tally after the
  Pars I block omitted **`bon-brev-prol`** and its p.201 n.2 runover. Two sessions
  later someone repaired the chunk count but not the runover count, so the two
  numbers were wrong in *different directions* and read as independent drift rather
  than as one dropped chunk. Nothing caught it, because nothing was checking.

  **The specific blind spot, which WILL recur in Vols VI–X.** `bon-brev-prol` is the
  only vol5 slug with **no numeric suffix**, so an eye — or a glob — running down the
  directory listing slides straight past it. **Every work's prologue/opener has this
  shape** (`bon-itin-prol`, `bon-red-prol`, …). When a new work is chunked, its
  opener is the chunk most likely to be silently excluded from any sweep, audit, or
  count. Check any vol5 enumeration against a census of **24** (and rising).

  **The mechanism — use it, don't reinvent it.**
  `manual-review/vol5-runover-ledger.tsv` records **one line per chunk, including
  the negatives**, because the roster *is* the denominator.
  **`python3.11 tools/check-vol5-census.py`** diffs that roster against `vol5/` and
  derives the totals; it exits non-zero if a chunk is missing from either side.
  Run it **in the per-chunk verification step, alongside `polish-style-scan`**
  (same decoupling logic as pass 2 — it is a script, its cost does not scale with
  batch size, and running it only at gates is what let the last silent skip run for
  eleven chunks). Append a ledger line per chunk; cite the script's output. **Do not
  write a running total into a chunk's `## Notes`** — a cross-chunk counter in a
  per-chunk file is how two copies diverge in the first place. Extending to Vols
  VI–X = one entry in the script's `VOLUMES` list.

### Breviloquium register additions (lock these; the Sentences tables still apply)

- *In principio intelligendum est…* → "At the outset it must be understood…"
- *Ratio autem huius veritatis haec est: quia…* → "Now the reason for this truth is
  this: since…"
- *Et ideo* → "And therefore"; *Ex his patet, quod…* → "From these things it is clear
  that…"
- Preserve the sevenfold/threefold enumerations exactly (*primo… secundo…* → "first…
  second…"); preserve Quaracchi's em-dash paragraph articulations (` — `).
- The compressed periodic sentences stay ONE sentence in English wherever grammar
  permits — do not break Bonaventure's *quia/cum/ideo* chains into fragments.

### Polish-gate cadence for Vols V–X (revised 2026-07-28 — supersedes the pilot's per-pars rule)

**Why the decade gate can't just be ported.** A decade of distinctions was never a
structural unit — it was *accidentally a page-count gate*. Vol II ran ~220 printed
pages per gate, Vol III ~225, Vol IV ~211 (1057 body pages / 5 decade gates).
Distinctions are uniform enough that "every ten" held page exposure roughly constant.
That proxy dies in a multi-work volume: *De reductione* is 7 printed pages and the
*Hexaemeron* is ~128, so structure no longer stands in for exposure.

It matters because **three of the four passes scale with printed pages read**, not with
structural units: flag resolution scales with ambiguities encountered, the boundary
sweep scales with chunk boundaries that fall inside a printed page, and disk cleanup
scales with pages imaged. Only pass 2 is fixed-cost — see the decoupling rule below.

**Three triggers. A gate fires on whichever comes first.**

1. **Page count — every ~100 printed pages of body text.** Deliberately *half* the
   Sentences cadence. The ~210-page interval was calibrated on a corpus whose OCR
   carried footnote numerals; in Vol V **every apparatus entry is a hand-read off a
   450 dpi band** (the raw has no numerals at all), so per-page exposure to a dropped
   or misassigned note is roughly doubled. Snap the gate to the nearest structural
   seam — pars, work, or collatio boundary — rather than cutting mid-unit.
2. **Every work boundary, unconditionally** — including a 7-page work. This trigger has
   no analogue in Vols I–IV, which had one register per volume. In a multi-work volume
   the work transition is where conventions get set and where drift is invisible, so it
   is the highest-value gate per page in the scheme. A work shorter than the page
   interval therefore gets exactly one gate, at its close — **never zero**.
3. **A shakedown gate early in each new work**, at the first structural seam ~15–25
   printed pages in. Catches register and layout problems while 20 pages are wrong
   instead of 100. The Breviloquium's Pars I gate is this, and is correct *as a first
   gate* — it is not evidence for gating every pars.

**★★ PASS 1'S INSTRUMENT IS `tools/check-live-flags.py`, NOT `grep` (earned at the Hexaemeron
mid-work gate, 2026-08-15).** A bare `grep "\[?\]"` over a volume returns 100+ hits of which
almost none are flags: nearly every chunk's `## Notes` *discusses* flags in prose, and every
Tier-2 `transcription_status` says "zero [?] flags". **A flag is LIVE only if it stands in
`## Latin`, `## English` or `## Apparatus`** — `## Notes` is never rendered and frontmatter is
metadata. The tool strips both and reports what is left, so the count is derived rather than
hand-carried. Corpus baseline at that gate: **vol1 150 · vol2 9 · vol3 2 · vol4 66 · vol5 2**
occurrences (a flag mirrored in both languages counts twice). **Vols I and IV carry a real
backlog; it is a scoped job, not something a gate in another volume fixes.**

**★★ AN APPARATUS ENTRY IS NEVER TRANSCRIBED FROM A WHOLE-PAGE READ (same gate).** The one defect
that gate found — `Dieta salutis` in the English against the plate's and the Latin's `Dictae
salutis`, a silent normalisation of Quaracchi — traced to the **single** entry in 152 that had
been read at ⅓-scale instead of off a 1.7–2.2× footer band. **A downscaled whole-page view is for
STRUCTURE** (where a heading falls, whether a block opens numbered, whether a column runs short)
**and for nothing else.** ★ The cheap sweep for that defect family: compare the multiset of Arabic
digits in each entry's `**La.**` half against its `**En.**` half. Known false positive: an ordinal
correctly spelled as a word in English (`(2. opinio)` → "the second opinion").

**⚠ Pass 2 is DECOUPLED from the gates — run it every commit.** The style/formatting
audit is a script, it is full-corpus, and its cost does not depend on batch size.
Running it only at gates is precisely what let `tools/polish-style-scan.py` sit
hardcoded to `DIRS=["vol1","vol2"]` across the whole of Vol III and Vol IV, so that
every "Pass 2 CLEAN" in those gate logs was false for four volumes. Run it alongside
`build-content.mjs` in the per-chunk verification step. Passes 1, 3 and 4 stay at the
gates.

**⚠ `build-citations.py` IS DECOUPLED TOO — run it every commit, on the same argument
(frozen 2026-07-31, after Pars VI).** It is a script, it is full-corpus, it takes ~16 s,
and its cost does not depend on batch size. **Report the QA-flag count attributable to
YOUR chunk separately from the corpus-wide number** — the corpus figure moves for reasons
that have nothing to do with you, so an undifferentiated total tells you nothing and
will be quoted forward as if it did.

**Why it belongs at the chunk and not only at the deploy boundary: it is the only check
in the per-chunk step that can see a defect the plate itself contains.** The apparatus
check, the census and the style scan all verify that the chunk is internally consistent
and completely owned; none of them can know that a citation points nowhere. Attested in
Pars VI: `p6-c7` transcribed p. 272 n. 6 as the plate prints it, `Col. 6, 12` — Colossians
has four chapters and the sense requires Ephes. 6:12 — and **`build-citations.py` flagged
it as an out-of-range chapter independently of the agent's own reading**, on the same
commit. Caught at the deploy boundary instead, it would have arrived thirteen capitula
late, mixed into a 224-flag corpus total, and attributable to no one.

**It authorises no edit.** A flag is a QA line, not a correction: settle the digits off
the 450 dpi band, and where the plate is confirmed wrong, transcribe as printed and flag
`[?]`. Quaracchi is never silently emended.

**Applied to Vol V** (~568 body pages → ~13 gates):

| Work | Printed pp. | Gates |
|---|---|---|
| QD de scientia Christi | 3–43 (41) | **2** — `bon-qsc-q4` shakedown (p. 27) + close (p. 43) |
| QD de mysterio Trinitatis | 45–115 (71) | **2** — shakedown at q. 2's close (p. 67) + close (p. 115) |
| QD de perfectione evangelica | 117–198 (82) | **1 at close** (p. 198) — shakedown recommended at p. 134, **declined by Wilson 2026-09-15** |
| **Breviloquium** | 199–291 (93) | **2** — Pars I shakedown (p.218) + close (p.291) |
| Itinerarium | 293–316 (24) | 1 at close |
| De reductione | 319–325 (7) | 1 at close |
| Collationes in Hexaemeron | ~327–454 (128) | **3** + its own mini-pilot — see below |
| Coll. de septem donis | ~455–503 (49) | 1 at close |
| Coll. de decem praeceptis | ~505–532 (28) | 1 at close |
| Sermones selecti | 535–579 (45) | **1 at close** (p. 579) — the every-N rule is retired unused: five units, not dozens (pilot 2026-09-18) |

**This replaces the pilot's "one gate per pars," which would have given the Breviloquium
seven.** The per-pars rule was frozen before a single chunk existed; sixteen chunks in,
the hazard profile is known — ten runovers, three novel footer layouts, and **zero `[?]`
flags**. Pass 1 has nothing to do and the boundary sweep is carrying the gate, so
firing a full three-pass cycle every ~15 pages buys almost nothing.

**Two cases deliberately left open, not settled:**
- **Hexaemeron** — ~128 pages of *reportatio*, a register nobody has touched. It earns
  its own mini-pilot before the grind (per the genre-boundary rule above), and probably
  three gates rather than the two page count alone would give.
- **Sermones selecti** — ✅ SETTLED at the mini-pilot (2026-09-18): the "dozens of short
  pieces" premise was wrong; it is four sermons and one annexed tractatulus, 45 pp, ONE gate
  at the close. Nothing here was measured before the pilot — a work map's description of an
  unopened work is a guess wearing a table cell.

## VOL VI — SESSION WORKFLOW (Wilson, 2026-10-04): build chunks continuously, check in at stops

Vol VI runs on the same per-chunk machinery as Vol V (§ Vol V mechanics, gutter rule, apparatus
bands-only, census/ledger, `tr-` notes, polish-gate cadence, index conventions all apply; `vol6/`,
offset `pdf = printed + 42`, ledger `manual-review/vol6-runover-ledger.tsv`, `KNOWN_TOTALS_VOL6`).
Vol VI's own conventions and rulings live in `manual-review/vol6-pilot-setup.md` (Sapientiae pilot rulings 27–35, 2026-10-15; Ecclesiastes
rulings 1–8, shakedown rulings 9–14, rulings 15–19, work-close rulings 20–26 — gate CLOSED 2026-10-11) and in the START HERE block of
`next-session-resume.md`, which is authoritative for the exact front.

**The session loop.** When Wilson opens a session with "continue in bonaventure" (or similar), that
IS the go-ahead to build chunks — do not stop after orientation to ask whether to start, and do not
stop after each chunk to ask whether to continue:

1. **Orient (main thread, cheap):** read the START HERE block of `next-session-resume.md` and
   `git log --oneline origin/master..HEAD`. Do not read plates, raw OCR or chunk bodies in the
   main thread.
2. **Dispatch ONE subagent for ONE chunk** (the Vol II "efficient single-chunk dispatch" cadence;
   Opus for translation work). The brief: target id + frontmatter; what the resume note says it
   opens on and inherits; "fix the END on the plate from the next heading, extract that leaf
   alone and read it first"; read the START HERE block, the MECHANICS (a)–(g) paragraph and the
   COLLECTION CHANGE block (now in `manual-review/archive/next-session-resume-archive-2026-11-07.md`); format reference = the previous chunk; full per-chunk recipe
   (transcribe from the plate → literal English → full apparatus → marginalia → registry /
   `KNOWN_TOTALS_VOL6` / ledger → the whole verification suite with denominators read) → **two
   commits** (chunk; then the resume note with a new START HERE block advancing the front) →
   ≤200-word report. No push, no deploy, no `git stash`.
3. **On the report:** relay a two-line summary to Wilson, check `git status` is clean and both
   commits exist, then **dispatch the next chunk immediately** from the new START HERE block.
   One agent at a time — each chunk commits and advances the START HERE front the next one
   reads, so they can't overlap. (Sequencing, not RAM: the 8 GB limit is gone on the Pro.)
4. **Repeat** until a STOP below. Then check in with Wilson: chunks built this session (ids, pp.,
   entry counts), anything flagged for his ruling, the unpushed commit count, and the next front.

**STOPS — end the loop and check in:**
- a **polish gate** is due (Vol VI cadence: Ecclesiastes work-close gate at **p. 103**; later works
  per their pilots) — a gate is run only on Wilson's go, and it decides its own rulings with him;
- a **new work** begins (it needs its mini-pilot first — a Fable-shaped decision, not a chunk);
- a chunk reports something that **needs Wilson's ruling** (register question, structural surprise,
  index/text disagreement not settled by an existing ruling) — record it, don't guess, stop;
- a chunk **fails verification** or leaves the tree dirty and one retry does not fix it;
- the session is getting long (context pressure) — stop at a chunk boundary, never mid-chunk.

**Never inside the loop:** push and deploy are Wilson's, separately and per action (and Vol VI's
single Ecclesiastes deploy is at p. 103 with the deploy-only batch). A gate is never run as a side
effect of the loop.

## Index conventions (frozen 2026-07-31 by the Phase 0 pilot)

The opera-omnia scripture and self-cross-reference indexes — the generated replacement
for Quaracchi's skipped Vol X. Design: `INDEX-PLAN.md`. Pilot measurements, corpus
findings and the fifteen parser defects it caught: `manual-review/index-pilot-log.md`.
**These conventions were paid for; do not re-derive them by guessing.**

### The shape

`tools/build-citations.py` walks `vol{1..5}/*.md` and emits **one ledger record per
citation occurrence** to `index/citations.tsv`. The scripture index, the cross-reference
index, the cited-by backlinks and `manual-review/citation-qa-report.md` are all **views
over that one ledger**. `tools/scripture-books.json` is the normalization table (Vulgate
canon order, abbreviations, body forms, author sigla, work slugs).

- **Derived, never hand-tagged.** Zero edits under `vol*/` at any phase. `git status`
  over `vol1..vol5` must be empty after any index run — that is a release check, not a
  courtesy.
- **Latin is the keying side.** English bodies and apparatus are display-only and are
  not parsed. English punctuation drifts; Latin citation syntax is systematic.
- **Glob, never recurse.** `vol1/_backup-*/` holds 538 stale files.
- **Resolution ALWAYS indexes the whole corpus**, even when emitting one volume. A vol5
  cross-reference targets Vols I–IV; a subset index reports the rest of the corpus as
  dangling (it read 72% dangling before this was fixed).
- **Never guess.** Anything unclassifiable becomes a QA line, not a record with an
  invented target.

### Resolution levels — each is a claim of a different strength

`chunk` (unique target) · `distinctio` / `articulus` / `work` (the citation genuinely
addresses that whole unit — `d. 2. per totam`) · `page-multi` (a printed page owned by
two chunks) · `ambiguous` (several candidates, none unique) · `forward` (target is a
work not yet translated; self-resolves as the corpus grows) · `dangling` (**target
should exist and does not — a QA flag**) · `unresolvable` (bare `ibid.`/`loc. cit.`
with nothing to inherit) · `excluded` (authority).

**Granularity is the chunk id.** `ad 2`, `in corp.`, `nota 5`, a dubium number and a
pars named without a question are all **display text on the link**, never match
coordinates. One `-dubia` chunk holds all a distinction's dubia, so treating `dub. 4`
as a coordinate made every such citation dangle.

**Quaracchi omits coordinates that are unambiguous in the print.** `IV. Sent. d. 15.
p. I. q. 1` means `p1-a1-q1`, because that pars has one articulus. Unstated coordinates
are wildcards; a **unique** survivor resolves, several are `ambiguous`, none is
`dangling`.

### Inheritance and governance — where all the hard cases live

A citation chain states things once and then relies on context. Getting this wrong
either loses real self-references or fabricates them, and both are silent.

1. **Inheritance follows the nearest preceding locus of ANY form** — including a
   `supra`/`infra d. N`, not only an `N. Sent. d. N`.
2. **`supra`/`infra` never inherit a book** (they mean the citing chunk's own).
   **`ibid. d. N` always does** — a Vol V work chunk has no `book:` of its own to fall
   back on.
3. **A locus inside a closed parenthesis is an aside and never governs the chain.**
4. **`ibid. pag. N` inherits a TOME, not a locus** — it belongs to the page scanner.
   Likewise `tom. II. pag. 50 … et pag. 177`: the tome is stated once.
5. **Author governance can change hands mid-note. The discriminator is whether a siglum
   stands BETWEEN the inherited locus and the continuation.** `— B. Albert., hic a. 1.
   et d. 46. a. 11.` is Albert's; `Aristot., … idem recurrit infra d. 8 … et d. 37` is
   Bonaventure's own — **the editors say *supra*/*infra* only of his work, never of
   another doctor's.**
6. **Clause splitting is asymmetric and both halves are load-bearing.** `—`, `Cfr.` and
   `Vide` start a fresh citation. **`;` separates loci of the SAME author** and must not
   stop a chain lookback. **`:` is not a boundary at all** — it introduces quoted matter
   still belonging to the author just named.
7. **A chain states `Sent.` once, then lists distinctions bare** (`… II. Sent. d. 2. …;
   d. 14. p. I. a. 1. q. 1.`). Without a continuation scanner, two of three loci in such
   a note are invisible.

### Scripture

- **Vulgate numbering is canonical**; Vulgate canon order for display. The books table
  is a **closed allowlist** — an unknown abbreviation is never admitted.
- **Confidence tiers**: **A** = `Abbrev. C, V` in the apparatus · **B** = a body ordinal
  chapter joined to the note's `Vers. N` through the `[^N]` anchor · **C** = chapter
  only, indexed at chapter level and **never guessed to a verse**.
- **A numbered book cited without its numeral** (`ad Corinthios decimo tertio`) goes to
  an explicit unnumbered bucket (`Cor*`). It is never guessed into I or II.
- **★ `Num. N` without a verse is Quaracchi's *numerus*, not the book of Numbers**
  (`Num. 14. Patrolog. Graec. tom. 39. col. 1063`). Measured: of 126 `Num.` records,
  the 78 chapter-only ones are *numerus*. That abbreviation therefore requires a verse
  (`require_verse` in the books table). The body form `Numerorum` is unambiguous.
  **Expect more of this class in Vols VI–X and add the flag rather than the exception.**
- **Body forms are matched case-sensitively, with a letter-boundary on both sides.**
  Several are homographs of ordinary Latin nouns — `actuum secundorum` ("of second
  acts") matched as Acts 2 on a prefix match until both guards were added.
- **`in Ioan.` / `super Ioan.` is a commentary, not the gospel.**

### The index is a QA instrument — two distinct channels

1. **Dangling refs and out-of-range chapters.** Proven live: perturbing a citation in
   either documented confusion class (1/4, 3/5) makes it flag while the true reading
   resolves. `bon-brev-p4-c8`'s `III. Sent. d. 17. a. 4. q. 3.` was caught this way —
   **its digits had been verified off the plate and its sense checked, but nobody had
   checked whether the target exists.** Reading a digit correctly is not the same as
   reading it rightly.
2. **★ A tier-B join can be checked against the quoted text itself** — the note supplies
   the verse, and the body prints the words. `bon-sent-I-d10-a1-q2` `[^4]` gives
   `Vers. 3.` against a quotation that is Rom 5:5. This channel is not mechanizable (it
   needs the Vulgate) but it is cheap whenever a tier-B record is in front of you.

**Neither channel authorises an edit.** Dangling refs are a scoped defect list worked
like the apparatus backlog — jobs, not a blob — and every digit is settled off the
450 dpi band, never off the raw and never off this tool's opinion.

### The site surfaces (Phases 1-2, shipped 2026-07-31)

`tools/build-index-json.py` is a pure VIEW over the ledger — it decides nothing about
citations, it only regroups. Outputs, all gitignored and regenerated:

| file | feeds |
|---|---|
| `index-scripture-toc.json` (11 KB) | `/scripture` — books in Vulgate order |
| `scripture/<book>.json` (largest 0.41 MB) | `/scripture/[book]` |
| `index-crossref.json` (2.7 MB) | the **Cited by** panel on every question page |

- **The scripture index is SPLIT PER BOOK.** One file is 3.8 MB, and on a static
  export every page importing it inlines it into that page's payload. The per-book
  files are read with `fs` at build time, so a book page carries only its own book.
- **`index-crossref.json` is read once and cached at module scope**, not imported —
  ~1,990 question pages consult it.
- **A missing index FAILS THE BUILD, deliberately.** `cited-by.tsx` throws rather than
  falling back to an empty index, which would have dropped the panel from every page
  while the build still reported success. Verified by removing the file and building.
- **Cited-by separates precision levels:** a citation naming this exact unit
  (`chunk`) is shown as a card; ones naming a shared printed page or the whole
  article (`page`/`unit`) are summarised in a line beneath. They are never blended
  into one count.
- **Psalms display BARE VULGATE numbers** with a note on the page. Dual numbering
  ("Psalm 24 (25)") needs a hand-built 150-row mapping whose split/merge points are
  easy to get subtly wrong, and a wrong number in an index is worse than an
  unfamiliar one. Revisit only with a checked table.
- **Only `verse` and `chapter` resolutions are indexed.** A `chapter-out-of-range`
  record is a QA line, not a citation; publishing it would ship an unsettled reading.
- Anaphor-resolved citations appear but are marked **via *ibid.***, and the display
  keeps Quaracchi's `ibid.` verbatim — an inference, never an emendation.

### Running it

```bash
python3.11 tools/build-citations.py                          # whole corpus (~16 s)
python3.11 tools/build-citations.py --volumes 5              # one volume
python3.11 tools/build-citations.py --sample 50 --seed 7     # hand-verification sample
```

**Run it in the PER-CHUNK verification step, every commit** — not only at the deploy
boundary — reporting your own chunk's QA flags separately from the corpus total. The
argument and the Pars VI case that earned it are in § "Polish-gate cadence for Vols V–X"
under the Pass-2 decoupling rule. It also runs before `build-content.mjs` at every deploy
boundary (see § "Build and deploy").
Extending to Vols VI–X = adding the volume to the glob range and to `VOLUME_COMPLETE`
(which decides whether an unowned printed page is `forward` or `dangling`).

## Translation depth & style

**Tier 2 = literal, not paraphrase.** Scholia and apparatus get the same care as the body.

### Scholastic formulae (translate consistently)
- *Videtur quod...* → "It seems that..."
- *Sed contra* / *Contra* → "On the contrary"
- *Respondeo. Dicendum quod...* → "I respond: It must be said that..."
- *Ad primum / secundum / tertium...* → "To the first / second / third [objection]..."
- *Praeterea*, *Item* → "Likewise"
- *Ergo*, *igitur* → "Therefore"
- *Dicendum quod...* → "It must be said that..."
- *Unde...* → "Hence..." or "Whence..."
- *Per consequens* → "consequently"
- *Propter quod* → "on account of which"
- *Isaiae vigesimo quarto* (ordinal Scripture citation, Vol VI *Ioannem*) → "Isaias, the twenty-fourth chapter", never the bare "the twenty-fourth" (Vol VI ruling 98; the conform run over the whole work done at the p. 532 gate, ruling 106). A Psalm number is "the Nth Psalm" (*in Psalmo secundo* → "in the second Psalm"), never "chapter" (ruling 106)
- *poena* → "punishment"; *supplicium* → "penalty" (Vol VI rulings 20, 101, 109; *poenalitas* / *poenalis* are other words)
- Print addresses, verbatim in both languages (Vol VI rulings 4, 73, 97): `(Vers. N.)`, `Quaest. N.`; never "(V. N.)", "(Verse N.)", "Question N"

### Key terminology (lock these consistent)
| Latin | English |
|---|---|
| *esse* | being, or "to-be" (context-dependent; flag if ambiguous) |
| *essentia* | essence |
| *substantia* | substance |
| *suppositum* | supposit |
| *forma / materia* | form / matter |
| *potentia* | potency *or* power (context-dependent) |
| *actus* | act, actuality |
| *ratio* | account, ground, formal character (context-dependent) |
| *intellectus* | intellect, understanding |
| *voluntas* | will |
| *caritas* | charity |
| *gratia* | grace |
| *exemplar* | exemplar |
| *illuminatio* | illumination |
| *vestigium* | vestige, trace |
| *imago / similitudo* | image / likeness |
| *processio* | procession |
| *ad aliquid* | in relation to something |
| *quod est / quo est* | "that which is" / "that by which it is" (preserve the Latin in italics on first occurrence in a quaestio) |
| *quid est / si est* | "what is" / "whether it is" (same) |
| *per essentiam* | by essence |
| *per participationem* | by participation |
| *per aequivalentiam* | by equivalence |
| *secundum se* / *secundum quod* | in itself / insofar as |

### Structural markers
- `### Quaestio N` / `### Question N` — section headings, italicize the question title
- `### Conclusio` — heading before the one-sentence conclusion (which goes in a `>` blockquote)
- `**Respondeo:**` for "I respond:"
- `**Contra:**` / `**Sed contra:**` for the contrary arguments
- `**Ad argumenta...**` for solution sections
- `*Ad N.*` for individual replies to numbered objections

### Apparatus conventions
- Start each entry with a `>` blockquote note (once per file, in the Latin section): "The numbered footnotes below correspond to markers in both the Latin body above and the English translation..."
- Each entry: `[^N]: **La.** <Latin>\n    **En.** <English>`
- Indent the `**En.**` line with 4 or 5 spaces — both render under the `[^N]:` continuation. The de-facto corpus convention since d.10 is 5 spaces (parser is regex-based and indent-tolerant); 4 spaces is also accepted. Don't bulk-edit between the two.
- Include the period in `**La.**` — required by the `build-content.mjs` parser
- Include scripture citations in both languages, Vulgate numbering in Latin
- Note textual variants (`Vat. contra cod. cc legit...`) verbatim in Latin, render in English as "The Vatican edition, against codex cc, reads..."

### OCR cleanup rules
Silently correct obvious OCR errors:
- Letter substitutions: `ahquid → aliquid`, `ahud → aliud`, `flt → fit`, `fleri → fieri`
- Broken words across lines: `ehci-tus → elicitus`
- `»` and `«` preserved as-is (they're the Quaracchi quotation marks)
- Marginal glosses bleeding inline (e.g., `Fundameata.invicem`) should be trimmed out — they're editorial marginalia, not Bonaventure's text

Flag (don't silently "fix") any genuinely ambiguous readings.

### Title convention
- `title_en` is **short**: just the question, no breadcrumb. Example: `"Whether truth is a property of the divine being"`.
- **Do NOT** prefix with `I Sent., d. N, p. M, a. X, q. Y —` — the chunk page composes the breadcrumb itself from the frontmatter. D.8 was initially written with bloated prefixes; they were stripped via `/tmp/fix_titles.py`.

## Polish-blocker cadence (every 10 distinctions)

**Don't let formatting drift or `[?]` flags accumulate past 10 distinctions.** After every distinction whose number ends in 0 ships (d.30, d.40, d.50, …), run three locked-in passes before advancing:

> **Applies to EVERY volume independently** (Vol I, II, III, …). The gate fires on each volume's own d.10 / d.20 / d.30 / d.40 boundary, sweeping only that volume's preceding decade. **Vol III is the active front (started 2026-06-02): its FIRST decade gate is d.10** — when `bon-sent-III-d10-*` closes, run the three passes over Vol III d.1–d.10 before dispatching d.11. **Use the active volume's PDF + vision paths in the commands below**, not Vol I's: Vol III = `raw/doctorisseraphic03bona.pdf` and `raw/vision/vol3/` (offset pdf = printed + 22). And note (per the "VOL II OVERRIDE" above) that for Vol II/III there are **no per-chunk `manual-review/tier2-ambiguities-*` logs** — `[?]` flags live in each chunk's `## Notes` block and in `next-session-resume.md`; walk those for the flag-resolution pass.

1. **`[?]` flag resolution pass — last 10 distinctions only.** Walk every inline `[?]` in the chunks and the per-chunk `manual-review/tier2-ambiguities-d{N}-*.md` logs for the last 10 distinctions. Resolve via 600dpi PDF eyes-on — Vol I: `pdftoppm -r 600 -f PDF -l PDF -png raw/doctorisseraphic1{1,2}bona.pdf raw/vision/vol1/p-hires-PRINTED-r600`; **Vol III: `pdftoppm -r 600 -f PDF -l PDF -png raw/doctorisseraphic03bona.pdf raw/vision/vol3/p-hires-PRINTED-r600`** (PDF = printed + 22). For each flag, either RESOLVE (with PDF citation) or formally ACCEPT-ILLEGIBLE (with reason). Older distinctions already passed this gate — don't re-do them. Land all dispositions in a single per-decade resolution log: `manual-review/d{N-9}-d{N}-polish-resolution-log.md`.

2. **Style/formatting audit — full corpus every time.** Run a programmatic scan across ALL Tier-2 chunks (d.1 through current) for: required Tier-2 frontmatter fields (`title_la`, `title_en`, `printed_pages`, `pdf_pages`, `source`, `has_apparatus`, `transcription_status`); standard structure (`## Latin`, `## English`, `## Apparatus`); apparatus marker pairing (every `[^N]:` def has matching body anchors in both Latin and English); page-break presence; `transcription_status` starts with `Phase C Tier 2 complete —`; legacy auto-chunked duplicates (e.g. a `d{N}-divisio.md` superseded by `d{N}-p1-divisio.md` + `d{N}-p2-divisio.md`). Fix what's mechanical; flag the rest. The corpus-wide pass keeps formatting drift from compounding silently as new chunks are added — d.27–d.30 caught a `**En.**` 4→5-space indent shift this way, and d.8 caught a vestigial duplicate.

3. **Cross-chunk boundary integrity sweep — last 10 distinctions only.** For every chunk boundary that falls inside a printed page (a quaestio / divisio / scholion split mid-page), verify against the 450 dpi PDF column bands that no body text or footnote was lost at the seam. The IA djvu OCR cascade-**merges** two near-identical clauses — e.g. two occurrences of `sumsit` — by splicing the first occurrence directly to the text following the *second*, silently dropping everything in between. This failure is NOT reliably caught by the paraphrase / header / apparatus audits (they fire on whole-chunk dropouts, not a mid-paragraph splice): `d9-divisio` (s66) dropped ~170 words of p.241 — the entire *tertia hierarchia* subdivision plus the Gregorius/Dionysius reconciliation, plus 4 footnotes — and it was caught only in s67 when the adjacent chunk `d9-a1-q1` was built and its PDF page was read. For each mid-page boundary: (a) confirm the receiving chunk's opening sentence is grammatically continuous with the prior chunk's closing sentence; (b) confirm the shared printed page's footer notes are fully accounted for across the two chunks (per the Vol II Override step 4); (c) watch specifically for a grammatically broken splice in the prior chunk's tail (a sentence that does not parse) — that is the cascade-merge signature. Log dispositions in the per-decade resolution log.

**All three passes are blockers for the next decade of distinctions.** Don't dispatch d.31+ translation agents until the d.21–d.30 polish pass closes; same for d.41+ vs d.31–d.40, etc.

**4. Disk cleanup (do this last, once the gate closes).** The 450 dpi page images (`raw/vision/vol{N}/p-*.png`) and colcrop bands (`/tmp/colcrop/*`) are large (~4–6 MB per page) and **fully regenerable** from the gitignored PDF via `tools/extract-pages.py` + `tools/colcrop.py`. After the decade gate passes, delete them to reclaim space: `rm -f raw/vision/vol4/*.png /tmp/colcrop/*` (they are never committed — `raw/vision/` is gitignored). Re-extract on demand when the next decade's 600 dpi flag-resolution pass or any later re-verify needs them.

## Build and deploy

```bash
python3.11 tools/build-citations.py       # Regenerates index/citations.tsv + the QA report
python3 tools/build-authorities.py        # Regenerates index/authorities.tsv (11 s, no tokens)
python3.11 tools/build-index-json.py      # Ledgers -> site/src/data/ index JSONs (incl. authorities/)
cd site
node scripts/build-content.mjs            # Regenerates src/data/content.json
npx vercel build --prod                   # Must use --prebuilt because build-content.mjs reads ../vol1/
npx vercel deploy --prod --prebuilt --archive=tgz
```

⭐ **Three-step ledger at every work-close gate (Vol VIII ruling 282, 2026-11-30; from Opusc. X on).**
The per-chunk step runs only the PAIR `build-citations.py` → `build-index-json.py`; at each
work-close gate run all THREE: `build-citations.py` → **`build-authorities.py`** →
`build-index-json.py`, and commit `index/authorities.tsv` if it moved, so the gate measures what will
deploy. (Between the Vol VIII deploy `3ffc024` and the Opusc. IX close the pair alone left
`authorities.tsv` stale by 124 rows.)

⭐ **The `/progress` tracker (the "about 61.5 % complete" page) is NOT a separate deploy step.**
`npx vercel build --prod` runs `npm run build`, whose chain is `build-content.mjs` →
**`build-progress.mjs`** → `build-export.mjs` → `next build` → `build-siblings.mjs`, so the tracker
regenerates on EVERY deploy with no action. Its numerator is derived from every chunk's
`printed_pages:` frontmatter (distinct pages, never typed by hand); `src/data/progress.json` is
gitignored and generated. **Verify after a deploy by served content:** the build log prints a
`build-progress: N/M chunks carry printed_pages · P distinct printed pages · X% of the T measured pp.`
line, and `curl -s https://bonaventure.wrootpress.com/progress | grep -oE '61\.5|4,363'` should show
the new figures (Vol V close, 2026-09-19: **4,363 of 7,098 pp. = 61.5 %**). ⚠ A chunk with no
`printed_pages:` is silently uncounted (the log's "N/M" gap — 2,118/2,119 at Vol V close), so a new
chunk that never moves the tracker is a frontmatter question, not a deploy question. ⚠ The
denominators for Vols VI–X are hardcoded in `MEASURED_EXTENTS` inside `build-progress.mjs`;
a new volume's numerator counts automatically, its denominator does not.

Both index tools run **before** `build-content.mjs` at every deploy boundary, so the
indexes grow with the corpus (see § "Index conventions"). They write nothing under
`vol*/` and never touch `content.json`. Their site outputs
(`index-scripture-toc.json`, `scripture/*.json`, `index-crossref.json`) are
**gitignored and regenerated**, on the same rule as `content.json` — so **skipping
`build-index-json.py` before a build does not serve a stale index, it fails the build**.
Run both, in this order.

- `--archive=tgz` required (Free plan's 5000-files/day upload cap)
- **★★ RUN `vercel build` AND `vercel deploy` FROM `site/`, NOT THE REPO ROOT.** The
  `.vercel/` link lives in `site/`. Run either from the repo root and the CLI fails with
  `project_settings_required` / "No project settings found locally" and *suggests you run
  `vercel pull`* — which is a **red herring**: nothing is unlinked, you are simply in the
  wrong directory. The `cd site` in the recipe above is load-bearing, not cosmetic.
  (Cost a wasted build cycle on 2026-08-14.)
- **★★ `Not authorized` ON A BARE `vercel deploy` IS FIXED BY `--scope wilson-pruitts-projects` —
  and it is NOT the wrong-account case (earned 2026-08-15, the Hexaemeron gate deploy).** The CLI
  was signed in as `littleeachdayapp-6609`, `vercel teams ls` listed **Wilson Pruitt's projects**,
  and `vercel project ls --scope wilson-pruitts-projects` showed `bonaventure` with its custom
  domain — everything correct — yet `npx vercel deploy --prod --prebuilt --archive=tgz` returned
  `{"status":"error","reason":"deploy_failed","message":"Not authorized"}` in under a second. The
  same command **with `--scope wilson-pruitts-projects` appended succeeded and went READY.** ⚠ The
  wrootpress note that "if the linked org isn't in `vercel teams ls`, no `--scope` will help" still
  holds for THAT case; this is the opposite one — **the org IS in the list and the flag is exactly
  the fix. Try `--scope` before concluding anything about the account.**
- **★★ A `next/font/google` 404 STORM FAILS THE BUILD AND IS TRANSIENT — RETRY THE BUILD (new
  2026-08-15).** `vercel build --prod` exited 1 with *Turbopack build failed with 21 errors:
  Module not found: Can't resolve '@vercel/turbopack-next/internal/font/google/font'*, preceded by
  seven `Received response with status 404` lines for EB Garamond woff2 files at
  `fonts.gstatic.com`. **Nothing is wrong with the corpus or the config — Google served 404s for
  the subset URLs Next had just resolved.** The bare retry produced **exit 0 and zero 404s**.
  Distinguish it from the OOM risk (which would kill node, not resolve a font) and from the
  post-transfer `fetch failed` below (which happens at DEPLOY, not build). **Retry once before
  investigating anything.**
- **★★ `Error: fetch failed` AFTER "Deploying outputs…" IS THE KNOWN, RECURRING FAILURE —
  RETRY THE DEPLOY, DO **NOT** REBUILD.** `.vercel/output` is intact and re-running
  `npx vercel deploy --prod --prebuilt --archive=tgz` alone succeeds. It is
  **post-transfer processing**, not the upload: the log shows all files extracted first.
  Attested at the Book IV deploy (97 MB archive) and **again at the Itinerarium deploy
  2026-08-14, where attempt 1 failed and the bare retry went READY**. Expect it to become
  more frequent as the archive grows; it has never yet needed more than one retry.
- **⚠ VERIFY THE BODY, NOT THE STATUS STRING — this fires on deploys constantly.** A
  backgrounded build/deploy reported "completed (exit code 0)" **twice** on 2026-08-14 when
  the underlying command had exited 1 (once `project_settings_required`, once
  `fetch failed`). Always `tail` the log and look for `"status": "ok"` / `readyState:
  READY`, then **curl the live URLs for actual served CONTENT**, not just a 200.
- **Deploy scale, measured at the Itinerarium deploy (2026-08-14, 2,022 chunks):** output
  **527 MB / 29,318 files**, up from 466 MB / 29,080 at the Breviloquium deploy (2,012
  chunks). ⚠ **The scaling decision is deliberately PARKED (Wilson, 2026-08-01) — record
  the numbers, do NOT re-raise the decision unprompted.** The local build did **not** OOM
  even on the old 8 GB Air under a 1 GB Node heap cap; the Pro (24 GB, 4 GB heap) has ample room.
- **Only the project owner deploys** to the production custom domain (bonaventure.wrootpress.com). Other contributors should commit their work to a branch; owner pulls and deploys.

### ★ DEPLOY CADENCE — at structural boundaries (Wilson, 2026-07-28)

> ⚠ **TWO SEPARATE CADENCES. DO NOT CONFLATE THEM** — they were briefly given the
> same name ("page decade") on 2026-07-28 and it caused real confusion.
>
> | | **Polish gate** | **Deploy** |
> |---|---|---|
> | Purpose | *quality* — resolve `[?]` flags, boundary sweep, cleanup | *publishing* — make finished text readable |
> | Trigger | ~100 printed pp · work boundary · new-work shakedown | **every pars / work boundary** |
> | Breviloquium | 2 total: p.218 shakedown (done), p.291 close | ~7: one per pars |
> | Defined in | § "Polish-gate cadence for Vols V–X" | here |
>
> They coincide at a work boundary and nowhere else. **The term "page decade" is
> retired** — it was coined for the deploy cadence but borrowed its word from the
> Vols I–IV *decade gates*, which were the quality cadence. Say "polish gate" or
> "deploy boundary."

**Do NOT build + deploy after every chunk.** The corpus is now ~1,950 static
pages; `vercel build --prod` is slow and the upload archive is ~97 MB and only
grows. Per-chunk deploys spend minutes of wall clock and a large upload to
publish one capitulum.

- **Commit every chunk** as usual (two commits: chunk, then resume note). That
  is free and stays per-chunk — the cadence change is about deploying, not
  committing.
- **Build + deploy when a structural unit closes** — a **pars**, or a **work**.
  For the Breviloquium that is roughly every 10–15 printed pages, so readers are
  never more than one pars behind. Never cut mid-pars just to hit a page count.
- **Deploying does NOT wait for the polish gate.** A pars ships when it is
  Tier 2 and its per-chunk verification passes; the ~100-page gate is a separate,
  later sweep. Waiting for the gate would have left 72 finished pages unpublished
  across the Breviloquium.
- **Push is cheap and separate**; it still needs Wilson's per-action OK, but it
  doesn't have to wait for a deploy-worthy batch.
- Park deploy-only work (site copy, UI tweaks) until the next deploy boundary
  rather than shipping it on its own. Keep a running list in the resume note.
- Deploying is a **protected action** regardless: it always gets its own
  explicit OK (see the global CLAUDE.md hard stops). Batching changes *when* to
  ask, never *whether*.

Generalizes the standing "batch deploys" rule (global memory
`feedback_batch-deploys`) with a concrete Vol V trigger.

### Parser gotchas (fixed, but know them)

- `build-content.mjs` `extractLanguageBlock` terminates `## Latin` only on known sentinel headings (`## Latin|English|Apparatus|Notes|Scholion|---`), NOT on any `## ` subheading. This matters because some chunks have internal h2s like `## Commentarius in Distinctionem V`.
- `text-reader.tsx` splits paragraphs by `\n{2,}` but a paragraph starting with `#### Heading` can have a subtitle on the next line (no blank between). The regex captures heading + trailing text and emits them as separate nodes.
- **★★ AN UNNUMBERED EDITORIAL NOTE IS ANCHORED AS A *CLOSING NOTE*, AT THE END OF THE UNIT — NEVER
  IN THE PROSE (frozen by Wilson 2026-08-20, at `bon-sent-II-proem`).** Quaracchi sometimes set an
  unnumbered paragraph — `NOTA.`, an *Additamentum* — at the foot of a unit's last page, with **no
  marker anywhere in the body**. It cannot simply be dropped (it is the edition's text), and it
  cannot be defined without an anchor (an apparatus def with no matching anchor breaks marker
  pairing in both languages). **The rule: anchor it after the final word of the body in both
  languages, with a NON-NUMERIC label — `[^p<page>-nota]`.** `displayLabel()` strips the `p<page>-`
  namespace, so the reader sees a marker reading *nota* and is never shown a footnote number the
  page does not print. **The principle is headnote vs closing note:** a marker inside the prose
  would assert *where* the note belongs, which the edition never said; a marker at the end asserts
  only its *scope*, which is what an unnumbered note standing last already claims. ⚠ Do not
  generalise this into anchoring unanchored matter wherever it seems to fit, and record in every
  such chunk's `## Notes` that the anchor is the edition's silence, not its ink.
- **`### Scholion` MUST be the LAST subsection of a `## Latin` / `## English` block — body first, scholion last.** `extractLanguageBlock` captures everything from `### Scholion` to the end of the block as the scholion, so if a chunk places the scholion ABOVE the body (e.g. because the source page prints the scholion at the top), the parser reads an EMPTY body → `hasTranslation: false` → chunk shows untranslated and the build's translated count silently stalls. Always order body-then-scholion regardless of the source's print layout. (Caught on d18-a1-q3, commit 57fe0f0; the translated count holding flat across two consecutive promotions is the tell.)

## Git & collaboration workflow

- Each distinction (d.9, d.10, ...) is a self-contained unit. **Work on one distinction at a time** on a branch named `d{N}/your-initials` (e.g. `d9/wp`).
- Commit Tier-2 chunks together when a distinction is fully complete. Don't commit half-Tier-1 mixes unless you're explicitly handing off mid-translation.
- `vol1/legacy/` holds stashes from pre-Tier-2 restructuring — don't modify, just delete when the corresponding d.N reaches Tier 2.
- Don't edit another contributor's in-progress distinction without coordination.
- Push frequently; the project owner pulls and deploys.

## Common mistakes to avoid

1. **Skipping the re-chunk step.** Trust nothing about existing chunk boundaries. Verify against raw text first.
2. **Copying the old `translation-prompt.md` instructions literally.** That prompt says to skip scholia and apparatus (`[Scholion omitted]` / `[Critical apparatus omitted]`). The current Tier-2 standard is to translate them fully and literally.
3. **Bloated `title_en`.** Never prefix with `I Sent., d. N, ...`.
4. **Translating at velocity.** Per project feedback: *"Literal (not paraphrase) for scholia/apparatus; thoroughness > velocity."* 3–5 chunks per session is the reliable pace.
5. **Committing to main without review.** Branch + push; owner merges and deploys.

## Source references

### Volume offsets (PDF ↔ printed page)

| Volume | PDF filename | Raw OCR | Offset | Body range (printed) | Distinctions |
|---|---|---|---|---|---|
| I pt 1 | `doctorisseraphic11bona.pdf` | `bonaventure_vol1_raw.txt` | `pdf = printed + 102` | 1–~410 | d.1–d.~25 |
| I pt 2 | `doctorisseraphic12bona.pdf` | `bonaventure_vol1_pt2_raw.txt` | `pdf = printed − 410` | ~411–872 | d.~25–d.48 |
| II | `doctorisseraphic02bona.pdf` (1056pp) | `bonaventure_vol2_raw.txt` | `pdf = printed + 22` | 11–~903 | d.1–d.44 |
| III | `doctorisseraphic03bona.pdf` (936pp) | `bonaventure_vol3_raw.txt` | `pdf = printed + 22` | ~6–905 | d.1–d.40 |
| IV | `doctorisseraphic04bona.pdf` (1094pp) | `bonaventure_vol4_raw.txt` | `pdf = printed + 20` | ~17–1074 | d.1–d.50 |
| V | `doctorisseraphic05bona.pdf` (690pp) | `doctorisseraphic05bona_djvu.txt` | `pdf = printed + 76` | 3–~579 | 10 works, no dist. (see VOL V section) |

**Vol IV bootstrap (2026-06-16):** Two-column like Vol II/III → **apply the VOL II OVERRIDE recipe** (PDF-priority inversion in cascade-shattered regions; column-band reads via `colcrop.py vol4 <page> 1880` — **vol4's column split is at x≈1880, not the default 1660** (1660 truncates the left column); offset `pdf = printed + 20`, verified twice). Auto-chunker wrote **610 skeletons** (47 distinctions detected; `d.4`, `d.23`, `d.50` merged into neighbors via OCR-garbled headers + 101 dup-IDs needing pars relabeling — resolve per-distinction during the re-chunk-before-translate step). `extract-pages.py`/`build-content.mjs`/`colcrop.py` all support vol4. Book IV's decade polish gates fire at d.10/d.20/d.30/d.40/d.50.

**Vol II structure notes** (verified 2026-05-13):
- Single Tomus II — no pt1/pt2 split (unlike Vol I). One PDF, one raw file, one offset.
- 44 distinctions confirmed via DISTINCTIO header scan. **`DISTINCTIO II.` is OCR-garbled** as `DISTmCTIO 11.` (IN→m ligature, II→11 digit-mangle); auto-chunker regex updated 2026-05-13 to tolerate.
- **Page breaks** in pdftotext output use `\f` (form feed) as the page-start sentinel, sitting immediately before a clean `DISTINCTIO XVII.` etc. The chunker's leading-whitespace class was extended from `[ \t]*` to `[ \t\f]*` to handle this.
- **No standalone `PARS PRIMA/SECUNDA` headers** — pars info lives ONLY in running heads like `DIST. II. P. I. ART. I.` and `DIST. II. P. II. ART. I.`. The chunker now infers pars splits from running-head transitions and labels chunks `bon-sent-II-d{N}-p{1|2}-...`.
- Chunk id convention: `bon-sent-II-d{N}-...` (verified end-to-end 2026-05-13: build script reads `vol2/`, `book: 2` chunks group under "Book II: On the Creation of Things").
- Same Tier-2 guardrails as Vol I: literal not paraphrase, full apparatus from raw OCR footers, 3 audit scripts before commit, polish-blocker every 10 distinctions.

**Phase 1 status (tooling, 2026-05-13)**:
- ✓ `tools/auto-chunk-volume.py` — vol2 supported (44/44 distinctions, pars-aware, 61 residual dup-IDs for per-distinction rechunk review).
- ✓ `tools/extract-pages.py` — vol2 entry added (offset +22, printed range 11–1030).
- ✓ `site/scripts/build-content.mjs` — now scans vol1/vol2/vol3/vol4 dirs (each chunk declares its own `book:`).
- ⚠ `site/src/app/page.tsx:47,57` — landing copy still hardcoded "Volume I". Update in Phase 4 once vol2 has real chunks.
- ✓ `tools/audit-{paraphrase,headers,apparatus-count}.py` — extended to Vol II 2026-05-15 via `--volume 2` (default 1 = unchanged Vol I behavior, regression-checked). Single raw file, no pt1/pt2 slicer; header audit takes per-distinction ranges from chunk frontmatter (DISTINCTIO headers are OCR-garbled). Verified against d.1's 17 Tier-2 chunks: paraphrase partitions done (17→OK) vs skeleton; apparatus-count 0 false flags; header audit coarse (positive diffs — see calibration notes in "Required guard-rail audits").

### Other

- **Internet Archive**: `doctorisseraphic{VOL}{PART}bona` — Vols I–IV all local; V–X need download.
- **Lombard's Sentences** (for littera chapters): same PDF as the body; Lombard text is printed at the top of each distinction's opening pages.

## Site conventions — readable addresses (frozen 2026-11-06, SITE-PLAN Phase 2)

**Every address on the site is DERIVED from the frozen chunk id, in ONE module: `site/scripts/lib/addresses.mjs`.**
`build-content.mjs` stamps `path` onto every book, division and chunk in `content.json`; pages, the sitemap,
the reading-layer siblings, `tools/build-index-json.py` (Scripture + cross-ref URLs) and the redirects all read
it from there. **Never build an address by hand anywhere else.**

- Sentences: `/sentences/{book}` · `/sentences/{book}/d{N}` · `/sentences/{book}/d{N}/{unit}` (id
  `bon-sent-{R}-d{N}-{unit}`) · division-0 chunks at `/sentences/{book}/{unit}` (`proem`, `littera`, `capitula`).
- Works: `/{slug}` (WORKS registry slug, Latin) · `/{slug}/{unit}` (id minus `bon-{abbr}-`) · a division is an
  anchor on the landing page, `/{slug}#d-{N}` · a one-chunk work with a bare id is `/{slug}/text` (`bon-red`).
- Tomes: `/tome/{n}`. `/browse` stays as the contents page.
- **The build FAILS loudly** on an id that doesn't fit (wrong prefix, a Sentences id whose `dN` disagrees with
  its division, a division-0 unit that looks like `dN`, an unsafe character, a collision, a slug that shadows an
  app route). **A new work needs nothing but its registry entry**, as long as its ids share one `bon-{abbr}-` prefix.
- **Old `/browse/{bookId}/d/{d}/q/{id}` addresses redirect permanently** via `site/vercel.json`, which
  `scripts/build-redirects.mjs` GENERATES (pattern rules per book, ~65; never hand-edit). New chunks are covered
  by their book's rule automatically. ⚠ **A new BOOK needs a fresh `pnpm build`** so its rules are written.
- Verified 2026-11-06 against `npx vercel build --prod` output (`.vercel/output/config.json`, the compiled routes
  Vercel actually serves): **7,266/7,266 old addresses → expected page, permanent, file present, no chains.**

### Look-up and anchors (SITE-PLAN Phase 3, 2026-11-06)

- **`index/citations.tsv` has an `anchor` column** (last): where INSIDE the target chunk a chunk-resolved
  cross-ref lands, as the id the site renders — `coll-N` / `annot-N` (Collationes units), `dub-N` (only if the
  target's Latin really carries that dubium, as `#### Dub. N` or a `**Dub. N.**` opener), `n-N` (John
  commentary paragraph), `fn-p{page}-{nota}` (a `pag. P, nota N` citation whose note exists). Never guessed;
  **verified against the built pages: 1,494/1,494 present.** Reading it by column NAME only (DictReader).
- **W10 closed:** `Comment. in Ioan. c. N. n. M` → the pericope whose `paragraphs:` range holds M (subclass
  `ioan-paragraph`); Bonelli's pseudonymous commentary and other authors' are excluded. 4 records.
- **Heading and paragraph ids** come from `site/src/lib/headings.ts` (from the LATIN headings) and the reader's
  cursor (`n-N` only inside the chunk's `paragraphs:` range, first occurrence; `dub-N` for bold openers). One
  column carries ids. **A new id scheme must keep `assign_anchors` in `build-citations.py` in step.**
- **Cited-by links land on the citing NOTE** (`url#fn-{label}`), from the ledger's `section`.
- **`python3.11 tools/build-index-json.py` also writes `site/public/goto.json`** (gitignored, like `index-*.json`):
  every chunk's coordinates + `by_page`. It feeds the go-to box (`src/lib/goto.ts`, the ledger's wildcard rule
  ported) and the `/tome/N/page/M` stubs (`scripts/build-page-stubs.mjs`, post-build). Run it after ANY ledger
  rebuild and before `pnpm build` / `vercel build`.
- ⚠ **Known, not fixed (Phase 4 territory):** the ledger's `works` table (`tools/scripture-books.json`) has stale
  `chunk_pattern`s for hexaemeron / mysterio-trinitatis / perfectione-evangelica, and `Hexaem.` also names
  Basil's and Ambrose's works, so those citations stop at the work level. Fixing it needs the author guard.

## Authorities conventions (pilot 2026-11-06; full pass 2026-11-07, SITE-PLAN Phase 4)

⚠ **R1–R7 were applied AS RECOMMENDED** (Wilson said "Opus go" to the full pass, 2026-11-07, without
ruling on them one by one). They are the working rules below; if Wilson reverses one, the change is a
table/flag edit plus a rerun, not a rebuild. ⚠ **R6 departs from SITE-PLAN's wording:** the ledger is a
separate `index/authorities.tsv`, not the `authority` class of `index/citations.tsv` (whose 1,166 rows are
untouched).

Evidence: `manual-review/authorities-pilot.md` (pilot) and **`manual-review/authorities-fullpass.md`**
(full pass, rates, every fix). Table `tools/authorities.json` (**87 authors · 424 works · ~1,010
abbreviations**); extractor `tools/build-authorities.py` (deterministic, ~12 s, no tokens).
**Corpus: 17,078 records, 98.0% to a work. Precision 562/570 over five fresh draws; last draw 60/60.**

- **Table-driven.** Only `authorities.json` sigla are authorities (never discovered). The Lombard's
  Sentences, Bonaventure, editions, manuscripts, textual witnesses (*Gorranus*, *card. Hugo et Lyranus*
  reading the Vulgate) and modern scholars (*Cornel. a Lapide*, *Forcellini*) are never records.
- **Scope:** siglum → next siglum or em dash, or a **stop**: *Magistro Sententiarum* and *(S.) Bonav.*
  directly before a `Sent.` locus. ⚠ A bare *Magistri* / *S. Bonav.* does NOT stop a scope (the author's
  further citations follow it) and *Magistro* never stops one (*de Magistro* is Augustine's).
- **Title matching:** per author, longest first, points optional. **The first significant word keeps its
  printed case** (`Serm.` a title, `serm.` a locus); prefix words (*de*, *in*…) and later words are
  case-free; **an abbreviated word may lengthen** (`concup.` matches `concupisc.`).
  ⚠ **A title inferred from the note alone (unique-title) must STAND as a title** — followed by a locus,
  `loc. cit.`, a book numeral, punctuation or sentence end — never by a prose word (*Distinctionem
  ipsam…* is not Alan's `Distinct.`; *Canon Missae* is not Avicenna's `Canon`).
- **Implicit citations (~a fifth) join the BODY** at the anchor: nearest name ≤220 chars before it; work
  from the note (the author's OWN titles at any length, also after a locus-only prefix: *Tract. 27. in
  Ioan. Evang.*), else a bracketed title (*[de Trin. IV]*), else the body title nearest the anchor (prose
  forms, table abbreviations read in prose, the stemmed Latin title), else a title right AFTER the anchor
  (*Augustinus decimo quarto[^n] de Civitate Dei*), else *in eodem libro* → the author's last work.
  **A note that opens in the body author's voice continues in it**: later titles with no siglum are his
  (`body-join+continued`).
  ⛔ No record when, between the name and the anchor, the text points elsewhere (*et habetur in littera*,
  *supra*, *distinctione…*) or the note is a Scripture verse (*Cap. 14, 12.*, *Vers.*) with no title.
- **Body author vs. note title:** the body author's own work wins; otherwise a unique title wins even
  against the body (*Isidorus[^n]* · *Libr. XXXI. Moral.* = Gregory) — **attribution follows Quaracchi (R2).**
- **role:** `same-passage` iff the scope opens *hic* / *in hunc locum*; *X et Y, hic* shares it.
  Scholastics → `here` (their Sentences commentary) — **except in a Scripture commentary**, where
  everyone's *in hunc locum* is his commentary on that book. Exegetes → the **`exegesis` map** (Scripture
  book key → work), the book being the last verse reference before the siglum (in a Scripture commentary:
  only a verse in the siglum's own clause, else the book commented). *Card. Hugo: «…»* in a Scripture
  commentary = his postilla on the verse.
- **pseudo:** the work's own flag; *in Appendice*; and **`(inter opera August.)`** — a title before that
  parenthesis is the named author's, always pseudo (`via inter-opera`).
- **This edition's placeholders are not Quaracchi** — `[Quaracchi p. N footer entry N.]` prefixes are
  stripped; entries that are our own notes (*OCR-bled … see ambiguities log*, *Editorial note*) yield no record.
- **Never guessed:** no title → an author-level record ("work not identified" on the site), never a guess.
- **Every table or rule change is followed by a fresh sample AND a diff of lost/changed records**
  (report → fix → report). Two fixes in the full pass were too strict and were caught only by the diff.
- **Site:** `build-index-json.py` writes `site/src/data/authorities/{author}.json`,
  `index-authorities-toc.json`, `authorities-by-chunk.json` (all gitignored). Pages `/authorities`,
  `/authorities/{author}`, `/authorities/{author}/{work}` (`unassigned` = not identified); the panel
  "Authorities cited here" on every text page links into them; each locus opens the chunk at `#fn-{note}`.
