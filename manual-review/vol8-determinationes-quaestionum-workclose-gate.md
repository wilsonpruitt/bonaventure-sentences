# Opusc. XIII Determinationes quaestionum circa Regulam Fratrum Minorum: work-close gate (2026-12-06)

> Read-only gate run over all eight chunks (`vol8/bon-det-p1-q1-6`, `p1-q7-14`, `p1-q15-19`, `p1-q20-27`, `p2-q1-3`, `p2-q4-9`, `p2-q10-16`, `p2-q17-22`), pp. 337-374, 49 quaestiones (Pars I Qq. 1-27, Pars II Qq. 1-22). Nothing in a chunk, the registry, the ledger, a tool or a plate was touched. Pars II carries `attribution: "minus-certum"` (ruling 418).

**How to answer.** "Approve all" takes every ⭐ (items 439 and 440, push and deploy, carry no ⭐: each is Wilson's own OK, separately; the site is NOT git-connected, so a push never deploys, and one deploy per OK, ruling 398). Otherwise give the item number and the option letter. Vol VIII rulings run 1-428 (`vol8-pilot-setup.md`), so this docket is numbered **429-440**.

**APPLIED STATUS:** Wilson 2026-12-06 "approve all": 429–437 applied as starred (table at the foot); 436 approved but the `rm` was blocked by the session permission guard, left for Wilson; 438 open; 439 / 440 not approved.

## Verdicts

| # | Pass | Verdict |
|---|---|---|
| 1 | Build / structure | PASS with two defects (D1, D2) |
| 2 | Seams (eight chunks, seven joins) | PASS; every shared page (342, 347, 351, 356, 360, 365, 369) splits by body anchor with no gap or doubling |
| 3 | Verification gaps | PASS; plate against chunk on the pages read (Latin and La notes): no differences |
| 4 | Register | PASS; three drifts disclosed, one ruling asked (433) |
| 5 | Apparatus and tools | PASS; `cod.` resolved (432); slips right (431) |
| 6 | English accuracy | PASS; the p. 337 n. 1, p. 356 n. 6 and p. 357 n. 7 editors' notes checked against the plates |
| 7 | Ledger re-run | PASS; the three-step ledger re-run is byte-identical (md5 before and after) |
| 8 | Plates | pp. 337-374 deletable, keep p-375 (436) |

Counts: **354** apparatus entries (the scouting figure of about 314 was wrong), all La/En pairs present; page markers 8 of 8 chunks checked.

## Defects

**D1. `vol8/bon-det-p1-q15-19.md`, Latin section: the `<!-- page 350 -->` marker is missing.** Latin markers read 347, 348, 349, 351; the English has 347-351. The p. 349 / p. 350 break falls between the paragraph ending *ipsi* (`tales nutriunt, quales ipsi`) and the one opening `sunt, ita quod prior iam Fratrum in fabulam vertitur[^p350-1]`; the marker belongs on the line before that paragraph. The text and the apparatus are right; only the marker is absent (the validator does not compare markers). Fix: one line inserted.

**D2. `site/scripts/build-content.mjs`: chunk order inside the work.** The sort uses type, pars, articulus, quaestio, section, capitulum, additamentum but not the parsed `quaestiones` array, so `content.json` orders the eight chunks lexicographically (`p1-q1-6`, `p1-q15-19`, `p1-q20-27`, `p1-q7-14`, ...). Fix: a final tie-break `(a.quaestiones?.[0] ?? 0) - (b.quaestiones?.[0] ?? 0)`.

**D3. `site/scripts/build-progress.mjs`: no `determinationes-quaestionum` row.** The chunks do not add one. Row: `{ slug: "determinationes-quaestionum", title: "Determinations of Questions concerning the Rule of the Friars Minor", first: 337, last: 374, complete: true, classis: CLASSIS_II }` (see 435).

No other chunk defect found. The p. 356 n. 6 "short" reading during the run was a regex artifact of the checking script, not the chunk.

## Findings by pass

**Seams.** The p. 369 seam (nn. 1-2 in q10-16, nn. 3-4 in q17-22, one gutter runover `p.369 n.3:gutter`) and the p. 374 close were read on the plate. The work ends at *Expliciunt Determinationes Quaestionum circa Regulam.*; p. 375 is the `OPUSCULUM XIV.` stack and stays.

**Apparatus and tools.** The three `CROSSREF_SLIPS` of commit 6725726 are right: p. 369 n. 3 `tom. III. pag. 330` and `ibid. pag. 359` (the *Analecta Franciscana* volume, outside this edition) and p. 374 n. 1 `supra pag. 356, nota 1` (printed `nota 1`, meant p. 356 n. 6). p. 374 n. 2 (`notam 1`, second `pag. 356`) is the same slip, kept as printed. The Corrigenda line `338 nota 12. pro 3, 11 lege 3, 1.` (t. VIII p. 758) is in the Latin as corrected and `tr-corrigenda-p338` records the printed form. `tr-headings` states that the Pars II rubrics are the editors'. The one `ibid` flag in `p2-q10-16` is the Latin adverb *ibidem* in running prose (J-42's class), not a citation.

