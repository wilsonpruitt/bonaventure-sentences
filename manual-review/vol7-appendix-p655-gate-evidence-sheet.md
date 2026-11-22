# Vol VII APPENDIX p. 655 GATE (ruling 170: the one gate for the whole Appendix): EVIDENCE SHEET

Phase 1, prepared 2026-11-22 on Wilson's "run it". **Nothing is decided here and nothing was changed:** no chunk, ruling, registry line, site file, tool or resume note was edited; no plate deleted; nothing pushed or deployed. The passes behind every number are in `vol7-appendix-p655-gate-passes-draft.md`. Items are numbered **196–229**, continuing the Appendix's rulings 160–195. Each carries its sites, the options, **one recommendation (⭐)** and the exact lines that change.

**Scope.** The *Expositio Threnorum Ieremiae Prophetae* (ten chunks, pp. 607–651) and the *Expositio Orationis Dominicae* (`bon-orat`, pp. 652–655): 11 chunks, 223 numbered paragraphs, 500 apparatus entries, 12 translator's notes, zero `[?]`. With them Vol VII's text is whole: 143 chunks, 7,913 entries, pp. 3–655.

**Authority.** Rulings 160–176 (the two scouting sheets' proposal text) and 177–195 (the register check's ⭐ text; item 195 is the register table); Luke's rulings 1–159 where carried (ruling 167). Every "the rule says" below was read in the ruling's text, not in a summary. The resume's START HERE list was used as a lead and re-derived: where it is wrong or short, the item says so.

**How to answer.** "Approve all" takes every ⭐. § WHAT "APPROVE ALL" DOES at the end lists every chunk line, site file and string that would change. Anything else: give the item number and the option.

**Count by group:** the few that matter 6 (196–201) · other deploy blockers 3 (202–204) · register 11 (205–215) · defects in built chunks 3 (216–218) · plate re-reads 4 (219–222) · ratification batches 3 (223–225) · records 1 (226) · tool items 1 (227) · plates 1 (228) · the close 1 (229).

---

## THE FEW THAT MATTER

Six items decide what a reader, a search engine or a corpus user is told. The first three and the sixth are code, not text, and must be in before the one deploy.

| | item | recommendation | lines |
|---|---|---|---|
| 196 | "Cite this" for the two doubtful works | ruling 181's wording, with the unit dropped for a one-chunk work | `chunk-view.tsx`, 1 block |
| 197 | JSON-LD `author` and the reading layer's `author` still say "St. Bonaventure" | no `author` in the JSON-LD; `author: null` + `author_note` + `attribution` in the export, as the Open Corpus plan's own schema provides | 3 files |
| 198 | `/progress` leaves the two works out of its work map and calls Luke unfinished | add the two rows, mark Luke complete, label the Appendix rows | `build-progress.mjs`, `progress/page.tsx` |
| 199 | *contritio*: "contrition" and "crushing" for one lemma phrase | "crushing" at the lemma everywhere; "contrition" only for penance; one note | 6 English lines + 1 note, 1 chunk |
| 200 | Cap. I ¶ 8, Cicero: the print is corrupt and the place is misnumbered | Latin and English as printed; one translator's note giving Cicero's sentence | 1 line + 1 note |
| 201 | The exported `## Notes` carry ruling numbers | stop exporting them under the name `translators_notes`; export the block as `working_notes` with one README sentence | 2 files |

### 196. DEPLOY BLOCKER: "Cite this" for a `dubium` work — ⭐ **ruling 181's wording; and no unit for a work that is one chunk**

**Code read:** `site/src/components/chunk-view.tsx` ll. 135–156. For `book.attribution === "dubium"` it renders (ll. 140–141, then the shared tail ll. 148–149):

> *{book.titleLa}* (printed among the works of St. Bonaventure, Appendix, *saltem dubium*), {question.title}, in *Opera Omnia* (Quaracchi, 1895), tom. VII, pp. …

**Live in the build now** (`site/out/threnos/c1-v1-7.html`, read after `next build`): "*Expositio Threnorum Ieremiae Prophetae* (printed among the works of St. Bonaventure, Appendix, *saltem dubium*), Cap. 1, Vers. 1-7, in *Opera Omnia* (Quaracchi, 1895), tom. VII, pp. 610–616." And on the other work (`out/oratio-dominica/text.html`): "*Expositio Orationis Dominicae* (printed among the works of St. Bonaventure, Appendix, *saltem dubium*), **Expositio**, in *Opera Omnia* …". This is the first builder's interim wording; ruling 181 replaced it and queued the change for this gate.

**Ruling 181's string** (register check item 181, verbatim): "*Expositio Threnorum Ieremiae Prophetae* (at the least doubtful, *saltem dubium*), Prooemium, in S. Bonaventurae *Opera Omnia* (Quaracchi, 1895), tom. VII, Appendix, pp. 607–610."

**One thing ruling 181 could not see** (the *Oratio* was not built): its only chunk is titled "Expositio" by `buildWorkChunkTitle`, so the citation reads "*Expositio Orationis Dominicae* (…), Expositio, in …". The unit adds nothing where the work is the unit.

- *Alt: leave the interim wording.* Cost: a second formula for the grade beside the status line's, and the edition unnamed.
- *Alt: ruling 181's string with the unit always.* Cost: "…, Expositio, in" on the *Oratio*.

⭐ **Fix spec** (`chunk-view.tsx`, the `dubium` branch and the shared tail):
- current l. 140–141: `<em>{book.titleLa}</em> (printed among the works of St. Bonaventure, Appendix,{" "}<em>saltem dubium</em>), {question.title.replace(/\.$/, "")}, in{" "}`
- proposed: `<em>{book.titleLa}</em> (at the least doubtful, <em>saltem dubium</em>){oneChunk ? "" : `, ${question.title.replace(/\.$/, "")}`}, in S. Bonaventurae{" "}` where `oneChunk` = the work has exactly one question (`book.distinctions` flattened has length 1).
- current l. 148: `<em>Opera Omnia</em> (Quaracchi{vol ? `, ${vol.year}` : ""}), tom. {vol?.tome ?? tomeN}`
- proposed: the same, followed by `{book.appendix ? ", Appendix" : ""}` before the page span.
- **Result:** "*Expositio Threnorum Ieremiae Prophetae* (at the least doubtful, *saltem dubium*), Cap. 1, Vers. 1-7, in S. Bonaventurae *Opera Omnia* (Quaracchi, 1895), tom. VII, Appendix, pp. 610–616." · "*Expositio Orationis Dominicae* (at the least doubtful, *saltem dubium*), in S. Bonaventurae *Opera Omnia* (Quaracchi, 1895), tom. VII, Appendix, pp. 652–655." The genuine works' branch (l. 145) is untouched.

### 197. DEPLOY BLOCKER: the two machine-readable "St. Bonaventure" strings — ⭐ **JSON-LD without `author`; export with `author: null`, `author_note`, `attribution`**

