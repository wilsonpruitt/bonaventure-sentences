# Vol VIII — Opusc. VII *De regimine animae* WORK-CLOSE GATE (ruling 187) — CLOSED

**STATUS: CLOSED 2026-11-30 — Wilson "approve all"; rulings 200–217 applied (§ RULINGS APPLIED at the end).** Gate record: The gate changed nothing: no chunk text, no tool, no site file, no scouting sheet. It re-ran the mandatory ledger pair, and the output is byte-identical. It found **one mechanical defect**, a self-contradiction in the chunk's own `## Notes` (item 207), which is listed and not fixed. It also found one wrong statement in the scouting sheet (item 205). Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the one chunk of pp. 128–130.** `bon-regim` (`506ec33`, resume `0c71a5e`) contains the `OPUSCULUM VII.` / `DE REGIMINE ANIMAE¹` display stack (anchor on the title line), ¶¶ 1–10 in one run (`paragraphs: "1-10"`), and the centred `Explicit.`. That is **35 numbered apparatus entries + 2 translator's notes** (`tr-corrigenda-p128`, `tr-lumen`), zero `[?]`. Also in scope: the registry wiring and the site's rendering of p. 128 n. 3 (ruling 198).

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–199 (`vol8-pilot-setup.md`), so this docket is numbered **200–217**. The J-list runs to J-22, so new resolver cases are numbered from **J-23**.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **31 chunks, 1,226 entries, all checks passed**; p. 128 **9** · 129 **12** · 130 **14** = **35**, matching `KNOWN_TOTALS_VOL8` 128–130 and the scouting's plate count |
| `check-vol5-census.py` | vol8 **31 / 31 in ledger; 91 runovers (79 gutter, 12 page); 29 positive / 2 negative; "Rosters agree"**. This work's share is **1 gutter** (`p.129 n.6:gutter`) = `vol8-runover-ledger.tsv` line 53 = the chunk's Notes |
| `validate-chunk.py vol8/bon-regim.md` | **1 checked, 0 failed** |
| `check-live-flags.py vol8` | 31 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN** (31 files) |
| `cd site && npx tsc --noEmit` | **clean** |

### Marker pairing, ¶ sequence, display lines (gate script)

- **Each of the 35 numbered defs has exactly one Latin marker and one English marker, in the same order in both languages and the same order as the defs (35 = 35 = 35).** There are no duplicates, orphans or undefined markers, and every numbered def carries `**La.**` and `**En.**`. `tr-lumen` stands in the English body (¶ 5). `tr-corrigenda-p128` stands inside p. 128 n. 1's **En.**, at the corrected *§ 6 and 7*. Each has its def. The script first reported ten Latin and five English markers missing. Each was a marker followed by a colon (*cantabis*[^n]: …), which the first regex excluded. That was an instrument artefact, the same as at the Opusc. IV and V gates, and not a defect.
- **¶ numerals, Latin = English: 1–10** in one run, as `paragraphs: "1-10"` declares.
- **Page comments are identical in both languages and equal to `printed_pages:`** (128–130). The page breaks fall at the same points: inside ¶ 2 (*Sanctus, Sanctus,* | *Sanctus*) and inside ¶ 7 (*qui te* | *peccantem*). **Paragraph blocks Latin = English (13 / 13). Headings Latin = English (3 / 3):** `Opusculum VII.` · the title with n. 1 on it · `Explicit.` → "Here it ends.".
- **Per-page note runs are contiguous from 1** (1–9, 1–12, 1–14). No page is shared. p. 127 is Opusc. VI's last leaf, and p. 131 opens Opusc. VIII on a fresh leaf (`OPUSCULUM VIII.` / `DE SEX ALIS SERAPHIM` / `PROLOGUS.`, per the builder's plate read).

### ¶¶ 1–10, Latin against English

