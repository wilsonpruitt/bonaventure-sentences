# Vol IX (Sermones): pilot setup (opened 2026-12-22, Opus)

Labels: **PLATE** (read on the archive's page image), **TEXT LAYER** (measured on OCR), **PREDICTION**.
Ruling numbers restart at 1 in this file. **RULED** = decided by Wilson. Anything not so marked is an execution choice made here. A new question for him is marked **PROPOSED**.
Scout: `vol9-scout-report.md`, `vol9-scout-sermons.tsv` (462 rows).

## 1. Source and tools

- `raw/doctorisseraphic09bona.pdf` (89,131,997 bytes, 790 pp., gitignored) and `raw/doctorisseraphic09bona_djvu.txt`, archive.org item `doctorisseraphic09bona`.
- **Offset: PDF page = printed + 28; archive leaf (`page/n<leaf>.jpg`) = printed + 27.** One value for the volume: the text layer's folios agree on 373 pages, in every 50-page band from p. 10 to p. 744 (TEXT LAYER).
- Pages are 2243 x 3348 px. Two columns, printed centre rule, rubrics in the outer margins, notes numbered afresh on each page.
- Wired: `tools/extract-pages.py --volume vol9`, `tools/colcrop.py vol9`, and the new `tools/fetch-leaves.py`.

### READ THE ARCHIVE'S PAGE IMAGE, NOT THE PDF

The archive.org PDF is MRC-compressed. Its text is a one-bit JBIG2 mask that drops hairlines, so a sound letter can look broken or turn into another letter. The page JPEG at `https://archive.org/download/<item>/page/n<leaf>.jpg` has the same pixel size and keeps the strokes. On p. 32 the "faint italic" that is broken in the PDF is complete in the JPEG (PLATE, same crop side by side).

**This reaches back into Vol VIII, which was read from the PDF.** Three forms that `vol8/bon-sand.md` carries as "worn type, so printed" (ruling 478) were compared in both images: p. 389 `gloriosnm`, p. 389 `intellectnm` (first site), p. 390 `nnctio`. **All three are PDF artefacts: the page prints *gloriosum*, *intellectum*, *unctio*.** Three of three. Nothing in Vol VIII was changed; see PROPOSED ruling 3.

- Read with `python3.11 tools/fetch-leaves.py vol9 <pages> --tiles` (four tiles a page at about 0.92x of a 500-dpi image; each fits the viewer unshrunk) and `--box x0,y0,x1,y1 --scale 3` for a doubtful spot. The tool refuses a crop the viewer would shrink.
- Folios also read on the image at pp. 30-34, 100, 402, 563, 699, 731: all agree with the offset (PLATE).

## 2. Rulings

### Verification standard (replaces standard A for Vol IX; Wilson, 2026-12-22: "targeted")

1. **The Latin starts from the text layer and is read once against the archive page image, at reading size.** On that image check every note and anchor, digit, reference, page and column break, rubric, italic boundary and doubtful word; enlarge 3x only what is still doubtful. No line-by-line 4x sweep, no second full visual pass.
2. **Worn type.** *Correct a letter without comment only when the archive page image (never the PDF) shows worn, faint or broken type, only one Latin word is possible, and no number, proper name, Scripture or authority reference, or negation is involved. Anything else gets `[?]` in the text and a line in Notes.* A letter that is sharply printed but wrong is a **slip**: it stays as printed in the Latin, the English translates the intended word, and Notes records it "(so printed)". This replaces Vol VIII rulings 478/496/501/607/628/670 for Vol IX: a worn letter is no longer transcribed as another letter.
3. **RULED (Wilson, 2026-12-22): PRICE the recheck only; the coordinator does it. No Vol IX agent touches vol8.** Vol VIII carries several hundred "worn, so printed" forms (399 restored in Opusc. XXIII alone, 110 in XVI: rulings 501, 670), read from the PDF. The three tested are PDF damage, not the printer's. *Recommendation:* a cheap scripted pass that lists every such form from the Vol VIII Notes, crops each site from the archive image, and restores the sound word where the page prints it. Price it first; it is not part of Vol IX.

### Chunks, ids, addresses

4. **RULED (Wilson, 2026-12-22, as recommended): one file per sermon; the liturgical day is the unit of WORK, not of the file.** An agent is given a day (or half a large day, or several small ones: the scout's 120-125 parcels stand) and writes one file per sermon. *Why not one file per day:* a sermon has its own thema, preacher's headnote, audience, manuscript and page span, and one frontmatter block cannot hold several; the Scripture index then points at the sermon and not at a day of 22 sermons; Vol V's sermons are already one file each; and each address is permanent from the first build. *Cost of the choice:* about 426 short files, some of them 200 words; the overhead is a frontmatter block and three or four lines of Notes.
   - A sermon's **Prothema, Collatio, Continuatio, Schema** stay in its file, each under its own heading (`### Collatio.`, `### Schema.`). If the whole passes about 6,500 Latin words, split at the Collatio into `-a` / `-b` with `section: 1 / 2`. No single sermon is that long (largest 5.5K).
   - The two standalone Prothemata of *de Diversis* are files of their own.
5. **RULED (Wilson, 2026-12-22, as recommended): four works in Tome IX, as the edition divides it**, each with its landing page; the liturgical day is the `division`.

   | Work (slug) | Id prefix | Book id | English title |
   |---|---|---|---|
   | `sermones-de-tempore` (registered) | `bon-stemp-` | 53 | Sermons for the Seasons |
   | `sermones-de-sanctis` | `bon-ssanct-` | 54 | Sermons on the Saints |
   | `sermones-de-beata-virgine` | `bon-sbmv-` | 55 | Sermons on the Blessed Virgin Mary |
   | `sermones-de-diversis` | `bon-sdiv-` | 56 | Sermons on Various Occasions |

   `bon-serm-` (Vol V) and `bon-sermo-` (Vol VIII) are taken. The *Ars concionandi* (pp. 8-21) would be a fifth work, `ars-concionandi`, `bon-ars-`, 57 (ruling 14).
6. **Id = prefix + day slug + `-s<N>`**: `bon-stemp-adventus-1-s5`, address `/sermones-de-tempore/adventus-1-s5`. A day with one unnumbered sermon takes no suffix (`bon-stemp-septuagesima`). Day slugs are Latin (SITE-PLAN Q1). **All 96 days are fixed in `site/scripts/lib/sermon-days.json`** (division number, slug, Latin and English name, calendar date for saints, pages); no agent invents one. The build fails if id, division and `liturgical_day` disagree. The names come from the volume's index; check each against the body heading when the day is built.
7. **Pilot chunk A needs no folding in.** Its four files are the permanent ones; Sermones I-IV and IX-XXII of the same Sunday are added beside them.

### Frontmatter

8. Beyond the usual fields: `liturgical_day` (Latin, as in the day table) · `sermo` (number in the day; omit if unnumbered) · `thema_ref` in the Scripture index's keys (`"Isai 2:3"`, `"Eccli 2:20"`; the build rejects an unknown key; a prothema's verse goes in `prothema_ref`) · `title_la` / `title_en` = the opening words of the thema with `title_is_incipit: true` (the full verse is in the body, so it is not repeated in the frontmatter) · `place` / `audience`, English, only what the headnote says · `codex` = siglum, library, folio · `form: schema` when the editors say the text is a scribe's outline. **The calendar date is not repeated in the file**; it lives in the day table.

### Text

9. **Headnote** (the small-type heading, *Sermo fratris Bonaventurae Parisius ...*): in the body in both languages, as a `>` block under the sermon heading, because notes are anchored inside it (p. 32 n. 9). "Brother Bonaventure"; *Fratres* "the Friars"; *domus Praedicatorum* "the house of the Preachers".
10. **Notes.** Labels carry the page (`[^p32-8]`), so sermons that share a page share its register without collision. A note belongs to the sermon where its marker stands; the file's Notes section says which numbers of a shared page it owns, and `check-vol5-apparatus.py --volume vol9` proves that each page's numbers are owned once.
    - *Ex eodem codice* is meaningless on a sermon's own page, so its English marker is followed by the standard note `tr-codex` (wording in `bon-stemp-adventus-1-s5`). Print addresses stay as printed: `Vers. 3.` in both languages, `Cap.` "Chap.", `seq.` "f.".
    - The intro line "The numbered footnotes below ..." is omitted, as in Vol VII.
11. **RULED (Wilson, 2026-12-22, as recommended): marginal rubrics** (*Divisio, Pars I, Tria necessaria*) go in the Notes with an English gloss, not in the body, as in every volume. They are the editors', and the body prints its own `I. II. III.` at the parts. *Cost:* Notes are not shown on the site, so the rubrics are invisible to readers. *Alternative:* show them later as an outline above a sermon; the data will be there.
12. **Notes section: about five lines** (boundaries and note ownership, rubrics, anything as printed or doubtful). No gutter figures, block splits or essays.
13. **English register.**
    - Scripture: Douay adjusted to the Latin printed. Where the sermon hangs on a word that returns in verse after verse, keep one English word for it even against the Douay (VI: *praeparare* / *paratus* "prepare", "prepared"; VIII: *fons* "fountain", *urna* "urn"; V: *claritas* "brightness", because the head is *splendorum*).
    - Chapter references: "Isaias, the second chapter" (Vol VI ruling 98); *Psalmus* "the Psalm"; Douay names.
    - *ibi:* "where he says:". *nota, quod* "note that". *id est* "that is". *scilicet* "namely".
    - Divisions: keep the parallel syntax and the order of the members. The Latin rhymes them (*veneratores, cultores, zelatores ...*); let English echo it when a literal word allows, never at the cost of the sense. Plural abstracts may go singular (*sanctitatum* "holiness").
    - The long *Quasi / Per ... ; et hoc ad designandum* chains keep their dashes and semicolons. They are lists; do not break them into paragraphs.
    - Address to the hearers (*carissimi, fratres*): "dearly beloved", "brothers". None occurs in chunk A.
    - *lumen* "lumen", *lux* "light" (**RULED (Wilson, 2026-12-22, as recommended)**: keep the standing rule here too, one short `tr-lumen` note per sermon. A sermon is where "lumens of spiritual virtues" will jar most, but "lumen" can be changed to "light" by script later and the reverse cannot.)
    - Set in chunk A: *honestas* decency, *munditia* cleanness, *pietas* piety, *utilitas* benefit, *desiderativus* longed-for, *adventus* advent (never "coming": the season and the event are one word), *Religio* the religious life, *insinuare* intimate, *celebritas* renown, *specula* mirrors, *superbenedictus* superblessed.
14. **RULED (Wilson, 2026-12-22, as recommended): scope of pp. 3-21.** The *Introductio* (pp. 3-7) is the Quaracchi editors' own essay, not Bonaventure's (TEXT LAYER, p. 3): leave it out, as the Prolegomena always are. The *Ars concionandi* (pp. 8-21, about 13K words) is a text with its own Prooemium: include it, last, after its attribution is read in the Introductio and Prolegomena.
15. **RULED (Wilson, 2026-12-22, as recommended): schemata are translated in full**, like everything else, never summarised or merged with the full sermon. Chunk C tests this.

### The editors' own statements that govern the volume

- **p. 29 n. 11 (PLATE):** from Sermo III of Advent I on, the editors replace spurious sermons of the Vatican edition with *aliorum sermonum schemata, plerumque pro! nimis brevia*, from codex A (Milan, Ambrosiana), whose scribe shortened them. Many also stand in Paris B, "sometimes in a more diffuse form".
- **Corrigenda et addenda, p. 753 (archive leaf 780; PLATE, read once at 0.74x: enlarge a row's digits when you apply it).** Applied in the text or note, with a `tr-corrigenda-p<N>` note, as in Vol VIII. **None touches pp. 30-34**; p. 543 falls in pilot chunk B.
  - p. 4 col. II l. 10, after *de Corpore Christi* add: *Immo testimonio 4 codicum nunc nobis constat, illos 53 sermones de Tempore, quos genuinos probavimus, ab ipso Bonaventura scriptos et collectos fuisse; cfr. Prolegomena, cap. I. n. 1. et cap. II. n. 1. Alii etiam pauci sermones in hoc tomo contenti ita bene compositi sunt, ut ab ipso auctore saltem correcti esse videantur.*
  - p. 8, before n. 4, text: *in eodem* → *in quarto* · p. 67 n. 12 l. 1: *Parisiensi R* → *Parisiensi B* · p. 68 n. 10 l. 2: *in R* → *in B* · p. 74 col. I l. 6: *viam Domino* → *viam Domini*
  - p. 77 n. 3 l. 2: *in R* → *in B fol. 178*; and the note belongs to Sermo III · p. 79 n. 3 l. 2: *U (n. VI. E. 1017.)* → *aa (47. I. II.)* · p. 85 n. 2: *Vers. 6.* → *Psalm. 20, 6.* · p. 85 n. 4: *Psalm. 20, 6.* → *Vers. 1.* · p. 88: *Pars I.* wrongly set against col. II
  - p. 93 n. 10 l. 3: *25595.* → *23595.* · p. 116 n. 12: read *Vers. 9.* · p. 138 n. 9, replace with: *Libr. I. Homil. in Evang. homil. 7. n. 4.* · p. 151 n. 4 l. 6: *n. 476.* → *n. 14761.*, and delete *Bonaventurae inscribitur in cod. Parisiensi 1650. fol. 226 r.* · p. 174 n. 4: delete *et Parisiensi R* etc.
  - p. 255 n. 2 l. 2: *pag. XXI.* → *pag. XXXI.* · p. 285 n. 8, add: *De philosopho infra citato cfr. Diogen. Laert., de Vitis philosoph., Aristipp. lib. 2.* · p. 336 col. II near the end, rubric: *Divisio* → *Introductio*
  - p. 472 n. 9 l. 1: *n. 1263.* → *n. 1265.* · p. 517 n. 9 l. 1: after *Trecensi* add *n. 1464.* · p. 519 n. 4, add: *Eundem sermonem Echard O. P., Scriptores O. P. pag. 269 c. I., attribuit S. Bonaventurae et exscribit additamenta in fine sermonis.* · p. 525 n. 7 l. 2: « Sequens locus Augustini verbotenus non invenitur » → « Locus Augustini habetur II. Soliloq. c. 1. n. 1. »
  - p. 534 n. 1 l. 1: *n. 16464.* → *n. 1464.* · p. 543 n. 5 l. 5: *438.* → *8438.* · p. 578 n. 10: *Epist. 117. (alias 55.)* → *Epist. 118. (alias 56.)* · p. 590 n. 7 l. 3: *n. 22595.* → *n. 23595.*

- **Manuscript sigla** (*Tabula codicum*, pp. XXIII-XXIV, archive leaves 26-27; PLATE). Use the English names in `codex:` and in `tr-codex`. A Milan, Ambrosiana, A. 11 · B Paris, BnF 14595 · C Florence, Laurentian, Plut. XXXIV sin. 2 · D Brunswick (*Brunopolitanus*; the identification is mine), City 54 · E Erlangen, University 566 · F Bamberg, City A. V. 41 · G Todi 104 · H Todi 115 · I Hohenfurth (*Altovadensis*) 71 · K Todi 140 · L Muenster, Paulina 519 · M Todi 64 · N Berlin, theol. lat. 31 · O Zwickau I. XV. IV · P Todi 111 · Q Troyes 951 · S Paris, BnF 16499 · U Florence, National 1017 E. 6 · V Todi 161 · W Munich 7776 · X Munich 16029 · Y Munich 15744 · aa Florence, National 47. I. II. Forty-two more are cited by library and number, without a siglum.

## 3. The aimed check for wrong words that are real words

`python3.11 tools/check-sermo-latin.py vol9/<files>` compares the finished body with (A) the text layer, (B) an independent OCR (Tesseract) of the clean page image, and (C) the Clementine Vulgate for quotations. It prints only differences that could matter; each is looked up on the image. Give it all the finished sermons of a page together.

- **On chunk A:** 37 lines for 1,901 words, about 2K tokens. **It found no error in the finished Latin.** It confirmed one word the text layer drops without trace, *incessabilem* (p. 33), which the reading had already restored. On p. 32, where the text layer is wrecked, the second OCR agrees with the finished text at every word but one, and there the image bears the text out.
- **Seeded test:** 25 real-word swaps and one-word omissions planted in a scratch copy. First version 19 caught; after two rules added on seeing the misses, 22. Missed: *maximorum/maximarum, afflamine/afflamino, mansiva/massiva*. The 22 is therefore a tuned figure; expect somewhat less on fresh text.
- It does not see italics, punctuation, note anchors, or footnotes (`--notes` adds them, noisily). Those rest on the reading.

## 4. Procedure for a day

1. `fetch-leaves.py vol9 <pages> --tiles`; read every tile in order (four a page). Read the head and foot of the day, and the page before for a shared register.
2. Write each sermon's file: Latin, English and notes together, a sermon at a time, saved as it is finished.
3. `check-sermo-latin.py` over the day; look up each line it prints.
4. `KNOWN_TOTALS_VOL9` (notes per page, counted on the image), `vol9-runover-ledger.tsv`, then: `check-vol5-apparatus.py --volume vol9`, `check-vol5-census.py`, `check-live-flags.py vol9`, `polish-style-scan.py`, `build-citations.py`, `build-content.mjs`.
5. Page numbers of outside books (`P. Fidelis ... pag. 308`) are read by the citation tool as pages of Tome IX. Add a `CROSSREF_SLIPS` row for each.
6. Commit the day; delete its page images.

## 5. Status

- **Chunk A done 2026-12-22:** `vol9/bon-stemp-adventus-1-s5.md` ... `-s8.md`, pp. 30-34, 1,901 Latin words in the body and 62 notes. Local only: not pushed, not deployed.
- `check-vol5-apparatus.py --volume vol9` reports one expected problem, p. 30 nn. 1-20: they belong to Sermones III-IV, not yet built.
- Not covering Vol IX, so not run: `audit-paraphrase.py`, `audit-headers.py`, `audit-apparatus-count.py` (Vols I-IV only), `audit-formatting.py` (Vol I), `audit-style-formatting.py` (Vols I-V).
- **Site, for later (not needed to build):** the day listing shows a sermon by its opening words, without its number or thema reference; `/tome/9` counts one day as "One text"; `Collatio.` and `Schema.` headings have no readable anchor yet (`site/src/lib/headings.ts`, do it with chunk B, whole-heading match only, so no existing anchor moves); the calendar page and thema index can be built from `sermon-days.json` and `themaRef`.
- Next: chunk C (pp. 179-182, a sermon and its Schema), then B (pp. 538-543, Prothema and Collatio; registers `sermones-de-sanctis`; Corrigenda row at p. 543 n. 5).
