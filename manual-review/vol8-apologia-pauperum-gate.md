# Vol VIII — Opusc. XI *Apologia pauperum* WORK-CLOSE GATE (pp. 233–330; rulings 357–361) — DOCKET 362–385 APPLIED (Wilson: "Approve all", 2026-12-03); 386 / 387 NOT APPROVED

**STATUS: RUN 2026-12-03 (Sonnet, read-only).** Nothing was applied: no chunk text, no Notes, no tool, no site file, no plate, no `VOL8_WORKS` flag, no push, no deploy, no `git stash`. The three-step ledger was re-run and is **byte-identical** to the committed files (`git status` clean after it). The only files this gate writes are this record and the START HERE block in `next-session-resume.md`. **Scope:** all fifteen chunks of the work, `bon-apol-prol`, `c1`–`c6`, `c7-a`, `c7-b`, `c8`–`c11`, `c12-a`, `c12-b` (1,036 apparatus entries, pp. 233–330); last chunk commits `78540cf` + `dee1711`.

**How to answer.** "Approve all" takes every ⭐ (items 386 and 387, push and deploy, carry no ⭐: each is Wilson's own OK, separately). Otherwise give the item number and the option letter. Vol VIII rulings run 1–361 (`vol8-pilot-setup.md`), so this docket is numbered **362–387**. The J-list runs to J-39 (ruling 348); the new resolver cases are numbered **J-40, J-41, J-42**.

**Result in one paragraph.** The mechanical suite is green on every check. The apparatus is exact: 1,036 entries = the sum of `KNOWN_TOTALS_VOL8` for pp. 233–330, all 98 leaves; every one of the ten seam leaves splits cleanly (both chunks agree) and every printed note is owned exactly once; thirteen seam/edge leaves were read on the 300 dpi plates and all agree. The register scan found **no collision that changes sense** but **seven small real ones** (items 365–373: the *dominium/proprietas* pair, *zona* "purse" vs "girdle", *caligae* shoes/boots, *officium* "On the Duties", *intellectus* at c3 ¶ 8, *abdicat* "renounces", plus the borderline *dominium* sites), each a one-to-three-word English edit. **No `tr-` note exists in the work** (none was owed: "lumen", "suave", *vacare* "rest" do not occur in the English). The carried-items file `apologia-pauperum-gate-items.md` has **five factual errors** (§ MECHANICAL DEFECTS), none in a chunk.

---

## PASS 1 — build and structure: **CLEAN**

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **67 chunks, 3,431 entries, all checks passed.** Apologia: prol 11 · c1 43 · c2 57 · c3 79 · c4 52 · c5 95 · c6 49 · c7-a 76 · c7-b 73 · c8 95 · c9 105 · c10 78 · c11 58 · c12-a 83 · c12-b 82 = **1,036**; La = En in every chunk; no `PENDING` left anywhere in vol8 |
| per-leaf totals pp. 233–330 vs `KNOWN_TOTALS_VOL8` | **98 / 98 leaves match; sum 1,036 = 1,036** (gate script, § SEAMS) |
| `check-vol5-census.py` | vol8 **67 chunks on disk, 67 in ledger; 207 runovers (181 gutter, 26 page; 59 positive / 8 negative); "Rosters agree"**. The Apologia's page-crossing runovers: p. 277 n. 11 · p. 291 n. 15 · p. 319 n. 9 · p. 329 n. 9 |
| `validate-chunk.py vol8/bon-apol-*.md` (each) | **15 / 15 OK** |
| `check-live-flags.py vol8` | 67 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN, 67 files**; corpus scan **11 issues / 6 chunks / 2,528 scanned, zero ours** (PAIR 10 / 5, V5LABEL 1 / 1; the same eleven as Gate B's close) |
| `node site/scripts/build-content.mjs` | **2,527 questions, 2,527 translated** |
| `cd site && npx tsc --noEmit` | **clean** (exit 0) |
| `npm run build` | **exit 0**, inside the sandbox (Google Fonts did not block); 2,527 json + plain.txt pairs, 5,956 printed-page stubs; build-progress **Tome VIII 325 / 676 pp.** (Classis I 227 + Apologia 98) |
| `paragraphs:` frontmatter = the printed ¶ runs, Latin = English | **15 / 15**: prol 1–3 · c1 1–11 · c2 1–15 · c3 1–26 · c4 1–20 · c5 1–31 · c6 1–20 · c7-a 1–20 · c7-b 21–40 · c8 1–23 · c9 1–29 · c10 1–19 · c11 1–17 · c12-a 1–20 · c12-b 21–41 (every `N.` run in the Latin and in the English equals the range; 274 numbered ¶¶ in all); **page comments identical in both languages and equal to `printed_pages:`** in every chunk; Latin and English markers each exactly one per def, same order (15 / 15) |
| c7 / c12 pair titles in `site/out` | **render:** `Cap. 7 (¶¶ 1–20)`, `Cap. 7 (¶¶ 21–40)`, `Cap. 12 (¶¶ 1–20)`, `Cap. 12 (¶¶ 21–41)` (read in `site/out/apologia-pauperum/c7-a.html`, `c7-b.html`, `c12-a.html`, `c12-b.html`; `<title>` of c7-b = `Cap. 7 (¶¶ 21–40)`); `/tome/8` and `/progress` carry the work as *Apologia pauperum contra calumniatorem* / "Apology for the Poor against the Calumniator", "a prologue and 12 capitula", pp. 233–330, 98 / 98 pp., under the heading *Classis II. Opuscula ad Ordinem spectantia* |

## PASS 2 — the seams, re-derived from the built files (and the plates)

Method: a gate script parsed every chunk's `[^pN-k]:` defs, took the set of notes each chunk owns per leaf, checked Latin markers = English markers = defs (exactly once each), and compared the union per leaf with `KNOWN_TOTALS_VOL8`. Then the plates (`raw/vision/vol8/p-NNN.png`, 300 dpi, scaled 0.4–0.5×, never full-size) were read at thirteen leaves: the chapter heading, the body anchors above and below it, the footnote count.

| seam | leaf total | outgoing chunk | incoming chunk | on the plate |
|---|---|---|---|---|
| prol \| c1 | p. 235 head (leaf edge; prol = pp. 233–234, 5 + 6) | prol: no p. 235 note | c1: nn. 1–8 | ✓ read: `Capitulum I.` at the head of p. 235, 8 notes |
| c1 \| c2 | p. 239 = 9 | c1 nn. 1–5 | c2 nn. 6–9 | ✓ read: anchors ¹–⁵ (*excelsus … rigorem*) above `Capitulum II.`, ⁶–⁹ (*sententias, explicare, corpore, Augustinus*) below |
| c2 \| c3 | p. 244 = 10 | c2 nn. 1–8 | c3 nn. 9–10 | ✓ read: eight anchors above `Capitulum III.` (last *obcaecatus*⁸), *quidve*⁹ and *reducit*¹⁰ below |
| c3 \| c4 | p. 252 head (leaf edge; p. 252 = 10, all c4's) | c3 ends at the head of p. 252 with no note on it | c4 nn. 1–10 | per-leaf count only (heading position from c3/c4 Notes; not re-read) |
| c4 \| c5 | p. 257 = 8 | c4 nn. 1–6 | c5 nn. 7–8 | ✓ read: six anchors above `Capitulum V.` (*ventura … superius*⁶), *Lucas*⁷ and *Corinthios*⁸ below |
| c5 \| c6 | p. 266 = 8 | c5 nn. 1–4 | c6 nn. 5–8 | ✓ read: four anchors above `Capitulum VI.` (*carnis, immutet, supra, dolo*), *novae*⁵ … *circumstantiarum*⁸ below |
| c6 \| c7-a | p. 272 head (leaf edge; p. 272 = 11, all c7-a's) | c6 ends p. 271 | c7-a nn. 1–11 | per-leaf count only |
| c7-a \| c7-b | p. 279 = 9 (¶ 20 \| ¶ 21) | c7-a nn. 1–4 | c7-b nn. 5–9 | ✓ read: *textus¹, Beda², Lucae³, Rabanus⁴* in the left column, ¶ 21 *Nepotianum*⁵ opens the right column |
| c7-b \| c8 | p. 286 = 10 | c7-b nn. 1–2 | c8 nn. 3–10 | ✓ read: *extremis*¹, *ait*² above `Capitulum VIII.`; *bonum*³ … below |
| c8 \| c9 | p. 294 = 7 | c8 nn. 1–4 | c9 nn. 5–7 | ✓ read: *Maria, dicebat, Glossa, diripi* above `Capitulum IX.`; *Bernardi*⁵, *mortem*⁶, *sunt*⁷ below |
| c9 \| c10 | p. 304 = 10 | c9 n. 1 | c10 nn. 2–10 | ✓ read: *latronum*¹ above `Capitulum X.` (~0.21), *cupiditas*² below |
| c10 \| c11 | p. 310 = 9 (all c10's; **nothing forwarded**) | c10 nn. 1–9 | c11 opens p. 311 at n. 1 | ✓ read: all nine anchors above `Capitulum XI.`; Cap. XI ¶ 1 carries no anchor |
| c11 \| c12-a | p. 316 = 12 | c11 nn. 1–6 | c12-a nn. 7–12 | ✓ read: six anchors above `Capitulum XII.`, *quus*⁷ … *seq.*¹² below |
| c12-a \| c12-b | p. 323 = 13 (¶ 20 \| ¶ 21, mid-leaf) | c12-a nn. 1–6 | c12-b nn. 7–13 | ✓ read: six anchors in ¶ 20 (*recedat … Laudibus*⁶); ¶ 21 opens at the foot of the left column with no anchor, *purgati*⁷ heads the right column |
| end | p. 330 = 4 | c12-b nn. 1–4 (the footer opens with the tail of p. 329 n. 9) | — | ✓ read: ¶ 41, `EXPLICIT APOLOGIA PAUPERUM.`, the ornamental rule; nothing below |

**Every printed note on pp. 233–330 is owned exactly once** (98 leaves; the ten split leaves above are the only leaves where two chunks own notes; no gap, no overlap). **Plate spot-check: 13 leaves** (235, 239, 244, 257, 266, 279, 286, 294, 304, 310, 316, 323, 330): **all agree with the built files.**

## PASS 3 — register consistency (whole work, English + apparatus)

Method: a gate script (not committed) paired each Latin site with its English unit (¶, or note La / En), counted renderings, and listed every site of any row that split. "Sites" = Latin forms in the body and the La halves.

| row | Latin sites | English | finding |
|---|---|---|---|
| ***perfectio / imperfectio*** (the Cap. II ¶ 2 definition: "the perfection of this life is, not that we have no sin, but that it *reign not in our mortal body*"; "if perfection is that sin reign not in us, then imperfection is that it reign") | 419 (incl. 67 *imperfectio*) | "perfection / imperfection" 420 (68) | **one-to-one; the definition and its chain hold at every later use.** The five unpaired units are benign: c7-a ¶ 14 *ad perfectum Christum sequi* → "to perfection" (adverbial); c8 p. 286 n. 6 and p. 291 n. 10 quote variant readings; c5 p. 264 n. 11 and c12-a p. 319 n. 9 are Notes-side glosses. **Ratify (item 374).** |
| ***abdicatio / abrenuntiatio / renuntiatio*** | abdic- 37 · abrenunti- 7 · renunti- 20 | "abdicat-" 35 + 1 verb · "abrenunciation / abrenounce" 5 + 2 · "renounce" 19 (no "renunciation": the noun does not occur) | **the three-way row holds.** One drift: **c6 ¶ 20 and p. 271 n. 7 render *abdicat* (verb, Ambrose on the fast) "renounces"**, colliding with *renuntiare* "renounce" (item 373). c12-a ¶ 20 *relinquat* is "relinquish" (a different word, correct). |
| ***loculi*** | 64 (prol 1, c1 6, c2 3, c7-a 1, c7-b 26, c8 3, c10 22, c12-b 2) | "purse(s)" every site (plus "scrip" / "bag" only for *pera* / *sacculus* in the same ¶) | **uniform "purse"** (item 367) |
| ***sacculus*** | 6 real sites (c7-a ¶ 11, p. 275 n. 7; c7-b ¶ 39 ×2; c10 ¶ 8; c12-b p. 329 n. 9 is *saeculi* spelled *sacculi* as printed, rendered "this age") | "purse" at Luke 10:4 / 22:36 (Douay) and in the Gloss; **"bag" once**, in Du Cange's gloss *pera, sacculus* (c7-a p. 275 n. 7) | collides with *loculi* "purse" (c7-b ¶ 39: *de loculis vixit* "he lived from the purses" beside *sine sacculo et sine pera* "without purse and scrip"), 6 sites (item 367) |
| ***zona*** | 10 | **"purse" ×2** (Matt. 10:9 *in zonis vestris* "in your purses", c7-a ¶ 5, c8 ¶ 19, Douay) · **"girdle" ×8** (c2 ¶ 6 *aes in zona*; c7-a ¶ 12; c10 ¶¶ 4, 5, 6, 8 incl. *aes in zonis* "brass in their girdles"; p. 305 n. 6, p. 307 n. 9) | **real collision: the same verse reads "purses" at c7-a ¶ 5 / c8 ¶ 19 and "girdles" at c10 ¶ 4–5, and *loculi* is "purses" beside it** (item 367) |
| ***pera*** | 18 | "scrip" 18 | uniform |
| ***caligae / caligas*** (not *caligo*, "darkness", 5 further hits) | 4 + 4 | c7-a ¶ 8 *caligas non habebant* **"had no shoes to take away"**; c7-a ¶ 12 (Jerome to Ageruchia) **"no shoes on the feet"**; the **same two sentences in c10 ¶ 6 read "no boots to take away", "no boots on their feet"**; c10 ¶ 7 *Calcea te caligas tuas* "Put on thy boots", Bede *caligulae / caligae* "[boots]" / *sandalia* "[sandals]", Papias "sandals" | **confirmed collision (item 368).** *calceamentum* "shoe" 37 / 33 holds everywhere. |
| ***officium*** (not *De Officiis*) | 46 | "office" 31 (ecclesiastical / pastoral: *officium praelationis* "office of prelacy" c3, *sacerdotale officium* c12-a; *officii dignitas* c2 ¶ 13) · "duty" 15 (Ambrose's chain *medium / perfectum officium*, c2 ¶ 15 ×5; c7-b, c8, c12-b) | **holds by sense** (the Ambrose technical chain "duty", the rest "office"); ratify (item 374) |
| ***De Officiis*** | 11 | "On Duties" 8 (c2 ¶ 15, c3 ¶ 4, c7-b ¶¶ 24, 27, c8 ¶ 17 + p. 289 n. 7 + p. 290 n. 2, c9 ¶ 17); **c12-b ¶ 31 "On the Duties"**; the full title in notes "On the Duties of Ministers" (c12-a p. 322 n. 4, c12-b p. 323 n. 9, the Latin *de Officiis ministrorum*, as printed) | **one drift: c12-b ¶ 31 "On the Duties" (item 369)** |
| ***notificatio*** | 5 (prol ¶ 3, c2 ¶ 3 ×2, c3 ¶ 1, ¶ 4) | "the making known" 5 (c2 ¶ 3 "makings known" in the plural) | **holds; clumsy plural once** (item 370) |
| ***penuria / penuriosus*** | 42 | "penury" 39 · **"penurious" at every *penuriosus* site (9 + 1)** · "want" 4 (c5 ¶ 6 *pro penuria et difficultate* "from want", c5 ¶ 16 Phil. 4:12 Douay "suffer want", c11 ¶ 14 *rerum penuria* "want of all things", c9 ¶ 14) | **holds**; the c5 ¶ 6 "want" is the one body-prose exception; ratify (item 374) |
| ***dominium*** (*dominium / dominio / dominii*; *domini* "lords / owners" excluded) | **48** | **"ownership" 40; "dominion" 8** (see the table below) | **item 365** |
| ***proprietas*** | 45 | "ownership" 49 (incl. paired sites) · **"property" 14** (c3 ¶ 23; c7-a ¶ 3 "ownership and property", ¶ 15, ¶ 16 ×2 "properties"; c8 ¶ 2 ×2, ¶ 5 "by right of property", ¶ 18; c10 ¶ 11, ¶ 13, p. 309 n. 5; c11 p. 312 n. 5 ×2 (*Institutes*, *proprietates*)) · "proper" 3 | **the pair *dominium et proprietatem* is rendered two ways (item 366)** |
| ***ius*** "right" / ***lex*** "law" | 69 / 78 | "right" 65 (+ titles) / "law" 80 | **held.** Departures: *De Regulis iuris* "On the Rules of Law" ×3 (c8 p. 293 n. 12, c11 p. 312 n. 7, p. 313 n. 3: titles), *iure communi* "common law" (c8 p. 293 n. 12); strained sites: *iura omnia positiva* "all positive rights" (c12-a ¶ 10 — the only *positiv-* in the work), *iura civilia / canonica* "civil / canonical rights" (c11 ¶ 11), *per nova iura* (c12-b ¶ 34), *iure fori / iure poli* (¶ 39, *polus* glossed "heaven"); ratify (item 374) |
| ***status / gradus / praelatio / praelatus*** | 101 / 27 / 17 / 15 | "state" 101 (never "status") / "degree" 23, "step" 4 / "prelacy" 16 / "prelate" 17 | **uniform** |
| ***religio*** (noun) | 49 | "the religious life" 31 · "religion" 15 (c5 ×8 and c7-a ×5, the faith / *christiana religio* sense, + c9, c12-a) · "(religious) order" 6 (*religiones*) | **three senses, three renderings, by sense; no collision** (item 374) |
| ***cumulus / culmen*** | 13 / 19 | *cumulus perfectionis* **"full measure"** 8 (c8 ¶ 7 "(*cumulus*)", ¶ 9 ×2, ¶ 10 ×3, ¶ 11; c10 ¶ 16 "(*cumulus*)") · *cumulatio / cumulari / cumuli* "heaping up / heaped / heaps" 5 (c2 ¶ 7; c8 ¶ 10, ¶ 17 ×2) · *culmen* "summit" 17, "height" 1 | **holds by sense; c8 p. 288 n. 10 records the editions' *cumulum* / *culmen* variant** (item 371) |
| ***passio / appetitus / desiderium*** | 26 / 9 / 51 | *passio* "passion" 20, **"suffering" 6 in c4 ¶¶ 1–3, 13, 20, p. 255 n. 4** · *appetitus* "desire" 4 (prol ¶ 3, c5 ¶¶ 3, 7, 16) / "appetite" 3 (c7-b ¶ 28, c8 ¶ 17, c9 ¶ 29) · *desiderium* "desire" 58 (+ "longing" 2, "wish" 7) | **sense-split rows, no collision in one argument:** *appetitus* and *desiderium* stand together only at c3 ¶ 13, c8 ¶ 17, c9 ¶ 29 and there they are kept apart (item 374) |
| ***census*** | 8 | "wealth" 8 (c7-b ¶¶ 24 ×3, 26, 28, p. 280 n. 5; c11 ¶ 15; c12-a ¶ 20) | **uniform** |
| ***intellectus*** | 15 | "understanding" 10 · "intellect" 5 (c2 ¶ 12 *intellectuale*, c6 ¶ 20, c7-a ¶ 1, c7-b ¶ 28) | **one collision: *intellectus / affectus* is "understanding / affection" at c3 ¶ 8 but "intellect / affection" at c6 ¶ 20, and c7-b ¶ 28's "intellect … appetite"** (the carried file says "c5 ¶ 20"; it is **c6 ¶ 20**) (item 372) |
| ***intelligentia / intelligere*** | 116 | "understand" 49 · "intelligence" 13 | **c12-b ¶ 38 and p. 329 n. 3 *intelligit* "understandeth" (Ps. 40:2 Douay) beside "intelligence"** (the carried file's item 7); ratify (item 374) |
| 2 Cor. 12:9 / 12:10 | 2 | c6 ¶ 7 *virtus in infirmitate perficitur* "virtue is made perfect in infirmity" (Douay "power") · c5 ¶ 9 *Quando infirmor, tunc potens sum* "When I am infirm, then am I powerful" (Douay "weak"); c5 p. 258 n. 12-ish apparatus quotes 12:10 (c4 has no 12:10 site; the carried file says it does) | **both disclosed departures from Douay, consistent with the one-word rows *virtus* "virtue", *infirmus* "infirm"; ratify** (item 378) |
| "thou / thy" | | second-person quotations only (c1 ×9 "thy" … c9 ×33 "thou", c11, c12; none in prol, c4, c10 beyond "thy" ×5) | **follows the c11 policy**: "thou / thy" in verbs of second-person address (Scripture and Fathers addressing *tu*), none in narrative; the **petitions** (Prologus, the Virgin, c11 ¶ 17; the closing Psalm c12-b ¶ 41) use it (item 374) |

**The *dominium* census, re-derived by grep (Latin → English), by chunk and sense.** Total **48** Latin sites (the carried file counts 47; it omits c4 ¶ 10).

| chunk | sites | "ownership" | "dominion" | the "dominion" sites |
|---|---|---|---|---|
| c4 | 1 | 0 | **1** | **¶ 10 *illius timoris dominium* "the dominion of that fear"** (sway, not property: no one's borderline; **missing from the carried tally**) |
| c7-a | 6 | 6 | 0 | ¶ 3 ×2 (*dominium et usum*; *dominium et proprietatem* → "ownership and property"), ¶ 4 ×4 |
| c8 | 1 | 0 | **1** | ¶ 8 *eius dominio subiacent* "lie subject to his dominion" (Christ's lordship) |
| c9 | 0 | — | — | the chapter turns on *proprietas* "ownership" (¶¶ 2–3) |
| c10 | 13 | 13 | 0 | ¶ 11 *ubi vera servitus, ibi verum dominium* concluded as property (borderline lordship) |
| c11 | 22 | 17 | **5** | ¶ 4 ×3 *aeternum habent dominium*, *sempiterni dominii*, *a dominio rerum* (Christ) "dominion"; **¶ 8 *ius, dominium et proprietatem* "right, dominion and ownership"; ¶ 9 *proprietatem sive dominium* "ownership or dominion"** |
| c12-a | 4 | 3 | **1** | **¶ 20 *non quantum ad proprietatem dominii* "the ownership of dominion"** |
| c12-b | 1 | 1 | 0 | ¶ 22 *possessionis dominium* |
| **total** | **48** | **40** | **8** | lordship / sway ×5 (c4 ¶ 10, c8 ¶ 8, c11 ¶ 4 ×3); beside *proprietas* ×3 (c11 ¶ 8, ¶ 9, c12-a ¶ 20) |

**`tr-` notes: none exist in the work** (zero `[^tr-` markers in 15 chunks), so there is no ratified list to carry. None was owed: the English nowhere uses "lumen" (*lumen* is "light", c6 ¶ 20, c12-b ¶ 33) or "suave" / "suavity", and *vacare / vacatio* is "have leisure / leisure" (prol, c3, c4, c6, c7-a, c12-a, c12-b), never "rest" against *quies*, with its three Latin sites in c12-b ¶¶ 26–27 carrying the pair held (an open Vol V question, item 374 (viii)).

**Bare `Num.` notes (mechanical grep of the La halves; the J-40 / J-41 test set).** Entries that begin with or contain `Num. N` where N is not a chapter-verse pair: c1 1 (p. 238 n. 11) · c2 3 (p. 240 n. 13, p. 241 n. 7, p. 243 n. 9) · c3 6 (pp. 245 n. 8, 246 n. 6, 247 n. 5, 249 nn. 4, 5, 8; plus 248 n. 2 `Num. 6, 2.` real) · c4 3 (p. 253 n. 5, p. 256 n. 1, p. 257 n. 6) · c5 6 (p. 258 n. 13, p. 262 nn. 1, 2, 6, 7, p. 264 n. 11, p. 266 n. 3; p. 263 nn. 3, 8 real) · c6 3 (p. 268 n. 1, p. 269 n. 3, p. 270 n. 2) · c7-a 4 (p. 274 n. 7, p. 275 n. 4, p. 276 n. 12, p. 277 n. 11) · c7-b 3 (p. 280 n. 9, p. 281 n. 4, p. 283 n. 10, p. 284 n. 4; real p. 281 n. 11) · **c8 0** · c9 7 (p. 298 n. 11, p. 299 nn. 2, 4, p. 300 n. 1, p. 301 nn. 1, 3, p. 302 n. 1) · c10 2 (p. 307 n. 11, p. 308 n. 2) · c11 0 · c12-a 1 (p. 320 n. 7; p. 320 n. 1 `Num. 11, 29` real) · c12-b 4 (p. 323 n. 8, p. 325 n. 3 `Num. 176`, p. 327 n. 9, p. 329 n. 1; p. 330 n. 3 `Num. 23, 8` real). About **45 bare, 9 real**. **The carried file's per-chunk counts (c8 "seven", c7-a "five", c6 "four", c5 "three") do not match this**; c8 has none (its only `Num.` is p. 286 n. 8 `Num. 35, 2. seqq.`, real). The kinds: a ¶ of the same chapter (*Num. 18.*), the number within a Father's work just named (*Num. 5.* in Chrysostom), a numbering inside a quoted text (*Num. 176*, Isidore).

**The "(so printed)" and slips lists** (printed slips kept as printed; Quaracchi back-reference mismatches; bare `Num.`): as `apologia-pauperum-gate-items.md` § B, nothing added by this gate; the new reading by this gate is that every item there stands in its chunk's Notes. The set is item 375.

**Douay departures as a class.** Every chunk's Notes discloses its Scripture departures from the Douay base where Quaracchi's Latin differs (81 mentions of "Douay" across 15 Notes: prol 10 · c1 6 · c2 4 · c3 6 · c4 4 · c5 7 · c6 5 · c7-a 6 · c7-b 13 · c8 6 · c9 4 · c10 3 · c11 1 · c12-a 2 · c12-b 4). Item 378 ratifies the class.

## PASS 4 — ledger: the three-step ledger (ruling 282), **BYTE-IDENTICAL**

| | result |
|---|---|
| `build-citations.py` | **2,528 chunks, 53,560 records** (38,066 scripture, 14,292 crossref, 1,202 authority excluded); the Apologia's share **990 rows in `index/citations.tsv`**; QA flags **220**; coordinate *ibid.* 554 / honoured 440 / unresolvable 114; anaphora resolved 2,463 + 88 cross-chunk (unresolved 539); **printed slips 34 annotated, 0 stale** (28 at Gate B + **6 `CROSSREF_SLIPS` rows of this work**: five at `bon-apol-prol` p. 233 n. 1, one at `bon-apol-c1` p. 235 n. 8). Re-run: `md5 index/citations.tsv` **identical** (`09a1773f…`); `git status` clean |
| `build-authorities.py` | **2,528 chunks, 53,139 apparatus entries (20 editorial placeholders skipped), 21,323 authority records**; `index/authorities.tsv` md5 **identical** (`5a6cd8ef…`); authorities 89 authors / 445 works |
| `build-index-json.py` | goto 2,527 chunks / 5,963 printed pages; **crossref 2,001 chunks cited / 11,980 backlinks**; run twice, `git status` clean |
| `CROSSREF_SLIPS` rows of this work | **6**, all **wrong edges retired, not printed slips**: `bon-apol-prol` p. 233 n. 1 `pag. 149` (*V. tomo … pag. 149*, Vol V, not this volume's p. 149) · `pag. 495` · `ibid. pag. 497, nota 1` · `pag. 415, nota 2` · `ibid. pag. 415, nota 2` (Denifle's *Chartularium*, an outside work) · `bon-apol-c1` p. 235 n. 8 `tom. I. pag. 239` (the *Analecta Franciscana*). The QA report's "printed slip" heading and the slips count carry the mechanism's label, so **34 overstates real printed slips by 6** (the builder said so at `bon-apol-prol`; item 383) |
| left standing, honest | `bon-apol-prol` p. 234 n. 6 `tom. V. pag. 209, nota 1` (**dangling**: the Breviloquium table was never chunked); `infra pag. 235, nota 8` a true `forward` to `bon-apol-c1`; the **16 `ibid` / `loc. cit.` QA rows** of the Apologia (9 are the Latin *body's* ordinary adverb *ibidem* read as an anaphor: c4, c5, c6, c7-a, c7-b, c8, c9, c12-a, c12-b; 7 are apparatus: c5 p. 257 n. 8 `ibid. v. 25` (a locus of its own the ledger did not capture), p. 260 n. 3, c8 p. 286 n. 4, c10 p. 308 n. 5, c12-a p. 319 n. 7, c12-b p. 324 n. 7, p. 328 n. 2) |
| backlinks from outside the work | the Apologia is cited by later Vol VIII works only through the in-work `supra / infra pag. N, nota M` locators; the 16 intra-volume locators of c12-b were grep-checked by its builder (all hold); this gate's seam work found no break |

---

## MECHANICAL DEFECTS FOUND (listed; none fixed; the gate does not edit chunks)

1. **c3 ¶ 8** *in intellectu … in affectu* "in understanding … in affection" against c6 ¶ 20 / c7-b ¶ 28 "intellect" (item 372).
2. **c7-a ¶ 3** *dominium et proprietatem* → "ownership and property" against c11 ¶ 8 / ¶ 9 and c12-a ¶ 20 (item 366).
3. **c6 ¶ 20 + p. 271 n. 7** *abdicat* → "renounces" (item 373).
4. **c12-b ¶ 31** "On the Duties" against "On Duties" ×8 (item 369).
5. **c7-a ¶ 8, ¶ 12** *caligas* "shoes" against c10 ¶ 6's "boots" for the same two sentences (item 368).
6. **The two Matt. 10:9 quotations** (c7-a ¶ 5, c8 ¶ 19) *in zonis* "in your purses" against c10's "girdles" (item 367).
7. **`apologia-pauperum-gate-items.md` carries factual errors** (the file is a gate input, not a chunk; the gate record supersedes it): (a) "the seven in c8" bare `Num.` notes: **c8 has none**; the seven are **c9's** (p. 298 n. 11 … p. 302 n. 1); the c7-a / c6 / c5 counts differ from the grep (4 / 3 / 6 bare, see above); (b) the "`intellectus … affectus` c5 ¶ 20 / Cap. VI ¶ 20" is **c6 ¶ 20** (c5 has no ¶ 20 *intellectus*); (c) the *dominium* total omits **c4 ¶ 10** (48 sites, not 47; "dominion" 8, not 7); (d) item A.8's "2 Cor. 12:10 'infirm' in c4": **c4 has no 2 Cor. 12 site**; c5 ¶ 9 has 12:10 "infirm … powerful", c6 ¶ 7 has 12:9 "virtue"; (e) item A.4's "c7-a p. 276 n. 3 'no shoes on the feet'": the sentence is in **c7-a ¶ 12's body** (the anchor *Ageruchiam*[^p276-3] is the note), and c7-a ¶ 8 has a second "no shoes to take away".
8. **QA "printed slips: 34"** counts six wrong-edge retirements as slips (item 383).
9. **None in the build:** no new `[?]`, no style issue, no apparatus miscount, no `PENDING`, `tsc` and `npm run build` pass. **The previous builder's report that `tsc` and `npm run build` "did not run" is now closed: both ran at this gate and pass.**

---

## THE DOCKET: items 362–387 (each answerable in one word; ⭐ = recommendation)

### A. Title, structure, record (362–364)

**362. English work title.** "Apology for the Poor against the Calumniator" is the title proposed at `bon-apol-prol` ("not frozen by a ruling") and is **already live** in `build-content.mjs` (`WORKS`, `WORK_FACTS`) and in `/tome/8`; *apologia* "apology" in the older sense of a defence, *pauperes* "the poor", *calumniator* kept (the register's "calumniator / calumnious"; same word at Cap. I, Cap. V). *Options:* (a) **ratify as built**; (b) "Defence of the Poor against the Calumniator" (changes `WORKS`, `WORK_FACTS`, the export, one site build). ⭐ **(a).**

**363. The *Capitula* table inside `bon-apol-prol`.** The table of the twelve chapters (p. 234, full measure, under `CAPITULA HUIUS OPUSCULI.`, ending `EXPLICIUNT CAPITULA. INCIPIT TRACTATUS.`) is part of the Prologue chunk, not a chunk of its own (the Itinerarium test: p. 234 n. 6 anchors at *protegantur invicti* in Prologus ¶ 3 and says the editors put the table here from codd. D F). Its twelve entries are the chapter subtitles, and each chapter's own subtitle in c1–c12 was checked against it word for word by its builder. *Options:* (a) **ratify as built**; (b) split it into its own chunk (a re-chunk, a new division, one more build). ⭐ **(a).**

**364. Rulings 357–361 recorded as applied.** 357 chunking: **15 chunks**, as built (the Cap. VII cut at ¶ 20 | ¶ 21 mid-leaf-edge p. 279, the Cap. XII cut at ¶ 20 | ¶ 21 mid-leaf p. 323, 49.96 % of the chapter, both on a ¶ boundary; Pass 2). 358 the editors' scholion (p. 233 n. 1, ¶¶ 1–4, *non ante 1269*) translated in full. 359 the Vol V *Perfectione evangelica* rulings bind (*dominium* split by sense, *ius / lex* held; Pass 3). 360 the register *abdicatio / abrenuntiatio / renuntiatio* kept three words (Pass 3: holds, one drift, item 373) and *loculi* "purses" (collision, item 367). 361 Sonnet built all fifteen. *Options:* (a) **record as applied and checked, no edit**; (b) hold open. ⭐ **(a).**

### B. Register and translation (365–378)

**365. The *dominium* ownership / dominion split: one standing rule for the borderline sites.** 48 sites: **"ownership" 40** (c7-a 6, c10 13, c11 17, c12-a 3, c12-b 1: the legal sense *dominium rerum* = ownership of things, with *usus* "use" its counterpart) and **"dominion" 8** (table, Pass 3). The five "dominion" sites of the lordship / sway sense (c4 ¶ 10 the fear's dominion; c8 ¶ 8 Christ's; c11 ¶ 4 ×3, *aeternum habent dominium* etc.) are not borderline. The **borderline sites** are the three where *dominium* stands beside *proprietas* as a word of its own (c11 ¶ 8 "right, dominion and ownership"; c11 ¶ 9 "ownership or dominion"; c12-a ¶ 20 "the ownership of dominion"), and the property-sense sites kept as "ownership" next to lordship language (c10 ¶ 11 *ubi vera servitus, ibi verum dominium*; c11 ¶ 4's *usus … non dominium*). *Options:* (a) **the rule: "ownership" for *dominium* in the property sense (against *usus*); "dominion" for lordship / sway and where *dominium* stands beside *proprietas* (then *proprietas* is "ownership"); ratify the census as built (no edit), the three borderline sites stand;** (b) "ownership" at all 48 (the three paired sites become "right, ownership and property" / "ownership or property" / "the property of ownership": reads worse, 3 edits); (c) "dominion" at all 48 (reverses Vol V, ≈ 40 edits). ⭐ **(a).**

**366. The pair *dominium et proprietatem* and the 14 "property" sites of *proprietas*.** The same Latin pair reads **"ownership and property"** at c7-a ¶ 3 (*quantum ad dominium et proprietatem relinquere*) and **"dominion and ownership"** at c11 ¶ 8 and c12-a ¶ 20 (*dominii* with *proprietatem*): under rule 365 (a) the c7-a ¶ 3 phrase must read **"dominion and ownership"**. The other 13 "property" sites (c3 ¶ 23; c7-a ¶ 15, ¶ 16 ×2; c8 ¶ 2 ×2, ¶ 5, ¶ 18; c10 ¶ 11, ¶ 13, p. 309 n. 5; c11 p. 312 n. 5 ×2) render *proprietas* / *proprietates* as the thing or the stock owned ("what they have of their own property", "the properties of things having been abdicated"), and **"property" also stands for Latin *propria / bona* at c3 ¶ 10, c7-b ¶ 38, c9 ¶ 5 ×2, c10 ¶ 14 ×2, c12-b ¶ 26**, so it is not a collision with another row. *Options:* (a) **one English edit at c7-a ¶ 3 ("as to *ownership and property*" → "as to *dominion and ownership*", + the Notes row) and ratify the other 13 "property" sites as the by-sense reading, listed**; (b) conform all 14 to "ownership" (13 further edits, "the ownerships of things" awkward at c7-a ¶ 16); (c) ratify all 14 as built. ⭐ **(a).**

**367. The purse words: *loculi* "purses" vs *zona* vs *sacculus* (and *pera* "scrip").** Counts in Pass 3. *loculi* "purse" is uniform (64 sites, the work's word, ruling 360). The real collisions: **(i) *zona***: Matt. 10:9 *in zonis vestris* is "in your purses" (Douay) at c7-a ¶ 5 and c8 ¶ 19, but "brass in their girdles" at c10 ¶ 4–5 and "girdle" at c2 ¶ 6 / c7-a ¶ 12 / c10 ¶¶ 6, 8: the same verse two ways, and the "purse" reading makes *zona* indistinguishable from *loculi*; **(ii) *sacculus***: Luke 10:4 / 22:36 "purse" (Douay) and the Gloss, one "bag" in Du Cange's lexical gloss, against *loculi* "purse" in the same ¶ (c7-b ¶ 39, six sites). *Options:* (a) **conform *zona* to "girdle" everywhere: the two Matt. 10:9 quotations (c7-a ¶ 5, c8 ¶ 19) read "in your girdles" (a disclosed departure from Douay's "purses", Notes lines), *loculi* stays "purse", *sacculus* stays "purse" (Luke Douay; the c7-b ¶ 39 collision recorded, not edited: the Latin gives both words and the English "purse" is Douay's)**; (b) ratify as built (the verse on Douay, the rest girdle; the split recorded); (c) *loculi* → "money-bags" (64 edits). ⭐ **(a).**

**368. *caligae*: "boots" (c10) vs "shoes" (c7-a).** The same two Jerome sentences read "had no shoes to take away" / "no shoes on the feet" in c7-a ¶ 8, ¶ 12 and "no boots to take away" / "no boots on their feet" in c10 ¶ 6; c10 ¶ 7 has "Put on thy boots" and Bede's *caligae* "[boots]" against *sandalia* "[sandals]", the point of the passage being that *caliga* is the soldier's boot. *Options:* (a) **"boots" for *caliga* at the two c7-a sites (c7-a ¶ 8 "no boots to take away", ¶ 12 "no boots on the feet", + the Notes row); *calceamentum* stays "shoe"**; (b) "shoes" at c10 ¶ 6–7 (loses Bede's *caligae* / *sandalia* distinction). ⭐ **(a).**

**369. *officium* and *De Officiis* "On Duties".** *officium* "office" for the ecclesiastical and pastoral sense (31 sites) and "duty" in Ambrose's technical chain *medium / perfectum officium* (c2 ¶ 15) and in the *De Officiis* title (8 sites) holds by sense; one title drifts: **c12-b ¶ 31 "On the Duties"**. The full title *De Officiis ministrorum* stands as "On the Duties of Ministers" in the c12-a p. 322 n. 4 / c12-b p. 323 n. 9 Notes (the Latin note is Quaracchi's own long title). *Options:* (a) **ratify the sense split; one English edit, c12-b ¶ 31 "*On the Duties*" → "*On Duties*"**; (b) ratify as built. ⭐ **(a).**

**370. *notificatio* "the making known".** Five sites (prol ¶ 3 the Cap. II subtitle; c2 ¶ 3 ×2; c3 ¶¶ 1, 4); "the making known" holds, clumsy in c2 ¶ 3's plural "makings known" (*secundum notificationes imperfectionis … praehabitas*). *Options:* (a) **ratify "the making known" as the row, the plural stays, "notification" recorded as the alternative**; (b) "notification" at all five. ⭐ **(a).**

**371. *cumulus* "full measure" vs "heap(ing)", and *culmen* "summit".** *perfectionis cumulus* → "the full measure of perfection" (8 sites, c8 ¶¶ 7, 9–11, c10 ¶ 16; the first and last carry "(*cumulus*)"), *cumulatio / cumulari / cumuli* → "heaping up / heaped / heaps" (c2 ¶ 7; c8 ¶ 10, ¶ 17), *culmen* → "summit" (17). c8 p. 288 n. 10 records that the editions read *culmen* where codd. A B read *cumulum*. *Options:* (a) **ratify by sense (full measure for *cumulus perfectionis*; heaping for the physical sense; summit for *culmen*)**; (b) "heap of perfection" (fits the adversary's sneer, loses the 'full measure'). ⭐ **(a).**

**372. *intellectus / affectus*: c3 ¶ 8 vs c6 ¶ 20.** c3 ¶ 8 *limpidam in intellectu et tranquillam in affectu* reads "limpid in understanding and tranquil in affection", c6 ¶ 20 *intellectus … affectus* "the intellect … his affection", c7-b ¶ 28 "intellect … appetite": one pair, two English words. The other seven *intellectus* sites (prol ¶ 1, c2 ¶ 1, c5 ¶¶ 13, 26, c6 ¶ 6, c9 ¶ 1, c10 ¶ 5; the *perversitas intellectus*, *falsus intellectus*, *pravus intellectus* family) are "understanding". *Options:* (a) **sense rule: "intellect" when set against *affectus / appetitus* (the faculty), "understanding" otherwise; one English edit, c3 ¶ 8 "in understanding" → "in the intellect" (+ Notes)**; (b) "understanding" at c6 ¶ 20 and c7-b ¶ 28 (2 edits); (c) ratify as built. ⭐ **(a).**

**373. *abdicat* "renounces" at c6 ¶ 20.** The verb *abdicare* stands once in the work's body (c6 ¶ 20, Ambrose on the fast: *divitiarum superfluitates abdicat* "renounces the superfluities of riches"; also the p. 271 n. 7 variant gloss), where the row is "abdicate / abdication" (35 sites) and "renounce" is *renuntiare* (19). *Options:* (a) **"abdicates the superfluities of riches" at c6 ¶ 20 and p. 271 n. 7 (2 edits; the abdication / abrenunciation / renunciation row otherwise verified at every site)**; (b) ratify as built. ⭐ **(a).**

**374. The provisional registers as one ratify-all, with the verified exceptions broken out above (365–373).** Ratify as the Opusc. XI rows, binding the later Vol VIII works (Opusc. XII–XV): (i) *perfectio / imperfectio* one-to-one with the Cap. II ¶ 2 definition (Pass 3: 419 / 420, every later use holds); (ii) *abdicatio / abrenuntiatio / renuntiatio* "abdication / abrenunciation / renunciation" (the noun "renunciation" does not occur; verbs "abdicate / abrenounce / renounce"); (iii) *proprietas* "ownership", *ius* "right", *lex* "law", *iura positiva* "positive rights" (strained), *census* "wealth", *status* "state", *gradus* "degree", *praelatio* "prelacy", *praelatus* "prelate", *penuria / penuriosus* "penury / penurious" (c5 ¶ 6 and the Douay verses "want"); (iv) *religio* by sense ("the religious life" / "religion" the faith / "religious order"); (v) *passio* "passion", **"suffering" in c4's martyrs' passages (¶¶ 1–3, 13, 20, p. 255 n. 4)**; *appetitus* "desire" at prol ¶ 3 and c5 ¶¶ 3, 7, 16 / "appetite" at c7-b ¶ 28, c8 ¶ 17, c9 ¶ 29 (the two words are kept apart wherever *appetitus* meets *desiderium* "desire": c3 ¶ 13, c8 ¶ 17, c9 ¶ 29); (vi) *intelligentia / intelligere*: Ps. 40:2 *intelligit* "understandeth" (Douay) beside "intelligence" (c12-b ¶ 38, p. 329 n. 3); (vii) *calumniator / calumniosus*, *responsio / particula / capitulum*, *exemplaritas*, *condescensio*, *notificatio*, *cumulus*, *officium*, *De Officiis* as above; (viii) *vacare / vacatio* "have leisure / leisure", never "rest" (the open Vol V question, now with its full exercise at c12-b ¶¶ 26–27); (ix) the "thou / thy" apostrophe policy of c11: second-person address in quotations (Scripture, Fathers, the Virgin, the closing Psalm), none in narrative; (x) the work's remaining builder rows (each chunk's `## Notes` § Register; the "Other single-word renderings" of the carried file § A.8). *Options:* (a) **ratify all (i)–(x) with 365–373 as ruled**; (b) ratify with named exceptions. ⭐ **(a).**

**375. Printed slips and oddities, kept as printed.** Ratify the list of `apologia-pauperum-gate-items.md` § B as built (each transcribed as printed, each in its chunk's Notes): the Quaracchi back-references that do not match their target notes (**c12-a p. 323 n. 5 `pag. 274, nota 2`** = c7-a p. 274 n. 2 is John 1:16; **p. 323 n. 6 `pag. 283, nota 14`** = c7-b p. 283 n. 14 is Vers. 14 / John 15:15; **p. 322 n. 1 `pag. 278, nota 2`** = c7-a is Origen on Genesis); c8 p. 296 n. 4 `Cap. 5. n. 7`, p. 298 n. 5 `tr. 58`, p. 302 n. 1 `Apoc. 21, 3. 21. 14.`, p. 301 n. 4 *Deum entem*, p. 302 n. 8 *corrrumpit*; c9 p. 306 n. 5 `homilia 52` vs the body's *trigesima secunda*; Roman-law rule numbers (*regula 196, 70, 94*); c7's *interlinearis*, *necessitatum*, *retiquimus*, the doubled guillemet p. 276 ¶ 14; c4 *umne, tentione, occidendentalia*; c1 p. 235 n. 8's names, *Censura ti-toli*; c2–c3 `Confirmator.`, `Cap. 11. n. 36`; c12-a p. 321 n. 7 `Act. … 20, 31`, *Sabaraitae*, Greek μόνος / ἄχος; c12-b p. 328 ¶ 36 `Panis egentium vita. pauperis est`; the copied Greek forms. *Options:* (a) **ratify as built, no annotation added; the mismatched back-references stay as printed (their Notes say what they hit)**; (b) add a `PRINTED_SLIPS` annotation row for each Scripture-slip site (those that make a record, e.g. p. 321 n. 7 `Act. … 20, 31`, p. 302 n. 1 `Apoc. 21`). ⭐ **(a).**

**376. The tool queue: J-40, J-41, J-42 (queued, nothing built; each with test cases).**
- **J-40 (outside-work / other-tome page barrier).** A `pag. N` that follows *Chartular.*, *V. tomo …*, *tom. I. …* or *Analecta Franciscana, tom. N* names an outside work or another tome, never this volume's page. Test cases: `bon-apol-prol` p. 233 n. 1 `pag. 149` (was `bon-alis-c7`), `pag. 495`, `ibid. pag. 497, nota 1`, `pag. 415, nota 2`, `ibid. pag. 415, nota 2` (were `forward`); `bon-apol-c1` p. 235 n. 8 `tom. I. pag. 239` (was `bon-sent-I-d13-dubia`); with the `tom. V. pag. 209, nota 1` `dangling` kept as the honest case. Retires the six `CROSSREF_SLIPS` rows by tool (the QA "slips" heading then stops overstating). Measure first (the class corpus-wide).
- **J-41 (bare `Num.`).** `Num. N` with no chapter-verse comma is the *numerus* of the same chapter, or of a Father's work just named, never the book of Numbers: the 45 bare sites listed in Pass 3 (c1 p. 238 n. 11 … c12-b p. 329 n. 1), with the nine real controls (`Num. 6, 2`, `Num. 6, 3`, `Num. 16, 43`, `Num. 6, 18`, `Num. 11, 29`, `Num. 23, 8`, c8 p. 286 n. 8 `Num. 35, 2. seqq.`, c5 p. 263 n. 3). Subcases: the in-chapter ¶ reference (c2 p. 241 n. 7 `Num. 6.` → ¶ 6; c10 p. 307 n. 11 `Num. 4.` → ¶ 4; c12-b p. 323 n. 8 `Num. 18.`) is a J-33-type `n. M` by ¶ range; the number inside a Father's work needs the J-37 work-word step; `Num. 176` (c12-b p. 325 n. 3, Isidore *Etym.* X) binds nothing.
- **J-42 (the Latin body's *ibidem*).** The ordinary Latin adverb *ibidem* ("in the same place", running prose, never a citation) read as an anaphor: the nine `latin_body | ibid` QA rows (c4, c5, c6, c7-a, c7-b, c8, c9, c12-a, c12-b); test case c8 p. 286 n. 4 `loc. cit.` and c5 p. 257 n. 8 `ibid. v. 25` (a locus of its own the ledger did not capture) go to J-37's bare-continuation list. Nothing in the three barriers changes this gate's ledger.
- **J-43 (queued 2026-12-05, Opusc. XII gate item 407; resolver; nothing built).** Test cases: (1) an `ibid.` / `ibid. c. N` after a locus *Libr. N. c. M.* in the same note, where the body names the work (p. 335 n. 12), binds to the same work and book, with the *De doctrina christiana* row for the second locus (II. 40. 60); controls: the three `ibid.` rows that must stay unresolved. (2) Unrecorded loci: p. 335 n. 7 `Ibid. 12, 3` (Rom. 12:3); p. 335 n. 12 `[cfr. Exod. … et 12, 35.]`; p. 333 nn. 3 / 4 *Apologia pauperum c. 7 seqq. / c. 11. n. 6*; p. 335 n. 8 *Opusc. V. … c. 1. n. 8* (J-18's inbound case). (3) The J-17 class: p. 336 n. 6 *notam 1* → `bon-trib` with no `#fn-p331-1`. Before / after byte comparison. Full text: `manual-review/vol8-tribus-quaestionibus-workclose-gate.md` item 407.
- **J-42 / J-17 additions (2026-12-06, Opusc. XIII gate item 434; nothing built, no new resolver case).** J-42 gains `bon-det-p2-q10-16` (the `latin_body | ibid` row is the adverb *ibidem* in running prose). J-17 (self-references) gains two printed-slip test cases: p. 374 n. 1 `supra pag. 356, nota 1` and p. 374 n. 2 `notam 1` (second `pag. 356`), both meaning p. 356 n. 6 (ruling 420), → `bon-det-p2-q1-3` `#fn-p356-6`; the resolver must not bind them to p. 356 n. 1 (Pars I, `bon-det-p1-q20-27`).
- **J-44 (queued 2026-12-06, Opusc. XIV gate item 462; resolver; nothing built).** Outside-work page cites: Sbaralea's *Bullarium Franciscanum* `tom. N. n. N. pag. N` (with J-40's Chartularium and the Analecta cases) is read as a page of this edition. Test cases, all `bon-quare`: p. 377 n. 7 `pag. 58`; p. 380 n. 1 `pag. 2`, `pag. 214`, `pag. 29` (retired meanwhile by four `CROSSREF_SLIPS` entries, item 453). J-27's inbound list also gains p. 376 n. 3 (`supra Opusc. XI. Apologia pauperum, c. 12. n. 3`) beside p. 375 n. 7.
*Options:* (a) **queue J-40, J-41, J-42 as written, with the test cases (no code at this close)**; (b) build J-40 now (a tool commit + the three-step ledger re-run, before / after in the commit). ⭐ **(a).**

**377. The carried-items file is superseded.** `manual-review/apologia-pauperum-gate-items.md` carries five factual errors (§ MECHANICAL DEFECTS 7); this record replaces it. *Options:* (a) **leave the file as written, marked "superseded by `vol8-apologia-pauperum-gate.md`" in its first line (a gate-doc edit, no chunk touched)**; (b) correct it in place. ⭐ **(a).**

**378. Every Douay adjustment ratified as a class** (the Gate B item 340 form): the body keeps the Douay where Quaracchi's Latin agrees and leans to the Latin's word where it differs, each departure disclosed in its chunk's Notes (81 mentions): including **2 Cor. 12:9 "virtue is made perfect in infirmity"** (c6 ¶ 7, Douay "power") and **12:10 "When I am infirm, then am I powerful"** (c5 ¶ 9, Douay "weak"), the one-word rows *virtus* "virtue" and *infirmus* "infirm"; Phil. 4:12 "suffer want"; Matt. 10:9 per item 367. *Options:* (a) **ratify the class, no exception beyond 367**; (b) list each for a separate ruling. ⭐ **(a).**

### C. Registry, plates, close (379–387)

**379. The `tr-` notes.** None exist and none is owed (Pass 3). *Options:* (a) **record: no `tr-` note in Opusc. XI**; (b) add one `tr-vacare` for c12-b ¶¶ 26–27 ("have leisure", the open Vol V question). ⭐ **(a).**

**380. The Classis II heading, ratified.** `CLASSIS_II = "Classis II. Opuscula ad Ordinem spectantia"` (`site/scripts/build-progress.mjs`) and `VOL8_CLASSIS_II` (`build-content.mjs`), derived exactly as Classis I's from the volume's contents list (raw L138 `CLASSIS II. OPUSCULA AD ORDINEM SPECTANTIA.` set in the same case; the half-title leaf p. 231 `OPUSCULA AD ORDINEM SPECTANTIA` read on the plate); it renders on `/tome/8` and `/progress` today. *Options:* (a) **ratify**; (b) the contents list's capitals or another form. ⭐ **(a).**

**381. `VOL8_WORKS`: `apologia-pauperum` `complete: true`; Classis II stays incomplete.** In `site/scripts/build-progress.mjs` the row `{ slug: "apologia-pauperum", title: "Apologia pauperum contra calumniatorem", first: 233, last: 330, complete: false, classis: CLASSIS_II }` flips to `complete: true` (the Vitis item 352 form), then a full site build verified in `site/out/` (`/tome/8` card "Quaracchi pp. 233–330", `/progress`). **How the code treats a Classis:** `classis` is only a heading string carried by each work row (`CLASSIS_II`, with the matching string in `build-content.mjs`); there is **no per-Classis complete flag**. The volume's state turns `complete` only when every row in `VOL8_WORKS` is `complete` **and** the rows reach the volume's last page (p. 678), so Classis II (Opusc. XI built; **Opusc. XII–XV follow**, to p. 3xx; then the Appendix) cannot read as complete, and no code change is needed to keep it incomplete. All 98 leaves of the work carry a translated page (98 / 98 on `/progress`), so the guard "declared complete but N leaves carry no translated page" passes. *Options:* (a) **flip `complete: true` for the one row (one code commit + site build); do not mark Classis II complete (there is no such flag)**; (b) leave `complete: false` until Opusc. XII is begun. ⭐ **(a).**

**382. Plates: the deletion proposal for `raw/vision/vol8/p-234.png` … `p-329.png`.** `raw/vision/vol8/` holds **122 files, 238 MB**; pp. **234–329 = 96 files, 220.1 MB** are the Apologia's build plates (gitignored, regenerable: `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). **Keep (the ruling 353 pattern: the work's first and last leaf, Classis II's half-title run):** **p. 233** (the work's first leaf) and **p. 330** (its last: the *Explicit*), plus everything the earlier gates kept: pp. 1, 2, 28, 68, 88, 99, 107, 128, 131, 152, 159, 229, 230, 231, 232, 579–583, 678, 679, 758, `plate-lignum-vitae.png`. p. 331 (Opusc. XII's head) was never extracted. The exact commands:
```
ls raw/vision/vol8/p-23[4-9].png raw/vision/vol8/p-2[4-9][0-9].png raw/vision/vol8/p-30[0-9].png raw/vision/vol8/p-31[0-9].png raw/vision/vol8/p-32[0-9].png | wc -l   # expect 96
for n in {234..329}; do rm raw/vision/vol8/p-$n.png; done
```
Directory 122 → 26 files. The seam-leaf plates read at this gate (239, 244, 257, 266, 279, 286, 294, 304, 310, 316, 323) go with the rest; a later question about any of them is a re-extract. *Options:* (a) **delete the 96 files as listed**; (b) also keep the ten seam leaves (a further 22 MB). ⭐ **(a).**

**383. Derived data at the close.** The three-step ledger is byte-identical today (Pass 4). The one thing it carries that overstates: the QA report's "printed slips" count (34) includes six wrong-edge `CROSSREF_SLIPS` retirements of this work. *Options:* (a) **record; the six rows go when J-40 lands (no tool change now)**; (b) one tool commit relabelling the QA heading ("printed slip" vs "wrong edge retired") with the three-step re-run. ⭐ **(a).**

**384. Opusc. XI's close.** ⭐ **Close Opusc. XI on the record once the text, code and plate items are ruled and applied.** The apply is small: **English edits** items 366 (c7-a ¶ 3), 367 (c7-a ¶ 5, c8 ¶ 19), 368 (c7-a ¶ 8, ¶ 12), 369 (c12-b ¶ 31), 372 (c3 ¶ 8), 373 (c6 ¶ 20 + p. 271 n. 7): **eight sites, English and Notes only, no Latin touched**; **code** item 381 (one row + site build); **plates** item 382; **gate docs** item 377. Everything else records or ratifies as built. *Options:* (a) **close once applied**; (b) hold. The next work is **Opusc. XII** (Classis II; its own mini-pilot and its own "which model, and go?" before anything is built: the Hard-stop-6 ask).

**385. Burn tally for the Apologia.** **Not measured per chunk** (the chunk commits carry no token counts, and no `subagent_tokens` were recorded). From the record: scouting `91b6a9d` 10:49 → last chunk `78540cf` 15:34 on 2026-12-03 = **4 h 45 min wall clock for 15 chunks** (one subagent per chunk, sequential, ≈ 16–20 min each), 256K words in the fifteen chunk files (Latin + English + apparatus + Notes), 1,036 apparatus entries, 98 leaves. Ruling 361's budget was **≈ 8–12M tokens all-in** and the Vol VIII measured rate (105–130 tok / word over the work's ≈ 92K Latin words) gives **≈ 9.7–12M**: inside the budget on that estimate; the scouting itself ≈ 0.25M. This gate (read-only, Sonnet) ≈ 0.4–0.6M is not in either figure. ⭐ **Record as estimated, not measured.**

**386. ⛔ READY TO PUSH — Wilson's own OK, no ⭐; the push and the production deploy are SEPARATE hard stops (one deploy per OK).** **What the push would ship:** branch `master`; `origin/master` is `137d642` (the Opusc. X close, 2026-12-01); **32 unpushed commits** (the scouting, the 15 chunks, their resume commits, this gate's commit once made). Merging is not deploying. `git push origin master` is a **protected action**: surface of the exact command, and nothing happens on "no". *Options:* **push / not yet.** No ⭐.

**387. ⛔ READY TO DEPLOY — Wilson's own OK, no ⭐; separate from 386; one deploy per OK; this site is NOT git-connected (push ≠ deploy).** The sequence (the Gate B item 355 form):
```
python3.11 tools/build-citations.py
python3 tools/build-authorities.py
python3.11 tools/build-index-json.py
cd site
node scripts/build-content.mjs
npx vercel build --prod
npx vercel deploy --prod --prebuilt --archive=tgz      # add --scope wilson-pruitts-projects on "Not authorized" (CLAUDE.md)
```
**What would ship:** the whole of Vol VIII pp. 233–330 (Apologia, 15 chunk pages, `/tome/8`, `/progress`, the export) on top of whatever the last production deploy carried (Gate B's, if it was deployed: not verified here; check `npx vercel ls` before, never re-run to "see if it worked"). **If item 381 is applied first, the build carries the `complete: true` row.** Verify by served content (`/apologia-pauperum/c12-b`, `/tome/8`, `/progress`, `/apologia-pauperum/c7-b` title `Cap. 7 (¶¶ 21–40)`), not by re-running the deploy. *Options:* **deploy / not yet.** No ⭐.

---

## SUITE AT THE GATE (2026-12-03)

| check | result |
|---|---|
| apparatus `--volume vol8` | 67 chunks, 3,431 entries, all pass; Apologia 1,036 = known totals pp. 233–330 |
| census vol8 | 67 / 67, 207 runovers (181 gutter / 26 page), rosters agree, no PENDING |
| `validate-chunk` | 15 / 15 OK |
| `check-live-flags` | none (67 chunks) |
| `polish-style-scan` | vol8 CLEAN (67); corpus 11 issues / 6 chunks / 2,528, zero ours |
| `build-content.mjs` | 2,527 / 2,527 |
| `tsc --noEmit` | clean |
| `npm run build` | exit 0 (inside the sandbox) |
| seams | 15 boundaries; 10 split leaves exact; 13 plates read, all agree |
| three-step ledger | byte-identical (53,560 records, QA 220, slips 34 incl. 6 wrong-edge rows, authorities 21,323, crossref 2,001 / 11,980) |
| paragraphs / titles | 15 / 15 `paragraphs:` = printed ¶ runs; the four c7 / c12 pair titles render |

Nothing pushed; nothing deployed; no plate deleted; no chunk edited; no `git stash`. Unpushed: 32 commits before this record.

---

## APPLIED STATUS (2026-12-03, after Wilson's "Approve all" = items 362-385 exactly as their star recommendations)

| item | status |
|---|---|
| 362 title (a) ratify as built | APPLIED (record only; ALREADY SO in code) |
| 363 Capitula table stays in `bon-apol-prol` | APPLIED (record only) |
| 364 rulings 357-361 recorded as applied | APPLIED (record) |
| 365 *dominium* rule (a) | APPLIED (rule recorded; census stands, no edit) |
| 366 c7-a ¶ 3 pair | APPLIED: "dominion and ownership" (+ Notes row); 13 other "property" sites ratified as listed |
| 367 *zona* "girdle" | APPLIED: c7-a ¶ 5 and c8 ¶ 19 "in your girdles" (+ Notes, c8 Notes row rewritten); *loculi* / *sacculus* stay "purse" |
| 368 *caliga* "boots" | APPLIED: c7-a ¶ 8 "no boots to take away", ¶ 12 "no boots on the feet" (+ Notes); *calceamentum* stays "shoe" |
| 369 "On the Duties" | APPLIED: c12-b ¶ 31 "On Duties" (+ Notes row) |
| 370 *notificatio* | APPLIED (ratified, no edit) |
| 371 *cumulus* / *culmen* | APPLIED (ratified, no edit) |
| 372 *intellectus / affectus* | APPLIED: c3 ¶ 8 "limpid in the intellect" (+ Notes row) |
| 373 *abdicat* | APPLIED: c6 ¶ 20 and p. 271 n. 7 "abdicates" (+ Notes row) |
| 374 registers (i)-(x) ratify-all | APPLIED (ratified) |
| 375 printed slips as built | APPLIED (no annotation added) |
| 376 J-40 / J-41 / J-42 | APPLIED as QUEUED tool jobs, with the test cases above; nothing built |
| 377 carried-items file | APPLIED, but see note: the docket recommendation (a) was "superseded" header only; the five errors were ALSO corrected in place per Wilson's task brief |
| 378 Douay adjustments ratified as a class | APPLIED (ratified) |
| 379 no `tr-` notes | APPLIED (record) |
| 380 Classis II heading | APPLIED (ratified, already live) |
| 381 `VOL8_WORKS` apologia-pauperum | APPLIED: `complete: true`; Classis II stays incomplete (no per-Classis flag; Opusc. XII-XV unbuilt); full site build passes |
| 382 plates | APPLIED: 96 files p-234..p-329 deleted, ~210 MiB freed (docket said 220.1 MB); `raw/vision/vol8/` 122 -> 26 files (28 MiB); keep files verified present (p-233, p-330, 231, plate-lignum-vitae, etc.) |
| 383 derived data / QA slips label | APPLIED (record; the six rows go when J-40 lands) |
| 384 close Opusc. XI | APPLIED: closed |
| 385 burn tally | APPLIED: recorded as ESTIMATED, NOT MEASURED |
| **386 push** | **NOT APPROVED, awaiting Wilson's own OK; not pushed** |
| **387 deploy** | **NOT APPROVED, awaiting Wilson's own OK; not deployed, vercel not run** |

**Suite after the apply:** apparatus vol8 67 chunks / 3,431 entries, all pass; census vol8 67/67, 207 runovers, rosters agree; validate-chunk 15/15; live flags none; polish-style-scan corpus 11 issues / 6 chunks (unchanged, zero ours); build-content 2,527/2,527; tsc clean; npm run build exit 0; three-step ledger re-run, crossref 2,001 / 11,980, authorities 21,323 (unchanged).