Every paragraph was read against its Latin. The English is literal and complete in each, and no clause is dropped. The triad's three registers run through ¶¶ 1–3: the adverbs, the datives, and *cor humile / devotum / illibatum*. ¶¶ 5–7 carry the nine-step *vehementer / vehementius / vehementissime* gradation, and ¶¶ 8–10 carry the *modestia / iustitia / pietas* exercise. All of these are visible in the English at every site. Scripture is on the Douay base, adjusted where the Latin differs: Ps. 96:9 "the Lord most high" (*altissimus*), I Tim. 4:8 "availeth" (*valet*, with n. 11's Vulgate *utilis est* reported), and Tit. 2:12 under ruling 196.

## PASS 2 — register census: **COUNTED, NOT SAMPLED** (items 200–203)

Method: the census was taken over the Latin body against the English body, with markers stripped, and every count mismatch was read. All the mismatches are false hits. "best" 5 includes *bestowed*. *animo* 4 includes *longanimiter*. *timui* is rendered "I am afraid". "gifts" 3 includes *gratiae dona* and *donis gratuitis*. "lumen" 2 includes the `tr-lumen` label. "light" 2 is *lightly* (*leviter*) and the note label, and the work has no *lux*. "sweet" 2 is the two *suav-* sites, and the work has no *dulc-*.

**Ruling 199's provisional rows (item 200): every one counted.**

| row | Latin | English | finding |
|---|---|---|---|
| ***altissime / piissime / sanctissime*** (r. 193) | 5 / 4 / 4 | most high(ly) 5 / most pious(ly) 4 / most hol(il)y 4 | conform; the datives → "the Most High / the Most Pious / the Most Holy" (¶ 3; *sanctissimo Sponso* "the most holy Spouse") |
| *optimus Deus* → "the best God" | 4 | 4 | conform |
| *cor humile / devotum / illibatum* | 5 / 4 / 3 | humble / devout / **unsullied** | conform; Ps. 118:80 *immaculatum* "undefiled" 1, kept apart |
| *viscerosam* → "visceral" (r. 194) | 1 | "supremely visceral" | conform |
| *liberalem / liberalissime*; *assumtio, perpessio, datio* | — | liberal / most liberally; assumption, suffering, giving | conform |
| *animus* → "mind" | *in animo*, *dolor animi*; *ex animo* | "in mind", "sorrow of mind"; "heartily" | conform |
| *timor / dolor / ardor*; *vehementer / -ius / -issime* | 9 sites | fear / sorrow / ardour; vehemently / more / most vehemently **9 / 9** | conform |
| *modestia* | 6 | 6 (Phil. 4:5 Douay "modesty") | conform |
| ***honestas* → "decency"** (r. 195) | *honestatis, honestas, honeste* 3 | decency 2 + "decently" (I Cor. 14:40) | conform; ***dehonestasti*** → "disgraced", kept off "decency" and off *inhonorasti* "dishonoured" |
| *regularis observantia*; *parsimonia / disciplina / moderamen / regulatio, ordinatio, compositio* | — | regular observance; parsimony / discipline / moderation / regulation, ordering, composing | conform |
| *iustitia integra / ordinata / perfecta*; *sociabilitas*; *castigatio*; *zelus divini honoris* | *iustitia* 9 | justice 9; whole / ordered / perfect; sociability; chastisement; zeal for the divine honour | conform |
| *horas canonicas persolvere*; *Missam audire*; *Sponsus* | — | discharging the canonical Hours; hearing Mass; Spouse | conform |
| *Explicit.* | 1 | "Here it ends." | conform |
| **the builder's additions:** *vilipensio* "slighting", *interpellatio* "intercession", *honorificentia* "honouring", Ps. 96:9 "the Lord most high" | 1 each | as listed | conform. Each is single-site, and "the Lord most high" keeps the triad audible inside the verse |

