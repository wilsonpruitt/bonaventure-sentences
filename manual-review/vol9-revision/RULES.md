# Vol IX: revising the English

Approved by Wilson 2026-12-25 after a sample (Christmas Sermon I, `bon-stemp-nativitas-domini-s1`: 34 edits, about 7% of the words, no mistranslation found). He chose the Christmas and Epiphany sermons first, then a stop and a report. Nothing beyond the files you are assigned.

**Aim.** A complete, faithful translation that a person can read aloud. Same sense, same order of thought, nothing added, nothing dropped. The English beside the Latin still has to match it sentence by sentence.

## Do, for every sentence

1. Read the Latin sentence, then the English. Is the sense right? Check negation, who does what to whom, tense, number, what a relative or a genitive hangs on, and omitted words. A wrong sense is an **error**: fix it and list it as `error` with the Latin.
2. If the sense is right but the English is stiff or tangled, revise it as `style`. If it already reads well, leave it. Do not change for the sake of changing.

## Change

- Stiff passives: "two things are noted there" -> "we note two things"; "is understood" -> "we understand"; "is interpreted" -> "means".
- `cum dicitur`: "when it is said: X" -> "in the words X". `Quantum ad primum`: "As regards the first" -> "First," or "In the ... sense".
- `Unde`, `scilicet`, `id est`: keep the link in the argument, but "Hence" and "namely" need not open every clause.
- An authority left without a verb: "Augustine, in the second book:" -> "Augustine says, in the second book"; "the Psalm:" -> "the Psalm says:". Not needed in a quick run of proof-texts.
- Tangled clauses and word order that follows Latin and not English. A long sentence may be split.
- Where the preacher is plain and quick, be plain and quick.

## Keep exactly

- Every paragraph, heading, headnote, page mark `<!-- page N -->` and note marker `[^...]`, in the same order. A marker stays straight after the word or reference it belongs to.
- Spoken references: "in the second chapter of Isaias". Do not reword or move them.
- Scripture in italics: Douay, adjusted to the Latin. Change it only if it is wrong against the Latin (`error`).
- The word lists and rulings in `manual-review/vol9-pilot-setup.md`, section "The English" and Rulings 16-29 (read them), including "lumen", "must" for duty, and the harsh passages, which are never softened.
- The word the sermon hangs on, one English word throughout. The divisions of the sermon, their parallel form, their italics, and any rhyme.
- Quotations from the Fathers: revise for readability on the same terms, inside their « ».
- British spelling. No dashes, contractions or modern idiom brought in. Never add an explanation, an example or a name that is not in the Latin.
- Outlines (`form: schema`, and `### Outline of ...`): errors, and only the worst tangles.
- The Latin, Apparatus, Notes and frontmatter are not touched. A fault you see there goes in your report.

## How

Write `manual-review/vol9-revision/edits/<id>.json`: a list of objects `{"kind": "style"|"error", "old": "...", "new": "...", "why": "..."}`. `why` only for errors: the Latin, and what was wrong. `old` must occur exactly once in the English as it stands when that edit is applied (edits run in order), so keep it as short as is unique, but include whole clauses. Then:

    python3 tools/revise-english.py <id>            # dry run: checks, and prints verses whose italics changed
    python3 tools/revise-english.py <id> --write    # applies

Write the edits in several goes for a long sermon. Read the finished English through once after `--write`, without the Latin, as a listener would; add what you find as further edits (`<id>.2.json`, run with `--edits`). Do not commit.

## Added after the first batch (2026-12-25, coordinator's review)

- **Connectives carry the argument.** *Sed* is "but", never "so"; *ut* of result or manner is "so that" / "in such a way that", never "yet". Two edits in Christmas II got this wrong and were reversed.
- **When a clause is odd, ask what it means before smoothing it.** *exemplum sursum videntibus Deum, deorsum mirantibus hominem* is "those above who see God [the Angels], those below who wonder at man". The first reviser moved "above" and "below" to the objects; reversed.
- "The Psalm says[^n]:" is accepted: the marker may follow the verb.
- A bare "of which, in the ... chapter of Jeremias" becomes "of which we read in ...". `illud` before a verse: "according to the words in ...".
- "First," where it would collide with a subdivision's own "First": "As for the first,".
- Ruling 27 (*virtus* "power") covers God's power in nature too: the star in Epiphany I, conformed 2026-12-25.
- Edit files: `<id>.json`, then `<id>.2.json` ..., then `<id>.review.json` (coordinator).

## Batch log

| Batch | Sermons | English words | Edits | Mistranslations | Reviser tokens |
|---|---|---|---|---|---|
| 1, 2026-12-25 | Christmas I-III, XXVI-XXVIII; Epiphany I-V | about 36,900 | see `edits/` | 2, both small, plus *virtus* at the star | 580K for ten sermons (Christmas I done by the coordinator) |
| 2, 2026-12-25 | Advent I (1, 2, 22), II (1), III (1, 2, 13, 14), IV (1); Vigil (1, 11, 12); Christmas octave (1, 2); Circumcision (1); Epiphany octave (1, 7) | about 54,000 | see `edits/` | see the `error` entries in `edits/` | 782K |

**Stopped here (Wilson, 2026-12-25).** Every full-length sermon from Advent to the Epiphany octave is revised; outlines and the rest of Vol IX are not.

## Doubtful places: compared with the archive page images, 2026-12-25

All five words are printed as transcribed; none is our misreading.

| Place | Printed | Decision |
|---|---|---|
| Advent III, 2, p. 63 | *Perdidit Adam esus ligni vitae* | English kept (reads *esum*); `tr-esus` added |
| Advent III, 1, p. 58 | *sine pertinacia contemptionis* | English kept, "stubbornness of contempt"; it makes sense as printed |
| Christmas octave, 1, p. 131 | *aereas* with the diaeresis | English kept, "brazen"; already recorded in the file's Notes |
| Christmas Vigil, 1, p. 91 | *vili loco contentum* | "held in" -> "content with a lowly place": the ordinary sense, and "in a lowly place" is said separately two phrases later |
| Christmas II, outline, p. 110 | *praemium, ut ... redimeret* | "reward" -> "price": the sermon has *pretium, ut naturam redimeret*; `tr-pretium` added |
