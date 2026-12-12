# Opusc. XXIV (Legenda minor) APPLY record, 2026-12-12

Apply session (Sonnet, one session, no forks) for rulings 695-705 ("Approve all") and 706. Docket: `vol8-legenda-minor-workclose-gate.md`. Nothing pushed or deployed.

| ruling | result |
|---|---|
| 696 | APPLIED. `bon-legm-t3-4` p. 571 n. 5 La: `*devotionis*` -> `*derolionis*` as printed (plate p-571 re-cut at 4x on the n. 5 line: `r` and `l` unmistakable); English unchanged. Notes: 47th worn form (p. 571 now 17), removed from the borderline list, point-for-the-gate count 47. |
| 697 | APPLIED. `bon-legm-t7` Second Lesson `Cumque` -> `Cumqne` (p-577 re-cut at 4x: the `u` of `-que` arched as an `n`, against the open `u` of `duris` in the same line). Notes: 11 restored sites; `Cumque` removed from the borderline list. `Erantque` (p. 576) recorded borderline, not restored, in `bon-legm-t5-6` Notes. |
| 698 | Notes in `bon-legm-t5-6` now say `cum` kept as printed under ruling 698. No text change. |
| 699 | `bon-legm-t3-4` Notes: `ille` = the saint speaking of himself in the third person (XXIII `cum rogarem Deum pro Fratre`). English literal. |
| 700 | Recorded: p. 576 worn forms = 3 and p. 577 n. 4 `Rogerius`, p. 573 n. 10 `ct dein` (chunk 3 Notes); p. 577 clipped marginale unrecoverable (chunk 4 Notes). |
| 701 | Borderline bands closed under 628, recorded on chunks 2, 3, 4. |
| 702 | English only: p. 575 n. 9 `Isaiah` -> `Isaias` (and the Notes sigla line); p. 569 n. 5 `Ezekiel` -> `Ezechiel`; p. 573 n. 10 -> "1 Corinthians 1, 24, and then Psalm 50, 8 are regarded."; p. 579 n. 6 -> "Exodus 14, 22 ff.; Josue 1, 2 and 3, 1 ff.; Psalm 141, 6 are regarded." |
| 703 | No change (`Fratres`); recorded in Notes. |
| 704 | Plates p-565 ... p-580 deleted (16 files); p-581 kept. |
| 705 | Registry rows already applied at the gate. |

Ledger three-step: the reuse ledger row S7 L2 (`Cumque duris corporis angeretur doloribus`) is a reused sentence; `check-legm-reuse.py` (pointer check on) still reports flags: 0 with `Cumqne` (worn forms are not ledger variants). `build-citations.py` and `build-index-json.py` re-run: no change (12,191 backlinks, 114 slips annotated / 0 stale).

Suite (after the edits): check-vol5-apparatus vol8: 120 chunks, 5,788 entries, passed. check-vol5-census: rosters agree. validate-chunk x4: 1 checked, 0 failed each. check-live-flags vol8: only p. 419 n. 11 (`bon-exreg-c5-6`). polish-style-scan --volume 8: CLEAN, 120 files. rule-concordance: 0 FAIL on all four (NONRULE 3/3/3/1). check-legm-register: exit 0. check-legm-reuse: flags 0. build-content: 45 books, 2,580 / 2,580. tsc --noEmit: clean.
