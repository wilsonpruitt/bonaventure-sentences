**STATUS 2026-12-23: everything listed here has been put back or settled against the page images. Kept as the record of what was found.**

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

## Notes with a placeholder or an open `[?]` (74, by script 2026-12-23): settle each on the page image

- sent-I-d13-a1-q2 [^1]
- sent-I-d13-a1-q2 [^8]
- sent-I-d13-a1-q2 [^20]
- sent-I-d14-a1-q2 [^5]
- sent-I-d14-a2-q2 [^27]
- sent-I-d16-a1-q2 [^16]
- sent-I-d17-p2-a1-q3 [^18]
- sent-I-d18-dubia [^2]
- sent-I-d19-littera [^14]
- sent-I-d19-littera [^18]
- sent-I-d19-littera [^19]
- sent-I-d19-littera [^28]
- sent-I-d19-littera [^46]
- sent-I-d19-p1-a1-q3 [^7]
- sent-I-d19-p1-a1-q4 [^26]
- sent-I-d19-p1-dubia [^32]
- sent-I-d19-p2-a1-q2 [^27]
- sent-I-d20-dubia [^15]
- sent-I-d21-a1-q1 [^5]
- sent-I-d21-a1-q1 [^17]
- sent-I-d22-a1-q3 [^27]
- sent-I-d22-a1-q4 [^9]
- sent-I-d22-a1-q4 [^10]
- sent-I-d24-a2-q1 [^10]
- sent-I-d24-a3-q1 [^7]
- sent-I-d25-a2-q2 [^6]
- sent-I-d25-a2-q2 [^7]
- sent-I-d25-a2-q2 [^8]
- sent-I-d27-p2-a1-q1 [^5]
- sent-I-d27-p2-a1-q3 [^7]
- sent-I-d27-p2-a1-q4 [^11]
- sent-I-d3-littera [^17]
- sent-I-d30-dubia [^13]
- sent-I-d31-p1-a1-q3 [^7]
- sent-I-d31-p2-a1-q2 [^8]
- sent-I-d31-p2-a2-q3 [^4]
- sent-I-d31-p2-dubia [^6]
- sent-I-d31-p2-dubia [^8]
- sent-I-d31-p2-dubia [^25]
- sent-I-d32-littera [^15]
- sent-I-d33-a1-q1 [^11]
- sent-I-d33-littera [^4]
- sent-I-d36-a1-q1 [^3]
- sent-I-d42-a1-q3 [^22]
- sent-I-d42-a1-q3 [^37]
- sent-I-d42-a1-q4 [^20]
- sent-I-d45-a2-q1 [^8]
- sent-I-d47-a1-q4 [^13]
- sent-II-d1-p2-divisio [^1]
- sent-II-d44-a3-q2 [^2]
- sent-II-d5-littera [^8]
- sent-II-d7-littera [^16]
- sent-III-d23-a1-q5 [^p485-3]
- sent-III-d30-a1-q5 [^19]
- sent-IV-d10-p2-a1-q4 [^21]
- sent-IV-d10-p2-a2-q2 [^4]
- sent-IV-d10-p2-a2-q2 [^8]
- sent-IV-d10-p2-a2-q2 [^10]
- sent-IV-d12-p1-littera [^12]
- sent-IV-d12-p1-littera [^18]
- sent-IV-d17-p2-a1-q1 [^19]
- sent-IV-d17-p3-a1-q2 [^1]
- sent-IV-d20-p2-a1-q6 [^12]
- sent-IV-d22-a3-q1 [^7]
- sent-IV-d23-a2-q1 [^12]
- sent-IV-d23-littera [^7]
- sent-IV-d24-p2-a1-q3 [^10]
- sent-IV-d24-p2-a1-q3 [^11]
- sent-IV-d26-a2-q2 [^17]
- sent-IV-d26-littera [^3]
- sent-IV-d26-littera [^5]
- sent-IV-d28-a1-q3 [^10]
- sent-IV-d3-p2-dubia [^p89-11]
- sent-IV-d41-littera [^p856-4]
