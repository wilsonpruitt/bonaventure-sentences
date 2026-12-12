# STATE: bon-legm-t3-4 (Opusc. XXIV chunk 2), draft, session 2

## Done
- Session 1: p. 569 right column (title, S3 L1-2), p. 570 complete (S3 L2 tail, L3-L5, L6 start).
- Session 2: owed second footer read of p. 569 nn. 6-12 and p. 570 nn. 1-10 done at 4x. ONE discrepancy: p. 570 n. 7 prints `Ibid. c. 9. n. 1. et c. 8. n. 6.` (session 1 had dropped the closing `n. 6.`); corrected in `apparatus-p570.md`, noted in `notes-p570.md`. p. 569 footers: no discrepancy.
- p. 571 COMPLETE (latin/english/apparatus/notes-p571.md): S3 L6 end (English `as one simple and upright, were already restored to the state of innocence.`; p. 570's English now ends `as if the same holy man,`), L7, L8, L9, the S4 title (unanchored), S4 L1, and S4 L2 to the leaf end (`nitebantur ipsum`; English stops at `strove`, the object `ipsum` is unrendered until p. 572's infinitive is read). Both visual passes (pass 2 no text difference), footers twice (no discrepancy), 16 worn forms restored, borderline list in notes-p571.
- Ledger rows: 19 (S3 L1-L6) + 21 (S3 L7-L9, S4 L1-L2) = 40, appended to `manual-review/legm-reuse-ledger.tsv`. Join the three pages at assembly inline (`coepit in | sensibus`, `sanctus ut | simplex`, `nitebantur ipsum | ...` p. 572). `check-legm-reuse.py <joined temp>` (pointers included) = 0 flags; `vol8/bon-legm-t1-2.md` re-checked = 0 flags.

## Next session
- Start at the top of p. 572: complete S4 L2 (`nitebantur ipsum` + infinitive; join it to English `strove`), then S4 L3-L9 to the end of p. 573 before the §5 title. Column extents (cols.py, session 1): p. 572 L 273-1125 / R 1178-2031 (gutter 1151); p. 573 L 95-938 / R 993-1838 (gutter 965); p. 571 was L 97-944 / R 996-1844 (gutter 970). Plates 570-573 are extracted (300 dpi, left in place). Footers: left block starts about y 2825, right block likewise (p. 571).
- Method note: tesseract (`ocr57N.tsv` in the scratchpad, regenerate if lost) + vocabulary screen is a weak net (the closed-top `u`/`n` flags came from OCR reading `n`); decide on 5-6x tiles (word box from the TSV, padded). The p. 571 plate is worn throughout: expect ~15 restorations per leaf.
- Footnote conventions: Scripture English (`Isaias`, `Habacuc`, `2 Corinthians`, `1 Corinthians`, `1 Peter`, `Romans`, `Psalm 16, 4`, `Job`, `Matthew`); `Cfr.` -> `Cf.`; `Ibid. c. N. n. M.` -> `Ibid. c. N, n. M.`; `Epist. II. ad Cor.` -> `2 Corinthians`.
- Counts so far: notes p. 569 nn. 6-12 = 7; p. 570 nn. 1-10 = 10; p. 571 nn. 1-12 = 12 (29 of about 40); worn forms 12 + 4 + 16; `[?]` 0. Assembly and registry (as chunk 1, `git show 261af70e --stat`) still owed after p. 573.

## Session 3 (end)
- ALL FIVE PAGES DRAFTED (pp. 569-573), both visual passes done on every page; footers read once at 4x (ruling 694).
- p. 572: 12 notes; p. 573: nn. 1-8 (nn. 9-10 are chunk 3's). Chunk total notes 49 (7+10+12+12+8).
- Worn forms this session: p. 572 3 (stndio, occnltius, titnlo); p. 573 11 (9x nt, baec, cnm).
- Ledger rows for S4 L2 tail-L9 appended (35); `check-legm-reuse.py` on a trial assembly = 0 flags (trial file removed).
- NEXT (completing session): assemble vol8/bon-legm-t3-4.md with scratchpad-style joiner (inline `<!-- page N -->` at mid-sentence breaks: 569|570, 570|571?, 571|572, 572|573 per asm), write top Notes block (provenance, counts, structure, page map, blocks, gutters, marginalia, digits, sigla, cross-refs, register, reuse, worn forms, gate points; model on vol8/bon-legm-t1-2.md), register per `git show 261af70e --stat` (KNOWN_TOTALS_VOL8 569 clear PENDING..573; census; citations; NOT VOL8_WORKS/authorities.tsv), run suite, delete draft dir, prepend next-session-resume.md block (NEXT = bon-legm-t5-6; §5 title p. 573 right col; p. 573 nn. 9-10 + marginale `Ignis violentiam non sensit.`).
