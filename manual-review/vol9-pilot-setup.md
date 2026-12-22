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