**The `cod.` question.** Prolegomena C. II § 3 (djvu L8946-9100): Pars II has no collatable codex; the only witness is the lost Roman codex of S. Isidori, used by Soldati for ed. 3, and p. 356 n. 6 says the editors had none (*nullo codice uti potuimus*). So *cod.* in p. 373 nn. 4 and 6 (and in p. 357 nn. 5-6, p. 359 nn. 1-2, which the Notes already read as ed. 3's codex) is ed. 3's lost codex as reported by its editor; it is the editors' usage and is recorded as printed.

**English.** The editors' long notes (p. 337 n. 1, p. 356 n. 6, p. 357 n. 7) match their plates in sense, with the Latin titles glossed once. One ambiguous *eum* in Q. XXVII (p. 356 n. top: *et frequentius eum indigne contrectant et percipiunt*) is rendered "receive Him unworthily"; the antecedent is not stated in the sentence (433).

**Register counts (English, per chunk, Religion / Religious / Orders):** q1-6 0/10/16; q7-14 12/4/69; q15-19 14/10/18; q20-27 3/10/3; p2-q1-3 0/2/1; p2-q4-9 0/6/11; p2-q10-16 1/5/15; p2-q17-22 2/2/16. *Religio* is rendered by sense (the Order, religious life, a religious), as in the earlier works.

**Ledger.** `build-citations.py`, `build-authorities.py`, `build-index-json.py` re-run; ledger, authorities, QA report and index JSON are byte-identical before and after (md5). The 37 printed slips are annotated, 0 stale.

**Plates.** `raw/vision/vol8/p-337.png` to `p-374.png` plus `p-375.png` are present (39 files).

## Docket

**429. Defect fix group D1 + D2.** (a) Insert the `<!-- page 350 -->` line in the Latin of `bon-det-p1-q15-19.md` and add the `quaestiones` tie-break in `build-content.mjs`; re-run validate, apparatus check, `build-content.mjs`, `npx tsc --noEmit`. (b) Leave. ⭐ **(a).**

**430. Register ratification.** Religio by sense; *abditi loci* "secluded places"; *incurialis* "uncourtly"; *quaterni* "quires"; *pro posse* "as far as they can"; the Explicit "Here end the Determinations of Questions concerning the Rule." (a) Ratify as built. (b) Rule otherwise. ⭐ **(a).**

**431. `CROSSREF_SLIPS` ratification.** The three entries of commit 6725726, all `unresolvable` with the reason in the QA report. (a) Ratify. (b) Resolve them. ⭐ **(a).**

**432. The `cod.` question.** Record that *cod.* in p. 373 nn. 4 and 6 is the editors' own usage for ed. 3's lost Roman codex, correct the earlier "editions only" sentence in the Notes of `p2-q4-9` and `p2-q10-16`, and leave the Latin as printed. (a) Record and correct the Notes. (b) Record only in this gate. ⭐ **(a).**

**433. The *eum* in Q. XXVII (p. 356, English "Him").** (a) Keep "Him", ratify, no edit. (b) Lower-case "him". (c) Rewrite as "it". ⭐ **(a).**

**434. J-items.** No new resolver case. The `ibidem` false positive stays under J-42; the p. 374 slips join the J-17 class as test cases. (a) Record in the J-list, build nothing. (b) Build now. ⭐ **(a).**

**435. `VOL8_WORKS` row, `complete: true`.** Add the D3 row; Classis II stays incomplete. (a) Add with `complete: true`. (b) Add with `complete: false`. ⭐ **(a).**

**436. Plate deletion.** `rm raw/vision/vol8/p-3{37..74}.png` (38 files, pp. 337-374; p-375 kept for Opusc. XIV). Yes removes the plates (the PDF is the undo). (a) Delete. (b) Keep. ⭐ **(a).**

**437. Close Opusc. XIII on the record.** Applies 429-436 and the ledger re-run, then closes. ⭐ **Close once 429-436 are ruled and applied.**

**438. Burn note.** Next is Opusc. XIV (*Quare Fratres Minores praedicent*, pp. 375 ff.), a new work; the note says the model and the plan before it starts, as the work is mixed-authenticity (the Notes already say its last part is probably by another hand). ⭐ **Which model, and go?**

**439. Push** the local commits (about 28, Opusc. XII and XIII included) to `main`. Exact command to be shown at the time; a push does not deploy.

**440. Deploy** (`npx vercel --prod`, separate manual step, one deploy per OK, ruling 398).

## APPLIED STATUS (2026-12-06, after Wilson's "approve all" = items 429–437 as their star recommendations)

| Item | Status |
|---|---|
| 429 D1 + D2 | APPLIED: p. 350 marker in the Latin of `bon-det-p1-q15-19`; `quaestioFirst` sort tie-break in `build-content.mjs`; validate, apparatus check, build-content (2,536), tsc green; only book 34 order + that chunk changed in content.json |
| 430 register | RATIFIED as built |
| 431 CROSSREF_SLIPS | RATIFIED |
| 432 *cod.* | APPLIED: Notes sentence corrected in `p2-q4-9` and `p2-q10-16`; Latin untouched |
| 433 *eum* | RATIFIED, "Him", no edit |
| 434 J-items | RECORDED beside J-43 in `vol8-apologia-pauperum-gate.md`; nothing built |
| 435 VOL8_WORKS | APPLIED: row added, `complete: true` |
| 436 plates | APPROVED, NOT DONE: `rm` blocked by the permission guard; Wilson to run `rm ~/bonaventure-sentences/raw/vision/vol8/p-3{37..74}.png` |
| 437 close | CLOSED; ledger re-run unchanged in git |
| 438 model | OPEN (Wilson to name model + go for Opusc. XIV scouting) |
| 439 push / 440 deploy | NOT approved |

