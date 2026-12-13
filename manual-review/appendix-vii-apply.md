# App. VII *Rhythmica* (`bon-rhy-*`, pp. 667-678): APPLY, 2026-12-13

Rulings 732/754; docket 756-768 of `manual-review/vol8-appendix-vii-workclose-gate.md` (gate commit `b43ecab4`). Sonnet, no forks, nothing pushed, no plates deleted (the coordinator does 767).

## 1. The edge-gap verification (located gap in `tools/gate-footer-bands.py`)

The right footer column of pp. 668, 670, 672, 678 was re-read at true 4x (crops 145 px source wide = 580 px, no resampling beyond 4x), line by line, the rightmost ~125 px of every footer line that reaches the text edge, against the chunks' La. The real text edge (measured, rightmost ink per row) is p. 668 x 2038, p. 670 ~2005, p. 672 ~2010, p. 678 ~2022 (the tool's `xR` for 670/672/678 lies 100-120 px beyond it, scan shadow).

| Leaf | Lines read at the edge | Result |
|---|---|---|
| p. 668 | n. 8 `ibus pla-`, n. 9 `illi certas`, n. 10 `cem Com-` | 0 discrepancies |
| p. 670 | nn. 9-18: `et Deus;`, `colatus.`, `spi-`, `Atque cum`, `sa-`, `Sic-`, `Ei,`, `ex qua`, `In fine`, `vice`, `pater`, `fuerit`, `languo-`, `Et cu-` | 0 |
| p. 672 | nn. 9-16: `san-`, `si post`, `ni-`, `quod`, `illic`, `vere.`, `cla-`, `Si`, `amplector`, `affigant.`, `Sic pro`, `doloris.`, `gaudiis`, `fortiter`, `praeparatus,`, `Hunc de-`, `aperiat,`, `stro-`, `quem tu`, `Quamvis pro` | 0 |
| p. 678 | n. 6: `flamma`, `Octavo`, `quae in`, `Oremus.`, `conceptu`, `cuique`, `multiplicasti:`, `quo as-`, `pervenire`; closing paragraph (body) line-ends | 0 |

No transcription error found; no correction made. (The gap was in fact mid-column on 670/672/678: R1 ended at divider+464 and R2 began at `xR-456`, with `xR` overshooting the text edge, so the leaves' edges were covered by R2; the missing strip was the 55-75 px between.)

**Tool fix.** The `R` strips now tile the whole right column from the divider to `xR+40` (clamped to the page width) at 460 px source width, stride 420, so no part of the column is unread on any leaf (pp. 670, 674 now yield R1-R3). Band widths stay at true 4x under 640 px. Header comment updated.

## 2. Docket items applied

- **757** p. 673 n. 17 (`bon-rhy-philomena-b`): La. `ad calcem mittit strophas 88. et 90.`; En. "and at the end sends strophes 88 and 90."
- **758** p. 670 n. 11 (`bon-rhy-philomena-a`): footer lemma `zubulus` as printed, La. and En. echo; body `zabulus` unchanged; Notes line records both forms.
- **759** p. 677 n. 7 (`bon-rhy-corona`): `Concepit aure Filium.` roman (La. and En.); `Ennod.` and `fide concepit.` italic as printed.
- **760** p. 678 n. 1: the two psalm sentences roman.
- **761-765** Notes lines only: numerals (761), borderlines kept sound (762), footer worn forms kept sound (763), spot-check closed 27/0 (764), no further English edit (765).
- 756 and 766 ratified in the Notes (registry rows already in place); 768 recorded in `bon-rhy-corona` Notes. Frontmatter `gate pending` -> `gate closed 2026-12-13` in all six chunks; each chunk's "for the gate"/"owed" lines closed by a "Gate closed" Notes line placed on the chunk it concerns.
- **Not done here:** 767 (plate deletion) and 769 (push), the coordinator's.

## 3. Suite

check-vol5-apparatus vol8 (129 chunks, 6,064 entries, passed); check-vol5-census (rosters agree); validate-chunk x6 (0 failed); check-live-flags vol8 (only the old p. 419 `[?]`); polish-style-scan 8 (CLEAN, 129 files); rule-concordance check x6 (0/0/0/0/0); build-content (49 books, 2,589 questions); `tsc --noEmit` clean; build-citations (118 slips, 0 stale) and build-index-json (12,212 backlinks).

**Appendix VII is CLOSED. Next: App. III, *Summa de gradibus virtutum* (pp. 646-654).**
