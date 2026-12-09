# STATE: chunk 2 `bon-memor-spec`, session A of 2 (2026-12-09)

Draft file: `bon-memor-spec-A.md` (Latin as printed, English, 29 apparatus entries + `tr-vacare`, Notes). NOT registered; `vol8/bon-memor-spec.md` does not exist yet; `KNOWN_TOTALS_VOL8`, ledgers, `divisions` untouched.

## Where I stopped
Last memorial done: **20** (*De obedientia sancta*, p. 495 right column). Exact last Latin words: "... per te vel per alium, causa vel occasio fias[^p495-10]." Session B starts at rubric `21. *Quod consolationes et tribulationes occulte teneas.*` (two printed lines), then "Vigesimum primum, ut virtutes vel gratias spirituales, quas in te vel per te divina misericordia[^p495-11]".

## Seam page notes
- p. 493: nn. 1-4 chunk 1 (done, `bon-memor-prol`); **nn. 5-13 done here** (anchors: rubric 1, *desperes*, *expurgato*, *colligari*, *Altissimi*, *renuensque*, *offendisse*, *haberi*, *requiras*).
- p. 494: nn. 1-10 done. p. 495: nn. 1-10 done; **n. 11 PENDING (session B)**: `Codd. E F G *divina largitio.*` (anchor *misericordia*, memorial 21). p. 495 right block nn. 4-11 ends complete on n. 11.

## Gutter measurements (tools/gutter-profile.py)
p. 493 lower left 950; right column 953 (rows 0.58-0.70: 950); footers 949; whole body 953. p. 494 body 1165 (rows 0.20-0.55: 1166), footers 1162. p. 495 body 948 (lower rows 951/955), footers 956. All runs < 60 px (inked rule).

## Runovers / ledger lines OWED (session B writes them; nothing written by A)
- `bon-memor-spec p.493 n.7:gutter` (anchor right, first part at left block foot)
- `bon-memor-spec p.494 n.5:gutter` (anchor left, first part at left block foot)
- None on p. 495, no page-crossing runover on pp. 493-495.
- Session B's own: `p.497 n.5:gutter` per scouting (now under `bon-memor-spec`; chunk 1 holds `bon-memor-prol p.491 n.4:gutter`). Re-measure pp. 496-498 on the plate.

## Worn forms kept "(so printed)"
Clear ones only: p. 494 body *nbique*; apparatus *omitlit* (494 n.3), *mirabite* (n.4), *cuslodiam* and *substiluunt* (n.5), *omiltunt* (n.6), *praefigil* (n.8), *etige* and *el pro* (n.10); p. 495 *etargiri* (n.3). H/I capitals read H/I (ruling 528).
**UNSETTLED:** u/n and t/l at the limit of 2x. The p. 493 body candidates (*ut*, *gaudens*, *omnibus*, *quantum*, *ipsum*, *emundare*, *concupiscentiis*, *Tertium*, *cunctas*, *tribulationibus*) are transcribed sound and listed in Notes as undecidable. An automated stem-pair classifier was unreliable and dropped. **Session B or the gate should re-read the forms list at <=2x** (OCR near-misses listed in Notes for that re-read). The Latin body keeps the printed forms WITHOUT inline "(so printed)"; the sound readings are in Notes.

## Marginalia (ruling 125)
p. 494 L `Exemplum / Christi imi- / tandum ex / amore.`; p. 494 R `Nota[...]`, `Pater i[...] / tualis e[...] / dus.` (clipped, not completed); p. 495 L `[...]ndum.`; p. 495 R `Singulares / amicitiae fu- / giendae.` p. 493 (this part): none.

## Register decisions
memorialia "memorials"; colligationes "bonds"; despectus sui ipsius "self-contempt"; sacratissimam paupertatem "most sacred poverty"; custodia "guarding"; accidia "accidie"; singulares amicitiae "particular ... friendships"; consortia mulierum "company of women" (rubric); iuvenes imberbes "beardless youths"; servire/servitia "serve/services"; obedientia/praelatus/maiores Narbonne register; quietus "quiet"; vacare (mem. 17) "be free for" with English-only `[^tr-vacare]` (already in the draft apparatus; session B extends it to name memorial 21's site). Rubric titles: 1 On Mortifying Concupiscences; 2 On Rooting Out Vices; 3 On Cutting Off Bonds; 4 On Bearing Tribulations with Patience; 5 That You Complain of Nothing; 6 On Poverty and Self-Contempt; 7 On Fleeing Honors; 8 On True Humility; 9 On the Peace of the Soul, and How It Is Had; 10 On the Guarding of the Senses; 11 On Solitude and Vigils; 12 On the Divine Office; 13 That You Hold the Glorious Virgin Above All in Devotion; 14 That the Company of Women Is to Be Shunned; 15 On Fleeing Accidie and Sadness; 16 That You Hold a Good Example Toward All; 17 On the Guarding of the Heart; 18 On Charity toward Neighbors; 19 On Prayers with Holy Works; 20 On Holy Obedience. Rubrics are `###` headings `N. *De ...*.`; stray specks (rubric 5 point, mem. 12 dot/overbar) are not transcribed (Notes).

## Cross-references resolved
p. 494 n. 7 -> `bon-regnov-c1-2` (`[^p476-3]`). Still to resolve (session B): `bon-sol-c1-n29-46` (p. 496 n. 7), `bon-sent-IV-d15-p2-a1-q1` (p. 497 n. 3).

## What session B must do
1. Memorials 21-25, the Conclusio, the unnumbered closing paragraph, and the printed Explicit on p. 498 (pp. 495 end-498). Plates `raw/vision/vol8/p-495..498.png`.
2. The Codd. C F addition at p. 498 n. 5 as an apparatus variant (ruling 622).
3. Assemble `vol8/bon-memor-spec.md` from the draft: remove the DRAFT comments, set frontmatter/status; keep chunk-1 notes sections' pattern. Register: `divisions` line `1: "Special Memorials"`, front matter `memorials: "1-25"`, `KNOWN_TOTALS_VOL8` 494-498 with the 493 PENDING comment cleared, ledger lines (above), census; run the suite; commit.
4. Second pass at 4x on pp. 496-498 anchors and digits; re-read the worn-forms list above.
