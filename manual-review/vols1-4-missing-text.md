# Vols I-IV: printed text that is not in our files (found 2026-12-23)

How it was found: `tools/fix-page-marks.py` could not place Vol I p. 228; the reverse check (`tools/find-missing-text.py`, after
a first rough pass) looked for runs of legible printed words that no file of that page has. Runs under about 24 words, and
pages the archive's OCR could not read (list printed by `fix-page-marks.py`), are NOT covered, so this is a minimum.

## Main text missing (Bonaventure or Lombard)

Read on the page image: the first four. The rest are from OCR and a search of the volume, still to be confirmed on the image.

| Vol. | Page | What | Belongs with |
|---|---|---|---|
| I | 228 | Lombard, dist. XIII, Caps. I, II and most of III, with 13 notes; our file opens in mid-sentence | `I-d13-littera` |
| IV | 564-565 | Dist. XXI, p. II, a. I, **quaestio III** entire (*Utrum in confessione liceat aliena peccata referre*); no file was ever made | new file `IV-d21-p2-a1-q3` |
| IV | 380 | Lombard, dist. XVI, opening page (`IV-d16-p1-littera` begins in mid-word on p. 381) | `IV-d16-p1-littera` |
| IV | 467 | Lombard, dist. XVIII, end of Cap. VI (*alius modus ligandi et solvendi ... per excommunicationem*) | `IV-d18-p1-littera` |
| I | 110 | Lombard, dist. V, end of the text | `I-d5-littera` |
| I | 431 | Dist. XXIV, *Notanda circa litteram Magistri* | after `I-d24-a3-q2` |
| II | 946 | Dist. XLI, a. I, q. III, last reply, paragraph on religious | `II-d41-a1-q3` |
| III | 883 | Dist. XXXIX, dubia V and VI (or their ends) | `III-d39-dubia` |
| IV | 70 | end of the reply before a. II | `IV-d3-p1-a1-q3` |
| IV | 198 | Dist. VIII, p. II: text after q. II | `IV-d8-p2-*` |

## Editors' notes and scholia missing or cut short

`vols1-4-missing-notes.tsv`: 127 runs on 62 pages, about 4,400 words, the main-text runs above included. Heaviest: IV pp. 222 and 243
(two long scholia), 430-431, 536; I pp. 54, 492. Of twelve passages searched for by hand, eleven were absent.