**Where they are generated (read):**
1. `site/src/components/chunk-view.tsx` l. 57, unconditional: `author: { "@type": "Person", name: "St. Bonaventure" }`. In the build now on all eleven pages (`out/threnos/c1-v1-7.html`: `"name":"Cap. 1, Vers. 1-7","author":{"@type":"Person","name":"St. Bonaventure"}`).
2. `site/scripts/lib/reading-layer.mjs` l. 13 `const AUTHOR = "St. Bonaventure";`, l. 64 `author: AUTHOR,` in `buildRecord`, and l. 96 `` `by ${record.author}` `` in `plainTextSibling`. `buildRecord` feeds both `build-siblings.mjs` (a `.json` and a `.plain.txt` beside every chunk page in `out/`, advertised in `public/llms.txt`) and `build-export.mjs` (the corpus JSONL).
3. `site/scripts/build-export.mjs` l. 53 `` `by ${r.author}` `` (the plain-text mirror's header).

`buildRecord` already receives `book`, and `content.json` already carries `book.attribution` and `book.appendix` (`build-content.mjs` ll. 1729–1730), so nothing upstream has to change.

**What `~/open-corpus/PLAN.md` says (read for this item, as ruling 181 required):**
- § 3 item 5: "**JSON-LD `CreativeWork` on every work page** (Appendix D): `name`, `author`, `inLanguage`, `translator`/`publisher` = the imprint, `isBasedOn` = the source edition …".
- § 3 item 7: "`.txt` = header (title · author · licence line · canonical URL · source edition) + text".
- Appendix D: `"author": {"@type": "Person", "name": "{ORIGINAL_AUTHOR}"}`.
- **Appendix E** (the export record, "same fields on every site"): **`author             original author (normalised) ; author_note if disputed`**.
- § 4, Bonaventure: "Apparatus (footnote register, scholia) goes in the `.json` and export as a separate field, never merged into the text."

**So the plan already names the field for this case: `author_note`.** The register check proposed `attribution_note`; that name is not in the plan's schema and should not be introduced beside one that is. The plan does not say what `author` holds when the attribution is disputed. Ruling 162 does ("the work is never called Bonaventure's without [the label]"; § 5 "nothing downstream lists these 49 pages as Bonaventure's"): a consumer who reads only `author` must not get "St. Bonaventure".

- *Alt: `author: "St. Bonaventure"` + `author_note`.* The plan's letter; against ruling 162 for every consumer who drops the note.
- *Alt: `author: "John Peckham (?)"`.* More than the editors say (*saltem dubium*; ruling 163 adds no attribution scholarship), and wrong for the *Oratio*.

⭐ **Fix spec:**
- **`chunk-view.tsx` l. 57.** Current: `author: { "@type": "Person", name: "St. Bonaventure" },`. Proposed: `...(book.attribution === "dubium" ? { disambiguatingDescription: "Printed in the Appendix of Tome VII of the Quaracchi Opera Omnia of St. Bonaventure as at the least doubtful (saltem dubium)." } : { author: { "@type": "Person", name: "St. Bonaventure" } }),` (ruling 181's sentence, verbatim).
- **`reading-layer.mjs`.** Add beside l. 13: `const DUBIUM_NOTE = "Printed in the Appendix of Tome VII of the Quaracchi Opera Omnia of St. Bonaventure as at the least doubtful (saltem dubium).";`. l. 64, current `author: AUTHOR,` → proposed `author: book.attribution === "dubium" ? null : AUTHOR,` followed by `...(book.attribution === "dubium" ? { author_note: DUBIUM_NOTE, attribution: "dubium" } : {}),`. l. 96, current `` `by ${record.author}`, `` → proposed `record.author ? `by ${record.author}` : record.author_note,`.
- **`build-export.mjs` l. 53.** Current `` `by ${r.author}`, `` → proposed `r.author ? `by ${r.author}` : r.author_note,`.
- **Check after the change:** `grep -c '"author":{"@type":"Person"' site/out/threnos/*.html site/out/oratio-dominica/text.html` → 0 on all eleven; `out/threnos/prooem.json` has `"author": null` and the note; `out/threnos/prooem.plain.txt` line 2 is the note; one genuine chunk still reads "by St. Bonaventure".

Items 196 and 197 are ruling 181's "(1)–(3) in ONE commit".

### 198. DEPLOY BLOCKER (on no builder's list): `/progress` does not know the Appendix, and still calls Luke unfinished — ⭐ **three rows in the work map, a label on two of them**

**Found by running the script `npm run build` runs.** `node site/scripts/build-progress.mjs` prints:

> `build-progress: WORK SLUG NOT IN THE VOL V/VI MAP: oratio-dominica, threnos — its pages are in the numerator but its extent is not in the denominator.`

and writes Tome VII as **651 / 655 pp., "in-progress"**, with one work row: `lucam`, pp. 3–604, 602 / 602, **`complete: false`**. Source, `site/scripts/build-progress.mjs` ll. 193–197:

```
// Vol VII, same contract. Luke's body is pp. 3–604 (lucam-pilot-scouting.md);
// the Appendix's two small works (ruling 7) join this list when they come up.
const VOL7_WORKS = [
  { slug: "lucam", title: "Commentarius in Evangelium S. Lucae", first: 3, last: 604, complete: false },
];
```

**What a reader of `/progress` would see after the deploy:** Tome VII "In progress"; Luke's row without "· Complete" although it closed at the p. 604 gate (ruling 159) and is live; the two Appendix works nowhere; and 49 pages of two doubtful works counted, without a word, toward "the critical edition of everything Bonaventure wrote … *N* of its printed pages are translated here" (`progress/page.tsx` ll. 142–145).

The page count itself is right and should stay: the edition prints these 49 pages, and the page measures the edition. What is missing is the rows and the label.

⭐ **Fix spec:**
- **`build-progress.mjs` ll. 195–197**, proposed:
  ```
  const VOL7_WORKS = [
    { slug: "lucam", title: "Commentarius in Evangelium S. Lucae", first: 3, last: 604, complete: true },
    { slug: "threnos", title: "Expositio Threnorum Ieremiae Prophetae", first: 607, last: 651, complete: true, attribution: "dubium" },
    { slug: "oratio-dominica", title: "Expositio Orationis Dominicae", first: 652, last: 655, complete: true, attribution: "dubium" },
  ];
  ```
  and carry `attribution` through the Vol VI / VII work-row mapper (`WORKS_BY_VOL[v.n].map`, l. ~451) into `progress.json`. `complete: true` is "a fact about the gate" (the file's own l. 65), so these three values go in **when this gate closes**, in the same commit as items 196–197. Expected result: Tome VII 651 / 655, "Complete", the 4 uncounted leaves being pp. 1–2 and 605–606 (half-titles and blanks); the warning gone.
- **`site/src/app/progress/page.tsx`**: in the work row (ll. 315–328), after the title, when `w.attribution === "dubium"`: ` · Appendix, at the least doubtful (saltem dubium)`. Add `attribution?: string` to the `works` type (l. 17).
- **The sentence at ll. 142–145 stays** ("the critical edition of everything Bonaventure wrote"): it describes the edition's aim, and the label on the two rows carries the exception. *Alt: add a clause there* ("with, in an appendix to Volume VII, two short works the editors print as at the least doubtful"). Cost: one more clause in a paragraph already long. Wilson's call when he looks at the page; not in "approve all".

### 199. *contritio*: one lemma phrase, two English words — ⭐ **"crushing" at the lemma in all three capitula; "contrition" only where the author means penance; one note** (6 lines + 1 note)

**Every site (45 Latin; passes 3e):**

| chunk, ¶ | Latin | built English | sense |
|---|---|---|---|
| c1-v1-7 ¶ 9 | *cum extendit se contritio ad macerationem carnis* | "contrition" | penance |
| c1-v8-11 ¶ 30 | Isa. 30:14 *conteritur … contritione pervalida* | "is broken … with mighty breaking" | the Douay, quoted |
| c1-v12-22 ¶ 38 | *Lamed* … *interpretatur* disciplina sive contritio | "discipline or contrition" | the letter's gloss |
| c1-v12-22 ¶¶ 44, 45 | Lam. 1:15 *ut contereret electos meos* | "to destroy my chosen men" | lemma, the Douay |
| c2-v1-10 ¶¶ 11, 18, 20 | Lam. 2:9 *contrivit vectes eius* | "hath broken her bars" | lemma, the Douay |
| **c2-v11-22 ¶ 22** | *in tribulatione vel contritione vehementi* · **Lam. 2:11 *super contritione,* id est destructione, *filiae populi mei*** | "in vehement contrition" · **"for the contrition, that is, the destruction"** | prose · **lemma** |
| **c2-v11-22 ¶ 24** | *Super contritione filiae populi mei* · *per contritionem quasi irreparabilis ostenditur calamitas; quia quod contritum, id est confractione comminutum est* | **"For the contrition of the daughter of my people"** · "by *contrition* a calamity … what is *contrite,* that is, ground small by breaking" | **lemma** + its gloss |
| **c2-v11-22 ¶ 26** | *Super contritione filiae populi mei* | **"For the contrition …"** | **lemma** |
| **c2-v11-22 ¶ 27** | **Lam. 2:13 *Magna enim velut mare contritio tua*** · *tuae contritioni nulla calamitas adaequatur* | **"great as the sea is thy contrition"** · "equalled to thy contrition" | **lemma** + gloss |
| c2-v11-22 ¶ 28 | *Magna velut mare contritio tua,* contritio spiritualis et enervatio cordis · *Exponitur etiam in bonum, quia dolor contritionis* | "thy contrition, a spiritual contrition and an unnerving of the heart" · "the sorrow of contrition" | lemma, then **the turn to penance** |
| c2-v11-22 ¶ 40 | *consurge,* per contritionem, *effunde,* per confessionem | "by contrition … by confession" | penance |
| c3-v1-18 ¶ 5 | Lam. 3:4 *Contrivit … ossa mea* | "He hath broken my bones" | lemma, the Douay |
| c3-v19-42 ¶¶ 35, 36 | Lam. 3:34 *Ut contereret* | "To crush" | lemma (Douay "crush") |
| c3-v19-42 ¶ 38 | *contritio seu iustitiae subversio* | "crushing or the overturning of justice" | prose |
| **c3-v43-66 ¶ 49** | **Lam. 3:47 *et contritio,* qua Christum contrivimus** | **"and the crushing, by which we crushed Christ"** | **lemma** |
| **c3-v43-66 ¶ 50** | **Lam. 3:48 *in contritione,* id est afflictione, *filiae populi mei*** · *Moraliter:* … *lacrymas contritionis* | **"in the crushing, that is, the affliction"** · "tears of contrition" | **lemma** · penance |
| c3-v43-66 ¶ 68 | Lam. 3:66 *conteres eos* | "shalt crush them" | lemma |
| **c4-v1-22 ¶ 10** | **Lam. 4:10 *In contritione filiae populi mei,* vel ad contritionem filiae** | **"In the crushing of the daughter of my people"** | **lemma** |

**The split that matters.** *contritio filiae populi mei* is one phrase of Jeremias's, at Lam. 2:11, 3:48 and 4:10 (the Douay: "destruction" at all three, and at 2:13 and 3:47). The English has it as "the contrition of the daughter of my people" in Cap. II and "the crushing of the daughter of my people" in Cap. III and IV. A reader who meets the phrase three times cannot tell it is one.

Which word can serve all the lemma sites? At 3:47 only "crushing" can (*contritio, qua Christum contrivimus*: "the crushing by which we crushed Christ"). At 2:11 the gloss is *id est destructione* and ¶ 24's is *quod contritum, id est confractione comminutum*: the author himself reads the word as a breaking. "Crushing" fits all five verses; "contrition" fits none of them in its modern sense and was chosen in Cap. II because ¶ 28 turns from the city's ruin to the penitent's sorrow on the one Latin word.

- *Alt (a): "contrition" at every lemma site.* Cost: "the contrition by which we crushed Christ" at 3:47; four chunks change.
- *Alt (b): as built.* Cost: one phrase in two forms across three capitula, unexplained.
- *Alt (c): the Douay's "destruction" at the lemma.* Rule 1 forbids it: the exposition takes up the word.

⭐ **"Crushing" at the lemma and its glosses; "contrition" kept exactly where the author means penance** (c1 ¶ 9; c2-v11-22 ¶ 22's *contritione vehementi*, ¶ 28's *dolor contritionis*, ¶ 40; c3-v43-66 ¶ 50's *lacrymas contritionis*); **one translator's note at the turn.** Lines, all in `bon-thren-c2-v11-22.md`, English only:
1. ¶ 22: "*for the contrition,* that is, the destruction, *of the daughter of my people*" → "*for the crushing,* that is, the destruction, …".
2. ¶ 24: "*For the contrition of the daughter of my people:*" → "*For the crushing …*"; "by *contrition* a calamity as it were irreparable is shown; because what is *contrite,* that is, ground small by breaking" → "by *crushing* … what is *crushed,* that is, ground small by breaking".
3. ¶ 26: "*For the contrition of the daughter of my people;*" → "*For the crushing …*".
4. ¶ 27: "*For great as the sea is thy contrition,*" → "… thy crushing,"; "is equalled to thy contrition" → "to thy crushing".
5. ¶ 28: "*Great as the sea is thy contrition,* a spiritual contrition and an unnerving of the heart" → "*Great as the sea is thy crushing,* a spiritual crushing[^tr-contritio] and an unnerving of the heart"; "the sorrow of contrition" **stays**.
6. New def `[^tr-contritio]`: "Translator's note: *contritio* is one word in the Latin for the crushing of the city (Lam. 2:11, 2:13; so too 3:47, 3:48, 4:10) and for the penitent's contrition, to which the author turns in this paragraph (*dolor contritionis*); the English has to use two." (No ruling number, no chunk id: ruling 133.)
- Table row for 195: *contritio, conterere* → "crushing, to crush" (the city's, Christ's); "contrition" (penance); the Douay's "break" where the lemma or a quoted verse has it and nothing leans on the word.
- c1-v12-22 ¶ 38's letter-gloss *disciplina sive contritio* "discipline or contrition" **stays** (glosses bare, ruling 166; ¶ 38 and c3-v19-42 ¶ 38 read it both ways).
- `## Notes` of c2-v11-22 (a), c3-v19-42 (a), c3-v43-66 (a), c4 (a)/(j): marked closed at apply.

### 200. Cap. I ¶ 8 and Cicero (ruling 185's owed check) — ⭐ **text as printed in both languages; one translator's note with Cicero's sentence** (1 line + 1 note)

**The plate (p. 612L, re-read at 2.2×; passes pass 4 no. 3):** *Et est hic locus quintus indignationis, per quem tum condignationem conquerimur, cum ab iis, a quibus minime conveniat, male tractamur.* The builder's transcription is exact.

**Cicero, *De inventione* I, 109 (the editors' c. 55), read in the text:** *Tertius decimus [locus conquestionis], per quem cum indignatione conquerimur, quod ab iis, a quibus minime conveniat, male tractemur, propinquis, amicis …* Ruling 185's identification, made from memory, **is confirmed.** Two things follow:
1. **The print is corrupt:** *tum condignationem* stands for *cum indignatione*. The editors, who correct the Vatican text against Cicero elsewhere (p. 617 n. 11; p. 623 n. 8), print it without a note. The built English, "by which we then complain of the condignity", renders the corruption word for word and means nothing.
2. **The count is not Cicero's.** His fifth place of *indignatio* is another matter (I, 102); the sentence is his thirteenth of *conquestio*. The author has the places through Gilbert's gloss (p. 609 n. 6; Prolegomena p. XIV, read on the plate: *conquestionibus (quae Gilbertus descripsit ex libris Rhetoricis Ciceronis)*), and the Glosses' counts are their own (so the chunk's Notes already say of ¶¶ 2, 7, 14, 19).

- *Alt: emend the English silently to "by which we complain with indignation".* Against ruling 36 and the corpus's standing rule (the colophon, the dittographies): the print is rendered, not repaired.
- *Alt: `[so printed]` in the English.* It can say that something is wrong, not what Cicero wrote; and the form is for slips a reader can correct at sight.
- *Alt: nothing.* Cost: the one sentence in the Appendix that is nonsense in English stays unexplained.

⭐ **Latin as printed. English as built, with a note.** In `bon-thren-c1-v1-7.md`, ¶ 8, English: "by which we then complain of the condignity" → "by which we then complain of the condignity[^tr-condignatio]"; new def: "`[^tr-condignatio]`: **En.** Translator's note: the words are Cicero's, from the thirteenth place of complaint (*On Invention* I, 109): *per quem cum indignatione conquerimur, quod ab iis, a quibus minime conveniat, male tractemur* ("by which we complain with indignation that we are ill treated by those whom it least befits"). The edition prints *tum condignationem* for *cum indignatione*, and the English follows the edition. The count of the places here, as elsewhere in this exposition, is the Glosses', not Cicero's." Notes (k) closed at apply. (A fourth `tr-` note for this chunk; the count of translator's notes in the Appendix becomes 14 with item 199's.)

### 201. DEPLOY BLOCKER: the exported `## Notes` carry ruling numbers and chunk ids — ⭐ **stop calling them translator's notes; export the block as `working_notes`, with one sentence in the export README**

**Are the Notes shown to readers at all?** Not on any page: no component reads `question.notes` (`site/src/lib/content.ts` l. 20 declares the field; nothing renders it). **They are published as data.** `build-content.mjs` puts each chunk's `## Notes` block into `content.json` as `q.notes` (ll. 1515–1530, 1612); `reading-layer.mjs` l. 79 exports it as **`apparatus.translators_notes`** in (a) the `.json` sibling beside every chunk page, a public URL that `public/llms.txt` l. 26 advertises, and (b) every line of the bulk JSONL.

**How much:** of 2,460 chunks, 2,145 have a Notes block; **373 of them cite "ruling N"** and 997 name a chunk id; **all eleven Appendix chunks do**, heavily (their gate items, the register table, "ruling 181"). The class is older than the Appendix (register check item 193 no. 5) and has been live since 2026-09-18 for every earlier work.

**What the block is.** Not translator's notes. The reader-facing translator's notes are the `tr-` entries, which are already exported in `apparatus.notes` and were cleaned by ruling 133. The `## Notes` block is the builder's working record: provenance, the page-split map, as-printed readings, the **Marginalia list** (the only place the edition's marginalia are transcribed), and the internal docket.

- *Alt (a): drop the field (`translators_notes: null`).* Clean, one line. Cost: the marginalia and the as-printed record leave the export; they exist nowhere else in it.
- *Alt (b): scrub ruling numbers and chunk ids out of 373 Notes blocks.* Ruling 133's method. Cost: a corpus-wide edit of internal records for the sake of a machine reader, and the records lose their own cross-references.
- *Alt (c): leave it.* Cost: the project's internal docket goes on being published under a name that says it is the translator speaking.

⭐ **Rename and disclose (two files; no chunk touched):**
- `site/scripts/lib/reading-layer.mjs` l. 79. Current: `translators_notes: q.notes || null,`. Proposed: `working_notes: q.notes || null,`.
- `site/scripts/build-export.mjs`, the README template (after the `## Files` list, l. ~84), add: "`apparatus.working_notes` is the project's own working record for the chunk (provenance, page map, the edition's marginalia, readings kept as printed). It is not part of the translation; its references to "ruling N" and to chunk ids point into the project's internal decision log. The translator's notes a reader sees are the `tr-` entries in `apparatus.notes`."
- The same README template is stale in its first paragraph ("Opera Omnia, Books I-IV of the Commentary on the Sentences plus Volume V"); proposed: "(Quaracchi *Opera Omnia*, Vols. I–VII as far as translated)". Same commit.
- This is a field rename in a published schema. No consumer is known; the README sentence is the notice. **It belongs in the same commit as 196–198.**

---

## OTHER DEPLOY BLOCKERS AND READER-FACING CHECKS (items 202–204)

### 202. The attribution sidecar `index/works.tsv` (rulings 162 § 5 and 194) — ⭐ **build it in `build-index-json.py`; one README sentence**

Ruling 194, verbatim: "**A sidecar `index/works.tsv`** (one row per work: `id_prefix`, `slug`, `book`, `tome`, `title`, `attribution`; blank for the genuine works, `dubium` for these two), written by `build-index-json.py` from the registry, and one line in `export/README.md`."

**State now:** `index/works.tsv` does not exist. `index/citations.tsv` (50,009 records, 471 of them Appendix) and `index/authorities.tsv` (20,364 records, 66 Appendix) are keyed by `chunk_id` and carry no work or attribution field. The site's own indexes are already labelled: `build-index-json.py` ll. 86–89 appends " (Appendix, saltem dubium)" to the work name in every Scripture, Authorities and cited-by record.

**Two facts ruling 194 did not have:**
- `export/README.md` is **generated** (by `build-export.mjs`, into the gitignored `export/`). The "one line" therefore goes into that script's README template, or it is overwritten at the next build.
- `build-index-json.py` reads the registry through `site/src/data/content.json` (its `chunk_meta`, l. 80), where each book carries `id`, `tome`, `path`, `title`, `titleLa`, `attribution`, `appendix`. Everything the six columns need is there.

⭐ **Fix spec:**
- **`tools/build-index-json.py`**: a function `write_works_tsv(books)` called from `main()`, writing **`index/works.tsv`** (tracked, like its two neighbours), tab-separated, header `id_prefix	slug	book	tome	title	attribution`, one row per book of `content.json` in book order: `id_prefix` = the id stem shared by the work's chunks (`bon-sent-I`, `bon-brev`, …, `bon-luc`, `bon-thren`, `bon-orat`; taken from the first chunk id: the first three hyphen-segments for `bon-sent-`, the first two otherwise); `slug` = `path` without its slash; `book` = `id`; `tome` = `tome` (the book id for Sentences I–IV); `title` = `titleLa`; `attribution` = `attribution` or empty. 21 rows; exactly two read `dubium`.
- **How it is consumed.** By a user of the TSVs: join `chunk_id` to `id_prefix` by prefix. By the site: not at all (it has the registry). By the export: the README sentence below.
- **`site/scripts/build-export.mjs`** README template, add: "`index/works.tsv` in the repository lists every work with its attribution; the two works of the Appendix to Tome VII (`bon-thren-…`, `bon-orat`) are printed by the editors as at the least doubtful (*saltem dubium*) and carry `author: null` with an `author_note` in this export."
- One commit with 196–198 and 201, or its own; before the deploy either way.

### 203. Everything else in the Appendix a reader sees, checked on the built pages — ⭐ **ratify as built; two small strings noted, neither a blocker**

Read in `site/out/` after `next build`:
- **Status line** "Appendix · at the least doubtful (*saltem dubium*)": on both landing pages, both tome-card entries, all eleven chunk pages (`attribution-status.tsx`, generic). As ruled (162, 173, 181).
- **Tome VII card** (`out/tome/7.html`): Luke, then a section heading "Appendix", then T · *Expositio Threnorum Ieremiae Prophetae* · "Exposition of the Lamentations of Jeremias the Prophet" · status line · "4 capitula · Quaracchi pp. 607–651"; then E · *Expositio Orationis Dominicae* · "Exposition of the Lord's Prayer" · status line · "One text · Quaracchi pp. 652–655". "Appendix" stands twice per card (the heading, then the line); ruling 181 kept that on purpose. **"4 capitula" is right** (the exposition stops at Lam. 4; the Prooemium is division 0).
- **The title builder.** `buildWorkChunkTitle` names `bon-orat` "Expositio" through a work branch placed ahead of the `type: expositio` → "Expositio prologi" branch (Ecclesiastes' Jerome chunk). Result: page `<title>` and `<h2>` "Expositio", under "Expositio Orationis Dominicae · …". Correct, and the only harm (the doubled word in "Cite this") is removed by item 196. ⭐ Ratify, with the builder's other registry choices (`divisionLabel: "Expositio"`, initial "E", unit "text / texts", genre "Scripture commentary", `CHUNK_BOOK` → Matthew, the goto abbreviations *Expos. Orat. Dom.* / *Oratio Dominica*).
- **Page `<meta name="description">`** is the site-wide sentence ("St. Bonaventure's Opera Omnia in English and Latin side by side …") on every page, the Appendix's included. It names the edition, not the author of the page; ⭐ leave.
- **The Authorities index's tooltip** (`authorities/[author]/[work]/page.tsx` l. 28: "Bonaventure names the author in his text; the footnote gives the locus.") is generic and will show on the 66 Appendix rows. The row itself reads "… (Appendix, saltem dubium)". ⭐ Record; no change. *Alt:* "The text names the author; …" (1 string, all works).
- **`/progress`**: item 198.
- **Index pages**: the label travels (item 202).
- **Landing blocks**: half-title (p. 605), the editors' verdict in Latin and English, the note sentence, for each work as rulings 162 § 2 and 173 word them; the *Oratio*'s verdict now includes its last clause (*omnino autem est incredibile …*), which the passes re-read on the Prolegomena plate while there: it stands on p. XIV as transcribed.

### 204. The regeneration chores and the build order before the one deploy — ⭐ **`index/authorities.tsv` is already current; run the chain once more after the apply phase**

The resume carries "authorities regeneration before the deploy" as owed. **It is done:** a fresh `build-authorities.py --slice all` is byte-identical to the tracked file (20,364 records; 66 Appendix rows; 443 for Luke XXII–XXIV). `index/citations.tsv` and the QA report are likewise byte-identical to fresh builds.

After the apply phase edits chunks (items 199, 200, 206, 208, 211, 216–220), the chain is run once, in this order, and its tracked outputs committed: `python3 tools/build-citations.py` → `python3 tools/build-authorities.py --slice all` → `(cd site && node scripts/build-content.mjs)` → `python3 tools/build-index-json.py` (now also writing `index/works.tsv`) → `(cd site && npm run build)`. The English-only edits proposed here cannot move a citation or authority record (those are read from the Latin and the La halves); a `cmp` after the run should show `citations.tsv` and `authorities.tsv` unchanged.

---

## REGISTER DECISIONS (items 205–215)

Pass 3e censused every row of the item-195 table over the eleven chunks. The table held; these are the places it did not reach, each with all its sites.

### 205. *exinanitio*: "emptying" / "wasting" — ⭐ **ratify the split by sense; one table row** (0 lines)

Seven sites, two chunks, never in one passage:
- `c2-v11-22` ¶ 22 (the divisio: *tertio,* exinanitionem, *ibi:* Cum deficerent) and ¶ 23 (*Cum deficerent,* exinanitione totius corporis): the starving children's bodies failing → "the wasting", "by the wasting of the whole body".
- `c3-v1-18` ¶ 1 (×4: *gratiam dominicae exinanitionis; Filii Dei exinanitionem; huius exinanitionis compendiosam declarationem; Exinanitio Christi*) and ¶ 5 (*Christi exinanitionem*): Phil. 2:7's *exinanivit* → "the emptying of Christ".
"Emptying" cannot be said of a starved body, nor "wasting" of the Incarnation. *Alt: "emptying" at all seven.* Cost: "by the emptying of the whole body" in ¶ 23. ⭐ Ratify. Row: *exinanitio* → "emptying" (Christ's, Phil. 2:7) · "wasting" (of a body).

### 206. *luctus* and *planctus* both "mourning" in `bon-orat` ¶ 5 — ⭐ ***planctus* → "laments" at this one site; ruling 175's *luctus* stands** (1 line)

¶ 5 (l. 98): *homo est aegrotus; Deus, medicus; vitia, languores; petitiones, planctus; dona, antidota* → "… *the petitions,* the mournings …"; four lines above it, in the same paragraph, the beatitude *luctus* is "mourning" (ruling 175: the beatitudes in the Douay's words at Matt. 5; so again ¶ 10 ×2). Both rows were followed, and the English cannot tell the virtue from the sick man's cries.
- *Alt: as built.* Cost: one English word for two Latin words set five clauses apart in one septenary.
- *Alt: move the beatitude to "grief".* Against ruling 175 and the Douay at Matt. 5:5.
⭐ `bon-orat.md` l. 98: "*the petitions,* the mournings" → "*the petitions,* the laments". The table's row (*planctus* "mourning", ruling 177) is a row of the *Expositio Threnorum*, where the word is the work's theme; ruling 175 gave the *Oratio* its own working register "for this one chunk". Notes (a) closed at apply.

### 207. The first petition, "Sanctified be thy name" — ⭐ **ratify; ruling 175's example list is read under its own first sentence** (0 lines)

Ruling 175's first sentence: "The prayer's text = the Douay at Matth. 6, 9–13, **adjusted to the Latin Quaracchi prints** (the standing lemma rule)." Its later parenthesis names "hallowed be thy name" among the wordings to be taken from Luke and the Breviloquium. The builder took "Sanctified", under procedure rule 1: ¶ 6 takes the word up (*Petitio, sanctificatio; Sanctificatur ergo, id est, in nobis firmatur, nomen tuum*) and p. 653 n. 2 leans on it. **Luke itself has both:** `bon-luc-c11-v1-4`, where the exposition takes the word up, reads "Sanctified be thy name" (6 times, with "hallowed" twice in the same chunk; ruling 65); `bon-luc-c1-v46-56` and `bon-brev-p5-c10`, where the prayer is only quoted, read "Hallowed". That is rule 2 and rule 1 each doing its work. ⭐ Ratify "Sanctified" in `bon-orat` (¶¶ 4, 6). The parenthesis in ruling 175 is amended in place at apply ("hallowed be thy name" struck, "(where the exposition takes up *sanctificetur*: "Sanctified", as Luke 11:2)" added, struck text kept visible).

### 208. *dissipare / dissipatio* "lay waste" — ⭐ **ratify the row; conform `c4` ¶ 13** (1 line)

30 Latin sites. "Lay waste / laid waste / laying waste" at 28: `c2-v1-10` ¶¶ 1, 7, 9, 10, 11, 14, 16, 17 (Lam. 2:5–8, the lemma *dissipavit* and its glosses; the builder's new row, (c)); `c2-v11-22` ¶ 35 (*totum illum populum temporaliter dissipavit*); `c3-v1-18` ¶ 17 (*clericorum vitam dissipari permittit*). Off the row:
- `c2-v11-22` ¶ 29, Isa. 3:12 *viam gressuum tuorum dissipant* → the Douay's "destroy the way of thy steps". A quoted verse nothing leans on (rule 2). ⭐ Stands.
- **`c4-v1-22` ¶ 13 (l. 158), *causa istius dissipationis vel devastationis Ecclesiae* → "this dissipation or devastation of the Church".** Listed in the builder's register paragraph (*dissipatio* "dissipation"), not offered as a gate item, and against the row chunks 5–7 built. "Dissipation" in English is squandering or dissoluteness, not ruin. ⭐ → "**this laying waste or devastation of the Church**".
Row for the table: *dissipare, dissipatio* → "to lay waste, laying waste"; the Douay's word inside a quoted verse.

### 209. *querimonia* "complaint", beside *conquestio* "complaint" — ⭐ **ratify the shared word** (0 lines)

*querimonia*: 5 sites. `c1-v12-22` ¶ 48 (*conclusive calamitatis querimoniam*), ¶ 50 ×2 (*suae desolationis querimoniam; audite, verba querimoniae*); `c2-v11-22` ¶ 22, ¶ 23 (*lugubrem querimoniam*, "the doleful complaint"). *conquestio / questio / conqueri*: 25 sites, all "complaint / complain". **The two never stand in one paragraph, and *querimonia* is never the rhetorical term** (*locus conquestionis* is always *conquestio*). Nothing in the Latin separates them. *Alt: "plaint" for* querimonia. Cost: an archaism for a distinction the author does not draw. ⭐ Ratify; row: *querimonia* "complaint" (shares the word with *conquestio*; report if they meet).

### 210. *deprecatio* "deprecation", *concessio* "concession", *more rhetorico* — ⭐ **ratify** (0 lines)

Six sites. `c1-v12-22` ¶ 50 (the Gloss: *« Deprecatio », quae est species concessionis, quae est color rhetoricus; unde Tullius: « Deprecatio est, in qua non defensio facti, sed ignoscendi postulatio* …) with p. 623 n. 1 (the editors point to Cicero, *Rhetor.* II c. 34); and once outside rhetoric, `c2-v11-22` ¶ 36 (*deprecationis huius opportunitatem*, the city's entreaty), also "deprecation". The terms are Cicero's *concessio* and its two parts, *purgatio* and *deprecatio* (*De inventione* II, 94 and 104, read for item 221: *Deprecatio est, in qua non defensio facti, sed ignoscendi postulatio continetur*). They are terms of art of the same class as *conquestio*, *indignatio*, *locus* (ruling 185, ratified as built); "prayer" or "entreaty" for *deprecatio* would lose the term in ¶ 50; at `c2-v11-22` ¶ 36 "deprecation" keeps its older English sense (a prayer to turn evil away), and one word for the one Latin word is worth that. ⭐ Ratify. Row: *deprecatio* "deprecation" · *concessio* "concession" (the rhetorical terms).

### 211. *furor* "fury"; *subvertere / subversio* in five English forms — ⭐ **ratify "fury"; bring *subversio* back to Luke's "overthrow"** (9 lines in 2 chunks)

***furor*:** 25 sites; "fury" at 23, in the lemma (a disclosed adjustment where the Douay has another word, e.g. Lam. 4:11) and in prose; the Douay's "rage" and "wrath" inside Ezech. 21:31 and Ezech. 7:19, quoted. One Latin word, one English word in the author's text. ⭐ Ratify. Row: *furor* "fury" (lemma and prose); *ira* "wrath / anger", *indignatio* "indignation" beside it.

***subvertere / subversio*:** 37 sites.
- "overthrow / overthrown" (12): prooem ¶ 4; `c1-v1-7` ¶¶ 2, 5, 20; `c1-v12-22` ¶¶ 42, 52; `c2-v11-22` ¶ 43 ×2; `c4` ¶ 6 (Lam. 4:6, the Douay), ¶ 17 (*nondum plene subversi*).
- "overturn" (7): `c1-v12-22` ¶¶ 54, 55 (Lam. 1:20 *Subversum est cor meum*, "My heart is overturned"; *subversio cordis*); `c3-v19-42` ¶¶ 35, 38 (*iustitiae subversio*, glossing Lam. 3:36 *ut perverteret*).
- the Douay at the lemma: Lam. 3:9 "turned upside down" (`c3-v1-18` ¶¶ 8, 10), Lam. 3:11 "turned aside" (¶¶ 12, 17). Two verses, two Douay verbs, disclosed. Stands.
- **"subversion" (12): `c2-v11-22` ¶ 34 (*pertrahendo ad subversionem et aeternam damnationem*); `c4-v1-22` ¶ 1 ×4 (*lamentatur hanc subversionem; subversionem insignium personarum; subversio sanctitatis; subversio honestatis*), ¶ 2, ¶ 10 ×2 (*subversionem Ecclesiae*), ¶ 11, ¶ 12 ×2, ¶ 17 (*secunda causa subversionis*).**

**The carried register has a word.** Luke's ruling 107 (carried by ruling 167): ""overthrow" stays *subversio* / *eversio*'s word". The first six Threni chunks follow it; the last builder and one site of chunk 6 do not. In `c4` ¶ 17 the two stand in one paragraph: "the second cause of the **subversion**" and, in the paragraph's next block, "not yet fully **overthrown**" for the same thing. And "the subversion of the Church" says in English that someone is undermining it; the Latin means its ruin.
- *Alt: ratify "subversion" as `c4`'s word.* Cost: a carried row broken without a reason, and the noun and its verb parted in ¶ 17.
⭐ **"overthrow" for the noun at the twelve sites** (English only): `bon-thren-c4-v1-22.md` ¶ 1 (3 lines, 4 sites), ¶ 2, ¶ 10, ¶ 11, ¶ 12, ¶ 17 (8 lines); `bon-thren-c2-v11-22.md` ¶ 34 (1 line). "Overturn" for the heart and for justice stands (a different image, and Lam. 1:20's lemma carries it). Row: *subvertere, subversio* → "to overthrow, overthrow" (Luke's ruling 107); "overturn" of the heart (Lam. 1:20) and of justice; the Douay at Lam. 3:9, 3:11.

### 212. The reports owed by rulings 183 and 186, and the rest of the table — ⭐ **ratify every row as built** (0 lines)

- ***moeror* beside *dolor*** (`c1-v12-22` ¶¶ 38–41; `c2-v11-22` ¶ 37): they meet, and stay apart: "dejection" / "sorrow". Inside Heb. 12:11 and Jer. 8:18 the Douay's "sorrow" and "mourneth" stand for *moeror / moerens*, quoted.
- ***moestitia* beside *tristitia*:** *moestitia* occurs twice, both in prooem ¶ 7, "sadness"; they do not meet outside the Prooemium (ratified, 186).
- ***fletus* / *ploratus*:** set side by side only inside Jer. 31:15 (`c1-v12-22` ¶ 41: "of lamentation, of weeping, and of mourning: Rachel weeping"), the Douay's; never in the author's prose. ***plorare* beside *lacrymari*** (`c2-v11-22` ¶¶ 36, 38): "weep" / "shed tears". ***dolere*** "grieve" (the verb; *dolor* "sorrow"): `c3-v1-18` ¶ 18, `bon-orat` ¶ 4. ***lacrymae*** "tears" at 55 of 56.
- Every other row (*gemitus*, *ululatus*, *lamentatio*, *desolatio*, *tribulatio*, *afflictio*, *amaritudo*, *hostis / adversarius / inimicus*, *quies / otium / vacatio*, *saltus*, *lugubris*, *captivatio* and its batch, *interpretatur*, *synagoga*, the four senses, *ad litteram*, *pietas*): on the row at every site read (passes 3e). `tr-vacare` stands at both chunks that have the word; `tr-pietas` at the first site in each of the four chunks where the piety is God's.
⭐ Ratify. The 183 / 186 reports are closed: no site sets the pairs against each other in the author's own prose.

### 213. Lemma departures from the Douay, and quotation boundaries (resume items 10, 11) — ⭐ **ratify as disclosed; not re-compared verse by verse** (0 lines)

Each chunk's Notes lists its own departures under procedure rules 1 and 2, with the word the exposition takes up. Read for this sheet, not re-derived against `DRC.json`: `c1-v8-11` (a) *Peccatum peccavit* in two English forms as Quaracchi prints two lemma forms; `c2-v1-10` (d) *luxit antemurale* "hath grieved" (the table's *lugere*); `c3-v19-42` (b) *repellere* "thrust away", (c) *qui dixit* "that hath said", (d) Luke 9:31 *excessum* "decease" (the Douay; Luke's ruling 67 scopes "transport" to the contemplative sense), (e) Isa. 42:3 "break"; `c3-v1-18` (c) "derided"; `c3-v43-66` (c); `c4` (b), (c) *lamia* kept; `c2-v11-22` (g) Ecclus. 31:1 on Quaracchi's sense; `c2-v1-10` (h) ¶ 3's *Ieremiae trigesimo nono* nearer 52:14, as printed; `c4` (f) the body's *Ecclesiasticus* for Eccle. 11:9, as printed. Each follows the rule it cites. ⭐ Ratify as a batch. **Limit, stated:** this gate did not repeat the register check's word-for-word Douay comparison (item 182, which found ten of 52 loci misdescribed in chunk 2) on the nine later chunks. Their builders had rule 2 in the brief and each says the comparison was made. If Wilson wants it run, it is a scripted job against `DRC.json`, on his word.

### 214. Letters and tags (rulings 166, 187) — ⭐ **ratify as built; `tr-alphabetum`'s parenthesis stays struck; ruling 166's letter list corrected in place** (0 chunk lines)

Census in passes 3d. Decisions:
- **Printed names against ruling 166's list.** The edition prints *Theth* (not *Teth*) at every site and *Tau* once (`c1-v12-22` ¶ 58) against *Thau* elsewhere; the English has the Douay's **Teth**, **Jod**, **Thau**. So ruling 166's "only *Iod* → "Jod" differs" is wrong by two. Ruling 187 struck the same claim from `tr-alphabetum` and left it for this gate to restore "if the letter census bears it out": **it does not; the parenthesis stays struck**, and ruling 166's sentence is amended in place at apply (*Theth* → Teth, *Iod* → Jod, *Tau* once → Thau).
- **`c3-v1-18` ¶ 19's italic *Vau.*** at a verse head (the print's, read at 2× by the builder): ⭐ keep italic (ruling 166: "transcribed in place as printed"). *Alt: bold it for uniformity* (1 edit per language).
- **Verse heads with no letter** (`c3-v1-18` ¶ 12; `c3-v43-66` ¶ 64) and **tags without the second point** (`c2-v11-22` ¶ 36; `c4` ¶¶ 5, 20): as printed. ⭐ Ratify; nothing supplied.
- ***Phe* before *Ain*** remarked by the author at Cap. II ¶ 34 as well as Cap. III ¶ 48: no note of ours. ⭐ Ratify.

### 215. The verse-quotation form (resume item 12) — ⭐ **ratify both as built, on one rule** (0 lines)

`c3-v19-42` ¶ 42's distich is a two-line `>` block with a hard break; `bon-orat` ¶ 10's Horace hexameter is one line set as its own paragraph. Luke has both (`>` blocks in four chunks; the ¶ 144 stanza). ⭐ **Rule: a single line of verse stands as its own paragraph; two or more lines take a `>` block with hard breaks.** The Horace line's English ("The envious man grows lean at another's rich possessions.") is ours and stays in the body, as the distich's does. *Alt: Latin alone in the English body with the English in a note.* Cost: the one untranslated sentence in the chunk.

---

## DEFECTS IN BUILT CHUNKS (items 216–218)

The builders' D-list is empty. These three were found by the passes.

### 216. `c3-v1-18` ¶ 10: a citation in the struck form — ⭐ **conform** (1 line)

`bon-thren-c3-v1-18.md` l. 146: *Ioannis sexto* → "in the sixth of John". Ruling 132 / 188 and procedure rule 4: "Book, the Nth chapter". ⭐ → "**in John, the sixth chapter**". The only chapter-ordinal out of form in the eleven (77 ordinal phrases listed; passes 3c).

### 217. A stray closing guillemet, handled two ways — ⭐ **Latin as printed at both; the English drops it at both** (1 line)

- `c1-v8-11` ¶ 35: Latin *In sanctuarium suum* », (as printed); English without the mark. Recorded by the builder.
- `c4-v1-22` ¶ 10 (l. 149): Latin *… zeli inordinati* »; (as printed); **English "… and of disordered zeal »;" reproduces it.** Recorded by the builder as "census 81 / 82 by design".
An unmatched quotation mark in the English reads as our typo; the Latin beside it preserves the print. ⭐ `bon-thren-c4-v1-22.md` l. 149, English: "the fire of evil example and of disordered zeal »; Job:" → "… disordered zeal; Job:". Notes (e) updated at apply (Latin 81 / 82, English 81 / 81). *Alt: keep it in both at c4 and restore it at c1-v8-11* (1 line the other way).

### 218. `[so printed]`, or not: the last five chunks left unmarked what the first five marked (resume item 14) — ⭐ **mark the three apparatus digit slips; leave the four word-level readings unmarked** (3 lines)

Chunks 2–6 mark a wrong digit in a note in the English: p. 614 n. 9 "[so printed: *614* for *613*]" (ratified, ruling 192), p. 617 n. 2 "Ps. 82:15 [so printed: *15* for *17*]", p. 619 nn. 3, 7, p. 624 n. 2. Chunks 9 and 11 met the same class and left it bare:
- **p. 645 n. 5** (`bon-thren-c3-v43-66.md` l. 241): *Ps. 101, 8; Ps. 101, 7. (de nycticorace)*. The body cites the pelican, then the night raven; both are Ps. 101:7 (v. 8 is the sparrow on the housetop). ⭐ En: "Ps. 101:8 [so printed: *8* for *7*]; Ps. 101:7 (of the night raven)".
- **p. 654 n. 15** (`bon-orat.md` l. 287): *Allegatur Matth. 6, 4.* The verse alleged is *Beati mites* (¶ 11), Matt. 5:4. ⭐ En: "Matt. 6:4 [so printed: *6* for *5*] is alleged."
- **p. 654 n. 8** (`bon-orat.md` l. 259): *Innocent., loc. cit. n. 23.* Every other of the nineteen Innocent notes has *c.*; Innocent's Book V has chapters, not numbers. ⭐ En: "n. 23 [so printed: *n.* for *c.*]".
Latin as printed at all three. The two digit marks also stop the citation resolver from binding the notes to the wrong verse (J-list, item 227).

**Left unmarked, as built** (ruling 36's class, or a judgement about sense that is not ours to print): `c4` ¶ 1 *excitatationem* (a doubled syllable at a line break, `c4` (d)); `bon-orat` ¶ 3 the Gloss's *ad spiritualem mansuetudinem, in qua habitat* ("meekness" as printed; *mansionem* is likely meant, but that is a conjecture about the Gloss's text and the editors print no note); `c2-v1-10` (g) *sicut mater a filia*; `c2-v1-10` ¶ 3's *Ieremiae trigesimo nono*; `c4` (f) the body's *Ecclesiasticus* for Eccle. 11:9. ⭐ No mark; each stays in its chunk's "Readings as printed".

---

## PLATE RE-READS, DONE FOR THIS SHEET (items 219–222)

Method and readings are in the passes draft, pass 4.

### 219. p. 633 n. 9: the damaged digit — ⭐ ***n. 32* stands; the Notes say the plate does not decide** (0 rendered lines)

Read at 4× on the 300 dpi plate: *3▯. sumta est ex Hugone a S. Vict.* The second digit's lower half did not print. What survives (an upper arc, open to the left, turning down to mid-height) fits **2 or 3** and nothing else. **The plate cannot settle it.** Sense does: the anchor stands in ¶ 31, *haec expositio et quae sequitur n. 3▯* points to what follows, and ¶ 32 is the *Moraliter* of the same verse, while ¶ 33 begins v. 16.
- *Alt: a second live `[?]`.* Ruling 59 kept one for p. 122 n. 11 because nothing but a second copy could settle a siglum. Here the context nearly settles it; a `[?]` would overstate the doubt.
- *Alt: "n. 32 [second digit damaged in the print]" in the English.* Honest and cheap; adds a bracket a reader gains little from.
⭐ Keep *n. 32* in both halves, unmarked. `c2-v11-22` Notes (b) is rewritten at apply to say: second digit damaged; 2 or 3 on the plate; read 32 on sense; a second copy of Tom. VII would confirm.

### 220. p. 608 n. 7: *A C* — ⭐ **a slip in the print; mark it in the English** (1 line)

The plate reads *ubi A C Gaudete in ea pro gaudete cum ea*, both letters certain. **Prolegomena p. XIV, § 5 (plate): *Duobus tantum codicibus uti licuit, Parisiensi et Pragensi*; *Sign. litt. A* (Paris, BN 14260), *Sign. litt. B* (Prague, Metropolitan Library, A. CVIII).** The sigla table agrees: A and B only. **There is no codex C for this work.** The builder left it unmarked "because the edition's third witness is not excluded on the evidence read" (ruling 192 ratified that pending this plate). It is now excluded.
- *Alt: leave unmarked.* Cost: a reader who checks the Prolegomena finds a siglum that does not exist and no word from us.
⭐ `bon-thren-prooem.md` l. 191, English: "where A C have *Gaudete in ea*" → "where A C [so printed: the work is edited from two codices, A and B] have *Gaudete in ea*". Latin as printed. The bracket states the fact and does not guess the correction (*A B* is likely; *A* alone is possible). Notes (c) and the "Codex sigla" line updated at apply.

### 221. The editors' three Cicero pointers (p. 617 n. 11; p. 623 nn. 1, 8) — ⭐ **record: all three sound; no line changes**

Read against *De inventione* (passes, pass 4 no. 3). p. 617 n. 11's two quotations are Cicero's first place of *indignatio* (I, 101) and fourteenth of *conquestio* (I, 109). p. 623 n. 8: the body's *quintus locus conquestionis … ut iudex ad misericordiam inflectatur* answers Cicero's fifth of *conquestio* (I, 107), so the editors' *quintus* against the codices' *decimus quartus* is right, and their fourth place is quoted exactly. p. 623 n. 1's *II. Rhetor. c. 34* is the chapter of *deprecatio* (II, 104). The chapter numerals (*c. 54*, *c. 55*, *c. 34*) were not checked against a chapter-numbered edition; the section numbers fall where those chapters fall. `c1-v8-11` (e) and `c1-v12-22` (f) closed at apply. The one site where the Appendix's text and Cicero part is item 200.

### 222. Marginalia re-reads (resume list C) — ⭐ **not done; not needed for the close**

*Trimiter.* 637L; *[V]ox Christi.* 641L; 644R's three edge-completed marginalia; 652R's two clipped at the binding (*Sancti di[-]cuntur cael[i]*; *Tractatu[s] dividitur i[n] 2 membra.*). Marginalia live only in the Notes' lists (standing convention; exported as `working_notes` after item 201), each already recorded as printed or as completed with the completion shown. No rendered line depends on them. ⭐ Close without a re-read; if Wilson wants them, they are seven crops, and the plates must then outlive item 228.

---

## RATIFICATION BATCHES (items 223–225; 0 lines each)

### 223. Words offered by the builders (resume item 15) — ⭐ **ratify as built**

`c2-v1-10` (e) *feriatio* "keeping holiday", (f) *intelligentia* "intelligence" at a cost (the *septem donis* ruling, carried); `c3-v19-42` (k) Latin glossed inside the English body at ¶¶ 23, 25 (where the author's point is the Latin word); `c3-v43-66` (e) *contuitus* "contuition" in a clause the editors call corrupt (the *scientia Christi* ruling 3's family), (i) the Douay's birds (pelican, night raven, heron, sparrow); `c4` (g) the religious' *pietas* "piety" without `tr-pietas` (the note is for God's piety, Luke's ruling 12), (i) *lamia*, *haereticelli*, *struthio*, *crocus*, *voluptuose*, *egestiones terrae*, *anthropathos*, *Nazaraei* "the Nazarites" (and *subversio*, which item 211 takes); `bon-orat` (h) *gratificatio* "gratification", *irritatio* "provocation", *saturitas* "fullness", *filiatio Dei* "the sonship of God", *inanis gloria* "vainglory", *nominaliter / adverbialiter / verbaliter*, *antidota* "antidotes", *languores* "sicknesses", *sanitates* "healings"; the septenaries of ¶ 5 on the corpus's built names (ruling 175). None meets a contrary row. ⭐ Ratify, less items 206, 208, 211.

### 224. The Monitum, the Oratio's marginalia, the registry (resume item 16) — ⭐ **Monitum stays in its note; marginalia as printed; registry ratified**

- **p. 625 n. 5, the editors' *Monitum*** (after Cap. I they stop recording the Vatican edition's variants): it stands in full in `c2-v1-10`'s apparatus, in both languages, at the place the editors put it. *Alt: repeat it on the landing page.* Cost: an editorial note about apparatus policy promoted above the editors' own verdict on authorship. ⭐ Leave it where it is printed.
- **`bon-orat` (f):** the marginalia of ¶¶ 11–12 assign *praesentia* / *futura* to the sixth and seventh petitions the other way from ¶ 4's body. As printed, in the Marginalia list. ⭐ Record.
- **`bon-orat` (i), the registry choices:** item 203. ⭐ Ratify.

### 225. Quaracchi slips transcribed as printed (resume list D) — ⭐ **ratify; three gain a mark by item 218**

p. 645 n. 5, p. 654 nn. 8, 15: item 218. `c3-v1-18` (h): p. 640 nn. 1, 10 give loci that belong to a neighbouring verse, as printed, disclosed. `c3-v1-18` (g): p. 640 n. 8's cross-reference to the Corrigenda addendum falls in `c3-v1-18`, not in chunk 8 as ruling 169's sheet had it; the Corrigenda itself is applied where it belongs (p. 624 n. 9). ⭐ Ratify; ruling 169's sheet sentence corrected in place at apply.

---

## RECORDS (item 226; no text effect)

### 226. Records, and corrections to the builders' docket — ⭐ **record in the gate file**

1. **The one live `[?]`** is still Luke's p. 122 n. 11 (ruling 152). The Appendix adds none (item 219 recommends against a second).
2. **Denominators at the Appendix close (pass 2):** 11 chunks; 223 numbered paragraphs; **500 apparatus entries**; 12 translator's notes (14 after items 199, 200); 7 `[so printed]` (11 after items 218, 220); 12 runovers, all gutter; Corrigenda 17 of 17. Volume: 143 chunks, 7,913 entries, 335 runovers (292 / 43), build 2,460 / 2,460, 3,285 static pages.
3. **The resume is wrong or short in four places:** (a) "authorities regeneration before the deploy" is already done (item 204); (b) the DEPLOY BLOCKERS list has no `/progress` item (198); (c) list A has no *subversio* conform and no `c4` ¶ 13 (208, 211; it lists "*subversio* "subversion"" for ratification only); (d) blocker (3) names the field `attribution_note`; the Open Corpus plan's schema has `author_note` (197).
4. **`export/README.md` is generated**, so ruling 194's "one line in `export/README.md`" is a line in `build-export.mjs`'s template (202).
5. **Unpushed:** 28 commits on `master` ahead of `origin/master` before this sheet's commit.
6. **Not run in this phase:** `build-export.mjs`, `build-siblings.mjs`, `pagefind`, `vercel build`; a reader fleet; a verse-by-verse Douay comparison (item 213).

---

## TOOL ITEMS (item 227; QUEUED, NOT RUN)

### 227. Fold the Appendix's sites into the ONE tool job J-1..J-12 + T-h (rulings 76, 92, 104, 129, 157) — ⭐ **queue; run after the gate on Wilson's word, report → fix → report; not a precondition of the close or the deploy**

From the eleven chunks' Notes (resume list E), verified to exist as classes in the citation build (anaphora unresolved +31 over p. 604):
- **Bare `Cap. N, M.` notes** in every Threni chunk (the book is the one the body names) and **bare `Vers. N`** notes (`c2-v1-10`, `c3-v1-18`, 16 in `bon-orat`): the resolver has no book.
- **In-work `supra pag. / n.` cross-references** (each chunk lists its own) → T5.
- **`Libr. cit.` / `In hunc locum.`** → Rabanus *in Threnos*; the Gloss *apud Lyranum*, Paschasius, Hugh of St. Cher: authority edges.
- **`bon-orat`'s 18 `Innocent., loc. cit.`** → *De sacro altaris mysterio* V (17 are in the unresolved-anaphora table now: the builder does not read p. 652 n. 1's *V. de s. Altaris mysterio* as a title).
- p. 654 n. 4 `supra pag. 281, nota 1` → `fn-p281-1`; p. 654 nn. 6–7 → `bon-luc-c11-v1-4` ¶¶ 24, 13; p. 653 n. 10 `supra nota 3`.
- p. 654 n. 15's *Matth. 6, 4* binds to the wrong verse until annotated (item 218 supplies the mark; the tool's r.57 C2 list takes the entry).
- **T-h** (from ruling 157): the validator's two new checks would have passed all eleven (no hyphen-broken line; no `tr-` definition naming a ruling or a chunk id).

---

## PLATES (item 228)

### 228. Pass 4, plate cleanup — ⭐ **delete pp. 605–657 after the gate closes; Wilson's own OK; nothing deleted now**

On disk: `raw/vision/vol7/p-605.png … p-657.png`, **53 files, 201 MB**, all 300 dpi, gitignored, regenerable (`python3.11 tools/extract-pages.py --volume vol7 --pages N --dpi 300`; `pdf = printed + 26`). Every owed read is done (items 219–221) unless item 222's marginalia are wanted. **The deletion is a hard stop:** `rm raw/vision/vol7/p-6{05..57}.png` on Wilson's word (zsh: write it as a loop or check the brace expansion against `ls` first). Still owed from ruling 158, separately: pp. 88–471 (384 files, 1.4 GB). `p-858.png` (the Corrigenda) can go with either.

---

## WHAT CLOSING VOL VII'S TEXT MEANS (item 229)

### 229. The close, the one deploy, and what comes next — ⭐ **close on the record; then the code commit; then push and the ONE deploy, each on Wilson's own OK; then Vol VIII opens with a scouting sheet, not a chunk**

**The record.** With this gate the *Expositio Threnorum* and the *Expositio Orationis Dominicae* are closed, and **Tome VII is translated entire, pp. 3–655**: the *Commentarius in Evangelium S. Lucae* (132 chunks) and the Appendix's two works (11 chunks), 143 chunks, 7,913 apparatus entries, one live `[?]`, rulings 1–229.

**Order of work after "approve all" (phase 2, the apply):**
1. The chunk edits (§ WHAT "APPROVE ALL" DOES), the Notes brought into line, the three ruling sentences amended in place (166, 169's sheet, 175), the gate file, the binding summary in `vol7-pilot-setup.md`. One commit.
2. **The ONE code commit** (rulings 170, 181): items 196, 197, 198, 201, 202. `build-progress.mjs` gets `complete: true` here, not before.
3. The chain of item 204, `npm run build`, and the checks of item 197. Wilson looks at `/threnos`, one chunk page, `/oratio-dominica/text`, `/tome/7`, `/progress` in his own browser (the status line on a rendered page is still his owed look, ruling 181).
4. **`git push origin master`**: a protected action, his own OK. This repo's deploy is by CLI (`npx vercel build --prod`, then `npx vercel deploy --prebuilt --prod --archive=tgz`, per the Open Corpus plan's note on this site), and the resume records work "built and pushed earlier, never deployed", so the push does not itself deploy; **the deploy is a second, separate OK**, once, and is checked by served content, not re-run.
5. After the deploy: the bulk export to R2 if wanted (a separate outward-facing act); plates (item 228); the J-list (item 227).

**What is next in the corpus.** `CLAUDE.md` and the resume name no work after the Appendix; the registry's last book is 21. `site/scripts/build-progress.mjs` measures **Tome VIII at 676 pp. (body from p. 3), Tome IX at 729, Tome X at 277 (not counted)**; none has a chunk, a raw text check or a work map in the repo. By the standing rule ("each remaining genre gets ONE mini-pilot before its grind"; "No Appendix chunk before its sheet is ruled"), **the next step is a Vol VIII setup-and-scouting session**: the volume's own index read, its works and page ranges tabled, book ids from 22, the genre question per work, which rulings carry. That is a planning session ending in a written sheet, and it starts only on Wilson's word. Nothing in this gate decides it.

---

## WHAT "APPROVE ALL" DOES

**Chunk lines (English only; Latin untouched everywhere): 22 lines in 7 chunks, + 2 new `tr-` definitions.**

| chunk | item | change | lines |
|---|---|---|---|
| `bon-thren-prooem` | 220 | p. 608 n. 7 En: "A C" → "A C [so printed: the work is edited from two codices, A and B]" | 1 |
| `bon-thren-c1-v1-7` | 200 | ¶ 8 En: anchor `[^tr-condignatio]` after "the condignity"; new def `tr-condignatio` | 1 + def |
| `bon-thren-c2-v11-22` | 199 | ¶¶ 22, 24 (2 strings, 1 line), 26, 27 (2 strings, 1 line), 28: lemma "contrition" → "crushing", "contrite" → "crushed"; anchor + new def `tr-contritio` | 5 + def |
| `bon-thren-c2-v11-22` | 211 | ¶ 34 "subversion" → "overthrow" | 1 |
| `bon-thren-c3-v1-18` | 216 | ¶ 10 "in the sixth of John" → "in John, the sixth chapter" | 1 |
| `bon-thren-c3-v43-66` | 218 | p. 645 n. 5 En: "Ps. 101:8 [so printed: *8* for *7*]" | 1 |
| `bon-thren-c4-v1-22` | 208 | ¶ 13 "this dissipation or devastation" → "this laying waste or devastation" | 1 |
| `bon-thren-c4-v1-22` | 211 | ¶¶ 1 (ll. 116, 118, 120), 2 (l. 122), 10 (l. 149), 11 (l. 151), 12 (l. 154), 17 (l. 168): "subversion" → "overthrow" (11 sites) | 8 |
| `bon-thren-c4-v1-22` | 217 | ¶ 10 En (l. 149, the same line as above; not counted twice): the stray » after "disordered zeal" removed | 0 |
| `bon-orat` | 206 | ¶ 5 "the mournings" → "the laments" | 1 |
| `bon-orat` | 218 | p. 654 n. 8 En "[so printed: *n.* for *c.*]"; p. 654 n. 15 En "[so printed: *6* for *5*]" | 2 |

Untouched: `bon-thren-c1-v8-11`, `-c1-v12-22`, `-c2-v1-10`, `-c3-v19-42` (rendered text). **All eleven `## Notes`** are brought into line (gate items marked closed with their ruling numbers; `c2-v11-22` (b) and prooem (c) rewritten per items 219, 220; counts of `tr-` and `[so printed]` updated in the Notes and in `transcription_status` of the seven edited chunks).

**Ratified with no line:** items 203, 205, 207, 209, 210, 212, 213, 214, 215, 219, 221–225; the register table gains rows for *contritio*, *exinanitio*, *dissipare*, *querimonia*, *deprecatio / concessio*, *furor*, *subvertere*.

**Ruling text amended in place (struck text kept visible):** ruling 166's letter list (item 214); ruling 175's parenthesis on "hallowed" (item 207); ruling 169's sheet sentence on p. 640 n. 8 (item 225). Rulings 196–229 written as a binding summary at the end of `manual-review/vol7-pilot-setup.md`; the gate record as `manual-review/vol7-appendix-p655-gate.md`.

**Site code and tools: ONE commit, five files changed, one file new.**

| file | item | current | proposed |
|---|---|---|---|
| `site/src/components/chunk-view.tsx` l. 57 | 197 | `author: { "@type": "Person", name: "St. Bonaventure" },` | for `dubium`: no `author`, `disambiguatingDescription: "Printed in the Appendix of Tome VII of the Quaracchi Opera Omnia of St. Bonaventure as at the least doubtful (saltem dubium)."`; otherwise as now |
| `site/src/components/chunk-view.tsx` ll. 140–141, 148 | 196 | "(printed among the works of St. Bonaventure, Appendix, *saltem dubium*), {unit}, in *Opera Omnia* (Quaracchi, 1895), tom. VII, pp. …" | "(at the least doubtful, *saltem dubium*)[, {unit} unless the work is one chunk], in S. Bonaventurae *Opera Omnia* (Quaracchi, 1895), tom. VII, Appendix, pp. …" |
| `site/scripts/lib/reading-layer.mjs` ll. 13, 64, 79, 96 | 197, 201 | `author: AUTHOR`; `translators_notes: q.notes`; `` `by ${record.author}` `` | `author: null` + `author_note` + `attribution: "dubium"` for a `dubium` work; `working_notes: q.notes`; the note in place of the "by" line |
| `site/scripts/build-export.mjs` l. 53 and the README template | 197, 201, 202 | `` `by ${r.author}` ``; README scope "Books I-IV … plus Volume V" | the note in place of the "by" line; README: scope corrected, the `working_notes` sentence, the `index/works.tsv` / `author_note` sentence |
| `site/scripts/build-progress.mjs` ll. 195–197 (+ the row mapper) | 198 | `VOL7_WORKS` = `lucam`, `complete: false` | `lucam` `complete: true`; `threnos` 607–651 and `oratio-dominica` 652–655, `complete: true`, `attribution: "dubium"` |
| `site/src/app/progress/page.tsx` ll. 17, 315–328 | 198 | work row: title, count, "· Complete" | + " · Appendix, at the least doubtful (saltem dubium)" on a `dubium` row |
| `tools/build-index-json.py` | 202 | writes the site's index JSON only | also writes `index/works.tsv` (21 rows; two `dubium`) |
| `index/works.tsv` (new, tracked) | 202 | absent | `id_prefix	slug	book	tome	title	attribution` |

**Not done by "approve all" (each needs its own word):** the push; the ONE deploy; the plate deletion (item 228); the J-list run (item 227); a Douay re-comparison of the nine later chunks (item 213); the optional clause on `/progress` (item 198); any export upload; opening Vol VIII (item 229).