**Governed rows and ratified corpus rules (item 201): all conform.** *pietas* → "piety" 7 / 7, including I Tim. 4:8, and *impietatem* → "impiety" (the *septem donis* ruling). Ps. 144:9 *Suavis* → "sweet" (Douay; a lone verse quoted as a verse), and ¶ 3 *suavitatum* → "sweetnesses" (lone, with no *dulc-* in the work, so there is no pair and no `tr-suavitas`; rulings 34 / 58). *contuitu* "contuition" / *intuitu* "intuition" 1 / 1 (Vol V ruling 3). *ratio* is used only as faculty ("reason", "right reason"), so ruling 41 is not reached. *devotio* 4 / 4, *affectus* 2 / 2, *charismata* "gifts" (r. 62), *complacentia* "complacency" (r. 29), *poenitentia / compunctio / confessio / satisfactio* 4 / 4 (r. 116), *eucharistiam sumere* "receiving the Eucharist" (r. 145), *otium* "idleness" (r. 42), *mens* "mind".

**Rulings 192–198 as applied (item 203).** **192:** *abusa es* → "thou hast abused" and *imitatrix perfecta* → "a perfect imitator", in neutral English. There is one `## Notes` line and no `tr-` note. The A B masculine forms are reported in p. 129 n. 11 and p. 130 n. 10 ✓. **193 / 194 / 195:** see the table ✓. **196:** "… live soberly, and justly, and piously in this world" ✓. **197:** "ever lacking *lumen*" with `tr-lumen` ✓. **198:** the source carries *si cuncta {* and the three members on hard-broken lines in both languages ✓. On the site the lines are flattened, which is item 214.

**The `tr-` notes against their rulings (item 202).** `tr-corrigenda-p128` quotes the printed *§ 7 et 8* and the p. 758 row verbatim, and the Latin of n. 1 carries *§ 6 et 7*. That is ruling 191 in the `bon-lv-m1` p. 72 form ✓. The Corrigenda row's place (line 19 of n. 1) was confirmed by the builder on the plate. `tr-lumen` states ruling 142's test (prose, no verse quoted), cites rulings 86 / 142 / 197, and says "the work has no *lux*", which the count confirms ✓.

## PASS 3 — plate re-reads: **ALL FIVE "SO PRINTED" SITES CONFIRMED; THE SCOUTING SHEET IS WRONG ABOUT *Dolc***

The five sites were read on `raw/vision/vol8/p-128…130.png` (300 dpi). Each was located through the PDF text layer's word boxes (`pdftotext -bbox`, PDF = printed + 132) and cropped at 1.5–8× in the session scratchpad. No full leaf was sent.

| site | plate | chunk |
|---|---|---|
| p. 128 n. 9 | **⁹ Isai, 6, 4. — Supra A B D omittunt** ✓ (a comma after *Isai*, then a clear *4*) | as printed; English "Isa. 6:4 (so printed; the threefold *Holy* is verse 3)" ✓ |
| p. 129 ¶ 4 | **in conspcctu meo** ✓ (two *c*; the text layer silently reads *conspectu*) | as printed, "in my sight" ✓ |
| p. 129 ¶ 6 | **6. *Dolc* quoque et satage** ✓. At 8× the italic final letter is an open *c* with no eye and no crossbar, and the *o* beside it is sound. The text layer reads *Dole* | as printed, "Sorrow" ✓ |
| p. 130 ¶ 8 | ***exerce tc foris*** ✓. At 8× it is an italic *c* with no eye, where *exerce*'s two *e* in the same word show theirs. The text layer reads *te* | as printed, "exercise thyself outwardly" ✓ |
| p. 129 n. 9 | **⁹ Psalm. 118, 120. Cfr Cullat. de septem Donis Spiritus S. / collat. 2. n. 10-13** ✓ (no period after *Cfr*; *u* for *o*) | as printed ✓ |

**The scouting sheet.** `manual-review/regimine-animae-pilot-scouting.md` l. 127 reads "None found at 0.6×. The TEXT LAYER's *conformitaiem*, *Dolc*, *poeniteiitiam* are scan errors (plate reads correctly)." That is right for *conformitaiem* and *poeniteiitiam* (the plate has *conformitatem*, *poenitentiam*). It is **wrong for *Dolc***: the plate prints *Dolc*, and the text layer here reads *Dole*. So the sheet's text-layer word was in fact the plate's reading. "None found" also missed all five sites, which a 0.6× pass cannot see (item 205). **The sheet's "Isai. 6:3" (ll. 59, 152) is not a misquote:** both lines identify the verse sung (the *Sanctus*), and that verse is 6:3. They do not transcribe p. 128 n. 9. No fix is owed there (item 206).

The clipped marginalia (p. 129's inner-left glosses, and the outer-right glosses of pp. 128 and 130) are scan-edge losses that a re-read cannot recover. They stand as the builder recorded them, with 19 glosses and bracketed supplied letters (item 208).

## PASS 4 — ledger: `build-citations.py` → `build-index-json.py` (the mandatory pair)

| | result |
|---|---|
| ledger | **51,216 records**, of which **30 are `bon-regim`**. The re-run output is **byte-identical** to the committed `index/citations.tsv` (`git status` clean) |
| QA flags | **218**, of which **none is this work's** (`manual-review/citation-qa-report.md` has no `bon-regim` line) |
| printed slips (r. 57 C2) | 24 annotated, 0 stale · anaphora unresolved 486 |
| site data | crossref **1,969 chunks cited / 11,803 backlinks**; authorities 89 / 444 / 20,712; goto 2,491 chunks |

**The 30 rows:** 24 scripture rows, all `apparatus-explicit` at confidence A and all correct, including n. 11's editors' bracketed *[Prov. 6, 4.]*. The remaining 6 are crossrefs: *Breviloq. p. I. c. 2* → `bon-brev-p1-c2` ✓; *IV. Sent. d. 50. p. I. a. 2. q. 2* → `bon-sent-IV-d50-p1-a2-q2` ✓; p130-7 *supra pag. 128, nota 1* → `bon-regim#fn-p128-1` ✓; p130-14 *pag. 128[, notam 1]* → `bon-regim` with **no `fn-` anchor** (J-17's class); p129-3 *Itinerar.* → `work:itinerarium` only.

**Measured absences, each checked corpus-wide:**
- p. 128 n. 9 *Isai, 6, 4.* makes **no record** (the comma defeats the parse). There is therefore no false Isa. 6:4 row and no QA line.
- p. 128 n. 2 *Quaestion. Disput. de Mysterio Trinit. q. 1. a. 2.* makes **no record**. **No chunk in the corpus** produces a crossref row from a *de Mysterio Trinit.* reference.
- p. 128 n. 2 *Collation. de septem Donis … collat. 3. n. 5* and p. 129 n. 9 *Cullat. de septem Donis … collat. 2. n. 10-13* make **no record**. **No chunk in the corpus** produces a crossref row from a *de septem Donis* reference.
- p. 129 n. 9's second, coordinate locus *; p. II. a. 2. q. 1.* makes **no record** (only the first IV *Sent.* locus binds).
- p. 129 n. 3 *Itinerar. mentis in Deum, c. 4. n. 3* binds to **the work only**. That is the corpus-wide behaviour: 26 other `Itinerar.` rows in 21 chunks bind to `work:itinerarium`, and only the two bare forms reach a chapter (`bon-red` *Itinerar. c. 3.* → `bon-itin-c3`, `bon-brev-p4-c1` *Itinerar. c. 4.* → `bon-itin-c4`). The intervening *mentis in Deum* blocks the chapter.

## THE SITE: why p. 128 n. 3's brace schema is flattened (item 214)

The source is right. The source keeps *si cuncta {* and the three members on hard-broken lines (two trailing spaces), in both languages. **They are flattened twice before the reader sees them:**

1. **`site/scripts/build-content.mjs` `cleanApparatusEntry()` (l. 146)** does `.replace(/\s+/g, " ")` on every apparatus half. Every newline, hard break and paragraph break is gone before `content.json` is written (verified: `content.json` holds *… ut hoc loco si cuncta { de nihilo creantis … potentiam, gubernantis …* on one line).
2. **`site/src/components/text-reader.tsx` l. 303–304 (and 319 for `tr-` notes)** render numbered entries with `renderInline()`, which has no line-break handling. Only the unanchored notes (`renderParagraphs()`, l. 336) keep paragraphs, and they can do so only because `extractUnanchoredBlocks` bypasses `cleanApparatusEntry`.

**Corpus check.** A scan of every `vol*/*.md` apparatus def (the parser's own regex) finds **hard breaks in exactly one entry, `bon-regim` p128-3 (both halves). No other chunk's hard breaks are flattened, because no other chunk has any.** Separately, **103 entry-halves in 51 chunks** contain blank-line paragraph breaks, which the same two steps flatten. That set is heterogeneous: genuine paragraphs (`bon-praep` p. 99 n. 1, the case the builder named), page comments trailing the last def (`bon-sent-I-d2-a1-q2` n. 11), and `- ` list schemas (`bon-ioan-c10-v1-10` p. 383 n. 5). A blanket paragraph fix would change those 51 chunks in three different ways, so it is out of this gate's scope and recorded only.

**The smallest fix** (a code commit for Wilson's OK) changes only entries that contain a hard break, so on today's corpus it changes **only p128-3**:
- `build-content.mjs` `cleanApparatusEntry()`: before the whitespace collapse, turn a blank line that directly precedes a hard-broken line into a hard break (so *si cuncta {* opens its own line), and turn each hard break (`/ {2,}\n\s*/`) into a single `"\n"` that survives the collapse. All other whitespace collapses as now.
- `text-reader.tsx`: the numbered-entry and `tr-` renderers call a small `renderLines()` (split on `"\n"`, `<br/>` between, each line through `renderInline`). It is identical to `renderInline` for any text without `"\n"`.
- Verify: `content.json` differs from before **only in `bon-regim` p128-3**, `site/out/regimine-animae/…` shows the four lines in both languages, and `tsc` is clean.

---

## THE DOCKET: items 200–217 (each answerable in one word; ⭐ = recommendation)

### A. Register (200–203)

**200. Ruling 199's provisional rows plus the builder's four** (Pass 2 table: the triad, "the best God", humble / devout / unsullied heart, "visceral", "mind" for *animus*, the fear / sorrow / ardour gradation, modesty, "decency" with *dehonestasti* "disgraced", the justice and observance rows, "Here it ends."; *vilipensio* "slighting", *interpellatio* "intercession", *honorificentia* "honouring", Ps. 96:9 "the Lord most high"). Every row conforms at every site. ⭐ **Ratify all as the Opusc. VII rows, binding the later Classis I works** (the ruling-89 / 116 / 145 / 171 form).

**201. The governed rows and ratified corpus rules** (piety 7 / 7, the lone suave sites, contuition / intuition, *ratio*, devotion, affection, gifts, complacency, the penance rows, the Eucharist, idleness). Every apparent mismatch was read and is a false hit. ⭐ **Record as checked; no edit.**

**202. The two `tr-` notes** (`tr-corrigenda-p128` ruling 191, `tr-lumen` ruling 197) each state their ruling correctly. ⭐ **Ratify as built.**

**203. Rulings 192–198 as applied** (neutral feminine forms with one Notes line, the triad, "visceral", "decency", Tit. 2:12, "lumen", and the brace schema in the source). ⭐ **Record as applied** (198's site display is item 214).

### B. Printed text (204–208)

**204. The five "(so printed)" sites, all confirmed on the plate** (Pass 3): *Isai, 6, 4.*, *conspcctu*, *Dolc*, *tc*, *Cfr Cullat.* Each is transcribed as printed, with a Notes sentence, and the English renders the sense. That is ruling 70's form already. The three italic *c*-for-*e* sites (*conspcctu* is roman, *Dolc* and *tc* italic) look like broken or foul sorts, not slips of the pen, and either way the treatment is the same. ⭐ **Record as built.**

**205. The scouting sheet's l. 127** ("None found … *Dolc* … scan errors (plate reads correctly)") is wrong about *Dolc* and missed all five sites. *Options:* (a) **correct the line**: keep the sentence and add the bracket "[*Dolc* is the PLATE's reading (italic *c*, no eye, 8×), not a scan error; the builder found five so-printed sites, p. 128 n. 9 *Isai, 6, 4.*, ¶ 4 *conspcctu*, ¶ 6 *Dolc*, ¶ 8 *tc*, p. 129 n. 9 *Cfr Cullat.*; corrected at the gate, ruling 205]"; (b) record it here only. ⭐ **(a)**, the ruling 149 / 178 form: the sheet is a source later builders read.

**206. The sheet's "Isai. 6:3"** (ll. 59, 152) identifies the *Sanctus* verse correctly and does not quote p. 128 n. 9. ⭐ **No sheet change; record.**

**207. ⚠ Mechanical defect: `bon-regim`'s `## Notes` contradicts itself on Isa. 6:4.** The "Gate items" paragraph, item (1), says *Isai, 6, 4.* "(p. 128 n. 9; the resolver records Isa. 6:4)". Its own item (2) and the so-printed paragraph say "makes no record", and the ledger confirms that (Pass 4). ⭐ **Fix the one parenthesis to "(p. 128 n. 9; the resolver makes no record)"**. This is a Notes-only edit, with no text, apparatus or rendered change, and it is committed with the rulings.

**208. Clipped marginalia** (19 glosses, both scan edges, bracketed letters from the text layer and the sense). ⭐ **Record as built** (ruling 125's form).

### C. Records, tools and code (209–215)

**209. J-23 queued:** *Quaestion. Disput. de Mysterio Trinit. q. N. a. N.* (and its abbreviations) binds to `bon-qmt-qN-aN`. Today it makes no record anywhere in the corpus. Test case: p. 128 n. 2 → `bon-qmt-q1-a2`. Before/after byte comparison. ⭐ **Queue in the J-list job; no chunk change.**

**210. J-24 queued:** *Collat(ion). de septem Donis Spir(itus) S. collat. N. n. M* binds to `bon-don-cN` (with `#n-M` once J-18 lands). Today it makes no record anywhere in the corpus. Test cases: p. 128 n. 2 *collat. 3. n. 5* → `bon-don-c3`, and p. 129 n. 9's printed ***Cullat.*** *collat. 2. n. 10-13* → `bon-don-c2`. The second checks that the row tolerates the misprint, or that it is deliberately left unbound and recorded. ⭐ **Queue; no chunk change.**

**211. J-25 queued:** *Itinerar. mentis in Deum, c. N. (n. M)* binds to `bon-itin-cN`. Today the intervening *mentis in Deum* stops it at `work:itinerarium`, at 26 rows in 21 chunks besides this one. Test cases: p. 129 n. 3 → `bon-itin-c4`, plus the two bare forms (`bon-red` *Itinerar. c. 3.*, `bon-brev-p4-c1` *Itinerar. c. 4.*) as the controls that must not change. ⭐ **Queue; no chunk change.**

**212. J-26 queued as a watch:** p. 128 n. 9 *Isai, 6, 4.* (a comma after the book) makes no record. If a parse fix ever makes it bind, the row must carry the r. 57 C2 printed-slip annotation to **Isa. 6:3** and must not silently index 6:4. ⭐ **Queue as a test case only, with no barrier and nothing to fix now** (the ruling 151 form).

**213. J-17 test cases recorded:** p. 130 n. 14 *vide pag. 128, notam 1* → `bon-regim` with no `fn-` anchor, where n. 7's *nota 1* gets `#fn-p128-1`. This is the *notam* accusative form that a widened `nota(m|s)?` must catch. Also p. 129 n. 9's unbound coordinate locus *; p. II. a. 2. q. 1.* ⭐ **Record in the J-list job; nothing owed at the close.**

**214. The brace schema on the site** (ruling 198; the § THE SITE analysis above). The flattening happens in `build-content.mjs` `cleanApparatusEntry()` (whitespace collapse) and in `text-reader.tsx` l. 303–304 / 319 (`renderInline`, no line breaks). *Options:* (a) **one code commit**, the hard-break-only fix described above: `cleanApparatusEntry` keeps hard breaks (and opens a hard-broken display on its own line), and the numbered and `tr-` renderers turn `"\n"` into `<br/>`. Verify that `content.json` changes **only** at `bon-regim` p128-3, that the four lines show in `site/out` in both languages, and that `tsc` is clean. (b) Record only; the source keeps the lines. (c) Also restore paragraph breaks corpus-wide (103 halves / 51 chunks, three different shapes). ⭐ **(a)**: it renders ruling 198 as ruled and touches nothing else. (c) is a separate job and should be scoped on its own.

**215. `VOL8_WORKS` owes its Opusc. VII row.** `site/scripts/build-progress.mjs` currently ends at `perfectione-vitae-sorores` 107–127 (l. 215), and `build-progress` warns "WORK SLUG NOT IN THE VOL V/VI MAP: regimine-animae". ⭐ **One code commit at the close:** `{ slug: "regimine-animae", title: "De regimine animae", first: 128, last: 130, complete: true, classis: CLASSIS_I }` (the ruling-184 form), then a full site build checked in `site/out/`: `/tome/8` lists seven Classis I works, with the card "One text · Quaracchi pp. 128–130", and `/progress` reaches Tome VIII **128 / 676**. If (a) is taken at 214, the same build verifies both.

### D. Plates and close (216–217)

**216. Plates.** `raw/vision/vol8/` holds 25 files. **pp. 129–130 = 2 files, 4.5 MB**, are this work's build plates (gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). **Keep p. 128** (the work's first leaf: the p. 99 / 107 precedent), **p. 131** (Opusc. VIII's first leaf, for its mini-pilot), pp. 68, 88, 99, 107, the reference set (pp. 1, 2, 28, 229–233, 579–583, 678, 679, 758) and `plate-lignum-vitae.png`. This gate's crops are in the session scratchpad only. ⭐ **Delete pp. 129–130 after Wilson rules** (23 files kept). The command is Wilson's to OK:
```
ls raw/vision/vol8/p-129.png raw/vision/vol8/p-130.png | wc -l   # expect 2
rm raw/vision/vol8/p-129.png raw/vision/vol8/p-130.png
```

**217. The close.** ⭐ **Close Opusc. VII on the record once 200–216 are ruled and applied.** Text: none. Notes: item 207 (one parenthesis). Sheet: item 205 (one bracket). Code: item 214 (if (a)) and item 215 (the `VOL8_WORKS` row), with one site build. Plates: item 216. J-23–J-26 and the J-17 cases are queued in the J-list job, which needs its own approval. **No deploy:** ruling 11's next deploy boundary is after Opusc. X. Push and deploy stay Wilson's separate OKs. **Opusc. VIII *De sex alis Seraphim* (pp. 131–151) needs its own mini-pilot and its own "which model, and go?"**, because ruling 187 approved nothing past Opusc. VII.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. The one mechanical defect found (item 207, the Notes self-contradiction) is listed, not fixed. Nothing in the chunk, any tool, any site file or the scouting sheet was changed. The ledger pair was re-run and its output is byte-identical.

## SUITE AT THE GATE (2026-11-30)

| check | result |
|---|---|
| marker pairing, ¶ sequence, display lines, per-page runs | clean (Pass 1): 35 = 35 = 35 in order, ¶ 1–10, 3 / 3 headings, 13 / 13 blocks |
| `validate-chunk.py vol8/bon-regim.md` | 1 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN (31 files) |
| `check-vol5-apparatus.py --volume vol8` | 31 chunks, 1,226 entries, all pass |
| `check-vol5-census.py` | vol8 31 / 31, 91 runovers (79 / 12), rosters agree |
| `build-citations.py` → `build-index-json.py` | 51,216 records (byte-identical; 30 ours); QA 218 (0 ours); slips 24 |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`.

## RULINGS APPLIED — CLOSED (2026-11-30)

Wilson approved docket 200–217 as recommended ("approve all"); recorded as Vol VIII rulings 200–217 (`1339a89`). Applied:

- **Ruling 205 (a)** (`3904e4a`): `manual-review/regimine-animae-pilot-scouting.md` l. 127, sentence kept, bracket added: "[*Dolc* is the PLATE's reading (italic *c*, no eye, 8×), not a scan error; the builder found five so-printed sites, p. 128 n. 9 *Isai, 6, 4.*, ¶ 4 *conspcctu*, ¶ 6 *Dolc*, ¶ 8 *tc*, p. 129 n. 9 *Cfr Cullat.*; corrected at the gate, ruling 205]". Nothing else in the sheet touched (ruling 206: ll. 59, 152 "Isai. 6:3" left).
- **Ruling 207** (`b565151`): `vol8/bon-regim.md` `## Notes` "Gate items" (1), "(p. 128 n. 9; the resolver records Isa. 6:4)" → "(p. 128 n. 9; the resolver makes no record)". Notes only; ledger byte-identical after.
- **Rulings 209–213:** J-23 (*de Mysterio Trinit.* → `bon-qmt-qN-aN`), J-24 (*de septem Donis … collat. N* → `bon-don-cN`, incl. *Cullat.*), J-25 (*Itinerar. mentis in Deum, c. N* → `bon-itin-cN`, two bare-form controls), J-26 (*Isai,* comma form, watch only) queued, and the J-17 test cases (p. 130 n. 14 *notam*; p. 129 n. 9 coordinate locus) recorded, all in the rulings record (`vol8-pilot-setup.md`). No tool run (the J-list job is its own approval).
- **Ruling 214 (a)** (`b9e3cef`, code only): `site/scripts/build-content.mjs` `cleanApparatusEntry()` keeps each hard break (`/ {2,}\n\s*/`) as `"\n"` and turns a blank line directly before a hard-broken line into a break; all other whitespace collapses as before. `site/src/components/text-reader.tsx` gains `renderLines()` (`"\n"` → `<br/>`, each line through `renderInline`), used by the numbered (editorial) and `tr-` renderers. **Verified:** a structural diff of `site/src/data/content.json` against the pre-change build finds exactly **two** changed values corpus-wide, `bon-regim` p128-3 `la` and `en`; `site/out/regimine-animae/text.html` renders *ut hoc loco* / *si cuncta {* / the three members on four lines (`<br/>`) in Latin, and "as at this place:" / "if all things {" / the three members likewise in English; `tsc` clean.
- **Ruling 215** (`ce872e5`): `VOL8_WORKS` row `regimine-animae` 128–130, `complete: true`, Classis I. Full site build passed (`next build` 3,324 static pages, first run, no segfault; pagefind 2,491 pages); no derived `site/vercel.json` change. `site/out/tome/8.html` lists *De regimine animae* with the card "One text · Quaracchi pp. 128–130"; `/progress` Tome VIII **128 / 676** pp.; the "WORK SLUG NOT IN THE VOL V/VI MAP" warning is gone.
- **Ruling 216:** `raw/vision/vol8/p-129.png`, `p-130.png` deleted (listed first: 2; directory 25 → 23). Kept: p. 128, p. 131, pp. 1, 2, 28, 68, 88, 99, 107, 229–233, 579–583, 678, 679, 758, `plate-lignum-vitae.png`.
- Rulings 200–204, 206, 208: record / ratify as built; no edit.

Suite after the edits: apparatus vol8 31 chunks / 1,226 entries, all pass · census vol8 31 / 31, 91 runovers (79 gutter / 12 page; 29 positive / 2 negative), rosters agree · style CLEAN (31 files) · `validate-chunk.py` 1 / 1 · live flags none · citations 51,216 (byte-identical; 30 ours) / QA 218 / slips 24 / anaphora unresolved 486 · crossref 1,969 cited / 11,803 backlinks · authorities 89 / 444 / 20,712 · content 2,491 / 2,491, 28 books · `next build` passes (3,324 pages) · `tsc` clean.

**Opusc. VII is closed** (ruling 217). No deploy (ruling 11's next boundary is after Opusc. X). Push and deploy stay Wilson's separate OKs. Opusc. VIII *De sex alis Seraphim* (pp. 131–151) needs its own mini-pilot and its own "which model, and go?".
