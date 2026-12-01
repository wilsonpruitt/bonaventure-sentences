# Vol VIII — Opusc. IX *Officium de passione Domini* WORK-CLOSE GATE (ruling 256) — CLOSED (ruling 286)

**STATUS: CLOSED 2026-11-30 under ruling 286 — Wilson "Approve all"; rulings 270–286 applied (§ RULINGS APPLIED at the end).** Gate record: the gate changed nothing: no chunk text, no Notes, no tool, no site file, no scouting sheet, no derived ledger. It re-ran the mandatory ledger pair, and the output is byte-identical. It found **two mechanical defects**, which are listed and not fixed: the office has **seven** *Capitula* and **seven** *Orationes*, not eight, and the rendered `tr-capitulum` says "eight times" (item 275); and the **English body carries no page comments** (0 against the Latin's 7; item 276). It confirmed the three builder-carried printed sites on the plate, traced the `index/authorities.tsv` staleness to its cause, and proved the `\*` renderer change corpus-neutral outside this chunk. Nothing pushed, nothing deployed, no plate deleted, no `git stash`.

**Scope: the one chunk of pp. 152–158.** `bon-offpass` (`ad19a8a`, resume `8afc8a7`): the `OPUSCULUM IX.` / `OFFICIUM DE PASSIONE DOMINI` display stack (anchor on the title line) and the eight hours, Prime included, to the Compline prayer and the ornamental tailpiece on p. 158. That is **49 numbered apparatus entries + 2 translator's notes** (`tr-capitulum`, `tr-lumen`), zero `[?]`. Also in scope: the registry wiring (`WORKS["officium-passione"]`, `WORK_FACTS`, `KNOWN_TOTALS_VOL8`) and the reader change in `site/src/components/text-reader.tsx` (`renderInline`, `\*` → `*`).

**How to answer.** "Approve all" takes every ⭐. Otherwise give the item number and the option. Vol VIII rulings run 1–269 (`vol8-pilot-setup.md`), so this docket is numbered **270–286**. The J-list runs to J-31, so a new resolver case is numbered **J-32**.

---

## PASS 1 — build and structure: **CLEAN except item 276**

| check | result |
|---|---|
| `check-vol5-apparatus.py --volume vol8` | **37 chunks, 1,458 entries, all checks passed**; `bon-offpass` **49**, La 49 = En 49; per page 10 · 8 · 8 · 8 · 7 · 7 · 1, matching `KNOWN_TOTALS_VOL8` 152–158 and the scouting's plate count |
| `check-vol5-census.py` | vol8 **37 / 37 in ledger; 104 runovers (90 gutter, 14 page); 34 positive / 3 negative; "Rosters agree"**. This work's share is **6 gutter + 2 page** (`p.152 n.7`, `p.152 n.10:page`, `p.153 n.3`, `p.153 n.8:page`, `p.154 n.6`, `p.156 n.5`, `p.157 n.4`, `p.158 n.1`) = the chunk's Notes |
| `validate-chunk.py vol8/bon-offpass.md` | **1 checked, 0 failed** |
| `check-live-flags.py vol8` | 37 chunks, **LIVE [?] FLAGS: none** |
| `polish-style-scan.py --volume 8` | **CLEAN** (37 files) |
| `cd site && npx tsc --noEmit` | **clean** (exit 0) |

### Gate script (markers, hours, verse, glyphs)

- **Markers: 49 Latin = 49 English = 49 defs, in the same order in all three.** No duplicate, orphan or undefined marker. The two `tr-` notes stand in the English only (`tr-capitulum` on the Lauds "Chapter.", `tr-lumen` in the Vespers hymn), one marker and one def each.
- **The eight hours in both languages:** `###` headings Latin = English **10 / 10** (the display stack ×2 + eight hours; anchors on `AD PRIMAM⁷` and `AD TERTIAM⁵` carried in both), `####` display lines **26 / 26** (8 *Hymnus* · 7 *Capitulum* · 7 *Oratio* · *Ad Nocturnum* · three *Lectio*).
- **Verse: 33 strophe blocks per language, 132 lines Latin = 132 English, every strophe the same length in both** (Matins 5 + dox. · Lauds 5 + dox. · Prime 2 + dox. · Terce 2 + dox. · Sext 2 + dox. · None 2 + dox. · Vespers 5 + dox. · Compline 2 + dox.). **The doxology *Laus, honor Christo vendito* stands at all eight sites, and "Praise, honour to Christ sold" at the same eight.**
- **℣ / ℟ / `\*` as printed:** body ℣ **13 / 13**, ℟ **25 / 25**, `\*` **4 / 4** (Latin / English); apparatus ℣ 59, ℟ 63, `\*` 20 in the defs (La + En, paired one for one; the 21st `\*` is in the apparatus header blockquote, not rendered).
- **⚠ Page comments: Latin 7 (152–158, at the places the Notes' page-break map gives), English 0.** Every other Vol VIII chunk carries them in both languages (`bon-regim` 3 / 3, `bon-alis-c7` 5 / 5, `bon-alis-add` 1 / 1, `bon-praep` 8 / 8). None of the validators checks the English half. **Item 276.**
- **⚠ Seven, not eight.** The office has a *Capitulum* and an *Oratio* at each hour from Lauds to Compline: **seven** each (Matins has its three lessons instead). The census above counts 7 / 7 in both languages. But the rendered `tr-capitulum` says "(eight times, one at each hour from Lauds to Compline)", the frontmatter `transcription_status` says "eight chapters", the Notes' Headings paragraph says *Capitulum* "Chapter." (8) and *Oratio* "Prayer." (8), and the scouting sheet's register row says *Capitulum* (liturgical, ×8). **Item 275.**

## PASS 2 — register census: **COUNTED, NOT SAMPLED** (items 270–274)

Method: every row below was counted over the Latin body against the English body, and over each apparatus entry's **La.** against its **En.**, and every count mismatch was read.

| row (ruling 268 unless noted) | Latin body / En body · app La / En | finding |
|---|---|---|
| *passio* → "passion" (lowercase; the title alone capital) | 13 / 12 + Heb. 2:9 "suffering" · 15 / 14 + 2 "sufferings" | conform. The one surplus English "passion" is p. 152 n. 10's gloss "(*passion*)" on *passionem*. I Pet. 4:13 *passionibus* "the sufferings of Christ" (Douay, ×2) |
| *plaga* "stripe" / *vulnus* "wound" | 1 / 1, 1 / 1 · 0, 4 / 4 | conform, kept apart |
| ***livor* "bruise(s)"** | 2 / 2 · 2 / 2 | conform at Isa. 53:5 (Douay's own "bruises"), the Sext chapter's I Pet. 2:24 and p. 154 n. 6 *livores*. **Item 272** |
| *opprobria / contumeliae / sputa / verbera / flagella / alapae / cicatrices* → reproaches / insults / spittings / blows / scourges / slaps / scars | 3/3 · 3/3 · 1/1 · 2/2 · 6/6 · 1/1 · 1/1 (body); app 5/5 · 1/1 · 1/1 · 1/1 · 2/2 · 0 · 0 | conform. "spit" 2 in the body = John 19:3's participle "spitting upon him" + "spittings" (*sputa*). **Item 271** |
| *vendito … prodito* "sold … betrayed" | 8 / 8 (doxology) | conform; app *proditore* "the traitor" kept off "betrayed" |
| *patibulum* "gibbet"; *colaphis caedi* "buffeted" | 10 / 10; 1 / 1 + app 1 / 1 | conform |
| hours, display lines, labels | 8 hours, 8 / 7 / 7 / 3 display lines, all paired | conform (ruling 260) |
| formulas (ruling 264) | *Gloria Patri* 2/2 + app 7/7 · *Pater noster* 2/2 + 3/3 · *Deo gratias* 7/7 · *Qui vivis* 7/7 + 3/3 · *Iube domne* 3/3 · *Tu autem* 3/3 · *Kyrie* 14/14 + 4/4 | conform |
| *versus / versiculus* by sense (ruling 267) | app 18 Latin sites → 7 "versicle" + 14 "verse(s)" (p. 157 n. 2 four hymn lines; p. 152 n. 7 two psalm verses; p. 156 nn. 1, 5 *versiculos* of a psalm "verses") | conform. The two *versiculos* sites are psalm verses, the scouting's third sense; **fold them into the ratified row** (item 270) |
| *lumen* (ruling 266) / *lux* | 1 / 1 (*luminis* "lumen") · *lucis* "light" 1 / 1 | conform; the second Latin *lu-* hit is *Luc.* |
| *pietas* (rulings 57, 200) | every *pi-* site "pious / piety / piously" | conform; the English surplus is "pierced" (*fossus*) |
| *dulc-* (ruling 34) / *suav-* | 1 / 1 + app 2 / 2 / **0** | conform; no pair, no `tr-suavitas` owed |
| *virtus* (ruling 39's scope) | 4 = virtue 2 + power 2 · app 2 = 1 + 1 | conform |
| *plangere / planctus / lamentari* | 6 / 6 · 1 / 2 | conform; the English surplus is p. 158 n. 1's "bewail" for *deflemus* |
| *quies / requies* "rest" (ruling 233) | 3 / 3 · 1 / 1 | conform |
| *refrigerium* "refreshment"; *pontifices* "the chief priests" (Douay, a verse quoted) | 1 / 1; 1 / 1 | conform |

**Builder-carried translation choices (items 271, 272).** John 19:3 *dabant ei alapas* → "they gave him slaps" (Douay "blows"): "blows" is *verbera*'s at the Lauds and Prime hymns and p. 155 n. 3, so the Douay's word would put two Latin words under one English one in a 7-page office whose litany of sufferings (*sputa, flagella, verbera*) is itself a register list. I Pet. 2:24 *cuius livore sanati sumus* → "by whose bruises we are healed" (Douay "stripes"): "stripe" is *plaga*'s, and the **Douay itself** renders the same Isaian clause (Isa. 53:5 *livore eius*) "by his bruises", which this office quotes twice; one English word for *livor* at all four sites follows the Douay's Isaiah against its Peter. Both are the *pietas* form (Douay adjusted where the Latin's distinction would be lost), and neither verse has body prose that leans on the Douay word.

**Rulings 257–267 as applied (item 273).** **257:** id `bon-offpass`, `type: opusculum`, `division: 1`, no `paragraphs:` ✓. **258:** `WORKS` book 30, `countLabel` "8 hours", `WORK_FACTS` genre "Liturgical office", unit hour ✓. **259:** no attribution label; the Notes line on the editors' choice among codices ✓. **260:** the eight hours `###`, Nocturn `####`, display lines `####`, run-in labels, *Antiph.* kept ✓. **261:** 33 strophe blocks, hard breaks, line-for-line, doxology ×8 ✓. **262:** ℣ U+2123 / ℟ U+211F, `\*` escaped ✓. **263:** psalm incipits Latin italic untranslated; antiphon cues and repetenda in English ✓. **264:** formulas as ruled, with the *Tu autem* Notes line ✓. **265 / 266:** see item 274. **267:** see the table ✓.

**The `tr-` notes (item 274).** `tr-lumen` states rulings 86 / 142 / 197 and 266's test (a hymn line of the office, not Scripture quoted) and says the office's one *lux* is the second blessing's *verae lucis*, which the count confirms ✓. `tr-capitulum` states ruling 265 correctly (the hour's short reading, not a division, not "Chapter N.") but miscounts the sites: item 275.

## PASS 3 — plate re-reads: **ALL THREE BUILDER-CARRIED SITES CONFIRMED**

Each was located through the PDF text layer's word boxes (`pdftotext -bbox`, PDF = printed + 132, scale 2130 / 511) and cropped from `raw/vision/vol8/p-15N.png` at 2–3× in the session scratchpad. No full leaf was sent.

| site | plate | chunk |
|---|---|---|
| p. 158 L, Compline | ***Canticum Simeonis,*** **Luc. 2. 29.** ✓: two clear periods, the roman label after the italic name, no comma anywhere in the reference | as printed; English "Luke 2:29"; the ledger binds `Luc 2:29` (A), correctly |
| p. 152 n. 8 | **⁸ In A est antiph.** ***Reliqui domum meam, divisi heredita-*** ✓: *divisi*, clear (the body's *dimisi* stands at p. 152 R, text layer and plate agree) | as printed, codex A's reported reading, "I have divided" |
| p. 155 n. 6 | ***… circumdederunt me et expugnaverunt me / gratis*** **(vide supra pag. 154. notam 1.)** ✓: **round** brackets (the work's other editorial pointers are square), and the *1* is the same flagged glyph as the *1* of *154* on the same line, so *notam 1* is certain | as printed, both languages |

**p. 155 n. 6 is a Quaracchi slip.** The pointer is attached to the antiphon *Locuti sunt adversum me lingua dolosa …*. p. 154 n. 1 reports codices B D G's Prime psalms (Ps. 58, 54, 116) and the antiphons *Quia ecce ceperunt animam meam* and *Attendite universi populi*: no *Locuti sunt* and no Ps. 108. The words stand in **p. 153 n. 8**, as codex F's *Versiculus*, on p. 153 itself, above the point where n. 8 runs over to p. 154 (its p. 154 tail begins *nocturno ex Maria Virgine*). The intended locus is p. 153 n. 8; the printed one is wrong in both page and note. **How it renders:** as plain text, no link. The ledger binds it chunk-level (`bon-offpass`, no `fn-` anchor, J-17's class), and the crossref index excludes self-references (`index-crossref.json` has no `bon-offpass` entry), so nothing on the site points a reader to p. 154 n. 1. The danger is future: when J-17 lands, it will bind *notam 1* to `#fn-p154-1` and the page will then link to the wrong note (item 279).

## PASS 4 — ledger: `build-citations.py` → `build-index-json.py` (the mandatory pair)

| | result |
|---|---|
| ledger | **51,595 records**, of which **67 are `bon-offpass`**. The re-run output is **byte-identical** to the committed `index/citations.tsv` (`git status` clean) |
| QA flags | **219**, of which **none is this work's** (`citation-qa-report.md` has no `bon-offpass` line) |
| printed slips (r. 57 C2) | 25 annotated, 0 stale · anaphora unresolved 486 |
| site data | crossref **1,969 chunks cited / 11,806 backlinks**; authorities 89 / 444 / **20,712**; goto 2,497 chunks |

**The 67 rows:** one body row (*Luc. 2. 29.* → `Luc 2:29`, A) and 66 apparatus rows. Every verse-level row checked against its note, including the four *ibid.* bindings: p. 155 n. 2 *[ibid. v. 4.]* → Heb. 12:4 ✓ (*Nondum enim usque ad sanguinem restitistis*), p. 156 n. 5 → Ps. 68:4 ✓ (*Laboravi clamans*), p. 156 n. 7 *[ibid. v. 4. 5.]* → Ps. 56:4 ✓ (first verse only, the corpus form), p. 157 n. 5 → Ps. 40:10 ✓ (*Etenim homo pacis*). Whole-psalm cues (*Ps. 40*, *Ps. 108* …) are C rows, the corpus form for a psalm named without a verse. Three self crossrefs (p. 155 nn. 1, 2, 6 → `bon-offpass`, no anchor): the J-17 cases of ruling 269. **The five Breviary / Missal pointers (J-14) make no record of any kind**, so *Respons. 2*, *Nocturn. 2*, *ad 3. Noct.* neither bind as Scripture nor feed an *ibid.* (measured).

**`index/authorities.tsv` is stale, and the cause is found (item 282).** `build-authorities.py --out <scratch>` gives **20,836** rows against the committed **20,712**; the sorted diff is **124 additions, 0 removals**: `bon-fest-c1` 17, `bon-fest-add1` 3, `bon-praep` 4, `bon-pvs-c1-2` 22, `bon-pvs-c3-4` 25, `bon-pvs-c5-6` 26, `bon-pvs-c7-8` 16, `bon-alis-c1-2` 3, `bon-alis-c3-4` 2, `bon-alis-c5-6` 6 (none `bon-offpass`'s; `bon-fest-add2`, `bon-regim`, `bon-alis-c7`, `bon-alis-add` yield none). **Why:** the file was last written at `3ffc024` (2026-11-28, "Authorities ledger regenerated at the Vol VIII deploy (+348 Vol VIII rows)"). Every Vol VIII chunk since, from `dedbf58` (`bon-fest-c1`) on, ran the per-chunk **pair** (`build-citations.py` → `build-index-json.py`), which does not include `build-authorities.py`; the repo `CLAUDE.md` § "Build and deploy" lists it as the second of the three deploy-time steps. So no chunk skipped a step it owed: **the regeneration is a deploy step, and nothing between deploys runs it.** `build-index-json.py` then reads the stale file, so the site's authorities pages lag by the same 124 rows until the next deploy. The committed file was left untouched (the gate wrote only to the scratchpad).

## THE SITE: the `\*` change in `renderInline`, corpus-wide (item 280)

**The diff** (`ad19a8a`, `text-reader.tsx` ll. 611–643): a new first alternative `(\\\*)` emits `"*"`; the four old groups shift by one index, with their branches renumbered to match and their behaviour unchanged.

**Corpus-wide effect, measured, not argued.** Both versions of the loop were transcribed into a Node harness (token streams instead of React nodes) and run over **every string in `site/src/data/content.json` (183,259 strings)**. **25 strings tokenize differently**, all of them containing `\*`: `bon-offpass` Latin and English bodies, the 18 apparatus halves of p. 153 nn. 1, 2, 5, 8, p. 155 nn. 3, 7, p. 156 nn. 2, 6, p. 157 n. 7, and **five `.notes` fields** (`bon-offpass`, `bon-sent-IV-d30-littera`, `bon-ioan-c3-v3-12`, `bon-ioan-c3-v13-16`, `bon-ioan-c4-v43-54`), where `\*` is a quoted OCR garble or a raw-text quotation. **The `.notes` field is not rendered by any component** (no `src` reference; `## Notes` reaches only the `.json` export, which `renderInline` never touches). **So the change alters the rendered output of `bon-offpass` and of nothing else.** (`bon-luc-c18-v18-27` also has `\*` in its Notes, inside a code span; it tokenizes identically under both versions.) The builder's "no earlier chunk had a body `\*`" is right.

**In `site/out/officium-passione/text.html`** (outside `<script>`): visible `\*` **0**, visible backslashes **0**, visible `*` **28** = the source's 4 + 4 + 20 rendered `\*`; no `<em>` ends in a backslash; **66 `reader-verse` blockquotes = 33 × 2, 264 `verse-line`s = 132 × 2**; ℣ 168 and ℟ 224 glyphs in the page (body + apparatus + the reader's own repetition in the page payload); `/tome/8` card "8 hours · Quaracchi pp. 152–158". The rendered `tr-capitulum` reads "eight times" (item 275).

**One latent edge, recorded:** the alternation matches at the earliest position, so a `\*` **inside** an italic run (`*foo \* bar*`) would be swallowed by the emphasis pattern opening at the first `*`, leaving `<em>foo \</em>`. No such string exists in the corpus (0 measured). Every `\*` in this chunk stands outside italics, as Quaracchi sets it (*… et occiderent.* \* *Cum gladiis …*).

---

## THE DOCKET: items 270–286 (each answerable in one word; ⭐ = recommendation)

### A. Register and translation (270–276)

**270. Ruling 268's provisional rows** (Pass 2: the hour names and display lines; the formulas; *passio* lowercase "passion"; *plaga* "stripe" / *vulnus* "wound"; *livor* "bruise(s)"; reproaches / insults / spittings / blows / scourges / slaps / scars; *vendito … prodito* "sold … betrayed"; "gibbet"; "buffeted"; responsory / short responsory / Collect / Suffrages / commemoration / Course / Hours / little book of prayers / Absolution; refreshment; the borrowed hymn lines literal; *clave mortis tuae dignantissimae* "by the key of thy most condescending death"; *planctus et lamentatus* "bewailed and lamented"; *versus / versiculus* by sense, with *versiculos* of a psalm → "verses"). Every row conforms at every site. ⭐ **Ratify all as the Opusc. IX rows, binding the later Classis I works** (the ruling-89 / 116 / 145 / 171 / 200 / 233 form), with 271–272 folded in.

**271. John 19:3 *dabant ei alapas* → "they gave him slaps"** (Douay "blows"), keeping "blows" for *verbera* (three sites). ⭐ **Ratify "slaps".**

**272. I Pet. 2:24 *cuius livore sanati sumus* → "by whose bruises we are healed"** (Douay "stripes"), keeping "stripe" for *plaga*; the Douay's own Isa. 53:5 has "bruises" for the same *livor*. ⭐ **Ratify "bruises".**

**273. The governed rows, ratified corpus rules and rulings 257–264, 267 as applied** (Pass 2 table and paragraph). ⭐ **Record as checked; no edit.**

**274. The two `tr-` notes.** `tr-lumen` states rulings 86 / 142 / 197 / 266 and the office's one *lux* correctly; `tr-capitulum` states ruling 265 correctly but for its count (item 275). ⭐ **Ratify both as built, `tr-capitulum` with item 275's correction.**

**275. ⚠ Mechanical defect: seven *Capitula* and seven *Orationes*, not eight** (Pass 1). Five places say eight. *Options:* (a) **correct all five**: `tr-capitulum` "(eight times, one at each hour from Lauds to Compline)" → "(seven times, one at each hour from Lauds to Compline)" (rendered text); frontmatter `transcription_status` "eight chapters" → "seven chapters"; Notes Headings "*Capitulum.* "Chapter." (8;" → "(7;" and "*Oratio.* "Prayer." (8)" → "(7)"; and the scouting sheet's row "*Capitulum* (liturgical, ×8)" kept with the bracket "[×7: Lauds to Compline; Matins has lessons instead; corrected at the gate, ruling 275]" (the ruling 205 form). One commit; the rebuilt page shows "seven times". (b) correct the rendered note only. ⭐ **(a).**

**276. ⚠ Mechanical defect: the English body has no page comments** (0 against Latin 7; every other Vol VIII chunk has both). *Options:* (a) **insert the seven `<!-- page N -->` comments in `## English` at the points the Latin and the Notes' page-break map give**: 152 under `## English`; 153 after the Absolution's "℟. Amen." (before the first "Bid, sir, a blessing."); 154 after Matins' "Glory be to the Father. And bowing[^p153-8]." (before `### At Lauds.`); 155 between the Prime hymn's strophe 2 and its doxology; 156 between the Sext hymn's strophe 1 and "Honour and blessing"; 157 after the Vespers *Psalm* 29 cue (before the full antiphon "Worthy art thou, O Lord, to take the book …"); 158 after the Compline chapter's "℟. Thanks be to God[^p157-7]." Verify the English sequence equals the Latin (152–158) and `printed_pages:`, apparatus and census unchanged; a comment directly after a `>` line gets a blank line before it in both languages (the Latin's 155 and 156 sit on the line after a verse line, which renders correctly today but is a lazy-continuation shape). (b) record only. ⭐ **(a)**: text-neutral, and it restores the English page markers.

### B. Printed text (277–279)

**277. *Canticum Simeonis, Luc. 2. 29.*** (p. 158 L), confirmed on the plate (Pass 3). It is the body label's punctuation, not a misreading: the reference is unambiguous, the English gives "Luke 2:29", and the ledger binds `Luc 2:29` correctly. Ruling 70's "(so printed)" form is for a reading a reader might take for an error in the transcription; the Notes already log it. ⭐ **Record as built, no marker.**

**278. p. 152 n. 8 A *divisi hereditatem meam*** against the body's *dimisi* (Jer. 12:7), confirmed on the plate. It is codex A's reading as the editors report it, it construes ("I have divided my inheritance"), and the editors mark only readings that do not construe with *(!)*. With it: G *Collaphizabant* (p. 155 n. 3), the editors' three *(!)* sites, and p. 153 n. 1 *Matth. 27, 27-50* (raw `27-30`). ⭐ **Record all as built.**

**279. p. 155 n. 6 *(vide supra pag. 154. notam 1.)*, a Quaracchi slip** (Pass 3): the antiphon *Locuti sunt* stands in p. 153 n. 8 (codex F's versicle), not p. 154 n. 1. It renders as plain text with no link today. *Options:* (a) **record as printed** (the Notes already log it, transcribed as printed in both languages) **and queue J-32 as a watch:** when J-17 lands, p. 155 n. 6 must bind as printed to `#fn-p154-1` (the index never emends) and carry a printed-slip annotation to `#fn-p153-8` in the r. 57 C2 form if the slip table is extended to crossrefs, never silently re-pointed; before/after byte comparison. (b) also add a `tr-` note in the English at the pointer naming p. 153 n. 8. ⭐ **(a)**: nothing misleads a reader today, and the J-list job is where the link is made.

### C. Records, tools and code (280–284)

**280. The `\*` change in `renderInline`** (§ THE SITE): the harness over all 183,259 `content.json` strings shows it changes the rendered output of `bon-offpass` only (the other differing strings are unrendered `.notes`); `site/out` shows zero visible `\*` and 28 asterisks = source. The italic-run edge has no instance. ⭐ **Ratify as built; record the edge** (a `\*` inside an italic run would need the emphasis patterns to skip `\*`; no change now).

**281. J-17 / J-14 test cases (ruling 269):** p. 155 n. 1 → `#fn-p152-7`, n. 2 → `#fn-p154-2` (+ *[vide infra ad Completorium]*, an hour pointer with no ledger form), n. 6 (item 279); the five Breviary / Missal pointers make no record of any kind (measured). ⭐ **Record in the J-list job; nothing owed at the close.**

**282. `index/authorities.tsv` stale by 124 rows** (Pass 4): the cause is that `build-authorities.py` is a deploy-time step (`CLAUDE.md` § "Build and deploy") and the per-chunk ledger pair does not run it; last run at the Vol VIII deploy `3ffc024`. *Options:* (a) **one derived-data commit at this close:** `python3 tools/build-authorities.py` → `python3.11 tools/build-index-json.py`, verify the sorted diff of `index/authorities.tsv` is exactly the **124 additions** listed (0 removals, no `bon-offpass` row), the site data reads authorities 89 / 444 / **20,836** (author and work counts checked, not assumed), then commit `index/authorities.tsv` alone; and **from Opusc. X on, run the three-step ledger (citations → authorities → index-json) at each work-close gate**, so the gate measures what will deploy. (b) leave it for the deploy after Opusc. X, the current practice. ⭐ **(a).**

**283. The resume's unpushed count** ("89 after this resume commit") was one high: the count after `8afc8a7` was **88**. Nothing depends on it, and the new START HERE block states the measured figure. ⭐ **Record only; no correction to the superseded block.**

**284. `VOL8_WORKS` owes its Opusc. IX row.** `site/scripts/build-progress.mjs` ends at `sex-alis-seraphim` 131–151 (l. 217), and `build-progress` warns for `officium-passione`. ⭐ **One code commit at the close:** `{ slug: "officium-passione", title: "Officium de passione Domini", first: 152, last: 158, complete: true, classis: CLASSIS_I }` (the ruling-184 / 215 / 253 form), then a full site build checked in `site/out/`: `/tome/8` lists nine works under *Opuscula mystica*, the ninth reading "8 hours · Quaracchi pp. 152–158"; `/progress` shows pp. 152–158 "7 / 7 pp. · Complete" with Tome VIII at **156 / 676 pp.** (149 + 7; `progress.json` already counts 156 from the chunk); the warning is gone. If 275 / 276 are taken, the same build verifies "seven times" and the English page markers.

### D. Plates and close (285–286)

**285. Plates.** `raw/vision/vol8/` holds **31 files**. **pp. 153–158 = 6 files, 12 MB**, are this work's build plates and are used by no other chunk (gitignored, regenerable with `python3.11 tools/extract-pages.py --volume vol8 --pages N --dpi 300`). There are no `/tmp/colcrop/vol8-p15*` files; this gate's crops are in the session scratchpad. **Keep p. 152** (the work's first leaf: the p. 68 / 88 / 99 / 107 / 128 / 131 precedent), **p. 159** (Opusc. X's first leaf, for its mini-pilot), pp. 68, 88, 99, 107, 128, 131, the reference set (pp. 1, 2, 28, 229–233, 579–583, 678, 679, 758) and `plate-lignum-vitae.png`. ⭐ **Delete pp. 153–158 after Wilson rules** (25 files kept). The command is Wilson's to OK; list first, then delete by an explicit loop:
```
ls raw/vision/vol8/p-15[3-8].png | wc -l   # expect 6
for n in 153 154 155 156 157 158; do rm raw/vision/vol8/p-$n.png; done
ls raw/vision/vol8 | wc -l                 # expect 25
```

**286. The close.** ⭐ **Close Opusc. IX on the record once 270–285 are ruled and applied.** Text: item 275 (`tr-capitulum` "seven times", frontmatter, two Notes counts) and item 276 (seven English page comments). Sheet: item 275 (one bracket). Derived data: item 282 (authorities regenerated, one commit). Code: item 284 (the `VOL8_WORKS` row plus one site build). Plates: item 285. Everything else records or ratifies as built, and J-32 is queued with the J-17 / J-14 cases. **No deploy:** ruling 11's next deploy boundary is **after Opusc. X**. Push and deploy stay Wilson's separate OKs. **Opusc. X *Vitis mystica* (pp. 159–229, the largest Classis I work, with ≈ 40 pp. of Additamenta) needs its own mini-pilot and its own "which model, and go?"**, because ruling 256 approved nothing past Opusc. IX.

---

## MECHANICAL FIXES MADE BY THIS GATE

None. The two mechanical defects found (item 275, the seven-not-eight count in five places, one of them rendered; item 276, the English page comments) are listed, not fixed. Nothing in the chunk, any tool, any site file, the scouting sheet or `index/authorities.tsv` was changed. The ledger pair was re-run and its output is byte-identical; the authorities regeneration was written to the scratchpad only.

## SUITE AT THE GATE (2026-11-30)

| check | result |
|---|---|
| markers, hours, verse, glyphs | 49 = 49 = 49 in order · `###` 10 / 10 · `####` 26 / 26 · 33 / 33 strophes, 132 / 132 lines · doxology 8 / 8 · ℣ 13 / 13, ℟ 25 / 25, `\*` 4 / 4 (body) · **page comments 7 / 0 (item 276)** |
| `validate-chunk.py vol8/bon-offpass.md` | 1 checked, 0 failed |
| `check-live-flags.py vol8` | none |
| `polish-style-scan.py --volume 8` | CLEAN (37 files) |
| `check-vol5-apparatus.py --volume vol8` | 37 chunks, 1,458 entries, all pass |
| `check-vol5-census.py` | vol8 37 / 37, 104 runovers (90 / 14), rosters agree |
| `build-citations.py` → `build-index-json.py` | 51,595 records (byte-identical; 67 ours); QA 219 (0 ours); slips 25; crossref 1,969 / 11,806; authorities 89 / 444 / 20,712 (stale by 124, item 282) |
| `renderInline` harness | 183,259 strings; 25 differ, all `\*`-bearing; rendered change confined to `bon-offpass` |
| `tsc --noEmit` | clean |

Nothing pushed; nothing deployed; no plate deleted; no `git stash`.

## RULINGS APPLIED — CLOSED (2026-11-30)

Wilson approved docket 270–286 as recommended ("Approve all"); recorded as Vol VIII rulings 270–286 (`f68dd7f`). Applied:

- **Ruling 275 (a)** (`4652a93`): seven, not eight, at all five places: `vol8/bon-offpass.md` `tr-capitulum` "(eight times, …)" → "(seven times, one at each hour from Lauds to Compline)" (rendered; `site/out/officium-passione/text.html` reads "seven times", no "eight times"); frontmatter `transcription_status` "eight chapters" → "seven chapters"; Notes Headings *Capitulum* "(8;" → "(7;" and *Oratio* "(8)" → "(7)"; `manual-review/officium-passione-pilot-scouting.md` row "*Capitulum* (liturgical, ×8)" kept with the bracket "[×7: Lauds to Compline; Matins has lessons instead; corrected at the gate, ruling 275]" (the ruling 205 form).
- **Ruling 276 (a)** (`4652a93`): seven `<!-- page N -->` comments inserted in `## English` at the docket's points (152 under `## English`; 153 after the Absolution; 154 after "And bowing[^p153-8]."; 155 before the Prime doxology; 156 before "Honour and blessing"; 157 after the *Psalm* 29 cue; 158 after "Thanks be to God[^p157-7]."). The Latin's 155 and 156 comments, which followed a `>` line directly, now have a blank line before them, and so do the English ones. Sequence English = Latin = 152–158 (= `printed_pages:`); `site/out` shows each page marker twice (Latin + English). Apparatus 49 = 49 and census unchanged; no text word changed.
- **Ruling 282 (a)** (`ee07e7d`): `python3 tools/build-citations.py` → `python3 tools/build-authorities.py` → `python3.11 tools/build-index-json.py`. Sorted diff of `index/authorities.tsv`: **124 additions, 0 removals, 0 `bon-offpass` rows**, per chunk exactly the gate's list (`bon-fest-c1` 17, `bon-fest-add1` 3, `bon-praep` 4, `bon-pvs-c1-2` 22, `-c3-4` 25, `-c5-6` 26, `-c7-8` 16, `bon-alis-c1-2` 3, `-c3-4` 2, `-c5-6` 6). Site data reads **89 authors / 444 works / 20,836 citations** (read from the build output, not assumed). Only `index/authorities.tsv` is committed: `site/src/data/` index JSONs are gitignored (`site/.gitignore`), and `index/citations.tsv` re-ran byte-identical. **Standing rule** (three-step ledger at every work-close gate from Opusc. X on) written into `CLAUDE.md` § "Build and deploy" and the resume block.
- **Ruling 284** (`8b69618`): `VOL8_WORKS` row `officium-passione` 152–158, `complete: true`, Classis I. Full site build passed (first run, no segfault; `next build` 3,332 static pages; pagefind 2,497 pages); the `build-progress` warning for `officium-passione` is gone. `site/out/tome/8.html` lists nine works, the ninth "Officium de passione Domini · Office of the Passion of the Lord · 8 hours · Quaracchi pp. 152–158"; `/progress` shows pp. 152–158 "7 / 7 pp. · Complete" and Tome VIII **156 / 676** pp.
- **Ruling 285:** `raw/vision/vol8/p-153.png` … `p-158.png` deleted (listed first: 6; directory 31 → 25). Kept: pp. 1, 2, 28, 68, 88, 99, 107, 128, 131, 152, 159, 229–233, 579–583, 678, 679, 758, `plate-lignum-vitae.png`.
- **Rulings 279–281:** J-32 (p. 155 n. 6 watch) queued, the `\*`-inside-italics edge recorded, and the J-17 / J-14 test cases recorded, all in the rulings record (`vol8-pilot-setup.md`, where J-23–J-31 stand). No tool run.
- Rulings 270–274, 277, 278, 283: record / ratify as built; no edit.

Suite after the edits: apparatus vol8 37 chunks / 1,458 entries, all pass · census vol8 37 / 37, 104 runovers (90 gutter / 14 page; 34 positive / 3 negative), rosters agree · style CLEAN (37 files) · `validate-chunk.py vol8/bon-offpass.md` 1 / 1 · live flags none · citations 51,595 (byte-identical; 67 ours) / QA 219 (0 ours) / slips 25 annotated, 0 stale · crossref 1,969 cited / 11,806 backlinks · authorities 89 / 444 / 20,836 · goto 2,497 · content 2,497 / 2,497, 30 books · `npm run build` passes (3,332 pages) · `tsc` clean.

**Opusc. IX is closed** (ruling 286). No deploy (ruling 11's next boundary is after Opusc. X). Push and deploy stay Wilson's separate OKs. Opusc. X *Vitis mystica* (pp. 159–229) needs its own mini-pilot and its own "which model, and go?".
