# App. I sweep repass (ruling 787), 2026-12-14

## Scope (from STATE.md and the Notes of c5-6, c7-10, c11-14, c15-17)
Test: does the record show a full every-line tile sweep at >= 4x?

| Page | Record | In scope? |
|---|---|---|
| 588 | 5.3-5.4x tiles, every line both columns (d5b831af) | no |
| 589 | 5.2x net closed (4d8e9981) | no |
| 590 | 6x net (8ffcf20a) | no |
| 591 upper (to `agetur.`) | 6x net, 18 tiles | no |
| **591 lower** (sub-head, Cap. VII-VIII) | tesseract-guided net, then 2.5x tiles ("NOT a 6x sweep") | **YES** (OCR-guided + 2.5x) |
| **592** | tesseract-guided net, then 2.3x tiles | **YES** (2.3x) |
| **593 upper** (left col to the Cap. XI heading) | 3.3x tiles | **YES** (3.3x) |
| 593 from Cap. XI | 4.0x tiles (c11-14) | no |
| 594, 595 | 4.0x tiles every body line | no |
| 596-598 | 4x tiles every body line (recorded) | no (but see note) |
| 599-600 | full 4.0x sweep already (c712ba81) | no |

Note on 597: recorded as a 4x net, so it passes the test as written; but its Notes say a long list of n-for-u / c-for-e shapes were "judged sound by sense" in the original pass. If budget allows after the three pages above, 597 is the next candidate (not in the 787 scope as defined).

Method: tiles of 330x240 source px at 4x (1320x960), 3 across per column, 200 px row step (40 px overlap); every body line of both columns; doubtful sites at 7-8x.

## Results

### p. 591 lower (chunk c7-10) — DONE, 6 forms added
Full tile sweep, 7 rows x 6 tiles (both columns, sub-head and Cap. VII-VIII to the foot), doubtful sites at 8x and glyph level. Added AS PRINTED (c with no bar vs. a barred e beside it; u for n with open top): `honcsta`, `studct`, `iutrinsecus`, `cxteriori`, `honcste`, `ctiam` (in *Saepe tamen ctiam illa*). Borderline kept sound: `oportct` (grey, faint), `ct` of *cumspectus ct providus*, `postmoduum` (broken m), `conantes`, `carcer`, `pertinet`, `cautiores`, `constantiam` (n clear). Previously carried forms re-confirmed (gcnerali, pervcniatur, neccssaria, cxerceri, intcrmitti, occnlto, valemns, iuter, orc, cxtra-neos, Dc, Fratrcs, respcctu, amotioncm).

### p. 592 — DONE, 0 forms added
Twelve rows x 6 tiles, every body line of both columns at 4x. No new c/e or n/u site; the seven carried forms re-confirmed. Borderline kept sound: `assignandum`, `quaerant`, `pura`, `confiteantur`, `etiam` (m broken), `minima`. The page is crisp; the earlier 2.3x sweep missed nothing at 4x.

### p. 593 upper (left column to the Capitulum XI heading) — DONE, 0 forms added
Eight rows x 3 tiles (330x240 source px at 4x), every body line of the left column, doubtful sites at 7-8x. No c with no bar beside a barred e, no open-topped u for n. Every e is the epsilon-e (sound). Borderline kept sound: `omnino` (n broken), `nullum`, `fensa`, `arguuntur`, `sentiunt`, `abstinendum`, italic `stu`/`gestu`, `sustinet`, `immunes`. The earlier 3.3x record missed nothing at 4x.

## Summary
Scope 591 lower, 592, 593 upper. Done 591 lower (+6), 592 (+0), 593 upper (+0). **REPASS COMPLETE.** Total six forms, all on p. 591. Method note: glyph-level (12-14x) crops of the six 591 sites showed no bar in the c; the builders' 2.5x pass had called these faint-bar borderlines. Pixel check is the way to separate a barless c from an epsilon-c.
