# STATE: bon-leg-m1-3, SESSION A hand-off to SESSION B

Draft: `bon-leg-m1-3-A.md` (validates OK; frontmatter already carries `division: 9`, `sections: "I-III"`, pp. 549-555, pdf 681-687). Parts in `parts/` are the sources it was built from.

## Stop point
End of Section I: last Latin words `...nisi ad Christi gloriam diceret pertinere.` (p. 551 right column, epilogue). B starts at the printed `§ II. *De mortuis suscitatis*⁶.` heading on p. 551 (about y 0.57 of the plate, right column, below the epilogue) and owns everything after it.

## What B owns per page
- p. 551: `§ II.` heading (anchor n. 6) and § II ¶ 1 (anchor n. 7, on *vocavit*; marginale `Miraculum primum.`). Pre-read, NOT verified by a second pass: n. 6 "Nonnulli codd., ut D E F, hanc rubricam omittunt; idem occurrit in seqq."; n. 7 "Edd. *advocavit,* quae et omittunt *audi peccatum meum.*"; ¶ 1 opens "In castro montis Marani prope Beneventum mulier quaedam ... feliciter obdormivit." p. 551 prints 7 notes (nn. 1-5 mine, nn. 6-7 B's).
- pp. 552-555 in full. p. 553: end of § II at foot of left column (¶ 8 `...instrumentum.`), § III starts top of right column. p. 553 n. 4 is a gutter runover: left block ends `...ad basilicam`, right block opens `in honorem S. Francisci aedificatam (an. 1230); cfr. supra c. 15, n. 8.` (ledger it).
- p. 560 n. 1 (Fr Jerome of Ascoli letter) is later than this chunk.
- Assembly, `## Notes` completion, registry, commit.

## Page-crossing heads
None open at the stop. Sentence runs already joined: p. 549/550 (`nubilum` / `suffragantur`), p. 550/551 (`sanare` / `valentium`); page markers inserted in Latin and English.

## Gutters (gutter-profile)
p. 549 lower body 972 (band 945-999), footers 974; p. 550 body 1160, footers 1164; p. 551 body 966, footers 961; p. 552 body 1181-1182, footers 1185; p. 553 body 980, footers 977. (pp. 554-555 not measured.)

## Method (stated for the Notes)
Plates at 300 dpi (+132), folios verified. Pass 1 body at 2.0-2.4x, suspects 4-9x, footer digits 4x, marginalia 3.5-7x. Pass 2: both columns of pp. 549, 550, 551 re-read in differently placed 2.0x strips against the draft, no differences. Not every 551 right-column strip was re-viewed after R2 (R3 not needed; R2 reached the end of § I). Known soft spots: p. 550 right marginale third line (`ner[...]`) not confirmed at 5x; p. 550 n. 12 `illum se esse` read at 4x in pass 1 only.

## Worn forms kept
`Ilic` (for Hic), `Ilerdam`, `Ioannem`, `Ordine Minor`, `sumsit`, `congrnat` (so printed, re-zoomed 9x, confirmed non-word), `glorifi-/tionem` (apparatus n. 8), `cit.,`, `c. 15. n. 7` (p. 550 n. 1, worn digit settled by sense), Matth. `20, 15` (worn), marginalia `Miracolum primom`/`Epilogos`. `[?]` = 0.

## Marginalia
See `## Notes` of the draft. B must add the p. 551 `Miraculum primum.` tag and pp. 552-555.

## How headings were set
Miracula heading: `### Incipiunt quaedam de miraculis ipsius post mortem ostensis.` after `<!-- page 549 -->`, no anchor (none on the plate). Section heading: `### § I. *Et primo de virtutibus sacrorum stigmatum.*[^p549-7]`; English `### Section I. *On the powers of the sacred stigmata.*[^p549-7]`. Follow with `### § II.` / `### Section II.` and § III. Paragraph numbers restart per section (ruling 662).

## Open questions
- `recludens` rendered "revealing himself" (p. 549 ¶ 1); alternative "unlocking".
- `Ordine Minor` kept as printed; flagged only.
- Place names for Wilson: Catalonia, Ilerda/Lerida, Potenza, Rome, Marano.
- p. 550 n. 1 digit 15 vs 13 (settled by sense).

## Registry rows owed (B)
- `KNOWN_TOTALS_VOL8`: clear the p. 549 PENDING (549 = 11, nn. 7-11 are this chunk's); 550 = 12; 551 = 7; 552-555 as counted.
- Ledger: no runover on pp. 549-551; p. 553 n. 4 owed.
- Division 9 `divisions` line; `sections: "I-III"` already in frontmatter; census; citation slips: Wadding 1228 nn. 12 ff.; Wadding 1237 n. 1; Celano Vita I p. I c. 9; Rom. 7, 24; Phil. 3, 21; John 20, 27; Matt. 6, 6; Matt. 20, 15; Luke 10, 30; internal pointers `supra pag. 521, nota 6`, `supra c. 15. n. 7`, `supra c. 13. n. 10`, `supra c. 2. n. 4`.
- New terms for `tools/check-leg-register.py`: phiala "phial", plaga "wound", chirotheca "glove", percussura "blow", lutulentus "muddy"; also *prodigium* "wonder", *virtus* "power" already in force.

## `sections:` support check
- `tools/validate-chunk.py` ACCEPTS the chunk (ran: 1 checked, 0 failed); it does not read the field.
- `site/scripts/build-content.mjs` does NOT parse `sections:`. Meta has parsers for `chapters`, `memorials`, `rubrics` (about lines 2960-2975) but none for `sections`. The label function (about line 2776-2786) for `legenda-maior` falls to `Cap. ${meta.division}`, so this chunk would be titled "Cap. 9" (wrong). B must add a `sections` meta parser (accept Roman "I-III", store as raw string) and, in the legenda-maior branch, return e.g. `Miracula, §§ I-III` before the `Cap.` fallback. `countLabel` (line 2517) already mentions ten sections of miracles.
