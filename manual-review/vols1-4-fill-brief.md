# Brief: putting back the printed text missing from Vols I-IV (and three spots in Vols V-VI)

Run from `/Users/wilsonpruitt/bonaventure-sentences`. Our files hold the Latin of the Quaracchi edition, a literal English, and every footnote in both languages. Some printed text never got in. Your page list gives where; `manual-review/vols1-4-missing-notes.tsv` gives each run (volume, page, place on the page from 0 to 1, the files that cover the page, the OCR of the run). The OCR is only a pointer.

## For each page
1. `python3.11 tools/fetch-leaves.py vol4 380 --tiles` (volumes vol1-vol6), then read the tiles `/tmp/leaves/vol4-p380-{L0,L1,R0,R1}.png`. Enlarge a doubtful spot with `--box x0,y0,x1,y1 --scale 2` (page pixels). **Transcribe only from these images, never from the OCR or a PDF.**
2. Find the run on the page, then compare **that whole note, scholion paragraph or passage, and its neighbours on the page,** with our file. Look first whether it is there in other words, or sits in a neighbouring file. A run may be: missing; cut short; paraphrased; or a false alarm (say so and move on).
3. Put back exactly what is printed, Latin and English together, in the file it belongs to. Never remove or reword sound text. If a passage of ours is a paraphrase of the printed Latin, replace it by the printed Latin and correct its English.

## How to write it
- Follow the file you are in: its headings, its English formulas, its note style (`[^4]: **La.** ...`, blank line, indented `**En.** ...`). Literal English, British spelling, italics as the Latin; Scripture from the Douay adjusted to the Latin on the page; "Holy Spirit"; *lux* light, *lumen* lumen. Codex readings: "codex X reads ...", with an English gloss of a Latin variant where the file gives one.
- **A new note gets a page label, `[^p228-1]` (printed page, printed number), so that no existing note is renumbered:** the index and other tables are keyed to the old labels. Put its marker in the Latin and in the English at the printed place, and its definition where it falls in order. A shortened note keeps its label and gets the missing words.
- A missing scholion or part of one goes under `### Scholion`, last in the Latin and last in the English, and `has_scholion: true`.
- Page turns are `<!-- page N -->` on a line of their own at the exact word. If the text you add brings in a page, correct `printed_pages`, `pdf_pages` and `source`.
- Worn type: correct a letter silently only when one Latin word is possible and no number, name or negation is involved; otherwise `[?]`. A sharp misprint stays, and is recorded in Notes.
- Add one line to the file's `## Notes`: `**Added 2026-12-23.** what was put back, p. N, from the archive page image.`

## Checks, then commit
- `python3 tools/find-missing-text.py /private/tmp/claude-501/s/441119696128/scratchpad/ia --vol N` for your volume: your runs should be gone. Those that remain, explain.
- Every marker has a definition and stands in both languages, in the same order.
- `node site/scripts/build-content.mjs` builds. `python3.11 tools/build-citations.py`, then look at the records of your files in `index/citations.tsv` for a wrong book or a page of an outside book.
- `git diff` of each file: nothing sound was lost.
- Commit your own files by path, small and local. Leave `index/` and the QA report uncommitted. No push, deploy, stash, reset, rebase, or `vercel`. Two others work beside you: touch only your files; if git reports a lock, wait.

## Report, briefly
Per page: what was missing and what you did (or false alarm); words added; checks; `[?]`; anything uncertain; anything else you noticed missing on those pages.

# Second round (2026-12-23): settling the leftovers

The worklist is `manual-review/leftovers.tsv`: `SUSPECT` is Latin of ours that neither of two machine readings finds on the page (invented, paraphrased, or only badly scanned); `OPEN NOTE` is a note with a placeholder or `[?]`; `BODY[?]` is a flag in the body. Everything above still holds, and:

- Compare the item with the page image. If ours is what is printed, leave it and say so. If not, put in what is printed, Latin and English, under the old label. Settle every `[?]`: remove it when the image gives the reading; keep it, with a word in Notes, only where the print itself cannot be read. A `[?]` or `(?)` the editors print stays.
- A note that is ours and not on the page (an explanation, a guess, a remark about the OCR) goes, with its markers, unless it helps the reader: then it becomes `[^tr-...]`, "Translator's note: ...", marked in the English only. Pointer lines of ours ("no scholion of its own; see ...") may stay.
- **While a page is open, check its other notes and the place of every marker** in your file against the image: slipped markers were common, and no script can find them. Correct what is wrong. Do not open further pages for this.
- Report as before, with a count: sound / replaced / removed / still open.
