# STATE for bon-leg-c8-9 (session A -> session B)

## Where I stopped
End of Cap. VIII = foot of the p. 529 body (about 0.67 down the leaf): last words `... valet ad omnia, promissionem habens vitae, quae nunc est, et futurae.` (anchor n. 8). Text read: p. 526 from the `CAPITULUM VIII.` heading (about 0.30) to the foot, pp. 527, 528, 529 in full: about 3.7 pp of text, under the 4-pp cap, and ending on the chapter boundary. Draft: `bon-leg-c8-9-A.md` (Latin, English, Apparatus nn., Notes). Nothing registered, nothing in `vol8/`.

## What B owns, page by page
- **p. 530 whole.** Opens with running head `CAP. IX.`, then `CAPITULUM IX.` at about 0.15, title *De fervore caritatis et desiderio martyrii* carrying a title anchor (text layer shows a mark after *martyrii*; predicted **n. 1**, confirm on the plate; the layer also shows a right marginale `Contemplabatur in creaturis Deum` and ¶ 1 *Caritatem ferventem ...*). Body to be read from the heading.
- **pp. 531, 532, 533 whole** (Cap. IX ends on p. 533). Plates not yet extracted: `python3.11 tools/extract-pages.py --volume vol8 --pages 531-533 --dpi 300` (p-530 already on disk).
- Cap. IX numbered paragraphs 1-9+ per the layer (¶ 5 = multiplication of food at sea, *quendam timentem Deum de navi*, then ¶ 6 *Cum autem, relicto mari*): this is the target of the p. 526 n. 2 pointer `Cap. 9. n. 4` -> corrected to `n. 5` by the Corrigenda (see below). Layer cross-check: ¶ 5 is indeed the sea-food multiplication (layer p. 530-531).
- Notes predicted for Cap. IX: about 38 (the chunk predicts 70, 32 landed here).
- Page-crossing heads: none on pp. 527-529 (each footer register opens at n. 1, ends complete). Check pp. 530-533 heads.

## Counts (A)
p. 526 nn. 5-10 = 6 (the leaf is 10 with chunk 4's nn. 1-4); p. 527 = 9; p. 528 = 9; p. 529 = 8. **32 entries.** Marginalia 25 (526:6, 527:6, 528:9, 529:4). `[?]` = **0**.

## Gutters (px; `tools/gutter-profile.py`)
p. 526 body 1159 (1131-1186), footers 1158. p. 527 body 963 (938-988), footers 959. p. 528 body 1175-1176 (1152-1199), footers 1179. p. 529 body 967 (939-992), footers 965. p. 530 (not for me): body 1162 (1135-1189, the window caught the centre rule and text: re-measure at narrower rows), footers 1160. Pp. 531-533 unprofiled. No skew seen on pp. 526-529 (window spread at most 2 px).

## Ledger lines OWED (mine)
`bon-leg-c8-9 p.526 n.6:gutter` and `bon-leg-c8-9 p.528 n.5:gutter`. No `:page` runovers. B adds its own for pp. 530-533.

## Worn forms
No unmistakable non-word in the body of pp. 526-529. Printed worn form kept: p. 526 marginale `Coutra prae- / dicatores va- / nos.` Marginalia clipped/worn as seen: p. 529 left `[...]mom.`, `[...]imom.`; p. 528 right ordinals clipped. Borderline `u`/`n` forms (p. 528 `putaret cunctis num unus fuerit`; p. 529 `iubilo lauda tuo`) read as normal `u` at 7-14x (left stem tapers, tops not joined); gate may spot-check.

## Marginalia
Recorded in full in the draft Notes (ruling 125; clipped bracketed). Unresolved: p. 527 right `Pietas erga / omnes crea- / turas.` (first `o` of `omnes` cut by my crop; recheck on the plate), p. 527 left clipped four, p. 528 right ordinals (7x: `Qui[...]m.` `Sex[...]n.` `Sep[...]um` `Oct[...]m` `Non[...].`).

## Corrigenda status
t. VIII p. 758 (plate `p-758` already extracted): only one row falls in pp. 526-533: `526 nota 2. pro n. 4. lege n. 5.` Already applied by chunk 4 session B (in `bon-leg-c6-7`: the English entry reads "Chapter 9, n. 5" with the `tr-corrigenda-p526` note; the Latin keeps `n. 4.`). The layer's Corrigenda list has no row for pp. 527-533. I did not re-read p-758 at 3.5x here (chunk 4 B did); the layer reads the digit as `S` (garble of 5), so no new evidence either way. The page 526 note on p. 526 itself prints a true closed 4 (read at 4x).

## Open questions
- p. 526 ¶ 1 `Iacobae` / p. 528 ¶ 7: the capital after `lacobae` is the fount's `I`; kept *Iacobae*.
- p. 529 n. 8 footer marker prints `6` (body anchor `8`): read as 8; a misprint or worn glyph, recorded, no change.
- p. 527 n. 5 has a right-column anchor (*considera*) with a left-block entry; likewise p. 529 nn. 4-5. Consistent with the block/anchor notes in the draft.
- `piissimo Deo` (p. 527 ¶ 4) rendered "most compassionate God" and the epilogue `pietate viri beati` rendered "piety": judgement calls for the lead (see Register in the draft Notes).
- Cap. VIII title: "On his affection of compassion, and how creatures lacking reason seemed moved toward him." *pietatis affectu* as "affection of compassion".
- The second pass was the layer collation plus second sheets for digits and worn forms; no second full visual pass over both columns of pp. 526-528 (stated in the draft Notes).

## What B must do / registry rows owed
- `KNOWN_TOTALS_VOL8`: p. 526 = 10 (clear the p. 526 PENDING: nn. 5-10 landed here), 527 = 9, 528 = 9, 529 = 8; 530-533 B's counts.
- Ledger: my two gutter lines above, plus B's own.
- `divisions` line 5 ("Chapters VIII and IX"); frontmatter `chapters: "8-9"`, `division: 5`, `printed_pages: [526..533]`, `pdf_pages: [658..665]` (printed +132), `has_scholion: false`, `has_apparatus: true`.
- Census: prefix `bon-leg` unchanged.
- Citation slips: Celano (p. 526 n. 5: *Vita I* p. I c. 14, 21, 28; *Vita II* p. II c. 5, p. III c. 29-36, 54, 92-94, 102, 103, 106-108, 115), Wadding (years 1212, 1213, 1215, 1217, 1220, 1221, 1222, 1224, 1225, 1226, 1239), Du Cange (*vallum*, *bladum*), Acta SS., Scripture; internal pointers: p. 527 n. 4 `supra pag. 506, nota 2` -> `bon-leg-prol-c1` p506-2 (Iob 31, 18); p. 529 nn. 3-4 `infra c. 13` (later chunk).

## Reminders for the build
Assembly: take the Latin and English of `bon-leg-c8-9-A.md` as is. Page markers sit mid-paragraph at `<!-- page 527 -->` (¶ 3, after *aedificare*), `<!-- page 528 -->` (¶ 6, before *necem*), `<!-- page 529 -->` (¶ 9, before *ab eodem quadam die vocata*); `<!-- page 526 -->` precedes the heading. Append Cap. IX after a `<!-- page 530 -->` marker (the Cap. IX heading is on p. 530, not at the head of the page). Apparatus ids `[^p526-5]..[^p529-8]`; B's start at `[^p530-1]`. Run `tools/check-leg-register.py` over the merged file.
