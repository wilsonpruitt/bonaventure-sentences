# Vol IX (Sermones): pilot setup (opened 2026-12-22, Opus)

Labels: **PLATE** (read on the archive's page image), **TEXT LAYER** (measured on OCR), **PREDICTION**.
Ruling numbers restart at 1 in this file. **PROPOSED** = Wilson's to decide; the pilot is built on the recommendation meanwhile. Anything not so marked is an execution choice made here.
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
3. **PROPOSED (Wilson).** Vol VIII carries several hundred "worn, so printed" forms taken from the PDF. The three tested are PDF damage, not the printer's. *Recommendation:* a cheap scripted pass that lists every such form from the Vol VIII Notes, crops each site from the archive image, and restores the sound word where the page prints it. Price it first; it is not part of Vol IX.
