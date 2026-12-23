#!/usr/bin/env python3.11
"""Vol V apparatus integrity check.

`audit-apparatus-count.py` is BLIND to Vol V: that script counts footer-note
openers in the raw OCR, and Vol V's OCR renders every superscript numeral as a
punctuation glyph (^ ' ") — so there is nothing for it to match. This script
replaces it with checks that do not depend on the raw at all.

It verifies three things across `vol5/*.md`:

  1. LABEL PAIRING — every `[^id]:` definition in ## Apparatus has exactly one
     matching anchor in the ## Latin body and one in the ## English body.
     (A mismatch means an entry will render detached or silently vanish.)

  2. DUPLICATE DEFS — no `[^id]:` is defined twice in one file. Quaracchi
     restarts footnote numbering on every printed page, so bare numbers would
     collide; labels are page-qualified (`[^p214-5]`) to prevent exactly this.
     A duplicate silently drops an entry at render time.

  3. FOOTER OWNERSHIP — across all chunks, each printed page's notes must run
     1..N with no gaps and no page claimed twice for the same number. A GAP
     means a note is owned by nobody (the failure mode that cost Vol IV three
     whole registers); a DOUBLE means two chunks claim the same note.

Gaps at the TOP of a page's range are expected while work is in progress — the
last note(s) of a page are often forwarded to the next, not-yet-written chunk.
Those show as a trailing shortfall, not an interior gap, and are reported
separately as PENDING rather than as an error.

Usage:  python3.11 tools/check-vol5-apparatus.py [--expect-max PAGE=N ...]
Exit code is 1 if any interior gap, duplicate, double-claim, or pairing
mismatch is found; 0 otherwise.
"""
import glob
import os
import re
import sys
from collections import defaultdict

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOL5 = os.path.join(REPO_ROOT, "vol5")

# ⛔ KNOWN_TOTALS IS KEYED BY PRINTED PAGE, AND PRINTED PAGES COLLIDE ACROSS
# TOMES. Vol V's body opens at p. 3 and Vol VI's at p. 3 as well, so a single
# shared map would silently apply Vol V's total for p. 9 to Vol VI's p. 9 and
# report a clean verdict on a page it had never measured. The map is therefore
# PER VOLUME, selected by `--volume=volN` (default vol5), and so is the chunk
# directory. Extending to Vols VII-X = one more entry here.

# Printed-page → true total number of footer notes, where known from an
# eyes-on band read. Lets the script distinguish "still pending" from "lost".
KNOWN_TOTALS = {
    # QD de scientia Christi (pp. 3-43) — the work opens the volume.
    3: 9,
    4: 9,
    5: 7,
    6: 9,   # nn.1-6 Quaest. I, nn.7-9 Quaest. II; page fully consumed
    7: 11,
    8: 7,
    9: 6,
    10: 8,  # nn.1-7 Quaest. II, n.8 Quaest. III — both now spent (q3 landed)
    11: 10,
    12: 10,
    13: 8,   # n.5 runs over the gutter, left register into right
    14: 6,   # n.3 runs over the gutter
    15: 5,   # n.3 runs over the gutter
    16: 8,   # Quaest. III closes here under an ornamental rule; nothing forwarded
    17: 10,
    18: 9,
    19: 8,
    20: 10,
    21: 12,
    22: 8,
    23: 10,
    24: 9,   # n.9 BREAKS OFF at the foot and completes at the HEAD of p.25's
             # left register — the work's first PAGE-CROSSING runover. Counted
             # here, on the leaf where it opens.
    25: 9,   # opens with p.24 n.9's runover above n.1; n.9 in turn BREAKS OFF
             # and completes in the whole of p.26's left register.
    26: 7,   # its OWN numerals all stand in the RIGHT register — the left
             # register is entirely p.25 n.9's runover. Seven is not a miscount.
    27: 8,   # n.1 (the whole LEFT register, a full-column editorial note) is
             # Quaest. IV's; nn.2-8 are Quaest. V's -- picked up by bon-qsc-q5,
             # so the leaf is now complete.
    28: 8,   # n.5 runs over the gutter, left register into right
    29: 8,   # n.6 runs over the gutter, left register into right
    30: 9,
    31: 6,
    32: 9,   # n.1 is Quaest. V's (reply 18 closes across the top band of both
             # columns); nn.2-9 are Quaest. VI's -- picked up by bon-qsc-q6,
             # so the leaf is now complete. Same SHAPE as p.27, ratio 1/8.
    33: 12,  # n.8 runs over the gutter, left register into right
    34: 6,   # n.5 runs over the gutter, left register into right
    35: 7,   # n.4 runs over the gutter, left register into right
    36: 3,   # a short register: the leaf is almost all reply prose
    37: 7,   # BOUNDARY LEAF, and the work's LAST: nn.1-3 are Quaest. VI's
             # (reply 19.20 closes across the top band of both columns);
             # nn.4-7 are Quaest. VII's and are a legitimate forwarded
             # PENDING until bon-qsc-q7 lands. Ratio 3/4 -- a sixth boundary
             # and a sixth distinct ratio.
    38: 8,   # thirteen arguments and an EMPTY MARGIN; nn.1-4 left, 5-8 right
    39: 9,   # nn.1-5 left, 6-9 right; n.7 (Richard) is long but does not run over
    40: 6,   # nn.1-2 left, 3-6 right; n.2 runs over the gutter, left into right
    41: 3,   # n.1 left (with the `S. Bonav. - Tom. V.` signature line beneath
             # it, which is NOT apparatus), nn.2-3 right; signature `6` at foot
    42: 6,   # nn.1-2 left, 3-6 right
    43: 3,   # THE WORK'S LAST LEAF: body ends at ~20% of the leaf, no colophon,
             # ornamental rule at ~64%. n.3 is the work's longest single entry,
             # an editorial dissertation running over the gutter, left into
             # right -- but it fills a QUARTER of the leaf, not the half the
             # mini-pilot budgeted for. The COUNT of 3 was exact.

    # --- QD de mysterio Trinitatis (pp. 45-115) -------------------------------
    45: 6,   # THE WORK'S FIRST LEAF: display heading, proemium, QUAESTIO I and
             # ARTICULUS I headings all stand here, all unanchored. nn.1-4 left,
             # 5-6 right; n.4 runs over the gutter, left into right.
    46: 9,   # nn.1-5 left, 6-9 right; no runover
    47: 11,  # nn.1-5 left, 6-11 right; n.5 runs over the gutter, left into right
    48: 10,  # nn.1-4 left, 5-10 right; no runover
    49: 6,   # nn.1-4 left, 5-6 right; n.4 runs over the gutter, and the
             # `S. Bonav. - Tom. V.` signature line + gathering signature `7`
             # sit between its two halves, which are NOT apparatus
    50: 7,   # nn.1-3 left, 4-7 right; no runover
    51: 6,   # nn.1-5 are Art. I's, n.6 is Art. II's (anchors its arg. 1 at
             # `Matthaei ultimo`) -- PENDING until bon-qmt-q1-a2 lands.
             # !! n.1 IS PRINTED WITHOUT ITS NUMERAL (plate and raw agree); the
             # leaf carries six entries and this is n.1. Do not renumber.
             # RESOLVED 2026-09-05: bon-qmt-q1-a2 landed and owns n.6.
    52: 9,   # nn.1-5 left, 6-9 right; no runover
    53: 8,   # nn.1-4 left, 5-8 right; n.4 (Cicero on virtue) runs over the
             # gutter and completes at the head of the right block
    54: 7,   # nn.1-5 left, 6-7 right; no runover. n.5's anchor is in the RIGHT
             # column (`ad hoc`5) though the entry is printed in the left block
    55: 9,   # nn.1-3 left, 4-9 right; no runover
    56: 5,   # nn.1-3 left, 4-5 right; n.4 runs over the gutter
    57: 7,   # nn.1-3 left, 4-7 right; the `S. Bonav. - Tom. V.` signature line
             # (left) and the gathering signature `8` (right) are NOT apparatus
    58: 7,   # nn.1-3 left, 4-7 right; no runover. Article II closes mid-leaf
             # and QUAESTIO II opens on p.59, so nothing is forwarded
    59: 5,   # nn.1-2 left, 3-5 right; n.2 runs over the gutter. QUAESTIO II and
             # ARTICULUS I both open here, full measure across both columns;
             # neither heading nor either subtitle is anchored. Five body
             # anchors, five entries.
    60: 7,   # nn.1-5 left, 5-7 right; n.5 runs over the gutter
    61: 8,   # nn.1-5 left, 5-8 right; n.5 runs over the gutter. nn.1, 6 and 8
             # are back-references to pp. 13, 50 and 23, all three confirmed
             # against the built chunks
    62: 7,   # nn.1-2 left, 3-7 right; no runover
    63: 10,  # nn.1-2 ONLY are q2-a1's (anchors in reply 9 and reply 10);
             # ARTICULUS II opens full measure mid-leaf and nn.3-10 are
             # FORWARDED to bon-qmt-q2-a2, which picked them up
    64: 12,  # nn.1-6 left, 7-12 right; no runover. n.7's `c. 4.` settled at 6x
             # against the `(c. 11.)` on the same line; n.8's `nota 5` settled
             # by opening our own p.32 n.5 (Bernard, de Considerat. V.8)
    65: 5,   # nn.1-3 left, 4-5 right; no runover. The `S. Bonav. -- Tom. V.`
             # signature line and the gathering signature `9` print inside this
             # register and are NOT apparatus
    66: 6,   # nn.1-4 left, 4-6 right; n.4 runs over the gutter. n.3 is owned by
             # reply 4 on CONTENT (both its halves quote reply 4), not position
    67: 8,   # nn.1-4 left, 4-8 right; n.4 runs over the gutter. n.8 ends on a
             # trailing em-dash with nothing after it -- NOT a page-crossing
             # runover; p.68 opens with a fresh n.1
    68: 5,   # n.1 ONLY is q2-a2's (anchor in reply 18 at `cum` on the leaf's
             # first line); QUAESTIO III opens full measure mid-leaf and nn.2-5
             # are FORWARDED to bon-qmt-q3-a1. n.5 runs over the gutter (q3-a1's)
    69: 9,   # all nine are q3-a1's. n.4 (`Quaest. 2. a. 1.`) is the internal
             # cross-reference that names bon-qmt-q2-a1 by its own subject
    70: 7,   # all seven are q3-a1's. n.7 (`Quaest. 4. a. 1.`) is a FORWARD
             # internal cross-reference into a chunk not yet built
    71: 5,   # all five are q3-a1's. An ink SMEAR crosses two lines of the left
             # block; the type is present under it, so nothing is bracketed --
             # nn.1's digits were recovered from the cited targets
    72: 5,   # all five are q3-a1's. nn.4 and 5 SHARE ONE PRINTED LINE, so the
             # leaf shows four register lines for five entries
    73: 6,   # nn.1-4 ONLY are q3-a1's (n.1 anchors at the leaf's first word,
             # n.4 at the article's last); ARTICULUS II opens full measure
             # mid-leaf and nn.5-6 are FORWARDED to bon-qmt-q3-a2. n.2 runs
             # over the gutter (q3-a1's)
    74: 11,  # all eleven are q3-a2's; the leaf carries NO marginalia at all
    75: 8,   # all eight are q3-a2's (Contra series, CONCLUSIO, Respondeo)
    76: 4,   # all four are q3-a2's
    77: 6,   # all six are q3-a2's; reply 4 carries NO anchor, and the six
             # notes pair with replies 3, 5, 6, 7, 8, 9
    78: 4,   # ALL FOUR are q3-a2's, although QUAESTIO IV opens full measure
             # on the lower third of the leaf: its heading, subtitle and
             # opener are unanchored, so the leaf forwards BODY but no
             # register entry (split 4/0). n.4 RUNS OVER onto p.79 -- missed
             # when q3-a2 landed, found and repaired by q4-a1
    79: 12,  # all twelve are q4-a1's; the leaf's footer OPENS with the
             # unnumbered runover of p.78 n.4, and n.6 runs over the gutter.
             # Blocks 6/6 against anchors 7/5
    80: 11,  # all eleven are q4-a1's; n.11 RUNS OVER onto p.81.
             # Blocks 5/6 against anchors 7/4
    81: 7,   # all seven are q4-a1's; the footer opens with p.80 n.11's
             # runover, and n.3 runs over the gutter. Blocks and anchors agree
    82: 7,   # all seven are q4-a1's; n.5 runs over the gutter.
             # Blocks 5/2 against anchors 3/4
    83: 6,   # all six are q4-a1's; n.3 runs over the gutter
    84: 7,   # n.1 is q4-a1's -- and it anchors in the RIGHT body column, at
             # Art. I's last word; nn.2-7 forward to bon-qmt-q4-a2 (split 1/6)
    85: 8,   # all eight are q4-a2's; no runover, gutter or page. Register head
             # read from the top: n.1 is numbered and indented.
    86: 7,   # all seven are q4-a2's; no runover. Gutter 1369 -- colcrop's
             # default returns 1297 on a 362 px run, the work's worst default
             # failure; the run WIDTH is the tell, not the value.
    87: 5,   # nn.1-3 are q4-a2's (Art. II closes two-fifths down the RIGHT
             # column); nn.4-5 forward to bon-qmt-q5-a1 (boundary 8, split 3/2
             # by anchor against 1/4 by block). n.3 is `B E regula`, whose own
             # lemma IS the anchor word (reply 10's `a via` veritatis).
             # WARNING: Quaracchi's volume index gives Quaest. V Art. I as
             # pag. 86. It opens on 87. Neither number in an index line is
             # evidence; the raw band is (q4-a2 = L21831-L22321, exact).
    88: 11,  # all eleven are q5-a1's. Gutter 1381 (band 1353-1409, rule
             # island 1374-1386 peak 380 -- the inked-rule case; colcrop's
             # default 1383 on a sound 60 px run, the span's only clean one).
             # n.1 carries a COMPOSITOR'S BLANK inside the Boethius title
             # (`in < >o` for `in eo`): flanking letters at full strength
             # (min 51 / 31 against a line running 28-100), gap paper min 136,
             # lines below unbroken through the same pixel column, raw agrees.
             # Reproduced, not filled. n.2's `pag. 47, nota 11` (raw `pag. il,
             # nota II`) settled by the TARGET -- q1-a1 p.47 n.11 is the
             # Soliloquia note and it cites Anselm Monolog. c. 18, which is
             # this leaf's own n.9.
    89: 7,   # all seven are q5-a1's. Gutter 1157 (band 1132-1183, rule island
             # 1150-1165 peak 991, the most heavily inked in the work; default
             # 1156/53 px CONFIRMED, not corrected).
             # WARNING: the body carries EIGHT raised marker glyphs for SEVEN
             # entries, and the raw shows the same eight. The spurious one is
             # after Contra 4's `divinum esse`. It is killed by n.3's OWN TEXT
             # -- `A Boethio supra in arg. 9. datam` -- which cannot stand at
             # arg. 9 and therefore stands at Contra 11 (`per definitionem`),
             # fixing the sequence 7/9/11/13/14/16/17. All seven then confirmed
             # independently from content. A raw marker glyph is not an anchor.
    90: 4,   # all four are q5-a1's. Gutter 1380 (band 1354-1406, island
             # 1374-1385 peak 340; default 1381/56 px confirmed).
             # n.3's `supra pag. 21, nota 8` settled by the TARGET -- bon-qsc-q4
             # p.21 n.8 is the Aristotle the body quotes verbatim -- so the
             # 1-vs-4 question never reached the plate.
    91: 5,   # all five are q5-a1's. n.1 RUNS OVER THE GUTTER (Gilbert
             # Porretanus; tail set flush left at the head of the right block).
             # Gutter 1152 -- colcrop's default 1130 on a 15 px run is WRONG
             # BY 22 px; true band 1123-1182 (60 px), rule 1149-1154 peak 352.
             # n.4's `supra q. 4. a. 1.` (raw `q. i. a. I.`) settled by the
             # target's Respondeo, which IS the quantitas molis/virtutis
             # distinction reply 9 turns on.
    92: 6,   # all six are q5-a1's -- Art. I fills the leaf to the foot of both
             # columns. n.4 RUNS OVER THE GUTTER. Gutter 1406 -- colcrop's
             # default 1442 on a 2 px run is WRONG BY 36 px; true band
             # 1376-1436 (61 px), rule 1405-1409 peak 595.
             # n.4 is the work's sharpest 1-vs-4 calibration: `pag. 447` (raw
             # `ii7`, corrected at 4x against `(c. 4.)` and `text. 12.` on the
             # same line) and `pag. 81` (raw right, confirmed at 12x against
             # `nota 4.` three words later). Both digits on adjacent lines of
             # ONE note, going opposite ways.
             # BOUNDARY 9 (p. 93) IS A LEAF EDGE: ARTICULUS II. stands at the
             # very head of p. 93 and that leaf's register opens numbered and
             # indented, so q5-a1 forwards NOTHING, body or register.
    93: 8,   # all eight are q5-a2's -- ARTICULUS II. opens at the very head of
             # the leaf (boundary 9, a LEAF EDGE) and the article fills it.
             # n.1 (`cfr. supra pag. 89, nota 1.`) is an INBOUND reference into
             # q5-a1, verified to land on the Boethius definition.
             # Gutter 1188 -- colcrop's default 1214 on a 4 px run is WRONG BY
             # 26 px; true band 1159-1217 (59 px), rule 1184-1189 peak 1242,
             # the most heavily inked centre rule in the work.
             # Digits: n.3's `(c. 1.)` corrects the raw's `(c. 4.)`, n.8's
             # `d. II. c. 4. et 5.` corrects the raw's `d. 11, c. i. et 5`,
             # both against the true 4/true 1 pair standing four words apart
             # on n.2's own last line (`taph. tr. 4. c. 1.`).
    94: 9,   # all nine are q5-a2's. n.5 is the work's THIRD `fundam. N` site
             # (`fundam. 10.`) and ruling 5 is obeyed: `fundamentum 10`.
             # Gutter 1338 on a sound 61 px run -- the only leaf of the four
             # where colcrop's default was right, and the profile reproduced it.
    95: 8,   # all eight are q5-a2's. n.3 RUNS OVER THE GUTTER, breaking at
             # `sed quod` and completing flush left at the head of the right
             # block above n.4. Body raw for this leaf is DEGRADED and was
             # re-set from the plate. Gutter 1138 -- default 1163 on a 3 px
             # run, WRONG BY 25 px; band 1108-1168 (61 px), rule peak 643.
    96: 5,   # all five are q5-a2's -- BOUNDARY 10 FORWARDS IN THE BODY ONLY,
             # split 5/0. QUAESTIO VI., its subtitle and its UNANCHORED opener
             # stand on this leaf and belong to q6-a1; all five notes anchor in
             # Article II's replies 8, 9, 9, 11 and 11. Same shape as boundary 6
             # (p. 78), the work's second body-only forward.
             # Gutter 1391 for Article II's REGION -- the whole-leaf default
             # gave 1381 on a 3 px run with a 203 px window spread, because the
             # leaf stacks three regions. Region rows 0.06-0.63: band 1361-1422
             # (62 px), rule 1389-1394 peak 1028.
             # n.1's `pag. 14` (raw `pag. 1i`) settled by the TARGET -- qsc-q3
             # p.14 n.5 is the Sophistici Elenchi locus for figura dictionis --
             # and n.5's `pag. 71` by q3-a1 p.71 n.2, the Augustine the body
             # quotes. p.97's register opens numbered, so nothing forwards.
    97: 12,  # all twelve are q6-a1's -- ARTICULUS I. stands at the head of the
             # leaf. Block 5/7 (n.8 `Quaest. 5. a. 1.` set right-justified on
             # n.7's last line). Gutter 1131 (default 1118 on a 13 px run; band
             # 1103-1159, rule 1126-1136). nn.1-4, 6-8, 11-12 all confirmed by
             # TARGET (pag. 47 nn. 2 and 6, raw `i7`; I Sent. d.8 p.I a.2 q.1).
    98: 11,  # all eleven are q6-a1's -- 12 raised marks against 11 notes: the
             # tick after the second *dicas* (arg. 11) has no digit shape at 5x;
             # n.9 sits at *doctores*. n.8 `d. 45.` (raw `d. 43.`) by target.
             # Block 7/4, no runover. Gutter 1364 confirmed.
    99: 7,   # all seven are q6-a1's. Block 4/3. Gutter 1205 (default 1226 on a
             # 4 px run, 21 px out). Right column body raw degraded, re-set.
    100: 5,  # all five are q6-a1's. n.3 (Dionysius) RUNS OVER THE GUTTER, the
             # right block opening flush left `dit immensurabili`. n.4 is the
             # work's FOURTH `fundam. N` site (ruling 5). Gutter 1384 confirmed.
    101: 6,  # all six are q6-a1's. n.3 (Boethius) RUNS OVER THE GUTTER. n.1
             # prints `p. J.` -- a real J sort, as printed. Gutter 1161.
    102: 4,  # SHARED leaf -- BOUNDARY 11 FORWARDS, split 3/1. nn.1-3 are
             # q6-a1's (reply 13.14 *cogniti*, reply 15 *divina* -- n.2's variant
             # `G addit potentia vel` seats it; the mark after *quod* is below
             # the baseline -- and reply 17 *in hoc*); n.3 RUNS OVER THE GUTTER.
             # n.4 (Porphyry, at Art. II arg. 1 *genere*) is q6-a2's, and
             # itself runs onto p.103 (PAGE-CROSSING, ledgered by q6-a2).
             # Gutter 1419 for Art. I's REGION (rows 0.05-0.66; whole-leaf
             # default 1411 on 50 px); 1409 for Art. II's thin region below.
    103: 10, # all ten are q6-a2's. The register HEAD is p.102 n.4's runover,
             # unnumbered and FLUSH LEFT (`et... unde et priora`) -- its first
             # word lacks the `t` of *opor-tet*: first-ink x=155 against the
             # flush margin 146, paper before it min 229, the *e* min 67, so
             # the forme never carried the letter (reproduced, not filled).
             # Block 3/7. Gutter 1129 (63 px, sound).
    104: 7,  # all seven are q6-a2's. 8 raised marks against 7 notes: the dot
             # after *ab esse* has no digit shape at 5x. n.4 = *Hic desinunt
             # omnes codd., excepto D* -- from here the text rests on D alone.
             # n.4 RUNS OVER THE GUTTER (`tamen suppari manu`). Gutter 1371.
    105: 6,  # all six are q6-a2's. 7 marks against 6 notes: the stroke over
             # *ipsius* (reply 7) is not a digit. n.3 RUNS OVER THE GUTTER
             # (`dub. 4,` flush left; the `S. Bonav. -- Tom. V.` signature and
             # gathering signature `14` are not apparatus). Gutter 1140
             # (default 1139; centre rule peak 1304, the work's heaviest).
    106: 8,  # SHARED leaf -- BOUNDARY 12 FORWARDS, split 4/4. nn.1-4 are
             # q6-a2's (replies 9 *actus*, 10 *a*, 11 *ipsum*, 12 *partem*);
             # nn.5-8 are PENDING until bon-qmt-q7-a1 lands -- n.5 anchors
             # Quaestio VII's OPENER (*summa necessitas*), the work's second
             # anchored quaestio opener after p.59. Gutter 1421 for Art. II's
             # REGION (rows 0.03-0.42; whole-leaf default 1435 on 2 px).
             # nn.5-8 landed with bon-qmt-q7-a1 (opener *necessitas*, args 1-3
             # *necessarium*, *quod*, *huiusmodi*); Q. VII region gutter 1409.
    107: 12, # all twelve are q7-a1's. n.6 RUNS OVER THE GUTTER (`(X. c. 8.)`
             # flush left). Gutter 1145 (9 px skew; default 1133/41 px).
    108: 6,  # all six are q7-a1's. n.5 RUNS OVER THE GUTTER (`construere.`
             # flush left). Gutter 1390 (skewed leaf; default 1412/13 px).
    109: 7,  # SHARED leaf -- BOUNDARY 13 FORWARDS, split 6/1. nn.1-6 are
             # q7-a1's (replies 6-8); n.7 (*Orosium*, Art. II arg. 1) is
             # bon-qmt-q7-a2's (landed). n.3 RUNS OVER THE GUTTER.
             # Gutter 1162 for Art. I's REGION (rows 0.06-0.58); 1162 again
             # for Art. II's region (rows 0.705-0.775), measured by q7-a2.
    110: 10, # all ten are q7-a2's (args 2-8, Contra 1-2, Respondeo). Opens
             # numbered at n.1 -- no runover from p.109. Gutter 1387 (default
             # 1363/16 px).
    111: 5,  # all five are q7-a2's. n.2 RUNS OVER THE GUTTER (`dis [η. 58.`
             # flush left). n.1 = the vacando note (D potius legi deberet
             # vetando). Gutter 1194 (default 1161/2 px).
    112: 5,  # SHARED leaf -- BOUNDARY 14 FORWARDS, split 3/2. nn.1-3 are
             # q7-a2's (replies 6-8); nn.4-5 (Q. VIII args 1-2) are
             # bon-qmt-q8's (landed). n.3 RUNS OVER THE GUTTER. Gutter 1380
             # for Art. II's REGION (rows 0.05-0.50); 1387 for Q. VIII's
             # region (rows 0.62-0.685), measured by q8.
    113: 10, # all ten are q8's (arg 6, Sed contra 1-8). Opens numbered at
             # n.1 -- no runover from p.112. n.4 RUNS OVER THE GUTTER (`est
             # definire` flush left). Gutter 1156 (default 1127/3 px).
    114: 4,  # all four are q8's (Respondeo, Corollaria, reply 1.2). n.3 RUNS
             # OVER THE GUTTER (`interpretatur laborans` flush left). Gutter
             # 1403 (default sound, 59 px).
    115: 6,  # all six are q8's (replies 3-7). THE WORK'S LAST LEAF -- ends
             # with an ornamental rule, no colophon; p.116 blank. Gutter 1185
             # (default 1156/9 px).
    # --- De perfectione evangelica (bon-qpe-q1, pp. 117-124) ---
    117: 8,  # proemium n.1 (the work's textual note, codd. E D I) + Q. I args 1-6.
             # Gutter 1164.
    118: 9,  # args 7-15. n.5 RUNS OVER THE GUTTER (`dicitur:` flush left).
    119: 12, # args 16-25, Contra 1-3. Gutter 1176 (sound).
    120: 12, # Contra 4-14, Solutio. n.8 RUNS OVER THE GUTTER (`et vivens`).
    121: 8,  # Solutio. n.6 RUNS OVER THE GUTTER (`nalis primam`).
    122: 7,  # Solutio, reply 1. n.5 RUNS OVER THE GUTTER (`canonicum regularem`).
    123: 8,  # replies 1-6. n.4 RUNS OVER THE GUTTER (`cepta, quibus`).
    124: 5,  # SHARED leaf -- BOUNDARY 1 FORWARDS IN THE BODY ONLY, split 5/0: all
             # five are q1's (replies 8, 9, 11.12, 13.14, 15); Q. II heading +
             # opener unanchored. Gutter 1379 for Q. I's region (default 1389/17 px).
    # --- bon-qpe-q2-a1 (pp. 124-134) ---
    125: 10, # ARTICULUS I at the head (unanchored), args 1-10. n.5 RUNS OVER THE
             # GUTTER (`pro agentes`). Gutter 1158 (default 1130/3 px).
    126: 9,  # args 11-19. n.5 RUNS OVER THE GUTTER (`ed. Maurin. legit`).
    127: 9,  # args 20-28. n.6 RUNS OVER THE GUTTER (`aut parentibus`).
    128: 14, # args 30-32, Sed contra 1-10. n.8 RUNS OVER THE GUTTER (`Lombardo`).
    129: 7,  # Conclusio, Respondeo. Gutter 1139.
    130: 6,  # Respondeo, Epilogus, reply 1.
    131: 7,  # replies 1-3. n.5 RUNS OVER THE GUTTER (`loc.), est apud`). Gutter 1176.
    132: 6,  # replies 4-6. n.4 RUNS OVER THE GUTTER (`Lyrano ut`).
    133: 6,  # replies 6-9. n.4 RUNS OVER THE GUTTER (`secutionibus`).
    134: 8,  # SHARED leaf -- BOUNDARY 2 FORWARDS THE WHOLE REGISTER, split 0/8:
             # q2-a1's replies 9 (tail)-10 carry no anchor; n.1 is ART. II's
             # SUBTITLE (anchored), nn.2-8 its args 1-7. PENDING until q2-a2.
             # Gutter 1370 for Art. I's region.

    # --- bon-qpe-q2-a2 (pp. 134-155) -- the mendicancy articulus, Vol V's
    # largest chunk; p.134 above is its opening leaf, now CLOSED by q2-a2.
    135: 10, # args 8-13. n.4 RUNS OVER THE GUTTER. Gutter 1190.
    136: 8,  # args 14-20, Sed contra 1. n.4 RUNS OVER THE GUTTER; n.8 RUNS OVER
             # ONTO p.137 (PAGE-CROSSING). Gutter 1338.
    137: 7,  # Sed contra 2-10. n.5 RUNS OVER THE GUTTER. Gutter 1150. Signature
             # line `S. Bonav. -- Tom. V.` + gathering signature 18, not apparatus.
    138: 10, # Sed contra 11-21. n.10 RUNS OVER ONTO p.139 (PAGE-CROSSING).
    139: 9,  # Sed contra 22-37. Gutter 1192.
    140: 7,  # CONCLUSIO, Respondeo opens. Gutter 1367.
    141: 5,  # Respondeo. Gutter 1171 (default 1180/38 px rejected).
    142: 6,  # Respondeo ends, replies 1-3. Gutter 1366.
    143: 7,  # replies 4-7. Gutter 1176.
    144: 9,  # replies 8-10. Gutter 1334.
    145: 7,  # replies 11-13. n.5 RUNS OVER THE GUTTER. Gutter 1176. Signature
             # line `S. Bonav. -- Tom. V.`, not apparatus.
    146: 6,  # replies 13-16. n.4 RUNS OVER THE GUTTER. Gutter 1356.
    147: 9,  # replies 17-19 (n.9 is the leaf's last anchor, inside reply 19);
             # reply 20 opens below it and carries no anchor on this leaf.
             # n.5 RUNS OVER THE GUTTER. Gutter 1190.
    148: 5,  # reply 20 ends, Epilogus. n.5 RUNS OVER THE GUTTER and is the
             # chunk's largest entry (L's colophon + the William of Saint-Amour
             # animadversions). Gutter 1352.
    149: 6,  # REPLICATIO opens here, in-column small caps, UNANCHORED; its
             # opening sentence carries n.1. Censura I. n.3 RUNS OVER THE
             # GUTTER. Gutter 1169 (default 1155/38 px rejected).
    150: 8,  # Censura I ends, Censura II. n.4 RUNS OVER THE GUTTER.
             # Gutter 1381 -- the chunk's only SKEW leaf (~21 px drift).
    151: 9,  # Censura II ends, Censura III. n.4 RUNS OVER THE GUTTER. Gutter 1160.
    152: 10, # Censura III ends, Censura IV. No gutter runover. Gutter 1376
             # (default 1399/21 px was the right sub-band alone).
    153: 7,  # Censura IV ends, Censura V opens (its marginale misprints
             # `Censura quarta.`). n.5 RUNS OVER THE GUTTER. Gutter 1144.
             # Signature line + gathering signature 20, not apparatus.
    154: 9,  # Censura V, Epilogus totius quaestionis. Gutter 1420.
    155: 8,  # Censura V ends `Amen.`; the ARTICULUS CLOSES HERE. n.8 records the
             # ADDITAMENTUM, which begins below it and is NOT transcribed in this
             # chunk (see the chunk's Notes). Gutter 1158. BOUNDARY 3 (p.156) is a
             # LEAF EDGE: ARTICULUS III opens at the head of p.156 and q2-a2 owns
             # nothing of it.
    # bon-qpe-q2-a3 (Q. II Art. III, manual labour), pp. 156-165, 2026-09-16.
    156: 5,  # ARTICULUS III at the head; opener n.1 at quaeritur. The ADDITAMENTUM
             # fills the LEFT footer block and CLOSES at the head of the RIGHT block,
             # above nn.1-5; NOT transcribed (work-close gate). Gutter 1392.
    157: 8,  # Gutter 1208.
    158: 11, # CONTRA series opens. n.11 = ruling 5 (fundam. 15). Gutter 1343.
    159: 11, # Gutter 1229.
    160: 10, # CONCLUSIO + Respondeo. n.7 RUNS OVER THE GUTTER. Gutter 1334.
    161: 7,  # Signature line + gathering signature 21, not apparatus. Gutter 1237.
    162: 6,  # Replies begin (answer the OPENING series). n.4 RUNS OVER THE GUTTER.
             # Gutter 1361.
    163: 9,  # Gutter 1181.
    164: 8,  # Gutter 1339.
    165: 7,  # Articulus closes. n.5 RUNS OVER THE GUTTER. Gutter 1143 (default 4 px).
             # BOUNDARY 4 (p.166) is a LEAF EDGE, 0/10: QUAESTIO III at its head.
    # bon-qpe-q3-a1 (Q. III Art. I, De pudicitia coniugali), pp. 166-171, 2026-09-17.
    166: 10, # QUAESTIO III + opener (n.1 at agere) + ARTICULUS I. Gutter 1373.
    167: 14, # CONTRA series + CONCLUSIO + Respondeo. Gutter 1158.
    168: 14, # n.12 = ruling 5 (fundam. 3). Gutter 1443.
    169: 8,  # Replies begin (answer the CONTRA series). Gutter 1155.
    170: 6,  # n.3 RUNS OVER THE GUTTER. Gutter 1377.
    171: 8,  # BOUNDARY 5 SHARED LEAF, split 3/5: Art. I closes mid-leaf (nn.1-3);
             # ARTICULUS II (unanchored subtitle + opener) owns nn.4-8 -- landed in
             # bon-qpe-q3-a2. Gutter 1155.
    # bon-qpe-q3-a2 (Q. III Art. II, De continentia viduali), pp. 171-175, 2026-09-17.
    172: 13, # Fundamenta 6-10 + SED CONTRA 1-9 + CONCLUSIO + Respondeo. Gutter 1381
             # (default 1371 on a 14 px run sat on the left sub-band; midpoint adopted).
    173: 8,  # Epilogus + replies 1-4 (answer the SED CONTRA). Gutter 1173.
    174: 8,  # n.4 RUNS OVER THE GUTTER; n.4 = ruling 5 (II Sent. fundam. 3). Gutter 1364.
    175: 10, # BOUNDARY 6 SHARED LEAF, split 1/9: Art. II closes mid-leaf (n.1 at
             # apparebit, reply 9); ARTICULUS III (unanchored subtitle + opener) owns
             # nn.2-10 -- landed in bon-qpe-q3-a3; n.5 RUNS OVER THE GUTTER. Gutter 1169.
    # bon-qpe-q3-a3 (Q. III Art. III, De sanctimonia virginali), pp. 175-179, 2026-09-17.
    176: 12, # SED CONTRA 1-11 + CONCLUSIO + Respondeo. Gutter 1356 (default 1361 on a
             # 48 px run sat on the right sub-band; band midpoint adopted).
    177: 6,  # Respondeo cont. + Concedendum + replies 1 (answer the SED CONTRA); n.3 RUNS
             # OVER THE GUTTER. Gutter 1166.
    178: 9,  # Replies 1 (tail)-7. Gutter 1418.
    179: 9,  # BOUNDARY 7 SHARED LEAF, split 4/5: Art. III closes mid-leaf (nn.1-4, replies
             # 8-11); QUAESTIO IV (unanchored heading + opener) + ARTICULUS I (unanchored
             # subtitle) own nn.5-9 -- landed in bon-qpe-q4-a1; n.6 RUNS OVER THE GUTTER.
             # Gutter 1201 over Art. III's rows, 1192 over Q. IV's body.
    # bon-qpe-q4-a1 (Q. IV Art. I, De obedientia / iure naturali), pp. 179-183, 2026-09-17.
    180: 16, # Fundamenta 5 (tail)-10 + SED CONTRA 1-10; n.9 RUNS OVER THE GUTTER. Gutter 1427
             # (band midpoint; default 1425).
    181: 7,  # CONCLUSIO + Respondeo; n.3 RUNS OVER THE GUTTER; n.7 RUNS OVER THE PAGE into
             # the head of p.182's left block. Gutter 1208.
    182: 7,  # Respondeo (tail) + replies 1.2.3-9 (answer the SED CONTRA); n.3 RUNS OVER THE
             # GUTTER. Gutter 1401.
    183: 8,  # BOUNDARY 8 SHARED LEAF, split 1/7: Art. I closes mid-leaf (n.1 at virtutis,
             # reply 10); ARTICULUS II (unanchored subtitle + opener) owns nn.2-8 -- LANDED
             # with bon-qpe-q4-a2; n.4 RUNS OVER THE GUTTER (logged by q4-a2). Gutter 1195
             # over Art. I's rows, 1190 over Art. II's body.
    # bon-qpe-q4-a2 (Q. IV Art. II, votum obedientiae), pp. 183-189, 2026-09-17.
    184: 10, # Arguments 11-20 + SED CONTRA (13 fundamenta) 1-6. Gutter 1330 (band midpoint;
             # default 1336, ~6 px skew between the upper and lower regions).
    185: 10, # Fundamenta 7-13 + CONCLUSIO + Respondeo; n.7 RUNS OVER THE GUTTER. Gutter 1145
             # (band midpoint; default 1138).
    186: 9,  # Respondeo (tail) + replies 1-3 (answer the OPENING series); n.5 RUNS OVER THE
             # GUTTER. Gutter 1397.
    187: 6,  # Replies 3 (tail)-11; n.3 RUNS OVER THE GUTTER. Gutter 1141.
    188: 8,  # Replies 11 (tail)-17; n.4 RUNS OVER THE GUTTER. Gutter 1352 (the colcrop
             # default 1376 came off a 7 px run and was rejected).
    189: 6,  # BOUNDARY 9 SHARED LEAF, split 1/5: Art. II closes mid-leaf (n.1 at gubernantis,
             # reply 18); ARTICULUS III (unanchored subtitle, ANCHORED opener) owns nn.2-6 --
             # LANDED with bon-qpe-q4-a3. Gutter 1162 over Art. III's body.
    190: 8,  # Fundamenta 4 (tail)-12; n.5 RUNS OVER THE GUTTER. Gutter 1345.
    191: 6,  # Fundamenta 12 (tail)-14; n.2 RUNS OVER THE GUTTER. Gutter 1170.
    192: 13, # Fundamenta 15-24 + SED CONTRA 1-4; n.8 RUNS OVER THE GUTTER. Gutter 1347.
    193: 7,  # SED CONTRA 5-16 + CONCLUSIO + Respondeo. Gutter 1106.
    194: 10, # Respondeo (rationes 1-2); n.8 RUNS OVER THE GUTTER. Gutter 1410.
    195: 8,  # Respondeo (ratio 3) + Epilogus + reply 1; n.5 RUNS OVER THE GUTTER. Gutter 1152
             # (the colcrop default 1137 sat on the LEFT sub-band of a heavily inked rule,
             # 13 px run -- rejected).
    196: 10, # Replies 1 (tail)-8; NO runover (the left block closes complete at n.5's
             # "eodem modo explicatur."). Gutter 1410 (17 px SKEW; the default 1418 is the
             # foot of the leaf, not its body).
    197: 6,  # Replies 9-13; n.4 RUNS OVER THE GUTTER. Gutter 1165.
    198: 3,  # THE WORK'S LAST LEAF: replies 14-16, then an ornamental rule and NO colophon
             # (p.199 = the Breviloquium half-title). THREE numbered notes; the register also
             # carries an UNNUMBERED editorial closing note on the primacy and infallibility
             # of the Roman Pontiff, filling the rest of both blocks -- rendered as
             # [^p198-nota] per the frozen bon-sent-II-proem rule, and so not counted here.
             # Gutter 1350.
    205: 8,
    206: 11,
    207: 8,
    208: 7,   # prologue ends here; nothing forwarded
    201: 5,
    202: 10,
    203: 8,
    204: 9,   # nn.8-9 are § 3's — pending until prol-s3 lands
    210: 8,
    211: 7,
    212: 7,
    213: 7,
    214: 9,
    215: 6,
    216: 6,
    217: 7,
    218: 7,   # Pars I ends here; nothing forwarded
    219: 5,   # Pars II opens; nn.1-3 Cap. I, nn.4-5 Cap. II
    220: 6,   # nn.1-5 Cap. II, n.6 Cap. III
    221: 7,   # nn.1-3 Cap. III, nn.4-7 Cap. IV; page fully consumed
    222: 5,   # nn.1-2 Cap. IV (tail), nn.3-5 Cap. V
    223: 9,   # all nine Cap. V
    224: 8,   # nn.1-7 Cap. VI, n.8 Cap. VII
    225: 7,   # nn.1-4 Cap. VII, nn.5-7 Cap. VIII; page fully consumed
    226: 9,   # nn.1-5 Cap. VIII, nn.6-9 Cap. IX; page fully consumed
    227: 9,   # all nine Cap. IX; Cap. X opens on this page but claims no note
    228: 9,   # all nine Cap. X; page fully consumed
    229: 8,   # all eight Cap. XI; page fully consumed
    230: 7,   # n.1 Cap. XI, nn.2-7 Cap. XII; PARS II ends here, nothing forwarded
    231: 7,   # PARS III opens: nn.1-6 Cap. I, n.7 Cap. II (forwarded to p3-c2)
    232: 9,   # nn.1-7 Cap. II, nn.8-9 Cap. III (forwarded to p3-c3)
    233: 5,   # nn.1-3 Cap. III, nn.4-5 Cap. IV (forwarded to p3-c4)
    234: 9,   # nn.1-2 Cap. IV, nn.3-9 Cap. V; page fully consumed
    235: 7,   # n.1 Cap. V, nn.2-7 Cap. VI; page fully consumed
    236: 7,   # nn.1-6 Cap. VII, n.7 Cap. VIII (forwarded to p3-c8)
    237: 9,   # band-read while closing the p.236->p.237 runover test, then
              # re-read in full by p3-c8: nn.1-3 left block, nn.4-9 right,
              # but SIX of the nine (nn.1-6) anchor in the LEFT column -- a
              # three-note UNDERRUN of the column division. Capp. VIII AND IX
              # both sit on this page, yet ALL NINE notes are Cap. VIII's;
              # Cap. IX claims none. Page fully consumed by p3-c8.
    238: 8,   # band-read in full by p3-c9: nn.1-4 left block (n.4 broken
              # MID-WORD at "Amor ergo... fu-"), right block opens with n.4's
              # unnumbered continuation then nn.5-8. Anchors track the blocks
              # exactly here (nn.1-4 left, nn.5-8 right) -- a COINCIDENCE page
              # whose split falls INSIDE a note, the p.236 shape repeated.
              # nn.1-7 Cap. IX, n.8 Cap. X (forwarded to p3-c10).
    239: 9,   # band-read in full by p3-c10: nn.1-4 left block (n.4 broken at a
              # WORD boundary at "...II. Sent. d. 35. per totam, ubi etiam"),
              # right block opens with n.4's unnumbered continuation then
              # nn.5-9. But nn.1-6 ALL anchor in the LEFT column, so nn.5-6
              # anchor left and print right -- a one-note OVERRUN on top of a
              # split falling INSIDE a note. All nine are Cap. X's; the page is
              # fully consumed by p3-c10 and nothing is forwarded.
    240: 9,   # band-read in full by p3-c11: nn.1-4 left block (n.4 broken at a
              # PUNCTUATION boundary, after the colon of "Ibid. III. c. 3. n. 7:"),
              # right block opens with n.4's unnumbered continuation then nn.5-9.
              # Anchors and blocks COINCIDE exactly here (nn.1-4 left, nn.5-9
              # right) -- the p.238 shape, not p.239's overrun. All nine are
              # Cap. XI's; page fully consumed by p3-c11.
    241: 10,  # band-read in full by p3-c11, but split by PARS, not by block:
              # left block nn.1-5 (+ the printer's signature), right block
              # nn.6-10, both closing complete. nn.1-2 anchor in Pars III
              # Cap. XI's closing paragraph (owned by p3-c11); nn.3-10 anchor
              # in PARS QUARTA Cap. I and are a legitimate forwarded PENDING
              # until bon-brev-p4-c1 lands (which it now has).
    242: 6,   # band-read in full by p4-c1, split by CAPITULUM, not by block:
              # left block nn.1-4 with n.4 broken off MID-WORD at "-- Pro his ta-",
              # right block opening UNNUMBERED with "men 1, 2, 3 cum pluribus
              # codd. ..." then nn.5-6. nn.1-2 anchor in Pars IV Cap. I (owned by
              # p4-c1); nn.3-6 anchor in Cap. II and are a legitimate forwarded
              # PENDING until bon-brev-p4-c2 lands (which it now has). The p.242
              # GUTTER RUNOVER is POSITIVE and is logged on p4-c2's ledger line.
    243: 9,   # band-read in full by p4-c2, split by CAPITULUM, and the division
              # falls INSIDE the left block: left block nn.1-5 with n.5 broken
              # off at a WORD boundary ("...decet eius nec operari, quod"),
              # right block opening UNNUMBERED with "etiam paulo post omittitur
              # a pluribus codd. ..." then nn.6-9. nn.1-3 anchor in Cap. II
              # (owned by p4-c2); nn.4-9 anchor in Cap. III and are a legitimate
              # forwarded PENDING until bon-brev-p4-c3 lands. The p.243 GUTTER
              # RUNOVER is POSITIVE and is p4-c3's to render and to log.
              # CLOSED by bon-brev-p4-c3, which owns nn.4-9 and logs the gutter.
    244: 7,   # band-read in full by p4-c3, split by CAPITULUM one note ABOVE a
              # block break that is itself inside a note: left block nn.1-3 with
              # n.3 broken off at a WORD boundary INSIDE A SQUARE-BRACKETED
              # LEMMA ("-- Superius pro a principio [2 cum aliquot"), right block
              # opening UNNUMBERED with "codd. a primo principio] Vat., 1 et 3
              # in principio, ..." then nn.4-7. nn.1-2 anchor in Cap. III (owned
              # by p4-c3); nn.3-7 anchor in Cap. IV and are a legitimate
              # forwarded PENDING until bon-brev-p4-c4 lands. The p.244 GUTTER
              # RUNOVER is POSITIVE and is p4-c4's to render and to log.
              # CLOSED by bon-brev-p4-c4, which owns nn.3-7 and logs the gutter.
    245: 9,   # band-read in full by p4-c4, split by CAPITULUM and by BLOCK at
              # the SAME point -- the first COINCIDENCE page in Pars IV: left
              # block nn.1-4 closing complete ("... et 2 inter."), right block
              # opening NUMBERED at n.5 and carrying nn.5-9. nn.1-4 anchor in
              # Cap. IV (owned by p4-c4); nn.5-9 anchor in Cap. V and are a
              # legitimate forwarded PENDING until bon-brev-p4-c5 lands. The
              # p.245 GUTTER RUNOVER is NEGATIVE, closed from both sides by
              # p4-c4; the p.245 -> p.246 test is negative from the p.245 side
              # only and stays open.
              # CLOSED by bon-brev-p4-c5, which owns nn.5-9. NOTE the ANCHOR
              # split is 6/3 (nn.1-6 left, nn.7-9 right) against the 4/5 BLOCK
              # split -- the block break falls TWO NOTES ABOVE the anchor break,
              # the mirror of p.244. The p.245 -> p.246 test is CLOSED NEGATIVE
              # from the p.246 side by p4-c5.
    246: 9,   # band-read in full by p4-c5. A TRUE COINCIDENCE PAGE: anchors 5/4
              # (nn.1-5 left column, all Cap. V; nn.6-9 right column, all
              # Cap. VI), blocks 5/4 at the same point, and the Cap. V / Cap. VI
              # boundary between nn.5 and 6. Left block opens NUMBERED at n.1
              # ("Rom. 9, 5. ..."), closing the p.245 -> p.246 test NEGATIVE;
              # right block opens NUMBERED at n.6, so the p.246 GUTTER RUNOVER
              # is NEGATIVE (both logged by p4-c5). nn.1-5 anchor in Cap. V
              # (owned by p4-c5); nn.6-9 anchor in Cap. VI and are a legitimate
              # forwarded PENDING until bon-brev-p4-c6 lands. ** n.9 BREAKS OFF
              # at "-- Post pauca pro potest": the p.246 -> p.247 PAGE-CROSSING
              # RUNOVER IS POSITIVE and is p4-c6's to render and to log. **
              # CLOSED by bon-brev-p4-c6, which owns nn.6-9 and logs the
              # page-crossing runover.
    247: 8,   # band-read in full by p4-c6, split by CAPITULUM one note BELOW a
              # block break that coincides with the anchor break: left block
              # opens UNNUMBERED with p.246 n.9's tail ("A possunt, et habent
              # pro habet. Subinde cum A B C F G I K L M N O et 2 vocibus
              # dupliciter cognosci interseruimus esse et.") then nn.1-4,
              # closing complete; right block opens NUMBERED at n.5 and carries
              # nn.5-8, closing complete. Anchors 4/4 (nn.1-4 left, nn.5-8
              # right) = blocks 4/4, but the Cap. VI / Cap. VII boundary falls
              # BETWEEN nn.5 AND 6, i.e. inside the right block: n.5 anchors in
              # Cap. VI (owned by p4-c6) and nn.6-8 anchor in Cap. VII and are
              # a legitimate forwarded PENDING until bon-brev-p4-c7 lands. The
              # p.247 GUTTER RUNOVER is NEGATIVE (logged by p4-c6); the
              # p.247 -> p.248 test is negative from the p.247 side only and
              # stays open for p4-c7, which owns n.8. The unnumbered
              # continuation is p.246 n.9's tail and is NOT counted here.
              # CLOSED NEGATIVE from the p.248 side by p4-c7: p.248's left
              # block opens NUMBERED at n.1 ("Cfr. supra c. 5, ...").
    248: 8,   # band-read in full by p4-c7. The BLOCK SPLIT FALLS INSIDE n.5,
              # the note whose anchor stands first in the right column, so the
              # same entry supplies the left block's last line and the right
              # block's first: left block carries nn.1-4 complete then breaks
              # off inside n.5 at "Isai. 26, 12: Domine, dabis pacem nobis;
              # omnia enim"; right block opens UNNUMBERED with n.5's tail
              # ("opera nostra operatus es nobis. -- Seq. locus est Ps. 15, 2.
              # -- Cfr. III. Sent. d. 20. q. 3. seq. et IV. Sent. d. 15. p. I.
              # q. 1.") then nn.6-8, closing complete. So the p.248 GUTTER
              # RUNOVER is POSITIVE (logged by p4-c7, which owns n.5). Anchors
              # 4/4 (nn.1-4 left, nn.5-8 right); blocks 4.5/3.5; and the
              # Cap. VII / Cap. VIII boundary falls BETWEEN nn.5 AND 6, so
              # nn.1-5 are owned by p4-c7 and nn.6-8 anchor in Cap. VIII and
              # are a legitimate forwarded PENDING until bon-brev-p4-c8 lands.
              # The p.248 -> p.249 test is negative from the p.248 side only
              # (right block ends complete at n.8) and stays open for p4-c8,
              # which owns n.8. The unnumbered continuation is n.5's own tail
              # and is NOT counted as a separate entry.
    249: 8,   # band-read in full by p4-c8. Same shape as p.248 but shifted one
              # note: the BLOCK SPLIT FALLS INSIDE n.6, whose anchor is ALREADY
              # in the right column, so the runover crosses the gutter in the
              # same direction the anchor did. Left block carries nn.1-5
              # complete then breaks off MID-WORD inside n.6 at "Hugo a S. Vict.
              # in Libello de Quatuor Voluntat. in Chri-"; right block opens
              # UNNUMBERED with n.6's tail ("sto. In textu originali plura
              # interseruntur. Cfr. I. Sent. d. 48. a. 2. q. 2. in corp. et
              # III. Sent. d. 17. a. 4. q. 3. in corp.") then nn.7-8, closing
              # complete. So the p.249 GUTTER RUNOVER is POSITIVE (logged by
              # p4-c8, which owns n.6). Anchors 5/3 (nn.1-5 left, nn.6-8
              # right); blocks 5.5/2.5; and the Cap. VIII / Cap. IX boundary
              # falls BETWEEN nn.6 AND 7, matching neither split, so nn.1-6 are
              # owned by p4-c8 and nn.7-8 anchor in Cap. IX and are a
              # legitimate forwarded PENDING until bon-brev-p4-c9 lands.
              # The p.248 -> p.249 test is CLOSED NEGATIVE by p4-c8: p.249's
              # left block opens NUMBERED at n.1 ("A Boethio, de Una Persona
              # et duabus naturis, c. 8."). The p.249 -> p.250 test is negative
              # from the p.249 side only and stays open for p4-c9, which owns
              # n.8. NOTE: the printer's signature "S. Bonav. -- Tom. V."
              # returns here at the foot of the LEFT block (last seen p.241)
              # and the quire signature "32" stands at the foot of the RIGHT
              # block. NEITHER is an entry, and the printer's signature sits
              # exactly where n.6's missing text would otherwise be looked for.
    250: 9,   # band-read in full by p4-c9. A NEW CONFIGURATION: the Cap. IX /
              # Cap. X boundary FALLS ON THIS PAGE (Cap. X opens part-way down
              # the right column) but ALL NINE notes anchor in Cap. IX, so the
              # capitulum line sits BELOW the whole register and the page is
              # owned entire by ONE chunk. Anchors 5/4 (nn.1-5 left, nn.6-9
              # right); blocks 2.5/6.5 -- the left block carries nn.1-2 then
              # breaks off INSIDE n.3 at "Immediate post respicitur Ps. 68, 5:
              # Quae", a WORD BOUNDARY INSIDE A QUOTED VERSE; the right block
              # opens UNNUMBERED with n.3's tail ("non rapui tunc exsolvebam.
              # Cfr. August. in hunc loc., ex quo quaedam referuntur II. Sent.
              # lit. Magistri, d. XXII. c. 4.") then nn.4-9, closing complete.
              # So the p.250 GUTTER RUNOVER is POSITIVE (logged by p4-c9) and
              # the block line stands TWO NOTES ABOVE the anchor line -- the
              # widest three-line spread yet. The unnumbered continuation is
              # n.3's own tail and is NOT a separate entry. The p.249 -> p.250
              # test is CLOSED NEGATIVE by p4-c9: p.250's left block opens
              # NUMBERED at n.1 ("Epist. I. Ioan. 3, 16."). The p.250 -> p.251
              # test is negative from the p.250 side only and stays open for
              # p4-c10. Neither the printer's signature nor a quire signature
              # falls on p.250.
    251: 7,   # band-read in full by p4-c10, which owns ALL SEVEN. p.251 is
              # Cap. X entire, top to bottom -- no capitulum line on the page,
              # and the only running head in Pars IV that is simply correct.
              # Anchors 3/4 (nn.1-3 left, nn.4-7 right); blocks 3.5/3.5 -- the
              # left block carries nn.1-3 then breaks off INSIDE n.4 at "Iuxta
              # August., Enarrat.", a word boundary that SPLITS A WORK'S TITLE
              # (Enarrationes in Psalmos); the right block opens UNNUMBERED
              # with n.4's tail ("in Ps. 149, 6. n. 12, et Isidor., XVIII.
              # Etymolog. c. 6, ...") then nn.5-7, closing complete. So the
              # p.251 GUTTER RUNOVER is POSITIVE (logged by p4-c10) and the
              # block line falls INSIDE the note whose anchor stands FIRST in
              # the second column -- the p.248 configuration, second instance.
              # The unnumbered continuation is n.4's own tail and is NOT a
              # separate entry. The p.250 -> p.251 test is CLOSED NEGATIVE by
              # p4-c10: p.251's left block opens NUMBERED at n.1 ("Cfr. Marc.
              # 16, 19."). Neither signature falls on p.251.
    252: 6,   # band-read in full by p4-c10, which owns n.1 ONLY. The PARS IV /
              # PARS V boundary falls on this page: Cap. X's tail runs across
              # the top of both columns, then the full-width PARS QUINTA
              # display heading. Register splits 1/5 by pars -- the most
              # lopsided division in Pars IV. n.1 ("Epist. I. Cor. 12, 8-11.")
              # anchors on "prout vult" in Cap. X; nn.2-6 anchor in PARS V
              # Cap. I and are FORWARDED to bon-brev-p5-c1 as a PENDING.
              # Blocks 3/3 (nn.1-3 left, nn.4-6 right). The p.251 -> p.252
              # test is CLOSED NEGATIVE by p4-c10 (p.252's left block opens
              # NUMBERED at n.1), as is p.252's own gutter test (right block
              # opens NUMBERED at n.4). The p.252 -> p.253 test is NOT run --
              # p.253 is not imaged -- and is forwarded to p5-c1.
    253: 9,   # band-read in full by p5-c1, split by CAPITULUM: anchors 4/5
              # (nn.1-4 Cap. I, nn.5-9 Cap. II) but blocks 6/3 (nn.1-6 left,
              # nn.7-9 right), so the BLOCK line stands TWO NOTES BELOW the
              # anchor line -- the mirror of p.245, and the first page on which
              # the capitulum line agrees with the anchor line while the block
              # line disagrees with both. nn.1-4 anchor in Pars V Cap. I (owned
              # by p5-c1); nn.5-9 anchor in Cap. II and are a legitimate
              # forwarded PENDING until bon-brev-p5-c2 lands. The p.252 ->
              # p.253 test is CLOSED NEGATIVE by p5-c1 (left block opens
              # NUMBERED at n.1), as is p.253's own gutter test (right block
              # opens NUMBERED at n.7). n.9 BREAKS OFF MID-WORD at the page
              # foot ("Gen. 15, 1: Ego [Deus] pro-"), so p.253 -> p.254 is a
              # POSITIVE page-crossing runover for p5-c2 to close and log.
    254: 6,   # band-read in full by p5-c2. A FIFTEENTH CONFIGURATION and the
              # mirror of pp.248/251: anchors 3/3 (nn.1-3 left, nn.4-6 right)
              # and the BLOCK SPLIT FALLS INSIDE n.3, whose anchor stands LAST
              # in the FIRST column -- so the runover crosses the gutter in the
              # direction OPPOSITE to its own anchor, where on pp.248/251 it
              # crossed in the same direction. The block line and the anchor
              # line COINCIDE; the CAPITULUM line stands ONE NOTE BELOW both,
              # falling between nn.4 and 5. BOTH blocks open UNNUMBERED on this
              # page and neither opener is an entry: the left block opens with
              # p.253 n.9's tail ("tector tuus sum et merces tua magna nimis.
              # -- Mox pro et propria 1 ex propria, ...") -- which CLOSES the
              # p.253 -> p.254 page-crossing runover POSITIVE, the halves
              # meeting exactly where Gen. 15, 1 says they must, at "pro-" /
              # "tector" (logged as p.253 n.9:page on p5-c2's ledger line) --
              # and the right block opens with n.3's own tail ("pro digni;
              # subinde pro augmentandi et infundentis plures codd. augendi et
              # influentis."), n.3 having broken off at a word boundary INSIDE
              # AN EDITORIAL LEMMA, stopping ON the variant ("Inferius edd.,
              # excepta 2, cum pluribus codd. condigni"), so the p.254 GUTTER
              # RUNOVER is POSITIVE (logged as p.254 n.3:gutter by p5-c2).
              # nn.1-4 anchor in Pars V Cap. II (owned by p5-c2); nn.5-6 anchor
              # in Cap. III and are a legitimate forwarded PENDING until
              # bon-brev-p5-c3 lands. The p.254 -> p.255 test is NOT p5-c2's --
              # Cap. II closes part-way down p.254's right column and Cap. III
              # opens below it -- and belongs to p5-c3, which owns n.6.
              # Neither the printer's signature nor a quire signature falls on
              # p.254; the next is due around p.257.
    255: 10,  # band-read in full by p5-c3, which owns ALL TEN: no capitulum
              # boundary falls on p.255, so a page whose register is undivided
              # sits between two pages whose registers are not. A SIXTEENTH
              # CONFIGURATION, and the SECOND OCCURRENCE of p.253's shape:
              # anchors divide 6/4 (nn.1-6 left, nn.7-10 right) while the
              # BLOCKS divide 8/2 with the split falling INSIDE n.8 -- so the
              # left block OVERRUNS the anchor line by two whole notes and then
              # by half of a third. Unlike p.253, where the overrunning notes
              # were the FIRST two of the page, here they are the LAST two of an
              # eight-entry block, so no seam is visible in the register.
              # n.8 breaks off at a FULL STOP on a half-entry that reads as a
              # complete citation ("Serm. 169. (alias 15. de Verbis Apostoli)
              # c. 11. n. 13.") and the right block opens UNNUMBERED with its
              # continuation ("Cfr. tom. IV. pag. 327, nota 2. -- Seq. locus est
              # Rom. 9, 16. ..."), so the p.255 GUTTER RUNOVER is POSITIVE
              # (logged as p.255 n.8:gutter by p5-c3), confirmed three ways:
              # no numeral on the opener, "Seq. locus est" naming Rom. 9, 16
              # which IS the body's next italic quotation, and the grammar.
              # BOTH page-crossing tests on this leaf-pair are NEGATIVE: p.255's
              # left block opens NUMBERED ("1 Secundum Ambros. supra pag. 237,
              # nota 4. allegatum."), closing p.254 -> p.255, and p.256's left
              # block opens NUMBERED ("1 De his agitur hic et 2 seqq. capp."),
              # closing p.255 -> p.256. Nothing is forwarded out of p5-c3:
              # p.256's register is Cap. IV's entire, because Cap. III's two
              # closing lines at the head of p.256's left column carry NO anchor
              # -- verified negatively on the band. Neither the printer's
              # signature nor a quire signature falls on p.255 or p.256; both
              # last fell on p.249 and are now overdue.
    256: 6,   # band-read in full by p5-c4, which owns ALL SIX. The Cap. III /
              # Cap. IV boundary falls two lines below the top of the LEFT
              # column and the register is nonetheless undivided -- the mirror
              # of p.250, and the negative that establishes it (Cap. III's two
              # surviving lines carry no anchor) was re-derived by p5-c4 rather
              # than adopted from p5-c3's hand-off. Anchors divide 3/3 (nn.1-3
              # left, nn.4-6 right) while the BLOCKS divide 4/2, so the left
              # block OVERRUNS the anchor line by exactly ONE note (n.4 prints
              # left, anchors right) -- p.243's shape, in its second occurrence.
              # The p.256 GUTTER RUNOVER is NEGATIVE: the left block ends
              # complete at n.4 ("Cfr. III. Sent. d. 34. p. I. a. 1. q. 1.")
              # and the right block opens NUMBERED ("5 Vide supra p. I. c. 6.").
              # Neither signature falls on p.256.
    257: 9,   # band-read in full by p5-c4, which owns n.1 ONLY. The Cap. IV /
              # Cap. V boundary falls part-way down the LEFT column, between
              # nn.1 and 2 -- matching NEITHER the anchor split (3/6: nn.1-3
              # left, nn.4-9 right) NOR the block split (5/4), so all three
              # lines are distinct. The left block's five-note OVERRUN of the
              # anchor line by TWO notes is the THIRD occurrence of p.253's and
              # p.255's shape, the first configuration in the corpus to reach
              # three. nn.2-9 are FORWARDED to p5-c5 (Pars V Cap. V).
              # The p.256 -> p.257 page-crossing runover is NEGATIVE: p.256's
              # right block ends complete at n.6 and p.257's left block opens
              # NUMBERED ("1 Cfr. III. Sent. d. 23. a. 2. q. 5."). p.257's own
              # gutter test was run and is likewise NEGATIVE (left block ends
              # complete at n.5, right block opens NUMBERED with n.6), but it
              # is p5-c5's to LOG, not p5-c4's -- p5-c5 owns eight of the nine.
              # *** THE PRINTER'S SIGNATURE "S. Bonav. -- Tom. V." STANDS ON
              # p.257, unnumbered, on its own line at the foot of the LEFT
              # block below n.5 -- first appearance since p.249, exactly the
              # ~8-leaf cadence p5-c3 predicted. The quire signature "33"
              # stands below n.9 at the foot of the RIGHT block. NEITHER IS AN
              # ENTRY: p.257's register is NINE, and a reader counting block
              # lines rather than numerals would reach ten.
    258: 7,   # band-read in full by p5-c5, which owns nn.1-4. A NINETEENTH
              # configuration and the MIRROR of p.245's: anchors divide 4/3
              # (nn.1-4 LEFT, nn.5-7 RIGHT) while the BLOCKS divide 2/5, so the
              # block break stands TWO NOTES ABOVE the anchor break -- and the
              # CAPITULUM line (Cap. V / Cap. VI, which falls at the TOP of the
              # RIGHT column) coincides EXACTLY with the anchor line while
              # dissenting from the block line. n.2 is a single entry filling
              # most of the left block (Origen + Hugh of St Victor + Gregory,
              # an Additamentum in all but name), which is WHY the block break
              # sits so high: block extent is a function of entry LENGTH, not
              # of anchor count. nn.5-7 are FORWARDED to p5-c6 (Pars V Cap. VI).
              # The p.257 -> p.258 page-crossing runover is NEGATIVE (p.257's
              # right block ends complete at n.9 with the quire signature "33"
              # below it, and p.258's left block opens NUMBERED with n.1);
              # p.258's own gutter test is NEGATIVE too (left block ends
              # complete at n.2, right block opens NUMBERED with n.3).
    259: 9,   # band-read in full by p5-c6, which owns ALL NINE: p.259 is Pars V
              # Cap. VI from its first line to its last, so there is NO capitulum
              # line on this page at all. A TWENTIETH configuration: anchors
              # divide 4/5 (nn.1-4 LEFT column, nn.5-9 RIGHT) while the BLOCKS
              # divide 5/4 (nn.1-5 LEFT, nn.6-9 RIGHT), so the block break
              # stands ONE NOTE BELOW the anchor break -- and the dissenting
              # note, n.5, is precisely the one that then RUNS OVER the gutter,
              # broken at "G substituit quam pro" and completed unnumbered at
              # the head of the right block ("quod. Superius pro hanc vallem
              # I K L M O P hac valle ..."). So one entry is physically present
              # in BOTH blocks while anchoring in a column it does not print
              # under. The p.258 -> p.259 page-crossing runover is NEGATIVE
              # (p.258's right block ends complete at n.7 and p.259's left block
              # opens NUMBERED with n.1).
    260: 7,   # band-read in full by p5-c6, which owns nn.1-3. Split by
              # CAPITULUM: the Cap. VI / Cap. VII heading stands about two-thirds
              # down the LEFT column, and nn.1-3 anchor above it (Cap. VI),
              # nn.4-7 below it (Cap. VII, FORWARDED to p5-c7).
              # *** CORRECTED by p5-c7 from the band: n.4's ANCHOR is in the
              # LEFT column (on "orationis dominicae", six lines below the
              # Cap. VII heading), which p5-c6's own hand-off states. So
              # anchors divide 4/3, blocks divide 3/4, and the capitulum line
              # falls between nn.3 and 4 -- THREE LINES, THREE POSITIONS. The
              # earlier "all three lines coincide, for the first time in
              # Pars V" claim is WITHDRAWN. nn.5-7 anchor in the RIGHT column
              # (on "fundamenta", "universalis", "obsequium Christi"), all
              # three read by p5-c7. n.3 RUNS OVER the gutter (broken at
              # "ubi in textu verba", completed unnumbered at the head of the
              # right block with "Dionysii de raptu in caliginem ..."), and it
              # belongs to p5-c6 because its ANCHOR is Cap. VI's, even though
              # the block it completes in carries four of p5-c7's notes. The
              # p.259 -> p.260 page-crossing runover is NEGATIVE (p.259's right
              # block ends complete at n.9 "Gal. 5, 22. seq." and p.260's left
              # block opens NUMBERED with n.1).
    261: 9,   # band-read in full by p5-c7, which owns nn.1-5. Split by
              # CAPITULUM: the Cap. VII / Cap. VIII heading stands about
              # one-third down the RIGHT column, and nn.1-5 anchor above it
              # (Cap. VII), nn.6-9 below it (Cap. VIII, FORWARDED to p5-c8).
              # Anchors divide 4/5, blocks divide 5/4, and the capitulum line
              # falls between nn.5 and 6 -- THREE LINES, THREE POSITIONS, the
              # exact mirror of p.260 (there the capitulum line sits ON the
              # anchor break; here it sits ON the block break). The dissenting
              # note is n.5, whose anchor is on Cap. VII's LAST line in the
              # RIGHT column while its entry prints in the LEFT block -- the
              # same geometry as p.259 n.5, but this one does NOT run over.
              # BOTH runover tests NEGATIVE: p.260 -> p.261 (p.260's right
              # block ends complete at n.7 "plures codd. improbatae)." and
              # p.261's left block opens NUMBERED with n.1) and p.261's own
              # gutter (left block ends complete at n.5 "substituit
              # aedificatione." and the right block opens NUMBERED with n.6).
    262: 7,   # band-read in full by p5-c8, which owns nn.1-3. Split by
              # CAPITULUM: Cap. VIII ends at the FOOT of the LEFT column and
              # the Cap. IX heading stands at the very TOP of the RIGHT column,
              # so nn.1-3 anchor in Cap. VIII (on "pondus mentis", "simul et
              # ordinate", "Dominus orat", all three read on the band) and
              # nn.4-7 in Cap. IX (FORWARDED to p5-c9; nn.4-5 anchors read on
              # the band at "digito Dei" and "qui vult esse perfectus", nn.6-7
              # anchors left UNREAD and deliberately NOT inferred).
              # Anchors divide 3/4, blocks divide 3/4, and the capitulum line
              # falls between nn.3 and 4 -- all THREE LINES COINCIDE on this
              # leaf, with no dissenting note anywhere on it. Derived from
              # p5-c8's own per-note list; the mechanism is that the capitulum
              # boundary here IS the column boundary, so the three structures
              # are measured against one physical line. NO claim is made that
              # this is a first for Pars V -- that would need pp.252-259's
              # anchors re-derived, which p5-c8 did not do (cf. the withdrawn
              # p.260 claim above). BOTH runover tests NEGATIVE: p.261 -> p.262
              # (p.261's right block ends complete at n.9 "excepta 2, quatuor
              # tanquam." and p.262's left block opens NUMBERED with n.1) and
              # p.262's own gutter (left block ends complete at n.3 "perperam
              # Quae universitas." and the right block opens NUMBERED with n.4
              # "Exod. 31, 18.").
    263: 8,   # band-read in full by p5-c9, which owns nn.1-6. THE PAGE WAS
              # NEVER IMAGED BEFORE THIS CHUNK -- extracted at 450 dpi and
              # measured fresh (gutter 1195). Split by CAPITULUM: Cap. IX runs
              # from the head of the left column to about 55% down the RIGHT
              # column, where the Cap. X heading stands, so nn.1-6 anchor in
              # Cap. IX (on "ista vivificans", "ius suum unicuique reddere"
              # [marker INSIDE the guillemets], "debetur veracitas", "non
              # concupisces rem alienam", "superbiae vitae", "verum etiam
              # abundantem" -- all six read on the band) and nn.7-8 in Cap. X
              # (FORWARDED to p5-c10; both anchors READ on the band, at
              # "petitio decentium a Deo" and "donum perfectum", neither
              # inferred). Anchors divide 4/4 and blocks divide 4/4, but the
              # CAPITULUM LINE falls between nn.6 and 7 -- two notes below
              # both, because Cap. X opens INSIDE the right column rather than
              # at its head. So two of the three lines coincide and the third
              # dissents by two: the exact inverse of p.262, where the
              # capitulum boundary WAS the column boundary. Derived from
              # p5-c9's own per-note list; NO claim is made about how often
              # this shape has occurred in Pars V, which would need pp.252-261
              # re-derived. ONE runover POSITIVE, one NEGATIVE: p.263's own
              # gutter is POSITIVE (n.4 breaks at "Sub-" at the foot of the
              # left block and resumes UNNUMBERED at "inde" at the head of the
              # right; logged as p.263 n.4:gutter) while p.262 -> p.263 is
              # NEGATIVE (p.262's right block ends complete at n.7 "Inferius
              # pro documentorum E mandatorum." and p.263's left block opens
              # NUMBERED with n.1 "Epist. II. Cor. 3, 6:").
              # CLOSED by bon-brev-p5-c10, which owns nn.7-8. Both forwarded
              # anchors HELD; ONE forwarded DETAIL did not -- p5-c9's
              # transcription italicised "verum" in "sicut est summe verum et
              # bonum in se ipso", and the plate sets it ROMAN (only
              # "misericors" and "iustum" are italic). Corrected in p5-c10.
    264: 6,   # band-read in full by p5-c10, which owns ALL SIX. THE PAGE WAS
              # NEVER IMAGED BEFORE THIS CHUNK -- extracted at 450 dpi and
              # measured fresh (gutter 1365, band midpoint; the tool's default
              # 1367 came off a 53 px run and the 45-92% window is UNSAFE on
              # this leaf because both body columns END at ~66% of page height,
              # so six lower windows returned 237-457 px blow-outs). NO
              # capitulum line on the leaf: Cap. X is the only capitulum on it.
              # Anchors divide 2/4 (nn.1-2 LEFT column on "per sensum verborum"
              # and "sunt septem", nn.3-6 RIGHT on "cum dicitur: Fiat voluntas
              # tua", "universaliter", "ut apparebit inferius", "septies in
              # die") against a 3/3 BLOCK split -- n.3's anchor is on the
              # SECOND body line of the RIGHT column while its entry prints in
              # the LEFT block, a one-note overrun of the left block past the
              # column division. NOTHING IS FORWARDED: Cap. X, and with it
              # PARS V, closes about 66% down p.264's right column, fixed
              # POSITIVELY from the full-width "PARS SEXTA. / De medicina
              # sacramentali." display heading standing at the HEAD of p.265
              # (which BREAKS the precedent of PARS QUARTA and PARS QUINTA,
              # both of which opened part-way down a leaf). ALL THREE runover
              # tests NEGATIVE, each closed from both sides: p.263 -> p.264
              # (p.263 R block ends complete at n.8 "...omittunt miseriam."
              # and p.264 L block opens NUMBERED "Cfr. IV. Sent. d. 15."),
              # p.264's own gutter (L block ends complete at n.3 "D F G M U et
              # 2 subditur." and R block opens NUMBERED at n.4 "F N utiliter."),
              # and p.264 -> p.265 (p.264 R block ends complete at n.6 "Psalm.
              # 118, 164." and p.265 L block opens NUMBERED "Isidor., VI.
              # Etymolog. c. 19. n. 40."). p.265's register is SIX and is
              # PARS VI's entire -- it is deliberately NOT entered here; it is
              # bon-brev-p6-c1's to read and to own. The printer's signature
              # "S. Bonav. -- Tom. V." and the quire signature "34" both stand
              # on p.265 (not on p.264); neither is an entry and neither is
              # counted.
    265: 6,   # band-read in full by p6-c1, which owns ALL SIX. PARS VI's
              # opening leaf: the full-width "PARS SEXTA. / De medicina
              # sacramentali." display heading stands at the HEAD of the page,
              # so the whole leaf is Cap. I and no Pars V text is on it.
              # Gutter 1150 (per-column ink profile: blank band x=1125-1177,
              # printed column rule inked at x=1142-1159 peaking on x=1151,
              # band midpoint 1151; the tool's no-constant default of 1121 on
              # a 4 px run is a LOUD failure and was rejected). ANCHORS DIVIDE
              # 3/3 AGAINST A 2/4 BLOCK SPLIT: nn.1-3 anchor in the LEFT column
              # ("operatur", "quia divinum", "a sensibus carnis") and nn.4-6 in
              # the RIGHT ("sanetur et curetur", "gratiae vasa", "Sacramentis"),
              # while the LEFT footer block holds only nn.1-2 and the RIGHT
              # block opens at n.3 -- i.e. n.3's entry prints one block to the
              # RIGHT of its anchor's column, the mirror of p.264's overrun.
              # Both runover tests NEGATIVE, each closed from both sides:
              # p.265's own gutter (L block ends complete at n.2 "...I K L O U
              # disponit." and R block opens NUMBERED "Cfr. supra p. III.
              # c. 3.") and p.265 -> p.266 (p.265 R block ends complete at n.6
              # "...substituimus potentiam pro gratiam." and p.266 L block
              # opens NUMBERED "Secundum Aristot., II. de Anima, text. 49.").
              # p.266's register is NOT entered here: p6-c1 owns only p.266
              # n.1 (anchor "a forma et a fine", LEFT column, inside Cap. I's
              # tail); nn.2 ff. anchor in Cap. II and are a legitimate
              # forwarded PENDING until bon-brev-p6-c2 lands, which must also
              # log p.266's POSITIVE gutter runover (n.3 breaks at a comma on
              # "...vitium editionis," and continues unnumbered in the right
              # block).
    266: 6,   # band-read in full by p6-c2, which owns nn.2-6; n.1 is p6-c1's
              # (anchor "a forma et a fine", LEFT column, in Cap. I's tail).
              # Gutter 1422, re-derived here rather than adopted (per-column
              # ink profile: near-zero band x=1398-1446, printed column rule
              # inked at x=1413-1431 peaking 517 rows on x=1415, midpoint
              # 1422; the tool's default 1425 on a 53 px run stays REJECTED).
              # THE BLOCK SPLIT IS 3/3 AND THE ANCHOR SPLIT IS 2/4, AND THEY
              # ARE NOT THE SAME 3/3: nn.1-2 anchor in the LEFT column
              # ("a forma et a fine", "virtute efficaciora") and nn.3-6 in the
              # RIGHT ("evidentior appareret", "sicut dicit Hugo", "veritatis
              # et gratiae", "exercerent imperfectos"), while the LEFT footer
              # block holds nn.1-3 and the RIGHT block opens with n.3's
              # UNNUMBERED continuation before nn.4-6. n.3 therefore straddles
              # both: anchor in the right column, entry beginning in the left
              # block -- p.266's own gutter runover, POSITIVE, logged by p6-c2
              # as `p.266 n.3:gutter` (breaks at a comma on "...vitium
              # editionis," and resumes at "quam, relictis codicibus...").
              # The p.266 -> p.267 page-crossing test is NEGATIVE, closed from
              # both sides (p.266 R block ends complete at n.6 "...in libertate
              # spiritus ambulare permittit." and p.267 L block opens NUMBERED
              # "Cfr. IV. Sent. d. 1. p. I. q. 2. ad 4"). p.267's register is
              # NOT entered here: p6-c2 owns only nn.1-2 (anchors "de
              # longinquo" and "et pleniori", both LEFT column, in Cap. II's
              # tail); nn.3 ff. anchor in Cap. III and are a legitimate
              # forwarded PENDING until bon-brev-p6-c3 lands, which must also
              # log p.267's own POSITIVE gutter runover (n.4 breaks at a comma
              # on "...post reparativum Vat.," and continues unnumbered in the
              # right block).
    267: 8,   # band-read in full by p6-c3, which owns nn.3-8; nn.1-2 are
              # p6-c2's (anchors "de longinquo" and "et pleniori", both LEFT
              # column, in Cap. II's tail). Gutter 1163, re-derived by p6-c3
              # from the tool's own default plus an eleven-window sweep: nine
              # sound windows 1161-1169 on runs 58-63 px, while the 15-35% and
              # 25-45% windows blew out to 387 px and 119 px runs on Cap. III's
              # heading and were discarded. Figure for figure the value p6-c2
              # reached independently by the ink profile (near-zero band
              # x=1137-1190, column rule x=1159-1171, midpoint 1163).
              # THE BLOCK SPLIT AND THE ANCHOR SPLIT ARE BOTH 4/4 AND ON THIS
              # LEAF THEY COINCIDE: nn.1-4 anchor in the LEFT column ("de
              # longinquo", "et pleniori", "resurrectionis universalis", "Dei
              # virtus et sapientia") and nn.5-8 in the RIGHT ("conservatio
              # introductae salutis", "sicut dicit Hieronymus", "complementum
              # et summa", "castrorum acies ordinata"), while the LEFT footer
              # block holds nn.1-4 and the RIGHT block opens with n.4's
              # UNNUMBERED continuation before nn.5-8. This coincidence is a
              # fact about THIS leaf only -- p.266, one leaf back, ran 3/3
              # against 2/4 -- and nothing may be predicted from it.
              # p.267's own gutter runover is POSITIVE and is logged by p6-c3
              # as `p.267 n.4:gutter` (n.4 breaks at a comma on "...Superius
              # post reparativum Vat.," and the right block resumes UNNUMBERED
              # at "1 et 3 addunt et curativum nostrorum morborum..."). The
              # p.267 -> p.268 page-crossing test is NEGATIVE, closed from both
              # sides (p.267 R block ends complete at n.8 "Cantic. 6, 3. et 9."
              # and p.268 L block opens NUMBERED "Eph. 5, 32: Sacramentum hoc
              # magnum est."). p.268's register is NOT entered here: p6-c3 owns
              # only p.268 n.1 (anchor "sit Sacramentum magnum", LEFT column,
              # in Cap. III's closing period); nn.2 ff. anchor in Cap. IV and
              # are a legitimate forwarded PENDING until bon-brev-p6-c4 lands,
              # which must also run p.268's own gutter test and re-derive n.3's
              # long "d. 3 ... d. 26" chain, the densest 1/4 risk in Pars VI.
    268: 8,   # band-read in full by p6-c4, which owns nn.2-8; n.1 is p6-c3's
              # (anchor "sit Sacramentum magnum", LEFT column, in Cap. III's
              # closing period). Gutter 1370, re-derived by p6-c4 from scratch
              # rather than adopted: the tool's default 1374 on a 49 px run
              # stays REJECTED, five windows blow out on the Cap. IV heading,
              # and an independent per-column ink profile over rows 35-85%
              # reproduced p6-c3's band edges digit for digit (near-zero band
              # x=1341-1400, printed column rule inked x=1367-1373 peaking 176
              # rows on x=1369, midpoint 1370).
              # THE BLOCK SPLIT IS 4/4 AND THE ANCHOR SPLIT IS 3/5, AND THEY DO
              # NOT COINCIDE: nn.1-3 anchor in the LEFT column ("sit
              # Sacramentum magnum", "novi testamenti mediator", "et etiam
              # primus suscepit") and nn.4-8 in the RIGHT ("via, veritas et
              # vita", "in quantum incarnatum", "plenum gratiae et veritatis",
              # "absque omni fictione", "ex diversis Evangelii locis"), while
              # the LEFT footer block holds nn.1-4 and the RIGHT block opens
              # with n.4's UNNUMBERED continuation before nn.5-8. n.4 therefore
              # straddles: anchor in the right column, entry begun in the left
              # block. ONE LEAF BACK p.267 ran 4/4 against 4/4; the same block
              # shape over two different anchor splits is why block, column and
              # capitulum structure stay three independent things.
              # p.268's own gutter runover is POSITIVE and is logged by p6-c4
              # as `p.268 n.4:gutter`. NOTE THE FORM: n.4 ends the left block
              # with a COMPLETED SENTENCE ("...A S beneficia.") and continues
              # unnumbered at the head of the right block ("Subinde pro
              # repararetur 2 cum pluribus codd. reparetur, et E perveniatur
              # pro perveniretur.") -- the apparatus-level case of the frozen
              # rule that a grammatically complete tail is not evidence a unit
              # ended. p6-c3 read the left block as ending "COMPLETE" here and
              # correctly declined to log the test, not having read the right
              # block. The p.268 -> p.269 page-crossing test is NEGATIVE,
              # closed from both sides (p.268 R block ends complete at n.8
              # "- Matth. 19, 4. seqq." and p.269 L block opens NUMBERED "Cap.
              # 6, 13. - Ibid. 10, 13..."). p.269's register is NOT entered
              # here: p6-c4 owns only p.269 nn.1-2 (anchors "sicut dicitur in
              # Marco" and "et ceteris publicando", both LEFT column, inside
              # Cap. IV's Pro thesi 3 period); nn.3 ff. anchor in Cap. V and
              # are a legitimate forwarded PENDING until bon-brev-p6-c5 lands,
              # which must also run p.269's own gutter test (forwarded UNLOGGED
              # -- the left block breaks off mid-word inside n.4 at "...ubi de
              # in-", but n.4 is Cap. V's) and the p.269 -> p.270 test.
    269: 8,   # band-read in full by p6-c5, which owns nn.3-8; nn.1-2 are
              # p6-c4's (anchors "sicut dicitur in Marco" and "et ceteris
              # publicando", both LEFT column, inside Cap. IV's Pro thesi 3
              # period). Gutter 1186, RE-DERIVED by p6-c5 from scratch rather
              # than adopted: the tool's default 1185 sits on a 59 px run, one
              # pixel below the trust floor, six windows blow out (146-394 px)
              # on the Cap. V heading and the short right-column footer, six
              # survivors agree 1185-1188 on runs 61-64 px, and an independent
              # per-column ink profile over rows 35-85% reproduced p6-c4's band
              # edges digit for digit (near-zero band x=1156-1215, printed
              # column rule inked x=1183-1189 peaking 767 rows on x=1186,
              # midpoint 1185.5 -> 1186). The heavy rule is WHY the default run
              # is pinched to 59 px.
              # THE BLOCK SPLIT IS 4/4 AND THE ANCHOR SPLIT IS 3/5, AND THEY DO
              # NOT COINCIDE -- the same shape p.268 showed one leaf back.
              # nn.1-3 anchor in the LEFT column ("sicut dicitur in Marco",
              # "et ceteris publicando", "requiritur ordo sacerdotalis") and
              # nn.4-8 in the RIGHT ("dispensentur secundum veritatem",
              # "quia in quantum Deus et homo", "operatus est enim salutem",
              # "et ex intentione", "media mediocribus"), while the LEFT footer
              # block holds nn.1-4 and the RIGHT block opens with n.4's
              # UNNUMBERED continuation before nn.5-8. The Cap. IV/Cap. V
              # boundary falls INSIDE the left block, between nn.2 and 3 --
              # block, column and capitulum structure, three independent things
              # again on one leaf.
              # p.269's own gutter runover is POSITIVE and is logged by p6-c5
              # as `p.269 n.4:gutter`. NOTE THE FORM, which is NOT p.268's:
              # n.4 breaks off MID-WORD AND HYPHENATED at the left block's foot
              # ("...ubi de in-") and continues unnumbered at the head of the
              # right block ("tentione; d. 5. a. 1. et 2, ubi de ministro
              # baptismi..."). p6-c4 forwarded this test UNLOGGED, having read
              # only the left side; p6-c5 closed it from BOTH sides. The
              # p.269 -> p.270 page-crossing test is NEGATIVE, closed from both
              # sides (p.269 R block ends complete at n.8 "Vat., 1 et 3
              # mediis." and p.270 L block opens NUMBERED "Eccle. 9, 1.").
    270: 5,   # band-read in full by p6-c5, which owns only nn.1-2 (anchors
              # "utrum amore, an odio dignus sit" and "Unde Augustinus contra
              # Donatistas", both LEFT column, inside Cap. V's Postremo
              # period); nn.3-5 anchor in Cap. VI in the RIGHT column and are a
              # legitimate forwarded PENDING until bon-brev-p6-c6 lands.
              # Gutter 1373, SETTLED FRESH with no constant on a leaf that had
              # not been imaged: default 1374 on a 59 px run, four windows blow
              # out (93-305 px) -- three of them on the Cap. VI heading set
              # mid-right-column, the p.263 failure mode exactly -- eight
              # survivors agree 1371-1373 on runs 61-64 px, and the ink profile
              # fixes the near-zero band at x=1344-1402 with the printed column
              # rule at x=1371-1376 peaking 573 rows on x=1372 (midpoint 1373).
              # p.270 REPEATS p.269's straddle in the same place: n.4's entry
              # begins in the LEFT block, breaks off mid-quotation at "quod
              # baptismus sit fundamentum omnium", and continues unnumbered at
              # the head of the RIGHT block, while its anchor is in the right
              # column. p.270's own gutter runover is therefore POSITIVE, but
              # n.4 is Cap. VI's and p6-c5 forwarded the test UNLOGGED rather
              # than double-logging someone else's runover. p6-c6 CLOSED that
              # test from both sides and logged it as `p.270 n.4:gutter`; the
              # page is now fully consumed (nn.1-2 p6-c5, nn.3-5 p6-c6, with
              # n.4 anchoring on "non fuisse factum" and n.5 on "potissime
              # tamen hoc observare debet", both first-read by p6-c6, which the
              # hand-off had explicitly declined to claim).
    271: 8,   # band-read in full by p6-c6, which owns nn.1-4; nn.5-8 anchor in
              # Cap. VII in the RIGHT column and are a legitimate forwarded
              # PENDING until bon-brev-p6-c7 lands.
              # Gutter 1202, SETTLED FRESH with no constant on a leaf that had
              # not been imaged: default 1204 on a 61 px run -- inside the sound
              # band for the first time in this quire, and still not adopted on
              # its own showing -- ONE window blows out (15-35% -> 1271 on a
              # 204 px run, on Cap. VI's "Rursus" opening and the Pro thesi 2
              # gloss), twelve survivors run 1200-1204 on runs 60-64 px with the
              # value drifting monotonically down the leaf (page skew, not
              # disagreement), and the ink profile fixes the near-zero band at
              # x=1173-1232 (60 px) with the printed column rule at x=1200-1206
              # peaking 541 rows on x=1202 (band midpoint 1202.5) -> 1202.
              # The rule inked more lightly here (541 rows against p.269's 767
              # and p.270's 573), which is WHY this default was not pinched.
              # THE BLOCK SPLIT IS 4/4 AND THE ANCHOR SPLIT IS 3/5, AND THEY DO
              # NOT COINCIDE -- the same shape as pp. 268 and 269, with p.270
              # between them NOT sharing it. Left block nn.1-4, ALL COMPLETE,
              # no straddle; right block nn.5-8. Anchors: nn.1-3 LEFT column
              # ("quaedam etiam", "videlicet in acie", "qui ad pugnandum"),
              # nn.4-8 RIGHT ("debet poena imponi" and Cap. VII's). n.4 is the
              # divergence: its entry closes the LEFT block, its anchor is in
              # the RIGHT column. The Cap. VI / Cap. VII boundary falls exactly
              # AT the block break, between nn.4 and 5 -- a coincidence on this
              # leaf, not a rule; it fell inside the left block one leaf back.
              # p.271's own gutter test is NEGATIVE and is logged by p6-c6
              # (left block ends complete at n.4 "multi codd. sua, 2 alia.",
              # right block opens NUMBERED at "C I K L M O V cuiuslibet."), as
              # is the p.270 -> p.271 page-crossing test, also NEGATIVE (p.270's
              # right block ends complete at n.5 "in hoc." and p.271's left
              # block opens NUMBERED at "Ed. 1 addit quae."). p6-c7 MUST NOT
              # re-log either.
    272: 8,   # band-read in full by p6-c7, which owns nn.1-7; n.8 anchors in
              # Cap. VIII ("audacter et publice confitendum", RIGHT column) and
              # is a legitimate forwarded PENDING until bon-brev-p6-c8 lands.
              # Gutter 1326, SETTLED FRESH with no constant on a leaf that had
              # not been imaged: default 1326 on a 62 px run, and still not
              # adopted on its own showing. SEVEN of twelve windows blow out
              # (1401/223, 1401/222, 1340/95, 1333/246, 1347/106, 1256/336,
              # 1224/271, 1224/272) -- the heaviest crop in Pars VI, because the
              # Cap. VIII heading is set mid-right-column at ~40% AND the left
              # column runs short of the right. The five survivors agree to
              # 4 px (1322/65, 1326/63, 1326/64, 1326/64, 1326/62), and the ink
              # profile fixes the near-zero band at x=1296-1357 (62 px) with the
              # printed column rule at x=1323-1328 peaking 220 rows on x=1327
              # (band midpoint 1326.5) -> 1326. The rule inked LIGHTLY here
              # (220 rows against p.271's 541 and p.270's 573), which is WHY
              # this default was not pinched.
              # BLOCK SPLIT 5/3 AND ANCHOR SPLIT 5/3 -- THEY COINCIDE, AND THE
              # CAPITULUM BOUNDARY DOES NOT FALL AT EITHER. Left block nn.1-5
              # with n.5 STRADDLING the gutter; right block n.5's unnumbered
              # continuation, then nn.6-8. Anchors: nn.1-5 LEFT column, nn.6-8
              # RIGHT. The Cap. VII / Cap. VIII boundary falls two notes lower
              # than the block break, INSIDE the right block between nn.7 and 8.
              # The 4/4-block-vs-3/5-anchor shape of pp.268, 269 and 271 does
              # NOT recur here.
              # p.272's own gutter test is POSITIVE and is logged by p6-c7 as
              # `p.272 n.5:gutter` (n.5 breaks off at "Vat., 1 et 3 addunt seu"
              # and the right block opens UNNUMBERED with "diaphaneitate.");
              # the p.271 -> p.272 page-crossing test is NEGATIVE and is also
              # closed by p6-c7 (p.271's right block ends complete at n.8
              # "neque deficiunt in necessariis." and p.272's left block opens
              # NUMBERED at "Epist. I. Cor. 15, 4."). p6-c8 MUST NOT re-log
              # either.
    273: 7,   # band-read in full by p6-c8, which owns nn.1-6; n.7 anchors in
              # Cap. IX ("super panem scilicet: Hoc est corpus meum", RIGHT
              # column) and is a legitimate forwarded PENDING until
              # bon-brev-p6-c9 lands.
              # Gutter 1164, SETTLED FRESH with no constant on a leaf that had
              # not been imaged, and THE DEFAULT WAS REJECTED: colcrop returns
              # 1161 on a 54 px run, below the 60 px trust floor. Two windows
              # blow out (1283/283, 1241/201); the TEN survivors run 1172/62,
              # 1170/63, 1169/61, 1167/60, 1164/59, 1164/59, 1163/60, 1161/59,
              # 1159/59, 1158/61 -- a 14 px spread that drifts MONOTONICALLY
              # down the leaf, i.e. page skew, not disagreement. The ink profile
              # fixes the blank band at x~1138-1189 with the printed column rule
              # inside it as a SKEWED island (x~1164-1171 in the upper body rows,
              # x~1156-1161 in the lower) peaking 382 rows; band midpoint 1163.5,
              # rule centre ~1164 -> 1164 adopted. The rule inked HEAVILY here
              # (382 rows against p.272's 220), which is WHY the default was
              # pinched.
              # BLOCK SPLIT 5/3, ANCHOR SPLIT 4/3 -- THEY DO NOT COINCIDE, AND
              # THE CAPITULUM BOUNDARY FALLS AT NEITHER. Left block nn.1-5 with
              # n.5 STRADDLING the gutter; right block n.5's unnumbered
              # continuation, then nn.6-7. Anchors: nn.1-4 LEFT column, nn.5-7
              # RIGHT -- so n.5's ENTRY is in the left block while its ANCHOR is
              # in the right column. The Cap. VIII / Cap. IX boundary falls one
              # note lower still, between nn.6 and 7 inside the right block:
              # three different places. p.272's coincident 5/3 did NOT propagate.
              # p.273's own gutter test is POSITIVE and is logged by p6-c8 as
              # `p.273 n.5:gutter` (n.5 breaks off at "Subinde pro propulsandam
              # I M O V" and the right block opens UNNUMBERED with
              # "propellendam, L repellendam"); the p.272 -> p.273 page-crossing
              # test is NEGATIVE and is also closed by p6-c8 (p.272's right block
              # ends complete at n.8 "Post crucis aliqui codd. addunt et." and
              # p.273's left block opens NUMBERED at "De hac veritatis
              # definitione cfr. tom. I. pag. 707, nota 5."). p6-c9 MUST NOT
              # re-log either.
              # NOTE: p.273 carries the printer's signature "S. Bonav. - Tom. V."
              # at the foot of the left block and the quire number 35 at the foot
              # of the right; neither is a footer entry.
    274: 8,   # band-read in full by p6-c9, which owns ALL EIGHT -- the first leaf
              # in Pars VI that no capitulum boundary touches at all.
              # Gutter 1403, SETTLED FRESH with no constant on a leaf that had not
              # been imaged, and THE DEFAULT WAS NOT ADOPTED ON ITS OWN SHOWING:
              # colcrop returns 1403 on a pinched 56 px run. ONE window blows out
              # (70-89% -> 1261/341 px); the ELEVEN survivors run 1399/64, 1399/64,
              # 1399/64, 1401/60, 1403/60, 1403/60, 1404/62, 1405/63, 1404/63,
              # 1405/60, 1404/57 -- a 6 px spread drifting MONOTONICALLY UP the
              # leaf, i.e. page skew in the OPPOSITE direction from p.273's, not
              # disagreement. The ink profile fixes the near-zero band at
              # x=1372-1432 with Quaracchi's printed column rule inside it at
              # x=1398-1405 peaking 871 rows on x=1403 -- BY FAR the heaviest
              # inking measured anywhere in Pars VI (p.273's 382, p.272's 220),
              # and precisely why the default run came back pinched. Band midpoint
              # 1402, rule centre 1403 -> 1403 adopted.
              # BLOCK SPLIT 5/3 AND ANCHOR SPLIT 5/3 -- THEY COINCIDE, AND THERE
              # IS NO CAPITULUM BREAK ON THE LEAF. Left block nn.1-5 with n.5
              # STRADDLING the gutter; right block n.5's unnumbered continuation,
              # then nn.6-8. Anchors: nn.1-5 LEFT column, nn.6-8 RIGHT.
              # p.274's own gutter test is POSITIVE and is logged by p6-c9 as
              # `p.274 n.5:gutter` (n.5 breaks off at "ut nos redimeret etc. --"
              # and the right block opens UNNUMBERED with "Pro ad finem plures
              # codd. in finem."); the p.273 -> p.274 page-crossing test is
              # NEGATIVE and is also closed by p6-c9 (p.273's right block ends
              # complete at n.7 "Vat., 1 et 3 addunt nec localiter." with the
              # quire number 35 beneath, and p.274's left block opens NUMBERED at
              # "Epist. I. Cor. 11, 29."). p6-c10 MUST NOT re-log either.
              # NOTE: p.274's LEFT COLUMN FOOT carries a large blank of some
              # fifteen lines. It is NOT a boundary.
    275: 7,   # band-read in full by p6-c9, which owns nn.1-4; nn.5-7 anchor in
              # Cap. X and are legitimate forwarded PENDINGs until bon-brev-p6-c10
              # lands. n.5 anchors on Cap. X's "secunda tabula post naufragium" in
              # the LEFT column; nn.6-7 fall in the RIGHT column, which p6-c9 did
              # not set -- their column is INFERRED, not read.
              # Gutter 1145, SETTLED FRESH, AND THE DEFAULT WAS REJECTED OUTRIGHT:
              # colcrop returns 1127 on an 18 px run, three px above the tool's own
              # 15 px failure flag. The windows FORK: the EIGHT sound upper windows
              # run 1156/62, 1156/61, 1155/60, 1154/61, 1152/60, 1151/60, 1148/59,
              # 1147/59 (a 9 px MONOTONIC drift), while the FOUR lower windows
              # collapse to 1129/23, 1124/28, 1124/27, 1123/26 and are discarded.
              # The ink profile explains the fork: the blank band runs x~1119-1170
              # with the printed column rule inside it as a SKEWED island moving
              # from x~1152-1158 in the upper body rows to x~1138-1150 in the
              # lower, peaking 372-447 rows -- so low on the leaf the rule sits
              # well right of centre and leaves only the left sub-band as a zero
              # run. Band midpoint 1144.5, rule centre 1145.5 -> 1145 adopted.
              # BLOCK SPLIT 4/3, ANCHOR SPLIT 5/2, CAPITULUM BREAK AT THE BLOCK
              # BREAK. Left block nn.1-4 with n.4 STRADDLING the gutter; right
              # block n.4's unnumbered continuation, then nn.5-7. Anchors: nn.1-5
              # LEFT column, nn.6-7 RIGHT -- the FIRST leaf in this pars where the
              # anchor split runs LOWER than the block split rather than higher.
              # p.275's own gutter test is POSITIVE and is logged by p6-c9 as
              # `p.275 n.4:gutter` (n.4 breaks off at "qui etiam inferius cum" and
              # the right block opens UNNUMBERED with "nonnullis aliis codd. pro
              # excessivum substituunt excellentissimum"); the p.274 -> p.275
              # page-crossing test is NEGATIVE and is also closed by p6-c9
              # (p.274's right block ends complete at n.8 "cum uno alteroque cod.
              # in qua." and p.275's left block opens NUMBERED at "Edd., excepta
              # 2, vel."). p6-c10 MUST NOT re-log either.
              # ** p6-c10 RE-DERIVED all of this. nn.5-7 are now owned; the
              # INFERRED column of nn.6-7 was READ and the inference proved
              # RIGHT: n.6 anchors on "ab Ecclesiae sponso" nine lines into the
              # RIGHT column, n.7 on "clementissimi, non semel nec bis" ~70%
              # down it. Gutter 1145 re-measured from scratch and confirmed
              # (same fork, same ink profile). **
    276: 6,   # band-read in full by p6-c10, which owns nn.1-5; n.6 anchors in
              # Cap. XI (on "loco et tempore", closing its Thesis 4, in the
              # RIGHT column below the CAP. XI. heading) and is a legitimate
              # forwarded PENDING until bon-brev-p6-c11 lands.
              # Gutter 1392, SETTLED FRESH with no constant on a leaf never
              # before imaged, and THE DEFAULT IS SOUND ON ITS OWN SHOWING for
              # the first time in this quire: colcrop returns 1392 on a 63 px
              # run, inside the 58-64 px trust band. Five surviving windows run
              # 1394/64, 1394/63, 1394/63, 1393/64, 1392/63 -- a 2 px spread --
              # against blow-outs of 117, 86, 86, 354, 164 and 325 px thrown by
              # the mid-column Cap. XI heading and by the short columns above a
              # tall footer register. Ink profile: over rows 45-92% the zero
              # band runs x=1360-1423 with the printed column rule inside it at
              # x=1390-1395 peaking 336 rows (midpoint 1391.5, rule centre
              # 1392.5); over rows 15-55% the band runs x=1362-1424 with the
              # rule at x=1392-1396 peaking 1227 rows (midpoint 1393, centre
              # 1394). The rule inks far more heavily in the UPPER half of this
              # leaf than the lower, and the run stayed sound anyway -- heavy
              # inking pinches a run only when the rule sits off the band's
              # centre. 1392 adopted.
              # BLOCK SPLIT 3/3, ANCHOR SPLIT 4/2, CAPITULUM BREAK AT 5/1 --
              # THREE DIFFERENT PLACES, and the first leaf in Pars VI where the
              # capitulum break falls BELOW both the block and the column break.
              # Left block nn.1-3 with n.3 STRADDLING the gutter; right block
              # n.3's unnumbered continuation, then nn.4, 5, 6. Anchors: nn.1-4
              # LEFT column, nn.5-6 RIGHT.
              # p.276's own gutter test is POSITIVE and is logged by p6-c10 as
              # `p.276 n.3:gutter` (n.3 breaks off at "ubi sub hoc triplici" and
              # the right block opens UNNUMBERED with "respectu explicantur
              # diversae definitiones poenitentiae"); the p.275 -> p.276
              # page-crossing test is NEGATIVE and is also closed by p6-c10
              # (p.275's right block ends complete at n.7 "excepta 2,
              # convertibilis." with blank paper beneath and p.276's left block
              # opens NUMBERED at "Vat., 1 et 3 praefigunt apparere et.").
              # p6-c11 MUST NOT re-log either.
              # NOTE: the p.275 -> p.276 BODY crossing falls at a PARAGRAPH
              # boundary -- p.275's right column ends a complete sentence and
              # p.276's left column opens "Rursus," -- and Cap. X nevertheless
              # runs a whole further leaf. Not a boundary.
    277: 7,   # band-read in full by p6-c11, which owns nn.1-6; n.7 anchors in
              # Cap. XII (on "quo spiritualis potestas traditur ordinato",
              # closing its Thesis 1, in the RIGHT column below the CAP. XII.
              # heading) and is a legitimate forwarded PENDING until
              # bon-brev-p6-c12 lands.
              # Gutter 1247, SETTLED FRESH with no constant on a leaf never
              # before imaged, and THE DEFAULT IS NOT SOUND: colcrop returns
              # 1245 on a 56 px run, BELOW the 58-64 px trust band -- so p.276's
              # sound default set no trend. Thirteen row windows drift
              # MONOTONICALLY 1257 -> 1243 on runs held at 58-63 px (10-30% ->
              # 1257/62, 15-35% -> 1255/60, 20-40% -> 1254/58, 25-45% -> 1254/58,
              # 30-50% -> 1252/59, 35-55% -> 1251/60, 40-60% -> 1250/63,
              # 45-65% -> 1248/62, 50-70% -> 1248/62, 55-75% -> 1247/61,
              # 60-80% -> 1245/60, 70-90% -> 1243/61), with one blow-out
              # discarded (65-85% -> 1253 on an 80 px run). A monotonic drift is
              # the leaf's SKEW, not disagreement. Ink profile confirms and
              # measures the skew directly: over rows 45-92% the zero band runs
              # x=1221-1273 with the printed column rule inside it at
              # x=1240-1252 peaking 596 rows (midpoint 1247, rule centre 1246);
              # over rows 15-55% the band runs x=1226-1281 with the same rule at
              # x=1248-1259 peaking 451 rows (midpoint 1253.5). The band itself
              # moves 6.5 px down the leaf. Body-band midpoint decides: 1247.
              # BLOCK SPLIT 4/3, ANCHOR SPLIT 4/3, CAPITULUM BREAK AT 6/1 --
              # block and column COINCIDE for the first time in six leaves, and
              # the capitulum break sits two notes below both. Left block
              # nn.1-4 with NO straddle (n.4 ends complete at "nota 4."); right
              # block opens NUMBERED at n.5, then nn.6, 7. Anchors: nn.1-4 LEFT
              # column, nn.5-7 RIGHT.
              # BOTH runover tests on this leaf are NEGATIVE and are closed by
              # p6-c11 from both sides: p.277's own gutter (left block ends
              # complete, right block opens numbered) and the p.276 -> p.277
              # page crossing (p.276's right block ends complete at n.6
              # "d. 23. per totam." with blank paper beneath, p.277's left block
              # opens NUMBERED at "Epist. I. Tim. 2, 5."). p6-c12 MUST NOT
              # re-log either; it owes the p.277 -> p.278 test and p.278's own
              # gutter test.
              # NOTE: the p.276 -> p.277 BODY crossing falls MID-SENTENCE and
              # MID-PHRASE ("Verbum" / "scilicet incarnatum") -- the exact
              # opposite shape from the p.275 -> p.276 paragraph-boundary
              # crossing one leaf earlier. Neither shape is evidence about
              # where a capitulum ends; only the next Cap. N. heading is.
    278: 5,   # band-read in full by p6-c12, which owns ALL FIVE -- the leaf lies
              # wholly inside Cap. XII. Anchors: n.1 "Dominus pars hereditatis
              # meae 1 etc." in the LEFT column; nn.2-5 in the RIGHT
              # ("ad thronum Salomonis 2;", "purgandi et illuminandi 3;",
              # "ordines ordinarie dispensare 4.", "in ecclesiastica
              # hierarchia 5."). BLOCK 2.5/3.5, ANCHORS 1/4, NO capitulum split
              # -- a tenth distinct arrangement in Pars VI, and the first whose
              # LEFT block opens with an INHERITED continuation (p.277 n.7's).
              # Gutter 1351, settled fresh with no constant: the default gave
              # 1350 on a 56 px run (below the 58-64 px trust band), thirteen
              # row windows agreed 1345-1352 on runs of 59-63 px with no fork
              # and no blow-out, and the ink profile put the zero band at
              # x=1323-1380 with Quaracchi's printed column rule inside it at
              # x=1348-1355 peaking 1062 rows -- band midpoint 1351.5, rule
              # centre 1351.5. The rule sits dead square and is simply inked
              # hard, which pinches the run without moving the centre.
              # RUNOVERS: the p.277 -> p.278 page crossing is POSITIVE and is
              # logged by p6-c12 as `p.277 n.7:page` (p.277's right block ends
              # INCOMPLETE at "cfr. IV. Sent. d. 24." and p.278's left block
              # opens UNNUMBERED at "et 25. -- P hic et infra ordinando");
              # p.278's own gutter is POSITIVE and is logged as
              # `p.278 n.2:gutter` (n.2 breaks off at "habebat sex gradus etc.
              # -- De perfectione" and the right block opens UNNUMBERED at
              # "numeri senarii cfr. I. Sent. d. 2. q. 4. scholion."); the
              # p.278 -> p.279 crossing is NEGATIVE. p6-c13 MUST NOT re-log any
              # of these.
              # NOTE: the leaf's BODY crosses this gutter at a CLEAN PARAGRAPH
              # BREAK while its FOOTER straddles -- block, column and capitulum
              # structure remain three independent things.
    279: 7,   # band-read in full by p6-c12, which owns n.1 ONLY; nn.2-7 anchor
              # in Cap. XIII and belong to p6-c13 (legitimately PENDING, not a
              # gap). n.1 anchors on "et dedicatio ecclesiarum 1;" in the LEFT
              # column, in Cap. XII's closing period; n.2 on "individuam vitae
              # consuetudinem retinens 2 »." in Cap. XIII's Thesis 1, also LEFT
              # but BELOW the Cap. XIII heading; nn.3 LEFT, nn.4-7 RIGHT.
              # BLOCK 3/4, ANCHORS 3/4, CAPITULUM 1/6 -- an eleventh distinct
              # arrangement in seventeen leaves of Pars VI.
              # Gutter 1191, settled fresh with no constant: the default gave
              # 1191 on a 51 px run, one blow-out discarded (15-35% -> 1151 on
              # a 138 px run), the surviving windows drifting 1188->1197, and
              # the ink profile put the zero band at x=1166-1216 with the
              # printed column rule OFF CENTRE inside it at x=1189-1199 peaking
              # 747 rows (band midpoint 1191, rule centre 1194). The body-band
              # midpoint decides: 1191. The windows reading 1195-1197 are
              # reading the rule, not the gutter.
              # RUNOVER: p.279's own gutter is POSITIVE and is logged by p6-c12
              # as `p.279 n.3:gutter` (n.3 breaks off at "(praeter impedimentum
              # aetatis, quod includitur secundum" and the right block opens
              # UNNUMBERED with the last two impediment verses). The straddling
              # note is Cap. XIII's, but the LEAF's gutter test is run by the
              # chunk that first reaches the leaf -- as p6-c10 did for p.276.
              # p6-c13 MUST NOT re-log it; it owes the p.279 -> p.280 test and
              # p.280's own gutter test.
              # NOTE: Cap. XII's close is fixed POSITIVELY from the Cap. XIII
              # heading in p.279's LEFT column, ~50% down. The running head
              # reads "PARS VI. C. XIII." while 43% of the left column is still
              # Cap. XII.
    280: 6,   # band-read in full by p6-c13, which owns ALL SIX -- the leaf lies
              # wholly inside Cap. XIII and PARS VI CLOSES HERE with its last
              # register complete and NOTHING forwarded.
              # BLOCK 2/4 (left nn.1-2, right nn.3-6, the right block opening
              # NUMBERED), ANCHORS 3/3 (nn.1-3 LEFT, nn.4-6 RIGHT), CAPITULUM
              # 6/0 -- a twelfth distinct arrangement in eighteen leaves of
              # Pars VI, and still block and anchor disagree by one note.
              # Gutter 1331, settled fresh with no constant. The default gave
              # 1328 on a 30 px run -- HALF the trust band -- because Cap. XIII's
              # body ENDS at row 2415/3823 (63.2%), the leaf is bare from 63% to
              # 80%, and the footer register sits at 80-89%: the tool's default
              # 45-92% window therefore straddles three regions with three
              # different ink geometries. Nine windows confined to rows 10-65%
              # agree 1330-1331 on runs of 61-64 px (the tightest agreement in
              # the quire), and the body-rows (12-62%) ink profile puts the zero
              # band at x=1301-1361 with the printed column rule inside it at
              # x=1328-1334 peaking 1622 rows -- band midpoint 1331 and rule
              # centre 1331 coinciding exactly. A NEW member of the "body window
              # is not safe" family: A UNIT'S EARLY END, with the blank tail and
              # the footer both inside the default window. Expect it at every
              # pars and work boundary in Vols V-X.
              # RUNOVERS: p.279 -> p.280 page-crossing NEGATIVE (p.279's right
              # block ends complete at "in corp." with blank paper; p.280's left
              # block opens NUMBERED). p.280's own gutter NEGATIVE (left block
              # ends complete at "ponit communis."; right block opens NUMBERED).
              # p.280 -> p.281 PARS-BOUNDARY test NEGATIVE (p.281's left block
              # opens NUMBERED; p.281's right block opens unnumbered with the
              # continuation of p.281's OWN n.3, "Cfr. su-" / "pra p. II. c. 9.
              # et 12."). Nothing crosses the pars boundary.
              # [?] p.280 n.6 ends "homo non separe" -- no final t, no period,
              # and the far-side test proves it is NOT a runover. Plate defect,
              # transcribed as printed and flagged.
              # NOTE: Cap. XIII's close -- and the close of PARS VI -- is fixed
              # POSITIVELY from the full-width PARS SEPTIMA display heading and
              # its "De statu finalis iudicii" subtitle at the head of p.281,
              # never from p.280's very large blank tail.
    281: 5,   # band-read in full by p7-c1, which owns ALL FIVE -- the leaf lies
              # wholly inside Cap. I, the first capitulum of PARS VII.
              # BLOCK 3/2 (left nn.1-3, right n.3's UNNUMBERED continuation then
              # nn.4-5), ANCHORS 3/2 (nn.1-3 LEFT, nn.4-5 RIGHT), CAPITULUM 5/0.
              # Block and anchor coincide here; on p.280 they did not, and no
              # inference is drawn from the coincidence.
              # Gutter 1231, RE-MEASURED with no constant. The default gave 1230
              # on a 55 px run, below the trust band, and this leaf is the
              # structurally unsafe kind the frozen rule names: the full-width
              # PARS SEPTIMA display heading CROSSES THE GUTTER and blows out
              # every window above 30% (5-25% -> 1315/347 px, 15-35% -> 1328/351,
              # 20-40% -> 1210/115). Nine windows confined to body rows 30-90%
              # agree 1227-1236 on runs of 60-63 px, and the body-rows ink
              # profile puts the zero band at x=1206-1258 with the printed column
              # rule inside it at x=1227-1239 peaking 658 rows -- band midpoint
              # 1231, rule centre 1233 -- stable across noise floors 1, 2 and 3.
              # RUNOVER: p.281's own gutter is POSITIVE and is logged by p7-c1 as
              # `p.281 n.3:gutter` (n.3 breaks off at "Cfr. su-"; the right block
              # opens UNNUMBERED at "pra p. II. c. 9. et 12."). NOTE that the
              # printer's signature "S. Bonav. -- Tom. V." sits directly beneath
              # that "Cfr. su-", so the test could NOT be closed from the upper
              # side and had to be closed from p.281's right block.
              # p.281 -> p.282 page-crossing NEGATIVE (p.281's right block ends
              # complete at "Vat., 1 et 3 boni." with quire 36 beneath it; p.282's
              # left block opens NUMBERED).
    282: 7,   # band-read in full by p7-c1, which owns nn.1-2 ONLY; nn.3-7 anchor
              # in Cap. II and are p7-c2's. n.1 anchors on "ut vult Augustinus 1,"
              # and n.2 on "facie ad faciem 2" -- BOTH in the LEFT column, inside
              # Cap. I. n.3 anchors on "suffragia ecclesiastica 3." ALSO in the
              # LEFT column, but inside Cap. II.
              # BLOCK 4/3 (left nn.1-4, right n.4's UNNUMBERED continuation then
              # nn.5-7), CAPITULUM 2/5 -- the capitulum boundary falls INSIDE the
              # left footer block AND inside the left column, three notes above
              # the block break. Three independent structures, none cutting where
              # another does.
              # Gutter 1357, settled fresh with no constant. The default gave
              # 1361 on a 56 px run; fourteen windows drift monotonically
              # 1345 -> 1364 on 51-64 px runs (the signature of an OFF-CENTRE
              # column rule), and the body-rows ink profile puts the zero band at
              # x=1333-1382 with the rule at x=1349-1367 peaking 461 rows --
              # band midpoint 1357, rule centre 1358.
              # RUNOVER: p.282's own gutter is POSITIVE and is logged by p7-c1 as
              # `p.282 n.4:gutter` (n.4 breaks off at "De hoc cap. vide IV. Sent.
              # d. 20. p. I. per totam. --"; the right block opens UNNUMBERED at
              # "Pro quibus sufficienter purgatis P ..."). THE STRADDLING NOTE IS
              # NOT p7-c1's -- it is p7-c2's -- but the test is logged by p7-c1
              # under the standing rule that a leaf's gutter test belongs to the
              # chunk that FIRST reaches the leaf, exactly as p6-c12 logged
              # `p.279 n.3:gutter` for a note p6-c13 owned. p7-c2 MUST NOT re-log
              # it and MUST render n.4 joined.
              # p.282 -> p.283 page-crossing NEGATIVE, closed from both sides by
              # p7-c1 (p.282's right block ends complete at "B Q et 2 lenius."
              # with blank paper; p.283's left block opens NUMBERED at
              # "I L O alium, quam sit eorum."). p7-c2 need not re-run it.
              # NOTE: Cap. I's close is fixed POSITIVELY from the Cap. II heading
              # and its TWO-line "De antecedentibus ad iudicium, cuiusmodi est
              # poena purgatoria" subtitle at ~40% of p.282's LEFT column --
              # never from the index, never from p.282's running head (which
              # already reads "BREVILOQUII PARS VII. C. II." while 40% of the
              # leaf is still Cap. I), never from white space.
              # ANCHOR SPLIT COMPLETED by p7-c2: nn.1-3 LEFT, nn.4-7 RIGHT, so
              # the anchor split is 3/4 while the BLOCK split is 4/3 -- the block
              # break falls one note BELOW the anchor break.
    283: 6,   # band-read in full by p7-c2, which owns nn.1-3 ONLY; nn.4-6 anchor
              # in Cap. III and are p7-c3's. n.1 anchors on "in quo sunt illi 1
              # qui in inferno irremediabiliter cruciantur.", n.2 on "vel, ut
              # magis credo 2," and n.3 on "cum inveniat 3 receptaculum idoneum"
              # -- ALL THREE in the LEFT column, inside Cap. II. n.4 anchors on
              # "« nec valde" ALSO in the LEFT column, but inside Cap. III.
              # BLOCK 4/2 (left nn.1-4, right n.4's UNNUMBERED continuation then
              # nn.5-6), CAPITULUM 3/3 -- the capitulum boundary again falls
              # INSIDE the left footer block and inside the left column, above
              # the block break. Same architecture as p.282; a coincidence, and
              # nothing is inferred from it for p.284.
              # Gutter 1169, settled fresh with no constant -- AND THE DEFAULT IS
              # RIGHT. The default's 55 px run is NOT a truncated run: the left
              # column's ink dies at x=1142 and the right column's resumes at
              # x=1197, so the blank band is x=1143-1196, genuinely 54 px wide.
              # Thirteen windows 10-89% agree 1166-1174 on 58-63 px runs; the
              # 5-25% window blows out to 1339 on a 364 px run and is discarded.
              # The printed rule stands inside the band at x=1164-1178 peaking
              # 1455 rows -- the heaviest inking met anywhere in the quire -- but
              # is close enough to centred (rule centre 1171, band midpoint
              # 1169.5) not to corrupt the answer.
              # RUNOVER: p.283's own gutter is POSITIVE and is logged by p7-c2 as
              # `p.283 n.4:gutter` (n.4 ends at "Enchirid. c. 109. n. 29." with
              # blank paper beneath; the right block opens UNNUMBERED at "Ibid.
              # in Comment. a. 2. agitur de suffragiis Ecclesiae pro defunctis").
              # THE STRADDLING NOTE IS NOT p7-c2's -- it is p7-c3's -- but the
              # test is logged by p7-c2 under the standing rule that a leaf's
              # gutter test belongs to the chunk that FIRST reaches the leaf.
              # p7-c3 MUST NOT re-log it and MUST render n.4 joined.
              # p.283 -> p.284 page-crossing NEGATIVE, closed from both sides by
              # p7-c2 (p.283's right block ends complete at "ex G H I K L M V ad
              # iunximus Deo." with blank paper; p.284's left block opens
              # NUMBERED at "Cap. 2. n. 4. -- Superius pro accuratio F P
              # curatio."). p7-c3 need not re-run it.
              # NOTE: Cap. II's close is fixed POSITIVELY from the Cap. III
              # heading and its TWO-line "De antecedentibus ad iudicium,
              # cuiusmodi sunt suffragia ecclesiastica" subtitle at ~55% of
              # p.283's LEFT column -- never from the index, never from p.283's
              # running head (which already reads "PARS VII. C. III." while more
              # than half the left column is still Cap. II), and never from the
              # grammatically complete tail at "spiritus iam purgatus."
    284: 10,  # band-read in full by p7-c3, which owns nn.1-6 ONLY; nn.7-10
              # anchor in Cap. IV and are p7-c4's. The LARGEST register on any
              # leaf of Pars VII so far. n.1 anchors on "de Cura pro mortuis
              # agenda 1,", n.2 on "salvetur ordo et symbolum 2", n.3 on "ut et
              # ipsi suffragentur nobis 3", n.4 on "dum erant in statu viae 4.",
              # n.5 on "licet sint spiritualia 5," -- ALL FIVE in the LEFT
              # column -- and n.6 on "et mensuram 6." in the RIGHT column, on
              # Cap. III's last words.
              # BLOCK 5/5 (left nn.1-5, right nn.6-10), ANCHOR 5/5, CAPITULUM
              # 6/4 -- block and anchor coincide at the gutter and the capitulum
              # boundary falls INSIDE the right footer block, between nn.6 and
              # 7. That is the mirror of p.283, where the capitulum cut inside
              # the LEFT block while block and anchor coincided. Nothing is
              # inferred from either for p.285.
              # Gutter 1386, settled fresh with no constant. The default is a
              # LOUD FAILURE: 1404 on a 21 px run. Eight windows from 5-65%
              # agree 1385-1388 on 61-64 px runs; every window from 50% down
              # collapses to 1404-1405 on 21-24 px runs and is discarded. The
              # body-rows ink profile puts the zero band at x=1354-1417 (64 px)
              # with a LIGHTLY inked rule inside it at x=1382-1388 peaking 69
              # rows -- a twentieth of p.283's inking -- band midpoint 1385.5,
              # rule centre 1385. The 21 px "run" is the zero sub-band lying to
              # the RIGHT of the rule only. p.283 and p.284 are exact
              # complements: a heavy centred rule that did not move the answer,
              # and a faint centred rule that destroyed the run anyway because
              # this leaf's noise floor is 2 rows. Ink weight and displacement
              # are independent and neither predicts the other.
              # RUNOVERS: p.284's own gutter NEGATIVE (left block ends complete
              # at n.5's "(L fiunt)." with a very large blank tail and no
              # printer's signature; right block opens NUMBERED at n.6).
              # p.284 -> p.285 page-crossing NEGATIVE, closed from both sides
              # (p.284's right block ends complete at n.10's "Cfr. supra Prolog.
              # § 2. et p. II. c. 4. in fine." with blank paper; p.285's left
              # block opens NUMBERED at "Vide Glossam in Isai. 30, 26."). p.285
              # was extracted and measured (gutter 1234, fourteen windows
              # 1234-1235 on 61-65 px runs, band x=1204-1264) for that test
              # alone -- p7-c4 must re-derive it.
              # NOTE: Cap. III's close is fixed POSITIVELY from the Cap. IV
              # heading and its TWO-line "De concomitantibus iudicium, sicut est
              # conflagratio ignium" subtitle at ~22% of p.284's RIGHT column --
              # never from the index, never from p.284's running head (which
              # already reads "BREVILOQUII PARS VII. C. IV." while the whole
              # left column and the head of the right are still Cap. III), never
              # from white space, and never from the grammatically complete tail
              # at "numerum et mensuram."
              # ⚠⚠ WITHDRAWN BY p7-c4 (2026-08-01). This comment previously
              # read "THE RAW CARRIES NO FOOTER BLOCK FOR THIS LEAF AT ALL ...
              # not a degraded footer but a MISSING one". THAT IS FALSE. The
              # raw carries p.284's footer IN FULL, all ten notes, at
              # doctorisseraphic05bona_djvu.txt L~51528-51562, in the ordinary
              # moderate grade -- and it independently confirms "Gen. 7, 1" and
              # "p. II. c. 4.", two of the four hardest digits on the leaf. The
              # claim was a structural generalisation, written once and never
              # re-derived, and it contradicted nothing in its own chunk's
              # per-note data because per-note data cannot speak to it. The
              # frozen rules it was cited for stand: apparatus IS bands-only,
              # the raw IS a cross-check and never the base.
    285: 8,   # band-read in full and OWNED IN FULL by p7-c4 -- the only leaf of
              # that chunk of which both are true. Left block nn.1-4 with n.4
              # STRADDLING the gutter, breaking off MID-WORD at "sola avaritia
              # iu-" with no blank tail; right block opens UNNUMBERED at
              # "venescit. -- Pro refrigerium D refrigidationem..." then nn.5-8,
              # ending complete at "B I K L T quia amplius." with blank paper.
              # ANCHORS: n.1 "debuit quietari 1.", n.2 "divinum accipiat zelum
              # 2", n.3 "cum homine expurgando 3;", n.4 "propter refrigerium
              # caritatis 4" -- all four LEFT; n.5 "sensibilis facies exuretur
              # 5.", n.6 "cum homine innovato 6;", n.7 "necesse est, facta 7",
              # n.8 "posito statu in animabus 8," -- all four RIGHT.
              # BLOCK 4/4, ANCHOR 4/4, CAPITULUM 8/0.
              # Gutter 1234, RE-DERIVED with no constant rather than adopted
              # from p7-c3's recorded value: sixteen windows from 5-95% agree
              # 1234-1235 on 61-65 px runs, and the body-rows ink profile puts
              # the zero band at x=1204-1264 (61 px) with a moderately inked
              # CENTRED rule at x=1231-1236 peaking 185 rows. Midpoint 1234.
              # RUNOVERS: p.285's own gutter POSITIVE (logged p.285 n.4:gutter,
              # closed from both sides). p.285 -> p.286 page-crossing NEGATIVE,
              # closed from both sides (p.285's right block ends complete with
              # blank paper; p.286's left block opens NUMBERED at "Cfr. tom.
              # III. pag. 40, nota 8.").
              # RAW: footer PRESENT and moderate, but wrong in TWO places --
              # "Serm. i8." for "Serm. 48." and "K P U" for "F P U". The band
              # decides both.
    286: 8,   # band-read in full by p7-c4, which owns n.1 ONLY; nn.2-8 anchor
              # in Cap. V and are p7-c5's. Left block nn.1-4 with n.4
              # STRADDLING the gutter, breaking off at "Inferius pro
              # stipendiorum I K L" with a large blank tail and no printer's
              # signature; right block opens UNNUMBERED at "O P V praemiorum,
              # D ..." then nn.5-8, ending complete at "in resurrectionem
              # iudicii." with blank paper.
              # n.1 anchors on "cum omni genere creaturae 1;" in the LEFT
              # column, five lines above the Cap. V heading.
              # BLOCK 4/4, CAPITULUM 1/7 -- the capitulum boundary falls INSIDE
              # the LEFT footer block, between nn.1 and 2, while the block break
              # falls at the gutter.
              # Gutter 1342, measured fresh: sixteen windows 1341-1343 on 59-62
              # px runs, ink band x=1313-1371 (59 px) with a VERY HEAVILY inked
              # rule at x=1339-1344 peaking 473 rows, almost exactly centred,
              # against a 3-row noise floor -- and it does not corrupt the
              # answer at all. p.283's case, not p.284's.
              # RUNOVERS: p.286's own gutter POSITIVE (logged p.286 n.4:gutter
              # by p7-c4 on the standing rule that a leaf's gutter test belongs
              # to the chunk that FIRST reaches the leaf; p7-c5 owns n.4, must
              # render it JOINED, and must NOT re-log it). The p.286 -> p.287
              # page-crossing was NOT run and is p7-c5's to close.
              # NOTE: Cap. IV's close is fixed POSITIVELY from the Cap. V
              # heading and its TWO-line "De concomitantibus iudicium, sicut est
              # resurrectio corporum" subtitle at ~20% of p.286's LEFT column --
              # never from the index, never from p.286's running head (which
              # already reads "BREVILOQUII PARS VII. C. V." while its first six
              # lines are still Cap. IV), never from white space, and never from
              # the grammatically complete tail at "quodam modo praemiari."
    287: 9,   # band-read in full by p7-c5, which owns nn.1-5 ONLY; nn.6-9 anchor
              # in Cap. VI and are p7-c6's. Left block nn.1-5 with n.5
              # STRADDLING the gutter, breaking off MID-WORD at "in corp., ex
              # qua quae-" with a blank tail and no printer's signature; right
              # block opens UNNUMBERED at "dam supra pag. 216, nota 3. ..."
              # then nn.6-9, ending complete at "et pro summa D divina, M sua."
              # with blank paper.
              # Anchors: nn.1-5 LEFT (n.1 "licet non in mole 1", n.2 "habet
              # fieri 2", n.3 "caro secundum materiam 3", n.4 "facere frustra
              # 4", n.5 "generabile sit corruptibile 5"); nn.6-9 RIGHT.
              # BLOCK 5/4, ANCHOR 5/4, CAPITULUM 5/4 -- all three coincide on
              # this leaf, because the Cap. VI heading falls three lines into
              # the right column and above every one of that column's anchors.
              # A fact about this leaf, NOT a pattern: p.286 one leaf back has
              # block and anchor coinciding at 4/4 while the capitulum splits
              # 1/7.
              # Gutter 1163, measured fresh, DEFAULT REJECTED: colcrop with no
              # constant returns 1160 on a 55 px run -- a quiet failure under
              # the 60 px floor. Twelve windows 20-75% agree 1162-1163 on 61-64
              # px runs; ink band x=1133-1193 (61 px), midpoint 1163, with the
              # HEAVIEST centre rule met anywhere in this quire at x=1158-1164
              # peaking 1127 rows, sitting 2 px LEFT of the band centre, which
              # is what dragged the default down.
              # RUNOVERS: p.287's own gutter POSITIVE (logged p.287 n.5:gutter
              # by p7-c5); the p.286 -> p.287 page-crossing NEGATIVE, closed
              # from both sides by p7-c5 (p.286's right block ends complete at
              # n.8 with blank paper; p.287's left block opens NUMBERED at
              # "1 Ut ait August. XXII. de Civ. Dei, c. 14."). The p.287 ->
              # p.288 crossing was NOT run and is p7-c6's to close; its upper
              # side is done (n.9 ends complete, blank paper, no signature).
              # NOTE: Cap. V's close is fixed POSITIVELY from the Cap. VI
              # heading and its TWO-line "De consequentibus ad iudicium, sicut
              # est poena infernalis" subtitle three lines down p.287's RIGHT
              # column -- never from the index, never from p.287's running head
              # (which already reads "PARS VII. C. VI." while its whole left
              # column and the head of its right column are still Cap. V),
              # never from white space, never from a break shape.
              # CORRECTION carried here: p.286 n.5 reads "I. Phys. text. 81.",
              # NOT "text. 84." as the p7-c4 hand-off transcribed it (glyph at
              # 12x, the raw at L~51882, and Book I of the Physics having only
              # 83 texts, all three agreeing).
    288: 6,   # band-read in full by p7-c6, which owns ALL SIX -- the four lines
              # of Cap. VII printed beneath its heading on this leaf carry NO
              # anchor, so nothing is forwarded from p.288's footer to p7-c7.
              # Left block nn.1-4 with n.4 STRADDLING the gutter, breaking off
              # ON A COLON, mid-citation, at "... Soph. 1, 12:" with a blank
              # tail and no printer's signature; right block opens UNNUMBERED
              # at "Visitabo super viros defixos in faecibus suis. Cfr. supra
              # c. 2. -- Superius pro affligendus K L O puniendus ..." then
              # nn.5-6, ending complete at "Vide supra pag. 180, nota 6. et
              # pag. 224, nota 8." with a very large blank tail.
              # Anchors: nn.1-4 LEFT (n.1 "Primo igitur 1", n.2 "in suo
              # perpetuo 2", n.3 "et partiale 3", n.4 "igne et sulphure
              # concremetur 4."); nn.5-6 RIGHT (n.5 "aliter comburitur
              # lignum 5.", n.6 "dictamen rationis rectae 6:").
              # BLOCK 4/2, ANCHOR 4/2, CAPITULUM 6/0 -- block and anchor
              # coincide at the gutter while the capitulum boundary falls
              # BELOW the whole register. On p.287, one leaf back, all three
              # coincided; nothing was inferred from that and nothing is
              # inferred from this.
    289: 10,  # band-read in full by p7-c7, which owns ALL TEN. Left block
              # nn.1-6 with n.6 STRADDLING the gutter, breaking off ON A
              # COLON, mid-citation, at "August., de Quantitate animae,
              # c. 36. n. 80 :" -- and THE PRINTER'S SIGNATURE
              # "S. Bonav. -- Tom. V." stands DIRECTLY BENEATH it, so this
              # leaf's gutter test cannot be closed from the upper side and
              # was closed from the lower. Right block opens UNNUMBERED at
              # "Subiicit [Deus] animae corpus, animam sibi et sic omnia
              # sibi. Cfr. VI. Music. c. 5. n. 13. et Enarrat. in Ps. 145.
              # n. 5. -- Paulo ante pro ordinate C D F G H ordinat." then
              # nn.7-10, ending complete at "... K O V vere beata et plene."
              # with the QUIRE NUMBER 37 beneath it. Neither the signature
              # nor the quire number is a footer entry.
              # Anchors: nn.1-6 LEFT (n.1 "facie ad faciem 1,", n.2 "qua 2
              # resumta", n.3 "continentiae virginali 3.", n.4 "per opera
              # 4;", n.5 "aliquid prope se 5,", n.6 "quam illustrat 6,");
              # nn.7-10 RIGHT (n.7 "in miseria constitutae 7.", n.8 "et
              # productio 8 Dei", n.9 "congregatione perfecto 9 >>", n.10
              # "naturaliter insertam 10;").
              # BLOCK 6/4, ANCHOR 6/4 -- they coincide, with the split
              # falling INSIDE n.6. CAPITULUM 0/10: all ten are Cap. VII's.
              # Gutter 1216, measured fresh with no constant: default
              # 1216/56px, fourteen of fifteen row windows sound and
              # agreeing 1213-1222 on 59-66px runs, ink profile band
              # x=1189-1245 (57px) midpoint 1217, centre rule x=1211-1213
              # peaking 672 rows and sitting WELL LEFT of the band centre.
    290: 7,   # band-read in full by p7-c7, which owns ALL SEVEN. Left block
              # nn.1-5 with n.5 STRADDLING the gutter, breaking off at a
              # WORD BOUNDARY after "Subinde post vita creata"; right block
              # opens UNNUMBERED at "P quanto melior vita creatrix...
              # quanto iucundior salus... quanto amabilior sapientia; cod. P
              # primum locum Anselmi tantum affert, ceteros omittit..." then
              # nn.6-7, ending complete at "... permulti codd. corporis tui,
              # ut." with a very large blank tail and no signature.
              # Anchors: nn.1-4 LEFT (n.1 "fit corpus spiritui conforme 1",
              # n.2 "in oram vestimenti 2,", n.3 "exercitia exteriora 3;",
              # n.4 "speciali 4 formositate"); nn.5-7 RIGHT (n.5 "Ait enim
              # in fine 5 Proslogii", n.6 "Qui hoc bono fruetur 6,", n.7
              # "fulgebunt iusti sicut sol 7.").
              # BLOCK 5/2 against ANCHOR 4/3 -- A ONE-NOTE OVERRUN: n.5
              # prints in the LEFT block and anchors in the RIGHT column.
              # CAPITULUM 0/7: all seven are Cap. VII's.
              # Gutter 1365, measured fresh with no constant, and ALL
              # SIXTEEN row windows FAILED (runs 208-452px, scattering
              # 1239-1427) while the default 1365/62px was right to half a
              # pixel: ink profile band x=1335-1396 (62px) midpoint 1365.5,
              # centre rule x=1363-1367 peaking 302 rows, exactly centred.
    291: 8,   # band-read in full by p7-c7, which owns ALL EIGHT. THE WORK'S
              # LAST REGISTER. Left block nn.1-4 ending COMPLETE at n.4's
              # four-word "Matth. 22, 37." with a very large blank tail and
              # NO straddle; right block opens NUMBERED at "5 Anselm. loc.
              # cit. c. 26." then nn.6-8, ending complete at "... substituit
              # es trinus." with a very large blank tail and no signature.
              # Anchors: nn.1-3 LEFT (n.1 "sine fine Deum laudantes 1.",
              # n.2 "supra multa constituet 2,", n.3 "quale aut quantum est
              # 3,"); nn.4-8 RIGHT (n.4 "toto corde, tota mente, tota anima
              # 4,", n.5 "Nondum ergo 5,", n.6 "vel 6 proficiam", n.7
              # "nostrum plenum sit 7.", n.8 "Amen 8 >>.").
              # BLOCK 4/4 against ANCHOR 3/5 -- a SECOND one-note overrun on
              # consecutive leaves (n.4 prints left, anchors right), and
              # this one with no straddle to disguise it.
              # CAPITULUM 0/8: all eight are Cap. VII's, and NOTHING is
              # forwarded -- the Breviloquium ends on this leaf, closed
              # POSITIVELY by the full-width centred colophon EXPLICIT
              # BREVILOQUIUM FRATRIS BONAVENTURAE printed across both
              # columns beneath the body. p.292 is BLANK PAPER ENTIRE and
              # p.293 is the Itinerarium's display half-title.
              # Gutter 1165, measured fresh: the default 1159/45px is a
              # QUIET SUB-60 FAILURE and was rejected; eleven of sixteen
              # windows sound at 1162-1168 on 60-63px runs; ink profile band
              # x=1137-1193 (57px) midpoint 1165, with the centre rule
              # printing as TWO parallel islands (x=1160-1163 peak 422 and
              # x=1166-1169 peak 483) spanning 1160-1169, centre 1164.5.
              # Gutter 1347, settled fresh with no constant, and the DEFAULT'S
              # PROVENANCE IS REJECTED even though its value is close: colcrop
              # returns 1348 on a healthy-looking 61 px run, but ELEVEN of
              # fifteen row windows blow out to 145-413 px and the four sound
              # survivors spread 11 px (1336/64, 1346/64, 1346/64, 1347/65) --
              # not a consensus. Step (3) settles it: left column dies at
              # x=1315, right resumes at x=1380, zero band x=1316-1379 (64 px),
              # midpoint 1347.5, with a moderately inked and almost exactly
              # CENTRED rule at x=1345-1350 peaking 166 rows. The band is also
              # split into four sub-runs by faint speckle, not by the rule.
              # LESSON: a sound 61 px default run can sit on a leaf whose
              # windows are in open disorder. Run width alone would not have
              # caught it; the per-column profile did.
              # RUNOVERS: p.288's own gutter POSITIVE (logged p.288 n.4:gutter
              # by p7-c6, closed from both sides). p.287 -> p.288 page-crossing
              # NEGATIVE, closed from both sides by p7-c6 (p.287's right block
              # ends complete at n.9 with blank paper and no signature;
              # p.288's left block opens NUMBERED at "1 B H addunt ratione.").
              # The p.288 -> p.289 crossing was NOT run and is p7-c7's; its
              # upper side is done (n.6 ends complete, large blank tail, no
              # printer's signature -- so quire 37 is NOT on p.288 and is due
              # on p.289).
              # NOTE: Cap. VI's close is fixed POSITIVELY from the Cap. VII
              # heading and its ONE-line "De gloria paradisi." subtitle at
              # ~60% of p.288's RIGHT column -- never from the index, never
              # from p.288's running head (which already reads "BREVILOQUII
              # PARS VII. C. VII." while the whole leaf down to 60% of its
              # right column is still Cap. VI), never from white space, and
              # NEVER FROM THE TAIL, which is the doxological "Amen." -- the
              # most boundary-looking end any unit in this work can have, and
              # still not evidence.
              # RAW: p.288's body moderate on the left and WORSE on the right,
              # printing "divino impeiio ordinanti" for the band's "divino
              # imperio ordinante," -- and n.5 corroborates the band by
              # lemmatising "ordinante". Its footer is good on every digit and
              # wrong on THREE siglum letters in three consecutive notes
              # ("1!}|" for B H, "U P" for G P, "K I K L 0 P" for E I K L O P).
    # --- ITINERARIUM (pp. 295-316) ---
    295: 8,   # band-read in full by bon-itin-prol, which owns ALL EIGHT.
              # Left block nn.1-5 ending COMPLETE at n.5's "montem quietum.";
              # right block opens NUMBERED at "6 Cfr. Vitae primae" then
              # nn.7-8, ending complete at "civitatem." No runovers.
              # Anchors: nn.1-5 LEFT, nn.6-8 RIGHT. p.293 = Itinerarium
              # half-title (verified), p.294 = MEASURED BLANK.
              # Gutter 1162: default 1163/55px borderline-suspect, confirmed
              # by re-profiling (three windows 1159-1163 on 55-64px runs).
    296: 6,   # band-read in full by bon-itin-prol. nn.1-4 = the prologue's
              # (nn.1-2 anchor LEFT, nn.3-4 RIGHT); n.5 anchors on
              # "EXPLICIUNT CAPITULA" -> FORWARDED to bon-itin-capitula;
              # n.6 anchors at "in loco, quem posuit" (Cap. I, right col
              # top) -> FORWARDED to bon-itin-c1. Blocks: nn.1-3 left,
              # nn.4-6 right. No runovers.
              # Gutter 1387: default 1363/48px pointed at the true channel;
              # direct ink profile shows the low channel x=1375-1399 in all
              # four page regions. Narrow-window "runs" of 300-450px on this
              # five-region leaf are the min-collection artifact, not bands.
    297: 10,  # band-read in full by bon-itin-c1, which owns ALL TEN. Left block
              # nn.1-6, n.6 breaking MID-WORD at "-- Su-" just above the
              # signature line "S. Bonav. -- Tom. V."; right block opens with
              # n.6's unnumbered continuation then nn.7-10. Blocks 6/4 but
              # anchors 5/5 (nn.1-5 LEFT column, nn.6-10 RIGHT) -- n.6 anchors
              # RIGHT and prints LEFT, a one-note underrun on top of a runover.
              # Gutter 1187: default 1178/44px REJECTED (under the 60px floor);
              # thirteen windows agree 1187-1188 on 60-63px runs, direct body
              # profile band x=1157-1215 with the centre rule inking at
              # x~1181-1190 (midpoint 1186). RAW: this page's body is the worst
              # in the Itinerarium so far -- it DROPS A WHOLE LINE at the page
              # foot ("posuit eum Deus in paradiso" jumps straight to p.298's
              # "commutabile bonum"), losing "deliciarum 10. Sed avertens se a
              # vero lumine ad", which n.10 independently lemmatises.
    298: 9,   # band-read in full by bon-itin-c1, which owns ALL NINE. Left
              # block nn.1-6 closing complete at "Prolog. sec. 2."; right block
              # opens NUMBERED at n.7 then nn.8-9. NO runover. Blocks 6/3 but
              # anchors 4/5 (nn.1-4 LEFT, nn.5-9 RIGHT) -- a two-note overrun.
              # Gutter 1377: default 1378/60px, eleven sound windows spread
              # 1375-1378, direct profile band x=1345-1408 (rule ~1374-1380).
              # SIX of twenty-six windows returned 1245-1311 on 209-458px runs
              # -- min-collection artifact, discarded on run width alone.
    299: 10,  # band-read in full by bon-itin-c1, which owns NINE; n.10 anchors
              # at "est altius" in Cap. II sec. 1 -> FORWARDED to bon-itin-c2.
              # Left block nn.1-7, n.7 breaking at a PUNCTUATION boundary after
              # "Aristot., de Praedicam. c. de Priori."; right block opens with
              # n.7's unnumbered continuation then nn.8-10. Of the nine owned,
              # blocks and anchors COINCIDE 7/2. Gutter 1172: default 1172/59px
              # borderline, twenty-five windows spread 1169-1175 on 59-65px
              # runs, direct band x=1142-1203 (rule ~1169-1174).
              # *** THIS PAGE IS THE RUNNING-HEAD TRAP: its head already reads
              # "... C. II." while Cap. I still fills the left column and most
              # of the right. Cap. I's terminus was fixed from the in-place
              # "Cap. II." HEADING in the right column, never from the head.
    300: 7,   # band-read in full by bon-itin-c2, which owns ALL SEVEN. Blocks
              # 5 L / 2 R but anchors 3 L / 4 R -- nn.4-5 PRINT LEFT and ANCHOR
              # RIGHT, a TWO-note overrun, the largest on the span. n.5 carries
              # this chunk's only runover: left block breaks at "Ibid. VIII.",
              # right footer opens with its unnumbered continuation "text. 27.
              # seqq. (c. 4.) agitur de motu animalium." Corroborated from the
              # plate itself: p.301 n.7 cites "supra pag. 300, nota 7", so the
              # register is independently known to be exactly 7. Gutter 1364:
              # default 1365/62px looks healthy but sits ON the centre rule
              # (peak 457 rows); true band x=1334-1393, midpoint 1364.
    301: 8,   # band-read in full by bon-itin-c2, which owns ALL EIGHT. Blocks
              # 5 L / 3 R, anchors 4 L / 4 R -- n.5 prints LEFT, anchors RIGHT,
              # a one-note overrun. No runover: both blocks open numbered and
              # close complete. Gutter 1228 confirmed (default 1228/60px; band
              # x=1198-1259, rule 1229 at 1078 rows).
    302: 8,   # band-read in full by bon-itin-c2, which owns ALL EIGHT. Blocks
              # 4 L / 4 R, anchors 3 L / 5 R -- n.4 prints LEFT, anchors RIGHT,
              # a one-note overrun, the THIRD consecutive leaf on which the
              # left block overran the column division. No runover. Gutter
              # 1346: colcrop's 1344 on a 55px run REJECTED under the sub-60
              # floor; band x=1317-1376 with the rule OFF-CENTRE at 1349, which
              # is what dragged the default low.
    303: 7,   # band-read in full by bon-itin-c2, which owns only nn.1-2 (both
              # anchor LEFT, in Cap. II sec. 12-13); nn.3-7 are Cap. III's and
              # are FORWARDED to bon-itin-c3. Blocks 5 L / 2 R. n.5 breaks
              # mid-entry across the gutter -- that runover is c3's to log, NOT
              # c2's. Gutter 1196: default 1198/60px sits on a very heavily
              # inked rule (peak 1518 rows), band x=1166-1225, midpoint 1196.
              # Cap. II's terminus fixed from the in-place "Cap. III." heading
              # ~40% down the LEFT column, never from the running head.
    304: 6,   # band-read in full by bon-itin-c3, which owns ALL SIX. Blocks
              # 5 L / 1 R but anchors 3 L / 3 R -- nn.4-5 PRINT LEFT and ANCHOR
              # RIGHT, a two-note overrun, the FIFTH consecutive leaf (300-304)
              # on which the left block overran the column division. n.5 carries
              # a gutter runover breaking MID-WORD at "cum te tran-" |
              # "scendis, ratiocinantem animam te transcendere". Gutter 1330:
              # default 1330 on a 58px run -- under the frozen floor, so
              # re-derived and CONFIRMED at the band midpoint (x=1301-1359,
              # rule 1322-1334 at 618 rows).
    305: 5,   # band-read in full by bon-itin-c3, which owns ALL FIVE. Blocks
              # 3 L / 2 R but anchors 4 L / 1 R -- n.4 PRINTS RIGHT and ANCHORS
              # LEFT, an UNDERRUN, reversing the direction after five straight
              # leaves of leftward overrun. This is why the block/anchor rule is
              # stated symmetrically: do not infer the sixth leaf from the five.
              # n.3 carries a gutter runover breaking just above the signature
              # line "S. Bonav. - Tom. V.". Gutter 1229: default 1229 on a 58px
              # run, CONFIRMED at the profile (band x=1201-1258); the centre
              # rule is the LIGHTEST inked on the span (peak 267 rows).
    306: 9,   # band-read in full by bon-itin-c3, which owns only n.1 (Psalm.
              # 75, 5, anchoring in Cap. III's four-line tail at the head of the
              # LEFT column); nn.2-9 are Cap. IV's and are FORWARDED to
              # bon-itin-c4. Blocks 4 L / 5 R; n.4 runs over the gutter and is
              # c4's to log, NOT c3's. Gutter 1325 (default 1325/59px, band
              # x=1296-1355, confirmed at the profile).
              # *** THE RUNNING-HEAD TRAP FIRED A THIRD TIME HERE: the head
              # reads "... C. IV." while Cap. III still holds the top of the
              # left column. Cap. III's terminus was fixed from the in-place
              # "Cap. IV." HEADING and its subtitle, never from the head.
    307: 9,   # band-read in full by bon-itin-c4, which owns ALL NINE. Blocks
              # 5 L / 4 R and anchors 5 L / 4 R -- they COINCIDE, as they also
              # do on p.306, after six straight leaves (300-305) on which they
              # came apart. Carry no licence from that: read anchors every leaf.
              # *** THE LEFT BLOCK OPENS WITH AN UNNUMBERED FRAGMENT -- it is
              # p.306 n.9's PAGE-CROSSING continuation ("electa ut sol. Tertius
              # ibid. 8, 5. ..."), logged under bon-itin-c4. A reader assuming
              # every block opens numbered would mis-assign it to n.1 or lose
              # it outright. Gutter 1263 (default 1262/60px, band x=1233-1293).
    308: 9,   # band-read in full by bon-itin-c4, which owns only nn.1-2 (both
              # anchor LEFT, in Cap. IV secs. 7-8); nn.3-9 are Cap. V's and are
              # FORWARDED to bon-itin-c5. Blocks 7 L / 2 R; n.7 runs over the
              # gutter and is c5's to log, NOT c4's.
              # *** GUTTER 1317, AND THE BODY-ONLY WINDOW FAILS ON THIS LEAF:
              # profiled over body rows alone it returns a 161 px "band"
              # (1286-1446) because Cap. V's heading + subtitle sit inside the
              # left column at ~40% depth. The body+footer profile gives the
              # true band x=1286-1349 (64 px), matching the 1317/61px default.
              # A 161px run is as much a failure signal as a 20px one.
              # *** AND p.308 n.9 CARRIES A PAGE-CROSSING RUNOVER that c4's
              # hand-off did not name, because c4 never read p.309's footer:
              # n.9 breaks at "...cognitione creaturae in se," and continues
              # UNNUMBERED at the head of p.309's LEFT footer ("de qua est
              # sermo in hoc capitulo..."). The seventh in all of Vol V, and
              # the second in consecutive chunks of this work. bon-itin-c5
              # logs it; c4 does not.
    309: 8,   # band-read in full by bon-itin-c5, which owns ALL EIGHT. The
              # left block opens with p.308 n.9's unnumbered continuation and
              # then carries nn.1-3 (n.3 runs over the gutter); the right
              # block carries nn.4-8. Blocks 3 L / 5 R, ANCHORS 4 L / 4 R --
              # the left block UNDERRUNS the column division by one note
              # (n.4 anchors LEFT, in sec. 5, but prints RIGHT). Direction
              # reverses again: p.308 overran left by four, p.309 underruns.
              # *** GUTTER 1164, from the direct body+footer ink profile:
              # true band x=1135-1194 (60 px), split by the centre rule into
              # two ~20 px sub-bands (1137-1156, 1173-1191). The tool's 1161
              # default sits toward the LEFT sub-band, 3 px off the band's
              # midpoint -- a healthy-looking 60 px run that is still not the
              # centre.
    310: 9,   # band-read in full by bon-itin-c5, which owns only nn.1-5
              # (nn.1-4 anchor LEFT; n.5 anchors RIGHT at Cap. V sec. 8's
              # "sunt omnia"5, the last paragraph of the chapter, which runs
              # over into the right column). nn.6-9 are Cap. VI's and are
              # FORWARDED to bon-itin-c6. Blocks 7 L / 2 R, ANCHORS 4 L / 5 R
              # -- the left block overruns by three notes, and *** THE
              # CAPITULUM BOUNDARY FALLS INSIDE THE LEFT BLOCK, between nn.5
              # and 6. Block, column and capitulum structure are three
              # independent things (the p.247 shape, recurring).
              # p.310 n.7 runs over the gutter; n.7 is c6's to log, NOT c5's.
              # *** GUTTER 1397: true band x=1365-1429 (65 px), two ~28 px
              # sub-bands (1367-1394, 1401-1428). The 1396/58px default was
              # sound -- a sub-60 run that was RIGHT, on the same span as a
              # 60 px run that was WRONG. Run width triggers the look; it
              # does not decide the answer.
    311: 7,   # band-read in full by bon-itin-c6, which owns ALL SEVEN.
              # Blocks 5 L / 2 R, ANCHORS 4 L / 3 R -- the left block
              # overruns by one note. nn.1-4 anchor LEFT (sec. 2's
              # "permixto"1 and "omnimodam"2, sec. 3's "nostrae"3 and
              # "ideo"4); nn.5-7 anchor RIGHT (sec. 4's "propitiatorium"5,
              # sec. 5's "formato"6, sec. 6's "substantiarum"7).
              # p.311 n.5 runs over the GUTTER, breaking mid-parenthesis
              # and mid-phrase at "...versis etc. (Non | pauci codd. in
              # propitiatorio)" -- the fragment reads as a fresh note if
              # you do not check. Logged by bon-itin-c6; NOT forwarded by
              # anyone. The left footer block opens NUMBERED, so nothing
              # crosses from p.310; checked, not assumed.
              # *** GUTTER 1172: true band x=1143-1202 (60 px) with the
              # centre rule inked at 1168-1174. The 1172/59px default --
              # under the frozen floor -- landed exactly on the band's
              # midpoint and was RIGHT.
    312: 9,   # band-read in full by bon-itin-c6, which owns ONLY nn.1-2
              # (both anchor LEFT, in Cap. VI sec. 7: "imaginem Dei"1 and
              # "quod patrarat"2 -- the chapter's last words). nn.3-9 are
              # Cap. VII's and are FORWARDED to bon-itin-c7. Blocks
              # 6 L / 3 R. *** THE CAPITULUM BOUNDARY FALLS INSIDE THE
              # LEFT BLOCK AGAIN, between nn.2 and 3, two leaves after the
              # same shape at p.310. For c6's own two notes block and
              # anchor COINCIDE -- the first coincidence since p.307, and
              # a fact about two notes, not about the leaf.
              # p.312 n.6 runs over the gutter into the right block
              # ("...Et comedetis [agnum paschalem] festi- | nanter; est
              # enim phase..."); n.6 is c7's to log, NOT c6's.
              # The left footer block opens NUMBERED, so nothing crosses
              # from p.311; checked, not assumed.
              # *** GUTTER 1388: true band x=1356-1420 (65 px), centre
              # rule at 1388-1389. Default confirmed at the midpoint.
    313: 6,   # band-read in full by bon-itin-c7, which owns ALL SIX --
              # *** EVEN THOUGH CAP. VII FILLS ONLY THE TOP TWO-FIFTHS OF
              # THE PAGE AND THE WORK-LEVEL SCHOLION FILLS THE MIDDLE.
              # Every one of the six answers to a Cap. VII anchor (nn.1-3
              # in sec. 5's Dionysian quotation, LEFT column; nn.4-6 in
              # sec. 6, RIGHT column), and the Scholion's own text carries
              # NO footnote anchors at all -- it cites inline instead.
              # bon-itin-scholion therefore inherits NOTHING from p.313.
              # Divide by anchor even when the anchors are in a different
              # WORK-UNIT, not merely a different column.
              # Blocks 3 L / 3 R, ANCHORS 3 L / 3 R -- they COINCIDE.
              # p.313 n.3 runs over the GUTTER, and the printer's
              # signature line "S. Bonav. -- Tom. V." prints BETWEEN its
              # two halves, at the foot of the left block. Logged by
              # bon-itin-c7. The left footer block opens NUMBERED, so
              # nothing crosses from p.312; checked, not assumed.
              # *** GUTTER: THIS PAGE HAS TWO, AND THE TOOL RETURNS THE
              # WRONG ONE. p.313 stacks three regions set to different
              # measures. Cap. VII body: band 1137-1195 (59 px), rule
              # 1165-1170 -> 1166, which is what c7 uses. Scholion body:
              # band 1129-1194 (66 px), rule 1160-1162 -> 1161. The
              # colcrop default row window (45-92%) straddles both bodies
              # and reports 1161 on a 49 px run -- the SCHOLION's value.
              # The footer band reads 149 px and is unusable (the left
              # block is narrower than the column, so its band runs on
              # into white space). *** PROFILE THE REGION YOU ARE
              # TRANSCRIBING, NOT THE PAGE, on any leaf where a work ends
              # and the next unit begins in a different type. This will
              # be constant in the Sermones.

    # ---- De reductione artium ad theologiam (bon-red, pp. 319-325) ----
    # Every page's FULL footer register was read off the 450 dpi bands in
    # one sitting. The whole work is a single chunk, so no page is shared
    # with a neighbour and nothing is forwarded in or out. Four gutter
    # runovers (319 n.3, 320 n.6, 323 n.8, 325 n.5) are rendered joined
    # and counted once each. *** NO page-crossing runover anywhere in the
    # work: pp. 320-325 each open their left footer block NUMBERED, and
    # all six joints were checked, not assumed.
    319: 6,
    320: 8,
    321: 8,   # left block closes on the signature line "S. Bonav. -- Tom. V."
    322: 8,
    323: 11,  # the heaviest leaf of the work
    324: 9,
    325: 9,   # last leaf; the bare centred colophon EXPLICIT. stands below both columns

    # ---- Collationes in Hexaemeron, Collatio I (bon-hex-c1, pp. 329-335) ----
    # The Hexaemeron's pilot chunk. Every page's full register read off the
    # 450 dpi bands. *** p. 331 n. 7 RUNS OVER TO p. 332, whose left footer
    # block opens UNNUMBERED with the Averroes exposition -- the first
    # page-crossing runover in this work and the eighth in Vol V. It is
    # rendered joined in [^p331-7] and is NOT counted again on p. 332.
    # p. 329's left block holds n. 1 alone: the note on the work's title in
    # the codices fills the whole block and then runs over the gutter.
    329: 6,
    330: 8,
    331: 7,
    332: 9,
    333: 9,
    334: 9,
    335: 9,   # Collatio I ends part-way down the right column; COLLATIO II opens p. 336

    # ---- Collatio II (bon-hex-c2, pp. 336-342) ----
    # Every register read off the 450 dpi bands. TWO page-crossing runovers,
    # both found only because the joints were read: *** p. 340 n. 9 continues
    # UNNUMBERED at the head of p. 341's left block ("sub nomine Dionysii
    # vulgati sunt..."), and *** p. 341 n. 10 continues UNNUMBERED at the head
    # of p. 342's left block ("de Trin. c. 1. n. 1. seqq. ..."). Both are
    # rendered joined in the note they belong to and are NOT counted again on
    # the receiving page. p. 341's block split is 2 L / 8 R against a 5 / 5
    # anchor split -- a THREE-note underrun, the widest divergence in this work
    # so far. Collatio II ends part-way down p. 342; COLLATIO III opens below it
    # in the same leaf and claims none of p. 342's seven notes.
    336: 8,
    337: 9,
    338: 9,
    339: 9,
    340: 9,
    341: 10,
    342: 7,

    # ---- Collatio III (bon-hex-c3, pp. 342-348) ----
    # Collatio III opens at the FOOT of p. 342 and carries NO anchor of its own,
    # so p. 342's seven notes are all Collatio II's; it closes part-way down
    # p. 348, where COLLATIO IV opens below it and likewise claims none of that
    # leaf's seven notes. Registers read off the bands. TWO gutter-crossing
    # runovers (p. 343 n. 5, p. 346 n. 7) and *** ZERO page-crossing -- checked
    # leaf by leaf, every left block opening numbered, after c2 had two.
    343: 8,
    344: 6,
    345: 11,
    346: 12,
    347: 12,
    348: 7,

    # ---- Collatio IV (bon-hex-c4, pp. 348-353) ----
    # Opens at the foot of p. 348 (no anchor on its heading) and closes
    # part-way down p. 353. *** p. 353's register SPLITS ACROSS THE WORK-UNIT
    # BOUNDARY: four notes, of which nn. 1-3 answer to Collatio IV's anchors
    # (n. 1 is the Augustine "fumo viso" note against IV n. 20's own text) and
    # n. 4 is Collatio V's first, forwarded to bon-hex-c5. That leaf also
    # carries Collatio V's full-width heading and Summarium AND its two-column
    # body. Three gutter runovers (350 n. 3, 351 n. 4, 352 n. 6); ZERO
    # page-crossing, checked leaf by leaf.
    349: 9,
    350: 6,
    351: 7,
    352: 7,
    353: 4,   # nn.1-3 Collatio IV, n.4 Collatio V — both now claimed
    354: 10,
    355: 12,  # nn.11-12 print side by side on one line
    356: 11,  # n.11 runs over onto p.357's left block, unnumbered
    357: 8,
    358: 7,
    359: 7,   # Collatio V closes here; nothing forwarded
    360: 6,
    361: 8,
    362: 8,
    363: 8,   # n.8 runs over onto p.364's left block, unnumbered
    364: 6,   # the left block holds ONLY that runover; all six print right
    365: 5,
    366: 8,
    367: 11,
    368: 7,   # all seven are Collatio VII's; Collatio VIII opens below, unanchored
    369: 11,
    370: 11,
    371: 6,
    372: 3,   # n.1 Collatio VIII, nn.2-3 Collatio IX
    373: 9,
    374: 10,  # n.10 runs over the page foot into p.375's left block, unnumbered
    375: 9,
    376: 10,
    377: 5,
    378: 8,
    379: 6,   # nn.1-5 Collatio X, n.6 Collatio XI
    380: 9,
    381: 11,
    382: 9,
    383: 8,
    384: 3,   # nn.1-2 Collatio XI, n.3 Collatio XII
    385: 10,
    386: 10,  # n.5 runs over the gutter; the right block opens unnumbered
    387: 4,   # ALL FOUR are Collatio XII's -- XIII's text on this leaf carries no anchor
    388: 9,
    389: 8,   # n.4 runs over the gutter; the right block opens unnumbered
    390: 7,   # block and anchor splits coincide
    391: 9,   # n.5 runs over the gutter; the right block opens unnumbered
    392: 7,   # ALL SEVEN are Collatio XIII's -- Collatio XIV contributes only heading+Summarium
    393: 7,   # n.4 runs over the gutter; the right block opens unnumbered
    394: 8,   # n.4 runs over the gutter
    395: 9,
    396: 8,
    397: 10,  # n.5 runs over the gutter
    398: 5,   # nn.1-2 Collatio XIV, nn.3-5 Collatio XV -- boundary leaf, now complete
    399: 11,  # block split 1-3 L / 4-11 R; anchor split 1-5 L / 6-11 R
    400: 12,  # n.7 runs over the gutter; the right block opens unnumbered
    401: 9,   # n.4 runs over the gutter; the right block opens unnumbered
    402: 7,   # block and anchor splits coincide; n.7 closes the collatio
    403: 4,   # Collatio XVI opens at the head of the leaf; left block overruns by one
    404: 9,   # block split 1-3 L / 4-9 R; anchor split 1-5 L / 6-9 R
    405: 11,  # n.7 runs over the gutter; the right block opens unnumbered
    406: 10,  # both blocks open numbered; no runover
    407: 7,   # n.5 runs over the gutter; n.7 runs over the PAGE into p.408's left block
    408: 8,   # left block opens unnumbered with p.407 n.7's tail; nothing forwarded to XVII
    409: 6,   # Collatio XVII opens at the head of the leaf; block and anchor splits coincide
    410: 7,   # SKEWED leaf; n.5 runs over the gutter, right block opens unnumbered
    411: 7,   # n.4 runs over the gutter; right block opens unnumbered
    412: 8,   # n.2 runs over the gutter; n.1 is long enough to push five entries right
    413: 10,  # both blocks open numbered; no runover
    414: 4,   # BOUNDARY LEAF: nn.1-3 are Collatio XVII's, n.4 is Collatio XVIII's -- both owners now present
    415: 8,   # left block underruns by one; right block opens numbered, no runover
    416: 9,   # n.7 runs over the gutter; right block opens unnumbered
    417: 9,   # both blocks open numbered; the S. Bonav. signature line is not an entry
    418: 9,   # both blocks open numbered; no runover
    419: 5,   # BOUNDARY LEAF: all five are Collatio XVIII's; n.4 runs over the gutter
    420: 9,   # Collatio XIX's register opens here, not on p. 419; n.8 runs over the gutter
    421: 8,   # both blocks open numbered; no runover
    422: 8,   # n.4 runs over the gutter; right block opens unnumbered
    423: 11,  # both blocks open numbered; no runover
    424: 7,   # BOUNDARY LEAF: all seven are Collatio XIX's; Collatio XX carries no anchor here
    425: 4,   # Collatio XX's register opens here; both blocks open numbered, no runover
    426: 8,   # n.4 runs over the gutter; right block opens unnumbered
    427: 8,   # n.4 runs over the gutter; left block underruns the column division by two
    428: 7,   # n.4 runs over the gutter; left block overruns by one
    429: 10,  # n.5 runs over the gutter; block and anchor splits coincide at 5/5
    430: 9,   # n.6 runs over the gutter; left block overruns by one
    431: 3,   # BOUNDARY LEAF: n.1 is Collatio XX's, nn.2-3 are Collatio XXI's
    432: 7,   # both blocks open numbered; no runover; block and anchor splits coincide at 4/3
    433: 8,   # n.5 runs over the gutter; splits coincide at 4/4; left block closes with the tome signature
    434: 6,   # left block UNDERRUNS the column division by one (n.4 anchors left, prints right)
    435: 9,   # both blocks open numbered; no runover; splits coincide at 4/5
    436: 6,   # n.4 (Dionysius) runs over the gutter; left block OVERRUNS by two
    437: 2,   # BOUNDARY LEAF: n.1 is Collatio XXI's, n.2 is Collatio XXII's
    438: 7,   # block splits 5/2, anchors 4/3 — n.5 prints left and anchors right
    439: 8,   # block splits 5/3, anchors 3/5 — the widest disagreement of the collatio
    440: 7,   # n.4 runs over the gutter; block 4/3, anchors 3/4
    441: 10,  # block 6/4, anchors 5/5; left block closes with the tome signature, right with the sheet number 56
    442: 8,   # n.5 runs over the gutter; block 5/3, anchors 3/5
    443: 11,  # n.11 RUNS OVER onto p. 444; block 5/6, anchors 4/7
    444: 3,   # BOUNDARY LEAF: p.443 n.11's runover, then nn.1-2 Collatio XXII's, n.3 Collatio XXIII's
    445: 10,  # all Collatio XXIII's; n.10 runs over onto p.446
    446: 9,   # all Collatio XXIII's
    447: 10,  # all Collatio XXIII's
    448: 10,  # all Collatio XXIII's
    449: 10,  # all Collatio XXIII's; n.10 explains EXPLICIUNT + ADDITAMENTUM.
              # The Additamentum's own heading+text is transcribed separately
              # as bare (non-page-qualified) apparatus entry `51`, anchored on
              # the colophon; it is not one of this page's ten numbered
              # footer notes and so is correctly invisible to this map.
    450: 1,   # bon-hex-scholion's sole entry: the reportator's colophon, an
              # unnumbered/unanchored page-foot quotation (not a Bonaventure
              # footnote) transcribed as bare entry p450-1.

    # --- Collationes de septem donis Spiritus Sancti (pp. 457-) ---
    # Every total below was read off the 450 dpi footer bands at 2.1-2.4x,
    # both blocks per leaf, on 2026-08-27.
    457: 7,   # block 2/5, anchors 4/3 (the left block underruns by two).
              # The signature line "S. Bonav. - Tom. V." and the gathering
              # signature "58" are furniture, not entries.
    458: 9,   # block 3/6, anchors 3/6.
    459: 11,  # block 7/4, anchors 7/4.
    460: 10,  # block 4/6, anchors 5/5. n. 10 BREAKS at the foot of the page
              # ("...Ego autem") and continues unnumbered at the head of
              # p. 461's left block; it is counted once, here.
    461: 8,   # block 5/3, anchors 5/3, PLUS the inherited unnumbered runover
              # of p. 460 n. 10 standing above n. 1 - which is p. 460's entry
              # and is not counted again here.
    462: 5,   # block 3/2, anchors 3/2.
    463: 8,   # block 4/4, anchors 2/6 (the left block OVERRUNS by two - the
              # mirror of p. 457's underrun).
    464: 7,   # block 5/2, anchors 3/4. n. 5 breaks across the COLUMN division
              # mid-sentence ("...apud Petr. Lombardum" / "(in hunc locum)
              # extensiore modo exhibetur"); it is one entry, counted once.
    465: 12,  # block 5/7, anchors 6/6. n. 5 breaks across the column division
              # mid-citation ("- Gen. 19," / "26: Respiciensque uxor eius").
              # The signature line "S. Bonav. - Tom. V." and the gathering
              # signature "59" are furniture, not entries.
    466: 11,  # block 6/5, anchors 5/6.
    467: 8,   # block 6/2, anchors 3/5. n. 8 closes cleanly; p. 468 opens
              # Collatio III, so no runover is forwarded.
    468: 4,   # block 3/1, anchors 3/1.
    469: 11,  # block 6/5, anchors 5/6 (the left block overruns by one: n. 6
              # prints left, anchors right).
    470: 7,   # block 4/3, anchors 4/3. n. 4 (the long Bernard citation) breaks
              # across the COLUMN division mid-sentence.
    471: 10,  # block 4/6, anchors 4/6.
    472: 10,  # block 5/5, anchors 4/6 (n. 5 prints left, anchors right). n. 3
              # is set flush right on n. 2's last line, not on its own line.
    473: 8,   # block 4/4. ONLY nn. 1-5 are Collatio III's; nn. 6-8 anchor in
              # Collatio IV, whose display heading stands MID-LEAF on p. 473.
              # bon-don-c4 owns 6-8; do not let c4 restart p. 473 at 1.
    474: 8,   # block 6/2, anchors 4/4 (nn. 5-6 print left, anchor right).
    475: 10,  # block 4/6, anchors 6/4 (nn. 5-6 anchor left, print right) --
              # the exact mirror of p. 474 on the facing leaf.
    476: 11,  # block 6/5, anchors 6/5. The only leaf of the c4 span on which
              # block and anchor splits coincide.
    477: 12,  # block 4/8, anchors 6/6. nn. 6 and 7 are set ON THE SAME LINE
              # (n. 7 flush right) -- read the block by numeral, not by line.
    478: 8,   # block 5/3, anchors 4/4. n. 5 breaks across the column division
              # mid-sentence. n. 7 reads Psalm. 118, 125 (the raw's 123 is wrong).
    479: 6,   # SHARED leaf: COLLATIO V.'s display heading stands mid-leaf, so
              # n. 1 is Collatio IV's and nn. 2-6 are Collatio V's. Full-leaf
              # block 3/3; of c5's five, block 2/3 and anchors 3/2 (n. 4 prints
              # right, anchors left). n. 6 RUNS OVER onto p. 480 and eats most of
              # that leaf's left block.
    480: 11,  # block 3/8, anchors 5/6. The left block is short only because
              # p. 479 n. 6's runover occupies it. n. 1 reads Isai. 52, 1 (raw
              # 32); n. 4 reads ibid. 10, 15 (raw 13); n. 5 reads et 24. seqq.
              # (raw 21).
    481: 9,   # block 5/4, anchors 2/7 -- the widest divergence in the c5 span.
              # nn. 3 and 4 are set ON THE SAME LINE (third attestation of that
              # mechanism). n. 1 reads Hexaem. collat. 14 (raw 11), confirmed by
              # bon-hex-c14 n. 23 being the Samson paragraph.
    482: 10,  # block 4/6, anchors 4/6 -- they coincide. n. 4 breaks across the
              # column division mid-sentence. ⚠ gutter is 1401, NOT colcrop's
              # default 1317 (448 px run: the window straddles the body/footer
              # gap); settled from the ink profile's band 1369-1433.
    483: 7,   # SHARED leaf: COLLATIO VI.'s display heading stands mid-leaf, so
              # nn. 1-2 are Collatio V's and nn. 3-7 are Collatio VI's. Full-leaf
              # block 3/4; of c6's five, block 1/4 and anchors 1/4 -- the only
              # leaf of the c6 span on which block and anchor splits coincide.
    484: 9,   # block 4.5/4.5, anchors 3/6. n. 5 (Bernard, Homil. 2 n. 4) BEGINS
              # in the left block and finishes in the right; rendered joined.
    485: 7,   # block 1.5/5.5, anchors 2/5. n. 2 -- the long editorial note on the
              # rubus as a figure of Mary -- eats most of the left block and runs
              # over into the right. It reads Hexaem. collat. 11. n. 15 (raw 13),
              # confirmed by bon-hex-c11 n. 15 being the burning-bush paragraph.
              # ⚠ gutter is 1388, NOT colcrop's default 1296: this leaf is FADED,
              # so thresh=110 starves and the run blows out to 436 px. Re-profile
              # at thresh 140-180.  (Applies to p. 486 too; see below.)
    486: 9,   # block 2.5/6.5, anchors 6/3 -- this leaf INVERTS the usual
              # asymmetry, six of nine anchoring left. n. 3 (the Humbelina
              # exemplum) spans both blocks; rendered joined. ⚠ FADED leaf:
              # gutter is 1388 against colcrop's default 1296 on a 436 px run.
    487: 9,   # block 5/4, anchors 4/5. n. 5 prints left, anchors right.
              # ⚠ FADED leaf: gutter is 1174 against colcrop's default 1330 on a
              # 404 px run -- 156 px wrong, the largest miss recorded in Vol V.
    488: 9,   # block 5.5/3.5, anchors 5/4. n. 6 (Gregory / Jahel / Isidore)
              # spans both blocks; rendered joined. Three digits corrected: n. 3
              # reads Cap. 3, 14. et 15. (raw 13); n. 4 reads n. 53 and n. 51
              # (raw 33 and 31); n. 5 reads Luc. 2, 35. (raw 33). n. 8 is the
              # `Epist. <roman>. <ch>, <v>` cousin shape (I Petr. 2, 6), third
              # attestation -- invisible to the citation index, never mis-bound.
    489: 5,   # SHARED leaf: COLLATIO VII.'s display heading stands mid-leaf, so
              # n. 1 is Collatio VI's and nn. 2-5 are Collatio VII's (forwarded
              # to bon-don-c7). Full-leaf block 3/2.
    490: 8,   # block 4.5/3.5, anchors 4/4. FOURTH attestation of two notes set on
              # ONE LINE: n. 2 (the Bonelli codex-collation note) ends flush left
              # and n. 3 (Cap. 8, 12.) is set flush right on that same line. Read
              # the block by numeral, never by line. ⚠ gutter 1383 measured on a
              # 46 px run; step (3) fired and REPRODUCED the default at thresh
              # 110/140/160/180 -- a narrow run, not a starved threshold.
    491: 7,   # block 3/4, anchors 2/5. n. 3 (Isaias / Bernard, identifying the
              # Epist. ad Fratres de Monte Dei as Guigo's) spans both blocks;
              # rendered joined. n. 1 reads Exod. 25, 18. (raw 23).
    492: 9,   # block 4/5, anchors 5/4. n. 7 reads Ps. 65, 15 (raw 63). n. 6 is
              # Epist. I. Tim. 4, 8 -- names its book, so NOT the cousin shape.
    493: 7,   # SHARED leaf: COLLATIO VIII.'s display heading stands mid-leaf, so
              # nn. 1-6 are Collatio VII's and n. 7 is Collatio VIII's (forwarded
              # to bon-don-c8). Full-leaf block 3/4. n. 2 reads c. 6, 25. 30. et
              # 31. (raw 23). n. 4 is Libr. I. 5, 3. -- NINTH attestation of the
              # book-number-only genre trait. ⚠ gutter 1183, measured on the
              # UPPER region (rows 0.08-0.38) only: the default returns 1532 on a
              # 1 px run because the leaf stacks four regions.
    494: 10,  # block 5.5/4.5, anchors 3/7. n. 6 (the Cato/Aristotle note) spans both
              # blocks; rendered joined. n. 6 reads (pag. 154) (raw 134) and n. 9 reads
              # Epist. II. Cor. 10, 5 (raw 10, 3) -- both 3/5 class, the second settled
              # by sense (10:5 is the verse the note quotes). ⚠ gutter 1352 on a 54 px
              # run: step (3) fired and found a 14 px centre-rule island inside the
              # band, i.e. the frozen "heavily inked rule" case. Default adopted.
    495: 10,  # block 6/4, anchors 3/7. FIFTH attestation of two notes set on ONE LINE:
              # n. 3 (Psalm. 48, 13.) ends flush left and n. 4 (Prov. 2, 3-5.) is set
              # flush right on that same line. n. 10 reads Ps. 35, 10 (raw 33).
              # ⚠ gutter 1160, corrected from a default of 1154 measured on a 74 px run
              # -- ABOVE the sound band, which is as much a failure signal as below it.
    496: 11,  # block 6.5/4.5, anchors 5/6. n. 7 (Gen. 2, 19 / II. Sent. littera
              # Magistri) spans both blocks; rendered joined. Gutter 1387 on a healthy
              # 62 px run, confirmed by the ink profile.
    497: 6,   # block 4.5/1.5, anchors 2/4. The lightest register of the span BY COUNT
              # and the heaviest by measure: n. 5 (Boethius on the cyclic number, with
              # Rupert of Deutz and Richard of St Victor) is the longest single entry in
              # the Septem Donis and fills most of the leaf's foot. The signature line
              # S. Bonav. -- Tom. V. and the sheet number 63 print inside this register.
              # Gutter 1223 on a 58 px run with the most heavily inked centre rule of
              # the span (island peak 1052).
    498: 9,   # SHARED leaf: COLLATIO IX.'s display heading stands mid-leaf, BUT ALL NINE
              # NOTES ARE COLLATIO VIII's -- Collatio IX has only a heading, a subtitle
              # and an (unanchored) Summarium on this leaf, so NOTHING is forwarded to
              # bon-don-c9. A shared leaf implies a runover only when the incoming unit's
              # BODY reaches the leaf. Block 4.5/4.5, anchors 3/6; n. 5 spans both
              # blocks. n. 2 is Libr. II. 7, 28. -- TENTH attestation of the
              # book-number-only genre trait. n. 8 reads Sap. 9, 15. (raw 9, 13).
              # ⚠ gutter 1306, measured on the UPPER region (rows 0.06-0.52) only: the
              # default returns 1294 on a 13 px run because the leaf stacks four regions.
    499: 7,   # bon-don-c9 opens here: Collatio IX's FIRST numbered paragraph is on this
              # leaf, and p. 498 forwarded nothing, so the register restarts at 1 legitimately.
              # Block 4/3, anchors 4/3 -- the two splits coincide, no note crosses the gutter.
              # n. 1 reads III. Sent. d. 35. q. 1. (raw 33); n. 7 reads et v. 25 (raw 23) and
              # is the FOURTH attestation of the cousin shape Epist. <roman>. <ch>, <v>
              # (Epist. I. 1, 19. = I Cor. 1:19, book named only in the body).
              # ⚠ n. 3 ends "In Vulgata interseruntur multa" with NO final period, as printed.
              # Gutter 1229: default sat on a 55 px run, profile band 1199-1257 midpoint 1228,
              # so the default was CONFIRMED, not corrected.
    500: 8,   # block 5/3, anchors 4/4 -- the splits do NOT coincide: n. 5 prints in the left
              # block and anchors in paragraph 6, which opens the right column. No note crosses
              # the gutter. Gutter 1347 on a healthy 62 px run, used as measured.
    501: 7,   # block 3.5/3.5, anchors 4/3. n. 3 -- the Rufinus/Baronius/Peter de Natalibus
              # dossier on Gregory Nazianzen's dream -- spans both blocks and is the longest
              # entry of the span. ⚠ gutter 1169, NOT the default 1147: colcrop returned 1147
              # on a 3 px run (WEAK RUN) and 21 of 24 windows repeated it; the ink profile gave
              # band 1140-1198, midpoint 1169, island 1165-1173 at peak 659 -- a heavily inked
              # centre rule sitting on the minimum. 22 px correction.
    502: 11,  # block 5/6, anchors 5/6, no note crossing the gutter. The heaviest register of
              # the span. n. 5 reads Prov. 25, 12. (raw 23) and n. 7 tertius Sap. 3, 15.
              # (raw 1S), both settled by the verses the body quotes.
              # ⚠ gutter 1399, NOT the default 1303-1329: this is the body/footer-gap mechanism
              # in its blown-out form (388-453 px runs) on a leaf with NO inked centre rule
              # (island peak 5-8). Every window from 0.12-0.72 to 0.40-0.72 returned band
              # 1365-1433, midpoint ~1399. ~96 px correction.
              # ⚠ The scan (not the printing) is smeared across "melius" and "adulatione" in
              # the right column; the reading is fixed by n. 6's own citation, Eccle. 7, 6.
    503: 7,   # THE LAST LEAF OF THE WORK. block 4/3, anchors 4/3. The full-measure line
              # EXPLICIUNT COLLATIONES DE DONIS SPIRITUS S. stands between the columns and the
              # footer rule, and fixes the work's end POSITIVELY at 503 (the work map's ~503).
              # n. 3 reads Isai. 5, 20 (raw S). ⚠ n. 7 prints "Seq locus est" with NO period
              # after Seq, verified at 4x and set as printed. n. 5 is Libr. III. Reg. 10, 18.,
              # which NAMES its book and is therefore NOT the bare genre trait.
              # Gutter 1147: the whole-leaf profile returns a 32 px island because the default
              # window straddles body, EXPLICIUNT line and register; re-profiled over rows
              # 0.10-0.55 the default is CONFIRMED (band 1118-1176, midpoint 1147).

    # --- Collationes de decem praeceptis (the third reportatio, pp. 507-532) ---
    507: 6,   # OPENING LEAF. block 2/4, anchors 2/4. COLLATIO I. carries NO apparatus
              # anchor (4x). The left footer holds only TWO notes: the OCR reads an em-dash
              # inside n. 2 as a third marker, but on the plate the codex-C addition
              # "Et multum convenienter praemittitur motivum" is the SECOND HALF OF n. 2.
              # Gutter 1157 adopted per the mini-pilot (colcrop gives 1178 on a 15 px run --
              # the stacked heading + subtitle + Summarium failure).
    508: 8,   # block 6/2, anchors 6/2. n. 1 is Cap. 14, 15. et 16. (raw "U, 13."); n. 5 is
              # Cap. 26, 14. et 16 (raw "26, U."); n. 6 is Psalm. 37, 11. (raw "37, M.");
              # n. 8 is Matth. 25, 41 (raw "25, il"). Four raw digits, four corrections.
              # Gutter 1418 measured clean on a 56 px run.
    509: 9,   # block 8/1, anchors 8/1. n. 3 is `Epist. I. 5, 3.` -- the cousin shape the
              # build-citations barrier does NOT cover (the body names John aloud).
              # n. 8's long Augustine block carries I. Cor. 15, 27. and [Rom. 8, 35.]
              # (raw "13, 27" and "8, 33"). n. 9 is Libr. I. Confess., which NAMES its work.
              # Gutter 1285 measured clean on a 59 px run.
    510: 7,   # SHARED LEAF -- and it forwards NOTHING. All seven notes are Collatio I's;
              # COLLATIO II's heading and Summarium stand on this leaf but its numbered
              # body does not begin until p. 511, so the p. 498 rule governs. block 3/4.
              # n. 1 is Hexaem. collat. 4. n. 19 (raw "collat. i."). ⚠ n. 3's
              # "supra pag. 121, nota 3" reads as 124 at 1.3x -- re-read at 4x, it is 121.
              # Gutter 1298: colcrop's 16 px run is the loud value, but two row windows
              # clearing the COLLATIO II block (0.15-0.55, 0.20-0.60) return a 58 px band
              # 1270-1327 with the SAME midpoint 1298. Default confirmed.
    511: 6,   # bon-praec-c2 opens its register here: Collatio II's FIRST numbered
              # paragraph is on this leaf, p. 510 forwarded nothing, so the register
              # restarts at 1 legitimately -- the p. 498 rule attested from the receiving
              # side at this seam. The Summarium finishes at the head of this leaf, above
              # the body, and is unanchored on BOTH leaves. Block 2/4, anchors 2/4.
              # n. 1 reads Ps. 118, 115. Gutter 1263 measured clean on a 61 px run.
    512: 8,   # block 2.5/5.5, anchors 3/5. n. 3 (the long Vatican longior expositio)
              # spans both blocks; rendered joined. n. 2 is Hexaem. collat. 8. n. 4. seqq.
              # (raw "n. l."); n. 8 is Enarrat. in Ps. 69. n. 13 (raw "Ps. C9.").
              # ⚠ n. 8 RUNS OVER onto p. 513's footer block -- its last two lines are set
              # above p. 513's own n. 1. A register runover, NOT a hand-off: the note
              # belongs to p. 512's sequence throughout, and reading it as p. 513's would
              # invent a spurious tenth entry there. Gutter 1302 clean on a 60 px run.
              # ⚠ The marginale at paragraph 9 is PRINTED INCOMPLETE -- it reads
              # "Duplex no-" and nothing follows (read at 3x and 4x; the line beneath is
              # blank and the marginale sits well inside the trimmed edge).
    513: 9,   # block 4/5, anchors 5/4 -- the splits do NOT coincide; no note crosses the
              # gutter. n. 8 reads Psalm. 95, 5. (raw 93), confirmed by sense: Ps. 95:5 is
              # the omnes dii gentium daemonia that paragraph 20 quotes. n. 7 is
              # Epist. I. Cor. 8, 4 -- names its book, so NOT the cousin shape. The
              # signature line S. Bonav. -- Tom. V. and the sheet number 65 print inside
              # this register. ⚠ gutter 1213 on a 48 px run -- BELOW the sound band, so
              # step (3) fired and found a 13 px centre-rule island (peak 466) inside a
              # band 1186-1238 whose midpoint is 1212, with 24 row windows agreeing within
              # 3 px. The frozen "heavily inked rule" case; default adopted.
    514: 6,   # block 4/2, anchors 4/2. n. 6 reads haeres. 25. n. 1 (raw "2S.") and
              # sub n. 104. de Saracenis (raw "n. 101."). n. 2 is Libr. II. de Doctr.
              # christiana -- names its WORK, so NOT the book-number-only genre trait.
              # ⚠ gutter 1290 on a 52 px run: the skew screen shows the gutter walking
              # 15 px down the leaf, so the narrow run is DRIFT, not an inked rule. One
              # split still suffices (max left 1262 < min right 1309) and the windows
              # cluster at 1290-1294; default adopted.
    515: 5,   # SHARED leaf -- and unlike p. 510 it DOES forward. COLLATIO III's display
              # heading, subtitle and Summarium stand mid-leaf AND its numbered body
              # begins on the leaf, so the register splits: nn. 1-3 are Collatio II's
              # (bon-praec-c2) and nn. 4-5 are Collatio III's (forwarded to bon-praec-c3).
              # ★ The two interior boundaries of this work so far answer OPPOSITE ways
              # under one test -- the p. 498 rule -- so no boundary's answer may be copied
              # forward to the remaining four (pp. 519, 522, 525, 529). Full-leaf block
              # 3/2. ⚠ gutter 1258, measured on the UPPER region (rows 0.09-0.33) only:
              # the default returns 1274 on a 1 px run because the leaf stacks the
              # COLLATIO III block across the gutter at roughly 65-73 % down the page.
              # Four windows over that region agree on a 64 px band 1227-1290.
              # ⚠ c3 re-measured the LOWER region (rows 0.75-0.93, the two columns
              # beneath that block) and got 1254 on a clean 63 px band 1223-1285. The two
              # halves of the leaf differ by 4 px and BOTH are right -- region rule.
    516: 6,   # block 4/2, anchors 2/4 -- the left block holds nn. 1-4 although nn. 3 and 4
              # anchor in the right column (the standing overrun case). gutter 1336: the
              # default returns 1327 on an 8 px run because the centre rule inked heavily
              # (island 1333-1342, peak 510); band 1307-1365 (59 px) and every wide window
              # agree at 1335-1338. The skew screen's 45 px drift is the head slice
              # catching the running head, not skew.
    517: 8,   # block 6/2, anchors 4/4 -- left block overruns by two. gutter 1209 (61 px)
              # clean as returned. n. 4 is `Libr. IV. Reg. 1, 13`, the FIRST instance in
              # this work of the unresolvable `Libr. <roman>.` scripture-book shape;
              # settled by sense (the third captain of fifty before Elijah).
    518: 8,   # block 3/5, anchors 4/4 -- here the left block UNDERRUNS by one: n. 4
              # anchors at ¶ 20 in the left column, its entry prints in the right block.
              # gutter 1363 (58 px) clean. ⚠ n. 3 is the densest raw failure in the span
              # (`oejttos` for `veritas`, `ceritatv!` for `veritatis`, `adiscrete` for
              # `« discrete`); the plate is the only witness and the body prose either
              # side of it is clean.
    519: 8,   # SHARED leaf -- and it FORWARDS, as p. 515 did and p. 510 did not. nn. 1-7
              # are Collatio III's (bon-praec-c3; n. 1 answers ¶ 25's `ad Titum`, n. 7
              # ¶ 27's `in Levitico`) and n. 8 (`Exod. 20, 8.`) is Collatio IV's, because
              # Collatio IV's numbered ¶ 1 begins on the leaf and carries the anchor.
              # ★ The tally is now one "no" and two "yes" across three boundaries, and it
              # may NOT be summed: the p. 498 rule is re-asked on the plate at pp. 522,
              # 525 and 529. Two consecutive "yes" answers are not a pattern.
              # Block 2/6, anchors 2/5 -- the only leaf in c3's span where the block break
              # coincides with the anchor break. ⚠ gutter 1177, measured on the UPPER
              # region (rows 0.10-0.40) only: the default returns 1164 on a 1 px run
              # because the COLLATIO IV block occupies roughly 45-60 % of the leaf.
              # Band 1146-1207 (62 px), 3 px centre-rule island.
              # ⚠ bon-praec-c4 re-measured the LOWER region (below the COLLATIO IV
              # block) and got 1178 on band 1164-1193 with a 26 px island. The two
              # halves of THIS leaf agree to within 1 px where p. 515's differed by
              # 4 px -- both are the region rule; a region value is checkable against
              # the other region, never predictable from it.
    520: 8,   # block 3/5, anchors 3/5 -- the only exact block/anchor coincidence in
              # c4's span. ⚠ gutter 1320: the default is a LOUD failure, 1347 on an
              # 8 px run, because the centre rule inked heavily and off centre (5 px
              # island, peak 582) inside a clean 63 px band 1289-1351. The skew screen
              # reports 61 px of drift, but six of its eight slices read 1283-1351 and
              # only the two head slices fork -- the frozen INKED-RULE case, not skew.
              # ⚠ n. 5 is `Epist. I. 3, 15.` where the raw gives `3, 13.`: the 3/5 class
              # in an apparatus digit, settled by sense (I Pet. 3:15 is the sentence the
              # note answers). ⚠ n. 3 opens a SECOND quotation with a guillemet and
              # never closes it -- the printing, read at 2.4x; transcribed as printed
              # on the p. 512 `Duplex no-` precedent.
    521: 7,   # block 4/3, anchors 3/4 -- the left block overruns by one AND n. 4's own
              # text runs over into the right block. That runover is an IN-PAGE COLUMN
              # runover: not a page runover, not a hand-off, and it changes no numbering.
              # ⚠ gutter 1255 on a 51 px run -- under the 60 px confidence floor, so
              # escalated; 23 of 24 windows agree within 4 px at 1253-1257 and the band
              # 1230-1281 gives midpoint 1255. The default is CONFIRMED, not corrected.
              # The skew screen's 185 px "drift" is two head slices catching the running
              # head and the body/footer gap, and is discarded.
    522: 8,   # SHARED leaf -- and it FORWARDS, as pp. 515 and 519 did and p. 510 did not.
              # nn. 1-7 are Collatio IV's (bon-praec-c4; n. 1 answers ¶ 14's `volatilia`,
              # n. 7 ¶ 16's `dicit Psalmus`) and n. 8 (`Exod. 20, 12: Honora... dabit
              # tibi.`) is Collatio V's, because Collatio V's numbered ¶ 1 (`Honora
              # patrem tuum`) begins on the leaf, below the COLLATIO V heading and
              # Summarium, and carries the anchor.
              # ⛔ The tally is now one "no" and three "yes" across four boundaries, and
              # it STILL may not be summed: the p. 498 rule is re-asked on the plate at
              # pp. 525 and 529. Three consecutive "yes" answers are not a pattern.
              # ⭐ p. 522 is structurally the SAME leaf-shape as p. 510, which forwarded
              # nothing -- heading + subtitle + Summarium full-measure mid-leaf. The
              # difference is one line of body. Leaf shape does not decide it.
              # Block 3/5, Collatio IV's anchors 3/4. ⚠ gutter 1316, measured on the
              # UPPER region (rows 0.15-0.45): the default returns 1374 on a 326 px run,
              # nonsense far ABOVE the sound band, because the COLLATIO V block fills the
              # lower half. Band 1300-1334, 13 px island, window median 1315.
              # ⭐ bon-praec-c5 re-measured the LOWER region of this leaf -- the three
              # lines of Collatio V's ¶ 1, a region only 0.04 of the leaf deep and so too
              # thin for the window loop, which needs 0.12 and returns nothing. Step 3
              # alone decides, and only at a RAISED threshold: at ink<110 the region
              # gives a meaningless 101 px run with NO island, because the centre rule
              # printed grey on this forme. At thr 150-200 the columns close at 1284 and
              # 1345 with an isolated island 1313-1316 (peak 142), midpoint 1314 -- 2 px
              # from c4's 1316 for the upper region. A region value is checkable against
              # the other region and never predictable from it, and here the check is
              # what licenses the number: the region alone could not have produced one.
    523: 8,   # block 5/3, anchors 3/5 -- an exact inversion. gutter 1276 on a 60 px run,
              # exactly at the confidence floor, so escalated: 21 of 24 windows agree at
              # 1276-1277, band 1247-1306, 8 px island peak 492 dead centre. The default
              # is CONFIRMED, not corrected. The skew screen's 197 px drift is the two
              # head slices forking; discarded.
    524: 8,   # block 4/4, anchors 4/4 -- the SECOND exact block/anchor coincidence in
              # this work, after p. 520.
              # ⭐⭐ NEW GUTTER MECHANISM, the INVERSE of the frozen inked-rule case:
              # THE CENTRE RULE CAN PRINT TOO LIGHT FOR THE ink<110 THRESHOLD, and then
              # the profile reports NO island and a run that is too WIDE. The default
              # returns 1356 on a 75 px run -- wider than the sound 58-64 px band -- and
              # the window consensus blows out (69 px spread, runs of 211-458 px),
              # because the criterion had no rule to hold on to. At thr 180 the rule
              # stands isolated at 1360-1364; four separate row regions all return band
              # 1332-1392, midpoint 1362 ADOPTED. ⚠ The same faintness is visible in the
              # TYPE of the right column (intelligitur, debilitantur, adiutorio print
              # grey), so it is ONE physical fact about the forme -- rule and type inked
              # together -- not two coincidences. The tell is a wide run with no island,
              # on a volume where the island is on essentially every leaf.
    525: 4,   # SHARED leaf -- and it FORWARDS, as pp. 515, 519 and 522 did and p. 510
              # did not. nn. 1-3 are Collatio V's (bon-praec-c5; n. 1 answers ¶ 20's
              # `episcopus Parisiensis`, n. 2 ¶ 21's `tenellis`, n. 3 ¶ 21's closing
              # `mortuus est ille`) and n. 4 (`Exod. 20, 13-15. -- Seq. locus est Ps.
              # 118, 6; tertius Iac. 2, 10...`) is Collatio VI's, because Collatio VI's
              # numbered ¶ 1 (`Non occides. Non moechaberis. Non furtum facies`) begins
              # on the leaf, below the COLLATIO VI heading and Summarium, and carries the
              # anchor at `facies`.
              # ⛔ The tally is now one "no" and four "yes" and it STILL may not be
              # summed. ONLY p. 529 is left, and it is the work's LAST boundary -- there
              # is no later chunk to catch a wrong answer there. Re-ask it on the plate.
              # ⭐ Sharpest block-vs-anchor case in the work: block 1/3, and NOT ONE of
              # Collatio V's three anchors stands in the left column, yet the left block
              # carries n. 1 (six lines long, it opened the block); meanwhile Collatio
              # VI's n. 4 anchors LEFT and prints last in the RIGHT block. Uncorrelated
              # in both directions on one leaf. Read anchors, only anchors.
              # ⚠ gutter 1216 for the UPPER region (rows 0.08-0.50): the default returns
              # 1168 on a 4 px run because the COLLATIO VI heading, subtitle, Summarium
              # and ¶ 1 fill the leaf below 50 %. Band 1186-1247 (62 px), 2 px island
              # peak 301, 15 of 23 windows agree at 1216-1217.
    526: 6,   # bon-praec-c6, own register (6 numbered + 1 unanchored editorial note,
              # the unanchored one not counted in this per-page footnote total).
    527: 8,   # bon-praec-c6, own register.
    528: 9,   # bon-praec-c6, own register.
    529: 6,   # SHARED leaf -- FORWARDS, the work's last boundary and the sixth
              # measured (bon-praec-c6/c7). n. 1 is Collatio VI's (bon-praec-c6); nn.
              # 2-6 are Collatio VII's (bon-praec-c7), because Collatio VII's numbered
              # ¶ 1 (`Non loqueris contra proximum tuum falsum testimonium...`) begins
              # on the leaf, below the COLLATIO VII heading and Summarium, and carries
              # the anchor at `eius`².
    530: 7,   # bon-praec-c7, own register -- ordinary two-column leaf, no shared
              # boundary at either end.
    531: 12,  # bon-praec-c7, own register.
    532: 2,   # bon-praec-c7, own register -- the work's last leaf; EXPLICIUNT
              # COLLATIONES DE DECEM PRAECEPTIS. closes the work full-measure beneath
              # both columns, with these two notes printed below it.
    # Sermones selecti de rebus theologicis (pp. 535-579) -- the volume's last
    # work. p. 533 half-title, p. 534 measured blank.
    535: 4,   # bon-serm-s1, the work's OPENING leaf. Anchors split 2/2 across the
              # columns; the footer blocks split 1/3, because n. 1 is a long
              # editorial cross-reference note that fills the left block ALONE and
              # RUNS OVER THE GUTTER to finish at the head of the right block.
              # SERMO I. and its subtitle carry no anchor.
    536: 9,   # bon-serm-s1, own register. Anchors L nn. 1-6, R nn. 7-9; the footer
              # blocks split 5/4, so the left block UNDERRUNS the anchor division by
              # one (n. 6 is anchored in the left column, printed in the right block).
    537: 8,   # bon-serm-s1, own register. Anchors L nn. 1-4, R nn. 5-8; the footer
              # blocks split 5/3, so the left block OVERRUNS by one -- the mirror of
              # p. 536, on the very next leaf. The foot also carries the gathering
              # signature `S. Bonav. -- Tom. V.` and the numeral 68; neither is a note.
    538: 12,  # bon-serm-s1, the sermon's last leaf. Anchors L nn. 1-5, R nn. 6-12;
              # the footer blocks split 6/6, so the left block overruns by one again.
              # n. 2 WRAPS to a second line inside the left block and the djvu raw
              # drops that line entirely -- it is not a runover. Sermo I closes here
              # on a printed `-- EXPLICIT.`; p. 539 is a leaf edge (SERMO II. at the
              # head), so nothing is forwarded.
    539: 4,   # bon-serm-s2 (PASS A), the sermon's OPENING leaf -- LEAF EDGE, split
              # 0/all. n. 1 is the anchor on the italic SUBTITLE (Sermo II's subtitle
              # IS anchored, unlike Sermo I's), and its note is the Bonelli/Laurentian
              # provenance note. Anchors: subtitle + L nn. 2-3, R n. 4; footer blocks
              # split 2/2, and n. 2 RUNS OVER THE GUTTER (breaks at `auctorem
              # principaliter quidem agere`, completes at the head of the right block).
    540: 10,  # bon-serm-s2, own register. Anchors L nn. 1-4, R nn. 5-10; the footer
              # blocks split 3/7, so the left block UNDERRUNS by one. Nothing forwarded.
    541: 12,  # bon-serm-s2, own register. Anchors L nn. 1-6, R nn. 7-12; the footer
              # blocks split 9/3 -- a divergence of THREE, the widest so far in this
              # work. n. 9 RUNS OVER THE GUTTER (breaks at `Post facere cod. Assisiens.
              # (et`).
    542: 13,  # bon-serm-s2, own register. Anchors L nn. 1-6, R nn. 7-13; the footer
              # blocks split 6/7 -- anchors and blocks AGREE on this leaf. No runover.
    543: 12,  # bon-serm-s2, own register. Anchors L nn. 1-7, R nn. 8-12; the footer
              # blocks split 5/7, so the left block UNDERRUNS by two. n. 12 (Gregory,
              # IV Moral. c. 36 n. 70) BREAKS OFF at the foot at `Sed in eisdem multis
              # man-` and completes at the HEAD of p. 544's left block: a PAGE-CROSSING
              # runover, counted here, on the leaf where it opens.
    544: 11,  # bon-serm-s2, own register -- its left block OPENS with p. 543 n. 12's
              # runover, above its own n. 1, so the register is NOT indented at n. 1.
              # Anchors L nn. 1-5, R nn. 6-11; blocks split 6/5, so the left block
              # overruns by one. n. 6 RUNS OVER THE GUTTER. The chunk's first
              # lumen site (Wisd. 6:23) is anchored on this leaf at n. 9.
    545: 13,  # bon-serm-s2, own register. Anchors L nn. 1-7, R nn. 8-13; blocks split
              # 8/5, so the left block overruns by one. The gathering signature
              # `S. Bonav. -- Tom. V.` stands beneath the left block and the signature
              # numeral `69` beneath the right; neither is apparatus and neither is
              # counted in the 13.
    546: 12,  # bon-serm-s2, own register. Anchors L nn. 1-7, R nn. 8-12; blocks split
              # 7/5 -- anchors and blocks AGREE. No runover.
    547: 12,  # bon-serm-s2, own register. Anchors L nn. 1-6, R nn. 7-12; blocks split
              # 5/7, so the left block UNDERRUNS by one. No runover.
    548: 12,  # bon-serm-s2, the last leaf wholly inside Pars I. Anchors L nn. 1-6,
              # R nn. 7-12; blocks split 6/6 -- anchors and blocks AGREE. n. 12 closes
              # complete, so nothing crosses into p. 549; but the BODY does: para. 36
              # opens here and completes at the head of p. 549's left column.
    549: 11,  # bon-serm-s2 (PASS B closes the leaf). SHARED between the two passes
              # of the one chunk, not between chunks: Pars I's para. 36 completes at
              # ~24% of the left column and para. 37 opens beneath it. Anchors L
              # nn. 1-5, R nn. 6-11 (5/6); footer BLOCKS split 3/8 -- the left block
              # holds only nn. 1-3, so it UNDERRUNS the anchor break by two. n. 1 is
              # Pass A's (Prov. 24, 16 on para. 36's `resurget`); nn. 2-11 are Pass
              # B's. The register opens indented at its own n. 1 and n. 11 closes
              # complete, so nothing crosses either page break in the apparatus.
    550: 10,  # bon-serm-s2. Anchors L nn. 1-5, R nn. 6-10 (5/5); footer blocks split
              # 6/4 -- the left block OVERRUNS by one (n. 6 answers `animadvertatur`
              # in the RIGHT column). Register opens indented at n. 1, n. 10 closes
              # complete: no runover either way.
    551: 13,  # bon-serm-s2. Anchors L nn. 1-6, R nn. 7-13 (6/7); footer blocks split
              # 8/5 -- the left block OVERRUNS by two, and n. 8 (the long note on the
              # failure of codd. A C) RUNS OVER THE GUTTER into the head of the right
              # block. Logged `p.551 n.8:gutter`.
    552: 10,  # bon-serm-s2. Anchors L nn. 1-3, R nn. 4-10 (3/7); footer blocks split
              # 4/6 -- the left block OVERRUNS by one, and n. 4 RUNS OVER THE GUTTER
              # (breaking at `quibus-`). Logged `p.552 n.4:gutter`. n. 4 also carries
              # this chunk's ONLY `fundam. N` site (`fundam. 3`), rendered
              # *fundamentum* 3 per the scientia-Christi ruling 5.
    553: 3,   # bon-serm-s2 closes here at ~25% of the RIGHT column on a printed
              # `— Exᴘʟɪᴄɪᴛ.`; SERMO III's display heading, anchored subtitle and
              # full-measure Summarium fill the rest of the leaf. SHARED 2/1: nn. 1-2
              # are Sermo II's (anchored at `temporis` and `iustitiae` in the right
              # column); n. 3 is SERMO III's subtitle note and belongs to
              # `bon-serm-s3` -- it opens in the left block and RUNS OVER THE GUTTER,
              # and that runover is s3's to log, NOT s2's.
    554: 6,   # bon-serm-s3 (PASS A). Anchors L nn. 1-3, R nn. 4-6 (3/3); footer
              # blocks 3/3 -- they AGREE. n. 3 RUNS OVER THE GUTTER, breaking
              # mid-word at `de sa-` / `-crosanctissimo`. Logged `p.554 n.3:gutter`.
    555: 14,  # bon-serm-s3 (PASS A). Anchors L nn. 1-7, R nn. 8-14 (7/7); footer
              # blocks 7/7 -- they AGREE. No runover: the left block closes complete
              # at `dissipat etc.` and the right block opens indented at its own n. 8.
    556: 8,   # bon-serm-s3 (PASS A). Anchors L nn. 1-3, R nn. 4-8 (3/5); footer
              # blocks 6/2 -- the left block OVERRUNS BY THREE. n. 6 RUNS OVER THE
              # GUTTER, breaking at `substituimus` / `post mentium`.
    557: 11,  # bon-serm-s3 (PASS A). Anchors L nn. 1-6, R nn. 7-11 (6/5); footer
              # blocks 5/6 -- the left block UNDERRUNS by one. n. 5 RUNS OVER THE
              # GUTTER, breaking at `parum inter se variantes;` / `secuti sumus D.`
    558: 11,  # bon-serm-s3. Anchors L nn. 1-5, R nn. 6-11 (5/6); footer blocks 5/6 --
              # they AGREE. n. 5 RUNS OVER THE GUTTER (`a Vulgata recedentes,` /
              # `ter habent`). PASS A writes nn. 1-8 (through the close of Pars I at
              # the end of numero 16); nn. 9-11 are anchored in numero 17, which opens
              # Pars II and is PASS B's. The leaf is therefore legitimately PENDING
              # at nn. 9-11 until Pass B closes it.
              # !! p. 558 n. 4's SUPERSCRIPT NUMERAL DID NOT PRINT -- the entry stands
              # indented in its own paragraph between nn. 3 and 5 with no numeral on
              # the plate. Ownership is unambiguous (Exod. 3, 1 seqq., matching the
              # body anchor at `Exodi tertio`). Not a miscount.
    559: 9,   # bon-serm-s3 (PASS B). Anchors L nn. 1-4, R nn. 5-9 (4/5); footer
              # blocks 5/4 -- the ANCHOR/BLOCK DIVERGENCE IS 1, and it runs the
              # OPPOSITE WAY from the anchors, because n. 5 RUNS OVER THE GUTTER
              # (`in Tract. de` / `Contemplando Deo, c. 2. n. 5.`). Logged
              # `p.559 n.5:gutter`. n. 5's anchor word `Bernardus` is itself split
              # by the gutter (`Ber-` at the foot of L, `nardus` at the head of R).
    560: 9,   # bon-serm-s3 (PASS B). Anchors L nn. 1-6, R nn. 7-9 (6/3); footer
              # blocks 6/3 -- they AGREE, divergence 0. n. 6 RUNS OVER THE GUTTER
              # (`seq. loc. sententia-` / `liter continetur`). Logged `p.560 n.6:gutter`.
              # !! p. 560 n. 4's SUPERSCRIPT NUMERAL PRINTED ONLY AS A FRAGMENT --
              # a small ink blob where the `4` should be, read at 7x. Ownership is
              # settled by content (Vers. 27, matching the body anchor `legitur hic`
              # before `Illuminati sunt oculi eius`) and by position between nn. 3
              # and 5. SECOND instance of this class in this chunk, and both fell on
              # an n. 4 (cf. p. 558). Not a miscount.
    561: 8,   # bon-serm-s3 (PASS B). Anchors L nn. 1-4, R nn. 5-8 (4/4); footer
              # blocks 5/3 -- divergence 1, because n. 5 RUNS OVER THE GUTTER
              # (`Lev. 6, 12: Ignis autem` / `in altari semper ardebit`). Logged
              # `p.561 n.5:gutter`. The left footer block also carries the volume
              # signature line `S. Bonav. - Tom. V.` beneath n. 5's first half and
              # the sheet number `71` beneath the right block: signature furniture,
              # NOT apparatus, and not counted.
    562: 11,  # bon-serm-s3 (PASS B). Anchors L nn. 1-4, R nn. 5-11 (4/7); footer
              # blocks 6/5 -- ANCHOR/BLOCK DIVERGENCE 2, the largest on this chunk's
              # leaves. NO RUNOVER: n. 6 closes inside the left block at
              # `quietae mentis.` and the right block opens indented at n. 7.
    563: 8,   # bon-serm-s3 (PASS B). Anchors L nn. 1-3, R nn. 4-8 (3/5); footer
              # blocks 4/4 -- divergence 1. n. 4 RUNS OVER THE GUTTER
              # (`pro illuminat omne lumen. - De` / `lumine omne lumen illuminante`).
              # Logged `p.563 n.4:gutter`.
              # !! p. 563 n. 4's SUPERSCRIPT NUMERAL PRINTED ONLY AS A FRAGMENT, the
              # same defect as p. 560 n. 4 and p. 558 n. 4. THREE instances in this
              # chunk and ALL THREE fell on an n. 4 -- a defective superscript-4 sort,
              # not three independent miscounts. Ownership settled by content
              # (Ioan. 8, 12 / Coloss. 2, 3) and by position between nn. 3 and 5.
    564: 8,   # bon-serm-s3 (PASS B). Anchors L nn. 1-6, R nn. 7-8 (6/2); footer
              # blocks 4/4 -- ANCHOR/BLOCK DIVERGENCE 2. n. 4 RUNS OVER THE GUTTER
              # (`cfr. supra pag. 53,` / `nota 3. et pag. 60, nota 4.`). Logged
              # `p.564 n.4:gutter`. THIRD consecutive leaf whose runover is n. 4.
    565: 11,  # bon-serm-s3 (PASS B). Anchors L nn. 1-6, R nn. 7-11 (6/5); footer
              # blocks 7/4 -- divergence 1. NO RUNOVER: n. 7 closes inside the left
              # block at `benedictionibus.` and the right block opens at n. 8.
              # n. 11 records `Hic explicit cod. B` -- the codex drops out mid-chunk.
    566: 6,   # bon-serm-s3 (PASS B), the CLOSING leaf. Anchors L nn. 1-4, R nn. 5-6
              # (4/2); footer blocks 2/4 -- divergence 2, and REVERSED. NO RUNOVER:
              # n. 2 closes inside the left block at `Exod. 13-15.` The body ends at
              # ~52% of the RIGHT column on a printed `- Explicit.`, and the leaf's
              # register is the lightest of the span at 6.
              # !! p. 566 n. 4's SUPERSCRIPT NUMERAL PRINTED ONLY AS A FRAGMENT --
              # the FOURTH instance in this chunk and the fourth to fall on an n. 4
              # (558, 560, 563, 566). A defective superscript-4 sort, not a miscount.
    567: 7,   # bon-serm-s4, the sermon's OPENING leaf -- LEAF EDGE (running head
              # `SERMO IV.`, full-measure display heading and the numeral 567 all on
              # the leaf; p. 566's register closes complete, so nothing is inherited).
              # Heading AND subtitle UNANCHORED, read at 2x. Anchors L nn. 1-5,
              # R nn. 6-7 (5/2); footer blocks 7/0 -- divergence 2. n. 7 RUNS OVER
              # THE GUTTER and carries the work's one `contuitum` site
              # (`per simplicem contuitum`). Logged `p.567 n.7:gutter`.
    568: 14,  # bon-serm-s4. Anchors L nn. 1-6, R nn. 7-14 (6/8); footer blocks 11/3
              # -- ANCHOR/BLOCK DIVERGENCE 5, the widest on the span, because n. 11
              # (the Glossa on Ioan. 17, 17) is eight lines long. n. 11 RUNS OVER THE
              # GUTTER; logged `p.568 n.11:gutter`.
    569: 13,  # bon-serm-s4. Anchors L nn. 1-8, R nn. 9-13 (8/5); footer blocks 8/5 --
              # NO divergence. n. 8 is an editorial dissertation on Augustine's
              # illumination doctrine filling most of the left block, and it RUNS OVER
              # THE GUTTER; logged `p.569 n.8:gutter`. The `S. Bonav. - Tom. V.`
              # signature line and the gathering signature `72` are not apparatus.
    570: 12,  # bon-serm-s4. Anchors L nn. 1-7, R nn. 8-12 (7/5); footer blocks 7/5 --
              # NO divergence. n. 7 RUNS OVER THE GUTTER; logged `p.570 n.7:gutter`.
              # !! n. 7's SUPERSCRIPT NUMERAL PRINTED ONLY AS A FRAGMENT (read at 8x:
              # a top bar and a descending stroke, no bowl) -- settled as 7 by content
              # and sequence. It is a fragment of a 7, NOT of a 4: the defective-sort
              # class `bon-serm-s3` found is NOT confined to the 4 sort.
              # n. 3 prints `Num. 24.` -- Quaracchi's *numerus*, not the book of
              # Numbers (the `require_verse` class).
    571: 9,   # bon-serm-s4. Anchors L nn. 1-5, R nn. 6-9 (5/4); footer blocks 5/4 --
              # NO divergence, and NO RUNOVER: n. 5 closes inside the left block and
              # the right block opens numbered at n. 6. n. 8 cites `Petrus Lomb.,
              # I. Sent. d. 2. c. 1` by NAME, not as `Magister` -- so the Lombard
              # carve-out on ruling 2 is not engaged anywhere in this chunk.
    572: 15,  # bon-serm-s4. Anchors L nn. 1-6, R nn. 7-15 (6/9); footer blocks 7/8 --
              # divergence 1. NO RUNOVER. n. 5's `Cfr. supra pag. 360, nota 6.` is a
              # Hexaemeron locus, settled at 5x (both bowls of the 3 present).
    573: 15,  # bon-serm-s4. Anchors L nn. 1-8, R nn. 9-15 (8/7); footer blocks 7/8 --
              # divergence 1, and REVERSED against p. 572. NO RUNOVER.
              # !! n. 13's SUPERSCRIPT NUMERAL IS A FRAGMENT -- a clean `1` followed by
              # a faint speck where the `3` should be (read at 6x). Settled by content
              # (Prov. 19, 11, answering the body's `doctrina viri per patientiam
              # noscitur`) and by sequence between nn. 12 and 14. SECOND defective
              # numeral in this chunk and the second that is not a 4.
    574: 9,   # bon-serm-s4 closes here at ~30% of the RIGHT column on a printed
              # `— Exᴘʟɪᴄɪᴛ.` (read at 4x); `TRACTATUS DE PLANTATIONE PARADISI`, its
              # anchored title and its Summarium fill the rest of the leaf.
              # SHARED 7/2, re-derived on the plate: nn. 1-7 are Sermo IV's (left
              # block, n. 7 = `Vers. 13.` its last line), and n. 8 (the *annectimus*
              # note) and n. 9 (Gen. 2, 8) open the RIGHT block and belong to
              # `bon-serm-tract`. NO RUNOVER crosses the gutter: n. 7 is one complete
              # line. The running head already reads `TRACTATUS DE PLANTATIONE
              # PARADISI.` over four columns of Sermo IV.
              # ⛔ CORRECTED 2026-09-19 by `bon-serm-tract`: n. 9 DOES run over, off
              # the FOOT OF THE LEAF (page-crossing) -- it breaks at `Bonelli citat`
              # and continues unnumbered at the head of p. 575's LEFT block. `s4`'s
              # "no runover" was true of the GUTTER only.
    575: 12,  # bon-serm-tract. Anchors L nn. 1-7, R nn. 8-12 (7/5); the LEFT footer
              # block opens with p. 574 n. 9's unnumbered PAGE-CROSSING continuation
              # and only then reaches its own n. 1. n. 7 runs over the gutter.
    576: 10,  # bon-serm-tract. Anchors L nn. 1-6, R nn. 7-10 (6/4); n. 5 runs over
              # the gutter. ⛔ TWO DEFECTIVE NUMERALS: n. 4 prints as an inked blob
              # and n. 10 prints as a bare tick -- BOTH DIGITS of a two-digit numeral
              # failed, the worst instance in the work. Both settled by content plus
              # sequence at 7x, never by the blob.
    577: 13,  # bon-serm-tract. Anchors L nn. 1-7, R nn. 8-13 (7/6); n. 8 runs over
              # the gutter. n. 4's numeral is a clogged blob (defective sort).
    578: 11,  # bon-serm-tract. Anchors L nn. 1-4, R nn. 5-11 (4/7); n. 5 runs over
              # the gutter. n. 4's numeral is a clogged blob, settled decisively --
              # its own text is `Bonelli omittit *vero*` and *vero* is the word its
              # anchor sits on.
    579: 5,   # bon-serm-tract, THE WORK'S LAST LEAF AND VOL V's. Anchors L nn. 1-3,
              # R nn. 4-5 (3/2); footer blocks 2/3 -- one divergence of block against
              # anchor, and NO runover: the left block closes complete at n. 2.
              # n. 4's numeral is a blob. ⛔ THIS UNIT CARRIES NO PRINTED
              # `— Exᴘʟɪᴄɪᴛ.` (read at 4x across the whole column foot): the body ends
              # at `Amen.` and the FULL-MEASURE colophon `EXPLICIUNT SERMONES
              # SELECTI.` follows. The work is FOUR of five on the Explicit, and the
              # pilot's claim that the Tractatus carries one is WITHDRAWN. p. 580 is
              # measured blank and p. 581 is the unnumbered volume index.
}


# Vol VI — Commentarii in Sacram Scripturam I. Totals are eyes-on band reads.
KNOWN_TOTALS_VOL6 = {
    # Commentarius in Ecclesiasten (pp. 3-103).
    # pp. 3-8 are the Prooemium (bon-eccl-prooem) and every register on them is
    # that chunk's in full: Jerome's PROLOGUS opens in-column on p. 8 at rows
    # 0.505-0.545 of the leaf (measured at bon-eccl-prol; the earlier "~57%" was
    # an eyeball) and carries no anchor before p. 9, so p. 8 splits 8/0 by anchor
    # against 4/4 by block.
    3: 7,
    4: 11,
    5: 9,
    6: 12,
    7: 8,
    8: 8,
    9: 6,    # nn.1-2 Expositio prologi (bon-eccl-prol), nn.3-6 Cap. I Vers. 1
    10: 10,  # nn.1-7 Cap. I Vers. 1, nn.8-10 the tractatus (Vers. 2-7)
    11: 13,
    12: 10,
    13: 10,
    14: 9,
    15: 6,   # nn.1-4 Vers. 2-7 (Quaestio V), nn.5-6 the pericope Vers. 8-11
    16: 7,   # all Vers. 8-11; block split 5/2 (nn.1-5 left, nn.6-7 right)
             # against an anchor split 4/3. n.7 runs over onto p.17's foot.
    17: 11,  # nn.1-8 Vers. 8-11, nn.9-11 the pericope Vers. 12-15, whose
             # ART. 2 heading stands mid-right-column on the same leaf.
    18: 9,   # all Vers. 12-15; block split 6/3 (nn.1-6 left, nn.7-9 right),
             # anchor split the same. n.6 runs over the gutter.
    19: 9,   # nn.1-3 Vers. 12-15 (its two Quaestiones), nn.4-9 the pericope
             # Vers. 16-18, whose divisio heading stands mid-left-column on
             # the same leaf. n.5 runs over the gutter (the next chunk's).
    20: 8,   # n.1 Vers. 16-18 (its anchor is in the RIGHT column of the leaf's
             # top two-column block, which carries Cap. I's last six lines);
             # nn.2-8 Capitulum II, whose full-width display heading crosses
             # the leaf below that block. Block split 4/4 (nn.1-4 left,
             # nn.5-8 right); no runover on the leaf, and p.20's left block
             # opens numbered, so nothing crosses from p.19's foot.
    21: 9,   # nn.1-4 Cap. II Vers. 1-3 (its Quaestio closes mid-left-column on
             # this leaf); nn.5-9 the pericope Vers. 4-10, whose divisio
             # heading stands immediately below that close, in the same
             # column. Block split 5/4 (nn.1-5 left, nn.6-9 right) against an
             # anchor split of 4/5: n.5 anchors in the RIGHT column and prints
             # left. No runover on the leaf, and both blocks open numbered.
    22: 9,   # all Cap. II Vers. 4-10. Block split 5/4 (nn.1-5 left, nn.6-9
             # right) against an anchor split of 9/0. n.5 runs over the
             # gutter, so p.22's RIGHT block opens unnumbered and flush left;
             # its LEFT block opens numbered, so nothing crosses from p.21.
    23: 8,   # all Cap. II Vers. 4-10 (its four Quaestiones open mid-left-
             # column on this leaf). Block split 5/3 (nn.1-5 left, nn.6-8
             # right) against an anchor split of 8/0. n.5 runs over the
             # gutter. Both the leaf's own opening and p.24's are numbered.
    24: 7,   # n.1 Cap. II Vers. 4-10 (its Quaestio IV closes mid-left-column
             # on this leaf); nn.2-7 the pericope Vers. 11-17, whose divisio
             # heading stands immediately below that close, in the same
             # column. Block split 3/4 (nn.1-3 left, nn.4-7 right) against an
             # anchor split of 1/6: n.3 anchors in the RIGHT column and prints
             # left. No runover on the leaf, and p.24's left block opens
             # numbered, so nothing crosses from p.23's foot.
    25: 9,   # all Cap. II Vers. 11-17 (its Quaestiones open mid-right-column
             # on this leaf). Block split 3/6 (nn.1-3 left, nn.4-9 right) and
             # the anchor split is 9/0. No runover on the leaf; both blocks
             # open numbered. The `S. Bonav. - Tom. VI.` signature line and
             # the gathering signature 4 are not apparatus.
    26: 8,   # nn.1-6 Cap. II Vers. 11-17 (its Quaestiones II-IV close mid-
             # right-column on this leaf); nn.7-8 the pericope Vers. 18-26,
             # whose divisio heading stands immediately below that close.
             # Block split 6/2 and anchor split 6/2 AGREE here - the first
             # leaf-boundary in this work since p.19 where they do. n.6 runs
             # over the gutter, so p.26's RIGHT block opens unnumbered and
             # flush left; its LEFT block opens numbered, so nothing crosses
             # from p.25's foot.
    27: 8,   # all Cap. II Vers. 18-26. Block split 4/4 (nn.1-4 left, nn.5-8
             # right) and the anchor split is 4/4 too - they agree, for the
             # second consecutive leaf. No runover on the leaf: both blocks
             # open numbered and indented (L `1 Vers. 8, post habet...`,
             # R `5 Vers. 9. et 12...`), so nothing crosses from p.26's foot
             # and nothing crosses the gutter.
    28: 7,   # NOT ONE of them is Cap. II's. The leaf's four opening lines
             # close the pericope Vers. 18-26 (and with it Capitulum II) and
             # carry NO anchor; `CAPITULUM III.` then stands full measure
             # below them, and all seven notes answer its own divisio and
             # expositio. Block split 5/2 (nn.1-5 left, nn.6-7 right); n.5
             # runs over the gutter, so p.28's RIGHT block opens unnumbered
             # and flush left - that runover is Capitulum III's to log, not
             # ours. p.28's LEFT block opens numbered, which is the page-
             # crossing negative for p.27.
             # RE-DERIVED at Cap. III Vers. 1, by anchor, with position and
             # column for each of the seven: the ANCHOR split is 2/5 (nn.1-2
             # in the left column, nn.3-7 in the right) against a BLOCK split
             # of 5/2 - the two are exact mirrors, the sharpest disagreement
             # the work has produced, after two consecutive leaf-boundaries
             # (pp.26, 27) at which they agreed.
    29: 10,  # nn.1-6 Cap. III Vers. 1 (its Quaestio I closes and its whole
             # Quaestio II stands in the leaf's LEFT column); nn.7-10 the
             # pericope Vers. 2-8, whose divisio heading stands MID-LEFT-
             # COLUMN, so the leaf divides horizontally and not by column and
             # the WHOLE RIGHT COLUMN is Vers. 2-8's. Block split 6/4 and
             # anchor split 6/4 AGREE. No runover on the leaf: both blocks
             # open numbered and indented (L `1 Cfr. II. Sent. d. 2. p. I.
             # a. 1. et 2.`, R `7 Vers. 1. - Sequuntur Eccli. 40, 1...`), so
             # nothing crosses the gutter and nothing crosses from p.28's
             # foot. The LEFT block sets nn.2 and 3 TWO-UP on one line (n.3
             # inset at x~700) - a setting economy for the leaf's two
             # shortest entries, NOT a second sub-column: nn.1, 4, 5 and 6
             # all run the block's full measure.
    30: 7,   # all Cap. III Vers. 2-8; block split 3/4 (nn.1-3 left, nn.4-7
             # right) and anchor split 3/4 AGREE.
    31: 10,  # all Cap. III Vers. 2-8; block split 6/4 by NUMERAL (nn.1-6
             # left, nn.7-10 right) and anchor split 6/4 AGREE - but n.6
             # RUNS OVER THE GUTTER, so the right block opens unnumbered and
             # flush left with the tail of n.6 (`esse plantationes, et
             # vitulamina interpretati sunt...`).
    32: 6,   # nn.1-5 Cap. III Vers. 2-8 (nn.1-3 anchor in the LEFT column's
             # expositio, nn.4-5 in the RIGHT column's Quaestio); n.6 is the
             # pericope Vers. 9-15's, answering `ad Romanos primo` in the
             # (Vers. 9. 10. 11.) expositio below `ART. 2.` Block split 4/2
             # against anchor split 5/1 - they DISAGREE, n.4 printing in the
             # LEFT block while its anchor is in the RIGHT column.
    33: 5,   # all Cap. III Vers. 9-15: nn.1-3 anchor LEFT (n.3 the Glossa's,
             # running over the gutter to open the RIGHT block unnumbered),
             # nn.4-5 RIGHT (Art. 3's (Vers. 14. 15.) expositio). 3/2 both ways.
    34: 11,  # nn.1-7 Cap. III Vers. 9-15's Quaestio (nn.1-6 anchor LEFT, n.7
             # RIGHT at `e contrario`, printing LAST in the LEFT block and
             # running over the gutter); nn.8-11 are Vers. 16-22's, anchored
             # below the PARS II. heading in the RIGHT column.
    35: 7,   # all Cap. III Vers. 16-22: nn.1-3 anchor LEFT, nn.4-7 RIGHT; n.4
             # prints LAST in the LEFT block and runs over the gutter to open
             # the RIGHT block unnumbered and flush left (block 4/3, anchor 3/4).
    36: 9,   # all Cap. III Vers. 16-22: nn.1-4 anchor LEFT, nn.5-9 RIGHT;
             # nn.1-6 print LEFT, nn.7-9 RIGHT (block 6/3 vs anchor 4/5).
    37: 8,   # nn.1-3 Cap. III Vers. 16-22's Quaestio II (n.1-2 anchor LEFT, n.3
             # RIGHT; all three print LEFT); nn.4-8 are Capitulum IV's, below
             # the full-measure CAPITULUM IV. heading. n.4 prints WITHOUT its
             # numeral, indented at the head of the RIGHT block (`Pro in B ...`).
    38: 8,   # all Cap. IV Vers. 1-6: nn.1-4 anchor LEFT, nn.5-8 RIGHT; nn.1-3
             # print LEFT, nn.4-8 RIGHT (block 3/5 vs anchor 4/4). n.3 runs over
             # the gutter: the RIGHT block opens unnumbered, flush left, `post Hic
             # stultus complicat manus E addit ...`.
    39: 7,   # nn.1-3 Cap. IV Vers. 1-6's Quaestiones III-IV (all anchor and print
             # LEFT, above the in-column ART. 2. heading); nn.4-7 are Vers. 7-12's
             # (RIGHT block, opens numbered at 4).
    40: 10,  # all Cap. IV Vers. 7-12: nn.1-5 anchor LEFT, nn.6-10 RIGHT; nn.1-4
             # print LEFT, nn.5-10 RIGHT (block 4/6 vs anchor 5/5). n.4 runs over
             # the gutter: the RIGHT block opens unnumbered, flush left, `in Cantic.
             # serm. 40, in quo ...`. The ART. 3. region below carries no anchor.
    41: 8,   # all Cap. IV Vers. 13-16: nn.1-4 anchor LEFT, nn.5-8 RIGHT; nn.1-5
             # print LEFT, nn.6-8 RIGHT (block 5/3 vs anchor 4/4). n.5 runs over
             # the gutter: the RIGHT block opens unnumbered, flush left, `cuit
             # animae meae. -- Sequuntur II. Cor. 8, 9 ...`. p. 42 NOT fed (next unit's).
    42: 6,   # all Cap. V Vers. 1-8 (ruling 15: opens on Eccle. 4:17 below the top
             # seven lines, which carry no anchor): nn.1-2 anchor LEFT, nn.3-6
             # RIGHT; nn.1-5 print LEFT, n.6 RIGHT (block 5/1 vs anchor 2/4). n.5
             # runs over the gutter: the RIGHT block opens unnumbered, flush left,
             # `15, 22.] ait: Melior est obedientia ...`.
    43: 8,   # all Cap. V Vers. 1-8: nn.1-4 anchor LEFT, nn.5-8 RIGHT; nn.1-6 print
             # LEFT, nn.7-8 RIGHT (block 6/2 vs anchor 4/4). n.6 runs over the
             # gutter: RIGHT block opens `d. XXXIX. c. 9; ibid. c. 1. ...`.
    44: 10,  # all Cap. V Vers. 1-8: nn.1-4 anchor LEFT, nn.5-10 RIGHT (Quaestio I);
             # block 4/6 = anchor 4/6. No runover.
    45: 12,  # all Cap. V Vers. 1-8 (Quaestiones I-IV): nn.1-5 anchor LEFT, nn.6-12
             # RIGHT; nn.1-11 print LEFT, n.12 RIGHT. n.11 runs over the gutter:
             # RIGHT block opens `hoc idem, licet in alium ...`. p. 46 NOT fed:
             # its n.1 is this chunk's, nn.2 ff. the next unit's (Art. 2).
    46: 6,   # SHARED: n.1 is Cap. V Vers. 1-8's (Henoch, Q. III reply 3, above
             # `Art. 2.`); nn.2-6 are Vers. 9-11's. Anchors: nn.1-2 LEFT, nn.3-6
             # RIGHT; nn.1-3 print LEFT, nn.4-6 RIGHT. n.3 runs over the gutter:
             # RIGHT block opens unnumbered, flush left, `potest esse. At hic ...`.
    47: 8,   # all Cap. V Vers. 9-11: nn.1-5 anchor LEFT, nn.6-8 RIGHT; nn.1-6 print
             # LEFT, nn.7-8 RIGHT. n.6 runs over the gutter: RIGHT block opens
             # `aurum] quidem, quod ad animi bonum spectat ...`. Vers. 12-19 opens
             # ~52 % down p. 47 R but carries NO anchor on the leaf (p. 498 rule):
             # nothing forwards to it.
    48: 9,   # all Cap. V Vers. 12-19: nn.1-5 anchor LEFT, nn.6-9 RIGHT; nn.1-4
             # print LEFT (n.4 two-up on n.3's last line), nn.5-9 RIGHT (n.7
             # two-up on n.6's last line). NO runover: both blocks open numbered.
    49: 10,  # all Cap. V Vers. 12-19: nn.1-7 anchor LEFT, nn.8-10 RIGHT; nn.1-5
             # print LEFT, nn.6-10 RIGHT (n.9 two-up on n.8's line). NO runover.
             # p. 50 opens Capitulum VI (Vers. 1-7): nothing forwards.
    50: 8,   # all Cap. VI Vers. 1-7 (CAPITULUM VI. at the head of the leaf): nn.1-4
             # anchor LEFT, nn.5-8 RIGHT; block 4/4 = anchor 4/4. NO runover:
             # both blocks open numbered (L `1`, R `5`).
    51: 8,   # all Cap. VI Vers. 1-7 (exposition + Quaestiones I-III): nn.1-5
             # anchor LEFT, nn.6-8 RIGHT; block 5/3 = anchor 5/3. NO runover.
    52: 8,   # SHARED: nn.1-3 are Cap. VI Vers. 1-7's (Q. III Respondeo and its
             # two replies, all three anchors in the LEFT column above `Art. 3.`);
             # nn.4-8 anchor in Art. 3 (Vers. 8-11) and are the NEXT chunk's,
             # PENDING until it lands. Blocks: L nn.1-2, R nn.3-8. n.2 runs over
             # the gutter: the RIGHT block opens unnumbered, flush left,
             # `Cfr. ibid. q. 54. Vide etiam I. Sent. lit. Magistri ...`.
             # Cap. VI Vers. 8-11 (bon-eccl-c6-v8-11) owns nn.4-8: anchors
             # n.4 imprudentiae / n.5 ibi LEFT (below `Art. 3.`), n.6 inquirat /
             # n.7 quinto / n.8 secundo RIGHT; all five print in the RIGHT block.
    53: 7,   # SHARED: nn.1-4 are Cap. VI Vers. 8-11's (anchors n.1 quarto, n.2
             # quarto LEFT; n.3 nono, n.4 decimo RIGHT, all above the full-measure
             # CAPITULUM VII. ~41 % down the leaf); nn.5-7 anchor in Cap. VII
             # Vers. 1 and are the NEXT chunk's, PENDING until it lands. Blocks:
             # L nn.1-4, R (n.4's tail) + nn.5-7. n.4 runs over the gutter: the
             # RIGHT block opens unnumbered, flush left, `Dominus novit... quoniam
             # vanae sunt (codd. ...`. nn.5-7 LANDED with bon-eccl-c7-v1:
             # anchors n.5 tertio, n.6 septimo LEFT, n.7 octavo RIGHT, all
             # three printed in the RIGHT block (re-derived on the plate).
    54: 9,   # all Cap. VII Vers. 1's Quaestiones I-III. Anchors L nn.1-6 /
             # R nn.7-9; blocks L nn.1-8 / R (n.8's tail) + n.9. n.8 (Aristotle,
             # de Anima III) runs over the gutter: the RIGHT block opens
             # unnumbered, flush left, `quia omnia facit, ut habitus quidam...`.
    55: 8,   # SHARED: n.1 is Cap. VII Vers. 1's (Q. III Respondeo's last word
             # *rebus*, 2nd line of the LEFT column, above the class-3 heading
             # `Secundo proponuntur documenta sapientiae...`); nn.2-8 anchor in
             # Vers. 2-7 and are the NEXT chunk's, PENDING. Blocks (1/3 scale,
             # count only): L nn.1-3 / R nn.4-8. nn.2-8 LANDED with
             # bon-eccl-c7-v2-7: anchors L nn.2-4 / R nn.5-8 (re-derived on
             # the plate); n.4 anchors LEFT, prints RIGHT.
    56: 9,   # all Cap. VII Vers. 2-7's (expositio Vers. 6-7 + Quaestiones I-II).
             # Anchors L nn.1-5 / R nn.6-9; blocks L nn.1-4 / R nn.5-9 (n.5
             # anchors LEFT, prints RIGHT). No anchor below the class-3 heading
             # `Secundo, documenta quatuor ad habendam constantiam.` (~3/5 down
             # R) on this leaf, so Vers. 8-10 inherits nothing. No runover.
    57: 10,  # SHARED: nn.1-9 are Cap. VII Vers. 8-10's (expositio Vers. 8-10
             # + Quaestiones I-II). Anchors L nn.1-4 / R nn.5-9; blocks L
             # nn.1-7 / R nn.8-10 (nn.5-7 anchor RIGHT, print LEFT; n.5 set
             # run-in at the end of n.4's last line). n.10 (errare, below the
             # class-3 heading `Tertio, documenta quatuor ad habendam
             # prudentiam.` ~2/5 down R) is Vers. 11-16's; it landed with
             # bon-eccl-c7-v11-16 (printed LAST in the R block, closes on p. 57).
             # No runover (both blocks open numbered and indented).
    58: 7,   # all Cap. VII Vers. 11-16's (expositio Vers. 12-16 + Quaestio I's
             # two arguments). Anchors L nn.1-3 / R nn.4-7; blocks L nn.1-3 /
             # R nn.3-7: n.3 (Hab. 3:2) runs over the gutter. L block opens
             # numbered, so nothing crosses from p. 57.
    59: 12,  # SHARED: nn.1-10 are Cap. VII Vers. 11-16's (Quaestiones I-III,
             # above the class-3 heading `Quarto, documenta quatuor ad habendam
             # iustitiam.` ~38% down R). Anchors L nn.1-8 / R nn.9-10; blocks
             # L nn.1-6 / R nn.6-12 (n.6 runs over the gutter; n.3 run-in on
             # n.2's line, n.8 on n.7's). nn.11-12 (secundo, primo, below the
             # heading) are Vers. 17-23's; they landed with bon-eccl-c7-v17-23
             # (Jas. 2:13 / Jer. 31:30, both printed last in the R block).
    60: 8,   # all Cap. VII Vers. 17-23's (expositio Vers. 17-23 + Quaestiones
             # I-II). Anchors L nn.1-5 / R nn.6-8; blocks L nn.1-4 / R nn.5-8
             # (n.5 anchors L, prints R). Both blocks open numbered: no runover.
    61: 14,  # all Cap. VII Vers. 17-23's (Quaestiones I-V). Anchors L nn.1-7 /
             # R nn.8-14; blocks L nn.1-5 / R nn.6-14 (n.4 run-in on n.3's
             # line, n.11 on n.10's). Both blocks open numbered: no runover.
             # The pericope closes at the foot of p. 61; p. 62 opens with
             # `Pars III.` and its L block opens `1 Vers. 1.`, numbered.
    62: 9,   # all Cap. VII Vers. 24-30's (Pars III, membrum I, Art. 1 and
             # Vers. 24-27). Anchors L nn.1-4 / R nn.5-9; blocks L nn.1-6 /
             # R nn.7-9 (nn.5-6 anchor R, print L). No runover.
    63: 11,  # all Cap. VII Vers. 24-30's (Vers. 27-30 + Quaestio I). Anchors
             # L nn.1-5 / R nn.6-11; blocks L nn.1-5 / R nn.5-11 (n.5, the
             # Alcuin note, runs over the gutter; n.8 run-in on n.7's line).
    64: 9,   # nn.1-5 are Cap. VII Vers. 24-30's (Quaestio I tail + Quaestio
             # II, above the full-measure `CAPITULUM VIII.` heading ~49% down);
             # L block nn.1-5 (n.5 runs over the gutter), R block nn.6-9.
             # nn.6-9 anchor BELOW the heading (sapiens 6 L, sapientia 7 L,
             # octavo 8 R, septimo 9 R) and are bon-eccl-c8-v1-8's (verified
             # there for position, column and digits).
    65: 9,   # all Cap. VIII Vers. 1-8's (Vers. 1-8 expositio). Anchors L nn.1-6
             # / R nn.7-9; blocks L nn.1-5 / R nn.5 (tail)-9 (n.5 runs over the
             # gutter; the signature `S. Bonav. -- Tom. VI.` and gathering `9`
             # are not apparatus).
    66: 10,  # all Cap. VIII Vers. 1-8's (Vers. 5-8 + Quaestiones I-II).
             # Anchors L nn.1-3 / R nn.4-10; blocks L nn.1-6 / R nn.7-10 (n.10
             # run-in on n.9's last line). No runover.
    67: 8,   # nn.1-2 are Cap. VIII Vers. 1-8's (Quaestio II Respondeo, Quaestio
             # III), above the in-column `ART. 2.` heading ~49% down the LEFT
             # column; L block nn.1-3, R block nn.4-8. nn.3-8 anchor in Art. 2
             # (decimo 3 L, nono 4 R, ibi 5 R, primo 6 R, tertio 7 R, octavo 8
             # R) and are bon-eccl-c8-v9-13's (re-derived there on the plate,
             # position, column and digits confirmed; `Matth. 8; 22` semicolon
             # and `Seq locus` without point settled at 4x).
    68: 11,  # all Cap. VIII Vers. 9-13's (Vers. 9-13 + Quaestio I's args).
             # Anchors L nn.1-5 / R nn.6-11; blocks L nn.1-6 / R nn.7-11
             # (n.6 anchors R, prints L). No runover.
    69: 10,  # nn.1-8 are Cap. VIII Vers. 9-13's (Quaestiones I-II), above the
             # in-column class-3 `Secundo, de bonorum adversitate.` ~13% down
             # the RIGHT column; L block nn.1-4, R block n.4 (tail)-10 -- n.4
             # runs over the gutter. nn.9-10 anchor below that heading
             # (undecimo 9 R, sexto 10 R) and are bon-eccl-c8-v14-15's
             # (re-derived there: position, column and digits confirmed; the
             # flagged 1s of n.9 settled at 2x by glyph and target).
    70: 13,  # nn.1-12 are Cap. VIII Vers. 14-15's (Vers. 14-15 + the one
             # Quaestio), above the in-column class-3 `Tertio, de indistinctione
             # bonorum et malorum, de qua agitur dupliciter.` ~52% down the RIGHT
             # column. Anchors L nn.1-8 / R nn.9-13; blocks L nn.1-8 / R nn.9-13.
             # No runover. n.13 (ibi 13 R, `Cap. 9, 4.`) anchors below that
             # heading and is bon-eccl-c8-v16-17's (re-derived there: position,
             # column and digits confirmed; the `4` settled at 4x and by target).
    71: 10,  # nn.1-6 are Cap. VIII Vers. 16-17's (primo 1 L; tertio 2,
             # primo 3, curiositas 4, curiose 5, tertio 6 R), above the
             # full-measure `Capitulum IX.` heading ~40% of the leaf (ABSENT from
             # the raw). Blocks L nn.1-4 / R nn.5-10; no runover. nn.7-10 anchor
             # below the heading (Prov. primo 7 L; I Cor. quarto 8, Habacuc
             # secundo 9, Tobiae quarto 10 R) and are bon-eccl-c9-v1-3's (verified
             # there for position, column and digits).
    72: 12,  # all Cap. IX Vers. 1-3's (Vers. 2-3 expositio + Quaestiones I-II).
             # Anchors L nn.1-4 / R nn.5-12; blocks L nn.1-6 / R nn.7-12. No
             # runover.
    73: 9,   # nn.1-7 are Cap. IX Vers. 1-3's (Q. II Contra + replies, Q. III),
             # above the in-column class-3 heading `Secundo ostenditur, quomodo
             # inde nascatur voluptas.` (~36% of the leaf, RIGHT column). Anchors
             # L nn.1-6 / R n.7; blocks L nn.1-6 / R nn.7-9. nn.8-9 anchor below
             # the heading (in Psalmo 8, Proverbiorum trigesimo 9, R) and are
             # bon-eccl-c9-v4-10's (verified there for position, column and
             # digits: Psalm. 88, 49 / Prov. 30:30).
    74: 10,  # all Cap. IX Vers. 4-10's (expositio of 9:5-10, literal + the
             # opening of the spiritual exposition). Anchors L nn.1-6 / R
             # nn.7-10; blocks L nn.1-7 / R nn.8-10 (n.7 anchors RIGHT, prints
             # LEFT). No runover.
    75: 10,  # all Cap. IX Vers. 4-10's (spiritual exposition + Quaestiones
             # I-IV and the two replies), above the in-column class-3 heading
             # `Secundo oritur securitas ex apparentia defectus regiminis
             # providentiae` (~62% of the leaf, RIGHT column), which opens Vers.
             # 11-12 and carries no anchor on this leaf. Anchors L nn.1-6 / R
             # nn.7-10; blocks L nn.1-4 / R nn.5-10. No runover.
    76: 5,   # all Cap. IX Vers. 11-12's (literal + spiritual expositio of
             # 9:11-12, Quaestio I opening). Anchors L nn.1-3 / R nn.4-5; blocks
             # L nn.1-2 / R nn.3-5 (n.3 anchors LEFT, prints RIGHT). No runover.
    77: 7,   # nn.1-5 are Cap. IX Vers. 11-12's (Quaestiones I-II), above the
             # centred sub-heading `Secundo ostenditur defectus ordinis in
             # regimine providentiae in speciali` (~37% of the leaf, RIGHT
             # column), which opens Vers. 13-18 and carries no anchor. Anchors
             # L nn.1-4 / R n.5; blocks L nn.1-4 / R nn.5-7; n.4 runs over the
             # gutter. nn.6-7 anchor below the heading (ibi 6, Iob vigesimo
             # sexto 7, R) and are bon-eccl-c9-v13-18's.
    78: 7,   # all Cap. IX Vers. 13-18's (9:14-16 literal + spiritual
             # exposition). Anchors L nn.1-4 / R nn.5-7; blocks L nn.1-5 /
             # R nn.6-7 (n.5 anchors RIGHT, prints LEFT). No runover.
    79: 8,   # nn.1-5 are Cap. IX Vers. 13-18's (9:16-18), above the
             # full-measure `Capitulum X.` heading (~51% of the leaf, no
             # subtitle, no anchor; the raw OMITS it). Anchors L nn.1-3 /
             # R nn.4-5; blocks L nn.1-5 / R nn.6-8; n.5 runs over the gutter.
             # nn.6-8 anchor below the heading (primae Ioannis secundo 6,
             # supra quarto 7, Matthaei vigesimo quinto 8) and are
             # bon-eccl-c10-v1-3's (verified there for position, column and
             # digits).
    80: 11,  # nn.1-9 are Cap. X Vers. 1-3's (10:1-3 expositio + the Quaestio
             # on 9:18), above the HEADING-LESS divisio paragraph `Si spiritus
             # potestatem habentis. Praemissa est...` (marginale `De 3. parte.`,
             # ~40% of the leaf, RIGHT column). Anchors L nn.1-8 / R n.9;
             # blocks L nn.1-7 / R nn.8-11. No runover. nn.10-11 anchor below
             # the seam (Isaiae secundo 10, Lucae vigesimo primo 11, R) and are
             # bon-eccl-c10-v4-7's (verified there for position, column and
             # digits; n.11 ends complete, nothing crosses to p.81).
    81: 9,   # all Cap. X Vers. 4-7's (10:4-7 expositio + the Quaestio
             # opener). Anchors L nn.1-5 / R nn.6-9; blocks L nn.1-5 / R
             # nn.6-9, agreeing. n.5 RUNS OVER the gutter (the R block opens
             # unnumbered and flush left, `gna (ita ed. Migne...`). Leaf
             # scanned ~13 px askew; one split at 922 holds.
    82: 12,  # nn.1-11 are Cap. X Vers. 4-7's (the Quaestio: args, Contra,
             # Respondeo, replies), above the centred heading `Secundo datur
             # remedium contra vanitatem securitatis.` (~0.61 of the leaf, R
             # column). Anchors L nn.1-9 / R nn.10-12; blocks L nn.1-6 / R
             # nn.7-12 (nn.7-9 anchor LEFT, print RIGHT). No runover. n.12
             # anchors below the heading (infra undecimo 12, R) and is
             # bon-eccl-c10-v8-11's (verified there for position, column and
             # digit; ends complete, nothing crosses to p.83).
    83: 7,   # all Cap. X Vers. 8-11's (10:8-11 expositio). Anchors L nn.1-4 /
             # R nn.5-7; blocks L nn.1-4 / R nn.5-7, agreeing. No runover.
             # Leaf scanned ~10 px askew; one split at 911 holds.
    84: 8,   # nn.1-7 are Cap. X Vers. 8-11's (the Quaestio on 10:11), above
             # the centred heading `Secundo, quoad defectum regiminis, quando
             # praeficitur praelatus stultus.` (~0.48 of the leaf, R column).
             # Anchors L nn.1-4 / R nn.5-8; blocks L nn.1-4 / R nn.5-8. No
             # runover. n.8 anchors below the heading (Ecclesiastici
             # vigesimo 8, R) and is bon-eccl-c10-v12-20's (verified there
             # for position, column and digit; ends complete, p.85's LEFT
             # block opens numbered 1 -- nothing crosses to p.85).
    85: 6,   # all Cap. X Vers. 12-20's. Anchors L nn.1-3 / R nn.4-6; blocks
             # L nn.1-4 / R nn.5-6 (n.4 anchors RIGHT, prints LEFT). No
             # runover. Leaf ~9 px askew (rule 929 -> 938); one split at 932.
    86: 9,   # all Cap. X Vers. 12-20's. Anchors L nn.1-5 / R nn.6-9; blocks
             # L nn.1-4 / R n.4 (tail), 5-9 (n.5 anchors LEFT, prints RIGHT).
             # n.4 RUNS OVER the gutter. Gutter 1115.
    87: 7,   # all Cap. X Vers. 12-20's (10:20 expositio + the two
             # Quaestiones), above the full-measure `Capitulum XI.` heading
             # (~0.61 of the leaf); nothing below the heading is anchored.
             # Anchors L nn.1-4 / R nn.5-7; blocks agree. n.4 RUNS OVER the
             # gutter. p.88's LEFT block opens numbered 1.
    88: 9,   # all Cap. XI Vers. 1-10's (11:1-3). Anchors L nn.1-4 / R nn.5-9;
             # blocks agree. No runover. Gutter 1124 (heavy rule, peak 1079).
    89: 8,   # all Cap. XI Vers. 1-10's (11:3-7). Anchors L nn.1-4 / R nn.5-8;
             # blocks L nn.1-5 / R n.5 (tail), 6-8 (n.5 anchors RIGHT, prints
             # LEFT). n.5 RUNS OVER the gutter. Gutter 922.
    90: 7,   # all Cap. XI Vers. 1-10's (11:7-8, the spiritual-alms exposition,
             # the heading `Secundo revocat a malo consideratione futuri
             # supplicii.`). Anchors L nn.1-5 / R nn.6-7; blocks L nn.1-5 / R
             # n.5 (tail), 6-7. n.5 RUNS OVER the gutter. Gutter 1136.
    91: 9,   # all Cap. XI Vers. 1-10's (11:8-10). Anchors L nn.1-5 / R nn.6-9;
             # blocks L nn.1-3 / R n.3 (tail), 4-9 (nn.4-5 anchor LEFT, print
             # RIGHT). n.3 RUNS OVER the gutter. Gutter 924.
    92: 11,  # n.1 is Cap. XI Vers. 1-10's (primae Ioannis secundo 1, LEFT, the
             # two lines heading the leaf above the full-measure `Capitulum
             # XII.` heading, ~0.10 of the leaf); nn.2-11 anchor below the
             # heading and are Cap. XII Vers. 1-14's (n.2 at Ecclesiastici
             # decimo septimo 2, LEFT -- NOT at *laudem*, whose raised speck has
             # no seat). Anchors L nn.1-4 / R nn.5-11; blocks L nn.1-7 / R
             # nn.8-11 (nn.5-7 anchor RIGHT, print LEFT). No runover. Gutter
             # 1136 below the heading.
    93: 8,   # all Cap. XII Vers. 1-14's (12:2-4, Art. 2, De miseriis mortem
             # antecedentibus). Anchors L nn.1-4 / R nn.5-8; blocks L nn.1-4 /
             # R n.4 (tail), 5-8. n.4 (Aristotle) RUNS OVER the gutter. Gutter 930.
    94: 6,   # all Cap. XII Vers. 1-14's (12:4-6). Anchors L nn.1-2 / R nn.3-6;
             # blocks L nn.1-4 / R n.4 (tail), 5-6 (nn.3-4 anchor RIGHT, print
             # LEFT). n.4 RUNS OVER the gutter. Gutter 1127.
    95: 8,   # all Cap. XII Vers. 1-14's (12:6-7 and the spiritual exposition).
             # Anchors L nn.1-4 / R nn.5-8; blocks L nn.1-4 / R n.4 (tail), 5-8.
             # n.4 RUNS OVER the gutter. Gutter 921.
    96: 8,   # all Cap. XII Vers. 1-14's. Anchors L nn.1-4 / R nn.5-8; blocks
             # L nn.1-3 / R nn.4-8 (n.4 anchors LEFT, prints RIGHT). No runover.
             # Gutter 1128.
    97: 10,  # all Cap. XII Vers. 1-14's (12:6-10, the Conclusio and Epilogus).
             # Anchors L nn.1-6 / R nn.7-10; blocks L nn.1-5 / R nn.6-10 (n.6
             # anchors LEFT, prints RIGHT). n.5 ends on a printed `;`, no
             # runover. Gutter 916.
    98: 10,  # all Cap. XII Vers. 1-14's (12:10-13). Anchors L nn.1-5 / R
             # nn.6-10; blocks L nn.1-6 / R nn.7-10 (n.6 anchors RIGHT, prints
             # LEFT). No runover. Gutter 1140.
    99: 4,   # all Cap. XII Vers. 1-14's: n.1 L, nn.2-3 R, n.4 on the
             # full-measure `EXPLICIT ECCLESIASTES` colophon. Blocks L nn.1-2 /
             # R nn.3-4. The SCHOLION below carries no anchor. Gutter 916.
    100: 1,  # bon-eccl-schemata: the one note under Schema I, anchored on
             # *poenalitatis*. pp.101-103 (Schemata II-IV) carry NO register
             # (measured: zero ink below each tree), so they take no entry.
    # Commentarius in librum Sapientiae (pp. 107-235).
    107: 10, # bon-sap-prooem. Anchors L nn.1-6 / R nn.7-10; blocks L nn.1-6 /
             # R nn.7-10 (agree). Display stack + INTRODUCTIO GENERALIS
             # unanchored. No runover. Gutter 939.
    108: 7,  # bon-sap-prooem. Anchors L nn.1-3 / R nn.4-7; blocks L nn.1-4 /
             # R n.4 (tail), 5-7 (DISAGREE: n.4 anchors RIGHT, prints LEFT and
             # RUNS OVER the gutter). Gutter 1113.
    109: 8,  # nn.1-5 bon-sap-prooem (nn.1-4 L, n.5 R above the in-column
             # PROLOGUS S. HIERONYMI heading); nn.6-8 bon-sap-prol (n.6 at
             # *exprimitur* in Jerome's Prologus, nn.7-8 in the Expositio).
             # Blocks L nn.1-6 (n.6 head) / R n.6 (tail), 7-8: n.6 runs over the
             # gutter and is prol's to ledger. Gutter 919.
             # bon-sap-prol re-derived nn.6-8 by anchor (all R column) and
             # ledgered p.109 n.6:gutter.
    110: 7,  # SHARED. n.1 bon-sap-prol (*de Viris illustribus* in the 4-line
             # top region, L column; `Cap. 11.`); nn.2-7 bon-sap-c1 (n.2 *sicut
             # dictum est* Divisio generalis L, n.3 *infra capitulo primo* L,
             # n.4 *iustitiae generalis* Pars I L, n.5 *Glossa* Cap. I L, n.6
             # *Anselmum* L, n.7 *dilexit* R). Blocks L nn.1-3 / R n.3 (tail),
             # 4-7: n.3 RUNS OVER the gutter and is c1's to ledger. Gutter:
             # top region cut at the printed rule 1117; register 1139.
             # bon-sap-c1 re-derived nn.2-7 by anchor and ledgered p.110 n.3:gutter.
    111: 11, # bon-sap-c1. Anchors L nn.1-6 / R nn.7-11; blocks L 1-3 / R 4-11. Gutter 913.
    112: 10, # bon-sap-c1. Anchors and blocks agree L 1-5 / R 6-10. Gutter 1123.
    113: 11, # bon-sap-c1. Anchors L 1-6 / R 7-11; n.5 RUNS OVER the gutter. Gutter 906.
    114: 8,  # bon-sap-c1. Anchors L 1-4 / R 5-8; n.4 RUNS OVER the gutter. Gutter 1130.
    115: 8,  # bon-sap-c1. Anchors L 1-3 / R 4-8; blocks L 1-7 / R 7-8, n.7 RUNS OVER. Gutter 900.
    116: 14, # bon-sap-c1. Anchors L 1-6 / R 7-14; n.7 RUNS OVER the gutter. Gutter 1133.
    117: 12, # bon-sap-c1. Anchors L 1-7 / R 8-12; n.5 RUNS OVER the gutter. Gutter 907.
    118: 8,  # SHARED. nn.1-3 bon-sap-c1 (n.1 *Glossa* L, nn.2-3 R, above the
             # full-measure CAPITULUM II. at ~0.28); nn.4-8 bon-sap-c2 (n.4
             # *Bene dixi* L at Cap. II Vers. 1, nn.5-8 R). Blocks L 1-5 / R 6-8.
             # No runover. Register gutter 1131.
    119: 7,  # bon-sap-c2. Anchors L 1-4 / R 5-7; blocks L 1-3 / R 3 tail + 4-7, n.3 RUNS OVER the gutter. Gutter 905.
    120: 9,  # bon-sap-c2. Anchors L 1-3 / R 4-9; blocks L 1-5 / R 6-9. Gutter 1138.
    121: 10, # bon-sap-c2. Anchors and blocks agree L 1-5 / R 6-10. Gutter 910.
    122: 9,  # bon-sap-c2. Anchors L 1-4 / R 5-9; blocks L 1-6 / R 7-9. Gutter 1122.
    123: 11, # bon-sap-c2. Anchors L 1-5 / R 6-11; blocks L 1-6 / R 7-11. Gutter 912.
    124: 10, # bon-sap-c2. Anchors L 1-4 / R 5-10; blocks L 1-5 / R 6-10. Gutter 1129 (skew ~14 px, one split).
    125: 11, # SHARED. nn.1-3 bon-sap-c2 (n.1 L, nn.2-3 R, above the full-measure
             # CAPITULUM III. at ~0.23); nn.4-11 bon-sap-c3 (nn.4-6 L, nn.7-11 R).
             # Blocks L 1-6 / R 7-11. No runover. Gutters 909 above / 913 below.
    126: 9,  # bon-sap-c3. Anchors L 1-5 / R 6-9; blocks L 1 head / R 1 tail + 2-9, n.1 RUNS OVER the gutter. Gutter 1132.
    127: 12, # bon-sap-c3. Anchors L 1-7 / R 8-12; blocks L 1-9 head / R 9 tail + 10-12, n.9 RUNS OVER the gutter. Gutter 908.
    128: 8,  # bon-sap-c3. Anchors L 1-6 / R 7-8; blocks L 1-5 head / R 5 tail + 6-8, n.5 RUNS OVER the gutter. Gutter 1135.
    129: 10, # bon-sap-c3. Anchors L 1-6 / R 7-10; blocks L 1-4 head / R 4 tail + 5-10, n.4 RUNS OVER the gutter. Gutter 905.
    130: 12, # bon-sap-c3. Anchors L 1-7 / R 8-12; blocks L 1-8 / R 9-12. Gutter 1143.
    131: 11, # SHARED. nn.1-8 bon-sap-c3 (nn.1-3 L, nn.4-8 R, above the full-measure
             # CAPITULUM IV. at ~0.39); nn.9-11 bon-sap-c4 (all three R, below it).
             # Blocks L 1-5 / R 6-11. No runover. Gutters 900 above / 902 below.
    132: 11, # bon-sap-c4. Anchors L 1-5 / R 6-11; blocks L 1-7 / R 8-11. No runover. Gutter 1145.
    133: 13, # bon-sap-c4. Anchors L 1-7 / R 8-13; blocks L 1-5 / R 6-13. No runover. Gutter 906.
    134: 8,  # bon-sap-c4. Anchors L 1-3 / R 4-8; blocks L 1-4 / R 5-8. No runover. Gutter 1129.
    135: 11, # bon-sap-c4. Anchors L 1-4 / R 5-11; blocks L 1-5 / R 6-11. No runover. Gutter 906.
    136: 12, # bon-sap-c4. Anchors L 1-6 / R 7-12; blocks L 1-7 head / R 7 tail + 8-12, n.7 RUNS OVER the gutter. Gutter 1137.
    137: 9,  # SHARED LEAF, but ALL nine notes are bon-sap-c5's: c4's last three lines per column stand
             # above the full-measure CAPITULUM V. (~0.10 of the leaf) and carry NO anchor.
             # Anchors L 1-4 / R 5-9; blocks L 1-6 head / R 6 tail + 7-9, n.6 RUNS OVER the gutter.
             # Gutters 901 above / 899 below.
    138: 12, # bon-sap-c5. Anchors L 1-5 / R 6-12; blocks L 1-4 / R 5-12. No runover. Gutter 1126.
    139: 11, # bon-sap-c5. Anchors L 1-7 / R 8-11; blocks L 1-6 / R 7-11. No runover. Gutter 919.
    140: 12, # bon-sap-c5. Anchors L 1-6 / R 7-12; blocks L 1-5 head / R 5 tail + 6-12, n.5 RUNS OVER the gutter. Gutter 1132.
    141: 12, # bon-sap-c5. Anchors L 1-6 / R 7-12; blocks L 1-8 head / R 8 tail + 9-12, n.8 RUNS OVER the gutter. Gutter 907.
    142: 9,  # bon-sap-c5. Anchors L 1-4 / R 5-9; blocks L 1-5 head / R 5 tail + 6-9, n.5 RUNS OVER the gutter. Gutter 1132.
    143: 12, # bon-sap-c5. Anchors L 1-6 / R 7-12; blocks L 1-5 head / R 5 tail + 6-12, n.5 RUNS OVER the gutter. Gutter 916.
    144: 9,  # SHARED. nn.1-5 bon-sap-c5 (nn.1-2 L, nn.3-5 R, above the full-measure CAPITULUM VI.
             # heading ~0.37 of the leaf); nn.6-9 bon-sap-c6 (n.6 L at Melior est sapientia, nn.7-8 L, n.9 R).
             # Blocks L 1-4 / R 5-9. No runover. Gutters 1126 above / 1137 below.
    145: 12, # bon-sap-c6. Anchors L 1-7 / R 8-12; blocks L 1-6 head / R 6 tail + 7-12, n.6 RUNS OVER the gutter. Gutter 914.
    146: 12, # bon-sap-c6. Anchors L 1-6 / R 7-12; blocks L 1-4 / R 5-12. No runover. Gutter 1136.
    147: 10, # bon-sap-c6. Anchors L 1-6 / R 7-10; blocks L 1-4 / R 5-10. No runover. Gutter 907.
    148: 11, # bon-sap-c6. Anchors L 1-4 / R 5-11; blocks L 1-6 head / R 6 tail + 7-11, n.6 RUNS OVER the gutter. Gutter 1141.
    149: 11, # bon-sap-c6. Anchors L 1-5 / R 6-11; blocks L 1-8 head / R 8 tail + 9-11, n.8 RUNS OVER the gutter. Gutter 907.
    150: 13, # bon-sap-c6. Anchors L 1-6 / R 7-13; blocks L 1-10 / R 11-13. No runover. Gutter 1133.
    151: 9,  # SHARED. n.1 bon-sap-c6 (R, Ecclesiastici primo, above the full-measure CAPITULUM VII.
             # heading ~0.17 of the leaf); nn.2-9 bon-sap-c7 (anchors L 2-4, R 5-9 — re-derived by c7;
             # the earlier "L 2-6, R 7-9" here described the BLOCKS). Blocks L 1-6 / R 7-9; no runover.
             # Gutters 907 above / 911 below.
    152: 11, # bon-sap-c7. Anchors L 1-6 / R 7-11; blocks L 1-3 head / R 3 tail + 4-11, n.3 RUNS OVER the gutter. Gutter 1131.
    153: 12, # bon-sap-c7. Anchors L 1-6 / R 7-12; blocks L 1-7 head / R 7 tail + 8-12, n.7 RUNS OVER the gutter. Gutter 906.
    154: 9,  # bon-sap-c7. Anchors L 1-5 / R 6-9; blocks L 1-4 / R 5-9. No runover. Gutter 1134.
    155: 12, # bon-sap-c7. Anchors L 1-5 / R 6-12; blocks L 1-5 / R 6-12. No runover. Gutter 905.
    156: 11, # bon-sap-c7. Anchors L 1-6 / R 7-11; blocks L 1-6 / R 7-11. No runover. Gutter 1128.
    157: 13, # bon-sap-c7. Anchors L 1-7 / R 8-13; blocks L 1-8 head / R 8 tail + 9-13, n.8 RUNS OVER the gutter. Gutter 911.
    158: 18, # bon-sap-c7. Anchors L 1-9 / R 10-18; blocks L 1-10 / R 11-18. No runover. Gutter 1124.
    159: 11, # bon-sap-c7, WHOLE register: all eleven anchor in Cap. VII above the full-measure CAPITULUM VIII.
             # heading (~0.65); Cap. VIII's lines below it carry no anchor. Anchors L 1-5 / R 6-11; blocks L 1-6 / R 7-11.
             # No runover. Gutter 909 (above the heading).
    160: 11, # bon-sap-c8. Anchors L 1-6 / R 7-11; blocks L 1-6 / R 7-11. No runover. Gutter 1127.
    161: 12, # bon-sap-c8. Anchors L 1-6 / R 7-12; blocks L 1-7 / R 8-12 (n.7 prints LEFT on n.6's line). No runover. Gutter 915.
    162: 14, # bon-sap-c8. Anchors L 1-9 / R 10-14; blocks same. No runover. Gutter 1117.
    163: 11, # bon-sap-c8. Anchors L 1-5 / R 6-11; blocks L 1-7 / R 8-11 (nn.6-7 print LEFT, anchor RIGHT). No runover. Gutter 899.
    164: 12, # bon-sap-c8. Anchors L 1-7 / R 8-12; blocks L 1-7 head / R 7 tail + 8-12, n.7 RUNS OVER the gutter. Gutter 1144.
    165: 7,  # bon-sap-c8. Anchors L 1-2 / R 3-7; blocks L 1-4 head / R 4 tail + 5-7, n.4 RUNS OVER the gutter. Gutter 914.
    166: 12, # SHARED: nn.1-8 bon-sap-c8 (above the full-measure CAPITULUM IX. heading, ~0.48; anchors L 1-3 / R 4-8);
             # nn.9-12 bon-sap-c9 (n.9 LEFT at Cap. IX's divisio *Tu autem*; nn.10-12 RIGHT). Blocks L 1-3 head /
             # R 3 tail + 4-12, n.3 RUNS OVER the gutter. Gutter 1137 (above the heading); 1140 for Cap. IX's region below it.
    167: 14, # bon-sap-c9. Anchors L 1-7 / R 8-14; blocks L 1-8 head / R 8 tail + 9-14, n.8 RUNS OVER the gutter. Gutter 889.
    168: 11, # bon-sap-c9. Anchors L 1-4 / R 5-11; blocks L 1-6 / R 7-11 (nn.5-6 print LEFT, anchor RIGHT).
             # n.11 RUNS OVER THE PAGE onto the head of p. 169's LEFT block (unnumbered, *sunt, etsi non nobis…*). Gutter 1135.
    169: 9,  # bon-sap-c9. Anchors L 1-3 / R 4-9; blocks L [p.168 n.11 tail] + 1-4 / R 5-9 (n.4 prints LEFT, anchors RIGHT). Gutter 905.
    170: 13, # bon-sap-c9. Anchors L 1-6 / R 7-13; blocks L 1-7 / R 8-13 (n.7 prints LEFT, anchors RIGHT). No runover. Gutter 1124.
    171: 9,  # SHARED: nn.1-4 bon-sap-c9 (above the full-measure CAPITULUM X. heading, ~0.25; anchors L 1 / R 2-4);
             # nn.5-9 bon-sap-c10 (all RIGHT, in Cap. X's region). Blocks L 1-4 head / R 4 tail + 5-9, n.4 RUNS OVER
             # the gutter. Gutter 898 (above the heading) / 897 (below).
    172: 14, # bon-sap-c10. Anchors L 1-7 / R 8-14; blocks L 1-8 head / R 8 tail + 9-14, n.8 RUNS OVER the gutter. Gutter 1137 (4 px drift).
    173: 12, # bon-sap-c10. Anchors L 1-6 / R 7-12; blocks L 1-5 / R 6-12 (n.6 prints RIGHT, anchors LEFT). No runover. Gutter 898.
    174: 13, # bon-sap-c10. Anchors L 1-7 / R 8-13; blocks L 1-6 / R 7-13 (n.7 prints RIGHT, anchors LEFT). No runover. Gutter 1128 (10 px drift).
    175: 10, # bon-sap-c10. Anchors L 1-6 / R 7-10; blocks L 1-5 head / R 5 tail + 6-10, n.5 RUNS OVER the gutter
             # (n.6 prints RIGHT, anchors LEFT). Gutter 893.
    176: 11, # bon-sap-c10. Anchors L 1-5 / R 6-11; blocks L 1-4 / R 5-11 (n.5 prints RIGHT, anchors LEFT). No runover. Gutter 1151.
    177: 9,  # SHARED: nn.1-6 bon-sap-c10 (above the full-measure CAPITULUM XI. heading, ~0.40; anchors L 1-4 / R 5-6);
             # nn.7-9 bon-sap-c11 (n.7 LEFT at Cap. XI's divisio *capitulo duodecimo*; nn.8-9 RIGHT). Blocks L 1-5 / R 6-9
             # (n.5 prints LEFT, anchors RIGHT). No runover. Gutter 904 (both regions).
             # bon-sap-c11 re-derived nn.7-9: position and column as stated; all three print RIGHT.
    178: 10, # bon-sap-c11. Anchors L 1-5 / R 6-10; blocks L 1-6 + 7 head / R 7 tail + 8-10, n.7 RUNS OVER the gutter
             # (n.6 prints LEFT, anchors RIGHT). Gutter 1124.
    179: 11, # bon-sap-c11. Anchors L 1-7 / R 8-11; blocks L 1-7 / R 8-11. No runover. Gutter 902.
    180: 12, # bon-sap-c11. Anchors L 1-7 / R 8-12; blocks L 1-6 / R 7-12 (n.7 prints RIGHT, anchors LEFT). No runover. Gutter 1132.
    181: 11, # bon-sap-c11. Anchors L 1-4 / R 5-11; blocks L 1-6 / R 7-11 (nn.5-6 print LEFT, anchor RIGHT). No runover. Gutter 906.
    182: 9,  # bon-sap-c11. Anchors L 1-4 / R 5-9; blocks L 1-6 head / R 6 tail + 7-9, n.6 RUNS OVER the gutter
             # (nn.5-6 print LEFT, anchor RIGHT). Gutter 1129.
    183: 11, # bon-sap-c11. Anchors L 1-5 / R 6-11; blocks L 1-8 head / R 8 tail + 9-11, n.8 RUNS OVER the gutter
             # (nn.6-8 print LEFT, anchor RIGHT). Gutter 897.
    184: 10, # SHARED: nn.1-5 bon-sap-c11 (above the full-measure CAPITULUM XII. heading, ~0.36; anchors L 1-3 / R 4-5,
             # all five print LEFT); nn.6-10 bon-sap-c12 (n.6 LEFT at *Dionysium*, nn.7-10 RIGHT). Blocks L 1-6 head /
             # R 6 tail + 7-10, n.6 RUNS OVER the gutter (c12's). Gutter 1124 above the heading / 1127 below.
    185: 10, # bon-sap-c12. Anchors L 1-4 / R 5-10; blocks L 1-5 / R 6-10 (n.5 prints LEFT, anchors RIGHT). Gutter 908.
    186: 12, # bon-sap-c12. Anchors L 1-4 / R 5-12; blocks L 1-9 / R 10-12 (nn.5-9 print LEFT, anchor RIGHT). Gutter 1128.
    187: 12, # bon-sap-c12. Anchors L 1-4 / R 5-12; blocks L 1-5 / R 6-12 (n.5 prints LEFT, anchors RIGHT). Gutter 907.
    188: 11, # bon-sap-c12. Anchors L 1-6 / R 7-11; blocks L 1-4 / R 5-11 (nn.5-6 print RIGHT, anchor LEFT). Gutter 1125.
    189: 11, # bon-sap-c12. Anchors L 1-6 / R 7-11; blocks L 1-5 / R 6-11 (n.6 prints RIGHT, anchors LEFT). Gutter 913.
    190: 9,  # bon-sap-c12. Anchors L 1-5 / R 6-9; blocks L 1-7 head / R 7 tail + 8-9, n.7 RUNS OVER the gutter
             # (nn.6-7 print LEFT, anchor RIGHT; n.6 set flush right on n.5's last line). Gutter 1124.
    191: 8,  # SHARED: nn.1-7 bon-sap-c12 (above the full-measure CAPITULUM XIII. heading, ~0.58; anchors L 1-4 / R 5-7);
             # n.8 bon-sap-c13 (LEFT, below the heading, at *Supra*). Blocks L 1-4 / R 5-8. Gutter 897 above the heading.
             # c13 re-derived n.8: POSITION and COLUMN right; its entry prints last in the RIGHT block. Gutter 900 below.
    192: 13, # bon-sap-c13. Anchors L 1-5 / R 6-13; blocks L 1-7 head / R 7 tail + 8-13, n.7 RUNS OVER the gutter
             # (nn.6-7 print LEFT, anchor RIGHT). Gutter 1115.
    193: 11, # bon-sap-c13. Anchors L 1-6 / R 7-11; blocks L 1-8 head / R 8 tail + 9-11, n.8 RUNS OVER the gutter
             # (nn.7-8 print LEFT, anchor RIGHT). Gutter 887.
    194: 10, # bon-sap-c13. Anchors L 1-5 / R 6-10; blocks L 1-7 head / R 7 tail + 8-10, n.7 RUNS OVER the gutter
             # (nn.6-7 print LEFT, anchor RIGHT). Gutter 1139.
    195: 12, # bon-sap-c13. Anchors L 1-5 / R 6-12; blocks L 1-5 / R 6-12 (blocks and anchors coincide). Gutter 890.
    196: 11, # SHARED: nn.1-4 bon-sap-c13 (above the full-measure CAPITULUM XIV. heading, ~0.21; anchors L 1-2 / R 3-4,
             # all four print in the LEFT block); nn.5-11 bon-sap-c14 (anchors L 5-6 / R 7-11; blocks L 1-9 head /
             # R 9 tail + 10-11, n.9 RUNS OVER the gutter; nn.7-9 print LEFT, anchor RIGHT). Gutter 1151 above the
             # heading, 1147 below (rows 0.30-0.70).
    197: 9,  # bon-sap-c14. Anchors L 1-4 / R 5-9; blocks L 1-5 head / R 5 tail + 6-9, n.5 RUNS OVER the gutter
             # (n.5 prints LEFT, anchor RIGHT). Gutter 914.
    198: 9,  # bon-sap-c14. Anchors L 1-5 / R 6-9; blocks L 1-4 / R 5-9 (n.5 prints RIGHT, anchor LEFT). Gutter 1130.
    199: 13, # bon-sap-c14. Anchors L 1-7 / R 8-13; blocks L 1-7 / R 8-13 (coincide). Gutter 929.
    200: 10, # bon-sap-c14. Anchors L 1-5 / R 6-10; blocks L 1-2 head / R 2 tail + 3-10, n.2 RUNS OVER the gutter
             # (nn.3-5 print RIGHT, anchor LEFT). Gutter 1125.
    201: 14, # bon-sap-c14. Anchors L 1-9 / R 10-14; blocks L 1-9 head / R 9 tail + 10-14, n.9 RUNS OVER the gutter.
             # Gutter 907.
    202: 12, # bon-sap-c14. Anchors L 1-8 / R 9-12; blocks L 1-7 head / R 7 tail + 8-12, n.7 RUNS OVER the gutter
             # (n.8 prints RIGHT, anchor LEFT). Gutter 1150.
    203: 15, # bon-sap-c14 (Cap. XIV ends on this leaf; CAPITULUM XV. heads p. 204, whose register opens numbered).
             # Anchors L 1-8 / R 9-15; blocks L 1-9 / R 10-15 (n.9 prints LEFT, anchor RIGHT). Gutter 901.
    204: 9,  # bon-sap-c15 (CAPITULUM XV. at the head; register opens numbered at n.1). Anchors L 1-5 / R 6-9;
             # blocks L 1-4 head / R 4 tail + 5-9, n.4 RUNS OVER the gutter (n.5 prints RIGHT, anchor LEFT). Gutter 1135.
    205: 13, # bon-sap-c15. Anchors L 1-6 / R 7-13; blocks L 1-6 / R 7-13 (coincide). Gutter 919.
    206: 11, # bon-sap-c15. Anchors L 1-4 / R 5-11; blocks L 1-4 / R 5-11 (coincide). Gutter 1116.
    207: 9,  # bon-sap-c15. Anchors L 1-5 / R 6-9; blocks L 1-4 head / R 4 tail + 5-9, n.4 RUNS OVER the gutter
             # (n.5 prints RIGHT, anchor LEFT). Gutter 929.
    208: 12, # bon-sap-c15. Anchors L 1-5 / R 6-12; blocks L 1-7 / R 8-12 (nn.6-7 print LEFT, anchor RIGHT). Gutter 1128.
    209: 7,  # bon-sap-c15 owns nn.1-5 (above the mid-leaf CAPITULUM XVI.); nn.6-7 anchor in Cap. XVI and are
             # bon-sap-c16's (nn.6-7 picked up there, both anchor and print RIGHT). Anchors L 1-2 / R 3-5 (XV), R 6-7 (XVI);
             # blocks L 1-4 / R 5-7. Gutter 919 (upper), 915 (below the heading).
    210: 11, # bon-sap-c16. Anchors L 1-6 / R 7-11; blocks L 1-5 / R 5 tail + 6-11, n.5 RUNS OVER the gutter. Gutter 1134.
    211: 9,  # bon-sap-c16. Anchors L 1-3 / R 4-9; blocks L 1-4 head / R 4 tail + 5-9, n.4 RUNS OVER the gutter. Gutter 918.
    212: 8,  # bon-sap-c16. Anchors L 1-3 / R 4-8; blocks L 1-4 / R 5-8 (n.4 prints LEFT, anchor RIGHT). Gutter 1135.
    213: 10, # bon-sap-c16. Anchors L 1-6 / R 7-10; blocks L 1-5 / R 6-10 (n.6 prints RIGHT, anchor LEFT). Gutter 911.
    214: 15, # bon-sap-c16. Anchors L 1-6 / R 7-15; blocks L 1-9 / R 10-15 (nn.7-9 print LEFT, anchor RIGHT). Gutter 1130.
    215: 15, # bon-sap-c16. Anchors L 1-8 / R 9-15; blocks L 1-8 / R 9-15 (coincide). Gutter 901.
    216: 9,  # bon-sap-c16. Anchors L 1-4 / R 5-9; blocks L 1-8 head / R 8 tail + 9; n.8 RUNS OVER the gutter and n.9
             # RUNS OVER the PAGE onto the head of p. 217's left block. Gutter 1148.
    217: 8,  # bon-sap-c16 owns nn.1-4 (above the mid-leaf CAPITULUM XVII.); nn.5-8 anchor in Cap. XVII and are
             # bon-sap-c17's (picked up there: anchors L 5-6 / R 7-8, all four print RIGHT). Left block opens with
             # p.216 n.9's tail, then nn.1-3; right block nn.4-8. Gutter 922 (upper), 918 (below the heading).
    218: 9,  # bon-sap-c17. Anchors L 1-3 / R 4-9; blocks L 1-6 / R 7-9 (nn.4-6 print LEFT, anchor RIGHT). Gutter 1129.
    219: 14, # bon-sap-c17. Anchors L 1-6 / R 7-14; blocks L 1-7 / R 8-14 (n.7 prints LEFT, anchor RIGHT). Gutter 923.
    220: 12, # bon-sap-c17. Anchors L 1-5 / R 6-12; blocks L 1-4 head / R 4 tail + 5-12, n.4 RUNS OVER the gutter. Gutter 1132.
    221: 12, # bon-sap-c17 owns all twelve (above the mid-leaf CAPITULUM XVIII.; XVIII's divisio on the leaf is unanchored).
    222: 11, # bon-sap-c18 (Cap. XVIII).
    223: 10, # bon-sap-c18.
    224: 10, # bon-sap-c18.
    225: 11, # bon-sap-c18 (n.6 runs over the gutter).
    226: 10, # bon-sap-c18 (n.5 runs over the gutter).
    227: 9,  # bon-sap-c18.
    228: 8,  # n.1 bon-sap-c18 (above the mid-leaf CAPITULUM XIX.); nn.2-8 bon-sap-c19 (anchors L 2-4 / R 5-8;
             # blocks L 1-5 head / R 5 tail + 6-8, n.5 RUNS OVER the gutter). Gutter 1142 (below the heading).
    229: 9,  # bon-sap-c19. Anchors L 1-5 / R 6-9; blocks L 1-7 head / R 7 tail + 8-9, n.7 RUNS OVER the gutter. Gutter 896.
    230: 12, # bon-sap-c19. Anchors L 1-5 / R 6-12; blocks L 1-7 head / R 7 tail + 8-12, n.7 RUNS OVER the gutter.
             # Gutter 1151 (SKEW 26 px, one split suffices).
    231: 13, # bon-sap-c19. Anchors L 1-4 / R 5-13; blocks L 1-6 / R 7-13 (nn.5-6 print LEFT, anchor RIGHT). Gutter 890.
    232: 10, # bon-sap-c19. Anchors L 1-4 / R 5-10; blocks L 1-3 / R 4-10 (n.4 anchors LEFT, prints RIGHT). Gutter 1158.
    233: 6,  # bon-sap-c19 owns all six (anchored above the EXPLICIT; the Scholion below carries none). Anchors L 1-3 /
             # R 4-6; blocks L 1-4 head / R 4 tail + 5-6, n.4 RUNS OVER the gutter. Gutter 900.
    # Commentarius in Evangelium S. Ioannis (pp. 239-532). Prooemium = bon-ioan-prooem (pp. 239-244).
    239: 5,  # bon-ioan-prooem. n.1 anchored on the full-measure PROOEMIUM / COMMENTARII IN IOANNEM heading and
             # carries the whole reportatio Sermo (ruling 70); anchors L 2 / R 3-5; blocks L 1 head / R 1 tail + 2-5,
             # n.1 RUNS OVER the gutter. Gutter 947 (profiled below the display stack).
    240: 11, # bon-ioan-prooem. Anchors L 1-6 / R 7-11; blocks L 1-7 head / R 7 tail + 8-11, n.7 RUNS OVER the gutter.
             # Gutter 1121 (SKEW 15 px, one split suffices).
    241: 9,  # bon-ioan-prooem. Anchors L 1-5 / R 6-9; blocks L 1-5 head / R 5 tail + 6-9, n.5 RUNS OVER the gutter.
             # Gutter 922.
    242: 8,  # bon-ioan-prooem. Anchors L 1-4 / R 5-8; blocks L 1-3 / R 4-8 (n.4 prints RIGHT, anchor LEFT). Gutter 1117.
    243: 11, # bon-ioan-prooem. Anchors L 1-5 / R 6-11; blocks L 1-3 head / R 3 tail + 4-11 (n.3 RUNS OVER the gutter;
             # nn.4-5 print RIGHT, anchor LEFT). Gutter 920.
    244: 9,  # bon-ioan-prooem owns nn.1-8 (anchors L 1-7 / R 8, all above the in-column PROLOGUS S. HIERONYMI heading);
             # n.9 is anchored ON that heading and is bon-ioan-prol's. Blocks L 1-6 / R 7-9 (n.7 prints RIGHT, anchor
             # LEFT). Gutter 1120.
    245: 8,  # bon-ioan-prol (whole leaf: Expositio huius prologi, ¶ 12). Anchors L 1-4 / R 5-8; blocks L 1-4 head /
             # R 4 tail + 5-8, n.4 RUNS OVER the gutter. Gutter 912 body / 916 register. p.246 opens with the
             # COMMENTARIUS stack at its head: nothing of prol stands on it.
    246: 7,  # bon-ioan-c1-v1-2 (whole leaf: COMMENTARIUS stack, Capitulum I, ¶¶ 1-3, PARS. I.). Anchors L 1-3 /
             # R 4-7; blocks L 1-6 head / R 6 tail + 7, n.6 RUNS OVER the gutter. Gutter 1119 body / 1120 register
             # (profiled below the display stack).
    247: 10, # bon-ioan-c1-v1-2 (whole leaf: ¶¶ 3-7, QUAESTIONES). Anchors L 1-6 / R 7-10; blocks L 1-7 / R 8-10
             # (n.7 prints LEFT, anchor RIGHT). No runover. Gutter 908 body / 910 register.
    248: 9,  # bon-ioan-c1-v1-2 owns nn.1-5 (LEFT column, Quaest. II tail + ¶ 8, Quaest. III); nn.6-9 anchor in the
             # RIGHT column under the in-column heading Secundo, de Verbo in comparatione ad ea quae per ipsum
             # dicuntur. / 9. (Vers. 3.) and are bon-ioan-c1-v3-5's. Blocks L 1-3 / R 4-9 (nn.4-5 print RIGHT,
             # anchor LEFT). No runover. Gutter 1131. bon-ioan-c1-v3-5 re-derived nn.6-9 (anchors RIGHT, entries RIGHT).
    249: 11, # bon-ioan-c1-v3-5 (whole leaf: ¶¶ 11-13, QUAESTIONES ¶¶ 14-15). Anchors L 1-5 / R 6-11; blocks L 1-7 head /
             # R 7 tail + 8-11: n.7 RUNS OVER THE GUTTER. Gutter 926.
    250: 13, # bon-ioan-c1-v3-5 owns nn.1-7 (LEFT column, ¶ 15 tail + ¶ 16); nn.8-13 anchor in the RIGHT column below
             # PARS. II. / 17. Fuit homo missus a Deo and are bon-ioan-c1-v6-8's. Blocks L 1-7 head / R 7 tail + 8-13:
             # n.7 RUNS OVER THE GUTTER. Gutter 1106-1115 (9 px skew walk). bon-ioan-c1-v6-8 re-derived nn.8-13
             # (anchors RIGHT, entries RIGHT; n.8's anchor is resurrectionem, not redemptionem as handed off).
    251: 12, # bon-ioan-c1-v6-8 (¶ 18 tail - ¶ 23, QUAESTIONES; all twelve anchors above De adventu Christi. / 24.,
             # so bon-ioan-c1-v9-14 owns none). Anchors L 1-7 / R 8-12; blocks L 1-8 head / R 8 tail + 9-12:
             # n.8 RUNS OVER THE GUTTER. Gutter 925 top / 920 mid / 917 register (8 px skew walk; split 921).
    252: 13, # bon-ioan-c1-v9-14 (whole leaf: ¶ 24 tail - ¶ 30 head, QUAESTIONES). Anchors L 1-8 / R 9-13; blocks
             # L 1-6 / R 7-13. No runover. Gutter 1117 body / 1123 register.
    253: 13, # bon-ioan-c1-v9-14 (whole leaf: ¶ 30 tail - ¶ 33). Anchors L 1-7 / R 8-13; blocks L 1-4 head /
             # R 4 tail + 5-13: n.4 RUNS OVER THE GUTTER. Gutter 914 body / 916 register.
    254: 10, # bon-ioan-c1-v9-14 owns nn.1-3 (LEFT column, ¶ 33 tail + ¶ 34, Quaest. V); nn.4-10 anchor below the
             # italic in-column heading Secundo, de ipsa incarnatione quoad eius manifestationem dupliciter. / 35.
             # and belong to the next chunk (index pericope Vers. 15-18). Blocks L 1-5 / R 6-10 (nn.4-5 print
             # LEFT). No runover. Gutter 1114 body / 1108 register. bon-ioan-c1-v15-18 re-derived nn.4-10
             # (anchors L 4-5 / R 6-10, entries L 4-5 / R 6-10; confirmed as handed off).
    255: 15, # bon-ioan-c1-v15-18 (whole leaf: ¶ 37 tail - ¶ 43, QUAESTIONES). Anchors L 1-6 / R 7-15; blocks
             # L 1-6 / R 7-15. No runover. Gutter 903 body / register split 915.
    256: 11, # bon-ioan-c1-v15-18 owns nn.1-3 (LEFT column, ¶ 43 tail); nn.4-11 anchor below the centred heading
             # Secundo, de manifestatione Verbi incarnati in speciali dupliciter. / 44. and belong to the next
             # chunk (index pericope Vers. 19-23). Blocks L 1-3 / R 4-11. No runover. Gutter 1124 top / 1130 body /
             # 1134 register (skew walk). bon-ioan-c1-v19-23 re-derived nn.4-11 (anchors L 4-6 / R 7-11,
             # entries all R; confirmed as handed off; n.7 is Vers. 15, the raw's 13 wrong).
    257: 12, # bon-ioan-c1-v19-23 (whole leaf: ¶ 47 tail - ¶ 52, QUAESTIONES). Anchors L 1-5 / R 6-12; blocks
             # L 1-7 / R 8-12. No runover. Signature line S. Bonav. - Tom. VI. below n.7 and gathering 33 are
             # furniture. Gutter 931-933 body / 935 register.
    258: 11, # bon-ioan-c1-v19-23 owns nn.1-3 (LEFT column, ¶ 52 tail + Ad 2.); nn.4-11 anchor in ¶ 53 (Et qui
             # missi fuerant, Vers. 24, NO heading) and after, and belong to the next chunk (index pericope
             # Vers. 24-28). Blocks L 1-5 / R 5 tail + 6-11: n.5 RUNS OVER THE GUTTER (next chunk's to ledger).
             # Gutter 1110 top / 1114 body / 1119 register. bon-ioan-c1-v24-28 re-derived nn.4-11 (anchors L 4-5 /
             # R 6-11; blocks L 4-5 head / R 5 tail + 6-11; ledgered p.258 n.5:gutter; confirmed as handed off).
    259: 17, # bon-ioan-c1-v24-28 owns nn.1-15 (whole LEFT column + RIGHT to ¶ 60's close, QUAESTIONES); nn.16-17
             # anchor in ¶ 61 (Altera die vidit Ioannes, Vers. 29, NO heading) and after, and belong to the next
             # chunk (index pericope Vers. 29-30). Anchors L 1-9 / R 10-17; blocks L 1-8 / R 9-17. No runover.
             # Gutter 902 body. bon-ioan-c1-v29-30 re-derived nn.16-17 (both RIGHT; confirmed as handed off).
    260: 10, # bon-ioan-c1-v29-30 owns nn.1-5 (¶ 62 tail - ¶ 64, QUAESTIO, closing in the RIGHT column on
             # ...tangitur in littera5.); nn.6-10 anchor in ¶ 65 (Et ego nesciebam, Vers. 31, NO heading) and
             # after, and belong to the next chunk (index pericope Vers. 31-34). Anchors L 1-4 / R 5-10; blocks
             # L 1-6 / R 7-10. No runover. Gutter 1131 (auto, run 43 px). bon-ioan-c1-v31-34 re-derived nn.6-10
             # (anchors all R; entries L 6 / R 7-10; confirmed as handed off).
    261: 12, # bon-ioan-c1-v31-34 (¶ 68 tail - ¶ 71, QUAESTIONES, closing in the RIGHT column on ...potuit
             # dubitare.; ¶ 72 Altera die iterum stabat opens at ~0.80 R with NO anchor on this leaf). Anchors
             # L 1-4 / R 5-12; blocks L 1-7 head / R 7 tail + 8-12: n.7 RUNS OVER THE GUTTER (ledgered).
             # Gutter 927 (auto, run 46 px; rule 927 body / 930 register).
             # bon-ioan-c1-v35-42 re-derived: no anchor in ¶ 72's lines; nothing inherited (confirmed).
    262: 14, # bon-ioan-c1-v35-42 (¶ 72 divisio tail - ¶ 79). Anchors L 1-6 / R 7-14; blocks L 1-7 / R 8-14.
             # No runover. Gutter 1101 (auto, run 46 px).
    263: 10, # bon-ioan-c1-v35-42 (¶ 79 tail - ¶ 83, QUAESTIONES from ¶ 81). Anchors L 1-5 / R 6-10; blocks
             # L 1-4 head / R 4 tail + 5-10: n.4 RUNS OVER THE GUTTER (ledgered). Gutter 917 (auto, run 44 px).
    264: 12, # bon-ioan-c1-v35-42 (¶ 83 tail - ¶ 87). Anchors L 1-5 / R 6-12; blocks L 1-7 head / R 7 tail +
             # 8-12 head: n.7 RUNS OVER THE GUTTER; n.12 RUNS OVER THE PAGE, its tail opening p.265's LEFT
             # block unnumbered (gius « adiutorium gratiae...). Both ledgered. Gutter 1108 (auto, run 45 px).
    265: 8,  # bon-ioan-c1-v35-42 owns nn.1-2 (¶ 87 tail - ¶ 88, closing at ~0.37 L on ...in summo Pontifice.);
             # nn.3-8 anchor in ¶ 89 (In crastinum, under the centred heading De manifestatione Verbi per se
             # ipsum.) and after, and belong to the next chunk (index pericope Vers. 43-51). Anchors L 1-5 /
             # R 6-8; blocks L (p.264 n.12 tail) + 1 + 2 head / R 2 tail + 3-8: n.2 RUNS OVER THE GUTTER
             # (ledgered). Gutter 926 (auto, run 49 px).
             # bon-ioan-c1-v43-51 took nn.3-8 (re-derived on the plate 2026-10-18).
    266: 12, # bon-ioan-c1-v43-51 (¶ 90 tail - ¶ 94). Anchors L 1-8 / R 9-12; blocks L 1-9 head / R 9 tail +
             # 10-12: n.9 RUNS OVER THE GUTTER (ledgered). Gutter 1094 (auto, run 32 px).
    267: 12, # bon-ioan-c1-v43-51 (¶ 94 tail - ¶ 100, QUAESTIONES from ¶ 99). Anchors L 1-6 / R 7-12; blocks
             # L 1-7 / R 8-12, no runover. Gutter 918 (auto, run 41 px).
    268: 15, # bon-ioan-c1-v43-51 (¶ 100 tail - ¶ 103). Anchors L 1-7 / R 8-15; blocks L 1-8 / R 9-15, no
             # runover. Gutter 1109 (auto, run 49 px).
    269: 13, # bon-ioan-c1-v43-51 owns n.1 (¶ 103 tail, closing above the centred CAPITULUM II. on ...filium
             # hominis se appellat.); nn.2-13 belong to Capitulum II (1. Et die tertio nuptiae). Gutter 910
             # (auto, run 36 px).
             # bon-ioan-c2-v1-11 took nn.2-13 (re-derived 2026-10-21): anchors L 2-7 / R 8-13; blocks
             # L 1-7 head / R 7 tail + 8-13: n.7 RUNS OVER THE GUTTER (ledgered). Gutter 915 (profiled).
    270: 13, # bon-ioan-c2-v1-11 (¶ 6 tail - ¶ 12). Anchors L 1-6 / R 7-13; blocks L 1-5 / R 6-13, no
             # runover. Gutter 1109.
    271: 16, # bon-ioan-c2-v1-11 (¶ 12 tail - ¶ 14, QUAESTIONES from ¶ 14). Anchors L 1-8 / R 9-16; blocks
             # L 1-13 / R 14-16, no runover. Gutter 905.
    272: 12, # bon-ioan-c2-v1-11 (¶ 14 tail - ¶ 17 obj. 3). Anchors L 1-8 / R 9-12; blocks match, no
             # runover. Gutter 1110 (default 1126/16 px rejected).
    273: 10, # bon-ioan-c2-v1-11 owns nn.1-2 (¶ 17 Respondeo + reply 2, closing at ~0.39 L on ...nemo eam
             # tollit a me.); nn.3-10 anchor in ¶ 18 (Post haec descendit, under the centred heading
             # Secunda manifestatio, quae facta est Iudaeis.) and after: the next pericope (Vers. 12-17).
             # Blocks L 1-5 / R 6-10 by count. Gutter 921 (region above the heading).
             # bon-ioan-c2-v12-17 took nn.3-10 (re-derived 2026-10-21): anchors L 3-5 / R 6-10, blocks
             # match. Gutter 916 below the heading.
    274: 15, # bon-ioan-c2-v12-17 (¶ 23 tail - ¶ 25). Anchors L 1-8 / R 9-15; blocks L 1-7 head /
             # R 7 tail + 8-15: n.7 runs over the gutter. Gutter 1109.
    275: 13, # bon-ioan-c2-v12-17 (QUAESTIONES ¶¶ 26-31). Anchors L 1-6 / R 7-13; blocks match. n.13 runs
             # over the PAGE (last lines unnumbered, flush left, head of p. 276 L block). Gutter 905.
    276: 11, # bon-ioan-c2-v18-25 (¶¶ 32-37). Register opens with p.275 n.13's unnumbered tail (not
             # counted here). Anchors L 1-5 / R 6-11; blocks L runover + 1-6 head / R 6 tail + 7-11:
             # n.6 anchored RIGHT, printed LEFT, runs over the gutter. Gutter 1120.
    277: 12, # bon-ioan-c2-v18-25 (¶ 37 tail - QUAESTIONES ¶¶ 40-42). Anchors L 1-6 / R 7-12; blocks
             # match. p.278 (Capitulum III) opens its register numbered. Gutter 932.
    278: 13, # bon-ioan-c3-v1-2 (¶¶ 1-6 head, QUAESTIONES from ¶ 4). Register opens numbered. Anchors
             # L 1-7 / R 8-13; blocks L 1-7 head / R 7 tail + 8-13: n.7 runs over the gutter.
             # Gutter 1096 (sound windows 1095-1097, runs 48-50 px; heading rows excluded).
    279: 13, # bon-ioan-c3-v1-2 owns nn.1-5 (¶ 6 tail, closing at ~0.37 L on ...faciebat miracula.);
             # nn.6-13 anchor in ¶ 7 (Respondit Iesus et dixit ei etc., no heading) and after: the
             # next pericope (Vers. 3-). Anchors L 1-6 / R 7-13; blocks match. Gutter 920.
             # bon-ioan-c3-v3-12 owns nn.6-13 (¶¶ 7-10 head): n.6 L (ibi), nn.7-13 R. All re-derived.
    280: 14, # bon-ioan-c3-v3-12 (¶ 10 tail - QUAESTIONES ¶ 18). Anchors L 1-5 / R 6-14; blocks
             # L 1-7 head / R 7 tail + 8-14: nn.6-7 print LEFT but anchor RIGHT; n.7 runs over the
             # gutter. Gutter 1117 (SKEW 21 px, one split suffices).
    281: 12, # bon-ioan-c3-v3-12 (QUAESTIONES ¶¶ 18-22). Anchors L 1-5 / R 6-12; blocks L 1-6 /
             # R 7-12 (n.6 prints LEFT, anchors RIGHT). Gutter 918.
    282: 9,  # bon-ioan-c3-v3-12 owns nn.1-2 (¶ 22 tail, Quaest. V reply, LEFT); nn.3-9 anchor in
             # ¶ 23 (Et nemo ascendit in caelum, no heading) and after: the next pericope (Vers. 13-).
             # Blocks L 1-3 / R 4-9. Gutter 1135.
             # bon-ioan-c3-v13-16 owns nn.3-9 (¶¶ 23-27 head): anchors L 3-5 / R 6-9; nn.4-5
             # print RIGHT but anchor LEFT. All re-derived.
    283: 10, # bon-ioan-c3-v13-16 owns nn.1-8 (QUAESTIONES ¶¶ 27 tail-29, closing at ~0.18 R on
             # ...omnis talis salvabitur.); nn.9-10 anchor in ¶¶ 30-31 (Non enim misit Deus., no
             # heading): the next pericope (Vers. 17-). Anchors L 1-7 / R 8-10; blocks L 1-4 head /
             # R 4 tail + 5-10: n.4 runs over the gutter. Gutter 922.
             # bon-ioan-c3-v17-21 owns nn.9-10 (¶¶ 30-31): n.9 at tertio (I Ioan. 3, 16; 4, 10),
             # n.10 at quinto (Ioan. 5, 24), both anchored and printed RIGHT. All re-derived.
    284: 13, # bon-ioan-c3-v17-21 (¶ 31 tail - QUAESTIONES ¶ 38 head). Anchors L 1-6 / R 7-13;
             # blocks L 1-9 / R 10-13: nn.7-9 print LEFT but anchor RIGHT. n.13 runs over the
             # PAGE (p.285 LEFT block opens with its flush-left tail, in Ioan. Evang. tr. 12...).
             # Gutter 1137.
    285: 9,  # p.285 carries only ¶ 38's tail for bon-ioan-c3-v17-21 (no anchors there) and the
             # flush-left tail of p.284 n.13; nn.1-9 anchor in ¶ 39 (Post haec venit Iesus etc.,
             # no heading) and after: the next pericope (Vers. 22-). Blocks L (runover) 1-2 / R 3-9.
             # Gutter 920.
             # bon-ioan-c3-v22-26 owns nn.1-9 (¶¶ 39-45 head): anchors L 1-5 / R 6-9; nn.3-5
             # print RIGHT but anchor LEFT. n.9 reads `pag. 286, nota 5` (raw `8`). All re-derived.
    286: 14, # bon-ioan-c3-v22-26 owns nn.1-13 (QUAESTIONES ¶¶ 45 tail-48, closing at ~0.42 R on
             # ...tamen dandi gratiam.); n.14 anchors in ¶ 49 (Respondit Ioannes et dixit., no
             # heading): the next pericope (Vers. 27-). Anchors L 1-7 / R 8-14; blocks L 1-8 head /
             # R 8 tail + 9-14: n.8 runs over the gutter (— Ed. legit: ...). Gutter 1126.
             # bon-ioan-c3-v27-36 owns n.14 (Vers. 22. et 25., at supra14 in 49, last of the RIGHT
             # block). Re-derived.
    287: 12, # bon-ioan-c3-v27-36 (¶¶ 50-55): anchors L 1-6 / R 7-12; blocks L 1-6 head / R 6 tail
             # + 7-12: n.6 runs over the gutter (accederet, tunc dolerem...). Gutter 926.
    288: 11, # bon-ioan-c3-v27-36 (¶¶ 55-62, QUAESTIONES): anchors L 1-6 / R 7-11; blocks L 1-11
             # head / R 11 tail: n.11 runs over the gutter (buuntur Alcuino...). Gutter 1126.
    289: 12, # bon-ioan-c3-v27-36 owns nn.1-7 (¶¶ 62-64, above the mid-leaf CAPITULUM IV. at ~0.45):
             # anchors L 1-4 / R 5-7; n.7 runs over the gutter (sponsio haec est...). nn.8-12
             # anchor in Cap. IV (Ut ergo cognovit Iesus): the next chunk. Gutter 909 (Cap. III region).
             # bon-ioan-c4-v1-6 owns nn.8-12 (¶¶ 1-5, below the heading): all anchor below it
             # (ibi8 ¶1, audierant9 ¶2 L; Ioanne10, primo11, mediam12 R) and print in the RIGHT
             # block after n.7's runover tail. Gutter 908 (Cap. IV region). Re-derived.
    290: 13, # bon-ioan-c4-v1-6 (¶¶ 5-9): anchors L 1-6 / R 7-13; blocks L 1-5 / R 6-13 (n.6
             # anchors LEFT, prints RIGHT). No runover. Gutter 1131.
    291: 15, # bon-ioan-c4-v1-6 owns nn.1-12 (¶¶ 10-13, QUAESTIONES, closing at ~0.52 R on
             # ...et fons et puteus dicitur.); nn.13-15 anchor in ¶ 14 (Venit mulier de Samaria.,
             # no heading): the next pericope (Vers. 7-). Anchors L 1-7 / R 8-15; blocks L 1-8
             # head / R 8 tail + 9-15: n.8 runs over the gutter (Regulis iuris...). Gutter 907.
             # bon-ioan-c4-v7-14 owns nn.13-15 (¶ 14: praedicandi13, ibi14, Deo15, all RIGHT,
             # printed last in the RIGHT block). Gutter 903 for the ¶ 14 region. Re-derived.
    292: 11, # bon-ioan-c4-v7-14 (¶¶ 14-22): anchors L 1-5 / R 6-11; blocks L 1-6 head / R 6 tail
             # + 7-11: n.6 runs over the gutter (tando est dictum...). Gutter 1137.
    293: 10, # bon-ioan-c4-v7-14 owns ALL TEN (¶¶ 22-27, QUAESTIONES): anchors L 1-3 / R 4-10;
             # blocks L 1-6 / R 7-10. ¶ 28 (Dicit ad eum mulier etc., no heading) opens at the
             # foot of the RIGHT column with NO anchor: the next pericope inherits nothing. Gutter 920.
    294: 12, # bon-ioan-c4-v15-27 (¶¶ 28-33): anchors L 1-3 / R 4-12; blocks L 1-3 head / R 3 tail
             # + 4-12: n.3 runs over the gutter (tione manifeste est realis antithesis...). Gutter 1121.
    295: 12, # bon-ioan-c4-v15-27 (¶¶ 33-40): anchors L 1-8 / R 9-12; blocks L 1-4 head / R 4 tail
             # + 5-12: n.4 runs over the gutter (allegat Deut. 27, 12...). Gutter 910.
    296: 13, # bon-ioan-c4-v15-27 owns nn.1-12 (¶¶ 41-46, QUAESTIONES): anchors L 1-4 / R 5-12;
             # blocks L 1-9 head / R 9 tail + 10-13: n.9 runs over the gutter (interlinearis...).
             # n.13 is anchored in ¶ 47 (Reliquit ergo hydriam suam etc., no heading; Christi ad13
             # suscipiendum, RIGHT) and is PENDING for the next pericope (Vers. 28-42). Gutter 1125.
             # n.13 WRITTEN by bon-ioan-c4-v28-42 (re-derived: anchor R ~0.66, entry last in R block).
    297: 12, # bon-ioan-c4-v28-42 (¶¶ 47-55): anchors L 1-5 / R 6-12; blocks L 1-10 / R 11-12;
             # n.12 (Rupert/Card. Hugo) runs over the PAGE onto the head of p.298's LEFT block. Gutter 904.
    298: 11, # bon-ioan-c4-v28-42 (¶¶ 55-62): anchors L 1-6 / R 7-11; blocks L (p.297 n.12 tail) + 1-4
             # / R 5-11. Gutter 1116.
    299: 11, # bon-ioan-c4-v28-42 (¶¶ 62-68, QUAESTIONES): anchors L 1-5 / R 6-11; blocks L 1-6 / R 7-11.
             # Gutter 920 (~6 px skew).
    300: 10, # bon-ioan-c4-v28-42 owns nn.1-2 (¶ 68, Quaest. VI obj. 3 + Respondeo, closing ~0.28 L);
             # nn.3-10 anchor below the heading Quarta manifestatio, quae facta est Galilaeis. (¶ 69 ff.)
             # and are bon-ioan-c4-v43-54's (¶¶ 69-75): anchors L 3 / R 4-10; blocks L 1-6 / R 7-10.
             # Gutter 1117 for the region above, 1123 below.
    301: 16, # bon-ioan-c4-v43-54 (¶¶ 75-83): anchors L 1-8 / R 9-16; blocks L 1-6 / R 7-16. No runover.
    302: 13, # bon-ioan-c4-v43-54 (¶¶ 83-84, Moraliter + QUAESTIONES): anchors L 1-7 / R 8-13;
             # blocks L 1-10 / R 11-13. No runover.
    303: 11, # bon-ioan-c4-v43-54 owns nn.1-6 (¶¶ 84-86, Quaest. I ad 2 - III): anchors L 1-3 / R 4-6;
             # nn.7-11 anchor below CAPITULUM V. (~0.34) and are bon-ioan-c5-v1-9's (¶¶ 1-3):
             # anchors L 7-8 / R 9-11. Blocks L 1-4 / R 5-11. Gutter 909 above the heading and below it.
    304: 10, # bon-ioan-c5-v1-9 (¶¶ 4-13): anchors L 1-4 / R 5-10; blocks L 1-3 / R 4-10. No runover. Gutter 1124.
    305: 13, # bon-ioan-c5-v1-9 (¶¶ 13-16, Moraliter + QUAESTIONES): anchors L 1-9 / R 10-13;
             # blocks L 1-11 head / R 11 tail + 12-13 (n.11 runs over the gutter). Gutter 919.
    306: 12, # bon-ioan-c5-v1-9 owns nn.1-7 (¶¶ 16-18, Quaest. I close - IV), closing ~0.38 L;
             # nn.8-12 anchor in ¶ 19 ff. and are bon-ioan-c5-v10-18's (¶¶ 19-24): n.8 L, nn.9-12 R.
             # Anchors L 1-8 / R 9-12; blocks L 1-6 / R 7-12. Gutter 1110 above ¶ 19 and below it.
    307: 11, # bon-ioan-c5-v10-18 (¶¶ 24-31, QUAESTIONES): anchors L 1-6 / R 7-11; blocks L 1-5 / R 6-11.
             # No runover. Gutter 922.
    308: 12, # bon-ioan-c5-v10-18 owns nn.1-11 (¶¶ 31-34, Quaest. I - IV), closing ~0.56 R; n.12 anchors
             # in ¶ 35 (ibi, 5:24) and is PENDING for Cap. V's third pericope. Anchors L 1-6 / R 7-12;
             # blocks L 1-4 / R 5-12. No runover. Gutter 1112 for the region above ¶ 35.
             # n.12 now owned by bon-ioan-c5-v19-23 (¶ 35 ibi, R; printed last in R block). Gutter 1116
             # for ¶ 35's region.
    309: 10, # bon-ioan-c5-v19-23 (¶¶ 35-43): anchors L 1-4 / R 5-10; blocks L 1-6 / R 7-10. No runover.
             # Gutter 900.
    310: 9,  # bon-ioan-c5-v19-23 (¶¶ 43-45, Quaest. I - III): anchors L 1-3 / R 4-9; blocks L 1-8 head /
             # R 8 tail + 9 (n.8 runs over the gutter). Gutter 1147.
    311: 11, # bon-ioan-c5-v19-23 owns nn.1-4 (¶ 46, Quaest. IV), closing ~0.22 L; nn.5-11 anchor in ¶ 47 ff.
             # (ibi, 5:24 ff.) and are PENDING for Cap. V's fourth pericope. Blocks L 1-6 / R 7-11 (glance).
             # Gutter 889 for ¶ 46's region.
             # nn.5-11 now owned by bon-ioan-c5-v24-30 (¶¶ 47-50, from ~0.36 L): anchors L 5-6 / R 7-11;
             # blocks L 1-6 / R 7-11 (re-derived). No runover. Gutter 891 for ¶ 47's region.
    312: 12, # bon-ioan-c5-v24-30 (¶¶ 50-55): anchors L 1-5 / R 6-12; blocks L 1-7 / R 8-12. No runover.
             # Gutter 1141 (rule inks 17 px; windows fork 1121/1141).
    313: 18, # bon-ioan-c5-v24-30 owns nn.1-16 (¶¶ 55-58, Quaest. I - IV), closing ~0.47 R; nn.17-18
             # anchor in ¶ 59 (ibi, 5:40 and 5:33) and are PENDING for Cap. V's fifth pericope.
             # Anchors L 1-7 / R 8-18; blocks L 1-9 / R 10-18. No runover. Gutter 902.
             # nn.17-18 now owned by bon-ioan-c5-v31-39 (¶ 59, from ~0.47 R): both anchor R and print
             # side by side on the R block's last line (re-derived). No runover. Gutter 903 for ¶ 59's region.
    314: 10, # bon-ioan-c5-v31-39 (¶¶ (Vers. 31)-65): anchors L 1-5 / R 6-10; blocks L 1-6 / R 7-10.
             # No runover. Gutter 1129 (windows fork 1122/30 px vs 1128-1131/46-49 px; column edges 1105/1154).
    315: 6,  # bon-ioan-c5-v31-39 (¶¶ 65-67): anchors L 1-2 / R 3-6; blocks L 1-3 / R 4-6; n.6 carries the
             # full-measure schema *Testimonia Christo exhibita*. No runover. Gutter 902.
    316: 13, # bon-ioan-c5-v31-39 owns nn.1-12 (Quaest. I - IV, ¶¶ 68-71), closing ~0.80 R; n.13 anchors in
             # ¶ 72 (*certitudo*, 5:40) and is PENDING for Cap. V's sixth pericope.
             # Anchors L 1-6 / R 7-13; blocks L 1-8 / R 9-13. No runover. Gutter 1135.
             # n.13 now owned by bon-ioan-c5-v40-47 (¶ 72, *certitudo*, low in R): anchors R, prints last
             # in the R block (re-derived; numeral worn, sequence-settled). No runover. Gutter 1138-1140
             # for ¶ 72's region.
    317: 12, # bon-ioan-c5-v40-47 (¶¶ 72-80): anchors L 1-6 / R 7-12; blocks L 1-7 / R 8-12 (n.7
             # anchors R, prints L). No runover. Gutter 913.
    318: 15, # bon-ioan-c5-v40-47 owns nn.1-9 (Quaest. I - III, ¶¶ 80-82), closing ~0.31 R above the
             # full-measure `Capitulum VI.` heading; nn.10-15 anchor in Cap. VI ¶¶ 1-3 and are PENDING
             # for Cap. VI's first pericope. Anchors (Cap. V) L 1-4 / R 5-9; blocks L 1-7 / R 8-15.
             # No runover. Gutter 1135 for Cap. V's region (band 1110-1159, rule 1133-1137).
             # nn.10-15 now owned by bon-ioan-c6-v1-9 (Cap. VI ¶¶ 1-3, re-derived): anchors L 10-13
             # (*invisibilia*, *ibi*, *ibi*, *occasio*) / R 14-15 (*haec*, *primo*); all six print in the
             # R block below n.9. No runover. Gutter 1135 for Cap. VI's region below the heading too
             # (band 1111-1160, rule 1136-1138; one blown window 1049/224 px rejected).
    319: 11, # bon-ioan-c6-v1-9 (¶¶ 4-11): anchors L 1-5 / R 6-11; blocks L 1-7 head / R 7 tail + 8-11.
             # n.7 RUNS OVER THE GUTTER (L ends *Allegorice sic:*, R opens flush-left *Puer unus etc.,
             # ut infra n. 19 ... seq. n. 11.*). Gutter 891 (band 868-915, rule 889-893, 0 px spread).
    320: 14, # bon-ioan-c6-v1-9 owns nn.1-11 (¶ 11's close, Quaest. I - III, ¶¶ 12-14), closing ~0.42 R
             # on *Proba me, Domine, et tenta me.*; nn.12-14 anchor in ¶ 15 (*Dicit*, 6:10) and after and
             # are PENDING for Cap. VI's second pericope. Anchors L 1-6 / R 7-14; blocks L 1-7 / R 8-14
             # (n.7 anchors R, prints L). No runover. Gutter 1120 (band 1099-1141, rule 1114-1125).
             # nn.12-14 now owned by bon-ioan-c6-v10-13 (¶ 15, re-derived): anchors all R (*Dicit*,
             # *quarto*, *quarto*); all three print in the R block after n.11. No runover. Gutter 1126
             # for ¶ 15's region (rows 0.57-0.73; band 1101-1151, rule 1125-1127).
    321: 13, # bon-ioan-c6-v10-13 (¶¶ 16-20): anchors L 1-5 / R 6-13; blocks L 1-7 / R 8-13 (nn.6-7
             # anchor R, print L). No runover. Gutter 917 (band 895-939, rule 913-923; a 936/4 px fork
             # rejected).
    322: 12, # bon-ioan-c6-v10-13 owns nn.1-8 (Quaest. I's tail - IV, ¶¶ 20-23), closing ~0.09 R on
             # *fructum multum.*; nn.9-12 anchor in ¶ 24 (*Illi autem*, 6:14) and after and are PENDING
             # for Cap. VI's third pericope. Anchors L 1-7 / R 8-12; blocks L 1-6 (n.2 run in on n.1's
             # line) / R 7-12 (n.7 anchors L, prints R). No runover. Gutter 1143 (band 1122-1164,
             # rule 1138-1149).
             # nn.9-12 now owned by bon-ioan-c6-v14-21 (¶¶ 24-25, re-derived): anchors all R (*autem*,
             # *septimo*, *erant*, *octavo*); all four print in the R block after n.8; n.12 closes on
             # *separaverat etc.* -- no runover. Gutter 1143 for ¶ 24's region too (rows 0.09-0.70;
             # band 1122-1164, rule 1138-1149; rows 0.09-0.30 alone give 1140 on a 48 px band).
    323: 14, # bon-ioan-c6-v14-21 (¶¶ 26-33): anchors L 1-5 / R 6-14; blocks L 1-7 / R 8-14 (nn.6-7
             # anchor R, print L). No runover. Gutter 906 (band 883-929, rule 903-909, 0 px spread).
    324: 9,  # bon-ioan-c6-v14-21 owns nn.1-6 (Quaest. I's tail - IV, ¶¶ 33-36), closing ~0.41 R on
             # *ostendit eis.* above the heading *Secundo, manifestat se conservatorem spirituum.*;
             # nn.7-9 anchor in ¶ 37 (*Altera die*, 6:22) and are PENDING for Cap. VI's fourth pericope.
             # Anchors L 1-3 / R 4-9; blocks L 1-5 head (nn.2-3 set on one line) / R 5 tail + 6-9.
             # n.5 RUNS OVER THE GUTTER (L ends *de dote impas-*, R opens flush-left *sibilitatis dicta
             # sunt ...*). Gutter 1140 (band 1116-1164, rule 1138-1143, 1 px spread).
             # nn.7-9 now owned by bon-ioan-c6-v22-33 (¶ 37, under the heading, re-derived): anchors
             # all R (*conservatorem*, *excitetur*, *ibi*); all three print in the R block after n.6;
             # n.9 closes on *Vers. 34.* -- no runover. Gutter 1140 below the heading too (rows
             # 0.45-0.70; band 1117-1164, rule 1139-1144, 2 px spread).
    325: 15, # bon-ioan-c6-v22-33 (¶¶ 38-43): anchors L 1-7 / R 8-15; blocks L 1-7 / R 8-15. No
             # runover. Gutter 913 (rows 0.05-0.40 912, band 888-936; rows 0.40-0.72 915, band 894-937).
             # n.15's *Exod 13. 9.* is set in a heavier face with a flat-topped 3 (raw 15) -- settled
             # 13 by target (the body's *Exodi decimo tertio*, Exod. 13:9).
    326: 14, # bon-ioan-c6-v22-33 (¶¶ 44-51): anchors L 1-6 / R 7-14; blocks L 1-8 head / R 8 tail +
             # 9-14 (nn.7-8 anchor R, print L). n.8 RUNS OVER THE GUTTER (L ends Augustine's
             # *nondum enim poteratis, sed*, R opens flush-left *nec adhuc quidem potestis ...*).
             # Gutter 1135 (1133 above / 1138 below 0.40; skew 8 px, one split suffices).
    327: 15, # bon-ioan-c6-v22-33 owns nn.1-10 (Quaest. II's tail - IV, ¶¶ 51-53), closing ~0.07 R on
             # *veritatem apertam.*; nn.11-15 anchor in ¶ 54 (*Dixerunt ergo ad eum*, 6:34, headless)
             # and after and are PENDING for Cap. VI's fifth pericope. Anchors L 1-9 / R 10-15; blocks
             # L 1-7 / R 8-15 (nn.8-9 anchor L, print R). No runover in. Gutter 913 (band 892-936,
             # rule 910-919, 1 px spread). bon-ioan-c6-v34-40 owns nn.11-15 (¶¶ 54-56: *ibi* x2,
             # *quarto* x2, *aeternum*), all anchored R and printed in the R block after n.10; nn.12-13 on
             # one line. Digits settled by target (6:52, 6:41, John 4:15, Ecclus. 4:12, Matt. 11:28,
             # John 4:13-14). PAGE COMPLETE. Gutter 913 for ¶ 54's region too (rows 0.10-0.60).
    328: 11, # bon-ioan-c6-v34-40 (¶¶ 56-62): anchors L 1-5 / R 6-11; blocks L 1-7 / R 8-11 (nn.6-7
             # anchor R, print L). No runover. n.7's *I. Cor. 1, 19.* flag-topped 1, by target.
             # Gutter 1150 (band 1126-1173, rule 1147-1153; skew 4 px).
    329: 12, # bon-ioan-c6-v34-40 owns nn.1-7 (Quaest. I-III, ¶¶ 62-64), closing ~0.67 L on *sed ipsi
             # se.*; nn.8-12 anchor in ¶ 65 (*Murmurabant ergo Iudaei*, 6:41, headless) and after and are
             # PENDING for Cap. VI's sixth pericope (n.8 L, nn.9-12 R). Blocks L 1-4 / R 5-12 (nn.5-7
             # anchor L, print R). No runover. Gutter 905 for the L column (band 881-928, rule 902-908).
             # bon-ioan-c6-v41-52 owns nn.8-12 (¶¶ 65-67: *supra* L; *Chrysostomus*, *Nonne hic est*,
             # *quarto*, *ad invicem* R), all printed in the R block after n.7. Digits settled by target
             # (6:34, Chrysostom hom. 46 on 6:41, Num. 14:27, Luke 3:23, Matt. 13:55, John 4:44, Wis.
             # 1:11, I Cor. 10:10); n.11's *Cfr. ibid. n. 83.* certain at 6x (the fitting c4 target is
             # n. 84, Quaest. I; as printed, for the resolver job). PAGE COMPLETE. Gutter 905 for the R
             # column's region too (rows 0.68-0.85, band 880-930).
    330: 11, # bon-ioan-c6-v41-52 (¶¶ 68-77): anchors L 1-6 / R 7-11; blocks L 1-6 / R 7-11. No
             # runover. n.11 *Bernard., de Diligendo Deo, c. 11. n. 31.* flag-topped 1s at 4x.
             # Gutter 1157 (band 1135-1177, rule 1151-1163, 2 px spread). Verso; gutter side R.
    331: 11, # bon-ioan-c6-v41-52 (¶¶ 77-79): anchors L 1-5 / R 6-11; blocks L 1-6 head / R 6 tail +
             # 7-11. n.6 RUNS OVER THE GUTTER (L ends *Ex hoc loco il-*, R opens flush-left
             # *lustratur doctrina ...*). Gutter 908 (band 886-931, rule 904-911, 2 px spread).
    332: 12, # bon-ioan-c6-v41-52 owns nn.1-4 (Quaest. III's tail - IV, ¶¶ 79-80), closing ~0.32 L on
             # *Et sic auctoritas valet ad propositum.*; nn.5-12 anchor in ¶ 81 (*Et panis, quem ego
             # dabo*, 6:52b, headless; marginale *Secundo, de caelesti pane sec. humanam naturam
             # tria*) and after and are PENDING for Cap. VI's seventh pericope. Anchors L 1-4; blocks
             # L 1-3 / R 4-12 (n.4 anchors L, prints R). No runover. Gutter 1153 (band 1132-1174).
             # nn.5-12 NOW OWNED by bon-ioan-c6-v53-59 (¶¶ 81-83): anchors L 5-7 (*ibi*, *sexto*,
             # *tertio*, ¶ 81) / R 8-12 (*ibi* ¶ 82, *secundo*, *supra*, *Chrysostomus*, *Psalmo*), all
             # printed in the R block after n.4; nn.9-10 on one line. Digits settled by target (6:53/60,
             # Matt. 6:11, I Cor. 10:16, Lam. 3:30, Isa. 50:6, Eph. 5:2, 6:54, II Tim. 2:24, John 3:4,
             # Chrys. hom. 46, Ps. 118:107, Aug. tr. 26 n. 13). PAGE COMPLETE. Gutter 1155 for rows
             # 0.33-0.78 (band 1133-1178).
    333: 13, # bon-ioan-c6-v53-59 (¶¶ 83-88): anchors L 1-6 / R 7-13; blocks L 1-8 / R 9-13 (nn.7-8
             # anchor R, print L). No runover. Gutter 912 (band 890-934, rule 906-917). Recto; gutter
             # side L (glosses clipped: [M]aior et mi[no]r rationis.).
    334: 11, # bon-ioan-c6-v53-59 (Quaest. I-III, ¶¶ 89-92): anchors L 1-5 / R 6-11; blocks L 1-8
             # head / R 8 tail + 9-11. n.8 RUNS OVER THE GUTTER (L ends *...in Ioanne intelligitur*, R
             # opens flush-left *de manducatione spirituali...*). n.8 *ubi ad 1.* (raw I) settled at 5x
             # against *q. 1* on the same line and by target (IV d12 p2 a2 q1, reply 1 = John 6).
             # Gutter 1142 (band 1119-1165).
    335: 11, # bon-ioan-c6-v53-59 (¶¶ 92-94): anchors L 1-5 / R 6-11; blocks L 1-5 / R 6-11. No
             # runover. ¶ 95 (*Haec dixit in Synagoga*, 6:60) opens at ~0.92 R, its two lines unanchored.
             # PAGE COMPLETE. Gutter 903 (band 880-927, rule 901-908).
    336: 11, # bon-ioan-c6-v60-72 (¶¶ 95-100): anchors L 1-5 / R 6-11; blocks L 1-6 head / R 6 tail +
             # 7-11. n.6 RUNS OVER THE GUTTER (L ends *...de Con-*, R opens flush-left *secrat. d. 2;*).
             # Register opens numbered (p. 335 forwards nothing). Gutter 1133 (band 1110-1156).
    337: 12, # bon-ioan-c6-v60-72 (¶¶ 101-109): anchors L 1-7 / R 8-12; blocks L 1-6 / R 7-12. No
             # runover. Recto, gutter L (glosses clipped: [Q]uintum.). Gutter 894 (band 871-917).
    338: 10, # bon-ioan-c6-v60-72 owns nn.1-8 (¶¶ 109-112, Quaest. II-V): anchors L 1-4 / R 5-8;
             # blocks L 1-5 head / R 5 tail + 6-10. n.5 RUNS OVER THE GUTTER (L ends *...et unus ex
             # vobis*, R opens flush-left *diabolus est?*). Full-measure `Capitulum VII.` mid-leaf at
             # ~0.53; nn.9-10 anchor in Cap. VII's ¶ 1 (*haec*9, *ibi*10) -- PENDING for Capitulum
             # VII's first pericope. Gutter 1140 above the heading, 1147 below (band 1123-1172).
             # nn.9-10 PICKED UP by bon-ioan-c7-v1-13 (*haec*9 L, *ibi*10 R; printed at the foot of
             # the R block below n.8). PAGE COMPLETE.
    339: 4,  # bon-ioan-c7-v1-13 (¶¶ 1-2): anchors L 1-3 / R 4. n.1 is a FULL-MEASURE note carrying the
             # schema *Verbum Dei fructum habet in comparatione* (four groups x three), rendered whole as
             # a nested outline (the p. 315 n.6 precedent). Below it nn.2-3 share one line (L), n.4
             # opens L and RUNS OVER THE GUTTER (L ends *...hic autem Sce-*, R opens flush-left
             # *nopegiae meminit*). Gutter 907 body / 911 footer.
    340: 12, # bon-ioan-c7-v1-13 (¶¶ 2-8): anchors L 1-6 / R 7-12; blocks L 1-4 head / R 4 tail + 5-12.
             # n.4 RUNS OVER THE GUTTER (L ends *...huiusmodi co-*, R opens flush-left *gnationes
             # fratres appellat*). Verso, gutter R (gloss clipped: *Duplex ex[cu]satio.*). Gutter 1154
             # (band 1130-1178, rule 1152-1155).
    341: 11, # bon-ioan-c7-v1-13 (¶¶ 8-16, Quaest. I-II): anchors L 1-6 / R 7-11; blocks L 1-4 / R 5-11.
             # No runover. Gutter 897 (band 874-921, rule 894-900).
    342: 13, # bon-ioan-c7-v1-13 owns nn.1-9 (¶¶ 16-18, Quaest. II-IV): anchors L 1-8 / R 9; blocks
             # L 1-4 / R 5-13. No runover. ¶ 19 (*Iam*10 *die festo mediante*, 7:14) opens at ~0.17 R
             # with NO heading; nn.10-13 anchor in ¶¶ 19-21 -- PENDING for bon-ioan-c7-v14-18.
             # n.9 *c. 2. n. 17.* (1-vs-4) settled by target (c. 2 ¶ 17 = Quaest. IV on 2:4).
             # Gutter 1137 (band 1114-1161, rule 1136-1140).
             # nn.10-13 PICKED UP by bon-ioan-c7-v14-18 (*Iam*10, *Glossa*11, *Augustinus*12,
             # *trigesimo*13, all R; printed in the R block after n.9). PAGE COMPLETE.
    343: 8,  # bon-ioan-c7-v14-18 (¶¶ 21-24): anchors L 1-3 / R 4-8. Upper register L 1-3 / R 4-6;
             # n.6 opens at the foot of R and continues FULL MEASURE as the schema *commendabilis
             # comparate* (ad discipulum x4 / ad Magistrum x4), rendered whole as a nested outline.
             # Lower register: n.7 L, n.8 opens L and RUNS OVER THE GUTTER (L ends *...quod
             # mirabiliter*, R opens flush-left *sit locutus*). Recto, gutter L. Gutter 888 body.
    344: 15, # bon-ioan-c7-v14-18 (¶¶ 25-26, Quaest. II-III): anchors L 1-8 / R 9-15; blocks L 1-9 /
             # R 10-15. No runover. The heading *Pars secunda agit de doctrinae communicatione
             # dupliciter.* and ¶ 27 (two lines, unanchored) stand at ~0.68 R: the leaf forwards
             # NOTHING. Gutter 1145 (band 1123-1168, rule 1142-1150).
             # Re-derived by bon-ioan-c7-v19-24: forwards nothing (body-only share).
    345: 15, # bon-ioan-c7-v19-24 (¶¶ 27-32): anchors L 1-8 / R 9-15; blocks L 1-7 / R 8-15
             # (n.8 anchors L, prints R). No runover. Recto, gutter L. Gutter 885 (band 861-909,
             # rule 883-886).
    346: 12, # bon-ioan-c7-v19-24 owns nn.1-9 (¶¶ 33-35, Quaest. I-III): anchors L 1-6 / R 7-9;
             # blocks L 1-7 / R 8-12 (n.7 anchors R, prints L). No runover. Quaest. III closes at
             # ~0.37 R on *docet castitatem*9; ¶ 36 *Dicebant ergo* (headless) follows.
             # nn.10-12 PENDING for bon-ioan-c7-v25-31 (*interficere*10 ¶ 36, *quoniam*11 ¶ 37,
             # *primo*12 ¶ 38, all R). Gutter 1149 (band 1125-1173, rule 1148-1151).
             # Re-derived by bon-ioan-c7-v25-31: nn.10-12 anchor R (¶¶ 36-38) and print last in
             # the R block, as handed off; digits settled by target (Prov. 1:16; John 1:45;
             # Isa. 53:8; Wis. 18:14). Now complete.
    347: 12, # bon-ioan-c7-v25-31 (¶¶ 38-43): anchors L 1-5 / R 6-12; blocks L 1-6 / R 7-12
             # (n.6 anchors R, prints L). No runover. Recto, gutter L. Gutter 886 (band 864-908,
             # rule 880-890, the inked-rule case). Plate digits against the raw: n.2 Psalm. 115
             # (raw 113), n.3 8, 55 (raw 53).
    348: 16, # bon-ioan-c7-v25-31 owns nn.1-7 (¶¶ 43-46, Quaest. I-IV, all anchors L);
             # blocks L 1-6 / R 7-16 (n.7 anchors L, prints R). No runover. Quaest. IV closes at
             # ~0.47 L on *...dicitur Ioannis octavo.*; ¶ 47 *Audierunt autem*8 (headless) follows.
             # nn.8-16 PENDING for bon-ioan-c7-v32-39. Gutter 1160 (band 1136-1184, rule 1158-1161).
             # Re-derived by bon-ioan-c7-v32-39: n.8 *autem*8, n.9 *ibi*9, n.10 *dubitantium*10 L
             # (¶ 47); nn.11-16 R (¶¶ 47-49); all print in the R block after n.7, as handed off.
             # Gutter 1158 in ¶ 47's region (rows 0.49-0.66). Now complete.
    349: 10, # bon-ioan-c7-v32-39 (¶¶ 49-54): anchors L 1-5 / R 6-10; blocks L 1-8 / R 8-10.
             # n.8 RUNS OVER THE GUTTER (L ends *...sicut dicit*, R opens flush-left *Scriptura?*).
             # Recto, gutter L. Gutter 888 (band 865-911, rule 885-891). Plate digits against the
             # raw: n.6 homil. 51 (raw 31), n.8 Isai. 58 (raw 38).
    350: 12, # bon-ioan-c7-v32-39 owns nn.1-11 (¶¶ 55-57, Quaest. I-II): anchors L 1-6 / R 7-12;
             # blocks L 1-7 / R 7-12. n.7 (anchor R) opens at the foot of L and RUNS OVER THE GUTTER
             # (L ends *spiritu pur-*, R opens flush-left *gata vivit*). n.5 carries a braced schema.
             # Quaest. II closes at ~0.38 R on *in evidentia et abundantia*11; ¶ 58 *Ex illa autem*12
             # (headless) follows with (Vers. 40.) in the same column. n.12 (*Vulgata ergo.*)
             # written by bon-ioan-c7-v40-53 — page complete. Gutter 1158 (band 1136-1181, rule 1155-1163).
    351: 15, # bon-ioan-c7-v40-53 (¶¶ 59-67): anchors L 1-8 / R 9-15; blocks L 1-5 / R 6-15.
             # No runover. Recto, gutter L. Gutter 894 (band 874-915, rule 889-900). Plate digits:
             # n.1 Matth. 16, 13 (serif 1s read as 4 at 1.1x; target).
    352: 13, # bon-ioan-c7-v40-53 (¶¶ 67-74, Quaest. I-III): anchors L 1-5 / R 6-13; blocks L 1-7 /
             # R 7-13. n.7 (anchor R) opens at the foot of L and RUNS OVER THE GUTTER (L ends
             # *Glossa in-*, R opens flush-left *terlinearis:*). Verso, gutter R. Gutter 1153
             # (band 1130-1177). Plate digits against the raw: n.6 Orat. 4 (raw i.), n.9 alias 51 (raw 81).
    353: 6,  # bon-ioan-c7-v40-53 owns nn.1-4 (¶¶ 74-75, Quaest. III-IV): anchors L 1-2 / R 3-4;
             # upper block L 1-2 / R 3-4, then n.4's FULL-MEASURE schema (*Est iudicium laudandum*),
             # then a lower block L 5-6 head / R 6 tail. CAPITULUM VIII. (no subtitle) mid-leaf at
             # ~0.32; Cap. VIII ¶ 1 *occidere*5 (L), ¶ 2 *primo*6 (R). nn.5-6 written by
             # bon-ioan-c8-v1-11 — page complete (n.6 runs over the gutter: L ends *Quia mos*,
             # R opens flush-left *ei erat die docere*). Gutter 889 above the heading, 881 in ¶¶ 1-2.
    354: 13, # bon-ioan-c8-v1-11 (¶¶ 3-10 + the unnumbered *Iesus autem, inclinans se* paragraph):
             # anchors L 1-7 / R 8-13; blocks L 1-7 / R 8-13. No runover. Verso, gutter R.
             # Gutter 1157 (band 1134-1181, rule 1155-1160).
    355: 13, # bon-ioan-c8-v1-11 (¶¶ 10-13, Quaest. I): anchors L 1-6 / R 7-13; blocks L 1-10 /
             # R 11-13 (n.11 the long note on the pericope's authenticity). No runover. Recto,
             # gutter L. Gutter 885 (band 865-906, heavy 13 px rule). n.6 prints a stray
             # *[B Non est bonum,* (compositor's slip, transcribed as printed).
    356: 14, # bon-ioan-c8-v1-11 (¶¶ 14-15, Quaest. II-III): anchors L 1-9 / R 10-14; blocks
             # L 1-7 head / R 7 tail-14. n.7 RUNS OVER THE GUTTER (L ends *ad Irenaeum,*, R opens
             # flush-left *n. 13: Hoc autem dixit*). Verso, gutter R. Gutter 1147 (band 1124-1171).
    357: 9,  # bon-ioan-c8-v1-11 owns nn.1-6 (¶¶ 15-16, Quaest. III-IV): anchors L 1-6; blocks
             # L 1-6 head / R 6 tail + 7-9. n.6 RUNS OVER THE GUTTER (L ends *vade,*, R opens
             # flush-left *vive, ut vis etc.*). ¶ 17 *Iterum ergo locutus est eis Iesus*7 (headless)
             # opens the RIGHT column; nn.7-9 PENDING for bon-ioan-c8-v12-20, plus an UNNUMBERED
             # full-measure note *Sola ed. habet* (schema, *loquitur nobis Dominus*) beneath both
             # blocks, outside this count. Recto, gutter L. Gutter 901 (band 877-925).
             # nn.7-9 written by bon-ioan-c8-v12-20 — page complete. Re-derived: n.7 *Iesus*7,
             # n.8 *ibi*8 (the SECOND divisio member, *a servitute peccati, ibi: Dixit ergo eis
             # iterum Iesus* -- not the *gustabit* member as handed off), n.9 *nobilitatem*9, all
             # RIGHT. The unnumbered schema is carried as [^p357-nota] (closing-note label), not counted.
    358: 16, # bon-ioan-c8-v12-20 (¶¶ 18-25): anchors L 1-9 / R 10-16; blocks L 1-7 head / R 7
             # tail-16. n.7 RUNS OVER THE GUTTER (L ends *[v. 31.]: Si*, R opens flush-left *ego
             # testimonium perhibeo*). Verso, gutter R. Gutter 1147 (band 1126-1169, rule 1143-1154).
             # Plate digit against the raw: n.12 homil. 52 (raw 32).
    359: 9,  # bon-ioan-c8-v12-20 (¶¶ 25-27, Quaest. I): anchors L 1-4 / R 5-9; blocks L 1-5 /
             # R 6-9 (n.5 anchors R, prints L). No runover. Recto, gutter L. Gutter 912 (band 889-935).
    360: 14, # bon-ioan-c8-v12-20 owns nn.1-10 (¶¶ 27-29, Quaest. I-III): anchors L 1-9 / R 10;
             # blocks L 1-9 / R 10-14. No runover. Quaest. III closes at ~0.13 R on *...arbitrii
             # libertas.*; ¶ 30 *Dixit ergo iterum eis Iesus* (headless) follows; nn.11-14 are
             # bon-ioan-c8-v21-30's (¶¶ 30-32, all R: *ibi*11, *decimo tertio*12, *Dixerunt*13,
             # *Augustinus*14; n.14 completes on the leaf). Verso, gutter R. Gutter 1146 (band 1123-1169).
    361: 14, # bon-ioan-c8-v21-30 (¶¶ 32-38): anchors L 1-6 / R 7-14; blocks L 1-12 head / R 12
             # tail-14. n.12 RUNS OVER THE GUTTER (L ends *alii codd.* above the signature line
             # *S. Bonav. -- Tom. VI.*, R opens flush-left *et Gorranus iudicando*). n.6 prints *hoe*
             # (wrong sort for *hoc*). Recto, gutter L. Gutter 899 (band 877-922, rule 895-903).
    362: 12, # bon-ioan-c8-v21-30 (¶¶ 38-44, Quaest. I-IV): anchors L 1-6 / R 7-12; blocks L 1-10
             # head / R 10 tail-12. n.10 RUNS OVER THE GUTTER (L ends *De quibusdam quae-*, R opens
             # *ramus:*). Plate digit against the raw: n.3 II. Paralip. 12, 5 (raw 3). Verso, gutter R.
             # Gutter 1159 (band 1137-1182, rule 1155-1165).
    363: 11, # bon-ioan-c8-v21-30 owns nn.1-2 (¶ 44 Quaest. IV, head of L): n.1 *salutem*1, n.2
             # *sapientiae*2; n.2 RUNS OVER THE GUTTER (L ends *de derelictione tertia et*, R opens
             # *quarta, quae est iracundiae*) and its text introduces the full-measure schema *Et nota,
             # quod ... est derelictio* (four members) set beneath both blocks -- part of n.2, not
             # counted separately. ¶ 45 *Dicebat ergo Iesus etc.* (headless) follows at ~0.08 L;
             # nn.3-11 are bon-ioan-c8-v31-36's (¶¶ 45-49): anchors L 3-6 (*ibi*3, *ei*4, *quinto*5,
             # *vos*6) / R 7-11 (*octavo*7, *ita*8, *quarto*9, *infra*10, *Qui*11); lower blocks L 3-7
             # head / R 7 tail-11. n.7 RUNS OVER THE GUTTER (L ends *in animae et*, R opens *corporis
             # felici unione*). Recto, gutter L. Gutter 903 (band 879-927).
    364: 12, # bon-ioan-c8-v31-36 (¶¶ 49-53, Quaest. I-II): anchors L 1-6 / R 7-12; blocks L 1-4 /
             # R 5-12 (nn.5-6 anchor L, print R). No runover. n.5 prints *Duo seqq. < >ci sunt* -- a
             # compositor's blank for *lo* (clean paper). Verso, gutter R. Gutter 1164 (band 1141-1188,
             # the rule walking 1158 -> 1167 down the leaf).
    365: 9,  # bon-ioan-c8-v31-36 owns nn.1-5 (¶ 53 Quaest. II, head of L, all L anchors: *primo*1,
             # *primo*2, *octavo*3, *octavo*4, *liberae*5); blocks L 1-3 / R 4-5; n.5 (*Sola ed. hoc loco
             # habet verba et schema, quae sequuntur:*) introduces the full-measure schema *Nota quoad
             # ... [S]ermo Dei est efficax* (13 members) set beneath both blocks -- part of n.5, not
             # counted separately. ¶ 54 *Scio, quia filii Abrahae estis* (headless) follows at ~0.37 L;
             # nn.6-9 are bon-ioan-c8-v37-50's (¶¶ 54-55): anchors L 6 (*quia*6) / R 7-9 (*primo*7,
             # *primo*8, *hoc*9); lower blocks L 6-8 head / R 8 tail-9. n.8 RUNS OVER THE GUTTER (L ends
             # *C E N alle-*, R opens *gant Eph. 5, 1*). Recto, gutter L. Gutter 899 (band 875-923).
    366: 13, # bon-ioan-c8-v37-50 (¶¶ 55-61): anchors L 1-6 / R 7-13; blocks L 1-7 / R 8-13 (n.7
             # anchors R, prints L); n.12 set at the right of n.11's last line. No runover. Verso,
             # gutter R. Gutter 1150 (band 1127-1174).
    367: 14, # bon-ioan-c8-v37-50 (¶¶ 61-67): anchors L 1-8 / R 9-14; blocks L 1-8 / R 9-14. No
             # runover. Recto, gutter L. Gutter 908 (band 884-932).
    368: 12, # bon-ioan-c8-v37-50 (¶¶ 68-72, Quaestiones I-V): anchors L 1-6 / R 7-12; blocks L 1-7
             # head / R 7 tail-12. n.7 RUNS OVER THE GUTTER (L ends *Dionys., de Div.*, R opens *Nom.
             # c. 4. § 19*). Verso, gutter R. Gutter 1145 (band 1123-1167).
    369: 12, # bon-ioan-c8-v37-50 owns nn.1-8 (¶¶ 72-74, Quaest. V-VII; anchors L 1-7 / R 8 at the
             # head of R); blocks L 1-7 head / R 7 tail-12. n.7 RUNS OVER THE GUTTER (L ends *sed etiam
             # textus*, R opens *originalis consensit*). ¶ 75 *Amen, amen dico vobis* (headless) follows
             # at ~0.11 R; nn.9-12 are bon-ioan-c8-v51-59's (¶¶ 75-76, all R: *ipsam*9, *gustabit*10,
             # *ultimo*11, *quarto*12); n.9 reads *supra n. 17.* (the hand-off's 47 corrected by target,
             # c8-v12-20 ¶ 17). Recto, gutter L. Gutter 895 (band 870-920).
    370: 14, # bon-ioan-c8-v51-59 (¶¶ 76-80): anchors L 1-6 / R 7-14; blocks L 1-10 / R 11-14 (nn.7-10
             # anchor R, print L). No runover. Verso, gutter R. Gutter 1165 (band 1141-1190).
    371: 12, # bon-ioan-c8-v51-59 (¶¶ 80-86, Quaestiones I-III from ¶ 84): anchors L 1-6 / R 7-12;
             # blocks L 1-5 head / R 5 tail-12. n.5 RUNS OVER THE GUTTER (L ends *Sed sustinere ista
             # aeter-*, R opens *nitatis verba*). Recto, gutter L. Gutter 903 (band 881-926).
    372: 12, # bon-ioan-c8-v51-59 owns nn.1-5 (¶¶ 86-88, Quaest. III-V; anchors L 1-2 / R 3-5), all
             # above the full-measure mid-leaf `Capitulum IX.` heading (~0.22). nn.6-12 are
             # bon-ioan-c9-v1-11's (¶¶ 1-3: *ibi*6, *ibi*7 L; *Threnorum primo*8, *Chrysostomus*9,
             # *supra quinto*10, *parentes eius*11, *supra secundo*12 R) — COMPLETE. Blocks L 1-9 head /
             # R 9 tail-12 (n.9 RUNS OVER THE GUTTER, logged by c9-v1-11). Verso, gutter R. Gutter 1155
             # above the heading (band 1131-1180), 1157 below (band 1133-1181).
    373: 12, # bon-ioan-c9-v1-11 (¶¶ 3-8): anchors L 1-4 / R 5-12; blocks L 1-8 / R 9-12, both open
             # numbered. No runover. Recto, gutter L. Gutter 908.
    374: 14, # bon-ioan-c9-v1-11 (¶¶ 9-14, Quaestiones from ¶ 14 at ~0.50 R): anchors L 1-5 / R 6-14;
             # blocks L 1-10 head / R 10 tail-14. n.10 RUNS OVER THE GUTTER (L ends *locutus esset,
             # sed*, R opens *et de eo tanquam*). Verso, gutter R. Gutter 1158.
    375: 15, # bon-ioan-c9-v1-11 (¶¶ 14-17, Quaest. I-IV): anchors L 1-9 / R 10-15; blocks L 1-8 head /
             # R 8 tail-15. n.8 RUNS OVER THE GUTTER (L ends *Cfr. tom. II.*, R opens *pag. 850*).
             # Recto, gutter L. Gutter 909.
    376: 8,  # bon-ioan-c9-v1-11 owns nn.1-4 (¶ 17, Quaest. IV's reply, anchors all L, above the heading
             # *In parte secunda describitur Pharisaeorum disceptatio.* at ~0.26 L); bon-ioan-c9-v12-34
             # owns nn.5-8 (¶¶ 18-20: n.5 L, nn.6-8 R). Register: L 1-3 head / R 3 tail-4 (n.3 RUNS
             # OVER THE GUTTER, c9-v1-11's), n.4's two schemata full measure, then L 5 head / R 5
             # tail-8 (n.5 RUNS OVER THE GUTTER, c9-v12-34's). Verso, gutter R. Gutter 1155.
    377: 13, # bon-ioan-c9-v12-34 (¶¶ 20-26): anchors L 1-7 / R 8-13; blocks L 1-7 / R 8-13, both open
             # numbered, no runover. Recto, gutter L. Gutter 896.
    378: 11, # bon-ioan-c9-v12-34 (¶¶ 26-33): anchors L 1-4 / R 5-11; blocks L 1-8 / R 9-11, no runover.
             # Verso, gutter R. Gutter 1160.
    379: 15, # bon-ioan-c9-v12-34 (¶¶ 33-42, Quaestiones from ¶ 41 at ~0.43 R): anchors L 1-9 / R 10-15;
             # blocks L 1-10 head / R 10 tail-15. n.10 RUNS OVER THE GUTTER (L ends *topicis, pro*,
             # R opens *loco ab antecedentibus*). Recto, gutter L. Gutter 905.
    380: 12, # bon-ioan-c9-v12-34 owns nn.1-8 (¶¶ 42-45, Quaest. II-V, anchors all L); the RIGHT column
             # opens under *In tertia parte describitur spiritualis caeci illuminatio.* (¶ 46, Vers.
             # 35-41) and anchors nn.9-12 — bon-ioan-c9-v35-41's (¶¶ 46-48, all R). Blocks L 1-5 /
             # R 6-12, no runover. Verso, gutter R. Gutter 1167.
    381: 14, # bon-ioan-c9-v35-41 (¶¶ 48-54, Quaestiones from ¶ 53 at ~0.17 R): anchors L 1-6 / R 7-14;
             # blocks L 1-6 / R 7-14, both open numbered, no runover. Recto, gutter L. Gutter 907.
    382: 12, # bon-ioan-c9-v35-41 owns nn.1-9 (¶¶ 54-55, Quaest. II tail-III: L 1-4 / R 5-9, closing
             # at ~0.42 R on *ita dicit Augustinus*); CAPITULUM X opens full measure at ~0.45 and
             # anchors nn.10-12 — bon-ioan-c10-v1-10's (¶ 1 L *supra*; ¶ 1 tail R *ibi*; *Describit
             # igitur* R *veri*), all three printed in the R block, each opening numbered. Blocks L 1-6
             # head / R 6 tail-12: n.6 RUNS OVER THE GUTTER (L ends *variata in-*, R opens
             # *terpunctione*), c9-v35-41's. Verso, gutter R. Gutter 1129 (above the heading), 1130
             # (Cap. X rows).
    383: 7,  # bon-ioan-c10-v1-10 (¶¶ 2-4): anchors L 1-3 / R 4-7. Blocks L 1-2 head / R 2 tail-4,
             # then n.5 FULL MEASURE (the edition's schema *Nota vero, quod … non ingreditur per
             # ostium*), then L 6 head / R 6 tail-7. n.2 and n.6 RUN OVER THE GUTTER. Recto, gutter L.
             # Gutter 905.
    384: 14, # bon-ioan-c10-v1-10 (¶¶ 4-8): anchors L 1-6 / R 7-14; blocks L 1-11 / R 12-14. n.14
             # RUNS OVER THE PAGE onto the head of p. 385's LEFT block (*et parabolas composuerit*).
             # Verso, gutter R. Gutter 1147.
    385: 13, # bon-ioan-c10-v1-10 (¶¶ 8-12; *Pars secunda exponit parabolam et applicat ad Christum.*
             # at the head of L): anchors L 1-6 / R 7-13. L block opens UNNUMBERED (p. 384 n.14's
             # tail), then 1-10 head / R 10 tail-13: n.10 RUNS OVER THE GUTTER. Recto, gutter L.
             # Gutter 891.
    386: 10, # bon-ioan-c10-v1-10 owns nn.1-7 (¶ 12 tail, Quaestiones ¶¶ 13-15, all anchors L; closing
             # at ~0.11 R on *usque ad vesperam »*); ¶ 16 *Ego sum pastor bonus* (Vers. 11-21) opens
             # HEADLESS at ~0.12 R and anchors nn.8-10 — PENDING for the next pericope. Blocks
             # L 1-7 head / R 7 tail-10: n.7 RUNS OVER THE GUTTER (L ends *exire autem de*, R opens
             # *Ecclesia*), c10-v1-10's. Verso, gutter R. Gutter 1149.
             # nn.8-10 COMPLETED by bon-ioan-c10-v11-21 (¶¶ 16-17: *decimo quinto*, *Gregorius*,
             # *Gregorius*, all R; each opens numbered in the R block, no runover).
    387: 9,  # bon-ioan-c10-v11-21 (¶¶ 17-21): anchors L 1-3 / R 4-9. Blocks L 1-3 head / R 3 tail-5,
             # then the edition's full-measure schema in n.5 (*Et nota, quod* + vertical *bonitas
             # pastoris consistit*), then L 6-7 head / R 7 tail-9. n.3 and n.7 RUN OVER THE GUTTER.
             # Recto, gutter L. Gutter 908.
    388: 16, # bon-ioan-c10-v11-21 (¶¶ 21-28, Quaestiones heading in R): anchors L 1-7 / R 8-16;
             # blocks L 1-10 / R 11-16 (the L block overruns the anchor division by three). Verso,
             # gutter R. Gutter 1167.
    389: 12, # bon-ioan-c10-v11-21 (¶¶ 28-32): anchors L 1-7 / R 8-12; blocks L 1-8 / R 9-12. No
             # runover. Recto, gutter L. Gutter 907.
    390: 14, # bon-ioan-c10-v11-21 owns nn.1-2 (Quaest. VI's close, top of L: *ibi*, *exteriori*);
             # ¶ 33 *Facta sunt encaenia* (Vers. 22-42) opens HEADLESS at ~0.10 L and anchors
             # nn.3-14 — PENDING for the next pericope. Verso, gutter R. Gutter 1158.
             # nn.3-14 COMPLETED by bon-ioan-c10-v22-42 (¶¶ 33-37): anchors L 3-8 / R 9-14;
             # blocks L 1-6 head / R 6 tail-14: n.6 RUNS OVER THE GUTTER (L ends *quo Salomon
             # novum*, R opens *templum dedicavit*).
    391: 12, # bon-ioan-c10-v22-42 (¶¶ 38-43): anchors L 1-7 / R 8-12; blocks L 1-7 head / R 7
             # tail-12: n.7 RUNS OVER THE GUTTER (L ends *Et brachium Domini*, R opens *cui
             # revelatum est*). Recto, gutter L. Gutter 897.
    392: 13, # bon-ioan-c10-v22-42 (¶¶ 44-51): anchors L 1-6 / R 7-13; blocks L 1-6 / R 7-13
             # (block and anchor splits coincide). No runover. Verso, gutter R. Gutter 1159.
    393: 13, # bon-ioan-c10-v22-42 (¶¶ 52-56, QUAESTIONES heading in L): anchors L 1-6 / R 7-13;
             # blocks L 1-7 head / R 7 tail-13: n.7 RUNS OVER THE GUTTER (L ends *liberum*, R
             # opens *arbitrium non mutetur*); n.13 RUNS OVER THE PAGE (R ends *Notamus, quod*;
             # its tail opens p.394's LEFT block unnumbered, *Gregor. (I. Homil. in Ezech.*).
             # Recto, gutter L. Gutter 898.
    394: 13, # bon-ioan-c10-v22-42 owns nn.1-7 (Quaest. III's close and Quaest. IV, ¶¶ 56-57,
             # closing at ~0.33 R on *nec eius discipulus.*; anchors L 1-3 / R 4-7) and the
             # unnumbered tail of p.393 n.13 heading the L block; then the full-measure
             # `Capitulum XI.` (~0.35) and Cap. XI ¶ 1 ff. anchor nn.8-13 — bon-ioan-c11-v1-6's,
             # COMPLETED there (anchors L 8-11: *reparatorem*, *ibi*, *ibi*, *ibi*; R 12-13:
             # *dilatio*, *venire*; all printed in the R block, none runs over). Blocks
             # L (p.393 n.13 tail) 1-6 / R 7-13. Verso, gutter R. Gutter 1171 (Cap. X region,
             # rows 0.06-0.32); 1172 (Cap. XI region, rows 0.38-0.72, band 1148-1196).
    395: 13, # bon-ioan-c11-v1-6 (¶¶ 3-9): anchors L 1-4 / R 5-13; blocks L 1-6 head / R 6
             # tail-13 (n.6 RUNS OVER THE GUTTER, *omit-* / *tuntur*). Recto, gutter L. Gutter 896.
    396: 14, # bon-ioan-c11-v1-6 (¶¶ 9-13, QUAESTIONES heading in R): anchors L 1-8 / R 9-14;
             # blocks L 1-13 head / R 13 tail-14 (n.13 RUNS OVER THE GUTTER, *ut intres* /
             # *sub tectum meum*). Verso, gutter R. Gutter 1168.
    397: 9,  # bon-ioan-c11-v1-6 (¶¶ 13-16, closing at ~0.39 R on *quia non est ibi vis.*):
             # anchors L 1-5 / R 6-9; blocks L 1-8 head / R 8 tail-9 (n.8 RUNS OVER THE
             # GUTTER, *haec* / *vero et honesta*). p.398 opens ¶ 17 headless; nothing forwarded.
             # Recto, gutter L. Gutter 891.
    398: 17, # bon-ioan-c11-v7-32 (¶¶ 17-24, opens HEADLESS at the head of L): anchors L 1-7 / R 8-17;
             # blocks L 1-7 / R 8-17, no runover. Verso, gutter R. Gutter 1166 (band 1149-1184, the
             # inked rule 1163-1175 inside it).
    399: 15, # bon-ioan-c11-v7-32 (¶¶ 25-30): anchors L 1-7 / R 8-15; blocks L 1-5 head / R 5 tail-15
             # head (n.5 RUNS OVER THE GUTTER, *amantium* / *affectus*; n.15 RUNS OVER THE PAGE,
             # *in Ioan.* / p.400 L head *Evang. tr. 49.*). Recto, gutter L. Gutter 851.
    400: 14, # bon-ioan-c11-v7-32 (¶¶ 30-33): anchors L 1-9 / R 10-14; blocks L (p.399 n.15 tail) 1-6
             # head / R 6 tail-14 (n.6 RUNS OVER THE GUTTER, *lapi-* / *dibus*). Verso, gutter R.
             # Gutter 1152.
    401: 12, # bon-ioan-c11-v7-32 (¶¶ 33-42): anchors L 1-7 / R 8-12; blocks L 1-8 head / R 8 tail-12
             # (n.8 RUNS OVER THE GUTTER, *in Ioan.* / *Evang. tr. 49.*). Recto, gutter L. Gutter 890.
    402: 15, # bon-ioan-c11-v7-32 owns nn.1-14 (¶¶ 42-45, closing at ~0.47 R on *omnipotentiam.*;
             # anchors L 1-7 / R 8-14); n.15 anchors ¶ 46 *Supra*, headless below, and is
             # bon-ioan-c11-v33-42's. Blocks L 1-8 / R 9-15, no runover. Verso, gutter R.
             # Gutter 1149 (rows 0.04-0.60); 1154 at the ¶ 46 region (rows 0.40-0.72).
    403: 10, # bon-ioan-c11-v33-42 (¶¶ 46-54): anchors L 1-6 / R 7-10; blocks L 1-8 head / R 8
             # tail-10 (n.8 RUNS OVER THE GUTTER, *diffiden-* / *tia*; nn.9-10 share a line).
             # Recto, gutter L. Gutter 907.
    404: 15, # bon-ioan-c11-v33-42 (¶¶ 54-57): anchors L 1-6 / R 7-15; blocks L 1-7 / R 8-15, n.7
             # prints LEFT and anchors RIGHT, no runover. Verso, gutter R. Gutter 1148.
    405: 12, # bon-ioan-c11-v33-42 owns nn.1-4 (¶ 58, closing at ~0.25 L on *homo*, above the
             # centred `Pars secunda capituli, de ipso miraculo.`); nn.5-12 anchor ¶¶ 59-60
             # below it and are bon-ioan-c11-v43-56's: anchors L 5-6 / R 7-12; blocks L 1-7 head /
             # R 7 tail-12 (n.7 RUNS OVER THE GUTTER, *contemnunt;* / *ideoque*). Recto, gutter L.
             # Gutter 886 (rows 0.06-0.25) / 884 (rows 0.30-0.48).
    406: 11, # bon-ioan-c11-v43-56 (¶¶ 61-64): anchors L 1-5 / R 6-11; blocks L 1-7 / R 8-11
             # (nn.6-7 print LEFT, anchor RIGHT), no runover. Verso, gutter R. Gutter 1158.
    407: 11, # bon-ioan-c11-v43-56 (¶¶ 64-68): anchors L 1-6 / R 7-11; blocks L 1-7 / R 8-11
             # (n.7 prints LEFT, anchors RIGHT), no runover; nn.9-10 share a line's end.
             # Recto, gutter L. Gutter 894.
    408: 11, # bon-ioan-c11-v43-56 (¶¶ 68-73): anchors L 1-5 / R 6-11; blocks L 1-7 / R 8-11
             # (nn.6-7 print LEFT, anchor RIGHT), no runover. Verso, gutter R. Gutter 1157.
    409: 14, # bon-ioan-c11-v43-56 (¶¶ 73-76): anchors L 1-7 / R 8-14; blocks L 1-13 head / R 13
             # tail-14 head (n.13 RUNS OVER THE GUTTER, *Nos* / *in hanc*; n.14 RUNS OVER THE
             # PAGE, *di-* / p.410 L head *citur*, unnumbered); nn.11-12 share a line.
             # Recto, gutter L. Gutter 890.
    410: 7,  # bon-ioan-c11-v43-56 owns nn.1-2 (¶ 76, closing at ~0.17 of the leaf above the
             # centred `Capitulum XII.`; blocks: L opens with p.409 n.14's tail, n.2 RUNS OVER THE
             # GUTTER, *prophe-* / *tiae*); nn.3-7 anchor Cap. XII ¶¶ 1-3 below it — PENDING for
             # the next chunk. Verso, gutter R. Gutter 1140 above the heading, 1144 below it.
             # nn.3-7 are bon-ioan-c12-v1-8's: anchors L 3-4 / R 5-7; all five print in the RIGHT
             # block below n.2's tail, no runover.
    411: 12, # bon-ioan-c12-v1-8 (¶¶ 3-9): anchors L 1-6 / R 7-12; blocks L 1-3 / R 4-12 (nn.4-6
             # print RIGHT, anchor LEFT), no runover; the anchor at *trigesimo* is a worn 3 that
             # reads as a 5. Recto, gutter L. Gutter 900.
    412: 14, # bon-ioan-c12-v1-8 (¶¶ 10-12): anchors L 1-8 / R 9-14; blocks L 1-10 head / R 10
             # tail-14 (n.10 RUNS OVER THE GUTTER, *pedes,* / *antequam*); nn.2-3 and nn.5-6 each
             # share a line. Verso, gutter R. Gutter 1150.
    413: 16, # bon-ioan-c12-v1-8 owns nn.1-9 (¶¶ 12-13, all anchors LEFT, Quaest. III closing two
             # lines into the RIGHT column); nn.10-16 anchor ¶ 14 ff. below it and are the next
             # chunk (bon-ioan-c12-v9-19: all anchors RIGHT, all print RIGHT, closing on n.16's *etc.*,
             # no page runover). Blocks L 1-6 head / R 6 tail-16 (n.6 RUNS OVER THE GUTTER, *servet
             # et* / *adhuc*). Recto, gutter L. Gutter 880.
    414: 11, # bon-ioan-c12-v9-19 (¶¶ 16-23): anchors L 1-5 / R 6-11; blocks L 1-4 / R 5-11 (n.5
             # prints RIGHT, anchors LEFT), no runover. Verso, gutter R. Gutter 1165.
    415: 12, # bon-ioan-c12-v9-19 (¶¶ 23-27): anchors L 1-5 / R 6-12; blocks L 1-8 head / R 8
             # tail-12 (n.8 RUNS OVER THE GUTTER, *fla-* / *gitat*; nn.6-8 print LEFT, anchor
             # RIGHT). Recto, gutter L. Gutter 880.
    416: 13, # bon-ioan-c12-v9-19 owns nn.1-6 (¶ 27, all anchors LEFT, Quaest. II closing at ~0.46
             # of the column above the interior heading *Secundo, de passionis praedictione*);
             # nn.7-13 anchor ¶ 28 ff. and are the next chunk (bon-ioan-c12-v20-23: n.7 anchors LEFT
             # below the heading, nn.8-13 RIGHT; all print RIGHT, no page runover). Blocks L 1-5 /
             # R 6-13 (n.6 prints RIGHT, anchors LEFT). Verso, gutter R. Gutter 1146-1154 by region.
    417: 12, # bon-ioan-c12-v20-23 owns nn.1-6 (¶¶ 32-35: anchors L 1-4 / R 5-6, Quaest. III closing
             # at ~0.17 of the RIGHT column); bon-ioan-c12-v24-36 owns nn.7-12 (¶¶ 36-37, all anchors
             # and entries RIGHT). Blocks L 1-6 / R 7-12 (nn.5-6 print LEFT, anchor RIGHT), no gutter
             # runover; n.12 breaks at the register's foot (*conte-*) and finishes at the head of
             # p.418's LEFT block (page runover). Recto, gutter L. Gutter 903-906.
    418: 11, # bon-ioan-c12-v24-36 (¶¶ 37-40): anchors L 1-5 / R 6-11; blocks L 1-5 / R 6-11, the L
             # block opening on p.417 n.12's tail. Verso, gutter R. Gutter 1150 body / 1163 register
             # (the leaf skews 13 px between them).
    419: 10, # bon-ioan-c12-v24-36 (¶¶ 41-43, interior Quaestiones): anchors L 1-7 / R 8-10; blocks
             # L 1-5 head / R 5 tail-10 (n.5 runs over the gutter). Recto. Gutter 904 / 907.
    420: 10, # bon-ioan-c12-v24-36 (¶¶ 44-50): anchors L 1-4 / R 5-10; blocks L 1-5 head / R 5 tail-10
             # (n.5 runs over the gutter; nn.1-4 fill the L block). Verso. Gutter 1151 / 1157.
    421: 11, # bon-ioan-c12-v24-36 owns nn.1-9 (¶¶ 50-54: anchors L 1-4 / R 5-9, Quaest. IV closing at
             # ~0.30 of the RIGHT column above the headless ¶ 55); bon-ioan-c12-v36-50 owns nn.10-11
             # (¶ 55, both RIGHT). Blocks L 1-7 / R 8-11 (nn.5-7 print LEFT, anchor RIGHT), no
             # runover. Recto. Gutter 910 / 913.
    422: 12, # bon-ioan-c12-v36-50 (¶¶ 55-65): anchors L 1-8 / R 9-12; blocks L 1-10 head / R 10 tail-12
             # (n.10 runs over the gutter; nn.9-10 print LEFT, anchor RIGHT). Verso. Gutter walks
             # 1153 head / 1159 mid / 1162 register.
    423: 8,  # bon-ioan-c12-v36-50 (¶¶ 65-70): anchors L 1-4 / R 5-8; n.1 full measure with its braced
             # schema, then blocks L 2-5 / R 6-8 (n.5 prints LEFT, anchors RIGHT). No runover. Recto.
             # Gutter walks 895 head / 898 mid / 909 register.
    424: 11, # bon-ioan-c12-v36-50 owns nn.1-8 (¶¶ 70-71: anchors L 1-4 / R 5-8, Quaest. II closing at
             # ~0.41 of the RIGHT column above the full-measure Capitulum XIII.); nn.9-11 anchor
             # Cap. XIII ¶ 1 below it — PENDING for the next chunk. Blocks L 1-4 head / R 4 tail-11
             # (n.4 runs over the gutter). Verso. Gutter 1152 body / 1155 register.
             # bon-ioan-c13-v1-11 owns nn.9-11 (¶ 1 + the unnumbered Praesens igitur).
    425: 10, # bon-ioan-c13-v1-11 (¶¶ 1-7): anchors L 1-6 / R 7-10; blocks L 1-3 head / R 3 tail-10
             # (n.3 runs over the gutter; nn.4-6 print RIGHT, anchor LEFT). Recto. Gutter 902.
    426: 12, # bon-ioan-c13-v1-11 (¶¶ 7-14): anchors L 1-6 / R 7-12; blocks L 1-10 / R 11-12
             # (nn.7-10 print LEFT, anchor RIGHT). No runover. Verso. Gutter 1152.
    427: 11, # bon-ioan-c13-v1-11 owns nn.1-7 (¶¶ 14-15: anchors L 1-6 / R 7, Quaest. III closing at
             # ~0.08 of the RIGHT column above the headless ¶ 16); nn.8-11 anchor the next
             # chunk (bon-ioan-c13-v12-20, ¶¶ 16-19: all four anchor and print RIGHT). Blocks
             # L 1-6 head / R 6 tail-11 (n.6 runs over the gutter). Recto. Gutter 901.
    428: 8,  # bon-ioan-c13-v12-20 (¶¶ 19-25): anchors L 1-5 / R 6-8; blocks L 1-5 head / R 5
             # tail-8 (n.5 runs over the gutter, no hyphen). Verso. Gutter 1167.
    429: 11, # bon-ioan-c13-v12-20 owns nn.1-8 (¶¶ 25-27: anchors L 1-7 / R 8, Quaest. III closing
             # at ~0.14 of the RIGHT column above the headless ¶ 28); nn.9-11 anchor the next
             # chunk — PENDING. Blocks L 1-5 / R 6-11 (nn.6-7 print RIGHT, anchor LEFT; no
             # runover). Recto. Gutter 901. nn.9-11 = bon-ioan-c13-v21-30 (¶¶ 28-29, all RIGHT).
    430: 11, # bon-ioan-c13-v21-30 (¶¶ 30-36): anchors L 1-6 / R 7-11; blocks L 1-7 head / R 7
             # tail-11 (n.7 runs over the gutter). Verso. Gutter 1163 body / 1171 register.
    431: 10, # bon-ioan-c13-v21-30 (¶¶ 37-42): anchors L 1-5 / R 6-10; blocks L 1-8 head / R 8
             # tail-10 (nn.6-8 print LEFT, anchor RIGHT; n.8 runs over the gutter). Recto.
             # Gutter 889 body / 896 register.
    432: 9,  # bon-ioan-c13-v21-30 (¶¶ 42-43): anchors L 1-4 / R 5-9; blocks L 1-6 / R 7-9, n.9
             # runs over the PAGE to the head of p.433's LEFT register. Verso. Gutter 1159 / 1162.
    433: 9,  # bon-ioan-c13-v21-30 owns n.1 (¶ 43, closing at ~0.13 of the LEFT column above the
             # headless ¶ 44); nn.2-9 anchor the next chunk — PENDING. Blocks L [432 n.9 tail],
             # 1-6 head / R 6 tail-9 (n.6 runs over the gutter). Recto. Gutter 898 / 904.
             # nn.2-9 = bon-ioan-c13-v31-38 (¶¶ 44-46): anchors L 2-6 / R 7-9.
    434: 12, # bon-ioan-c13-v31-38 (¶¶ 47-53): anchors L 1-6 / R 7-12; blocks L 1-5 / R 6-12
             # (n.6 prints RIGHT, anchor LEFT; no runover). Verso. Gutter 1157 / 1157.
    435: 11, # bon-ioan-c13-v31-38 owns nn.1-7 (¶¶ 53-55): anchors L 1-3 / R 4-7; blocks L 1-6 /
             # R 7-11 (nn.4-6 print LEFT, anchor RIGHT). nn.8-11 anchor Capitulum XIV's first
             # pericope — closed at bon-ioan-c14-v1-14 (anchors L 8-9 / R 10-11, all four print
             # RIGHT). Recto. Gutter 889 / 891 above the heading, 890 / 892 below it.
    436: 10, # bon-ioan-c14-v1-14 (¶¶ 1-5): anchors L 1-5 / R 6-10; blocks L 1-4 head / R 4 tail-10,
             # n.4 over the gutter; n.10 runs onto p.437 (PAGE). Verso. Gutter 1163 / 1161.
    437: 11, # bon-ioan-c14-v1-14 (¶¶ 5-10): anchors L 1-6 / R 7-11; blocks L (p.436 n.10 tail), 1-3 /
             # R 4-11 (nn.4-6 print RIGHT, anchor LEFT; no gutter runover). Recto. Gutter 899 / 899.
    438: 11, # bon-ioan-c14-v1-14 (¶¶ 10-16): anchors L 1-7 / R 8-11; blocks L 1-5 head / R 5 tail-11,
             # n.5 over the gutter (Ne- | que). Verso. Gutter 1144 / 1145.
    439: 10, # bon-ioan-c14-v1-14 (¶¶ 16-21): anchors L 1-6 / R 7-10; blocks L 1-4 / R 5-10 (nn.5-6
             # print RIGHT, anchor LEFT; no runover). Recto. Gutter 891 / 894.
    440: 11, # bon-ioan-c14-v1-14 owns nn.1-9 (¶¶ 21-23): anchors L 1-7 / R 8-9; blocks L 1-7 head /
             # R 7 tail-11, n.7 over the gutter (a bare dash | De merito). nn.10-11 anchor ¶ 24,
             # closed at bon-ioan-c14-v15-24 (both RIGHT). Verso. Gutter walks 1169 head / 1172 mid /
             # 1175 register.
    441: 11, # bon-ioan-c14-v15-24 (¶¶ 25-30): anchors L 1-6 / R 7-11; blocks L 1-9 head / R 9 tail-11,
             # n.9 over the gutter (Cfr. supra | pag. 292). Recto. Gutter 894 / 895.
    442: 10, # bon-ioan-c14-v15-24 (¶¶ 30-35): anchors L 1-4 / R 5-10; blocks L 1-4 / R 5-10, no
             # runover. Verso. Gutter walks 1158 head / 1159 / 1163 register.
    443: 14, # bon-ioan-c14-v15-24 owns nn.1-12 (¶¶ 36-38): anchors L 1-5 / R 6-12; blocks L 1-5 /
             # R 6-14, no runover. nn.13-14 anchor ¶ 39, closed at bon-ioan-c14-v25-31 (both RIGHT).
             # Recto. Gutter 888 / 887.
    444: 12, # bon-ioan-c14-v25-31 (¶¶ 39-44): anchors L 1-7 / R 8-12; blocks L 1-5 / R 6-12 (nn.6-7
             # print RIGHT, anchor LEFT; no runover). Verso. Gutter 1161 / 1159.
    445: 9,  # bon-ioan-c14-v25-31 (¶¶ 44-48): anchors L 1-6 / R 7-9; blocks L 1-5 head / R 5 tail-9,
             # n.5 over the gutter (Sed | habebat). n.4's numeral NOT PRINTED (`Vers. 16.` right-set on
             # n.3's last line). Recto. Gutter 906 / 903.
    446: 12, # bon-ioan-c14-v25-31 owns nn.1-8 (¶¶ 48-49): anchors L 1-3 / R 4-8; blocks L 1-6 head /
             # R 6 tail-12, n.6 over the gutter (in corp.; | d. 20.). nn.9-12 anchor Capitulum XV ¶¶ 1-2,
             # closed at bon-ioan-c15-v1-11 (L 9-10 / R 11-12, all printing RIGHT). Verso. Gutter
             # 1151 / 1156 head and register; below the heading 1155 / 1153.
    447: 13, # bon-ioan-c15-v1-11 (¶¶ 2-8): anchors L 1-6 / R 7-13; blocks L 1-5 head / R 5 tail-13,
             # n.5 over the gutter (Utrumque autem | prodest). n.10 right-set on n.9's last line.
             # Recto. Gutter 897 / 894 / 893.
    448: 11, # bon-ioan-c15-v1-11 (¶¶ 8-13): anchors L 1-5 / R 6-11; blocks L 1-6 head / R 6 tail-11,
             # n.6 over the gutter (sed de | Creatore). Verso. Gutter 1160 / 1163 / 1165.
    449: 13, # bon-ioan-c15-v1-11 (¶¶ 14-16): anchors L 1-6 / R 7-13; blocks L 1-8 head / R 8 tail-13,
             # n.8 over the gutter (fundata est. | — De seq.). Recto. Gutter 891 / 895 / 898.
    450: 10, # bon-ioan-c15-v1-11 owns nn.1-4 (¶¶ 17-18): anchors L 1-4; blocks L 1-3 / R 4-10, no
             # runover. nn.5-10 anchor ¶¶ 19-20, closed at bon-ioan-c15-v12-17 (all RIGHT, all
             # printing RIGHT). Verso. Gutter 1152 / 1153 / 1155.
    451: 9,  # bon-ioan-c15-v12-17 (¶¶ 21-25): anchors L 1-6 / R 7-9; blocks L 1-5 / R 6-9, no
             # runover. Recto. Gutter 889 / 897 / 900.
    452: 11, # bon-ioan-c15-v12-17 (¶¶ 26-29): anchors L 1-5 / R 6-11; blocks L 1-7 head / R 7 tail-11,
             # n.7 over the gutter (Sicut enim duo | sunt timores). Verso. Gutter 1147 / 1150 / 1153.
    453: 12, # bon-ioan-c15-v12-17 owns nn.1-4 (¶¶ 29-30): anchors L 1-4; blocks L 1-6 / R 7-12, no
             # runover. nn.5-12 anchor ¶¶ 31-34, closed at bon-ioan-c15-v18-27 (L 5-6 / R 7-12, each
             # printing in its anchor's column). Recto. Gutter 884 / 886 / 886.
    454: 11, # bon-ioan-c15-v18-27 owns nn.1-10 (¶¶ 35-40): anchors L 1-4 / R 5-10; blocks L 1-4 /
             # R 5-11, no runover. n.11 anchors Cap. XVI ¶ 1 (quinto, under the heading):
             # bon-ioan-c16-v1-4 owns it. Verso. Gutter 1153 / 1160 / 1166 (the leaf walks 13 px).
    455: 14, # bon-ioan-c16-v1-4 (¶¶ 1-6): anchors L 1-7 / R 8-14; blocks L 1-12 head / R 12 tail-14,
             # GUTTER runover n.12. Recto. Gutter 885 / 886 / 887.
    456: 14, # bon-ioan-c16-v1-4 (¶¶ 6-8): anchors L 1-6 / R 7-14; blocks L 1-8 head / R 8 tail-14,
             # GUTTER runover n.8. Verso. Gutter 1151 / 1153 / 1155.
    457: 11, # bon-ioan-c16-v1-4 owns nn.1-6 (¶¶ 8-9): anchors L 1-6, n.7 L (¶ 10), 8-11 R; blocks
             # L 1-5 head / R 5 tail-11, GUTTER runover n.5; n.7 shares n.6's line. nn.7-11 PENDING
             # (Cap. XVI's second pericope), closed at bon-ioan-c16-v5-15 (hand-off right in every
             # digit). Recto. Gutter 877 / 876 / 874.
    458: 10, # bon-ioan-c16-v5-15 (¶¶ 12-18): anchors L 1-3 / R 4-10; blocks L 1-6 head / R 6 tail-10,
             # GUTTER runover n.6. Verso. Gutter 1161 / 1163 / 1166.
    459: 13, # bon-ioan-c16-v5-15 (¶¶ 18-24): anchors L 1-6 / R 7-13; blocks L 1-8 / R 9-13, no
             # runover. Recto. Gutter 878 / 877 / 875 (window median 884 rejected, the island off centre).
    460: 11, # bon-ioan-c16-v5-15 (¶¶ 24-26): anchors L 1-5 / R 6-11; blocks L 1-8 head / R 8 tail-11,
             # GUTTER runover n.8; PAGE runover n.11, its tail at the head of p. 461's LEFT block.
             # Verso. Gutter 1160 / 1161 / 1162.
    461: 8,  # bon-ioan-c16-v5-15 owns nn.1-5 (¶ 26): anchors L 1-4, R 5; blocks L (n.460-11 tail) 1-4
             # head / R 4 tail-8, GUTTER runover n.4. nn.6-8 (R, ¶ 27), closed at bon-ioan-c16-v16-23
             # (hand-off right in every digit). Recto. Gutter 913 / 911 / 911.
    462: 11, # bon-ioan-c16-v16-23 (¶¶ 27-33): anchors L 1-5 / R 6-11; blocks L 1-4 / R 5-11, no
             # runover. Verso. Gutter 1133 / 1137 / 1140.
    463: 13, # bon-ioan-c16-v16-23 (¶¶ 34-36): anchors L 1-5 / R 6-13; blocks L 1-5 / R 6-13, no
             # runover. Recto. Gutter 913 / 915 / 917.
    464: 11, # bon-ioan-c16-v16-23 owns n.1 (¶ 36): anchors L 1-5 / R 6-11; blocks L 1-5 / R 6-11, no
             # runover; n.3 shares n.2's line. nn.2-11 (¶¶ 37-41), closed at bon-ioan-c16-v23-33 (hand-off
             # right in every digit and column). Verso. Gutter 1136 / 1139 / 1141.
    465: 11, # bon-ioan-c16-v23-33 (¶¶ 41-48): anchors L 1-5 / R 6-11; blocks L 1-6 head / R 6 tail-11,
             # GUTTER runover n.6. Recto. Gutter 897 / 892 / 890.
    466: 12, # bon-ioan-c16-v23-33 (¶¶ 48-49): anchors L 1-6 / R 7-12; blocks L 1-4 head / R 4 tail-12,
             # GUTTER runover n.4. Verso. Gutter 1148 / 1150 / 1151.
    467: 11, # bon-ioan-c16-v23-33 owns nn.1-3 (¶¶ 49-50): anchors L n.1 (*runt*, ¶ 49's last word
             # turned from p. 466) / R nn.2-3; blocks L 1-6 head / R 6 tail-11, GUTTER runover n.6.
             # nn.4-11 (¶¶ 1-4), closed at bon-ioan-c17-v1-5 (hand-off right in every digit). Recto.
             # Gutter 900 / 899.
    468: 10, # bon-ioan-c17-v1-5 (¶¶ 4-9): anchors L 1-4 / R 5-10; blocks L 1-3 head / R 3 tail-10,
             # GUTTER runover n.3. Verso. Gutter 1150 / 1152.
    469: 11, # bon-ioan-c17-v1-5 (¶¶ 9-11): anchors L 1-6 / R 7-11; blocks L 1-7 head / R 7 tail-11,
             # GUTTER runover n.7. Recto. Gutter 895 / 893.
    470: 13, # bon-ioan-c17-v1-5 owns nn.1-2 (¶ 11, L); bon-ioan-c17-v6-11 owns nn.3-13 (¶¶ 12-16),
             # closed. Anchors L 3-7 / R 8-13. Blocks L 1-7 / R 8-13, no runover. Verso. Gutter 1149 / 1151.
    471: 11, # bon-ioan-c17-v6-11 (¶¶ 17-22): anchors L 1-5 / R 6-11; blocks L 1-10 head / R 10 tail-11,
             # GUTTER runover n.10. Recto. Gutter 896 / 896.
    472: 13, # bon-ioan-c17-v6-11 owns nn.1-3 (¶ 22, L); bon-ioan-c17-v12-19 owns nn.4-13 (¶¶ 24-26),
             # closed. Anchors L 4-6 / R 7-13. Blocks L 1-6 / R 7-13, no runover. Verso. Gutter 1149 / 1153.
    473: 9,  # bon-ioan-c17-v12-19 (¶¶ 27-32): anchors L 1-5 / R 6-9; blocks L 1-3 / R 4-9, no runover.
             # Recto. Gutter 890 / 893.
    474: 11, # bon-ioan-c17-v12-19 owns nn.1-6 (¶¶ 32-34, L); bon-ioan-c17-v20-23 owns nn.7-11 (¶¶ 35-38, R),
             # closed. Blocks L 1-6 head / R 6 tail-11, GUTTER runover n.6 (c17-v12-19's). Verso. Gutter 1155 / 1160.
    475: 12, # bon-ioan-c17-v20-23 (¶¶ 38-42): anchors L 1-6 / R 7-12; blocks L 1-10 / R 11-12, no runover.
             # Recto. Gutter 895 / 892.
    476: 10, # bon-ioan-c17-v20-23 owns nn.1-2 (¶ 42, L); bon-ioan-c17-v24-26 owns nn.3-10 (¶¶ 43-45), closed.
             # Anchors L 1-5 / R 6-10. Blocks L 1-5 head / R 5 tail-10, GUTTER runover n.5 (c17-v24-26's).
             # Verso. Gutter 1152 / 1156 (below the heading) / 1160.
    477: 11, # bon-ioan-c17-v24-26 owns nn.1-8 (¶¶ 45-49, Cap. XVII's close). nn.9-11 PENDING (Cap. XVIII ¶ 1,
             # which opens mid-leaf at ~0.37; the index gives Vers. 1-3 at 478). Anchors L 1-3 / R 4-8.
             # Blocks L 1-5 head / R 5 tail-11, GUTTER runover n.5 (c17-v24-26's). Recto. Gutter 892 / 906.
             # nn.9-11 (¶ 1: L 9-10, R 11, all printed in the R block after n.5's tail), closed at
             # bon-ioan-c18-v1-3 (hand-off right in every anchor, column and digit). Gutter 896 below
             # the heading (rows 0.40-0.58).
    478: 13, # bon-ioan-c18-v1-3 (¶¶ 1-7): anchors L 1-6 / R 7-13; blocks L 1-8 / R 9-13, no runover.
             # Verso. Gutter 1155 / 1157.
    479: 11, # bon-ioan-c18-v1-3 owns nn.1-3 (¶¶ 8-10, Quaest. IV-VI, L). nn.4-11 PENDING (¶ 11 on, the
             # next pericope, which opens HEADLESS at ~0.42 of the LEFT column: Iesus autem, sciens).
             # Recto. Gutter 903 / 906. nn.4-11 closed at bon-ioan-c18-v4-12: anchors L 4-6 / R 7-11;
             # blocks L 1-7 head / R 7 tail-11, GUTTER runover n.7 (c18-v4-12's). Gutter 904 below ¶ 11.
    480: 10, # bon-ioan-c18-v4-12 (¶¶ 15-21): anchors L 1-8 / R 9-10; blocks L 1-7 head / R 7 tail-10,
             # GUTTER runover n.7. Verso. Gutter 1147 / 1141.
    481: 13, # bon-ioan-c18-v4-12 owns nn.1-9 (¶¶ 21-25, Quaest. I-V): anchors L 1-8 / R 9; blocks
             # L 1-6 head / R 6 tail-13, GUTTER runover n.6 (c18-v4-12's). nn.10-13 PENDING (¶ 26 on,
             # under the bold Secundo, de Christi condemnatione. at ~0.24 of the RIGHT column). Recto.
             # Gutter 899 / 895. nn.10-13 closed at bon-ioan-c18-v13-23 (¶¶ 26-27, all anchored RIGHT,
             # all printed in the R block below n.9; hand-off right in every anchor, column and digit).
             # Gutter 898 below the heading (rows 0.25-0.60).
    482: 9,  # bon-ioan-c18-v13-23 (¶¶ 27-32): anchors L 1-4 / R 5-9; blocks L 1-4 head / R 4 tail-9,
             # GUTTER runover n.4. Verso. Gutter 1146 / 1153.
    483: 11, # bon-ioan-c18-v13-23 (¶¶ 32-38): anchors L 1-4 / R 5-11; blocks L 1 head / R 1 tail-11,
             # GUTTER runover n.1. Recto. Gutter 897 / 895.
    484: 15, # bon-ioan-c18-v13-23 (¶¶ 38-42, Quaest. I-V): anchors L 1-7 / R 8-15; blocks L 1-2 / R 3-15,
             # no runover. Verso. Gutter 1162 / 1160.
    485: 9,  # bon-ioan-c18-v13-23 owns NONE: ¶ 42's last four lines head the LEFT column unanchored.
             # bon-ioan-c18-v24-27 owns nn.1-9 (¶¶ 43-49, Quaest. I-III): anchors L 1-4 / R 5-9; blocks
             # L 1-8 / R 9, n.9 (Comestor) a PAGE-crossing runover onto p. 486's LEFT block head.
             # Recto. Gutter 890 / 887.
    486: 10, # bon-ioan-c18-v24-27 owns nn.1-3 (¶ 50, Quaest. IV): anchors L 1-3; blocks L (485 n.9
             # tail) 1-2 head / R 2 tail-10, GUTTER runover n.2. bon-ioan-c18-v28-32 owns nn.4-10 (¶¶ 51-53,
             # Adducunt ergo Iesum etc., HEADLESS at ~0.29 of the LEFT column; n.4 at Pilato): anchors L 4-6 /
             # R 7-10, all printed in the R block below n.3, no runover. Verso. Gutter 1164 / 1164 (1165 below ¶ 51).
    487: 10, # bon-ioan-c18-v28-32 owns ALL (¶¶ 53-59, Quaest. I-III): anchors L 1-4 / R 5-10; blocks
             # L 1-8 head / R 8 tail-10, GUTTER runover n.8 (Chrysostom hom. 83). Recto. Gutter 889 / 893.
    488: 13, # bon-ioan-c18-v28-32 owns nn.1-3 (¶ 60, Quaest. IV): anchors L 1-3; blocks L 1-7 head /
             # R 7 tail-13. bon-ioan-c18-v33-38 owns nn.4-13 (¶¶ 61-66, Introivit ergo iterum etc.,
             # HEADLESS at ~0.18 of the LEFT column; n.4 at Pilato): anchors L 4-7 / R 8-13; n.7 a GUTTER
             # runover (Augustine tr. 115 n. 1, ours), no page runover. Verso. Gutter 1158 / 1159.
    489: 14, # bon-ioan-c18-v33-38 owns nn.1-10 (¶¶ 67-69, Quaest. I-III): anchors L 1-8 / R 9-10; blocks
             # L 1-5 / R 6-14, no runover. bon-ioan-c18-v38-40 owns nn.11-14 (¶¶ 70-71, Et cum hoc
             # dixisset etc., HEADLESS at ~0.15 of the RIGHT column; n.11 at condemnare): anchors R 11-14,
             # all printed in the R block below n.10, whole, no runover. Recto. Gutter 885 / 881.
    490: 12, # bon-ioan-c18-v38-40 owns nn.1-4 (¶¶ 72-73, Victor / Vultis / dixerunt / Chrysostomus):
             # anchors L 1-2 / R 3-4; all four print whole in the L block, no runover. CAPITULUM XIX.
             # stands full measure at ~0.24 below ¶ 73; nn.5-12 PENDING (Cap. XIX ¶ 1 on, Tunc
             # apprehendit eum etc.; n.5 at Tunc). Blocks L 1-6 / R 7-12. Verso. Gutter 1129 (body
             # above the heading) / 1137 (register). bon-ioan-c19-v1-16 owns nn.5-12 (Cap. XIX ¶¶ 1-4):
             # anchors L 5-9 / R 10-12; blocks L 1-6 / R 7-12, all whole, no runover. Gutter 1137
             # (body below the heading).
    491: 13, # bon-ioan-c19-v1-16 owns ALL (¶¶ 4-11): anchors L 1-6 / R 7-13; blocks L 1-6 head /
             # R 6 tail-13; n.6 a GUTTER runover, n.13 a PAGE runover (B. Albert., completes at the
             # head of p. 492's L block). Recto. Gutter 881.
    492: 7,  # bon-ioan-c19-v1-16 owns ALL (¶¶ 11-14 and the (Vers. 13.) paragraph): anchors L 1-3 /
             # R 4-7; blocks L (p.491 n.13 tail) 1-2 / R 3-7; n.7 a PAGE runover (Glossa interlin. +
             # B. Albert., completes at the head of p. 493's L block). Verso. Gutter 1139.
    493: 13, # bon-ioan-c19-v1-16 owns ALL (¶¶ 14-18, QUAESTIONES, Quaest. I): anchors L 1-5 / R 6-13;
             # blocks L (p.492 n.7 tail) 1-2 / R 3-13, no new runover. Recto. Gutter 913.
    494: 14, # bon-ioan-c19-v1-16 owns ALL (¶¶ 19-25, Quaest. II-VIII): anchors L 1-7 / R 8-14;
             # blocks L 1-7 head / R 7 tail-14; n.7 a GUTTER runover (Chrysost. hom. 84). Verso.
             # Gutter 1118.
    495: 10, # bon-ioan-c19-v1-16 owns nn.1-4 (¶¶ 25-26, Quaest. VIII-IX): anchors L 1-4; blocks
             # L 1-2 / R 3-10. The printed heading Tertio, de Christi passione notantur duo. stands
             # in the LEFT column at ~0.36 over ¶ 27 (Susceperunt autem Iesum); nn.5-10 PENDING (the
             # next pericope, n.5 at supra). Recto. Gutter 895. bon-ioan-c19-v16-27 owns nn.5-10
             # (¶¶ 27-29): anchors L 5-6 / R 7-10; all in the R block; n.10 a PAGE runover (Hieron. /
             # Bonav. in Luc. / Isidor. / card. Hugo, completes at the head of p. 496's L block).
             # Gutter 892 (body below the heading).
    496: 11, # bon-ioan-c19-v16-27 owns ALL (¶¶ 29-32): anchors L 1-7 / R 8-11; blocks L (p.495 n.10
             # tail) 1-7 head / R 7 tail-11; n.7 a GUTTER runover (Petr. Comestor), n.11 a PAGE
             # runover (August. tr. 117 / Theophylact., completes at the head of p. 497's L block).
             # Verso. Gutter 1134.
    497: 9,  # bon-ioan-c19-v16-27 owns ALL (¶¶ 32-37): anchors L 1-4 / R 5-9; blocks L (p.496 n.11
             # tail) 1-3 / R 4-9, no new runover. Recto. Gutter 886.
    498: 13, # bon-ioan-c19-v16-27 owns ALL (¶¶ 37-41, QUAESTIONES at ~0.12 R, Quaest. I-II):
             # anchors L 1-6 / R 7-13; blocks L 1-4 / R 5-13, all whole. Verso. Gutter 1140.
    499: 14, # bon-ioan-c19-v16-27 owns nn.1-9 (¶¶ 41-44, Quaest. II-V): anchors L 1-7 / R 8-9;
             # blocks L 1-9 head / R 9 tail-14; n.9 a GUTTER runover. Quaest. V closes at ~0.23 R on
             # ut Virginem virgo custodiret; ¶ 45 Postea sciens Iesus etc. follows HEADLESS (margin
             # De 2. parte, sive passionis consummatione, tria.). bon-ioan-c19-v28-37 owns nn.10-14
             # (¶¶ 45-46): anchors all R; nn.10-14 the R block's remainder, all whole, no page
             # runover. Recto. Gutter 890 (body above ¶ 45), 899 (region below ¶ 45).
    500: 10, # bon-ioan-c19-v28-37 owns ALL (¶¶ 46-51): anchors L 1-5 / R 6-10; blocks L 1-3 head /
             # R 3 tail-10; n.3 a GUTTER runover (August. tr. 119 n. 6). Verso. Gutter 1144.
    501: 10, # bon-ioan-c19-v28-37 owns ALL (¶¶ 52-58, QUAESTIONES at ~0.15 R, Quaest. I-III):
             # anchors L 1-5 / R 6-10; blocks L 1-6 head / R 6 tail-10; n.6 a GUTTER runover
             # (Chrysost. hom. 85 / card. Hugo). Recto. Gutter 891.
    502: 10, # bon-ioan-c19-v28-37 owns nn.1-5 (¶¶ 58-60, Quaest. III-V): anchors L 1-5; blocks
             # L 1-5 / R 6-10, all whole. Quaest. V closes at the foot of L on ut bibendo
             # redimamur; the printed bold heading Quarto, de Christi sepultura notantur tria.
             # stands at the head of R over ¶ 61 Post haec autem rogavit. bon-ioan-c19-v38-42 owns
             # nn.6-10 (¶¶ 61-62): anchors all R; nn.6-10 the R block, all whole, no page runover.
             # Verso. Gutter 1145.
    503: 12, # bon-ioan-c19-v38-42 owns ALL (¶¶ 62-68, QUAESTIONES at the head of R, Quaest. I-III):
             # anchors L 1-5 / R 6-12; blocks L 1-5 head / R 5 tail-12; n.5 a GUTTER runover
             # (Vulgata Iesum ... interserit eum). Recto. Gutter 890.
    504: 11, # bon-ioan-c19-v38-42 owns nn.1-6 (¶¶ 68-69, Quaest. III-IV): anchors L 1-3 / R 4-6;
             # blocks L 1-7 / R 8-11, all whole. Quaest. IV closes at ~0.38 R on corporis exanimis;
             # the full-measure CAPITULUM XX. heading + subtitle Tertio tractatur de Christi
             # resurrectione tripliciter. follow over Cap. XX ¶ 1 Una autem Sabbati; nn.7-11
             # PENDING (Capitulum XX, n.7 at Egit supra). Verso. Gutter 1151 (region above the heading).
             # bon-ioan-c20-v1-9 owns nn.7-11 (Cap. XX ¶¶ 1-2): anchors L 7-8 / R 9-11; n.10 ends
             # whole, no page runover. Gutter 1161 for the region below the heading. CLOSED.
    505: 12, # bon-ioan-c20-v1-9 owns ALL (¶¶ 2-8): anchors L 1-7 / R 8-12; blocks L 1-8 head /
             # R 8 tail-12; n.8 a GUTTER runover (Act. tertio ... ascen-/debant). Recto. Gutter 881.
    506: 12, # bon-ioan-c20-v1-9 owns ALL (¶¶ 9-14, QUAESTIONES at ~0.42 L, Quaest. I-IV): anchors
             # L 1-6 / R 7-12; blocks L 1-9 head / R 9 tail-12; n.9 a GUTTER runover (Bede,
             # quod Matthaeus quidem/brevitatis causa). Verso. Gutter 1167.
    507: 13, # bon-ioan-c20-v1-9 owns nn.1-5 (¶¶ 14-16, Quaest. IV-VI): anchors all L; ¶ 16 closes
             # at ~0.47 L on credidit, the printed Secundo, de manifestatione resurrectionis. stands
             # over ¶ 17 Abierunt ergo in the same column; nn.6-13 PENDING (the next pericope,
             # n.6 at ergo). Blocks L 1-9 head / R 9 tail-13. Recto. Gutter 867 (region above).
             # bon-ioan-c20-v10-18 owns nn.6-13 (¶¶ 17-19): anchors L 6-7 / R 8-13; n.9 a GUTTER
             # runover (ubi ha-/bitabant). Gutter 874 for the region below the heading. CLOSED.
    508: 12, # bon-ioan-c20-v10-18 owns ALL (¶¶ 19-23): anchors L 1-5 / R 6-12; blocks L 1-4 head /
             # R 4 tail-12; n.4 a GUTTER runover (Quia tulerunt). Verso. Gutter 1166.
    509: 11, # bon-ioan-c20-v10-18 owns ALL (¶¶ 24-26): anchors L 1-7 / R 8-11; blocks L 1-8 head /
             # R 8 tail-11; n.8 a GUTTER runover (cum subinfer-/tur). Recto. Gutter 897.
    510: 15, # bon-ioan-c20-v10-18 owns ALL (¶¶ 26-31, QUAESTIONES at ~0.40 L, Quaest. I-IV): anchors
             # L 1-7 / R 8-15; blocks L 1-9 / R 10-15; n.15 a PAGE runover, completed at the head of
             # p. 511's LEFT block (tanquam / tunc Petrus). Verso. Gutter 1141.
    511: 14, # bon-ioan-c20-v10-18 owns nn.1-13 (¶¶ 31-35, Quaest. IV-VIII): anchors L 1-7 / R 8-13;
             # Quaest. VIII closes at ~0.52 R on bonis (n.13, the 3 printing open, like a 5); the
             # printed Secundo, de manifestatione facta discipulis. stands over ¶ 36 Cum ergo esset
             # sero; n.14 PENDING (the next pericope, at discipulis). Blocks L p510 n.15 tail, 1-8 /
             # R 9-14. Recto. Gutter 883 (region above the heading).
             # bon-ioan-c20-v19-25 owns n.14 (¶ 36, discipulis, R; Cfr. supra n. 17.). Gutter 881
             # for the region below the heading. CLOSED.
    512: 12, # bon-ioan-c20-v19-25 owns ALL (¶¶ 36-42): anchors L 1-5 / R 6-12; blocks L 1-7 head /
             # R 7 tail-12; n.7 a GUTTER runover (in Missa, di-/cit). Verso. Gutter 1128.
    513: 10, # bon-ioan-c20-v19-25 owns ALL (¶¶ 42-49, QUAESTIONES at ~0.47 R): anchors L 1-5 /
             # R 6-10; blocks L 1-5 / R 6-10, no runover. Recto. Gutter 882.
    514: 8,  # bon-ioan-c20-v19-25 owns ALL (¶¶ 49-51, Quaest. I-III): anchors L 1-3 / R 4-8;
             # blocks L 1-3 head / R 3 tail-8; n.3 a GUTTER runover (Si autem / antea). Verso.
             # Gutter 1152.
    515: 9,  # bon-ioan-c20-v19-25 owns nn.1-8 (¶¶ 51-54, Quaest. IV-VI): anchors L 1-5 / R 6-8;
             # Quaest. VI closes at ~0.47 R on intravit., the printed De secunda manifestatione
             # notantur duo. stands over ¶ 55 Et post dies octo; n.9 PENDING (the next pericope,
             # at Thomae). Blocks L 1-4 head / R 4 tail-9; n.4 a GUTTER runover (remit-/tuntur).
             # Recto. Gutter 881 (region above the heading).
             # bon-ioan-c20-v26-31 owns n.9 (¶ 55, Thomae, R; Cfr. supra n. 36.). Gutter 881
             # for the region below the heading too. CLOSED.
    516: 14, # bon-ioan-c20-v26-31 owns ALL (¶¶ 55-62): anchors L 1-6 / R 7-14; blocks L 1-7 head /
             # R 7 tail-14; n.7 a GUTTER runover (Dicendo / autem). Verso. Gutter 1171.
    517: 8,  # bon-ioan-c20-v26-31 owns ALL (¶¶ 62-64, QUAESTIONES at ~0.38 L, Quaest. I-II): anchors
             # L 1-4 / R 5-8; blocks L 1-6 head / R 6 tail-8; n.6 a GUTTER runover (Quaeren-/dum).
             # Recto. Gutter 896.
    518: 11, # bon-ioan-c20-v26-31 owns ALL (¶¶ 64-68, Quaest. II-V): anchors L 1-5 / R 6-11; blocks
             # L 1-6 head / R 6 tail-11; n.6 a GUTTER runover (sed / per hoc); n.11 a PAGE runover,
             # completed at the head of p. 519's LEFT block (Christum? / Sed ille). Capitulum XX
             # closes at ~0.55 R on tangere¹¹ »; p. 519 opens on Capitulum XXI. Verso. Gutter 1145.
    519: 8,  # bon-ioan-c21-v1-8 owns ALL (¶¶ 1-4, Capitulum XXI. + De tertia manifestatione notantur
             # duo. at the head): the LEFT block OPENS with the unnumbered tail of p. 518 n. 11
             # (bon-ioan-c20-v26-31's PAGE runover), NOT counted here; anchors L 1-5 / R 6-8; blocks
             # L 1-5 head / R 5 tail-8; n.5 a GUTTER runover (habi-/lis). Recto. Gutter 894.
    520: 13, # bon-ioan-c21-v1-8 owns ALL (¶¶ 4-11): anchors L 1-5 / R 6-13; blocks L 1-5 head (n.2
             # set at the end of n.1's last line) / R 5 tail-13; n.5 a GUTTER runover (panem, /
             # scilicet). Verso. Gutter 1141.
    521: 15, # bon-ioan-c21-v1-8 owns ALL (¶¶ 12-17, QUAESTIONES in-column at ~0.55 L, Quaest. I-V):
             # anchors L 1-8 / R 9-15; blocks L 1-6 / R 7-15 (nn.7-8 anchor LEFT, print RIGHT), no
             # runover. Recto. Gutter 877 (band 854-901, island 874-881).
    522: 8,  # bon-ioan-c21-v1-8 owns nn.1-2 (¶ 17 Quaest. V's reply, five lines at the head of L:
             # Chrysostomus¹, sollicitior²); ¶ 18 Ut ergo descenderunt in terram follows HEADLESS
             # (the next pericope, Vers. 9-14); nn.3-8 are bon-ioan-c21-v9-14's (¶¶ 18-21: illuminatio³,
             # secundo⁴ L; autem⁵, undecimo⁶, quinto⁷, numerali⁸ R), closed. Blocks L 1-6 head / R 6
             # tail-8; n.6 a GUTTER runover (mandatis / istis). Verso. Gutter 1159 (head strip), 1165 below.
    523: 10, # bon-ioan-c21-v9-14 owns ALL (¶¶ 21 tail-25): anchors L 1-4 / R 5-10; blocks L 1-6 / R
             # 7-10 (nn.5-6 anchor RIGHT, print LEFT), no runover. Recto. Gutter 878.
    524: 11, # bon-ioan-c21-v9-14 owns nn.1-7 (QUAESTIONES in-column at the head of L, ¶¶ 26-29, Quaest.
             # I-IV; anchors L 1-5 / R 6-7); ¶ 30 Cum ergo prandissent follows HEADLESS at ~0.18 R (the
             # next pericope, Vers. 15-17); nn.8-11 are bon-ioan-c21-v15-17's (¶ 30: confirmatio⁸,
             # ibi⁹, ibi¹⁰, igitur¹¹, all R), closed. Blocks L 1-5 head / R 5 tail-11; n.5 a GUTTER
             # runover (origi-/nalis). Verso. Gutter 1154.
    525: 13, # bon-ioan-c21-v15-17 owns ALL (¶¶ 30 tail-35): anchors L 1-6 / R 7-13; blocks L 1-10
             # head / R 10 tail-13; n.10 a GUTTER runover (al-/legatur). Recto. Gutter 905.
    526: 12, # bon-ioan-c21-v15-17 owns nn.1-11 (¶ 35's Notandum tail; QUAESTIONES in-column at
             # ~0.11 L, ¶¶ 36-40; anchors L 1-7 / R 8-11); ¶ 41 Amen, amen dico tibi follows HEADLESS
             # at ~0.38 R (the next pericope, Vers. 18-23); n.12 is bon-ioan-c21-v18-23's (¶ 41
             # invitatio¹², R), closed. Blocks L 1-7 / R 8-12, no runover. Verso. Gutter 1121.
    527: 11, # bon-ioan-c21-v18-23 owns ALL (¶¶ 42 tail-47): anchors L 1-6 / R 7-11; blocks L 1-8
             # head / R 8 tail-11 (nn.7-8 anchor RIGHT, print LEFT); n.8 a GUTTER runover
             # (inter-/serit). Recto. Gutter 913.
    528: 14, # bon-ioan-c21-v18-23 owns ALL (¶ 47 tail; QUAESTIONES in-column at ~0.14 L, ¶¶ 48-52,
             # Quaest. I-V): anchors L 1-5 / R 6-14; blocks L 1-8 head / R 8 tail-14 (nn.6-8 anchor
             # RIGHT, print LEFT); n.8 a GUTTER runover (Ierosolymorum / thronum). Verso. Gutter 1125.
    529: 11, # bon-ioan-c21-v18-23 owns nn.1-7 (¶ 52 tail, ¶ 53 Quaest. VI; anchors L 1-6 / R 7);
             # the centred heading Tertio, de nostrae fidei confirmatione. then ¶ 54 Hic est
             # discipulus ille at ~0.20 R (the next pericope, Vers. 24-25); nn.8-11 are
             # bon-ioan-c21-v24-25's (ratio⁸, ibi⁹, Chrysostomus¹⁰, scripsisse¹¹, all R), closed.
             # Blocks L 1-5 / R 6-11 (n.6 anchors LEFT, prints RIGHT), no runover. Recto. Gutter 893.
    530: 5,  # bon-ioan-c21-v24-25 owns ALL (¶ 56 tail, QUAESTIO in-column at ~0.10 L, ¶ 57 closing
             # on Amen⁵ at ~0.24 R, then the centred Explicit.): anchors L 1-2 / R 3-5; blocks L 1-4
             # head / R 4 tail-5 (nn.3-4 anchor RIGHT, print LEFT); n.4 a GUTTER runover
             # (apprehendero / intelligentiam). SCHOLION + Schema I below carry no anchor. Verso.
             # Gutter 1152.
    # Collationes in Evangelium S. Ioannis (pp. 535-634; rulings 115-123). p. 533 half-title,
    # p. 534 blank. Capitulum I = bon-cioan-c1 (pp. 535-545). Every register read on the plate.
    535: 5,  # bon-cioan-c1 owns ALL: n.1 = the editors' dissertation, anchored on the full-measure
             # COLLATIONES¹ display stack (ruling 117), a GUTTER runover; nn.2-3 anchor LEFT, print
             # RIGHT; nn.4-5 R. Coll. I opens here (index slip: the index says 536, ruling 120).
             # Gutter 936.
    536: 9,  # bon-cioan-c1 owns ALL (Coll. I ¶¶ 2 tail-8): anchors L 1-5 / R 6-9, blocks the same.
             # Gutter 1130.
    537: 6,  # bon-cioan-c1: n.1 Coll. I, nn.2-6 Coll. II; anchors L 1-2 / R 3-6; blocks L 1-3 /
             # R 4-6. n.6 prints Ps. 75, 2 (the verse is 75:3; so printed). Gutter 898.
    538: 8,  # bon-cioan-c1: n.1 Coll. II, nn.2-8 Coll. III; anchors L 1-4 / R 5-8; blocks L 1-5
             # head / R 5 tail-8; n.5 (Bernard) a GUTTER runover. Gutter 1150.
    539: 5,  # bon-cioan-c1 owns ALL (Coll. III ¶¶ 5-8); anchors and blocks L 1-3 / R 4-5.
             # Gutter 881.
    540: 9,  # bon-cioan-c1: nn.1-3 Coll. III, nn.4-9 Coll. IV; anchors L 1-3 / R 4-9; blocks
             # L 1-6 head / R 6 tail-9; n.6 (Jerome) a GUTTER runover. Gutter 1148.
    541: 10, # bon-cioan-c1 owns ALL (Coll. IV ¶¶ 4 tail-10); anchors and blocks L 1-3 / R 4-10.
             # Gutter 906.
    542: 8,  # bon-cioan-c1: nn.1-2 Coll. IV, nn.3-8 Coll. V; anchors L 1-3 / R 4-8; blocks L 1-4 /
             # R 5-8. Gutter 1131.
    543: 10, # bon-cioan-c1: nn.1-3 Coll. V, nn.4-9 Coll. VI, n.10 Coll. VII; anchors L 1-5 /
             # R 6-10; blocks L 1-6 head / R 6 tail-10; n.6 a GUTTER runover. n.4 prints Horace
             # v. 243 (Ars poetica 343; so printed). Gutter 898.
    544: 9,  # bon-cioan-c1: nn.1-4 Coll. VII (L), nn.5-6 Annot. 1, nn.7-8 Annot. 2, n.9 Annot. 3
             # (R); blocks L 1-5 head / R 5 tail-9; n.5 (Damascene) a GUTTER runover. Gutter 1145
             # by region (the default 1139 on 11 px rejected).
    545: 7,  # SHARED: bon-cioan-c1 owns n.1 only (Annot. 3's deserto¹, head of the RIGHT column,
             # printed first in the LEFT block); Cᴀᴘɪᴛᴜʟᴜᴍ II. + COLLATIO VIII. follow full measure
             # and nn.2-7 are bon-cioan-c2's (n.2 at sancitum²). Gutter 890 (head region).
             # FULLY OWNED at bon-cioan-c2 (c1 1 + c2 6); n.6 a GUTTER runover; gutter 892 below
             # the Cap. II heading.
    546: 9,  # bon-cioan-c2 (Coll. VIII): anchors L 1-5 / R 6-9; blocks L 1-4 head / R 4 tail-9;
             # n.4 (Hugh of St Victor) a GUTTER runover. Gutter 1159.
    547: 8,  # bon-cioan-c2: n.1-8 Coll. IX; anchors L 1-3 / R 4-8; blocks L 1-7 / R 8. Gutter 893.
    548: 8,  # bon-cioan-c2: nn.1-2 Coll. IX, nn.3-8 Coll. X; anchors L 1-3 / R 4-8; n.6
             # (Augustine/Sedulius) a GUTTER runover. Gutter 1151.
    549: 10, # bon-cioan-c2 (Coll. X): anchors L 1-6 / R 7-10; n.10 (Du Cange, emunitas) a
             # PAGE-CROSSING runover completing at the head of p. 550's LEFT block. Gutter 906.
    550: 5,  # SHARED: bon-cioan-c2 owns nn.1-4 (n.1 Coll. X ¶10, nn.2-4 Annot. 4-6); the full-
             # measure Cᴀᴘɪᴛᴜʟᴜᴍ III. + COLLATIO XI. follow at ~0.665 and n.5 (Iob quinto⁵,
             # Coll. XI ¶2) is bon-cioan-c3's. Gutter 1157 above the heading; 1160 below it.
    551: 8,  # bon-cioan-c3 (Coll. XI): anchors L 1-4 / R 5-8; blocks L 1-4 head / R 4 tail-8
             # (n.4 runs over the gutter). Gutter 914 (register 917).
    552: 8,  # bon-cioan-c3: nn.1-6 Coll. XII, n.7 Annot. 7, n.8 Annot. 8 (Collat. III.);
             # anchors L 1-5 / R 6-8; blocks L 1-4 head / R 4 tail-8. Skewed leaf: gutter
             # walks 1152 (head) -> 1179 (foot); one split ~1165 suffices.
    553: 11, # bon-cioan-c3 (Coll. XIII): anchors L 1-4 / R 5-11; blocks L 1-6 / R 7-11. Gutter 917.
    554: 8,  # SHARED LEAF, REGISTER WHOLLY bon-cioan-c3's: nn.1-3 Coll. XIII, n.4-6 Annot. 9,
             # n.7 Annot. 10, n.8 Annot. 11. Cᴀᴘɪᴛᴜʟᴜᴍ IV. + COLLATIO XIV. stand full measure
             # at ~0.645 and Coll. XIV's ¶1 begins on the leaf UNANCHORED, so nothing forwards
             # (p. 498 rule). Blocks L 1-6 head / R 6 tail-8. Gutter 1174 above the heading.
    555: 9,  # bon-cioan-c4: nn.1-6 Coll. XIV, nn.7-8 Annot. 12, n.9 Coll. XV; anchors L 1-5 /
             # R 6-9; blocks L 1-4 / R 5-9. Gutter 899-901 (42 px band, inked rule).
    556: 10, # bon-cioan-c4: nn.1-7 Coll. XV, nn.8-10 Coll. XVI (n.8 on its (Cap. VI, 27.) lemma,
             # runs over the gutter); anchors L 1-5 / R 6-10; blocks L 1-8 head / R 8 tail-10.
             # n.1 prints Luc. 16, 10 (parable at 16:19). Gutter 1180.
    557: 9,  # bon-cioan-c4: nn.1-6 Coll. XVI, nn.7-8 Annot. 13, n.9 Annot. 14; anchors L 1-5 /
             # R 6-9; blocks L 1-4 / R 5-9. Gutter 915.
    558: 7,  # bon-cioan-c4: nn.1-3 Annot. 14, nn.4-6 Coll. XVII, n.7 Coll. XVIII; anchors and
             # blocks L 1-4 / R 5-7. Gutter 1165 (14 px drift, one split).
    559: 6,  # bon-cioan-c4: n.1 Coll. XVIII, nn.2-3 Coll. XIX, n.4-6 Annot. 15-17; L 1-3 / R 4-6.
             # LEAF EDGE: Cap. IV ends here, Cᴀᴘɪᴛᴜʟᴜᴍ V. opens at the head of p. 560. Gutter 916.
    560: 7,  # bon-cioan-c5: nn.1-5 Coll. XX, nn.6-7 Annot. 18; anchors L 1-3 / R 4-7; blocks
             # L 1-4 / R 5-7 (n.4 prints LEFT, anchors RIGHT). n.3 cites (Collat. 21.). Gutter 1177.
    561: 10, # bon-cioan-c5: nn.1-5 Coll. XXI, nn.6-10 Coll. XXII (nn.8-9 Collat. XVIII.);
             # anchors and blocks L 1-4 / R 5-10. Gutter 911.
    562: 6,  # bon-cioan-c5: n.1 Coll. XXII, nn.2-5 Coll. XXIII, n.6 Coll. XXIV; anchors L 1-3 /
             # R 4-6; blocks L 1-4 head / R 4 tail-6 (n.4 runs over the gutter). Gutter 1168.
    563: 10, # bon-cioan-c5: nn.1-6 Coll. XXIV, nn.7-10 Coll. XXV (Vers. 28. 25.); anchors L 1-6 /
             # R 7-10; blocks L 1-4 / R 5-10 (nn.5-6 print RIGHT, anchor LEFT). Gutter 920.
    564: 8,  # bon-cioan-c5: nn.1-4 Coll. XXV, nn.5-6 Annot. 19, n.7 Annot. 20, n.8 Annot. 21;
             # anchors L 1-4 / R 5-8; blocks L 1-3 / R 4-8 (n.4 prints RIGHT, anchors LEFT).
             # Gutter 1149 (16 px skew, one split). p. 565's register (nn.1-8) is bon-cioan-c6's:
             # Annot. 21 closes in its top band UNANCHORED; Cᴀᴘɪᴛᴜʟᴜᴍ VI. follows.
    565: 8,  # bon-cioan-c6: nn.1-8 Coll. XXVI (below Cᴀᴘɪᴛᴜʟᴜᴍ VI.; the top band is c5's
             # Annot. 21, unanchored). Anchors L 1-3 / R 4-8; blocks L 1-6 head / R 6 tail-8
             # (n.6 runs over the gutter); n.8 (Bernard / Manipulus florum) runs over the
             # page onto the head of p. 566's left block. Gutter 896.
    566: 8,  # bon-cioan-c6: nn.1-3 Coll. XXVI, nn.4-8 Coll. XXVII; anchors L 1-5 / R 6-8;
             # blocks L (p.565 n.8 tail) 1-3 / R 4-8. Gutter 1180.
    567: 9,  # bon-cioan-c6: nn.1-2 Coll. XXVII, n.3 Annot. 22 (Collat. XVI.), n.4 Annot. 23
             # (Collat. XXIV.), nn.5-9 Coll. XXVIII; anchors and blocks L 1-4 / R 5-9. Gutter 893.
    568: 8,  # bon-cioan-c6: nn.1-3 Coll. XXVIII, nn.4-8 Coll. XXIX; anchors L 1-5 / R 6-8;
             # blocks L 1-2 / R 3-8. Gutter 1175.
    569: 7,  # bon-cioan-c6: nn.1-3 Coll. XXIX, n.4-7 Annot. 24-27; anchors L 1-4 / R 5-7;
             # blocks L 1-3 / R 4-7. LEAF EDGE: Cᴀᴘɪᴛᴜʟᴜᴍ VII. opens at the head of p. 570.
             # Gutter 899.
    570: 7,  # bon-cioan-c7: nn.1-3 Coll. XXX, nn.4-7 Coll. XXXI (below Cᴀᴘɪᴛᴜʟᴜᴍ VII. at the
             # head of the leaf; nothing inherited). Anchors L 1-3 / R 4-7; blocks L 1-4 /
             # R 5-7 (n.4 prints LEFT, anchors RIGHT). Gutter 1168.
    571: 9,  # bon-cioan-c7: nn.1-9 Coll. XXXI; anchors L 1-6 / R 7-9; blocks L 1-5 / R 6-9
             # (n.6 prints RIGHT, anchors LEFT). n.1 prints `Exod. 3, 8.` for Exod. 23:8
             # (bracketed). Gutter 893 top / 903 foot (10 px skew, one split).
    572: 10, # bon-cioan-c7: nn.1-8 Coll. XXXII, n.9 Annot. 28, n.10 Annot. 29; anchors and
             # blocks L 1-5 / R 6-10. Gutter 1186.
    573: 9,  # SHARED: bon-cioan-c7 owns nn.1-4 (n.1 Annot. 30, nn.2-3 Annot. 31, n.4 Annot. 32
             # `Collat. XXXI.`); nn.5-9 anchor in Coll. XXXIII ¶¶ 1-3 below the full-measure
             # Cᴀᴘɪᴛᴜʟᴜᴍ VIII. and are bon-cioan-c8's (FULLY OWNED once c8 landed:
             # c8 re-derived nn.5-9 by anchor, n.5 at Coll. XXXIII ¶1 cum dicit).
             # Blocks L 1-5 / R 6-9. Gutter 923 (both regions, Cap. VII rows 0.06-0.38,
             # Cap. VIII rows 0.42-0.72).
    574: 9,  # bon-cioan-c8: nn.1-2 Coll. XXXIII, n.3 Annot. 33 (Collat. I.), nn.4-9 Coll.
             # XXXIV; anchors L 1-5 / R 6-9; blocks L 1-6 / R 7-9 (n.6 GUTTER runover).
             # n.4 prints `Vers. 26.` for John 8:16 (bracketed). Gutter 1153.
    575: 9,  # bon-cioan-c8: nn.1-3 Annot. 34, nn.4-9 Coll. XXXV; anchors and blocks
             # L 1-4 / R 5-9. Gutter 918 (916 top / 920 foot).
    576: 10, # bon-cioan-c8: nn.1-10 Coll. XXXV; anchors L 1-5 / R 6-10; blocks L 1-7 /
             # R 8-10 (n.7 GUTTER runover). Gutter 1150.
    577: 7,  # bon-cioan-c8: nn.1-3 Annot. 35, nn.4-5 Annot. 36, nn.6-7 Coll. XXXVI;
             # anchors L 1-4 / R 5-7; blocks L 1-5 / R 6-7. Gutter 902.
    578: 7,  # SHARED: bon-cioan-c8 owns nn.1-5 (Coll. XXXVI ¶¶ 3-6); nn.6-7 anchor in
             # Coll. XXXVII ¶ 1 below the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ IX. and are
             # bon-cioan-c9's (FULLY OWNED once c9 landed: n.6 anchors LEFT at
             # *sequitur infra*, n.7 RIGHT at *Sophoniae primo*; both print RIGHT).
             # Blocks L 1-4 / R 5-7. Gutter 1165 (Cap. VIII region, rows 0.06-0.50);
             # 1167 below (Cap. IX region, rows 0.56-0.75, re-profiled by c9).
    579: 10, # bon-cioan-c9: nn.1-10 Coll. XXXVII ¶¶ 2-6; anchors and blocks L 1-5 /
             # R 6-10. Gutter 918-919 (both halves).
    580: 8,  # bon-cioan-c9: nn.1-2 Coll. XXXVII ¶ 7, nn.3-8 Coll. XXXVIII ¶¶ 1-5;
             # anchors and blocks L 1-4 / R 5-8. n.4 prints `Ps. 39, 2` for Ps. 39:3
             # (bracketed). Gutter 1163 top / 1169 foot, one split.
    581: 8,  # SHARED: bon-cioan-c9 owns n.1 (Coll. XXXVIII ¶ 5, Habacuc secundo);
             # nn.2-8 anchor in Coll. XXXIX below the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ X. and
             # are bon-cioan-c10's (FULLY OWNED once c10 landed; anchors and blocks
             # L 2-4 / R 5-8). Blocks L 1-4 / R 5-8. Gutter 924 (rows 0.25-0.70).
    582: 12, # bon-cioan-c10: nn.1-12 Coll. XXXIX ¶¶ 4-8; anchors L 1-6 / R 7-12;
             # blocks L 1-5 / R 6-12 (n.6 prints R, anchors L). Gutter 1171.
    583: 13, # bon-cioan-c10: nn.1-11 Coll. XXXIX ¶¶ 9-12, nn.12-13 Coll. XL ¶¶ 1-2;
             # anchors L 1-8 / R 9-13; blocks L 1-7 / R 8-13. n.9 prints
             # `Psalm. 79, 1.` for Ps. 79:2 (bracketed). Gutter 915-917.
    584: 9,  # bon-cioan-c10: nn.1-9 Coll. XL ¶¶ 2-6; anchors L 1-5 / R 6-9; blocks
             # L 1-8 / R 8 tail-9 (n.8 GUTTER runover). Gutter 1171-1173.
    585: 11, # SHARED: bon-cioan-c10 owns nn.1-8 (Coll. XL ¶¶ 7-10; anchors L 1-4 /
             # R 5-8, blocks L 1-5 / R 6-8); nn.9-11 anchor in Annot. 37 below the
             # full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XI. and are bon-cioan-c11's (FULLY OWNED once
             # c11 landed; anchors L 9 / R 10-11, block R 9-11). Gutter 890-891
             # (Coll. XL, rows 0.06-0.45); 893 below.
    586: 8,  # bon-cioan-c11: nn.1-8 Annot. 37 ¶ 2 + Coll. XLI ¶¶ 1-5; anchors L 1-4 /
             # R 5-8; blocks L 1-5 / R 6-8 (n.5 prints L, anchors R). Gutter 1168-1169.
    587: 8,  # bon-cioan-c11: nn.1-8 Coll. XLI ¶¶ 6-7, Annot. 38; anchors L 1-4 / R 5-8;
             # blocks L 1-2 / R 2 tail-8 (n.2 GUTTER runover). Gutter 898-902.
    588: 11, # bon-cioan-c11: nn.1-11 Annot. 39 + Coll. XLII ¶¶ 1-5; anchors L 1-5 /
             # R 6-11; blocks L 1-8 / R 8 tail-11 (n.8 GUTTER runover). Gutter
             # 1168 top / 1178 foot (skew), one split.
    589: 9,  # bon-cioan-c11: nn.1-9 Coll. XLII ¶¶ 5-10; anchors and blocks L 1-4 /
             # R 5-9. Gutter 911-916.
    590: 9,  # bon-cioan-c11: nn.1-8 Coll. XLII ¶¶ 11-14, n.9 Coll. XLIII ¶ 1; anchors
             # L 1-5 / R 6-9; blocks L 1-4 / R 5-9. n.8 prints `Ps. 115, 5.` for
             # Ps. 115:15 (bracketed). Gutter 1157-1158.
    591: 8,  # bon-cioan-c11: nn.1-5 Coll. XLIII, nn.6-8 Coll. XLIV; anchors L 1-4 /
             # R 5-8; blocks L 1-4 / R 4 tail-8 (n.4 GUTTER runover). Gutter 915-917.
    592: 9,  # bon-cioan-c11: nn.1-6 Coll. XLIV ¶¶ 3-5, nn.7-9 Annot. 40-42; anchors
             # L 1-5 / R 6-9; blocks L 1-4 / R 5-9. Gutter 1155-1160.
    593: 8,  # SHARED: bon-cioan-c11 owns nn.1-6 (Annot. 42-44; anchors L 1-3 / R 4-6,
             # blocks L 1-5 / R 6); nn.7-8 anchor in Annot. 45 below the full-measure
             # Cᴀᴘɪᴛᴜʟᴜᴍ XII. and are bon-cioan-c12's (FULLY OWNED once c12 landed;
             # anchors L 7 / R 8, block R 7-8). Gutter 901 above the heading, 898 below.
    594: 9,  # bon-cioan-c12: nn.1-9 Annot. 46, Coll. XLV, Coll. XLVI ¶¶ 1-2; anchors
             # L 1-4 / R 5-9; blocks L 1-5 / R 6-9 (n.5 prints L, anchors R). Gutter
             # 1172-1176.
    595: 10, # bon-cioan-c12: nn.1-6 Coll. XLVI ¶¶ 3-4 + Annot. 47, nn.7-10 Coll. XLVII
             # ¶¶ 1-2; anchors L 1-6 / R 7-10; blocks L 1-7 / R 8-10 (n.7 prints L,
             # anchors R). Gutter 899-901.
    596: 11, # bon-cioan-c12: nn.1-8 Coll. XLVII ¶¶ 3-6, nn.9-11 Annot. 48-50; anchors
             # L 1-5 / R 6-11; blocks L 1-5 / R 5 tail-11 (n.5 GUTTER runover).
             # Gutter 1169 top / 1177 foot (skew), one split.
    597: 10, # SHARED: bon-cioan-c12 owns nn.1-2 (Annot. 51; anchors R 1-2, block L
             # 1-2); nn.3-10 anchor in Coll. XLVIII below the full-measure
             # Cᴀᴘɪᴛᴜʟᴜᴍ XIII. and are bon-cioan-c13's (FULLY OWNED once c13 landed;
             # anchors L 3-5 / R 6-10, blocks L 3-7 / R 8-10: nn.6-7 print L, anchor R).
             # Gutter 913-916.
    598: 9,  # bon-cioan-c13: nn.1-3 Coll. XLVIII ¶ 3 tail + Coll. XLIX ¶ 1, nn.4-9
             # Coll. XLIX ¶¶ 2-3 + Coll. L ¶ 1; anchors L 1-5 / R 6-9; blocks L 1-4 /
             # R 5-9 (n.5 prints R, anchors L). Gutter 1161.
    599: 9,  # bon-cioan-c13: nn.1-2 Coll. L ¶ 2, nn.3-9 Coll. LI ¶¶ 1-3; anchors
             # L 1-4 / R 5-9; blocks L 1-4 / R 5-9. Gutter 905.
    600: 11, # bon-cioan-c13: nn.1-11 Coll. LI ¶¶ 3-6; anchors L 1-6 / R 7-11;
             # blocks L 1-6 / R 7-11. Gutter 1166 top / 1170 foot.
    601: 9,  # SHARED: bon-cioan-c13 owns nn.1-8 (Coll. LI ¶ 6 tail, Annot. 52-56;
             # anchors L 1-4 / R 5-8, blocks L 1-5 / R 6-8: n.5 prints L, anchors R);
             # n.9 anchors in Coll. LII ¶ 2 below the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XIV. and
             # is bon-cioan-c14's (FULLY OWNED once c14 landed; anchor R at *Circa
             # primum nota*, entry last in the R block). Gutter 898 above / 900 below.
    602: 10, # bon-cioan-c14: nn.1-6 Coll. LII ¶¶ 2-4, nn.7-9 Annot. 57, n.10
             # Coll. LIII ¶ 1; anchors L 1-6 / R 7-10; blocks L 1-6 / R 7-10.
             # Gutter 1173 top / 1175 foot.
    603: 11, # bon-cioan-c14: nn.1-7 Coll. LIII ¶¶ 2-6, nn.8-11 Coll. LIV ¶¶ 2-4; anchors L 1-6 / R 7-11; blocks L 1-6 / R 7-11.
             # Gutter 896 top / 898 foot.
    604: 10, # SHARED: bon-cioan-c14 owns nn.1-2 (Coll. LIV ¶ 5, both anchored in the
             # R column, both printed in the L block); n.3 anchors on the full-measure
             # Cᴀᴘɪᴛᴜʟᴜᴍ XV. Surgite, eamus hinc.³ heading and nn.4-10 in Annot. 58-61:
             # bon-cioan-c15's (FULLY OWNED once c15 landed; blocks L 1-5 / R 6-10,
             # c15's nn.6-7 anchor L, print R). Gutter 1174 above / 1180 below the heading.
    605: 11, # SHARED: bon-cioan-c15 owns nn.1-7 (Annot. 62 tail-65; anchors L 1-3 /
             # R 4-7, blocks L 1-6 / R 7-11: nn.4-6 anchor R, print L); nn.8-11 anchor in
             # Annot. 66 and Coll. LV below the full-measure, unanchored Cᴀᴘɪᴛᴜʟᴜᴍ XVI.
             # and are bon-cioan-c16's (FULLY OWNED once c16 landed; c16's nn.8-9 anchor L,
             # nn.10-11 anchor R, all four print R). Gutter 904 above / 906 below the heading.
    606: 10, # bon-cioan-c16: nn.1-2 Coll. LVI ¶ 1, nn.3-5 LVI ¶ 2, nn.6-9 LVI ¶ 3,
             # n.10 Coll. LVII ¶ 1; anchors L 1-4 / R 5-10; blocks L 1-5 / R 6-10
             # (n.5 anchors R, prints L). Gutter 1162.
    607: 11, # bon-cioan-c16: nn.1-3 Coll. LVII ¶¶ 2-3, nn.4-11 Coll. LVIII; anchors
             # L 1-6 / R 7-11; blocks L 1-4 / R 5-11 (nn.5-6 anchor L, print R). Gutter 892.
    608: 7,  # bon-cioan-c16: nn.1-3 Coll. LIX, nn.4-7 Coll. LX ¶¶ 2-4; anchors L 1-3 /
             # R 4-7; blocks L 1-4 / R 5-7 (n.4 anchors R, prints L). Gutter 1174.
    609: 10, # SHARED: bon-cioan-c16 owns n.1 (Coll. LX ¶ 5, top band, anchor L); n.2
             # anchors on the full-measure Cᴀᴘɪᴛᴜʟᴜᴍ XVII. Haec locutus est Iesus.² heading
             # and nn.3-10 in Coll. LXI: bon-cioan-c17's (FULLY OWNED once c17 landed;
             # c17's anchors L 2-6 / R 7-10, nn.5-6 anchor L, print R).
             # Blocks L 1-4 / R 5-10; n.4 runs over the gutter (c17's). Gutter 892 top band,
             # 897 below the heading.
    610: 11, # bon-cioan-c17: nn.1-5 Coll. LXI ¶ 6, nn.6-7 ¶ 7, nn.8-11 ¶ 8; anchors
             # L 1-5 / R 6-11; blocks L 1-6 / R 7-11 (n.6 anchors R, opens L and runs over
             # the gutter); n.11 runs over the PAGE onto the head of p. 611's L block. Gutter 1170.
    611: 8,  # SHARED: bon-cioan-c17 owns nn.1-7 (n.1 Annot. 67's lemma, nn.2 Annot. 67,
             # nn.3-7 Coll. LXII; anchors L 1-3 / R 4-7; blocks L [p.610 n.11 tail] 1-3 /
             # R 4-8); n.8 anchors in Annot. 68 below the full-measure, unanchored
             # Cᴀᴘɪᴛᴜʟᴜᴍ XVIII. and is bon-cioan-c18's (FULLY OWNED once c18 landed). Gutter 898
             # above the heading, 893 below it.
    612: 7,  # bon-cioan-c18: n.1 Annot. 68, nn.2-4 Coll. LXIII ¶¶ 1-2, nn.5-7 ¶¶ 2-4; anchors
             # L 1-4 / R 5-7; blocks L 1-4 / R 5-7. Gutter 1183.
    613: 9,  # bon-cioan-c18: nn.1-4 Coll. LXIV ¶¶ 2-4, nn.5-9 Coll. LXV ¶¶ 2-4; anchors
             # L 1-4 / R 5-9; blocks L 1-4 / R 5-9. Gutter 920.
    614: 9,  # bon-cioan-c18: nn.1-2 Coll. LXV ¶¶ 5-6, nn.3-9 Coll. LXVI ¶¶ 1-2; anchors
             # L 1-3 / R 4-9; blocks L 1-5 / R 6-9 (nn.4-5 anchor R, print L). Gutter 1153.
    615: 10, # SHARED: bon-cioan-c18 owns nn.1-4 (Coll. LXVI ¶ 3, top band; anchors L 1-2 /
             # R 3-4, all printed in the L block); n.5 anchors on the full-measure, ANCHORED
             # Cᴀᴘɪᴛᴜʟᴜᴍ XVIII. et XIX. Tunc ergo apprehendit Pilatus Iesum.⁵ and nn.6-10 in the
             # Introductio and Coll. LXVII: bon-cioan-c18-19's (FULLY OWNED once c18-19 landed).
             # Blocks L 1-5 / R [n.5 tail] 6-10; n.5 runs over the gutter (c18-19's). Gutter 910
             # in the top band, 916 below the joint heading.
    616: 9,  # bon-cioan-c18-19: nn.1-4 Coll. LXVII ¶¶ 3-5, nn.5-9 Coll. LXVIII ¶¶ 1-3; anchors
             # L 1-6 / R 7-9; blocks L 1-6 / R 7-9. Gutter 1161.
    617: 11, # bon-cioan-c18-19: nn.1-7 Coll. LXVIII ¶¶ 4-7, nn.8-11 Coll. LXIX ¶¶ 1-4; anchors
             # L 1-7 / R 8-11; blocks L 1-6 / R 7-11 (n.7 anchors L, prints R). Gutter 904.
    618: 8,  # bon-cioan-c18-19: nn.1-5 Coll. LXX ¶¶ 1-3, nn.6-7 Annot. 69, n.8 Coll. LXXI ¶ 1;
             # anchors L 1-4 / R 5-8; blocks L 1-4 / R [n.4 tail] 5-8 (n.4 runs over the
             # gutter). Gutter 1162. No Cᴀᴘɪᴛᴜʟᴜᴍ XX. on this leaf.
    619: 9,  # SHARED: bon-cioan-c18-19 owns nn.1-5 (Coll. LXXI ¶¶ 1-4; anchors L 1-3 / R 4-5,
             # all printed in the L block; n.5 runs over the gutter); nn.6-9 anchor in Annot. 70
             # below the full-measure, UNANCHORED Cᴀᴘɪᴛᴜʟᴜᴍ XX. Una autem Sabbati. and are
             # bon-cioan-c20's (re-derived by anchor: L 6-7 / R 8-9, all printed in the R block).
             # Gutter 908 above the heading, 906 below it.
    620: 10, # bon-cioan-c20: nn.1-3 Coll. LXXII ¶ 1, nn.4-6 ¶ 2, nn.7-10 Coll. LXXIII ¶¶ 1-2;
             # anchors L 1-5 / R 6-10; blocks L 1-2 / R 3-10 (nn.3-5 anchor L, print R). Gutter 1147.
    621: 7,  # bon-cioan-c20: nn.1-3 Coll. LXXIII ¶¶ 3 (first)-4, n.4 ¶ 5, nn.5-7 Coll. LXXIV ¶¶ 1-3;
             # anchors L 1-2 / R 3-7; blocks L 1-3 / R 4-7 (n.3 anchors R, prints L). Gutter 921.
    622: 10, # SHARED: bon-cioan-c20 owns nn.1-8 (Coll. LXXIV ¶¶ 3-5 L 1-5, Annot. 71-72 R 6-8)
             # above the full-measure, UNANCHORED Cᴀᴘɪᴛᴜʟᴜᴍ XXI. Postea manifestavit se iterum.;
             # nn.9-10 anchor in Annot. 73 ¶ 1 below it (L 9 / R 10, both printed in the R block)
             # and are bon-cioan-c21's (re-derived by anchor). Gutter 1166 above the heading,
             # 1165 below it.
    623: 9,  # bon-cioan-c21: nn.1-5 Coll. LXXV ¶¶ 1-3 (L), nn.6-9 ¶¶ 3-4 (R); blocks L 1-4 /
             # R 5-9 (n.5 anchors L, prints R). Gutter 913.
    624: 8,  # bon-cioan-c21: nn.1-3 Coll. LXXV ¶¶ 5-6 (L), nn.4-8 Coll. LXXVI ¶¶ 2-3 (R);
             # blocks L 1-3 / R 4-8. Gutter 1158.
    625: 9,  # bon-cioan-c21: nn.1-6 Coll. LXXVI ¶¶ 4-6 (L), nn.7-9 ¶ 6, Annot. 74, 76 (R);
             # blocks L 1-5 / R [n.5 tail] 6-9 (n.5 runs over the gutter; n.6 anchors L,
             # prints R). Gutter 903.
    626: 8,  # bon-cioan-c21: nn.1-3 Annot. 77-78, Coll. LXXVII lemma (L), nn.4-8 Coll. LXXVII
             # ¶¶ 2-5 (R); blocks L 1-4 / R [n.4 tail] 5-8 (n.4 runs over the gutter).
             # Gutter 1148.
    627: 10, # bon-cioan-c21: nn.1-5 Coll. LXXVII ¶¶ 6-8 (L), nn.6-10 ¶¶ 9-11 (R); blocks
             # L 1-5 / R [n.5 tail] 6-10 (n.5 runs over the gutter). Gutter 917.
    628: 11, # bon-cioan-c21: nn.1-6 Coll. LXXVIII ¶¶ 1-3, Coll. LXXIX ¶ 2 (L), nn.7-11
             # Coll. LXXIX ¶¶ 2-5 (R); blocks L 1-5 / R 6-11 (n.6 anchors L, prints R).
             # Gutter 1152.
    629: 11, # bon-cioan-c21: nn.1-4 Coll. LXXIX ¶¶ 6-7 (L), nn.5-11 ¶¶ 9-11 (R); blocks
             # L 1-5 / R 6-11 (n.5 anchors R, prints L). Gutter 925.
    630: 12, # bon-cioan-c21: nn.1-5 Coll. LXXIX ¶¶ 11-13 (L), nn.6-12 ¶¶ 13-15 (R); blocks
             # L 1-6 / R 7-12 (n.6 anchors R, prints L). Gutter 1128.
    631: 9,  # bon-cioan-c21: nn.1-5 Coll. LXXIX ¶¶ 15-17 (L), nn.6-9 ¶¶ 17-18, Annot. 79
             # (R); blocks L 1-5 / R 6-9. Gutter 939.
    632: 7,  # SHARED: bon-cioan-c21 owns nn.1-3 (Annot. 79's close, top band of both
             # columns: L 1 / R 2-3, all printed in the L block; n.3 = codex C's Finitur.
             # Amen. + schema + index rerum, in full) above the full-measure, ANCHORED
             # APPENDIX.⁴; nn.4-7 are bon-cioan-app's (n.4 the heading's, opens L, runs over
             # the gutter into R; n.5 Annot. 1 lucet, n.6 undecimo, both anchor L / print R;
             # n.7 Coll. I ¶ 2, R). Gutter below the heading 1133.
    633: 12, # bon-cioan-app: nn.1-6 Coll. I ¶¶ 3-4, Coll. II opening + ¶ 1 (L), nn.7-12
             # Coll. II ¶¶ 2-5 (R); blocks L 1-7 / R [n.7 tail] 8-12 (n.7 anchors R,
             # prints L, gutter runover). Gutter 925.
    634: 6,  # bon-cioan-app: nn.1-4 Coll. II ¶ 5 tail, Annot. 2 (L), nn.5-6 Annot. 2 ¶ 2
             # (R); blocks L 1-6 / R [n.6 tail] (n.6 = the cod. B collation Vigilate in
             # orationibus, in full, gutter runover). Gutter 1142. THE WORK'S LAST LEAF.
}

# Tome VII (pdf = printed + 26, 300 dpi native). Commentarius in Evangelium
# S. Lucae, pp. 3-604; chunks from manual-review/lucam-chunk-manifest.tsv.
KNOWN_TOTALS_VOL7 = {
    # Commentarius in Evangelium S. Lucae (pp. 3-604). Prooemium = bon-luc-prooem (pp. 3-7).
    3: 7,    # bon-luc-prooem. Display heading PROOEMIUM / COMMENTARII IN LUCAM UNANCHORED. Anchors L 1-3 / R 4-7;
             # blocks L 1-4 head / R 4 tail + 5-7, n.4 RUNS OVER the gutter. Gutter 1167 (profiled below the heading).
    4: 12,   # bon-luc-prooem. Anchors L 1-7 / R 8-12; blocks L 1-8 head / R 8 tail + 9-12, n.8 RUNS OVER the gutter.
             # Gutter 1260.
    5: 8,    # bon-luc-prooem. Anchors L 1-5 / R 6-8; blocks L 1-4 / R 5-8 (n.5 prints RIGHT, anchor LEFT). Gutter 1178.
    6: 7,    # bon-luc-prooem. Anchors L 1-3 / R 4-7; blocks L 1-5 head / R 5 tail + 6-7 (n.4 prints LEFT, anchor RIGHT;
             # n.5 RUNS OVER the gutter). Gutter 1276.
    7: 10,   # FULL leaf count. bon-luc-prooem owns n.1 only (anchor L, *primo*, above the in-column PROLOGUS SANCTI
             # HIERONYMI heading); nn.2-10 are bon-luc-prol's (n.2 anchored ON that heading, nn.3-10 in the Prologus
             # and its Expositio). Gutter 1170 (one region; the heading is in-column).
             # Re-read at bon-luc-prol: the two readings AGREE (10; n.2 on the heading, nn.3-5 L, nn.6-10 R).
             # Blocks L 1-4 / R 5-10, no runover.
    8: 9,    # bon-luc-prol. Anchors L 1-3 / R 4-9; blocks L 1-7 head / R 7 tail + 8-9 (nn.4-6 print LEFT, anchor
             # RIGHT; n.7 RUNS OVER the gutter). Gutter 1274.
    9: 7,    # bon-luc-prol. Anchors L 1-5 / R 6-7; blocks L 1-5 head / R 5 tail + 6-7 (n.5 RUNS OVER the gutter).
             # n.7 RUNS OVER THE PAGE: its tail opens p.10's LEFT block unnumbered. Gutter 1174.
    10: 6,   # bon-luc-prol. Left block opens with p.9 n.7's tail (unnumbered), then nn.1-2 head; R 2 tail + 3-6
             # (n.2 RUNS OVER the gutter; nn.3-4 print RIGHT, anchor LEFT). Anchors L 1-4 / R 5-6. Gutter 1267.
    11: 7,   # FULL leaf count. bon-luc-prol owns nn.1-3 (anchors in expositio para.11's tail ABOVE the display stack
             # COMMENTARIUS / IN EVANGELIUM S. LUCAE / Capitulum I.: n.1 L *edere*, nn.2-3 R *caritatis*, *nono*);
             # nn.4-7 anchor BELOW the stack (PROLOGUS EVANGELISTAE, c.1 paras 1-3) and are bon-luc-c1-v1-4's.
             # Blocks L 1-4 head / R 4 tail + 5-7 (n.4 RUNS OVER the gutter: c1-v1-4's to ledger). Gutter, top
             # region (rows 0.045-0.185): text edges 1148 | 1206, rule ~1180, ~1178; the default 1179/62 px window
             # sits on the c.1 region below the stack and is that region's value, not checked here.
             # Re-read at bon-luc-c1-v1-4: the two readings AGREE (7; nn.4-7 here: n.4 L *Hieronymi*,
             # n.5 R *in nobis*, nn.6-7 R *primo*/*primo*). c.1 region (rows 0.41-0.78) gutter 1180
             # (band 1149-1211, 63 px, island 1178-1183): the default confirmed for that region.
    12: 9,   # FULL leaf count. bon-luc-c1-v1-4 owns nn.1-7 (anchors L 1-4 in paras 4-5, R 5-7 in para 6, all
             # above the in-column DIVISIO GENERALIS heading at ~0.69); nn.8-9 are bon-luc-c1-v5-17's (n.8
             # anchored ON DIVISIO GENERALIS, n.9 para 7 *supra*). Blocks L 1-8 head / R 8 tail + 9 (n.8 RUNS
             # OVER the gutter: c1-v5-17's to ledger). Gutter 1268 (edges 1236 | 1300, rule 1266-1270).
             # Re-read at bon-luc-c1-v5-17: the two readings AGREE (9; n.8 ON the heading, n.9 *supra* in
             # para 7, both R). The heading's line measures at ~0.54 of the leaf by row profile (the ~0.69 above
             # is an overview-scale position). n.8's runover (*...editionem 1, quae vix* | *unquam a Vat.*)
             # ledgered by c1-v5-17.
    13: 10,  # bon-luc-c1-v5-17. Anchors L 1-4 (the heading cascade's divisio text) / R 5-10; blocks L 1-7 head /
             # R 7 tail + 8-10 (nn.5-6 print LEFT, anchor RIGHT; n.7 RUNS OVER the gutter). n.10 RUNS OVER THE
             # PAGE: its tail (*...saepe numero propter Sabbatum*) opens p.14's LEFT block unnumbered.
             # Gutter 1140: the default 1154 on a 24 px run REJECTED (the cascade's centred headings sit in the
             # left column); rows 0.40-0.75 band 1111-1169 (59 px), centre-rule island 1136-1142.
    14: 12,  # bon-luc-c1-v5-17. Left block opens with p.13 n.10's tail, then nn.1-3; R 4-12. Anchors L 1-6 /
             # R 7-12 (nn.4-6 print RIGHT, anchor LEFT). No gutter runover. Gutter 1278 (default, 61 px).
    15: 9,   # bon-luc-c1-v5-17. Anchors L 1-5 / R 6-9; blocks L 1-5 / R 6-9, no runover. Gutter 1176 (default,
             # 58 px).
    16: 10,  # bon-luc-c1-v5-17. Anchors L 1-5 / R 6-10; blocks L 1-8 head / R 8 tail + 9-10 (nn.6-8 print LEFT,
             # anchor RIGHT; n.8 RUNS OVER the gutter). n.8 carries the Corrigenda addendum (t. VII p. 858,
             # "p. 16 col. 2 notes l. 2": *vel exigentiam veritatis*), the second line of the RIGHT block.
             # Gutter 1281 (default, 60 px).
    17: 9,   # FULL leaf count. bon-luc-c1-v5-17 owns nn.1-7 (anchors L 1-4 in paras 26-28, R 5-7 in para 28,
             # all above the 17R rubric *Tertio describitur promissionis confirmatio quadrupliciter.*); nn.8-9
             # anchor BELOW it (n.8 para 29 *ibi*, n.9 para 30 *primo*, both R) and are bon-luc-c1-v18-25's.
             # Blocks L 1-4 / R 5-9, no runover. Gutter 1179: default 1176 on a 35 px run; rows 0.06-0.60 band
             # 1152-1207 (56 px), 24 windows 1177-1182, rule island 1171-1188.
             # Re-read at bon-luc-c1-v18-25: the two readings AGREE (9; n.8 para 29 *ibi*, n.9 para 30
             # *primae ad Corinthios primo*, both 17R below the rubric, both printed last in the RIGHT block).
    18: 7,   # bon-luc-c1-v18-25. Anchors L 1-3 / R 4-7; blocks L 1-5 head / R 5 tail + 6-7 (n.4 prints LEFT,
             # anchor RIGHT; n.5 RUNS OVER the gutter). Left block opens numbered at n.1. Gutter 1269 (default,
             # 59 px).
    19: 6,   # bon-luc-c1-v18-25. Anchors L 1-3 / R 4-6; blocks L 1-5 / R 6 (nn.4-5 print LEFT, anchor RIGHT).
             # No runover. Gutter 1175 (default, 62 px).
    20: 10,  # FULL leaf count. bon-luc-c1-v18-25 owns nn.1-6 (anchors all LEFT, paras 36-39, above the 20R
             # rubric *Tria dicuntur etiam de conceptu Salvatoris.*); nn.7-10 anchor BELOW it (n.7 para 40
             # *Bernardus*, n.8 para 40 *ibi*, n.9 para 41 *Martius*, n.10 para 41 *conditus*, all R) and are
             # bon-luc-c1-v26-38's. Blocks L 1-9 head / R 9 tail + 10 (n.9 RUNS OVER the gutter: c1-v26-38's
             # to ledger). nn.7-10 read at overview scale for the hand-off only. Gutter 1277 (default, 60 px).
             # Re-read at bon-luc-c1-v26-38: the two readings AGREE (10; nn.7-10 here, all 20R below the
             # rubric). n.9's gutter runover (*...Inferius allegatur Isai.* | *66, 22. seq.*) ledgered by c1-v26-38.
    21: 10,  # bon-luc-c1-v26-38. Anchors L 1-5 / R 6-10; blocks L 1-5 head / R 5 tail + 6-10 (n.5 RUNS OVER
             # the gutter). n.10 RUNS OVER THE PAGE: its tail (*Matthaeo: Mariam plerique...*) opens p.22's LEFT
             # block unnumbered. Gutter 1185.
    22: 9,   # bon-luc-c1-v26-38. Left block opens with p.21 n.10's tail, then nn.1-2; R 3-9 (n.3 prints RIGHT,
             # anchor LEFT). Anchors L 1-3 / R 4-9. Corrigenda site (para 45 *de virgine et Deo*) is col.1 l.15
             # on the plate (the Corrigenda says l.14). Gutter 1266.
    23: 11,  # bon-luc-c1-v26-38. Anchors L 1-5 / R 6-11; blocks L 1-5 / R 6-11, no runover. Gutter 1178.
    24: 8,   # bon-luc-c1-v26-38. Anchors L 1-4 / R 5-8; blocks L 1-4 / R 5-8, no runover. Gutter 1269.
    25: 12,  # bon-luc-c1-v26-38. Anchors L 1-5 / R 6-12; blocks L 1-5 head / R 5 tail + 6-12 (n.5 RUNS OVER
             # the gutter). Gutter 1165.
    26: 9,   # bon-luc-c1-v26-38. Anchors L 1-4 / R 5-9; blocks L 1-7 head / R 7 tail + 8-9 (nn.5-7 print LEFT,
             # anchor RIGHT; n.7 RUNS OVER the gutter). Gutter 1284.
    27: 11,  # FULL leaf count. bon-luc-c1-v26-38 owns nn.1-6 (anchors L 1-5 in paras 69-70, n.6 R at para 70's
             # closing *opportuno*, above the t3 cascade *Secundo, de gratiarum actione pro utraque conceptione.*);
             # nn.7-11 anchor BELOW it (paras 71-72, all R) and are bon-luc-c1-v39-45's. Blocks L 1-4 / R 5-11
             # (n.5 prints RIGHT, anchor LEFT), no runover; left block opens numbered. Gutter 1171.
             # Re-read at bon-luc-c1-v39-45: the two readings AGREE (11; nn.7-11 here: para 71 *ibi* n.7,
             # *effectu* n.8, *ibi* n.9, *ibi* n.10, *ibi* n.11, all 27R below the cascade).
    28: 12,  # bon-luc-c1-v39-45. Anchors L 1-7 / R 8-12; blocks L 1-6 / R 7-12 (n.7 prints RIGHT, anchor LEFT),
             # no runover. Gutter 1298.
    29: 10,  # bon-luc-c1-v39-45. Anchors L 1-4 / R 5-10; blocks L 1-9 head / R 9 tail + 10 (nn.5-9 print LEFT,
             # anchor RIGHT; n.9 RUNS OVER the gutter). Gutter 1159.
    30: 10,  # FULL leaf count. bon-luc-c1-v39-45 owns nn.1-7 (anchors L 1-5 in paras 82-84, R 6-7 in para 85,
             # above the t4 *Secundo subditur canticum laetitiae.* at ~0.35 of 30R); nn.8-10 anchor BELOW it
             # (n.8 para 86 *ibi*, n.9 para 87 *eius*, n.10 para 87 *tertio*, all R) and are bon-luc-c1-v46-56's.
             # Blocks L 1-5 / R 6-10, no runover. Gutter 1293 (auto 54 px; profile band 1261-1325 confirms).
             # Re-read at bon-luc-c1-v46-56: the two readings AGREE (10; nn.8-10 here: para 86 *ibi* n.8,
             # para 87 *eius* n.9 inside the Ps. 146:5 quotation, para 87 *tertio* n.10, all 30R below the t4).
    31: 10,  # bon-luc-c1-v46-56. Anchors L 1-6 / R 7-10; blocks L 1-7 head / R 7 tail + 8-10 (n.7 RUNS OVER
             # the gutter). Gutter 1160 (default, 61 px).
    32: 9,   # bon-luc-c1-v46-56. Anchors L 1-5 / R 6-9; blocks L 1-2 head / R 2 tail + 3-9 (nn.3-5 print
             # RIGHT, anchor LEFT; n.2 RUNS OVER the gutter). Gutter 1287 (default, 60 px).
    33: 10,  # bon-luc-c1-v46-56. Anchors L 1-6 / R 7-10; blocks L 1-5 / R 6-10 (n.6 prints RIGHT, anchor LEFT),
             # no runover. Gutter 1169 (default 1167 on 56 px; profile rows 0.40-0.75 band 1140-1198, island
             # 1163-1173, confirms within 2 px).
    34: 9,   # FULL leaf count. bon-luc-c1-v46-56 owns nn.1-8 (anchors L 1-3 in paras 100-101, R 4-8 in paras
             # 101-103, all above the t4 *De gratiarum actione pro ortu praecursoris dicuntur tria.* at ~0.56
             # of 34R); n.9 anchors BELOW it (para 104 *ibi*, R) and is bon-luc-c1-v57-66's. Blocks L 1-5
             # head / R 5 tail + 6-9 (n.5 RUNS OVER the gutter: c1-v46-56's to ledger). Gutter 1284: default
             # 1290 on 58 px; profile rows 0.10-0.55 band 1255-1312, island 1280-1289 (24 windows 1283-1286).
             # Re-read at bon-luc-c1-v57-66: the two readings AGREE (9; n.9 para 104 *ibi*, 34R below the t4).
    35: 10,  # bon-luc-c1-v57-66. Anchors L 1-6 / R 7-10; blocks L 1-6 / R 7-10, no runover. Gutter 1166
             # (default 1163 on 58 px; profile rows 0.15-0.75 band 1137-1195, island 1161-1171).
    36: 9,   # bon-luc-c1-v57-66. Anchors L 1-5 / R 6-9; blocks L 1-5 head / R 5 tail + 6-9 (n.5 RUNS OVER
             # the gutter). Gutter 1288 (default 1292 on 59 px; profile band 1260-1317, island 1283-1293).
    37: 13,  # bon-luc-c1-v57-66. Anchors L 1-7 / R 8-13; blocks L 1-5 / R 6-13 (nn.6-7 print RIGHT, anchor
             # LEFT), no runover. Gutter 1156: default 1163 on 47 px; profile rows 0.15-0.75 band 1127-1184,
             # island 1151-1160 (windows 1155-1156).
    38: 12,  # FULL leaf count. bon-luc-c1-v57-66 owns n.1 only (para 118 *Ezechielis tertio*, 38L, above the
             # t4 *De laude et gratiarum actione ponuntur duo.* at ~0.28); nn.2-12 anchor BELOW it (n.2 para
             # 119 *ibi*) and are bon-luc-c1-v67-80's. Blocks L 1-7 / R 8-12; n.12 does not finish on the leaf
             # (*...Cuius nominis impositio [Israel pro*): a page-crossing runover onto p.39, c1-v67-80's to
             # ledger. Gutter 1294 (default 62 px; profile band 1264-1325, island 1293-1297).
             # Re-read at bon-luc-c1-v67-80: the two readings AGREE (12; n.1 theirs, nn.2-12 mine; anchors
             # L 2-6 / R 7-12, n.7 prints LEFT; n.12's tail opens p.39's left block unnumbered).
    39: 9,   # bon-luc-c1-v67-80. Anchors L 1-5 / R 6-9; blocks L (p.38 n.12 tail) + 1-4 head / R 4 tail +
             # 5-9 (n.4 RUNS OVER the gutter). Gutter 1141 (default 1138 on 58 px; profile rows 0.10-0.70
             # band 1114-1171, island 1138-1147, windows 1140-1143).
    40: 9,   # bon-luc-c1-v67-80. Anchors L 1-5 / R 6-9; blocks L 1-6 head / R 6 tail + 7-9 (n.6 RUNS OVER
             # the gutter, prints LEFT, anchors RIGHT). Gutter 1292 (default 1297 on 59 px; band 1264-1318,
             # island 1284-1298, windows 1290-1293).
    41: 10,  # bon-luc-c1-v67-80. Anchors L 1-5 / R 6-10; blocks L 1-6 / R 7-10 (n.6 prints LEFT, anchors
             # RIGHT), no runover. Gutter 1153 (default 1156 on 48 px; band 1123-1183, island 1150-1156).
    42: 12,  # bon-luc-c1-v67-80. Anchors L 1-5 / R 6-12; blocks L 1-6 / R 7-12 (n.6 prints LEFT, anchors
             # RIGHT), no runover. Gutter 1309 (default 1308 on 54 px; band 1279-1340, island 1308-1312).
    43: 8,   # FULL leaf count (Cap. I / Cap. II). bon-luc-c1-v67-80 owns nn.1-7 (anchors L 1-3 in paras
             # 141-143, R 4-7 in para 144, all ABOVE the full-measure CAPITULUM II. at ~0.59); n.8 (*Cfr.
             # supra c. 1. n. 7.*) anchors in Cap. II's opening and is bon-luc-c2-v1-7's. Blocks L 1-4 head /
             # R 4 tail + 5-8 (n.4 RUNS OVER the gutter: c1-v67-80's to ledger). Gutter 1140 for the region
             # above CAPITULUM II. (rows 0.06-0.56, windows 1139-1142); the region below is the next chunk's.
             # Re-read at bon-luc-c2-v1-7: the two readings AGREE (8; nn.1-7 theirs, n.8 mine at para 1's
             # *capitulo*, 43R, entry last in the RIGHT block). Gutter 1135 for the region below the heading
             # (rows 0.66-0.72, step 3 alone: band 1104-1167, island 1135-1137).
    44: 9,   # bon-luc-c2-v1-7. Anchors L 1-5 / R 6-9; blocks L 1-7 head / R 7 tail + 8-9 (n.7 RUNS OVER the
             # gutter). Gutter 1285 (default 1285 on 61 px; band 1254-1317, island 1283-1287).
    45: 9,   # bon-luc-c2-v1-7. Anchors L 1-5 / R 6-9; blocks L 1-6 / R 7-9 (n.6 prints LEFT, anchors RIGHT),
             # no runover. Gutter 1167 (default 1160 on 49 px; rows 0.20-0.45 band 1137-1199, island 1165-1170).
    46: 9,   # bon-luc-c2-v1-7. Anchors L 1-4 / R 5-9; blocks L 1-7 head / R 7 tail + 8-9 (nn.5-7 print LEFT,
             # anchor RIGHT; n.7 RUNS OVER the gutter). Gutter 1263 (default 1269 on 57 px; band 1236-1289).
    47: 9,   # bon-luc-c2-v1-7. Anchors L 1-5 / R 6-9; blocks L 1-6 head / R 6 tail + 7-9 (n.6 prints LEFT,
             # anchors RIGHT, RUNS OVER the gutter). Gutter 1166 (default 1174 on 50 px; band 1135-1196).
    48: 10,  # FULL leaf count (vv. 1-7 / vv. 8-14). bon-luc-c2-v1-7 owns nn.1-3 (48L, paras 15-16, ABOVE the t4
             # *Qualiter Christi nativitas sit ab Angelis denuntiata per tria.* at ~0.47); nn.4-10 anchor below it
             # (n.4 para 17 *ibi*) and are bon-luc-c2-v8-14's. Blocks L 1-6 head / R 6 tail + 7-10 (n.6 RUNS OVER
             # the gutter: c2-v8-14's to ledger). Gutter 1270 for 48L above the t4 (rows 0.20-0.45, band
             # 1241-1298); the region below is the next chunk's to profile.
             # Re-read at bon-luc-c2-v8-14: the two readings AGREE (10; nn.1-3 theirs, nn.4-10 mine: L 4-5 in
             # paras 17-18, R 6-10 in paras 19-20). n.6 RUNS OVER the gutter (ledgered there). Gutter 1280 for
             # the region BELOW the t4 (rows 0.50-0.75, windows 1279-1282, band 1251-1310, island 1277-1284).
    49: 13,  # bon-luc-c2-v8-14. Anchors L 1-7 (paras 21-23) / R 8-13 (paras 23-24); blocks L 1-6 head / R 6
             # tail + 7-13 (n.6 RUNS OVER the gutter; n.7 prints RIGHT, anchors LEFT). Gutter 1178 (default 1178
             # on 62 px; rows 0.20-0.50 band 1146-1207 -> 1176, rows 0.50-0.80 band 1148-1210 -> 1179).
    50: 12,  # bon-luc-c2-v8-14. Anchors L 1-6 (paras 24-26) / R 7-12 (paras 26-28); blocks L 1-7 / R 8-12
             # (n.7 prints LEFT, anchors RIGHT), no runover. Gutter 1269 (default 1269 on 59 px; two regions
             # 1268 / 1269, band 1237-1300).
    51: 13,  # FULL leaf count (vv. 8-14 / vv. 15-20). bon-luc-c2-v8-14 owns nn.1-12 (anchors L 1-8 in paras
             # 29-30, R 9-12 in paras 30-31, all ABOVE the t4 *Qualiter Christi nativitas sit per pastores
             # divulgata.* at ~0.55 of 51R); n.13 (para 32 *ibi*, below the t4) is bon-luc-c2-v15-20's.
             # Blocks L 1-6 / R 7-13, no runover (L closes on n.6's four-line hymn stanza).
             # Gutter 1173 for the region ABOVE the t4 (rows 0.10-0.50, band 1143-1204, island 1170-1177;
             # default 1169 on 61 px); the region below is the next chunk's to profile.
             # Re-read at bon-luc-c2-v15-20: the two readings AGREE (13; nn.1-12 theirs, n.13 mine at para 32
             # *ibi*, 51R below the t4, entry last in the RIGHT block). Gutter 1169 for the region BELOW the t4
             # (rows 0.58-0.74, band 1138-1201, island 1167-1171).
    52: 10,  # bon-luc-c2-v15-20. Anchors L 1-5 (paras 33-36) / R 6-10 (paras 36-37); blocks L 1-3 head / R 3
             # tail + 4-10 (n.3 RUNS OVER the gutter; nn.4-5 print RIGHT, anchor LEFT). Gutter 1288 (default
             # 1289 on 62 px; rows 0.20-0.50 band 1255-1318 -> 1286, rows 0.50-0.80 band 1259-1321 -> 1290).
    53: 10,  # bon-luc-c2-v15-20. Anchors L 1-6 (paras 38-39) / R 7-10 (paras 40-41); blocks L 1-2 / R 3-10
             # (nn.3-6 print RIGHT, anchor LEFT), no runover. Gutter 1178 (default 1178 on 62 px; band 1146-1209).
    54: 11,  # FULL leaf count (vv. 15-20 / vv. 21-24). bon-luc-c2-v15-20 owns nn.1-4 (anchors 54L, paras 42-43,
             # all ABOVE the t3 *Secundo, de Christi nascentis humilitate, quatenus factus est sub triplici
             # lege.* at ~0.62 of 54L); nn.5-11 (n.5 para 44 *humilitas*, 54R) are bon-luc-c2-v21-24's.
             # Blocks L 1-9 head / R 9 tail + 10-11 (n.9 RUNS OVER the gutter: c2-v21-24's to ledger).
             # Gutter 1284 for the region ABOVE the t3 (rows 0.10-0.45, band 1255-1314, island 1282-1288;
             # default 1280 on 60 px); the region below is the next chunk's to profile.
             # Re-read at bon-luc-c2-v21-24: the two readings AGREE (11; nn.1-4 theirs, nn.5-11 mine: n.5 para 44
             # *humilitas* 54R, n.6 para 44 *ibi*, nn.7-11 para 45 *exaltabitur*, *decimo septimo*, *Bernardus*,
             # *quinto*, *Bernardus*, all 54R). Gutter 1280 for the region BELOW the t3 (rows 0.66-0.80, band
             # 1249-1311, island 1278-1281). n.9 RUNS OVER the gutter (ledgered at c2-v21-24).
    55: 15,  # bon-luc-c2-v21-24. Anchors L 1-6 (paras 45-47) / R 7-15 (paras 47-49); blocks L 1-8 head / R 8
             # tail + 9-15 (n.8 RUNS OVER the gutter: Breviloq./Hexaem. ... *sex habet* | *aetates et septimam*;
             # nn.7-8 print LEFT, anchor RIGHT). Gutter 1172 (rows 0.20-0.50 band 1143-1204 -> 1173; rows
             # 0.50-0.80 band 1140-1203 -> 1171).
    56: 11,  # bon-luc-c2-v21-24. Anchors L 1-5 (paras 49-51; n.3 para 50 *ibi* below the 56L t4 *Qualiter
             # Christus factus sit sub lege caeremoniali.*) / R 6-11 (paras 51-54); blocks L 1-2 head / R 2 tail
             # + 3-11 (n.2 RUNS OVER the gutter: Gregory on Ps. 6 ... *Enarrat. in Ps. 6.* | *n. 1. seq.*;
             # nn.3-5 print RIGHT, anchor LEFT). Gutter 1285 (rows 0.20-0.50 band 1254-1314 -> 1284; rows
             # 0.50-0.80 band 1255-1317 -> 1286).
    57: 11,  # bon-luc-c2-v21-24. Anchors L 1-5 (paras 54-56) / R 6-11 (paras 56-57); blocks L 1-2 / R 3-11
             # (nn.3-5 print RIGHT, anchor LEFT), no runover. Gutter 1150 (rows 0.20-0.50 band 1117-1177 ->
             # 1147; rows 0.50-0.80 band 1123-1182 -> 1152).
    58: 11,  # FULL leaf count (vv. 21-24 / vv. 25-35). bon-luc-c2-v21-24 owns NONE: its share of the leaf is
             # the un-numbered tail of para 57 (*In hac purgatione ergo...*, ~0.07-0.17 of 58L, unanchored);
             # nn.1-11 all anchor at or below para 58 (*Et ecce, homo erat*, n.1 at *plurium*) and are
             # bon-luc-c2-v25-35's. Blocks L 1-6 / R 7-11, no runover seen at reading scale. Gutter 1297 for
             # the region of para 57's tail (rows 0.07-0.20, band 1267-1328, island 1296-1300); rows 0.30-0.60
             # read 1311 (band 1284-1338) -- the region below is the next chunk's to profile.
             # bon-luc-c2-v25-35 (re-read whole, 2026-11-14): CONFIRMED 0 / 11. Anchors L 1-6 (para 58
             # *plurium*, *ibi*; the un-numbered *Circa Simeonis* *ibi*; *Quantum ad primum* *ibi*; para 59
             # *dicitur*, *quinto*) / R 7-11 (para 60 *voluntatis*, *primo*, *nono*; para 61 *quinto*; para 62
             # *trigesimo*); blocks L 1-6 / R 7-11, no runover. n.10 prints *I. Ioan. 4, 16* (the hand-off's
             # "18" was a reading-scale slip). Below para 57's tail the leaf is SKEWED: the gutter walks 23 px
             # (rows 0.25-0.60 band 1284-1336 -> 1310; rows 0.60-0.85 band 1295-1351 -> 1323); one split, 1313.
    59: 13,  # bon-luc-c2-v25-35. Anchors L 1-5 (para 62 *nono*; para 63 *octavo*; para 64 *tertio*; para 65
             # *primo*, *quarto*) / R 6-13 (para 66 *dicitur*, *ibi*; para 67 *diceret*; para 68 *ibi*, *quarto*,
             # *quinto*, *sexto*, *tertio*); blocks L 1-7 / R 8-13 (nn.6-7 print LEFT, anchor RIGHT; n.9 *Vers.
             # 30.* is set at the end of n.8's last line), no runover. Gutter 1150 (rows 0.20-0.50 band
             # 1123-1184 -> 1153; rows 0.50-0.80 band 1118-1179 -> 1148).
    60: 9,   # bon-luc-c2-v25-35. Anchors L 1-4 (the un-numbered para in 69 *tertio*; para 70 *secundo*; para
             # 71 *nono*; para 72 *quarto*) / R 5-9 (para 73 *magnificatio*, *praecedens*; para 74 *quinto*,
             # *Psalmo*, *Psalmus*); blocks L 1-6 head / R 6 tail + 7-9: n.6 (B. Albert.) RUNS OVER the gutter
             # (*...quod quia in sexta aetate factum est,* | *ideo in sexta hora decantatur*); nn.5-6 print
             # LEFT, anchor RIGHT (n.5 *Vat. magnificentia.* set at the end of n.4's last line). Skew 15 px;
             # gutter 1311 (rows 0.20-0.50 band 1279-1337 -> 1308; rows 0.50-0.80 band 1284-1344 -> 1314).
    61: 10,  # bon-luc-c2-v25-35. Anchors L 1-3 (para 75 *Psalmus*; para 76 *Davidicum*; the un-numbered
             # para in 76 *secundo*) / R 4-10 (para 77 *nono*, *secundo*, *tertio*, *primo*; para 78 *Psalmi*,
             # *Bernardus*, *Hieronymus*); blocks L 1-9 head / R 9 tail + 10: n.9 (Bernard) RUNS OVER the
             # gutter (*...sed tuam utique* | *animam pertransivit.*); nn.4-9 print LEFT, anchor RIGHT. Gutter
             # 1161 (rows 0.20-0.50 band 1130-1189 -> 1159; rows 0.50-0.80 band 1133-1194 -> 1163).
    62: 11,  # FULL leaf count (vv. 25-35 / vv. 36-39). bon-luc-c2-v25-35 owns nn.1-6, all anchored 62L
             # (para 78's tail *septimo*; para 79 *sexto*, *quarto*; para 80 *trigesimo primo*, *quinto*; the
             # un-numbered tail of para 80 *vigesimo secundo*); para 80 closes at 62L's foot. nn.7-11 are
             # bon-luc-c2-v36-39's, all anchored 62R (para 81 *secundo*, *supra*, *nono*, *ibi*; para 82
             # *gratia*). Blocks L 1-5 / R 6-11 (n.6 prints RIGHT, anchors LEFT), no runover. Gutter 1296
             # (rows 0.20-0.50 band 1262-1320 -> 1291; rows 0.50-0.80 band 1274-1329 -> 1301); colcrop 1300.
             # bon-luc-c2-v36-39 (2026-11-14): CONFIRMED 6 / 5, every digit of nn.7-11 re-read; anchors R 7-11
             # (para 81 *secundo*, *supra*, *nono*; the un-numbered para *ibi*; para 82 *gratia*).
    63: 8,   # bon-luc-c2-v36-39. Anchors L 1-4 (para 83 *nono*, *Dei*, *sexto*; para 85 *quinto*) / R 5-8
             # (para 86 *Glossa*, *octavo*, *quinto*; para 87 *obviantium*); blocks L 1-6 head / R 6 tail + 7-8:
             # n.6 RUNS OVER the gutter (*...et Tob. 12, 8.* | *-- Superius pro Vacabat etiam officiose*); nn.5-6
             # print LEFT, anchor RIGHT. Gutter 1169 (rows 0.10-0.45 band 1137-1199 -> 1168; rows 0.45-0.80
             # band 1140-1201 -> 1170).
    64: 11,  # bon-luc-c2-v36-39. Anchors L 1-5 (para 87's tail *secundo* x2; para 88 *quinto*; para 89 *primo*,
             # *ultimo*) / R 6-11 (para 89 *nono*, *sexto*, *quinto*, *interpretatur*, *primo*; para 90
             # *quinto*); blocks L 1-8 head / R 8 tail + 9-11: n.8 (Jerome/Isidore on Debbora and Olda) RUNS OVER
             # the gutter (*...cecinit can-* | *ticum, inde loquax*); nn.6-8 print LEFT, anchor RIGHT. Gutter
             # 1297 (rows 0.10-0.45 band 1265-1326 -> 1295; rows 0.45-0.80 band 1270-1328 -> 1299).
    65: 12,  # FULL leaf count (vv. 36-39 / vv. 40-52). bon-luc-c2-v36-39 owns nn.1-2, both anchored 65L above
             # the t4 *Qualiter Christus factus sit sub lege morali.* (para 90 *Matthaei secundo*, *Evangelistarum*);
             # nn.3-12 anchor at or below para 91 (n.3 at *Supra*) and are bon-luc-c2-v40-52's. Blocks L 1-6 head
             # / R 6 tail + 7-12: n.6 (Bede/Glossa, bon-luc-c2-v40-52's) RUNS OVER the gutter. Gutter 1164
             # (rows 0.10-0.45 band 1132-1196; rows 0.45-0.80 band 1133-1196; island 1162-1167).
             # Re-read whole at bon-luc-c2-v40-52: 12 confirmed, 2 / 10 by anchor, every digit re-read
             # (n.5 *Vers. 41*, n.12 *Ver. 14.* as printed). Anchors (theirs) L 3-6 (para 91 *Supra*, *ibi* x2;
             # para 92 *Beda*) / R 7-12 (para 92 *tertio*, *secundo*, *quarto*; para 93 *tertio*, *duodecimo*,
             # *duodecimo*); nn.7-12 print RIGHT with their anchors.
    66: 11,  # bon-luc-c2-v40-52. Anchors L 1-5 (para 94 *decimo octavo*; the un-numbered (Vers. 43.) para
             # *sexto*, *secundo*; para 95 *quarto*; para 96 *patre*) / R 6-11 (para 97 *nono*; para 98 *reversi*,
             # *tertio*; para 99 *secundo*, *dicitur*, *Hieronymus*); blocks L 1-10 head / R 10 tail + 11: n.10
             # (Sulpicius / Gregory on Benedict) RUNS OVER the gutter (*...ab ipso suae* | *pueritiae tempore*);
             # nn.6-9 print LEFT, anchor RIGHT. Gutter 1291 (rows 0.10-0.45 band 1260-1323; rows 0.45-0.80 band
             # 1262-1323; island 1290-1295).
    67: 12,  # bon-luc-c2-v40-52. Anchors L 1-7 (para 100's tail *ibi*; para 101 *eum*, *primo*, *secundo*,
             # *octavo*, *Hieronymus*; para 102 *octavo*) / R 8-12 (para 102 *eodem*, *secundo*, *Psalmo*; para 103
             # *quinto*, *decimo*); blocks L 1-8 / R 9-12: no runover; n.8 prints LEFT, anchors RIGHT. Gutter
             # 1145 (rows 0.10-0.45 band 1115-1177; rows 0.45-0.80 band 1115-1176; island 1144-1148).
    68: 11,  # bon-luc-c2-v40-52. Anchors L 1-5 (para 104 *septimo*; para 105 *ibi*; un-numbered para
             # *vigesimo*, *decimo*; para 106 *tertio*) / R 6-11 (para 107 *intellexerunt*, *septimo*; para 108
             # *tertio*, *Bernardus*, *nono*; para 109 *Glossa*); blocks L 1-8 / R 9-11: no runover; nn.6-8 print
             # LEFT, anchor RIGHT. Gutter 1317 (rows 0.10-0.45 band 1284-1343 -> 1313; rows 0.45-0.80 band
             # 1292-1350 -> 1321; 8 px drift, one split suffices).
    69: 11,  # FULL leaf count (Cap. II vv. 40-52 / CAPITULUM III). bon-luc-c2-v40-52 owns nn.1-7: L 1-4
             # (para 109's tail *Conferens*, *decimo tertio*; para 110 *secundo*, *proximo*) / R 5-7 (para 110
             # *vigesimo*, *quarto*, *tertio*), all above the full-measure `CAPITULUM III.` (~0.57); nn.8-11 anchor
             # in Cap. III para 1 and after (n.8 at *Anno*) and are the next chunk's. Blocks L 1-5 / R 6-11;
             # n.5 prints LEFT, anchors RIGHT; no runover in nn.1-7. Gutter 1156 above the heading (rows
             # 0.05-0.50 band 1146-1166, island 1151-1161, a heavily inked rule) / 1158 below (rows 0.62-0.76
             # band 1128-1189). [bon-luc-c3-v1-9, re-read whole: count 11 and the 7 / 4 split CONFIRMED;
             # nn.8-11 (para 1 *Anno*, *Ambrosii*, *ibi*; the t3 paragraph *ibi*) all anchor below the heading,
             # n.8-10 in 69L, n.11 in 69R, and all four print in 69R's block. `CAPITULUM III.` stands at ~0.47 of
             # the leaf by row profile (the only gutter-crossing ink 0.40-0.62), not ~0.57.]
    70: 10,  # bon-luc-c3-v1-9. Anchors L 1-3 (un-numbered para *congregabat*; para 2 *secundo*; para 3 *tertio*)
             # / R 4-10 (para 3 *primo*, *principatus*, *Beda*, *Iosephus*; para 4 *Beda*, *penultimo*,
             # *Melchisedech*). Blocks L 1-7 head / R 7 tail + 8-10: n.7 (Josephus / Lysanias) RUNS OVER THE
             # GUTTER (*...ubi Zenodorus, conductor* | *domus Lysaniae...*); nn.4-6 print LEFT, anchor RIGHT.
             # t4 at 70L. Gutter 1305 (rows 0.10-0.45 band 1274-1337; 0.45-0.80 band 1273-1335 -> 1304).
    71: 10,  # bon-luc-c3-v1-9. Anchors L 1-4 (para 4's tail *Melchisedech*; para 5 *octavo*, *Gregorius*,
             # *incredulitatis*) / R 5-10 (para 6 *ibi*; para 7 *primo*, *septimo*, *septimo*, *secundo*; para 8
             # *Chrysostomus*). Blocks L 1-5 / R 6-10: no runover; n.5 prints LEFT, anchors RIGHT. t4 heads 71R.
             # Gutter 1158 (rows 0.10-0.45 band 1128-1189; rows 0.45-0.80 windows fork on the t4, median 1161).
    72: 12,  # bon-luc-c3-v1-9. Anchors L 1-5 (para 8's tail *primo*; para 9 *nono*, *secundo*; para 10
             # *quadragesimo*, *octavo*) / R 6-12 (para 10 *ostendit*; para 11 *Psalmus*, *quarto*, *primo*,
             # *octavo*, *quarto*, *Tullium*). Blocks L 1-6 head / R 6 tail + 7-12: n.6 (the Gloss on Matt. 4:17)
             # RUNS OVER THE GUTTER (*ut ostenda-* | *tur non alius*); n.12 (Cicero / the Digest) RUNS OVER THE
             # PAGE to the head of p. 73's left block (*Cfr. Iustinian., I. Digest.* | *tit. 1. de Iure...*).
             # Gutter 1297 (rows 0.10-0.45 band 1267-1328; 0.45-0.80 band 1262-1325 -> 1293).
    73: 9,   # bon-luc-c3-v1-9. Anchors L 1-5 (para 12 *Psalmus*, *quinto*, *Beda*, *undecimo*; para 13
             # *Psalmi*) / R 6-9 (para 13 *humanitatem*; para 14 *ibi*; para 15 *baptismum*, *tertio*). Blocks:
             # L = p.72 n.12's tail + nn.1-6 head / R 6 tail + 7-9: n.6 (Gregory, Hom. in Ezech.) RUNS OVER THE
             # GUTTER (*Quod enim salutare* | *dicimus Latine*); n.6 prints LEFT, anchors RIGHT. t4 at 73R.
             # Gutter 1164 (rows 0.45-0.80 band 1134-1195; the upper window forks on the t4).
    74: 12,  # bon-luc-c3-v1-9. Anchors L 1-5 (para 15's tail *repletae*; para 16 *Gregorius*, *nono*; para 17
             # *sexto*, *Gregorius*) / R 6-12 (para 18 *octavo*; para 19 *duodecimo*, *Gregorius*, *tertio*,
             # *primo*; para 20 *Glossa*, *primo*). Blocks L 1-7 head / R 7 tail + 8-12: n.7 (Ambrose) RUNS
             # OVER THE GUTTER (*Nam licet Deus* | *possit diversas*); nn.6-7 print LEFT, anchor RIGHT. SKEWED
             # leaf: band 1264-1325 at 0.08 -> 1298-1361 at 0.75 (~35 px walk); one split at 1312 with the
             # crop's 60 px overlap holds both columns.
    75: 9,   # FULL leaf count (Cap. III vv. 1-9 / vv. 10-14). bon-luc-c3-v1-9 owns nn.1-2 (para 21 *sexto*,
             # *quinto*), both 75L above the t3 *Secundo, de baptismo et praedicatione Ioannis in speciali
             # quoad tria.*; nn.3-9 anchor in para 22 and after and are bon-luc-c3-v10-14's. Blocks L 1-7 head
             # / R 7 tail + 8-9. Gutter 1161 (colcrop default, 59 px run).
             # RE-READ WHOLE by bon-luc-c3-v10-14: 9 confirmed, 2 / 7 by anchor. Its nn.3-9: L 3-4 (para 22
             # *populi*, *ibi*) / R 5-9 (para 23 *septimo*, *undecimo*; para 24 lemma *Qui*, *Beda*; para 25
             # *primo*). n.7 (Vulgate / Job 31:19) RUNS OVER THE GUTTER (*Eadem* | *Vulgata subinde*) and
             # prints LEFT while it anchors RIGHT; nn.5-6 likewise print LEFT, anchor RIGHT. n.4 prints with
             # NO closing period (*v. 18*), as printed. Profiled rows 0.40-0.80: band 1131-1191, 1161.
    76: 13,  # bon-luc-c3-v10-14. Anchors L 1-7 (para 25's tail *Hedibiam*; para 26 *tertio*, *Beda*,
             # *quarto*, *quarto*; para 27 *praeceptum*, *tertio*) / R 8-13 (para 28 *publicarum*, *primo*;
             # para 29 lemma *illos*, *nono*, *quarto*; para 30 *quinto*). Blocks L 1-7 head / R 7 tail +
             # 8-13: n.7 (B. Albert on Luke 11:41) RUNS OVER THE GUTTER (*superfluum* | *personae*).
             # Gutter 1295 (colcrop default 1297 on a 54 px run; rows 0.10-0.80 spread 1293-1297, band
             # 1269-1319, island 1285-1302).
    77: 10,  # bon-luc-c3-v10-14. Anchors L 1-6 (para 30's tail *causa*, *constitutum*; para 31 *quarto*,
             # *octavo*; para 32 *retinendum*, *nono*) / R 7-10 (para 33 *octavo*, *tertio*; para 34
             # *quinto*, *illicitum*). Blocks L 1-5 / R 6-10, no runover; n.6 prints RIGHT while it anchors
             # LEFT. Gutter 1165 (60 px run; profile band 1135-1196, island 1163-1168).
    78: 11,  # FULL leaf count (Cap. III vv. 10-14 / vv. 15-20). bon-luc-c3-v10-14 owns nn.1-2 (para 34's
             # tail *monte*, *malum*), both 78L above the t4 *Praedicatio Ioannis commendatur secundo quoad
             # excellentiam Christi tripliciter.*; nn.3-11 anchor in para 35 (*supra*) and after and are
             # bon-luc-c3-v15-20's. Blocks L 1-6 head / R 6 tail + 7-11: n.6 (the Gloss / Ambrose) RUNS
             # OVER THE GUTTER (*Glossa interlinearis:* | *Tingo corpora*), the next chunk's to ledger.
             # Gutter 1287 (colcrop default, 62 px run). RE-READ WHOLE by bon-luc-c3-v15-20: 2 / 9
             # confirmed, every digit right; anchors 3-5 L (para 35 *supra*, *primo*, *Beda*), 6-11 R
             # (para 36 *Ambrosius*, *primo*; para 37 *nono*, *primo*, *quarto*; para 38 lemma *Venit*).
             # Profile band 1256-1316, midpoint 1286.
    79: 10,  # bon-luc-c3-v15-20. Anchors L 1-5 (para 38 lemma *me*, *tertio*, *Psalmi*, *Beda*,
             # *tertio*) / R 6-10 (para 38's tail *tertio*; para 39 *primo*, *secundo*, *tertio*; para 40
             # *quinto*). Blocks L 1-4 head / R 4 tail + 5-10: n.4 (Bede / Ambrose / the Gloss on the
             # *calceamentum*) RUNS OVER THE GUTTER (*mysterium incarna-* | *tionis*). Gutter 1168
             # (default 1170 on 55 px, escalated; band 1140-1197, island 1162-1174).
    80: 10,  # bon-luc-c3-v15-20. Anchors L 1-4 (para 40's tail *quinto*, lemma *purgabit*, *sexto*;
             # para 41 *sexto*) / R 5-10 (para 42 *tertio*, *ultimo*; para 43 *primo*, *quarto*, *quarto*,
             # *quarto*). Blocks L 1-3 / R 4-10, no runover; n.4 prints RIGHT while it anchors LEFT.
             # Gutter 1274 (default 1281 on 52 px, escalated; band 1244-1304, island 1271-1278 off centre).
    81: 11,  # FULL leaf count (Cap. III vv. 15-20 / vv. 21-22). bon-luc-c3-v15-20 owns nn.1-8 (para 44
             # *nono*, *sexto*, *secundo*; para 45 *eodem*, *decimo*, *quinto*; para 46 lemma *carcere*,
             # *quinto*), all above the 81R t3 *Tertio, de baptismo et praedicatione Ioannis in singulari
             # quoad duo.*; nn.9-11 anchor in para 47 (*primo*, *ibi*) and the paragraph under the t4
             # *Primo, de regeneratione Christi sacramentali duo.* (*ibi*) and are bon-luc-c3-v21-22's.
             # Blocks L 1-4 / R 5-11, no runover; n.5 prints RIGHT while it anchors LEFT. Gutter 1161
             # (colcrop default, 62 px; band 1130-1192). RE-READ by bon-luc-c3-v21-22: 8 / 3 confirmed,
             # every hand-off digit right (n.9 *Vers. 31.*, n.10 *Vers. 23.*, n.11 *Vers. 21.*); profile
             # of the region below the t3 (rows 0.40-0.75) band 1130-1192, midpoint 1161.
    82: 12,  # bon-luc-c3-v21-22. Anchors L 1-6 (para 48 *Psalmum*, *septimo*; para 49 *tertio*,
             # *Chrysostomus*, *primo*, *vigesimo primo*) / R 7-12 (para 50 *Psalmi*, *decimo octavo*;
             # para 51 *quinto*, *undecimo*, *vigesimo secundo*; para 52 *maiorum*). Blocks L 1-5 /
             # R 6-12, no runover; n.6 prints RIGHT while it anchors LEFT (the column's last line).
             # Gutter 1276 (colcrop default 1258 on a 20 px run, escalated; band 1248-1305, island
             # 1270-1280).
    83: 10,  # bon-luc-c3-v21-22. Anchors L 1-4 (para 52's un-numbered paragraph *octavo*, *Psalmi*,
             # *tertio*, *tertio*) / R 5-10 (para 53 lemma *Descendit*, *Chrysostomus*, *tertio*,
             # *Gregorius*, *octavo*; para 54 *nono*). Blocks L 1-8 head / R 8 tail + 9-10: n.8 (Gregory,
             # homil. 30) RUNS OVER THE GUTTER (*In columba* | *ergo super eum*); n.10 (Bede on Luke 9:35)
             # RUNS OVER THE PAGE onto the head of p.84's LEFT footer (*visionis quod* | *crediderat
             # contemplabitur*). nn.5-8 print LEFT while they anchor RIGHT. Gutter 1167 (default 1164 on
             # 59 px; band 1139-1195, island 1161-1172).
    84: 14,  # bon-luc-c3-v21-22. Anchors L 1-7 (para 54 *nono*, *Psalmus*, *duodecimo:*; para 55
             # lemma *Vox*, *Psalmus*, *primo*, *primo*) / R 8-14 (para 55 lemma *complacuit*; para 56
             # *quia*, *tertio*, *Evangelistarum*, *placitissimum*, *dicit*, *placet*). Footer opens LEFT
             # with p.83 n.10's tail; blocks L 1-9 / R 10-14: n.14 (Augustine, de Consensu) RUNS OVER
             # THE PAGE onto the head of p.85's LEFT footer (*Si rursus ex hoc* | *uno intelligat
             # quisque*). nn.8-9 print LEFT while they anchor RIGHT. Para 56 closes the body at ~0.75 of
             # 84R; nothing of the chunk's body stands on p.85. SKEWED ~10 px: rows 0.15-0.45 band
             # 1269-1323 (midpoint 1296), rows 0.45-0.75 band 1278-1334 (midpoint 1306); one split at
             # 1300 clears both (colcrop default 1308 on 52 px).
    85: 9,   # bon-luc-c3-v23-38 (all nine). The leaf opens at the head of 85L on the t4 *Secundo, de genealogia
             # temporali tria.*; para 56 (bon-luc-c3-v21-22's) closed on p.84, so nothing above it. Anchors L 1-3
             # (para 57 *ultra*, *vigesimo*, *primo*) / R 4-9 (*consequentiam*; para 58 *quarto*, *Beda*,
             # *secundo*, *occasionatus*, *undecimo*). Footer opens LEFT with p.84 n.14's tail (bon-luc-c3-v21-22's
             # page runover, NOT counted here); blocks L 1-2 / R 3-9: n.3 prints RIGHT while it anchors LEFT. No
             # runover of its own. Gutter 1143 (rows 0.10-0.50 band 1113-1174, island 1141-1146; default 1142).
    86: 9,   # bon-luc-c3-v23-38. Anchors L 1-5 (para 58 *competit*, *viro*, *primo*, *gesserunt*; para 59
             # *primo*) / R 6-9 (*Mariae*; para 60 *Abrahae*, *Evangelistarum*, *tertio*). Blocks L 1-8 + n.9
             # head / R n.9 tail: n.9 (Origen/Jerome/Augustine on the 42 generations) RUNS OVER THE GUTTER
             # (*has 42 gene-* | *rationes correspondere*); nn.6-8 print LEFT while they anchor RIGHT.
             # Gutter 1311 (band 1280-1340, island 1307-1314; rows 0.45-0.75 give 1312).
    87: 9,   # bon-luc-c3-v23-38. Anchors L 1-5 (para 60 *libri*, *Augustinus*, *finem*, *articulari*; para 61
             # *causa*) / R 6-9 (para 61 *nem* of *denominationem*, *quadraginta*; para 62 *dumtaxat*; para 63
             # *primo*). Blocks L 1-5 + n.6 head / R n.6 tail + 7-9: n.6 RUNS OVER THE GUTTER (*post ab exordio
             # in D* | *secunda manus addidit*). Gutter 1158 (rows 0.10-0.50 band 1126-1188 -> 1157; rows
             # 0.45-0.75 band 1130-1190 -> 1160; one split holds).
    88: 12,  # FULL leaf count; SHARED. nn.1-9 bon-luc-c3-v23-38's: para 63's continuation fills the top of both
             # columns and closes Cap. III on 88R (*in saecula saeculorum. Amen ».*), anchors L 1-5 (*primo*,
             # *undecimo*, *quarto*, *quarto*, *quinto*) / R 6-9 (*sexto*, *primo*, *septimo*, *undecimo*).
             # nn.10-12 belong to CAPITULUM IV (full measure below Cap. III), whose t1 *Pars II. De praedicationis
             # magisterio agitur dupliciter.* (88L) and para 1 carry *Supra*10, *manifestare*11 and, on 88R
             # under the italic t2 *Primo explicatur veritas doctrinae quadrupliciter.*, *quinto*12. Blocks
             # L 1-7 / R 8-12 (nn.6-7 print LEFT, anchor RIGHT); n.12 RUNS OVER THE PAGE onto p.89 (Cap. IV's).
             # Gutter 1292 (rows 0.10-0.55 band 1273-1310, 38 px, heavy 13 px island 1288-1300).
             # [bon-luc-c4-v1-13 confirms: nn.10-12 its own; the region below CAPITULUM IV. profiles to
             # 1302 (rows 0.55-0.80 band 1272-1332, 61 px).]
    89: 9,   # bon-luc-c4-v1-13. Footer opens LEFT on p.88 n.12's page runover (not counted here). Anchors
             # L 1-3 (the 89L divisio *ibi*, *quia*, *ibi*) / R 4-9. Blocks L 1-5 head / R 5 tail + 6-9: n.5
             # (Comestor, Jerome, Bede) RUNS OVER THE GUTTER (*Hieron., I. Com-* | *ment. in Matth.*). Gutter
             # 1185 (rows 0.10-0.50 -> 1190, rows 0.45-0.75 -> 1180; default 1179, one split holds).
    90: 11,  # bon-luc-c4-v1-13. Blocks L 1-6 head / R 6 tail + 7-11: n.6 (Ambrose IV in Luc. n.16) RUNS OVER
             # THE GUTTER (*fames* | *Domini pia fraus est*). Gutter 1270 (1266 / 1274 by region).
    91: 12,  # bon-luc-c4-v1-13. Anchors L 1-6 / R 7-12. Blocks L 1-5 head / R 5 tail + 6-12 head: n.5
             # (Chrysostom) RUNS OVER THE GUTTER (*quod* | *ille adulando*); n.6 prints RIGHT, anchors LEFT;
             # n.12 (the ordinary Gloss on Matt. 4:8) RUNS OVER THE PAGE onto p.92's LEFT footer. Gutter 1178.
    92: 11,  # bon-luc-c4-v1-13. Footer opens LEFT on p.91 n.12's tail (not counted here). Anchors L 1-6 /
             # R 7-11; blocks the same. No runover of its own. Gutter 1275.
    93: 11,  # bon-luc-c4-v1-13. Anchors L 1-5 / R 6-11. Blocks L 1-8 head / R 8 tail-11: nn.6-8 print LEFT,
             # anchor RIGHT; n.8 (Ps.-Chrysostom, Gloss, Smaragdus, Paschasius) RUNS OVER THE GUTTER
             # (*impugnat* | *Paschasius Radbertus*). Gutter 1176 (1171 / 1176; default 1177).
    94: 9,   # bon-luc-c4-v1-13. Anchors L 1-5 / R 6-9. Blocks L 1-4 / R 5-9 (n.5 prints RIGHT, anchors LEFT).
             # No runover. Gutter 1295 (64 px; default 1296).
    95: 12,  # FULL leaf count; SHARED. nn.1-10 bon-luc-c4-v1-13's: anchors L 1-6 (para 22-24) / R 7-10 (para
             # 25, which closes the chunk at ~0.38 of 95R above the t4 *Authenticatur doctrina Christi ex
             # testimonio Scripturae.*). nn.11-12 belong to the next chunk (para 26 *supra*11, *ibi*12). Blocks
             # L 1-6 / R 7-12; no runover. Corrigenda p.95 col.1 penult. *prosequitur* -> *persequitur* (para 24)
             # applied with tr-corrigenda. Gutter 1155 (rows 0.45-0.75 band 1126-1184; default 1155).
             # nn.11-12 bon-luc-c4-v14-22's (para 26 *supra*11, *ibi*12, 95R), re-read on the plate: right.
    96: 10,  # bon-luc-c4-v14-22. Anchors L 1-6 / R 7-10. Blocks L 1-7 / R 8-10 (n.7 *quinto* anchors RIGHT, prints
             # LEFT). No runover. Gutter 1305 (rows 0.45-0.75 band 1275-1336, island 1302-1309; default 1307, 56 px).
    97: 10,  # bon-luc-c4-v14-22. Anchors L 1-5 / R 6-10. Blocks L 1-6 / R 7-10 (n.6 anchors RIGHT, prints LEFT).
             # No runover. Signature 13 at the foot. Gutter 1166 (default, 62 px).
    98: 13,  # bon-luc-c4-v14-22. Anchors L 1-6 / R 7-13. Blocks L 1-6 / R 7-13. No runover. Gutter 1257 (band
             # 1228-1286, island 1253-1262; default 1258, 54 px).
    99: 12,  # bon-luc-c4-v14-22. Anchors L 1-6 / R 7-12. Blocks L 1-6 head / R 6 tail + 7-12 head: n.6 (Bede
             # after the ordinary Gloss) RUNS OVER THE GUTTER; n.12 (Augustine, in Ioan. tr. 9) RUNS OVER THE PAGE
             # onto the head of p.100's LEFT footer, counted here. Gutter 1182 (band 1153-1212; default 1181, 53 px).
    100: 10, # FULL leaf count; SHARED. nn.1-2 bon-luc-c4-v14-22's (para 46 *nono*1, *eius*2, 100L, which closes
             # the chunk at ~0.35 of 100L above the t4 *Secundo affertur testimonium Scripturae ad confutationem
             # detrahentium.*). nn.3-10 belong to the next chunk (para 47 *ibi*3 on). LEFT footer opens on p.99
             # n.12's tail (not counted here); blocks L 1-8 head / R 8 tail + 9-10 (n.8 runs over the gutter: the
             # next chunk's to ledger). Gutter 1278 (default, 58 px).
             # bon-luc-c4-v22-30 (2026-11-14): re-read whole; nn.3-10 its own, anchors L 3-4 (para 47 *ibi*3, *ibi*4)
             # / R 5-10 (para 48-49). n.8 (Chrysostom) runs over the gutter, ledgered there. Profiled: band
             # 1249-1308 (60 px), centre rule 1274-1280 -> 1278 confirmed.
    101: 12, # bon-luc-c4-v22-30. Anchors L 1-7 / R 8-12. Blocks L 1-6 head / R 6 tail + 7-12 head: n.6 (Gloss
             # interlinear, *Non credi-|mus*) RUNS OVER THE GUTTER; n.12 (Ioan. 17, 17; Iob 6, 25) RUNS OVER THE
             # PAGE onto the head of p.102's LEFT footer (*incredulitatem etc. [Vulgata: ...]*), counted here.
             # Gutter 1147 (band 1117-1178, 62 px; default 1146 on 59 px).
    102: 9,  # bon-luc-c4-v22-30. Anchors L 1-5 / R 6-9. Blocks L (p.101 n.12 tail) 1-3 / R 4-9 (nn.4-5 anchor
             # LEFT, print RIGHT). No runover. Gutter 1306 (band 1276-1335, 60 px; default 1306 on 58 px).
    103: 12, # bon-luc-c4-v22-30. Anchors L 1-5 / R 6-12. Blocks L 1-8 / R 9-12 (nn.6-8 anchor RIGHT, print
             # LEFT). n.12 (Gloss/Ambrose, IV in Luc. n. 56) RUNS OVER THE PAGE onto the head of p.104's LEFT
             # footer (*esse quod operatus est...*), counted here. Gutter 1140 (band 1109-1171; default 1141, 61 px).
    104: 13, # FULL leaf count; SHARED. nn.1-9 bon-luc-c4-v22-30's (paras 60-63; n.9 *Ieremiae vigesimo secundo*
             # 104R, the last anchor above the t4 *Authenticatur doctrina Christi ex miraculo potentiae.*); nn.10-13
             # belong to bon-luc-c4-v31-37 (para 64 *testimonium*10 on). Anchors L 1-8 / R 9-13. Blocks L (p.103
             # n.12 tail) 1-5 head / R 5 tail + 6-13: n.5 (Gloss/Cornelius a Lapide) RUNS OVER THE GUTTER. Gutter
             # 1308 (band 1279-1338, centre rule 1304-1314; default 1311 on 55 px).
             # Re-read at bon-luc-c4-v31-37: AGREE (13; nn.10-13 anchor 104R, paras 64-65, printed RIGHT, none runs over).
    105: 13, # bon-luc-c4-v31-37. Anchors L 1-5 / R 6-13. Blocks L 1-3 / R 4-13 (nn.4-5 anchor LEFT, print
             # RIGHT). n.13 (Vat. *Praemittitur autem primo...*) RUNS OVER THE PAGE onto the head of p.106's LEFT
             # footer (*quoad primam partem conveniunt cum Vat....*), counted here. Gutter 1154 (band 1123-1186,
             # 64 px, rule 1153-1158; default 1153 on 61 px).
    106: 11, # bon-luc-c4-v31-37. Anchors L 1-5 / R 6-11. Blocks L (p.105 n.13 tail) 1-5 head / R 5 tail + 6-11:
             # n.5 (II. Cor. 6, 14. seq.: *Quae enim | participatio...*) RUNS OVER THE GUTTER. Gutter 1294 (band
             # 1264-1324, 61 px, rule 1292-1296; default 1294 on 62 px).
    107: 12, # FULL leaf count; SHARED. nn.1-11 bon-luc-c4-v31-37's (paras 75-78; n.11 para 78 *Romanorum*, 107R,
             # the last anchor above para 79); n.12 (*Ita D; A H (bene) confirmandum...*) anchors para 79
             # *ostendendum*12 and is bon-luc-c4-v38-44's. Anchors L 1-7 / R 8-12. Blocks L 1-8 head / R 8 tail +
             # 9-12: n.8 (IV. Reg. 2, 15 [sic]; Rabanus; Sacra Biblia) RUNS OVER THE GUTTER. Gutter 1172 (band
             # 1144-1200, 57 px, rule 1167-1177; default 1168 on 57 px, escalated; crops at 1168 read whole).
             # Re-read at bon-luc-c4-v38-44: AGREE (12; n.12 anchors 107R para 79, printed RIGHT, last, no runover).
    108: 11, # bon-luc-c4-v38-44. Anchors L 1-5 / R 6-11; blocks agree L 1-5 / R 6-11, none runs over.
             # Gutter 1300 (band 1270-1330, 61 px, rule 1298-1303; default 1301 on 60 px).
    109: 12, # bon-luc-c4-v38-44. Anchors L 1-6 / R 7-12; blocks agree L 1-6 / R 7-12, none runs over.
             # Gutter 1197 (band 1168-1226, 59 px, rule 1192-1201; default 1201 on 59 px, 4 px off, re-cropped).
    110: 11, # bon-luc-c4-v38-44. Anchors L 1-5 / R 6-11. Blocks L 1-6 head / R 6 tail + 7-11: n.6 (Ps. 6, 6;
             # Hieron. in Matth. 8, 30: *...quam praemium sequitur confitentis, | sed necessitatis extorsio...*)
             # RUNS OVER THE GUTTER. Gutter 1281 (band 1251-1312, 62 px, rule 1278-1285; default 1284 on 59 px).
    111: 10, # bon-luc-c4-v38-44. Anchors L 1-4 / R 5-10. Blocks L 1-6 head / R 6 tail + 7-10 (nn.5-6 anchor
             # RIGHT, print LEFT): n.6 (*de Vera Re- | lig. c. 16. n. 31*) RUNS OVER THE GUTTER. Gutter 1201
             # (band 1172-1230, 59 px, rule 1198-1205; default 1203 on 62 px).
    112: 11, # FULL leaf count; SHARED. nn.1-9 bon-luc-c4-v38-44's (paras 95-98; n.9 para 98 *secundo*, 112R,
             # the last anchor above the full-measure CAPITULUM V.); nn.10-11 belong to the first Cap. V chunk
             # (bon-luc-c5-v1-11: n.10 Cap. V para 1 *Supra*, 112L below the t3 *Secundo determinatur discipulorum
             # vocatio per duo.*; n.11 *culpae*, 112R). Anchors L 1-5 / R 6-9 (Cap. IV); L 10 / R 11 (Cap. V).
             # Blocks L 1-7 head / R 7 tail + 8-11: n.7 (Zachar. 6; Hieron. *Legi in cuiusdam volumine...*) RUNS
             # OVER THE GUTTER. Gutter 1252 for the Cap. IV body region (rows 0.06-0.42: windows 1252-1253 on
             # 60-63 px; default 1249 on 45 px, the CAPITULUM V. stack) and 1248 for the footer (band 1217-1280).
             # Re-read at bon-luc-c5-v1-11: AGREE (11; nn.10-11 anchor Cap. V para 1 *Supra* 112L / *culpae* 112R,
             # both printed RIGHT, neither runs over). Cap. V region below the stack (rows 0.62-0.73): band
             # 1217-1281, rule 1248-1251 -> 1249.
    113: 10, # bon-luc-c5-v1-11. Anchors L 1-5 / R 6-10. Blocks L 1-8 head / R 8 tail + 9-10: n.8 (Beda on
             # Genesareth; Hieron. mare salinarum: *...qua | crispantibus aquis*) RUNS OVER THE GUTTER. Gutter 1188
             # (band 1158-1218, 61 px, rule 1185-1191).
    114: 12, # bon-luc-c5-v1-11. Anchors L 1-7 / R 8-12. Blocks L 1-5 head / R 5 tail + 6-12: n.5 (Seneca, de
             # Clementia; the Corrigenda *sesvet* -> *servet* is col. 2 notes l. 2) RUNS OVER THE GUTTER. Gutter 1268
             # (skew screen: one split, left edges 1234-1240 / right 1297-1301).
    115: 12, # bon-luc-c5-v1-11. Anchors L 1-6 / R 7-12. Blocks L 1-7 / R 8-12 (n.7 anchors R, prints L).
             # n.12 (Beda, Homil. on Peter) RUNS OVER THE PAGE: its tail opens p.116's LEFT block unnumbered.
             # Gutter 1177 (band 1146-1208, 63 px, rule 1175-1180).
    116: 12, # bon-luc-c5-v1-11. Anchors L 1-5 / R 6-12. Blocks L (p.115 n.12 tail) 1-3 head / R 3 tail + 4-12:
             # n.3 (*Post pauca pro merguntur | Vat. cum paucis codd. falso iunguntur*) RUNS OVER THE GUTTER.
             # Gutter 1278 (skew screen, 11 px drift, one split; window consensus 16 px rejected).
    117: 11, # bon-luc-c5-v1-11. Anchors L 1-5 / R 6-11. Blocks L 1-10 head / R 10 tail + 11: n.10 (Card. Hug.'s
             # Augustine; Radulph. Ardens: *...dominic. | p. II. homil. 13*) RUNS OVER THE GUTTER. Gutter 1174
             # (band 1145-1203, 59 px, rule 1168-1178).
    118: 11, # bon-luc-c5-v1-11. Anchors L 1-5 / R 6-11. Blocks L 1-6 / R 7-11 (n.6 anchors R, prints L), none
             # runs over. Gutter 1297 (skew screen discounting the 0.54 slice: 1265-1329).
    119: 12, # FULL leaf count; SHARED. n.1 bon-luc-c5-v1-11's (para 23 *Glossa*, 119L, the chunk's last anchor at
             # ~0.12 of the leaf); nn.2-12 belong to bon-luc-c5-v12-16 (n.2 para 24 *ibi*, 119L, *Vers. 17.*).
             # Blocks L 1-6 / R 7 tail + 8-12: n.7 RUNS OVER THE GUTTER (the next chunk's). Gutter 1176 for the
             # body (rows 0.06-0.40: 18 windows 1174-1177, band 1146-1206, rule 1173-1179; default 1182 on 57 px)
             # and 1185 for the footer (rows 0.72-0.92, band 1153-1217).
             # ⚠ CORRECTED by bon-luc-c5-v12-16 (re-read whole at 0.95x and 1.6-1.7x): blocks are L 1-6 / R 7-12 and
             # NOTHING runs over the gutter -- n.6 closes in the left block (*...et Iob 2, 7.*), n.7 opens the right
             # block numbered and closes there (*...Ioan. 9, 35. seq. et 38.*). Anchors L 1-6 / R 7-12.
    120: 8,  # bon-luc-c5-v12-16. Anchors L 1-3 / R 4-8. Blocks L 1-6 head / R 6 tail + 7-8: n.6 (Chrysostom,
             # Op. imperf. hom. 21 + the genuine hom. 25) RUNS OVER THE GUTTER (*...Non dixit: Vade,* | *ostende te
             # sacerdotibus...*). Gutter 1285 (24 windows 1285-1286, band 1255-1315, rule 1282-1289).
    121: 9,  # bon-luc-c5-v12-16. Anchors L 1-5 / R 6-9. Blocks L 1-2 head / R 2 tail + 3-9: n.2 (Jerome, Ambrose)
             # RUNS OVER THE GUTTER (*...Legem videretur infringere ». Ambros.,* | *V. in Luc. n. 8...*).
             # Signature line *S. Bonav. -- Tom. VII.* and signature *16* at the foot. Gutter 1162 (band 1132-1193).
    122: 11, # bon-luc-c5-v12-16. Anchors L 1-5 / R 6-11. Blocks L 1-5 / R 6-11, none over the gutter; n.11 (Ps.
             # 71, 9; Prov. 29, 25 with its variant) RUNS OVER THE PAGE: its tail (*Vulgata sublevabitur, D
             # sanabitur; ...et roget.*) opens p.123's LEFT footer block unnumbered. Right register poorly inked.
             # Gutter 1283-1285 (skew screen 11 px drift, one split suffices -> 1283; band 1258-1311).
    123: 10, # FULL leaf count; SHARED. nn.1-6 bon-luc-c5-v12-16's (n.6 at para 39 *libro*, Augustine de Consensu
             # II 21 n. 51, the chunk's last anchor); nn.7-10 belong to bon-luc-c5-v17-26 (n.7 para 40 *ibi*,
             # 123R, *Vers. 20; tertium habetur v. 26.*). Blocks L (p.122 n.11 tail) 1-6 head / R 6 tail + 7-10:
             # n.6 RUNS OVER THE GUTTER (mine). Para 39 closes at ~0.19 of 123R directly above para 40.
             # Gutter 1162 (band 1132-1192, rule 1161-1165).
             # Re-read whole by bon-luc-c5-v17-26 at 0.75x and 1.7x: count 10 and the split right; nn.7-10 print
             # in the RIGHT block below n.6's tail, anchors all 123R (n.7 *ibi*, n.8 *Iesus*, n.9 *vigesimo
             # tertio*, n.10 *secundo*).
    124: 12, # bon-luc-c5-v17-26. Anchors L 1-6 / R 7-12. Blocks L 1-7 / R 8-12, none over the gutter (n.7,
             # Gal. 6, 2, anchors R and prints last in the L block). Gutter 1292 (default 1296 on 57 px; profile
             # band 1264-1319, rule 1286-1298 heavy, midpoint 1291-1292).
    125: 14, # bon-luc-c5-v17-26. Anchors L 1-6 / R 7-14. Blocks L 1-10 / R 11-14, none over the gutter.
             # n.13's numeral prints like *18* (worn 3; sequence 12-13-14). Gutter 1176 (band 1146-1207).
    126: 11, # bon-luc-c5-v17-26. Anchors L 1-5 / R 6-11. Blocks L 1-7 head / R 7 tail + 8-11: n.7 (Glossa,
             # Jerome on Matth. 9, 5) RUNS OVER THE GUTTER (*Glossa ordinaria: « Ecce,* | *per remissionem
             # poenae...*); n.11 (Martial, Sipontinus, Card. Hugo) RUNS OVER THE PAGE: its tail (*Sipontinus:
             # Grabatum proprie...* to *...quod scilicet est caput.*) opens p.127's LEFT footer block unnumbered.
             # Gutter 1283 (band 1252-1313).
    127: 11, # bon-luc-c5-v17-26. Anchors L 1-6 / R 7-11. Blocks L (p.126 n.11 tail) 1-3 / R 4-11, none over
             # the gutter. Gutter 1163 (band 1134-1194).
    128: 12, # FULL leaf count; SHARED. nn.1-9 bon-luc-c5-v17-26's (n.9 at para 62 *secundo*, Eccli. 32, 15,
             # the chunk's last anchor, 128R); nn.10-12 belong to bon-luc-c5-v27-39 (n.10 para 63 *Supra*, below
             # the 128R t4 *Secundo, quomodo vocentur discipuli de statu culpae.*: *Cfr. n. 1.*; n.11 *Cap. 6, 1.*;
             # n.12 *Vers. 30; tertium habetur v. 33.*). Anchors L 1-6 / R 7-12. Blocks L 1-5 / R 6-12, none over
             # the gutter or the page. Gutter 1279 (band 1249-1308).
    129: 12, # bon-luc-c5-v27-39. Anchors L 1-6 / R 7-12. Blocks L 1-4 head / R 4 tail + 5-12: n.4 (Bl. Albert
             # on *publicanus*) RUNS OVER THE GUTTER (*...cum extorsione accipiebantur, et* | *ideo tale officium
             # infame est.*). Gutter 1190 (rows 0.10-0.45; 1191 at 0.45-0.80, 62 px).
    130: 14, # bon-luc-c5-v27-39. Anchors L 1-7 / R 8-14. Blocks L 1-9 head / R 9 tail + 10-14: n.9 (Glossa
             # ordinaria on Matth. 9, 9 + Jerome) RUNS OVER THE GUTTER (*...divina potentia in-* | *tus operante
             # tractus*); nn.8-9 print LEFT, anchor RIGHT. n.7's Lucan verse set as a centred line. Gutter 1266.
    131: 12, # bon-luc-c5-v27-39. Anchors L 1-7 / R 8-12. Blocks L 1-4 head (nn.1-2 share a line) / R 4 tail
             # + 5-12: n.4 (Jerome on Matth. 9, 13 + variants) RUNS OVER THE GUTTER (*...pro poterant praesentia
             # [H* | *in praesentia] Christi conteri*); nn.5-7 anchor LEFT, print RIGHT. Gutter 1179 (profile
             # band 1152-1206, rule 1174-1185).
    132: 10, # bon-luc-c5-v27-39. Anchors L 1-5 / R 6-10. Blocks L 1-7 head / R 7 tail + 8-10: n.7 (Augustine,
             # de Consensu Evang. II c. 27 n. 62) RUNS OVER THE GUTTER (*...Cur discipuli Ioannis et Pharisaeorum
             # ieiunant,* | *tui autem discipuli non ieiunant?*); nn.6-7 print LEFT, anchor RIGHT. Gutter 1275
             # (profile median; band 1250-1295, rule 1262-1284).
    133: 10, # bon-luc-c5-v27-39. Anchors L 1-5 / R 6-10. Blocks L 1-5 head / R 5 tail + 6-10: n.5 RUNS OVER THE
             # GUTTER (*Superius pro ad* | *tempus illud H...*); n.10 (codd. *pereunt*, Matth. 9, 17) RUNS OVER THE
             # PAGE: its tail (*...puntur utres, et vinum effunditur ». Superius pro rumpet...conservantur.*)
             # opens p.134's LEFT footer block unnumbered. Gutter 1157.
    134: 12, # FULL leaf count; SHARED. nn.1-7 bon-luc-c5-v27-39's (n.7 at para 85 *quinto*, II. Cor. 5, 17,
             # 134R, Cap. V's last anchor); nn.8-12 belong to bon-luc-c6-v1-11 (n.8 at Cap. VI para 1 *Supra*:
             # printed *Cap 5 27. n. 63. seqq.*; n.9 *defendere*; n.10 *ibi*; n.11 *oppositio*; n.12 para 2
             # *quarto*). Anchors L 1-4 / R 5-7 above `CAPITULUM VI.` (full measure, ~0.5 of the leaf); Cap. VI
             # L 8-10 / R 11-12 below it. Blocks L (p.133 n.10 tail) 1-8 / R 9-12, none over the gutter.
             # Gutter 1286 (1289 rows 0.10-0.45, 1283 rows 0.45-0.80).
             # bon-luc-c6-v1-11 re-read: nn.8-12 confirmed, n.12 ends on p.134 (p.135's block opens on n.1);
             # Cap. VI region gutter 1285 (rows 0.52-0.72), footer 1279.
    135: 10, # bon-luc-c6-v1-11. Anchors L 1-4 / R 5-10. Blocks L 1-5 head / R 5 tail + 6-10: n.5 (Bede,
             # *Retinuimus cum Vat. Beda*) RUNS OVER THE GUTTER (*...secundum Glos-* | *sam ordinariam*).
             # Gutter 1135.
    136: 10, # bon-luc-c6-v1-11. Anchors L 1-4 / R 5-10. Blocks L 1-7 / R 8-10 (nn.5-7 anchor RIGHT, print
             # LEFT); no runover. Gutter 1307 (band 1280-1334, heavy 14 px centre-rule island).
    137: 12, # bon-luc-c6-v1-11. Anchors L 1-6 / R 7-12. Blocks L 1-8 head / R 8 tail + 9-12: n.8 (Zach. 11, 17)
             # RUNS OVER THE GUTTER (*...Zachar. 11, 17: Bra-* | *chium eius*); nn.7-8 anchor RIGHT, print LEFT.
             # Gutter 1177.
    138: 13, # bon-luc-c6-v1-11. Anchors L 1-6 / R 7-13. Blocks L 1-9 head / R 9 tail + 10-13: n.9 (August.,
             # de Consensu Evang. II c. 35 n. 82) RUNS OVER THE GUTTER (*...quem fuerat sanatu-* | *rus*);
             # nn.7-9 anchor RIGHT, print LEFT. Gutter 1291 (band 1263-1319).
    139: 13, # bon-luc-c6-v1-11. Anchors L 1-6 / R 7-13. Blocks L 1-7 head / R 7 tail + 8-13: n.7 (Isai. 33, 6
             # + Aristotle, Boethius) RUNS OVER THE GUTTER (*...II. Rhetor.* | *c. 30. (c. 23.)*). Gutter 1172.
    140: 12, # FULL leaf count; SHARED. nn.1-7 bon-luc-c6-v1-11's (n.7 at para 23 *Angliae*, 140L, its last
             # anchor); nn.8-12 belong to bon-luc-c6-v12-19 (n.8 at para 24 *instructio*, below the 140R t3
             # *Tertio determinatur vocatorum instructio per duo.*; nn.9-12 in the divisio after it). Anchors
             # L 1-7 / R 8-12. Blocks L 1-7 head / R 7 tail + 8-12: n.7 (Oswald and Aidan, Bede) RUNS OVER THE
             # GUTTER (*...mentio fit,* | *fuit Aedanus*). Gutter 1276.
             # Re-read by bon-luc-c6-v12-19: nn.8-12 confirmed (n.9 / n.10 *Vers. 1.* side by side on one line).
    141: 13, # bon-luc-c6-v12-19. Anchors L 1-6 / R 7-13. Blocks L 1-10 head / R 10 tail + 11-13: n.10 (Matth. 5, 20
             # + August., IV. de Gen. ad lit. c. 2) RUNS OVER THE GUTTER (*...duodenario nu-* | *merum faciunt*).
             # Gutter 1173 (band 1144-1202, centre-rule island 1168-1178).
    142: 11, # bon-luc-c6-v12-19. Anchors L 1-5 / R 6-11. Blocks L 1-7 / R 8-11 (nn.6-7 anchor RIGHT, print
             # LEFT). No runover. Gutter 1288.
    143: 10, # bon-luc-c6-v12-19. Anchors L 1-5 / R 6-10. Blocks L 1-4 head / R 4 tail + 5-10: n.4 (Beda on
             # *Petrus*) RUNS OVER THE GUTTER (*...testetur...* | *Simon autem obediens*); n.10 (Ezech. 1 +
             # Gregory) RUNS OVER THE PAGE onto p.144 (*...ex quibus reliquae* | *virtutes oriuntur*). Gutter 1151.
    144: 9,  # bon-luc-c6-v12-19. Anchors L 1-4 / R 5-9. Blocks L (p.143 n.10 tail) 1-5 / R 6-9 (n.5 anchor
             # RIGHT, print LEFT). No gutter runover. Gutter 1311.
    145: 12, # bon-luc-c6-v12-19. Anchors L 1-8 / R 9-12. Blocks L 1-5 head / R 5 tail + 6-12: n.5 (Titus 1, 16
             # + variants, Du Cange) RUNS OVER THE GUTTER (*...et traduntur oc-* | *casione*); nn.6-8 anchor
             # LEFT, print RIGHT. Foot signature *S. Bonav. - Tom. VII.* / *19* (not text). Gutter 1151.
    146: 11, # bon-luc-c6-v12-19. Anchors L 1-5 / R 6-11. Blocks L 1-3 head / R 3 tail + 4-11: n.3 (Glossa
             # ordinaria in Luc. 6, 17) RUNS OVER THE GUTTER (*...intimetur,* | *quae etiam exteras*); nn.4-5
             # anchor LEFT, print RIGHT. Gutter 1300 (band 1271-1330 midpoint; the default 1309 on a 43 px run
             # rejected).
    147: 11, # FULL leaf count; SHARED. nn.1-9 bon-luc-c6-v12-19's (n.9 at para 48 *infra decimo quinto*, 147R,
             # its last anchor); nn.10-11 belong to bon-luc-c6-v20-26 (para 49 *Et ipse, elevatis oculis*, 147R
             # ~0.27, no heading). Anchors L 1-7 / R 8-11. Blocks L 1-6 head / R 6 tail + 7-11: n.6 (Jerome on
             # *Tyrus*) RUNS OVER THE GUTTER (*...de libro Iesu* | *(Iosue)*); n.7 anchor LEFT, print RIGHT.
             # Gutter 1159.
             # bon-luc-c6-v20-26 re-read the leaf: nn.10-11 confirmed in 147R (n.10 para 49 *ibi*, n.11 Eph. 3
             # *tertio*), both printed in the RIGHT block; count 11 confirmed.
    148: 10, # bon-luc-c6-v20-26. Anchors L 1-5 / R 6-10; blocks L 1-5 / R 6-10. No runover. Gutter 1321
             # (band 1291-1351; default 1324 on 58 px).
    149: 12, # bon-luc-c6-v20-26. Anchors L 1-6 / R 7-12. Blocks L 1-11 head / R 11 tail + 12: n.11 (I Pet.
             # 3:14 + Augustine Enarr. in Ps. 34) RUNS OVER THE GUTTER (*Qui factus est* | *nobis sapientia*);
             # nn.7-10 anchor RIGHT, print LEFT. Gutter 1144 (band 1113-1175).
    150: 11, # bon-luc-c6-v20-26. Anchors L 1-5 / R 6-11. Blocks L 1-7 head / R 7 tail + 8-11: n.7 (Tob. 5:4
             # + fraudatur) RUNS OVER THE GUTTER (*et Esther* | *16, 22. seq.*); n.6 anchors RIGHT, prints LEFT.
             # Gutter 1297 (band 1267-1327).
    151: 12, # bon-luc-c6-v20-26. Anchors L 1-6 / R 7-12. Blocks L 1-4 / R 5-12 (nn.5-6 anchor LEFT, print
             # RIGHT). n.12 (Vulgate omits *omnes*) RUNS OVER THE PAGE onto p.152's left block head (*Duo seqq.
             # loci* | *sunt Prov. 27, 14.*). Gutter 1171 (band 1142-1200).
    152: 14, # bon-luc-c6-v20-26, the WHOLE register (para 63 closes at 152R foot; para 64 opens 153L top, no
             # heading). Anchors L 1-7 / R 8-14. Blocks L (p.151 n.12 tail) 1-8 head / R 8 tail + 9-14: n.8
             # (I John 4:18) RUNS OVER THE GUTTER (*foras mittit timo-* | *rem...*). Gutter 1312 (band 1283-1341).
    153: 13, # bon-luc-c6-v27-31, the WHOLE register (para 64 opens 153L top, no heading). Anchors L 1-4 / R 5-13.
             # Blocks L 1-8 / R 9-13 (nn.5-8 anchor RIGHT, print LEFT). n.13 (III Sent. d.30 + Apolog. pauperum
             # + codd.) RUNS OVER THE PAGE onto p.154's left block head (*sed si astringit* | *perfectos [!
             # imperfectos]*). Gutter 1169 (band 1139-1200, rule 1167-1173; the default 1174 was 5 px off).
    154: 11, # bon-luc-c6-v27-31. Anchors L 1-5 / R 6-11. Blocks L (p.153 n.13 tail) 1-5 head / R 5 tail + 6-11:
             # n.5 (Acts 23:10) RUNS OVER THE GUTTER (*ne discerperetur Paulus ab* | *ipsis*). Gutter 1299
             # (band 1271-1328, rule 1296-1304).
    155: 13, # bon-luc-c6-v27-31. Anchors L 1-7 / R 8-13. Blocks L 1-6 / R 7-13 (n.7 anchors LEFT, prints
             # RIGHT). No runover. Gutter 1158 (band 1127-1189, rule 1157-1159).
    156: 9,  # SHARED. nn.1-2 bon-luc-c6-v27-31 (para 76, 156L; both print first in the LEFT block); nn.3-9
             # bon-luc-c6-v32-38 (para 77 opens ~0.50 of 156L, no heading; n.3 *Vulgata eos.* at its *illos*).
             # Blocks L 1-4 / R 5-9 (read at overview scale for the hand-off). Gutter 1311 (rows 0.20-0.50,
             # band 1281-1342, rule 1309-1314). bon-luc-c6-v32-38 CONFIRMED on the plate: nn.3-4 anchor LEFT
             # (para 77 *illos*, *superius*), nn.5-9 RIGHT; blocks L 1-4 / R 5-9, no runover. Gutter for the
             # para 77 region (rows 0.50-0.80) 1313 (band 1283-1344, rule 1312-1315).
    157: 12, # bon-luc-c6-v32-38, the WHOLE register. Anchors L 1-8 / R 9-12. Blocks L 1-7 / R 8-12 (n.8,
             # I Sent. d.47 + IV Sent. d.33, anchors LEFT at para 81 *mali*, prints RIGHT). No runover.
             # Gutter 1168 (band 1140-1197, rule 1165-1173).
    158: 12, # bon-luc-c6-v32-38. Anchors L 1-7 / R 8-12. Blocks L 1-6 / R 7-12 (n.7, Joel 2:13, anchors LEFT,
             # prints RIGHT). No runover. Gutter 1298 (band 1270-1326, rule 1292-1303).
    159: 11, # bon-luc-c6-v32-38. Anchors L 1-5 / R 6-11. Blocks L 1-7 / R (n.7 tail) 8-11: nn.6-7 anchor
             # RIGHT, print LEFT; n.7 (Job 5:26 + Gregory, Moral. VI c.37) RUNS OVER THE GUTTER (*vitae prae-* |
             # *sentis opera*). Gutter 1161 (band 1131-1191, rule 1158-1163).
    160: 10, # SHARED. nn.1-6 bon-luc-c6-v32-38 (paras 90-91, 160L; para 91 closes at 160L foot); nn.7-10
             # bon-luc-c6-v39-49 (para 92 *Dicebat autem illis et similitudinem* opens 160R top, no heading,
             # marginale *In parte 2. documenta similitudinaria traduntur quadrupliciter.*; n.7 at its *ibi*).
             # Anchors L 1-6 / R 7-10. Blocks L 1-4 head / R 4 tail + 5-10: n.4 (Augustine, City of God XXI +
             # Ep. 102) RUNS OVER THE GUTTER (*Illud enim fit longa* | *mora*). Gutter 1289 (band 1261-1317,
             # rule 1283-1294; rows 0.10-0.80).
             # Re-read by bon-luc-c6-v39-49: nn.7-10 all anchor 160R (n.7 para 92 *ibi*, n.8 *tertio*, n.9
             # *quinquagesimo*, n.10 *Gregorius*), all print in the RIGHT block; hand-off true in every digit.
    161: 10, # bon-luc-c6-v39-49. Anchors L 1-6 / R 7-10. Blocks L 1-5 / R 6-10 (n.6, John 13:12 ff., anchors
             # LEFT, prints RIGHT). No runover. n.4 *pag. 145 ... n. 52* and p.160 n.10's *pag. 146 ...
             # n. 53* are two consecutive Gregory sections (bon-sap-c6), both right. Gutter 1174 (band 1144-1204, rule 1173-1179).
    162: 9,  # bon-luc-c6-v39-49. Anchors L 1-6 / R 7-9. Blocks L 1-5 head / R 5 tail + 6-9: n.5 (Jas 4:8 +
             # the *trabes / trabs* variant) RUNS OVER THE GUTTER (*I. Tim. 4, 16. —* | *Superius pro ut trabes*).
             # n.1's Cato distich set as two centred verse lines. Gutter 1304 (band 1275-1334, rule 1300-1310).
    163: 14, # bon-luc-c6-v39-49. Anchors L 1-7 / R 8-14. Blocks L 1-7 / R 8-14. No runover. Gutter 1161
             # (band 1134-1189, rule 1156-1167).
    164: 14, # bon-luc-c6-v39-49. Anchors L 1-7 / R 8-14. Blocks L 1-7 / R 8-14. No runover. Gutter 1288
             # (band 1261-1316, rule 1282-1295).
    165: 12, # SHARED. nn.1-9 bon-luc-c6-v39-49 (paras 108-111; para 111 closes ~0.47 of 165R on *documenta
             # divina habent terminum.* directly above the full-measure CAPITULUM VII.); nn.10-12
             # bon-luc-c7-v1-16 (n.10 at c.7 para 1 *veritatem*, n.11 at its first *ibi*, n.12 at the 165R
             # divisio's *ibi*). Mine: anchors L 1-4 / R 5-9; blocks L 1-6 / R 7-9 (nn.5-6 anchor RIGHT, print
             # LEFT). No runover. Gutter for the Cap. VI region 1165 (rows 0.06-0.50, band 1133-1197, rule
             # 1162-1167); measure the Cap. VII region separately.
             # Re-read by bon-luc-c7-v1-16: nn.10-11 anchor 165L (c.7 para 1 *veritatem*, first *ibi*), n.12
             # anchors 165R (the un-numbered continuation of para 1 under the 165R t4, *quae ibi*); all
             # three print in the RIGHT block below n.9; hand-off true in every digit. Cap. VII region
             # gutter 1169 (rows 0.58-0.80, band 1139-1200, rule 1166-1172).
    166: 10, # bon-luc-c7-v1-16. Anchors L 1-5 / R 6-10. Blocks L 1-5 / R 6-10. No runover. Gutter 1268
             # (band 1241-1296, rule 1264-1275).
    167: 14, # bon-luc-c7-v1-16. Anchors L 1-9 / R 10-14. Blocks L 1-7 / R 8-14 (nn.8-9 anchor LEFT, print
             # RIGHT). No runover. Gutter 1174 (band 1144-1204, rule 1172-1177).
    168: 12, # bon-luc-c7-v1-16. Anchors L 1-6 / R 7-12. Blocks L 1-6 / R 7-12. No runover. Corrigenda
             # (t. VII p. 858) at 168L l. 4 from foot, para 12 *dignitatem* -> *indignitatem*. Gutter 1291
             # (band 1264-1318, rule 1286-1298).
    169: 12, # bon-luc-c7-v1-16. Anchors L 1-7 / R 8-12. Blocks L 1-6 head / R 6 tail + 7-12: n.6 (Ps 147:15
             # + Rom 10:10 + I Sent. d.27) RUNS OVER THE GUTTER (*Sequitur Rom. 10, 10. —* | *Pro propositione
             # non refert*). Gutter 1171 (band 1141-1202, rule 1169-1175).
    170: 12, # bon-luc-c7-v1-16. Anchors L 1-6 / R 7-12. Blocks L 1-5 / R 6-12 (n.6 anchors LEFT, prints
             # RIGHT). No runover. Gutter 1279 (band 1250-1309, rule 1276-1282).
    171: 12, # bon-luc-c7-v1-16. Anchors L 1-6 / R 7-12. Blocks L 1-7 / R 8-12 (n.7 anchors RIGHT, prints
             # LEFT). No runover. Gutter 1173 (rows 0.30-0.60, band 1143-1203, rule 1169-1176; the 0.10-0.80
             # window returned a 17 px island).
    172: 13, # bon-luc-c7-v1-16. Anchors L 1-5 / R 6-13. Blocks L 1-8 / R 9-13 (nn.6-8 anchor RIGHT, print
             # LEFT). No runover. Gutter 1289 (rows 0.20-0.50, band 1258-1319, rule 1286-1291).
    173: 11, # SHARED. nn.1-2 bon-luc-c7-v1-16 (para 32's close, 173L top: n.1 *Iob decimo*, n.2 *quarti
             # Regum quarto*; both print at the head of the LEFT block); nn.3-11 bon-luc-c7-v17-23 (para 33
             # *Et exiit hic sermo* under the 173L t4 *Secundo, declaratur sublimitas Doctoris propter
             # evidentiam veritatis per testimonium Praecursoris.*; n.3 at its *ibi*). Anchors (c7-v17-23)
             # L 3-4 / R 5-11; blocks L 1-7 head / R 7 tail + 8-11: n.7 (Bede) RUNS OVER THE GUTTER.
             # Gutter above the heading 1172 (rows 0.06-0.40, band 1142-1203, rule 1170-1175); below it
             # 1171 (rows 0.45-0.75, band 1140-1202, rule 1169-1173).
    174: 13, # bon-luc-c7-v17-23. Anchors L 1-7 / R 8-13. Blocks L 1-6 head / R 6 tail + 7-13: n.6 (John 6:5
             # + Jerome) RUNS OVER THE GUTTER; n.7 anchors LEFT, prints RIGHT. Gutter 1317 (rows 0.15-0.60,
             # band 1290-1344, 55 px, heavy 13 px rule 1311-1323).
    175: 13, # bon-luc-c7-v17-23. Anchors L 1-6 / R 7-13. Blocks L 1-6 / R 7-13. No runover. Gutter 1165
             # (band 1136-1195, rule 1161-1169).
    176: 14, # bon-luc-c7-v17-23. Anchors L 1-8 / R 9-14. Blocks L 1-7 / R 8-14 (n.8 anchors LEFT, prints
             # RIGHT). No runover. Gutter 1291 (band 1260-1322, rule 1289-1293).
    177: 14, # SHARED. nn.1-7 bon-luc-c7-v17-23 (para 45's close and para 46, all anchored 177L); nn.8-14
             # bon-luc-c7-v24-35 (para 47 *Et cum discessissent etc. Supra*, opening ~0.57 of 177L with NO
             # heading; n.8 *Cfr. supra n. 33.* at its *Supra*). Blocks L 1-6 / R 7-14 (n.7 anchors LEFT,
             # prints RIGHT). Gutter 1182 (rows 0.10-0.50, band 1151-1214, rule 1181-1184).
             # Re-derived by bon-luc-c7-v24-35: anchors (its) L 8-9 / R 10-14, all printed in the RIGHT block.
    178: 13, # bon-luc-c7-v24-35. Anchors L 1-6 / R 7-13. Blocks L 1-4 / R 5-13 (nn.5-6 anchor LEFT, print
             # RIGHT). No runover. Gutter 1280 (rows 0.15-0.60, band 1250-1310, rule 1277-1283).
    179: 12, # bon-luc-c7-v24-35. Anchors L 1-5 / R 6-12. Blocks L 1-7 head / R 7 tail + 8-12: n.7 (Luke 7:28
             # Vulgate + Gregory) RUNS OVER THE GUTTER. Gutter 1181 (band 1151-1211, rule 1178-1183).
    180: 11, # bon-luc-c7-v24-35. Anchors L 1-6 / R 7-11. Blocks L 1-4 / R 5-11 (nn.5-6 anchor LEFT, print
             # RIGHT). No runover. Gutter 1286 (band 1255-1317, rule 1285-1287).
    181: 12, # bon-luc-c7-v24-35. Anchors L 1-6 / R 7-12 (n.7 at *mandu-|cans* at the head of 181R). Blocks
             # L 1-7 head / R 7 tail + 8-12: n.7 RUNS OVER THE GUTTER. Gutter 1154 (band 1123-1185, rule 1152-1156).
    182: 12, # SHARED. nn.1-3 bon-luc-c7-v24-35 (para 61's close, 182L top: n.1 *primae ad Corinthios primo*,
             # n.2 *Ecclesiastici quarto*, n.3 *Ecclesiastici tertio*); nn.4-12 bon-luc-c7-v36-50 (para 62
             # *Rogabat autem illum quidam Pharisaeus* under the 182L t4 *Tertio declaratur sublimitas Doctoris
             # propter affluentiam pietatis tripliciter.*; n.4 at *Pharisaeus*). Blocks L 1-5 / R 6-12.
             # Gutter 1312 (rows 0.15-0.60, band 1284-1341, rule 1309-1317). Hand-off re-derived true by
             # bon-luc-c7-v36-50 (nn.4-5 anchor 182L, nn.6-12 182R).
    183: 10, # bon-luc-c7-v36-50. Anchors L 1-5 / R 6-10. Blocks L 1-6 head / R 6 tail + 7-10: n.6 (Luke 18:13
             # + Bernard + tom. VI / tom. IV refs) RUNS OVER THE GUTTER. Gutter 1170 (band 1140-1201, rule 1167-1172).
    184: 10, # bon-luc-c7-v36-50. Anchors L 1-5 / R 6-10. Blocks L 1-4 / R 5-10 (n.5 anchors LEFT, prints
             # RIGHT). No runover. Gutter 1304 (band 1276-1333, rule 1299-1310).
    185: 11, # bon-luc-c7-v36-50. Anchors L 1-7 / R 8-11. Blocks L 1-5 / R 6-11 (nn.6-7 anchor LEFT, print
             # RIGHT). No runover. Gutter 1166 (band 1135-1197, rule 1164-1168).
    186: 14, # bon-luc-c7-v36-50. Anchors L 1-7 / R 8-14. Blocks L 1-5 / R 6-14 (nn.6-7 anchor LEFT, print
             # RIGHT). No runover. Gutter 1302 (rows 0.30-0.55, band 1273-1331, rule 1298-1306).
    187: 13, # bon-luc-c7-v36-50. Anchors L 1-8 / R 9-13. Blocks L 1-10 head / R 10 tail + 11-13: n.10 RUNS
             # OVER THE GUTTER. Gutter 1162 (band 1131-1193, rule 1160-1164).
    188: 8,  # SHARED. nn.1-5 bon-luc-c7-v36-50 (Cap. VII's last para 84 closes ~0.44 of 188R above the
             # full-measure CAPITULUM VIII. at ~0.47; n.1 *Manasses*, n.2 *Isaiae quadragesimo tertio* 188L;
             # n.3 *Beda*, n.4 *Matthaei primo*, n.5 *ad Romanos quinto* 188R); nn.6-8 Cap. VIII (para 1 under
             # the 188L t4 *In secunda parte Apostoli instruuntur specialiter in doctrina mystica Scripturarum.*:
             # n.6 at *Supra*, n.7 at *ibi* 188L; n.8 at *ibi* 188R under the 188R t4). Blocks L 1-4 / R 5-8
             # (nn.3-4 anchor RIGHT, print LEFT). Gutter 1280 (rows 0.10-0.45, band 1253-1308, rule 1275-1286).
             # Hand-off re-derived true by bon-luc-c8-v1-10 (nn.6-7 anchor 188L, n.8 188R; all three print in the
             # RIGHT block). Gutter below the heading 1289 (rows 0.55-0.80, band 1259-1319, rule 1286-1293).
    189: 11, # bon-luc-c8-v1-10. Anchors L 1-4 / R 5-11. Blocks L 1-7 / R 8-11 (nn.5-7 anchor RIGHT, print
             # LEFT). No runover. Gutter 1159 (band 1131-1187, rule 1155-1165).
    190: 10, # bon-luc-c8-v1-10. Anchors L 1-6 / R 7-10. Blocks L 1-5 head / R 5 tail + 6-10: n.5 (Chrysostom,
             # Exp. in Ps. 48 + Hom. 44 in Matth.) RUNS OVER THE GUTTER (*excitat... Nec* | *ideo solum*). n.6
             # anchors LEFT, prints RIGHT. Gutter 1283 (band 1252-1314, rule 1281-1285).
    191: 11, # bon-luc-c8-v1-10. Anchors L 1-7 / R 8-11. Blocks L 1-6 / R 7-11 (n.7 anchors LEFT, prints
             # RIGHT). No runover. Gutter 1163 (band 1133-1194, rule 1161-1166).
    192: 10, # bon-luc-c8-v1-10. Anchors L 1-6 / R 7-10. Blocks L 1-4 / R 5-10 (nn.5-6 anchor LEFT, print
             # RIGHT). No runover. Gutter 1304 (band 1274-1335, rule 1301-1308).
    193: 13, # SHARED. nn.1-9 bon-luc-c8-v1-10 (para 16 closes ~0.26 of 193R on *...revelasti ea parvulis ».*
             # above the t4 *Secundo ponitur informatio apostolica in apertis eloquiis per duo.* at ~0.28; n.9 at
             # *Matthaei undecimo* 193R); nn.10-13 bon-luc-c8-v11-21 (para 17 under the t4: n.10 at the first
             # *ibi*, nn.11-13 below). Anchors L 1-7 / R 8-13. Blocks L 1-6 head / R 6 tail + 7-13: n.6
             # (Chrysostom, Hom. 45 in Matth.) RUNS OVER THE GUTTER (*dicebant [Matth.* | *9, 34.]*); n.7 anchors
             # LEFT, prints RIGHT. Gutter 1144 (rows 0.15-0.60, band 1113-1176, rule 1143-1145).
             # Hand-off re-derived true by bon-luc-c8-v11-21 (n.10 at para 17's first *ibi*, n.11 at its second,
             # n.12 *Ioannis decimo sexto*, n.13 *Iacobi primo*; all four 193R below the t4, all four print RIGHT).
             # Gutter below the t4 1144 (rows 0.30-0.62, band 1113-1175, rule 1143-1146).
    194: 11, # bon-luc-c8-v11-21. Anchors L 1-6 / R 7-11. Blocks L 1-5 / R 6-11 (n.6 anchors LEFT, prints
             # RIGHT). No runover. Gutter 1291 (band 1261-1321, rule 1287-1293).
    195: 12, # bon-luc-c8-v11-21. Anchors L 1-5 / R 6-12. Blocks L 1-7 / R 8-12 (nn.6-7 anchor RIGHT, print
             # LEFT). No runover. Gutter 1170 (band 1142-1198, 57 px, heavy rule 1165-1175).
    196: 12, # bon-luc-c8-v11-21. Anchors L 1-7 / R 8-12. Blocks L 1-5 / R 6-12 (nn.6-7 anchor LEFT, print
             # RIGHT). No runover. Gutter 1304 (band 1273-1335, rule 1303-1306).
    197: 11, # bon-luc-c8-v11-21. Anchors L 1-6 / R 7-11. Blocks L 1-5 head / R 5 tail + 6-11: n.5 (Vulgata
             # *illo*; A C D; Matth. 13, 12) RUNS OVER THE GUTTER (*...auferetur ab eo.* | *— Sequuntur Luc. 19,
             # 24*). n.6 anchors LEFT, prints RIGHT. Gutter 1154 (band 1124-1185, rule 1152-1158).
    198: 11, # SHARED. nn.1-6 bon-luc-c8-v11-21 (para 33 closes ~0.07 of 198R on *...non potest meus esse
             # discipulus ».* above the t4 *Tertio ponitur confirmatio authentica in manifestis miraculis.* at
             # ~0.12; all six anchor 198L); nn.7-11 bon-luc-c8-v22-25 (para 34 under the t4: n.7 *Factum est*,
             # n.8 *omne verbum*, n.9 first *ibi*, n.10 *ibi: Navigantibus*, n.11 *ascensus naviculae*; all 198R).
             # Blocks L 1-4 head / R 4 tail + 5-11: n.4 (Ioan. 1, 12; August.; D G H) RUNS OVER THE GUTTER
             # (*D G H et ideo haec* | *praetermittenda*); nn.5-6 anchor LEFT, print RIGHT. Gutter below the
             # heading 1316 (rows 0.15-0.70, band 1287-1345, rule 1312-1320).
             # Hand-off re-derived true by bon-luc-c8-v22-25 (nn.7-11 at *Factum est*, *omne verbum*, first
             # *ibi*, *ibi: Navigantibus*, *ascensus naviculae*; all five 198R below the t4, all five print RIGHT).
    199: 14, # bon-luc-c8-v22-25. Anchors L 1-8 / R 9-14. Blocks L 1-9 head / R 9 tail + 10-14: n.9 (Marc. 4,
             # 37; Ionae 1, 4; Vat. *venit et*, *dispositione*) RUNS OVER THE GUTTER (*pro dispen-* | *satione*).
             # Gutter 1130 (band 1099-1161, rule 1129-1131). n.7 *notam 9* points to p.198 n.10 (slip, as printed).
    200: 12, # bon-luc-c8-v22-25. Anchors L 1-6 / R 7-12. Blocks L 1-9 / R 10-12 (nn.7-9 anchor RIGHT, print
             # LEFT). No runover. Gutter 1281 (rows 0.20-0.50, band 1253-1310, rule 1278-1286; 1288 at 0.50-0.78).
    201: 12, # SHARED. nn.1-10 bon-luc-c8-v22-25 (para 45 closes ~0.43 of 201R on *...transitus animae
             # poenitentis.*; anchors L 1-6 / R 7-10); nn.11-12 bon-luc-c8-v26-33 (para 46 below, no heading:
             # n.11 *regionem*, n.12 *ibi: Et rogabant illum*; both 201R). Blocks L 1-6 head / R 6 tail + 7-12:
             # n.6 (Ezech. 1, 4; Iob 1, 19; tom. III. pag. 555-556) RUNS OVER THE GUTTER (*(gaudium* | *et dolor*).
             # Gutter 1167 (rows 0.20-0.50, band 1136-1198, rule 1166-1168).
             # Hand-off re-derived true by bon-luc-c8-v26-33 (n.11 at para 46's *regionem*, n.12 at the *ibi* of
             # *Et rogabant illum*; both 201R below para 45's close, both print RIGHT). Gutter re-measured below the
             # joint: 1167 (rows 0.45-0.75, band 1136-1198).
    202: 10, # bon-luc-c8-v26-33. Anchors L 1-5 / R 6-10. Blocks L 1-5 head / R 5 tail + 6-10: n.5 (Chrysost.,
             # Homil. 28 in Matth.; August., II. de Consensu) RUNS OVER THE GUTTER (*a Matthaeo* | *differre*).
             # Gutter 1300 (rows 0.20-0.50, band 1272-1329, rule island 1295-1306).
    203: 12, # bon-luc-c8-v26-33. Anchors L 1-6 / R 7-12. Blocks L 1-8 head / R 8 tail + 9-12: n.8 (I. Reg. 18,
             # 10; ibid. 16, 23) RUNS OVER THE GUTTER (*quandocum-* | *que*); n.7 anchors RIGHT, prints LEFT.
             # Gutter 1154 (rows 0.20-0.50, band 1123-1185, rule 1152-1156).
    204: 12, # bon-luc-c8-v26-33. Anchors L 1-5 / R 6-12. Blocks L 1-6 / R 7-12 (n.6 anchors RIGHT, prints LEFT).
             # No runover. Gutter 1296 (rows 0.20-0.50, band 1265-1327, rule 1295-1299).
    205: 11, # SHARED. nn.1-6 bon-luc-c8-v26-33 (para 59 closes ~0.28 of 205R on *...infinitis animalibus
             # brutis.*; anchors L 1-5 / R 6); nn.7-11 bon-luc-c8-v34-39 (para 60 *Quod ut viderunt factum* below,
             # no heading: n.7 *tertio*, n.8 *Ioannis decimo*, n.9 *Iob decimo nono*, n.10 *Iob primo*, n.11
             # *quarti Regum septimo*; all 205R). Blocks L 1-3 / R 4-11 (nn.4-5 anchor LEFT, print RIGHT). No
             # runover. Gutter 1139 (rows 0.20-0.50, band 1109-1170, rule 1136-1143).
             # Hand-off re-derived true by bon-luc-c8-v34-39 (nn.7-11 all 205R below para 59's close, all print
             # RIGHT). Gutter re-measured below the joint: 1137 (rows 0.30-0.75, band 1108-1167).
    206: 13, # bon-luc-c8-v34-39. Anchors L 1-5 / R 6-13. Blocks L 1-7 / R 8-13 (nn.6-7 anchor RIGHT, print
             # LEFT). n.13 (Iob 21, 14; Hieron. in Matth. 8, 34) RUNS OVER THE PAGE: its tail (*praesentia Domini
             # indignos ... Exi a me etc.*) heads p.207's LEFT footer block, unnumbered, above p.207 n.1.
             # Gutter 1295 (rows 0.20-0.50, band 1267-1324, rule 1292-1299).
    207: 12, # bon-luc-c8-v34-39. Anchors L 1-6 / R 7-12. Blocks L (p.206 n.13 tail) + 1-8 / R 9-12 (nn.7-8
             # anchor RIGHT, print LEFT). No gutter runover. Gutter 1152 (rows 0.20-0.50, band 1121-1184).
    208: 11, # SHARED. nn.1-9 bon-luc-c8-v34-39 (para 71 closes ~0.49 of 208R on *...omnibus nuntiavit.*;
             # anchors L 1-5 / R 6-9); nn.10-11 bon-luc-c8-v40-48 (para 72 *Factum est autem, cum rediisset
             # Iesus* below, no heading: n.10 *Supra*, n.11 *ibi: Adhuc illo loquente*; both 208R). Blocks
             # L 1-4 / R 5-11 (n.5 anchors LEFT, prints RIGHT). No runover. Gutter 1305 (rows 0.20-0.50,
             # band 1276-1335, rule 1301-1309).
             # Hand-off re-derived true by bon-luc-c8-v40-48 (n.10 *Supra*, n.11 *ibi: Adhuc illo loquente*; both
             # 208R below para 71, both print RIGHT). Gutter re-measured below the joint: 1313 (rows 0.50-0.70,
             # band 1284-1342, rule 1308-1316).
    209: 13, # bon-luc-c8-v40-48. Anchors L 1-5 / R 6-13. Blocks L 1-6 / R 7-13 (n.6 anchors RIGHT, prints LEFT).
             # No runover. Gutter 1155 (rows 0.20-0.50, band 1124-1186, rule 1154-1157).
    210: 12, # bon-luc-c8-v40-48. Anchors L 1-6 / R 7-12. Blocks L 1-5 / R 6-12 (n.6 anchors LEFT, prints RIGHT).
             # No runover. Gutter 1289 (rows 0.20-0.50, band 1260-1319, rule 1287-1292).
    211: 11, # bon-luc-c8-v40-48. Anchors L 1-6 / R 7-11. Blocks L 1-5 / R (n.5 tail) + 6-11. n.5 RUNS OVER THE
             # GUTTER (*...Superius post par-* | *ticulae H addit ...*). Gutter 1156 (rows 0.20-0.50, band 1127-1185).
    212: 12, # bon-luc-c8-v40-48. Anchors L 1-6 / R 7-12. Blocks L 1-6 / R 7-12. No runover. Gutter 1279 (rows
             # 0.20-0.50, band 1249-1310, rule 1277-1280).
    213: 11, # SHARED. nn.1-3 bon-luc-c8-v40-48 (para 86 closes ~0.46 of 213L on *...cogitatione armamini.*; all
             # three anchor 213L); nn.4-11 bon-luc-c8-v49-56 (para 87 *Adhuc illo loquente* below, no heading: n.4
             # *puellae*, n.5 *ibi: Et cum pervenisset*, n.6 *Danielis decimo*, n.7 *secundi Regum duodecimo*, n.8
             # *Magistrum*, n.9 *Ioannis quinto*, n.10 *Proverbiorum vigesimo sexto*, n.11 *Dixit*; nn.4-5 L,
             # 6-11 R). Blocks L 1-8 / R (n.8 tail) + 9-11 (n.8 RUNS OVER THE GUTTER). Gutter 1158 (rows
             # 0.10-0.45, band 1128-1188, rule 1154-1161).
             # Hand-off re-derived true by bon-luc-c8-v49-56 (nn.4-11, every digit and anchor). Gutter re-measured
             # below the joint: 1153 (rows 0.50-0.75, band 1124-1183, rule 1151-1155).
    214: 13, # bon-luc-c8-v49-56. Anchors L 1-7 / R 8-13. Blocks L 1-7 / R (n.7 tail) + 8-13. n.7 RUNS OVER THE
             # GUTTER (*...Subinde allegantur Luc.* | *9, 28; Matth. 17, 1. ...*). Gutter 1297 (rows 0.20-0.50,
             # band 1267-1328, rule 1296-1300).
    215: 11, # bon-luc-c8-v49-56. Anchors L 1-7 / R 8-11. Blocks L 1-6 / R (n.6 tail) + 7-11 (n.6 RUNS OVER THE
             # GUTTER, *...Sequitur* | *Prov. 15, 5.*; n.7 anchors LEFT, prints RIGHT). Gutter 1144 (rows 0.20-0.50,
             # band 1113-1175, rule 1142-1146).
    216: 11, # SHARED. nn.1-7 bon-luc-c8-v49-56 (para 99 closes ~0.37 on *Et sic intelligitur illud praeceptum.*
             # above the full-measure CAPITULUM IX.; nn.1-4 anchor 216L, 5-7 216R); nn.8-11 bon-luc-c9-v1-9 (n.8
             # para 1 *Iesus*, n.9 *ibi: Designavit autem* (both 216L), n.10 *ibi: Et factum est, cum solus esset
             # orans*, n.11 *ibi: Et reversi Apostoli* (both 216R)). Blocks L 1-3 / R 4-11 (n.4 anchors LEFT,
             # prints RIGHT). No runover. Gutter 1300 above the heading (rows 0.10-0.40, band 1270-1330, rule
             # 1299-1303); 1304 below it (rows 0.44-0.66, band 1273-1336, rule 1303-1306).
             # Hand-off re-derived true by bon-luc-c9-v1-9 (nn.8-11, every digit and anchor; all four print RIGHT).
             # Gutter re-measured below the heading: 1304 (rows 0.44-0.66, band 1273-1336, rule 1303-1306).
    217: 13, # bon-luc-c9-v1-9. Anchors L 1-5 / R 6-13. Blocks L 1-7 / R (n.7 tail) + 8-13. n.7 RUNS OVER THE
             # GUTTER (*...Beda, II. in Luc. 6, 13: Apostoli Graece,* | *Latine missi dicuntur. ...*); n.6 anchors
             # RIGHT, prints LEFT. Gutter 1155 (rows 0.20-0.50, band 1126-1185, rule 1152-1160).
    218: 12, # bon-luc-c9-v1-9. Anchors L 1-6 / R 7-12. Blocks L 1-4 / R 5-12 (nn.5-6 anchor LEFT, print RIGHT).
             # n.12 RUNS OVER THE PAGE: its tail (*...rigentibus una quis tunica ... in imitatione.*) heads p.219's
             # LEFT footer block. Gutter 1306 (rows 0.20-0.50, band 1276-1337, rule 1304-1308).
    219: 10, # bon-luc-c9-v1-9. Anchors L 1-5 / R 6-10. Blocks L (p.218 n.12 tail) + 1-5 / R 6-10. No runover of
             # its own. Gutter 1160 (rows 0.20-0.50, band 1129-1191, rule 1158-1162).
    220: 11, # SHARED. nn.1-10 bon-luc-c9-v1-9 (para 14 closes ~0.68 of 220R on *...videri et inveniri.*); n.11
             # bon-luc-c9-v10-17 (para 15 *Et reversi Apostoli nuntiaverunt*11, on 220R's last two lines: *Vide
             # supra pag. 216, notam 11.*). Anchors L 1-5 / R 6-11. Blocks L 1-5 / R 6-11. No runover. Gutter 1292
             # (rows 0.20-0.50, band 1261-1324, rule 1291-1294).
             # Hand-off re-derived true by bon-luc-c9-v10-17 (n.11 at para 15's *nuntiaverunt*, 220R's second-last
             # line; *Vide supra pag. 216, notam 11.*, printed last in the RIGHT block).
    221: 14, # bon-luc-c9-v10-17. Anchors L 1-6 / R 7-14. Blocks L 1-8 / R (n.8 tail) + 9-14. n.8 RUNS OVER THE
             # GUTTER (*...[Hieron., de Situ et nominibus locorum Hebraic.] invenimus.* | *Cfr. Glossa ordinaria (ex
             # Beda) in Matth. 14, 22. ...*); nn.7-8 anchor RIGHT, print LEFT. Gutter 1173 (rows 0.20-0.50, band
             # 1143-1204, rule 1170-1177).
    222: 12, # bon-luc-c9-v10-17. Anchors L 1-7 / R 8-12. Blocks L 1-8 / R (n.8 tail) + 9-12. n.8 RUNS OVER THE
             # GUTTER (*...Sequitur* | *Ps. 77, 19. ...*); n.8 anchors RIGHT, prints LEFT. Gutter 1314 (rows
             # 0.20-0.50, band 1286-1343, rule 1310-1318).
    223: 11, # bon-luc-c9-v10-17. Anchors L 1-4 / R 5-11. Blocks L 1-5 / R (n.5 tail) + 6-11. n.5 RUNS OVER THE
             # GUTTER (*...A C (D primi-* | *tus) Quinquagenos ...*); n.5 anchors RIGHT, prints LEFT. Gutter 1151
             # (rows 0.20-0.50, band 1120-1182, rule 1148-1152).
    224: 11, # bon-luc-c9-v10-17. Anchors L 1-4 / R 5-11. Blocks L 1-5 / R (n.5 tail) + 6-11. n.5 RUNS OVER THE
             # GUTTER (*...sed si ad eius medullam per-* | *veniatur, pascit et satiat. ...*); n.5 anchors RIGHT,
             # prints LEFT. Para 28 closes ~0.60 of 224R; the 225L t4 heads the next leaf. Gutter 1303 (rows
             # 0.20-0.50, band 1272-1335, rule 1302-1305).
    225: 11, # bon-luc-c9-v18-27 (opens at the head of 225L under the t4 *Via proficiendi dupliciter explicatur.*; p. 225
             # owes nothing backward). Anchors L 1-6 / R 7-11. Blocks L 1-7 / R 8-11. n.7 anchors RIGHT, prints LEFT. No
             # runover. Gutter 1139 (rows 0.20-0.50, band 1110-1169, rule 1136-1144).
    226: 11, # bon-luc-c9-v18-27. Anchors L 1-6 / R 7-11. Blocks L 1-9 / R (n.9 tail) + 10-11. n.9 RUNS OVER THE GUTTER
             # (*...Idem refert Glossa interlinearis in Marc. 8, 29. Cfr.* | *Chrysost., Homil. 54. ...*); nn.7-9 anchor
             # RIGHT, print LEFT. Gutter 1274 (rows 0.20-0.50, band 1243-1305, rule 1272-1275).
    227: 14, # bon-luc-c9-v18-27. Anchors L 1-7 / R 8-14. Blocks L 1-7 / R (n.7 tail) + 8-14. n.7 RUNS OVER THE GUTTER
             # (*...Pro duodecim A C D G discipulos, H* | *duodecim discipulos suos. ...*). Gutter 1176 (rows 0.20-0.50,
             # band 1146-1206, rule 1173-1178).
    228: 14, # bon-luc-c9-v18-27. Anchors L 1-7 / R 8-14. Blocks L 1-8 / R (n.8 tail) + 9-14. n.8 RUNS OVER THE GUTTER
             # (*...habetur in Declamationi-* | *bus de colloquio Simonis...*); n.8 anchors RIGHT, prints LEFT. Gutter 1299
             # (rows 0.20-0.50, band 1269-1329, rule 1297-1301).
    229: 14, # bon-luc-c9-v18-27. Anchors L 1-8 / R 9-14. Blocks L 1-6 / R 7-14. nn.7-8 anchor LEFT, print RIGHT. No
             # runover. Gutter 1172 (rows 0.20-0.50, band 1143-1202, rule 1169-1175).
    230: 13, # SHARED. n.1 bon-luc-c9-v18-27 (para 42 closes ~0.15 of 230L on *...sed futuram inquirimus.*; Heb. 12, 1 /
             # 13, 13); nn.2-13 bon-luc-c9-v28-31 (para 43 *Factum est autem post haec verba*, n.2 at *gloriae*, *Cfr.
             # supra n. 29.*; read at 0.3x for the hand-off only). Gutter 1320 (rows 0.20-0.50, band 1290-1351, rule
             # 1319-1323).
             # Re-derived by bon-luc-c9-v28-31: nn.2-13 true in digit and anchor. Anchors L 2-7 / R 8-13. Blocks L 1-10 /
             # R (n.10 tail) + 11-13. n.10 RUNS OVER THE GUTTER (*...Respicitur* | *Deut. 19, 15...*); nn.8-10 anchor
             # RIGHT, print LEFT.
    231: 11, # bon-luc-c9-v28-31. Anchors L 1-5 / R 6-11. Blocks L 1-7 / R (n.7 tail) + 8-11. n.7 RUNS OVER THE GUTTER
             # (*...Breviloq. p. V. c. 6. circa finem;* | *Itiner. mentis in Deum...*); nn.6-7 anchor RIGHT, print LEFT.
             # Gutter 1167 (rows 0.20-0.50, band 1137-1198, rule 1165-1170).
    232: 12, # bon-luc-c9-v28-31. Anchors L 1-6 / R 7-12. Blocks L 1-4 / R 5-12. nn.5-6 anchor LEFT, print RIGHT. No
             # runover. Gutter 1305 (rows 0.20-0.50, band 1276-1334, rule 1301-1309).
    233: 13, # bon-luc-c9-v28-31. Anchors L 1-5 / R 6-13. Blocks L 1-7 / R 8-13. nn.6-7 anchor RIGHT, print LEFT. n.13
             # RUNS OVER THE PAGE (*...eum et vitae et mortis potestatem* | p.234 L register head *habere ac caelestibus
             # ...quod habent C D G H.*). Gutter 1173 (rows 0.20-0.50, band 1143-1203, rule 1171-1176).
    234: 12, # SHARED. nn.1-11 bon-luc-c9-v28-31 (para 55 closes ~0.56 of 234R on *...confirmari testamentum.*); n.12
             # bon-luc-c9-v32-36 (para 56 *Petrus vero, et qui cum illo erant*, n.12 at *ibi*, *Vers. 33: Et factum est
             # etc.*). L register opens with p.233 n.13's tail. Anchors L 1-6 / R 7-12. Blocks L 1-6 / R 7-12. Gutter
             # 1286 (rows 0.20-0.50, band 1256-1316, rule 1284-1289).
             # Re-derived by bon-luc-c9-v32-36: n.12 true in digit and anchor (*v. 35* as printed; see its Notes).
    235: 11, # bon-luc-c9-v32-36. Anchors L 1-5 / R 6-11. Blocks L 1-5 / R 6-11. No runover. Gutter 1166 (rows
             # 0.20-0.50, band 1137-1196, rule 1163-1170).
    236: 13, # bon-luc-c9-v32-36. Anchors L 1-7 / R 8-13. Blocks L 1-9 / R (n.9 tail) + 10-13. n.9 RUNS OVER THE GUTTER
             # (*...deinde Vat. cum Glossa omittit sibi; porro* | *pro officio [Vat. obsequio] sistere...*); nn.8-9 anchor
             # RIGHT, print LEFT. Gutter 1317 (rows 0.20-0.50, band 1286-1349, rule 1317-1319).
    237: 12, # bon-luc-c9-v32-36. Anchors L 1-5 / R 6-12. Blocks L 1-7 / R (n.7 tail) + 8-12. n.7 RUNS OVER THE GUTTER
             # (*...corpus sanctae Virginis Mariae... vel certe* | *corpus suum...*); nn.6-7 anchor RIGHT, print LEFT.
             # Gutter 1153 (rows 0.20-0.50, band 1121-1185, rule 1153-1156).
    238: 13, # bon-luc-c9-v32-36. Anchors L 1-7 / R 8-13. Blocks L 1-8 / R (n.8 tail) + 9-13. n.8 RUNS OVER THE GUTTER
             # (*...ne, si Moyses et Elias perseveras-* | *-sent cum Domino...*); n.8 anchors RIGHT, prints LEFT. Gutter
             # 1315 (rows 0.20-0.50, band 1287-1343, rule 1310-1321).
    239: 12, # SHARED. nn.1-4 bon-luc-c9-v32-36 (para 69 closes ~0.44 of 239L on *...praedica post consummationem.*);
             # nn.5-12 bon-luc-c9-v37-45 (para 70 *Factum est autem in sequenti die*, n.5 at *lunatici*, *Cfr. supra
             # n. 43.*; read at 1.0x for the hand-off only). Anchors L 1-6 / R 7-12 (n.6 at para 70's *ibi*, 239L foot).
             # Blocks L 1-4 / R (n.4 tail) + 5-12. n.4 RUNS OVER THE GUTTER (*...praemittitur huic homi-* | *-liae,
             # dicitur...*). Gutter 1156 (rows 0.20-0.50, band 1125-1187, rule 1154-1159).
             # Re-derived by bon-luc-c9-v37-45: nn.5-12 true in digit and anchor (nn.5-6 anchor LEFT, print RIGHT).
    240: 12, # bon-luc-c9-v37-45. Anchors L 1-6 / R 7-12. Blocks L 1-7 / R (n.7 tail) + 8-12. n.7 RUNS OVER THE GUTTER
             # (*...Inferius pro in-* | *-firmitas arreptitiorum...*); n.7 anchors RIGHT, prints LEFT. Gutter 1315 (rows
             # 0.20-0.50, band 1287-1344, rule 1311-1321).
    241: 15, # bon-luc-c9-v37-45. Anchors L 1-8 / R 9-15. Blocks L 1-7 / R 8-15. No runover; n.8 anchors LEFT, prints
             # RIGHT. Gutter 1143 (rows 0.20-0.50, band 1111-1175, rule 1142-1145).
    242: 10, # bon-luc-c9-v37-45. Anchors L 1-4 / R 5-10. Blocks L 1-4 / R 5-10. No runover. Gutter 1308 (rows
             # 0.20-0.50, band 1278-1339, rule 1306-1311).
    243: 13, # SHARED. nn.1-4 bon-luc-c9-v37-45 (para 84 closes ~0.33 of 243L on *...in aeternum non peccabis.*);
             # nn.5-13 bon-luc-c9-v46-56 (t4 *Norma praesidendi tripliciter explicatur.*, then para 85 *Intravit autem
             # cogitatio*, n.5 at *partis*, *Cfr. supra n. 1.*; read at 0.3-1.6x for the hand-off only). Anchors L 1-7 /
             # R 8-13. Blocks L 1-9 / R (n.9 tail) + 10-13; n.9 RUNS OVER THE GUTTER (*...illos utrumque fecisse, et primum* |
             # *quidem alio tempore...*), to be re-derived by its owner. Gutter 1152 (rows 0.20-0.50, band 1121-1183,
             # rule 1150-1154).
             # Re-derived by bon-luc-c9-v46-56: nn.5-13 true in digit and anchor (nn.5-7 anchor LEFT; n.8 at *habendae*
             # 243R; nn.5-9 print LEFT); n.9's tail (*quidem alio tempore ... Vide Euthym. in Luc. 9, 46. seq.*) heads
             # the RIGHT block. Gutter 1152 re-derived.
    244: 9,  # bon-luc-c9-v46-56. Anchors L 1-5 / R 6-9. Blocks L 1-2 (n.2 head) / R (n.2 tail) + 3-9. n.2 RUNS OVER
             # THE GUTTER (*...Cfr. Cornel. a Lapide* | *in Matth. 18, 2. Simeon Metaphrastes...*); nn.3-5 anchor LEFT,
             # print RIGHT. Gutter 1313 (rows 0.20-0.50, band 1283-1344, rule 1310-1316).
    245: 12, # bon-luc-c9-v46-56. Anchors L 1-5 / R 6-12. Blocks L 1-7 (n.7 head) / R (n.7 tail) + 8-12. n.7 RUNS OVER
             # THE GUTTER (*...pro palliatur C D G H palliat se.* | *— Inferius post non est similis...*); nn.6-7 anchor
             # RIGHT, print LEFT. Gutter 1161 (rows 0.20-0.50, band 1133-1189, rule 1156-1167).
    246: 12, # bon-luc-c9-v46-56 (para 94 *Factum est autem, dum complerentur*, the manifest's alternative cut, ~0.42 of
             # 246L). Anchors L 1-6 / R 7-12. Blocks L 1-8 (n.8 head) / R (n.8 tail) + 9-12. n.8 RUNS OVER THE GUTTER
             # (*...Quod sic exponitur: Iste* | *Psalmus attribuitur David...*); nn.7-8 anchor RIGHT, print LEFT. Gutter
             # 1302 (rows 0.20-0.50, band 1272-1333, rule 1301-1305).
    247: 9,  # bon-luc-c9-v46-56. Anchors L 1-5 / R 6-9. Blocks L 1-5 / R 6-9. No runover. Gutter 1142 (rows 0.20-0.50:
             # windows spread 131 px, the band profile decides: band 1112-1173, rule 1140-1144).
    248: 12, # SHARED. nn.1-10 bon-luc-c9-v46-56 (para 101 closes ~0.48 of 248R on *...rex apum non habet aculeum.*);
             # nn.11-12 bon-luc-c9-v57-62 (para 102 *Factum est autem, ambulantibus*, n.11 at *iudicii*, *Cfr. supra
             # n. 85.*; n.12 at its first *ibi*, *Vers. 59; tertium habetur v. 61.*; read at 1.0x for the hand-off only).
             # Anchors L 1-6 / R 7-12. Blocks L 1-10 (n.10 head) / R (n.10 tail) + 11-12. n.10 RUNS OVER THE GUTTER
             # (*...allegatus (pro Generosus* | *A C D H etiam hic Gloriosus)...*); nn.7-10 anchor RIGHT, print LEFT.
             # Gutter 1309 (rows 0.20-0.50, band 1280-1338, rule 1305-1313); 249 = 1142 (measured ahead: band
             # 1112-1172, rule 1139-1145).
             # Re-derived by bon-luc-c9-v57-62: nn.11-12 true in digit and anchor (both anchor R at ~0.50-0.53 of
             # 248R, both print last in the RIGHT block). Gutter 1309 re-derived.
    249: 13, # bon-luc-c9-v57-62. Anchors L 1-7 / R 8-13. Blocks L 1-7 (n.7 head) / R (n.7 tail) + 8-13. n.7 RUNS OVER
             # THE GUTTER (*...Homil. 27. (alias* | *28.) in Matth. n. 2. circa finem...*). Gutter 1142 (rows 0.20-0.50,
             # band 1112-1172, rule 1139-1145), as measured ahead.
    250: 10, # bon-luc-c9-v57-62. Anchors L 1-4 / R 5-10. Blocks L 1-5 (n.5 head) / R (n.5 tail) + 6-10. n.5 RUNS OVER
             # THE GUTTER (*...sepulturae respondit:* | *Sine, mortui sepeliant etc....*); n.5 anchors RIGHT, prints
             # LEFT. Gutter 1295 (rows 0.20-0.50, band 1267-1324, rule 1290-1300).
    251: 11, # bon-luc-c9-v57-62. Anchors L 1-4 / R 5-11. Blocks L 1-4 / R 5-11. No runover. Gutter 1165 (rows
             # 0.20-0.50, band 1135-1195, rule 1163-1170).
    252: 10, # SHARED. nn.1-3 bon-luc-c9-v57-62 (para 111's unnumbered tail across the top of p.252, closing ~0.21 on
             # *...in deserto interfecti fuerunt.*; anchors L 1 / R 2-3; all three print LEFT); nn.4-10
             # bon-luc-c10-v1-3 (below the full-measure CAPITULUM X. at ~0.25; n.4 at para 1 *Post haec*, n.5 at
             # *infra eodem*; read at 1.0x for the hand-off only). Blocks L 1-5 / R 6-10. Gutter 1300 above CAPITULUM X.
             # (rows 0.04-0.22, windows 1300-1303) and below it (rows 0.28-0.60, band 1270-1331, rule 1298-1302).
             # Re-derived by bon-luc-c10-v1-3: nn.4-10 true in digit and anchor (anchors L 4-6 / R 7-10; n.6 anchors
             # LEFT, prints RIGHT). Gutter 1300 below CAPITULUM X. re-derived.
    253: 12, # bon-luc-c10-v1-3. Anchors L 1-6 / R 7-12. Blocks L 1-3 (n.3 head) / R (n.3 tail) + 4-12. n.3 RUNS OVER
             # THE GUTTER (*...mundo an-* | *nuntiaturum...*); nn.4-6 anchor LEFT, print RIGHT. Gutter 1156 (rows
             # 0.20-0.50, band 1125-1187, rule 1155-1158), as measured ahead.
    254: 11, # SHARED. nn.1-10 bon-luc-c10-v1-3 (paras 4 tail-6, closing ~0.51 of 254R); n.11 bon-luc-c10-v4-16 (para
             # 7's *ibi* before *Et in quamcumque civitatem*, ~0.56 of 254R; read for the hand-off only). Anchors
             # L 1-5 / R 6-11. Blocks L 1-7 / R 8-11; nn.6-7 anchor RIGHT, print LEFT. No runover. Gutter 1307 (rows
             # 0.20-0.50, band 1276-1338, rule 1305-1309).
             # Re-derived by bon-luc-c10-v4-16: n.11 true in digit and anchor (*ibi*11, 254R; prints last in the
             # RIGHT block, *Vers. 8.*).
    255: 11, # bon-luc-c10-v4-16. Anchors L 1-5 / R 6-11. Blocks L 1-3 + n.4 head / R n.4 tail + 5-11. n.4 RUNS OVER
             # THE GUTTER; n.5 anchors LEFT, prints RIGHT. Gutter 1150 (band 1119-1181, rule 1148-1152).
    256: 10, # bon-luc-c10-v4-16. Anchors L 1-4 / R 5-10. Blocks L 1-3 + n.4 head / R n.4 tail + 5-10. n.4 RUNS OVER
             # THE GUTTER; n.10 RUNS OVER THE PAGE (tail at the head of p.257's LEFT block). Gutter 1297 (band
             # 1266-1328, rule 1295-1298).
    257: 10, # bon-luc-c10-v4-16. Anchors L 1-4 / R 5-10. Blocks L (p.256 n.10 tail) + 1-5 / R 6-10; n.5 anchors
             # RIGHT, prints LEFT. Gutter 1162 (band 1132-1193, rule 1159-1165).
    258: 14, # bon-luc-c10-v4-16. Anchors L 1-7 / R 8-14. Blocks L 1-5 + n.6 head / R n.6 tail + 7-14. n.6 RUNS OVER
             # THE GUTTER; n.7 anchors LEFT, prints RIGHT. Gutter 1292 (band 1262-1323, rule 1290-1296).
    259: 12, # bon-luc-c10-v4-16. Anchors L 1-7 / R 8-12. Blocks L 1-7 + n.8 head / R n.8 tail + 9-12. n.8 RUNS OVER
             # THE GUTTER (anchors RIGHT, opens LEFT). Gutter 1161 (band 1130-1192, rule 1159-1162).
    260: 10, # bon-luc-c10-v4-16. Anchors L 1-4 / R 5-10. Blocks L 1-3 + n.4 head / R n.4 tail + 5-10. n.4 RUNS OVER
             # THE GUTTER. Gutter 1289 (band 1260-1319, rule 1286-1293).
    261: 12, # SHARED. nn.1-3 bon-luc-c10-v4-16 (para 27, all anchored and printed LEFT); nn.4-12 bon-luc-c10-v17-24
             # (n.4 at para 28's *redeuntium*, ~0.47 of 261L, prints fourth in the LEFT block, *Cfr. supra n. 1.*;
             # read for the hand-off only). Gutter 1165 (band 1135-1196, rule 1162-1168).
             # Re-derived by bon-luc-c10-v17-24: nn.4-12 true in digit and anchor. Anchors (mine) L 4-6 / R 7-12.
             # Blocks L 1-7 / R 8-12; n.7 anchors RIGHT (*decimo octavo*7, 261R), prints LEFT. No runover.
    262: 13, # bon-luc-c10-v17-24. Anchors L 1-7 / R 8-13. Blocks L 1-5 + n.6 head / R n.6 tail + 7-13. n.6 RUNS OVER
             # THE GUTTER; n.7 anchors LEFT, prints RIGHT. Gutter 1304 (band 1274-1335, rule 1303-1307).
    263: 11, # bon-luc-c10-v17-24. Anchors L 1-5 / R 6-11. Blocks L 1-6 + n.7 head / R n.7 tail + 8-11. n.7 RUNS OVER
             # THE GUTTER; n.6 anchors RIGHT, prints LEFT. Gutter 1157 (band 1126-1189, rule 1155-1160).
    264: 13, # bon-luc-c10-v17-24. Anchors L 1-5 / R 6-13. Blocks L 1-7 + n.8 head / R n.8 tail + 9-13. n.8 RUNS OVER
             # THE GUTTER; nn.6-7 anchor RIGHT, print LEFT. Gutter 1302 (band 1273-1332, rule 1298-1306).
    265: 14, # bon-luc-c10-v17-24. Anchors L 1-6 / R 7-14. Blocks L 1-5 + n.6 head / R n.6 tail + 7-14. n.6 RUNS OVER
             # THE GUTTER. Gutter 1155 (band 1124-1187, rule 1153-1159).
    266: 13, # SHARED. nn.1-2 bon-luc-c10-v17-24 (para 42, both anchored and printed LEFT, above the t4 at ~0.21 of
             # 266L); nn.3-13 bon-luc-c10-v25-37 (n.3 at para 43's *formam vivendi*3, ~0.25 of 266L, prints third in
             # the LEFT block, *Vide supra n. 1.*; read for the hand-off only). Gutter 1266 (band 1239-1294, rule
             # 1261-1272).
             # Re-derived by bon-luc-c10-v25-37: nn.3-13 true in digit and anchor. Anchors (mine) L 3-6 / R 7-13.
             # Blocks L 1-6 / R 7-13. No runover.
    267: 10, # bon-luc-c10-v25-37. Anchors L 1-4 / R 5-10. Blocks L 1-6 + n.7 head / R n.7 tail + 8-10. n.7 RUNS OVER
             # THE GUTTER; nn.5-6 anchor RIGHT, print LEFT. Gutter 1167 (band 1136-1199, rule 1165-1170).
    268: 13, # bon-luc-c10-v25-37. Anchors L 1-5 / R 6-13. Blocks L 1-5 / R 6-13. No runover. Gutter 1303 (band
             # 1275-1331, rule 1298-1309).
    269: 13, # bon-luc-c10-v25-37. Anchors L 1-7 / R 8-13. Blocks L 1-4 / R 5-13. nn.5-7 anchor LEFT, print RIGHT.
             # No runover. Gutter 1191 (band 1161-1222, rule 1189-1194).
    270: 11, # bon-luc-c10-v25-37. Anchors L 1-6 / R 7-11. Blocks L 1-6 / R 7-11. No runover. Gutter 1283 (band
             # 1254-1312, rule 1278-1287).
    271: 9,  # bon-luc-c10-v25-37. Anchors L 1-4 / R 5-9. Blocks L 1-5 + n.6 head / R n.6 tail + 7-9. n.6 RUNS OVER
             # THE GUTTER; nn.5-6 anchor RIGHT, print LEFT. Gutter 1164 (band 1134-1195, rule 1162-1167).
    272: 10, # SHARED. nn.1-3 bon-luc-c10-v25-37 (para 64, all anchored and printed LEFT, above the t4 at ~0.50 of
             # 272L); nn.4-10 bon-luc-c10-v38-42 (n.4 at para 65's *Glossa Bedae*4, 272L below the t4, prints
             # fourth in the LEFT block, *Scilicet ordinaria in Luc. 10, 38.*; read for the hand-off only).
             # Gutter 1285 (band 1255-1316, rule 1283-1288).
             # Re-derived by bon-luc-c10-v38-42: nn.4-10 true in digit and anchor. Anchors (mine) L 4-5 / R 6-10.
             # Blocks L 1-7 / R 8-10; nn.6-7 anchor RIGHT, print LEFT. No runover.
    273: 14, # bon-luc-c10-v38-42. Anchors L 1-7 / R 8-14. Blocks L 1-9 / R 10-14. nn.8-9 anchor RIGHT, print LEFT.
             # No runover. Gutter 1178 (band 1148-1209, rule 1176-1181).
    274: 12, # bon-luc-c10-v38-42. Anchors L 1-5 / R 6-12. Blocks L 1-4 / R 5-12. n.5 anchors LEFT, prints RIGHT.
             # No runover. Gutter 1282 (band 1254-1310, rule 1276-1286).
    275: 13, # bon-luc-c10-v38-42. Anchors L 1-7 / R 8-13. Blocks L 1-7 / R 8-13. No runover. Gutter 1164 (upper
             # band 1140-1196 -> 1168, lower 1133-1189 -> 1161; a 7 px walk, one split suffices).
    276: 13, # bon-luc-c10-v38-42. Anchors L 1-7 / R 8-13. Blocks L 1-6 / R 7-13. n.7 anchors LEFT, prints RIGHT.
             # No runover. Gutter 1281 (band 1252-1312, rule 1279-1285).
    277: 13, # SHARED. nn.1-6 bon-luc-c10-v38-42 (paras 79 tail-80, closing ~0.29 of 277R above the full-measure
             # CAPITULUM XI. at ~0.31; anchors L 1-3 / R 4-6, all printed LEFT); nn.7-13 bon-luc-c11-v1-4 (n.7 at
             # Cap. XI para 1's *formam orandi*7, 277L below the t4, prints seventh in the LEFT block and RUNS OVER
             # THE GUTTER into the RIGHT; read at 1.25x for the hand-off only). Gutter 1159 above the heading
             # (rows 0.06-0.20), 1157 below it (band 1126-1188, rule 1155-1160).
             # Re-derived by bon-luc-c11-v1-4 at 2.0-2.2x: nn.7-13 true in digit and anchor. Anchors (mine) L 7-10 /
             # R 11-13. Blocks L 1-7 / R 8-13; n.7 RUNS OVER THE GUTTER (L -> head of R); nn.8-10 anchor LEFT,
             # print RIGHT. n.7 and n.12 both print *in Luc. 10, 1* (flagged 1s, no crossbar) for Luke 11:1.
    278: 14, # bon-luc-c11-v1-4. Anchors L 1-6 / R 7-14. Blocks L 1-8 / R 9-14. n.8 RUNS OVER THE GUTTER;
             # nn.7-8 anchor RIGHT, print LEFT. Gutter 1312 (band 1282-1341, rule 1309-1314).
    279: 12, # bon-luc-c11-v1-4. Anchors L 1-7 / R 8-12. Blocks L 1-7 / R 8-12. No runover. Gutter 1170
             # (band 1139-1201, rule 1167-1174).
    280: 12, # bon-luc-c11-v1-4. Anchors L 1-6 / R 7-12. Blocks L 1-6 / R 7-12. n.6 RUNS OVER THE GUTTER.
             # Gutter 1278 (band 1247-1309, rule 1276-1281).
    281: 12, # bon-luc-c11-v1-4. Anchors L 1-6 / R 7-12. Blocks L 1-2 / R 3-12. n.2 RUNS OVER THE GUTTER;
             # nn.3-6 anchor LEFT, print RIGHT. Gutter 1143 (a 9 px skew: rows 0.10-0.40 band 1112-1167 -> 1139,
             # rows 0.40-0.70 band 1120-1177 -> 1148; one split suffices, max L edge 1142 < min R edge 1147).
    282: 14, # SHARED. nn.1-11 bon-luc-c11-v1-4 (paras 15 tail-17, para 17 closing ~0.39 of 282R on *sed haec
             # sufficiat ad praesens.*; anchors L 1-7 / R 8-11; blocks L 1-7 / R 8-14; no runover); nn.12-14
             # bon-luc-c11-v5-13 (para 18 *Et ait ad illos: Quis vestrum* etc., 282R below para 17: n.12 at
             # *orandi incitamentum*12, *Cfr. supra n. 1.*; n.13 at *ibi*13, *Vers. 11. Codd. ACDFG Quis ergo ex
             # vobis etc.; idem recurrit infra n. 29, ubi H exhibet autem, quod hic omittit.*; n.14 at *ibi*14,
             # *Vers. 9.*; all three anchor and print RIGHT; read at 1.25x for the hand-off only). Gutter 1297
             # (rows 0.08-0.60, band 1269-1326, rule 1292-1302).
             # Re-derived by bon-luc-c11-v5-13 at 1.0-2.2x: nn.12-14 true in digit and anchor (n.13 *Vers. 11.*,
             # flagged 1s, Luke 11:11; *infra n. 29*; sigla A C D F G). Gutter 1299 below para 17 (rows 0.40-0.66,
             # band 1269-1330, rule 1298-1302).
    283: 14, # bon-luc-c11-v5-13. Anchors L 1-7 / R 8-14. Blocks L 1-7 / R 8-14. n.7 RUNS OVER THE GUTTER
             # (B. Albert / Isidore -> head of R). Gutter 1151 (band 1120-1182, rule 1150-1153).
    284: 12, # bon-luc-c11-v5-13. Anchors L 1-7 / R 8-12. Blocks L 1-7 / R 8-12. No runover. Gutter 1320
             # (band 1291-1348, rule 1315-1323).
    285: 13, # bon-luc-c11-v5-13. Anchors L 1-6 / R 7-13. Blocks L 1-6 / R 7-13. n.6 RUNS OVER THE GUTTER
             # (Hilary); n.13 (Chrysostom, Homil. 43 in Ioan.) RUNS OVER THE PAGE into the head of p.286's LEFT
             # block. Gutter 1143 (band 1115-1171, rule 1138-1148).
    286: 13, # bon-luc-c11-v5-13. LEFT block opens unnumbered with p.285 n.13's tail. Anchors L 1-5 / R 6-13.
             # Blocks L 1-4 / R 5-13. n.4 RUNS OVER THE GUTTER; n.5 anchors LEFT, prints RIGHT. Gutter 1301
             # (band 1275-1327, rule 1294-1307).
    287: 13, # bon-luc-c11-v5-13. Anchors L 1-7 / R 8-13. Blocks L 1-6 / R 7-13. n.6 RUNS OVER THE GUTTER;
             # n.7 anchors LEFT, prints RIGHT. Gutter 1145 (band 1117-1174, rule 1141-1151).
    288: 11, # SHARED, THE p.288 GATE. nn.1-3 bon-luc-c11-v5-13 (paras 34 tail-35; anchors L 1-3: *Iacobi
             # primo*1, *Sapientiae septimo*2, *Psalmi*3; para 35 closes ~0.37 of 288L on *Spiritus est qui postulat
             # etc.*). nn.4-11 PENDING for the next interval's first chunk (para 36 *Et erat Iesus*4 *eiiciens
             # daemonium* etc., ~0.385 of 288L; the italic t2, the 288R t3 and three t4s stand INSIDE para 36):
             # n.4 at *Iesus*4 (Vulgata omittit Iesus...), n.5 *quarto capitulo*5, n.6 *quinto*6 (prints LEFT, RUNS
             # OVER THE GUTTER into the head of the RIGHT block), nn.7-11 anchor 288R; blocks L 1-6 / R 7-11; read
             # at 0.3x for the hand-off only. Gutter 1289 (rows 0.08-0.36, band 1258-1321, rule 1289-1292).
             # Re-derived by bon-luc-c11-v14-26 at 0.85-1.8x: nn.4-11 its own, true in anchor (L 4-6 / R 7-11) and in
             # every digit; n.6 RUNS OVER THE GUTTER (*ita etiam codd. | inferius legunt*), as handed off. ONE hand-off
             # wording corrected on the plate: n.7 reads *pro in synagogis substituunt in synagoga* (the hand-off had
             # the two forms reversed); the body prints *in synagogis*. Gutter 1289 below the 288L t2 (rows 0.40-0.76,
             # band 1257-1320, rule 1287-1290).
    289: 11, # bon-luc-c11-v14-26 (paras 37 tail-40). Anchors L 1-5 / R 6-11. Blocks L 1-7 / R 8-11 (nn.6-7 anchor
             # RIGHT, print LEFT). No runover. Gutter 1171 (band 1141-1199, rule 1163-1174; a ~10 px walk, one split).
    290: 12, # bon-luc-c11-v14-26 (paras 40 tail-44). Anchors L 1-7 / R 8-12. Blocks L 1-5 / R 6-12 (nn.6-7 anchor
             # LEFT, print RIGHT). No runover. Gutter 1277 (band 1252-1307, rule 1273-1285; ~10 px walk, one split).
    291: 13, # bon-luc-c11-v14-26 (paras 44 tail-45). Anchors L 1-7 / R 8-13. Blocks L 1-7 / R 8-13. No runover.
             # Gutter 1162 (band 1133-1192, rule 1160-1166).
    292: 15, # bon-luc-c11-v14-26 (paras 45 tail-48). Anchors L 1-6 / R 7-15. Blocks L 1-7 / R 8-15 (n.7 anchors
             # RIGHT, prints LEFT). No runover. Gutter 1279 (band 1249-1309, rule 1276-1282).
    293: 15, # bon-luc-c11-v14-26 (paras 48 tail-51). Anchors L 1-7 / R 8-15. Blocks L 1-8 / R 9-15 (n.8 anchors
             # RIGHT, prints LEFT). No runover. Gutter 1143 (band 1113-1174, rule 1141-1147).
    294: 13, # bon-luc-c11-v14-26 (paras 51 tail-54). Anchors L 1-6 / R 7-13. Blocks L 1-8 / R (8 tail) 9-13 (nn.7-8
             # anchor RIGHT, print LEFT). n.8 RUNS OVER THE GUTTER (*ad 3, ubi | expositio huius loci*). n.13 carries the
             # Corrigenda (t. VII p. 858: *ubi cum Vulgata* -> delete *cum Vulgata*), applied. Gutter 1297 (band
             # 1270-1324, rule 1292-1303).
    295: 16, # SHARED. nn.1-15 bon-luc-c11-v14-26 (paras 54 tail-57; anchors L 1-8 / R 9-15; para 57 closes ~0.51 of
             # 295R on *Exiit a Iudaeis etc.*). n.16 PENDING for bon-luc-c11-v27-32 (para 58 *Factum est autem etc.*,
             # no heading, at *commendationem veritatis apertae*16; *Vide supra n. 36. — Inferius post commendationis
             # Vat. addit laudativae.*; anchors and prints RIGHT). Blocks L 1-8 / R 9-16. No runover. Gutter 1140
             # (band 1112-1169, rule 1136-1148).
             # Re-derived by bon-luc-c11-v27-32 at 1.4x: n.16 its own, true in anchor (para 58 *commendationem
             # veritatis apertae*16, 295R) and in wording and digit (*n. 36*). Gutter 1144 for the region below
             # para 57 (rows 0.52-0.75, band 1116-1173, rule 1141-1149).
    296: 11, # bon-luc-c11-v27-32 (paras 58 tail-61). Anchors L 1-6 / R 7-11. Blocks L 1-7 / R 8-11 (n.7 anchors
             # RIGHT, prints LEFT). No runover. Gutter 1303 (band 1273-1334, rule 1300-1306).
    297: 12, # bon-luc-c11-v27-32 (paras 61 tail-63). Anchors L 1-5 / R 6-12. Blocks L 1-4 / R (4 tail) 5-12 (n.5
             # anchors LEFT, prints RIGHT). n.4 RUNS OVER THE GUTTER (*religiosiores copulae | mentium docentur*).
             # Gutter 1139 (band 1109-1169, rule 1135-1143).
    298: 11, # bon-luc-c11-v27-32 (t4 + paras 64-66). Anchors L 1-4 / R 5-11. Blocks L 1-5 / R (5 tail) 6-11 (n.5
             # anchors RIGHT, prints LEFT). n.5 RUNS OVER THE GUTTER (*pro quo codd. Matth. 27, | ubi tamen v. 45.*).
             # Gutter 1309 (band 1281-1338, rule 1305-1313).
    299: 11, # bon-luc-c11-v27-32 (paras 66 tail-69). Anchors L 1-6 / R 7-11. Blocks L 1-7 / R (7 tail) 8-11 (n.7
             # anchors RIGHT, prints LEFT). n.7 RUNS OVER THE GUTTER (*Card. Hugo (in Matth. 12, 42. et in | Luc. 11,
             # 31.)*). Gutter 1152 (band 1122-1181, rule 1149-1155).
    300: 13, # SHARED. n.1 bon-luc-c11-v27-32 (para 69 tail, closing ~0.24 of 300L on *ne a Domino condemnemur.*,
             # at *ad Galatas tertio*1; *Vers. 1, in cuius fine Vulgata praescriptus est, in vobis crucifixus.*).
             # nn.2-13 PENDING for bon-luc-c11-v33-41 (the 300L t4 *Confutatur fallacia simulantium per duo.* over
             # para 70; n.2 at *simulatorum*2: *Cfr. supra n. 36. — Superius pro blasphematorum nonnulli codd.
             # blasphemorum.*). Anchors L 1-5 / R 6-13; blocks L 1-8 / R (8 tail) 9-13 (n.8 runs over the gutter;
             # the p. 300 Corrigenda *suam* -> *suum* stands in its tail); read at 0.3-1.3x for the hand-off only.
             # Gutter 1312 (band 1285-1340, rule 1307-1317).
             # Re-derived by bon-luc-c11-v33-41 at 0.85-1.15x: nn.2-13 its own, true in anchor (L 2-5 at
             # *simulatorum*2, *ibi*3, *modio*4, *vigesimo*5; R 6-13), wording and digit (n.2 *n. 36*, n.3 *Vers.
             # 37 ... n. 77. et 78.*). Blocks L 1-8 / R (8 tail) 9-13 confirmed; n.8 RUNS OVER THE GUTTER
             # (*... gressus hominis ad am- | bulandum.* across the blocks: the tail opens the R block at *praefixit
             # unde*). Corrigenda p.858 *suam* -> *suum* applied in n.8 (col. 2 notes l.5). Gutter 1312 re-profiled.
    301: 10, # bon-luc-c11-v33-41 (paras 72 tail-76). Anchors L 1-6 / R 7-10 (n.6 *decimo quarto*6 anchors LEFT,
             # prints RIGHT). Blocks L 1-5 / R 6-10. No runover. Gutter 1171 (band 1142-1200, rule 1167-1176).
    302: 12, # bon-luc-c11-v33-41 (paras 76 tail-79). Anchors L 1-7 / R 8-12. Blocks L 1-8 / R (8 tail) 9-12 (n.6
             # *Vers. 42.* set at the right of n.5's line). n.8 RUNS OVER THE GUTTER (*An ut te... | et omnes in te
             # humanae naturae*). Gutter 1268 (band 1240-1296, rule 1263-1272).
    303: 12, # bon-luc-c11-v33-41 (paras 79 tail-82). Anchors L 1-6 / R 7-12. Blocks L 1-6 / R (6 tail) 7-12. n.6
             # RUNS OVER THE GUTTER (*Qui, inquit, utramque hominis | naturam fecit*). Gutter 1187 (band 1159-1215,
             # rows 0.2-0.6; the 0.1-0.75 window catches text).
    304: 14, # SHARED. nn.1-12 bon-luc-c11-v33-41 (paras 82 tail-84, closing ~0.41 of 304R on *ac per hoc est Deo
             # accepta et placens.*). nn.13-14 PENDING for bon-luc-c11-v42-54 (para 85 *Sed vae vobis Pharisaeis
             # etc.*, no heading, opens below para 84 on 304R): n.13 at *Matthaei vigesimo tertio*13: *Vers. 13.
             # seqq.; cfr. supra pag. 295, nota 10.*; n.14 at *ibi*14: *Vers. 45.* Anchors L 1-8 / R 9-14 (nn.7-8
             # anchor LEFT, print RIGHT); blocks L 1-6 / R 7-14. No runover. Read at 1.15-1.5x for the hand-off
             # only. Gutter 1261 (band 1233-1289, rule 1257-1266).
             # Re-derived by bon-luc-c11-v42-54 at 0.85-1.15x: nn.13-14 its own, true in anchor (R, para 85
             # *Matthaei vigesimo tertio*13, *ibi*14), wording and digit (*Vers. 13. seqq.; cfr. supra pag. 295,
             # nota 10.*; *Vers. 45.*). Opening joint TRUE: para 84 closes ~0.41 of 304R, para 85 below, no heading.
    305: 12, # bon-luc-c11-v42-54 (paras 86 tail-88). Anchors L 1-6 / R 7-12. Blocks L 1-6 / R 7-12. No runover.
             # Gutter 1174 (band 1143-1205, rule 1172-1176).
    306: 12, # bon-luc-c11-v42-54 (paras 88 tail-92). Anchors L 1-6 / R 7-12. Blocks L 1-5 / R 6-12 (n.6
             # *quidam*6 anchors LEFT, prints RIGHT). No runover. Gutter 1276 (band 1249-1304, rule 1270-1283).
    307: 11, # bon-luc-c11-v42-54 (paras 92 tail-96). Anchors L 1-4 / R 5-11 (n.5 *Hieronymus*5 anchors RIGHT,
             # prints LEFT). Blocks L 1-5 / R 6-11. No runover. Gutter 1165 (band 1136-1195, rule 1163-1170).
    308: 10, # bon-luc-c11-v42-54 (paras 96 tail-99). Anchors L 1-5 / R 6-10. Blocks L 1-5 / R 6-10. No runover.
             # Gutter 1284 (band 1255-1313, rule 1280-1289).
    309: 11, # SHARED. nn.1-10 bon-luc-c11-v42-54 (paras 99 tail-102, closing ~0.57 of 309R on *ut Iesum
             # caperent in sermone.*; CAPITULUM XII. full measure below, ~0.58-0.60). n.11 PENDING for
             # bon-luc-c12-v1-7 (Cap. XII para 1, 309R, at *simulationis redargutae*11): *Cfr. supra c. 11. n. 36.
             # — De duobus motivis duplicitatis, scil. timore et amore (secundum August., Enarrat. in Ps. 79. n.
             # 13.), cfr. II. Sent, lit. Magistri, d. XLII. c. 4.* Anchors L 1-5 / R 6-11; blocks L 1-5 / R (5 tail)
             # 6-11. n.5 RUNS OVER THE GUTTER (*Superius pro ideo* | *non per sola verba intrabant*). Gutter 1151
             # (band 1121-1182, rows 0.15-0.45; the 0.05-0.55 window catches the CAPITULUM line, 18 px).
             # Re-derived by bon-luc-c12-v1-7 at 1.2-2.2x: n.11 its own, true in anchor (R, Cap. XII para 1
             # *simulationis redargutae*11), wording and digit (*c. 11. n. 36*, *Ps. 79. n. 13*, *d. XLII. c. 4*).
             # Capitulum-region gutter 1149 (rows 0.62-0.69, band 1118-1181).
    310: 11, # bon-luc-c12-v1-7 (para 1 tail-4). Anchors L 1-5 / R 6-11. Blocks L 1-6 / R (6 tail) 7-11 (n.6
             # *curantur*6 anchors RIGHT, prints LEFT). n.6 RUNS OVER THE GUTTER (*late-* | *bram fraudis*).
             # Gutter 1301 (rows 0.20-0.50, band 1273-1329, rule 1295-1306).
    311: 11, # bon-luc-c12-v1-7 (paras 4 tail-8). Anchors L 1-5 / R 6-11. Blocks L 1-5 / R 6-11. No runover.
             # Gutter 1153 (band 1122-1184, rule 1150-1154).
    312: 11, # bon-luc-c12-v1-7 (paras 8 tail-10). Anchors L 1-6 / R 7-11. Blocks L 1-8 / R (8 tail) 9-11 (nn.7-8
             # anchor RIGHT, print LEFT). n.8 RUNS OVER THE GUTTER (*Beda in eundem* | *loc. ait*). Gutter 1318
             # (band 1288-1349, rule 1315-1321).
    313: 12, # SHARED. nn.1-6 bon-luc-c12-v1-7 (paras 10 tail-11, closing at the foot of 313L on *quamdiu
             # adhaeseris mihi.*). nn.7-12 PENDING for bon-luc-c12-v8-12 (313R t4 *Informatio duplex ad
             # servandam veracitatem.* over para 12; anchors R 7-12). Blocks L 1-4 / R (4 tail) 5-12 (nn.5-6
             # anchor LEFT, print RIGHT). n.4 RUNS OVER THE GUTTER (*et si cura* | *est Vat. prosequitur*).
             # Gutter 1147 (band 1117-1178, rule 1145-1151).
             # Re-derived by bon-luc-c12-v8-12 at 1.4-2.4x: nn.7-12 its own, true in anchor (R, paras 12-13),
             # wording and digit (*Rom. 10, 10*, *Prov. 11, 25*, *c. 12. n. 3*, *Matth. 25, 12* against the
             # crossbarred 4 of *Vers. 34*). Gutter re-profiled 1148 (rows 0.20-0.60, band 1117-1179).
    314: 11, # bon-luc-c12-v8-12 (paras 13 tail-16). Anchors L 1-7 / R 8-11. Blocks L 1-5 / R 6-11 (nn.6-7
             # anchor LEFT, print RIGHT). No runover. Gutter 1299 (rows 0.20-0.50, band 1269-1329, rule 1296-1304).
    315: 12, # bon-luc-c12-v8-12 (paras 16 tail-20; interior t4 over para 17). Anchors L 1-5 / R 6-12. Blocks
             # L 1-6 / R (6 tail) 7-12 (n.6 *volentibus addiscere*6 anchors RIGHT, prints LEFT). n.6 RUNS OVER
             # THE GUTTER (*Nolite solliciti esse, qualiter,* | *de modo proferendi*). Gutter 1163 (band
             # 1133-1194, rule 1161-1167).
    316: 16, # SHARED. nn.1-4 bon-luc-c12-v8-12 (para 20 tail, closing at ~0.29 of 316L on *« Fui in spiritu »
             # etc.*). nn.5-16 PENDING for bon-luc-c12-v13-34 (316L t4 stack *Secundo ad cavendam cupiditatem
             # ...* / *A sollicitudine avaritiae revocatur quadrupliciter.*; para 21 on). Anchors L 1-8 / R 9-16.
             # Blocks L 1-5 / R (5 tail) 6-16. n.5 RUNS OVER THE GUTTER (*omittit ei;* | *idem recurrit*).
             # Gutter 1308 (rows 0.20-0.60, band 1277-1339, rule 1306-1309).
             # Re-derived by bon-luc-c12-v13-34 at 1.6x: nn.5-16 its own, true in anchor (L 5-8 in para 21 and
             # the divisio under the second t4; R 9-16, paras 22-23), wording and digit (*Matth. 19, 16. et 21*,
             # *Luc. 18, 18*, *c. 15. n. 19*, *n. 122*, *Esther 13, 9*, *I. Cor. 2, 14*). n.5 gutter runover in
             # the ledger under bon-luc-c12-v13-34.
    317: 12, # bon-luc-c12-v13-34 (paras 23 tail-28). Anchors L 1-7 / R 8-12. Blocks L 1-4 / R 5-12. No runover.
             # Gutter 1153 (band 1123-1183, rule 1151-1158).
    318: 12, # bon-luc-c12-v13-34 (paras 28 tail-31). Anchors L 1-6 / R 7-12. Blocks L 1-6 / R 7-12. No runover.
             # Gutter 1303 (band 1273-1334, rule 1300-1306).
    319: 12, # bon-luc-c12-v13-34 (paras 31 tail-34). Anchors L 1-6 / R 7-12. Blocks L 1-7 / R (7 tail) 8-12.
             # n.7 RUNS OVER THE GUTTER (*VII. in Luc. 12. n. 130,* | *ubi pro regno*). Gutter 1154 (band 1123-1185).
    320: 10, # bon-luc-c12-v13-34 (paras 35-38). Anchors L 1-5 / R 6-10. Blocks L 1-3 / R (3 tail) 4-10. n.3 RUNS
             # OVER THE GUTTER (*Storia naturale, ed.* | *Livorno 1832*). Corrigenda *insiderat* -> *insederat*
             # stands at col.1 l.18 (entry says col.2). Gutter 1309 (band 1280-1339, rule 1306-1314).
    321: 13, # bon-luc-c12-v13-34 (paras 38 tail-41). Anchors L 1-6 / R 7-13. Blocks L 1-7 / R (7 tail) 8-13.
             # n.7 RUNS OVER THE GUTTER (*A Vat. allegatur* | *Beda.*). Gutter 1164 (band 1134-1195).
    322: 15, # bon-luc-c12-v13-34 (paras 41 tail-45). Anchors L 1-7 / R 8-15. Blocks L 1-6 / R (6 tail) 7-15.
             # n.6 RUNS OVER THE GUTTER (*iustitia au-* | *tem est via pietatis*). Gutter 1278 (band 1249-1307).
    323: 15, # bon-luc-c12-v13-34 (paras 45 tail-48). Anchors L 1-8 / R 9-15. Blocks L 1-9 / R (9 tail) 10-15.
             # n.9 RUNS OVER THE GUTTER (*ubi loce-* | *tur [codd. locatur]*). Gutter 1165 (rows 0.20-0.60, 56 px;
             # 0.30-0.60 -> 1164 on 59 px). p.324: no note of this chunk (para 48 closes in 324L's first 3 lines).
    324: 12, # bon-luc-c12-v35-48 (para 48's three closing lines carry no anchor; the whole page is this chunk's:
             # t4 stack 324L, paras 49-51). Anchors L 1-5 / R 6-12. Blocks L 1-8 / R (8 tail) 9-12. n.8 RUNS
             # OVER THE GUTTER (*ad remunerationis trans-* | *itoria bona festinat*). Gutter 1300 (band 1269-1331,
             # rule 1298-1303).
    325: 15, # bon-luc-c12-v35-48 (paras 51 tail-56). Anchors L 1-8 / R 9-15. Blocks L 1-9 / R 10-15. No runover.
             # Gutter 1153 (band 1124-1182, rule 1148-1158).
    326: 15, # bon-luc-c12-v35-48 (paras 56 tail-59). Anchors L 1-7 / R 8-15. Blocks L 1-6 / R 7-15 (n.10 run in
             # on n.9's last line). No runover. Gutter 1278 (band 1250-1307, rule 1274-1284).
    327: 14, # bon-luc-c12-v35-48 (paras 59 tail-62). Anchors L 1-9 / R 10-14. Blocks L 1-8 / R (8 tail) 9-14.
             # n.8 RUNS OVER THE GUTTER (*hanc allegationem* | *omittunt*). Gutter 1188 (band 1158-1219).
    328: 14, # bon-luc-c12-v35-48 (paras 62 tail-65). Anchors L 1-7 / R 8-14. Blocks L 1-8 / R 9-14. No runover.
             # Gutter 1284 (band 1252-1316, rule 1283-1285).
    329: 15, # bon-luc-c12-v35-48 (paras 65 tail-68). Anchors L 1-7 / R 8-15. Blocks L 1-10 (n.9 run in on
             # n.8's line) / R 11-15. No runover. Gutter 1146 (band 1115-1177). Signature under the L block.
    330: 13, # SHARED. nn.1-8 bon-luc-c12-v35-48 (paras 68 tail-69, closing at ~0.22 of 330R on Ezech. 34:10).
             # nn.9-13 bon-luc-c12-v49-59 (330R t4 *Secundo invitatur ad vigilantiam consideratione primi
             # adventus.*; para 70 on; n.9 *Vers. 54.* anchors para 70's *ibi*). Anchors L 1-7 / R 8 | R 9-13.
             # Blocks L 1-5 / R 6-13. No runover. Gutter 1294 (band 1264-1325, rule 1292-1297).
    331: 18, # bon-luc-c12-v49-59 (paras 70 tail-72). Anchors L 1-8 / R 9-18. Blocks L 1-11 (n.10 run in on
             # n.9's line) / R 12-18. No runover. Gutter 1180 (band 1151-1210, rule 1178-1185).
    332: 16, # bon-luc-c12-v49-59 (paras 72 tail-77). Anchors L 1-10 / R 11-16. Blocks L 1-7 / R 8-16.
             # No runover. Gutter 1294 (band 1266-1322, rule 1289-1301).
    333: 12, # bon-luc-c12-v49-59 (paras 77 tail-81). Anchors L 1-6 / R 7-12. Blocks L 1-4 / R 5-12. No runover.
             # Gutter 1146 (rows 0.30-0.55: band 1116-1177, rule 1143-1150; 0.20-0.60 read WIDE).
             # Corrigenda col.2 ll.15 and 17 *exterioris iudicii* -> *indicii* (tr-corrigenda).
    334: 14, # bon-luc-c12-v49-59 (paras 81 tail-84). Anchors L 1-7 / R 8-14. Blocks L 1-5 / R 6-14. No runover.
             # Gutter 1328 (band 1299-1357, rule 1324-1332).
    335: 15, # bon-luc-c12-v49-59 (paras 84 tail-88). Anchors L 1-6 / R 7-15. Blocks L 1-8 (n.5 run in on
             # n.4's last line) / R 9-15. No runover. Gutter 1137 (band 1108-1167, rule 1134-1140).
    336:  9, # SHARED. n.1 bon-luc-c12-v49-59 (para 88's unnumbered close across the top of the page, above
             # CAPITULUM XIII.; anchor 336L *ad Hebraeos secundo*). nn.2-9 bon-luc-c13-v1-9 (paras 1-3, under
             # CAPITULUM XIII.; n.2 anchors *quidam in*). Anchors L 2-6 / R 7-9; blocks L 1-5 / R (5 tail) 6-9.
             # n.5 RUNS OVER THE GUTTER (L -> R: *quos in fuga ceperant*). Gutter 1293 (band 1263-1324, rule
             # 1290-1295).
    337: 16, # bon-luc-c13-v1-9 (paras 3 tail-7). Anchors L 1-8 / R 9-16. Blocks L 1-8 / R 9-16. n.9's
             # footer numeral is NOT PRINTED (the R block opens *Vers. 28. et subinde Prov. 24, 14.* at the
             # paragraph indent, no ink in the numeral slot; body anchor *Baruch tertio*9 present). No runover.
             # Gutter 1131 (band 1100-1162, rule 1129-1134).
    338: 16, # bon-luc-c13-v1-9 (paras 7 tail-10). Anchors L 1-7 / R 8-16. Blocks L 1-6 / R 7-16. No runover.
             # Gutter 1319 (band 1290-1348, rule 1314-1323).
    339: 14, # bon-luc-c13-v1-9 (paras 10 tail-13). Anchors L 1-6 / R 7-14. Blocks L 1-7 / R 8-14. No runover.
             # Gutter 1121 (band 1091-1151, rule 1119-1124).
    340: 12, # bon-luc-c13-v1-9 (paras 13 tail-18). Anchors L 1-6 / R 7-12. Blocks L 1-8 / R (8 tail) 9-12.
             # n.8 RUNS OVER THE GUTTER (L -> R: *c. 1. n. 1: Arbor ficulnea*). Gutter 1292 (band 1262-1322,
             # rule 1290-1294).
    341: 14, # SHARED. nn.1-12 bon-luc-c13-v1-9 (paras 18 tail-20, closing at ~0.38 of 341R on Apoc. 22:2
             # *... ad sanitatem gentium ».*). nn.13-14 bon-luc-c13-v10-17 (the 341R t4 stack and para 21;
             # n.13 anchors *circumstantiae temporis*, n.14 *decimo quarto capitulo*). Anchors L 1-9 / R 10-14.
             # Blocks L 1-7 / R 8-14. No runover. Gutter 1151 (band 1121-1182, rule 1148-1154).
    342: 12, # bon-luc-c13-v10-17 (para 21's subdivisio tail-24). Anchors L 1-6 / R 7-12. Blocks L 1-8 /
             # R 9-12. No runover. Gutter 1315 (band 1285-1345, rule 1312-1319).
    343: 15, # bon-luc-c13-v10-17 (paras 25-29). Anchors L 1-8 / R 9-15. Blocks L 1-8 / R 9-15. No runover.
             # Gutter 1164 (rows 0.30-0.55: band 1135-1193, rule 1159-1169; 0.20-0.60 read WIDE).
             # Corrigenda col.2 l.7 *similiter* -> *simul* (tr-corrigenda).
    344: 16, # bon-luc-c13-v10-17 (paras 29 tail-32). Anchors L 1-8 / R 9-16. Blocks L 1-7 / R 8-16.
             # No runover. Gutter 1299 (band 1269-1330, rule 1297-1303).
    345: 15, # bon-luc-c13-v10-17 (paras 32 tail-35). Anchors L 1-8 / R 9-15. Blocks L 1-10 (then the
             # signature *S. Bonav. -- Tom. VII.*) / R 11-15. No runover. Gutter 1160 (band 1131-1191,
             # rule 1157-1164). p.346 (para 35's close, ~0.19 of 346L) carries no anchor of ours.
    346: 11, # bon-luc-c13-v18-21 (paras 36-39; all of p.346's notes, from para 36's *ibi*1). Anchors L 1-5 /
             # R 6-11. Blocks L 1-6 / R 6-11: n.6 RUNS OVER THE GUTTER (L -> R: *at ubi | teri coepit*).
             # Gutter 1322 (band 1291-1353, rule 1320-1324). Corrigenda col.1 l.16 *Manducit* -> *Manuducit*.
    347: 17, # bon-luc-c13-v18-21 (paras 39 tail-43). Anchors L 1-8 / R 9-17. Blocks L 1-8 / R 9-17.
             # No runover. Gutter 1157 (band 1127-1188, rule 1156-1162).
    348: 11, # bon-luc-c13-v18-21 (paras 43 tail-45). Anchors L 1-5 / R 6-11. Blocks L 1-6 / R 6-11: n.6
             # RUNS OVER THE GUTTER (L -> R: *scientem in- | firmitatem*); n.11 RUNS OVER THE PAGE (its tail
             # *-- Sequitur I. Cor. 13, 7. ...* heads p.349's left block, unnumbered). Gutter 1305 (band
             # 1274-1337, rule 1304-1307).
    349: 14, # bon-luc-c13-v18-21 (paras 45 tail-47). Anchors L 1-6 / R 7-14. Blocks L (p.348 n.11's tail)
             # 1-5 / R 6-14. Gutter 1146 (band 1116-1177, rule 1143-1149). p.350 (para 47's close, ~0.10 of
             # 350L on Ps. 72:26, covered by n.14) carries no anchor of ours.
    350: 14, # bon-luc-c13-v22-30 (paras 48-53; all of p.350's notes, from para 48's *Supra*1; para 47's
             # close at the head of 350L carries none). Anchors L 1-7 / R 8-14. Blocks L 1-8 / R 9-14.
             # No runover. Gutter 1289 (band 1259-1320, rule 1287-1293).
    351: 12, # bon-luc-c13-v22-30 (paras 53 tail-56). Anchors L 1-6 / R 7-12. Blocks L 1-7 / R 7-12: n.7
             # RUNS OVER THE GUTTER (L -> R: *et supra n. 48. | (ubi principalis divisio ...*). n.12 ends
             # without a point (*Hebr. 12, 17*), as printed. Gutter 1147 (band 1117-1177, rule 1145-1150).
    352: 13, # bon-luc-c13-v22-30 (paras 56 tail-59). Anchors L 1-7 / R 8-13. Blocks L 1-7 / R 8-13.
             # No runover. Gutter 1297 (band 1266-1328, rule 1295-1299).
    353: 12, # bon-luc-c13-v22-30 (paras 59 tail-62). Anchors L 1-6 / R 7-12. Blocks L 1-6 (then the
             # signature *S. Bonav. -- Tom. VII.*) / R 6-12: n.6 RUNS OVER THE GUTTER (L -> R: *repromissio
             # de | Filii Dei incarnatione*). Gutter 1153 (band 1124-1183, rule 1150-1158).
    354: 15, # SHARED. nn.1-6 bon-luc-c13-v22-30 (para 62 tail-63, closing at ~0.58 of 354L on Eccles.
             # 9:10 *... quo tu properas ».*). nn.7-15 bon-luc-c13-v31-35 (paras 64-66, from *in redimendo*7):
             # anchors L 7-8 / R 9-15. Blocks L 1-8 / R 9-15. Gutter 1312 (band 1284-1340, rule 1307-1317).
    355: 12, # bon-luc-c13-v31-35 (paras 66 tail-70). Anchors L 1-5 / R 6-12. Blocks L 1-6 / R 7-12 (n.6
             # anchors R, prints L). No runover. Gutter 1151 (band 1121-1181, rule 1148-1155). Body to ~0.66.
    356: 14, # bon-luc-c13-v31-35 (paras 70 tail-73). Anchors L 1-9 / R 10-14. Blocks L 1-8 / R 9-14 (n.9
             # anchors L, prints R). No runover. Gutter 1286 (band 1256-1317, rule 1285-1288). Body to ~0.555.
    357: 13, # bon-luc-c13-v31-35 (paras 73 tail-75). Anchors L 1-7 / R 8-13. Blocks L 1-6 / R 7-13: n.6
             # RUNS OVER THE GUTTER (L -> R: *non aliquid | affirmantes temere*). Gutter 1154 (band 1123-1185).
    358: 14, # SHARED. nn.1-5 bon-luc-c13-v31-35 (para 76, Cap. XIII's last, across the top of both columns
             # above the full-measure CAPITULUM XIV. at ~0.29): anchors L 1-3 / R 4-5. nn.6-14 bon-luc-c14-v1-6
             # (paras 1-2, from *intraret*6): anchors L 6-10 / R 11-14. Blocks L 1-6 / R 7-14. Gutter ~1300
             # above the CAPITULUM (region too thin); 1294 below it (band 1264-1325, rule 1292-1298).
    359: 12, # bon-luc-c14-v1-6 (paras 2 tail-6). Anchors L 1-6 / R 7-12. Blocks L 1-7 / R 8-12 (n.7
             # anchors R, prints L). No runover. Gutter 1154 (band 1124-1185, rule 1152-1158).
    360: 13, # bon-luc-c14-v1-6 (paras 6 tail-10). Anchors L 1-6 / R 7-13. Blocks L 1-6 / R 7-13: n.6
             # RUNS OVER THE GUTTER (L -> R: *nota 9. verba | Gregorii.*). Gutter 1310 (band 1281-1339).
    361: 16, # bon-luc-c14-v1-6 (paras 10 tail-13, closing at the foot of 361R on Zach. 9:11). Anchors
             # L 1-9 / R 10-16. Blocks L 1-8 / R 9-16. No runover. Gutter 1150 (band 1121-1180).
             # Corrigenda: n.13 *nota 3* -> *nota 13* (col. 2), applied with tr-corrigenda.
    362: 15, # bon-luc-c14-v7-11 (paras 14-16, from the 362L t4). Anchors L 1-7 / R 8-15. Blocks L 1-8 / R 8-15:
             # n.8 RUNS OVER THE GUTTER (L -> R: *(cfr. | supra pag. 317*); n.15 RUNS OVER THE PAGE (its Chrysostom
             # tail opens p. 363's left block unnumbered). Gutter 1307 (band 1278-1337).
    363: 12, # bon-luc-c14-v7-11 (paras 16 tail-19). Anchors L 1-6 / R 7-12. Blocks L [p.362 n.15 tail] 1-3 /
             # R 3-12: n.3 RUNS OVER THE GUTTER (L -> R: *et te et illum | ostendens*). Gutter 1143 (band 1116-1170).
    364: 13, # bon-luc-c14-v7-11 (paras 19 tail-21). Anchors L 1-7 / R 8-13. Blocks L 1-7 / R 8-13. No runover.
             # Codex H prints as II at n.4 (and faintly at n.8), read H. Gutter 1314 (band 1285-1344).
    365: 15, # bon-luc-c14-v7-11 (paras 21 tail-25). Anchors L 1-8 / R 9-15. Blocks L 1-10 / R 10-15: n.10 RUNS
             # OVER THE GUTTER (L -> R: *cuius | finem*); n.15 RUNS OVER THE PAGE (its Liber de causis tail opens
             # p. 366's left block unnumbered). Gutter 1161 (band 1131-1191).
    366: 13, # SHARED. nn.1-2 bon-luc-c14-v7-11 (para 25 tail, 366L to ~0.31): anchors L 1-2. The left block
             # opens unnumbered with p. 365 n.15's tail. nn.3-13 bon-luc-c14-v12-15 (from para 26, *familiare*3):
             # anchors L 3-7 / R 8-13. Blocks L [p.365 n.15 tail] 1-7 / R 7-13: n.7 RUNS OVER THE GUTTER
             # (L -> R: *ad humilitatem | induxerat*). Gutter 1304 (band 1274-1334).
    367: 14, # bon-luc-c14-v12-15 (paras 27 tail-30). Anchors L 1-6 / R 7-14. Blocks L 1-9 / R 9-14: n.9 RUNS
             # OVER THE GUTTER (L -> R: *quae est | ex Gregor.*). Gutter 1156 (band 1127-1186).
    368: 12, # bon-luc-c14-v12-15 (paras 30 tail-32). Anchors L 1-6 / R 7-12. Blocks L 1-4 / R 4-12: n.4 RUNS
             # OVER THE GUTTER (L -> R: *divinorum myste-|riorum*). Gutter 1297 (band 1269-1326).
    369: 15, # bon-luc-c14-v12-15 (paras 32 tail-35). Anchors L 1-7 / R 8-15. Blocks L 1-5 / R 6-15. No runover.
             # Gutter 1150 (band 1121-1179). p.370 opens with para 35's last two lines (no note), then para 36.
    370: 13, # bon-luc-c14-v16-24 (paras 36-38). Anchors L 1-7 / R 8-13. Blocks L 1-8 / R 9-13: n.13 RUNS
             # OVER THE PAGE (its Gloss tail *ut, repulso fastidio* opens p. 371's left block unnumbered).
             # Gutter 1290 (band 1260-1320).
    371: 13, # bon-luc-c14-v16-24 (paras 38 tail-41). Anchors L 1-7 / R 8-13. Blocks L [p.370 n.13 tail] 1-8 /
             # R 9-13. No runover of its own. Gutter 1153 (band 1124-1182).
    372: 12, # bon-luc-c14-v16-24 (paras 41 tail-43). Anchors L 1-6 / R 7-12. Blocks L 1-5 / R 5-12: n.5 RUNS
             # OVER THE GUTTER (L -> R: *ho-|mil. 36. n. 4*). Gutter 1286 (band 1256-1317).
    373: 12, # bon-luc-c14-v16-24 (paras 43 tail-46). Anchors L 1-7 / R 8-12. Blocks L 1-9 / R 9-12: n.9 RUNS
             # OVER THE GUTTER (L -> R: *Gregor., II. | Homil.*). Gutter 1164 (band 1134-1194).
    374: 11, # bon-luc-c14-v16-24 (paras 46 tail-50). Anchors L 1-4 / R 5-11. Blocks L 1-6 / R 7-11. No runover.
             # Gutter 1290 (band 1259-1321).
    375: 14, # SHARED. nn.1-2 bon-luc-c14-v16-24 (para 50 tail, 375L to ~0.24): anchors L 1-2. nn.3-14
             # bon-luc-c14-v25-35 (paras 51-53, from *comitantes*3): anchors L 3-8 / R 9-14. Blocks L 1-7 /
             # R 8-14. No runover. Gutter 1167 (band 1139-1197).
    376: 16, # bon-luc-c14-v25-35 (paras 53 tail-56). Anchors L 1-9 / R 10-16. Blocks L 1-5 / R 6-16. No runover.
             # Gutter 1283 (band 1253-1313).
    377: 14, # bon-luc-c14-v25-35 (paras 56 tail-58). Anchors L 1-7 / R 8-14. Blocks L 1-7 / R 7-14: n.7 RUNS
             # OVER THE GUTTER (L -> R: *excidit septem | columnas*). Gutter 1147 (band 1118-1177).
    378: 15, # bon-luc-c14-v25-35 (paras 59-61). Anchors L 1-7 / R 8-15. Blocks L 1-6 / R 7-15. n.15's footer
             # numeral is a single faint tick (not legible as 15 at 4x); n.15 by sequence and content
             # (*Vers. 12.* = Eph. 6:12). No runover. Gutter 1277 (band 1247-1308).
    379: 11, # bon-luc-c14-v25-35 (paras 61 tail-64). Anchors L 1-6 / R 7-11. Blocks L 1-7 / R 7-11: n.7 RUNS
             # OVER THE GUTTER (L -> R: *Gregor., II. Ho-|mil.*). Gutter 1137 (band 1108-1166).
    380: 15, # bon-luc-c14-v25-35 (paras 64 tail-67). Anchors L 1-7 / R 8-15. Blocks L 1-8 / R 9-15. No runover.
             # Gutter 1317 (band 1289-1346).
    381: 13, # SHARED -- THE p.381 GATE. nn.1-11 bon-luc-c14-v25-35 (paras 67 tail-69, Cap. XIV closes ~0.52 of
             # 381R): anchors L 1-6 / R 7-11. nn.12-13 bon-luc-c15-v1-7 (Cap. XV para 1, below the full-measure
             # CAPITULUM XV. at ~0.555): n.12 *Cfr. supra c. 11. n. 36.* at *pietatis*12 (L), n.13 *Vers. 3;
             # tertia pars incipit c. 16, 1.* at *ibi*13 (R). Blocks L 1-6 / R 7-13. No runover. Gutter 1162
             # (upper body; band 1143-1179); 1168 for the Cap. XV region (rows 0.58-0.95, band 1140-1197).
    382: 12, # bon-luc-c15-v1-7 (382L t4 + paras 1 tail-4). Anchors L 1-6 / R 7-12. Blocks L 1-8 / R 8-12: n.8 RUNS
             # OVER THE GUTTER (L -> R: *post quos I. | Cor. 10, 10*). Gutter 1281 (band 1252-1311).
    383: 13, # bon-luc-c15-v1-7 (paras 4 tail-6; 383R t4s Manifestatio pietatis divinae... and Parabola de ove
             # perdita.). Anchors L 1-7 / R 8-13. Blocks L 1-5 / R 6-13. No runover. Gutter 1171 (band 1141-1201).
    384: 14, # bon-luc-c15-v1-7 (paras 6 tail-10). Anchors L 1-7 / R 8-14. Blocks L 1-7 / R 8-14. No runover.
             # Gutter 1290 (band 1261-1319).
    385: 15, # bon-luc-c15-v1-7 (paras 10 tail-13). Anchors L 1-8 / R 9-15. Blocks L 1-9 / R 10-15. No runover.
             # Gutter 1160 (SKEW walk 1167/1157/1151 by region, one split suffices).
    386: 12, # bon-luc-c15-v1-7 (paras 13 tail-14). Anchors L 1-8 / R 9-12. Blocks L 1-8 / R 8-12: n.8 RUNS OVER
             # THE GUTTER (L -> R: *Glossa | interlinearis*). Gutter 1317 (SKEW walk 1309/1320/1328).
    387: 13, # SHARED. n.1 bon-luc-c15-v1-7 (para 14 tail, 387L to ~0.11): *Vers. 3.* at *nono*1. nn.2-13 belong
             # to bon-luc-c15-v8-10 (387L t4 *Parabola de drachma perdita.*, para 15): n.2 *Cfr. supra
             # n. 6. ...* at *drachmis*2. Blocks L 1-8 / R 9-13 (count only). Gutter 1162 (rows 0.10-0.45).
             # COMPLETE at bon-luc-c15-v8-10 (paras 15-16): anchors L 2-6 / R 7-13; blocks L 1-8 / R 9-13
             # (nn.7-8 anchor right, print left). No runover. Gutter by region 1162/1155/1152 (10 px walk).
    388: 14, # bon-luc-c15-v8-10 (paras 16 tail-19). Anchors L 1-8 / R 9-14. Blocks L 1-6 / R 7-14. No runover.
             # Gutter 1298 (rows 0.10-0.50) / 1307 (0.50-0.95), a 9 px walk; one split suffices.
    389: 12, # SHARED. nn.1-9 bon-luc-c15-v8-10 (paras 19 tail-20; anchors L 1-7 / R 8-9; 389R para 20 closes
             # ~0.31 at *subcaelestis*9). nn.10-12 PENDING for bon-luc-c15-v11-20 (389R t4 *Parabola de filio
             # prodigo.*, para 21: n.10 *Cfr. supra n. 6. ...* at *tertio*10). Blocks L 1-8 / R 9-12 (n.8
             # anchors right, prints left). Gutter 1136 (0.10-0.50) / 1139 (0.50-0.95).
             # COMPLETE at bon-luc-c15-v11-20 (para 21): nn.10-12 anchor and print in 389R. No runover.
    390: 14, # bon-luc-c15-v11-20 (paras 22 tail-24). Anchors L 1-8 / R 9-14. Blocks L 1-9 / R 10-14 (n.9
             # anchors right, prints left). No runover. Gutter 1318 (0.10-0.50) / 1321 (0.50-0.95).
    391: 16, # bon-luc-c15-v11-20 (paras 24 tail-26). Anchors L 1-8 / R 9-16. Blocks L 1-9 / R 10-16 (n.9
             # anchors right, prints left). No runover. Gutter 1141 / 1150 (a 9 px walk; one split suffices).
    392: 12, # bon-luc-c15-v11-20 (paras 26 tail-28). Anchors L 1-6 / R 7-12. Blocks L 1-7 / R 7-12: n.7 RUNS
             # OVER THE GUTTER (L -> R: *In fine Glossae allegatur | Phil. 3, 19.*). Gutter 1299 / 1292.
    393: 13, # bon-luc-c15-v11-20 (paras 28 tail-30). Anchors L 1-6 / R 7-13. Blocks L 1-8 / R 9-13 (nn.7-8
             # anchor right, print left). No runover. Gutter 1166 / 1165.
    394: 14, # SHARED. nn.1-11 bon-luc-c15-v11-20 (paras 30 tail-32; anchors L 1-5 / R 6-11; 394R para 32 closes
             # ~0.53 at *non eiiciam foras*). nn.12-14 PENDING for bon-luc-c15-v20-24 (para 33 *Cum autem
             # adhuc longe esset*, 394R ~0.54: n.12 *Cfr. supra n. 21.* at *misericordia*12, n.13 *Vers. 25.*
             # at *ibi*13, n.14 *Vers. 22; tertium habetur v. 23.* at *ibi*14). Blocks L 1-4 / R 5-14 (n.5
             # anchors left, prints right). Gutter 1300 (0.10-0.50) / 1307 (0.50-0.95).
             # COMPLETE at bon-luc-c15-v20-24 (para 33): nn.12-14 anchor and print in 394R. No runover.
    395: 14, # bon-luc-c15-v20-24 (paras 33 tail-35). Anchors L 1-7 / R 8-14 = blocks. No runover.
             # Gutter 1149 (0.10-0.50) / 1140 (0.50-0.95): a 9 px walk, one split.
    396: 13, # bon-luc-c15-v20-24 (paras 35 tail-38). Anchors L 1-6 / R 7-13. Blocks L 1-9 / R 10-13
             # (nn.7-9 anchor right, print left). No runover. Gutter 1306 / 1314 (8 px walk).
    397: 14, # bon-luc-c15-v20-24 (paras 38 tail-40). Anchors L 1-7 / R 8-14. Blocks L 1-9 / R 10-14:
             # n.9 RUNS OVER THE GUTTER (L -> R: *Vat. non verba | Glossae, sed ipsius Bedae affert.*). Gutter 1151 / 1150.
    398: 14, # SHARED. nn.1-11 bon-luc-c15-v20-24 (paras 40 tail-41; anchors L 1-6 / R 7-11; para 41 closes
             # ~0.37 of 398R on Deut. 16:14 *qui intra portas tuas sunt » etc.*). n.6 RUNS OVER THE GUTTER
             # (L -> R: *et Hieron., | Epist. 21. (alias 146.) n. 26*). nn.12-14 PENDING for bon-luc-c15-v25-32
             # (para 42 *Erat autem filius eius etc.*, 398R ~0.38: n.12 *Cfr. supra n. 33.* at *obedientis*12,
             # n.13 *Vers. 28.* at *ibi*13, n.14 *Vers. 8. et 9. -- Hieron., Epist. 21 ... n. 28* at
             # *Sapientiae quarto*14). Blocks L 1-6 / R 6-14. Gutter 1308 / 1308.
             # COMPLETE at bon-luc-c15-v25-32 (para 42-43): nn.12-14 anchor and print in 398R. Gutter
             # below para 41 re-profiled (0.38-0.95): 1307.
    399: 15, # bon-luc-c15-v25-32 (paras 43 tail-46). Anchors L 1-6 / R 7-15 = blocks. No runover.
             # Gutter 1161 (0.10-0.50) / 1159 (0.50-0.95).
    400: 12, # bon-luc-c15-v25-32 (paras 46 tail-49). Anchors L 1-5 / R 6-12. Blocks L 1-6 / R 7-12
             # (n.6 anchors right, prints left). n.12 RUNS OVER THE PAGE: *... Vat. omittit et, quod
             # explicatur, quia | infra sequuntur aliae duae rationes ...* completes at the head of
             # 401's LEFT footer block, above 401 n.1. Gutter 1288 / 1291.
    401: 14, # bon-luc-c15-v25-32 (paras 49 tail-51). Anchors L 1-7 / R 8-14. Blocks L (p.400 n.12's
             # tail) 1-6 / R 6-14: n.6 RUNS OVER THE GUTTER (L -> R: *... in cuius | fine pro provocavi*).
             # Gutter 1141 / 1145.
    402: 10, # SHARED (CAPITULUM XVI. full measure at ~0.46). nn.1-7 bon-luc-c15-v25-32 (paras 51 tail-52;
             # anchors L 1-2 / R 3-7; para 52 closes ~0.43 across the top of 402R on *et patri de filio
             # reinvento.*). nn.8-10 PENDING for bon-luc-c16-v1-8 (Cap. XVI para 1: n.8 *Cfr. supra c. 15.
             # n. 1.* at *pietatis humanae*8 402L, n.9 *Vers. 1.* at *infra decimo septimo*9 402L, n.10
             # *Vers. 9; tertia pars incipit v. 19. -- Superius C D II omittunt parabolicum (F parabolice).*
             # at *ibi*10 402R). Blocks L 1-4 / R 5-10 (nn.3-4 anchor right, print left). No runover.
             # Gutter 1346 (upper body 0.08-0.44) / 1360 (Cap. XVI region + register 0.66-0.95).
             # COMPLETE at bon-luc-c16-v1-8: nn.8-10 re-derived on the plate (n.10's codex H printed `II`).
             # Cap. XVI region gutter re-profiled 1357 (0.50-0.62) / 1360 (0.66-0.95).
    403: 13, # bon-luc-c16-v1-8 (para 1 tail-3). Anchors L 1-8 / R 9-13 = blocks. No runover.
             # Gutter 1159 (0.10-0.50) / 1161 (0.50-0.95).
    404: 12, # bon-luc-c16-v1-8 (paras 3 tail-4). Anchors L 1-5 / R 6-12; blocks L 1-7 / R 8-12
             # (nn.6-7 anchor right, print left). No runover. Codex H printed `II` at nn.1, 12.
             # Gutter 1311 / 1315.
    405: 13, # bon-luc-c16-v1-8 (paras 4 tail-7). Anchors L 1-7 / R 8-13; blocks L 1-6 / R 7-13
             # (n.7 anchors left, prints right). No runover. n.10 *supra pag. 403, nota 20* (p.403 has
             # 13 notes; the locus is p.403 n.10) printed slip. Gutter 1170 / 1165.
    406: 12, # bon-luc-c16-v1-8 (paras 7 tail-10). Anchors L 1-7 / R 8-12; blocks L 1-7 head / R 7
             # tail 8-12: n.7 RUNS OVER THE GUTTER (*... Sequitur Gal. | 6, 2. -- Glossa interlinearis*).
             # Gutter 1298 / 1296.
    407: 12, # SHARED (t4 *Documentum pietatis perfectae quoad duo.* at ~0.33 of 407R over para 13).
             # nn.1-9 bon-luc-c16-v1-8 (paras 10 tail-12; anchors L 1-6 / R 7-9). nn.10-12 PENDING for
             # bon-luc-c16-v9-18 (para 13: n.10 *Cfr. supra n. 1.*, n.11 *Vers. 14.*, n.12 *Vers. 10;
             # tertium habetur v. 13 ...*, all anchor 407R). Blocks L 1-7 head / R 7 tail 8-12: n.7 RUNS
             # OVER THE GUTTER (*... Unde quia nullum vitium tan- | tum est, ut deleat*). Gutter 1155 / 1154.
             # COMPLETE at bon-luc-c16-v9-18: nn.10-12 re-derived on the plate (all anchor 407R).
             # Gutter below para 12 re-profiled 1154 (0.30-0.95).
    408: 14, # bon-luc-c16-v9-18 (paras 14 tail-17). Anchors L 1-7 / R 8-14; blocks L 1-5 head / R 5
             # tail 6-14: n.5 RUNS OVER THE GUTTER (*... non servat. Divi- | tiae prioris*); nn.6-7
             # anchor left, print right. Gutter 1296.
    409: 12, # bon-luc-c16-v9-18 (paras 17 tail-19). Anchors L 1-6 / R 7-12 = blocks. No runover.
             # Codex H printed `II` at n.5. Gutter 1155.
    410: 15, # bon-luc-c16-v9-18 (paras 20-22). Anchors L 1-8 / R 9-15 = blocks. No runover.
             # Codex H printed `II` at nn.10, 14. Gutter 1299.
    411: 13, # bon-luc-c16-v9-18 (paras 22 tail-25). Anchors L 1-6 / R 7-13 = blocks. No runover.
             # Codex H printed `II` at n.7. Gutter 1156 (skew walk 23 px, one split).
    412: 11, # bon-luc-c16-v9-18 (paras 25 tail-28). Anchors L 1-5 / R 6-11; blocks L 1-7 head / R 7
             # tail 8-11: n.7 RUNS OVER THE GUTTER (*... et Ier. 17, 9, | ubi pro cor hominum*); nn.6-7
             # anchor right, print left. Codex H printed `II` at n.2. Gutter 1292.
    413: 13, # bon-luc-c16-v9-18 (paras 28 tail-31). Anchors L 1-7 / R 8-13; blocks L 1-9 / R 10-13
             # (nn.8-9 anchor right, print left). No runover. Gutter 1181.
    414: 16, # bon-luc-c16-v9-18 (paras 31 tail-33). Anchors L 1-10 / R 11-16; blocks L 1-8 head / R 8
             # tail 9-16: n.8 RUNS OVER THE GUTTER (*... (ita etiam August., Serm. | 279. alias 24.*);
             # nn.9-10 anchor left, print right. Gutter 1290.
    415: 8,  # SHARED (t4 *Exemplum impietatis punitae, de quo tria.* at ~0.23 of 415R over para 35).
             # nn.1-6 bon-luc-c16-v9-18 (paras 33 tail-34; anchors L 1-5 / R 6); nn.7-8 bon-luc-c16-v19-22
             # (para 35: n.7 *Num. 1. -- Glossa seq. est ordinaria in Luc. 16, 19 ...* at *supra*, n.8
             # *Vers 20 et tertium v. 22.* at *ibi*; both anchor 415R). Blocks L 1-6 head / R 6 tail 7-8:
             # n.6 RUNS OVER THE GUTTER. Gutter 1171 (0.10-0.70) / 1169 below the t4 (0.25-0.95). COMPLETE.
    416: 15, # bon-luc-c16-v19-22 (paras 35 tail-39). Anchors L 1-6 / R 7-15; blocks L 1-7 / R 8-15 (n.7
             # anchors right, prints left). No runover. Gutter 1296 (56 px band, 13 px centre-rule island).
    417: 13, # bon-luc-c16-v19-22 (paras 39 tail-42; Lucan couplet 417L). Anchors L 1-6 / R 7-13; blocks
             # L 1-9 / R 10-13 (nn.7-9 anchor right, print left). No runover. Gutter 1157.
    418: 14, # bon-luc-c16-v19-22 (paras 42 tail-44). Anchors L 1-6 / R 7-14; blocks L 1-9 head / R 9
             # tail 10-14: n.9 RUNS OVER THE GUTTER (*... sententiam af- | fert; loc. cit. n. 2.*).
             # Gutter 1310.
    419: 13, # SHARED (para 46 *Mortuus est autem et dives etc.* opens ~0.60 of 419L, no heading).
             # nn.1-6 bon-luc-c16-v19-22 (paras 44 tail-45; all anchor 419L). nn.7-13 PENDING for
             # bon-luc-c16-v22-31 (n.7 *Cfr. supra n. 45.* at para 46's *poenam* in 419L; nn.8-13 419R).
             # Blocks L 1-5 head / R 5 tail 6-13: n.5 RUNS OVER THE GUTTER (*... et definitio usque |
             # ad labium ...*). Gutter 1176 (0.10-0.70) / 1177 (0.30-0.95). COMPLETE: nn.7-13 are
             # bon-luc-c16-v22-31's (para 46 *poenam*, *ibi*; para 47), read on the plate 2026-11-16.
    420: 15, # bon-luc-c16-v22-31 (paras 48-49). Anchors L 1-7 / R 8-15; blocks L 1-8 head / R 8 tail
             # 9-15: n.8 RUNS OVER THE GUTTER (*... licet meo vitio te | patrem perdiderim ...*).
             # Gutter 1302.
    421: 13, # bon-luc-c16-v22-31 (paras 49 tail-52). Anchors L 1-6 / R 7-13; blocks L 1-5 / R 6-13
             # (n.6 anchors left, prints right). No runover. Gutter 1171.
    422: 15, # bon-luc-c16-v22-31 (paras 52 tail-55). Anchors L 1-9 / R 10-15; blocks L 1-9 head / R 9
             # tail 10-15: n.9 RUNS OVER THE GUTTER (*... Gregor., II. Ho- | mil. in Evang. ...*).
             # Gutter 1313.
    423: 12, # bon-luc-c16-v22-31 (paras 55 tail-58). Anchors L 1-8 / R 9-12; blocks L 1-8 head / R 8
             # tail 9-12: n.8 RUNS OVER THE GUTTER (*... mortuorum illo- | rum (F G multorum)*).
             # Codex H printed `II` at nn.3, 9 (read H). Gutter 1151.
    424: 13, # bon-luc-c16-v22-31 (paras 58 tail-60). Anchors L 1-6 / R 7-13; blocks L 1-8 / R 9-13
             # (nn.7-8 anchor right, print left). No runover. Gutter 1310.
    425: 12, # SHARED (full-measure CAPITULUM XVII. at ~0.53, below para 61 closing 425R ~0.50).
             # nn.1-10 bon-luc-c16-v22-31 (paras 60 tail-61; anchors L 1-5 / R 6-10). nn.11-12 PENDING
             # for bon-luc-c17-v1-4 (Cap. XVII para 1: n.11 *Cfr. supra c. 16. n. 1.* at *spiritualem*,
             # n.12 *Vers. 5; tertia incipit v. 11 ...* at *ibi*; both 425R). Blocks L 1-7 head / R 7
             # tail 8-12: n.7 RUNS OVER THE GUTTER (*... in Apostolos impe- | tum faciebant ...*).
             # Gutter 1145 (0.08-0.30) / 1143 (0.25-0.47) / 1145 (Cap. XVII region 0.56-0.95).
             # COMPLETE: nn.11-12 are bon-luc-c17-v1-4's (para 1 *spiritualem*, *ibi*; 425R), read on
             # the plate 2026-11-16.
    426: 12, # bon-luc-c17-v1-4 (para 1 tail, the 426L t4, paras 2-4). Anchors L 1-5 / R 6-12;
             # blocks L 1-4 / R 5-12 (n.5 anchors left, prints right). No runover. Codex H with a
             # faint crossbar at n.3 (read H). Gutter 1309.
    427: 13, # bon-luc-c17-v1-4 (paras 4 tail-7). Anchors L 1-7 / R 8-13; blocks L 1-6 / R 7-13
             # (n.7 anchors left, prints right). No runover. n.4 *eundum* [so printed]. Gutter 1171.
    428: 12, # bon-luc-c17-v1-4 (paras 7 tail-10). Anchors L 1-6 / R 7-12; blocks L 1-5 head / R 5
             # tail 6-12: n.5 RUNS OVER THE GUTTER (*... Vel potest esse accu- | sativi casus ...*).
             # Gutter 1312.
    429: 12, # SHARED (t4 *Manuductio per duplex exemplum sensibile.* at 429R ~0.27, below para 11
             # closing 429R ~0.24). nn.1-9 bon-luc-c17-v1-4 (paras 10 tail-11; anchors L 1-7 / R 8-9).
             # nn.10-12 PENDING for bon-luc-c17-v5-10 (n.10 *Vers. 16. — Cfr. supra n. 1.* at para 12's
             # *quinto*, n.11 *Vers. 7.* at *ibi*, n.12 *Vers. 8. et 9. Cfr. Cyrill. ...* at para 13's
             # *duodecimo*; all 429R). Blocks L 1-7 head / R 7 tail 8-12: n.7 RUNS OVER THE GUTTER
             # (*... Non nu- | merum statuit hic ...*); n.12 RUNS OVER THE PAGE onto p.430's left block.
             # Gutter 1169 (0.08-0.26) / 1177 (0.32-0.75).
             # COMPLETE: nn.10-12 are bon-luc-c17-v5-10's (para 12 *quinto*, *ibi*; para 13
             # *duodecimo*; 429R), read on the plate 2026-11-16; n.12's tail at the head of p.430's
             # left block.
    430: 13, # bon-luc-c17-v5-10 (paras 13 tail-16). Anchors L 1-6 / R 7-13; blocks L (p.429 n.12
             # tail) 1-5 / R 6-13 (n.6 anchors left, prints right). No runover of its own.
             # Gutter 1302 (skew 1305 -> 1294 down the leaf; one split).
    431: 13, # bon-luc-c17-v5-10 (paras 16 tail-19). Anchors L 1-7 / R 8-13; blocks L 1-8 / R 9-13
             # (n.8 anchors right, prints left). No runover. n.6 prints the editors' own
             # *[? indulcata]*. Gutter 1152 (inked rule).
    432: 11, # bon-luc-c17-v5-10 (paras 19 tail-21). Anchors L 1-6 / R 7-11; blocks L 1-4 / R 5-11
             # (nn.5-6 anchor left, print right). No runover. Codex H printed `II` at n.7 (read H).
             # Gutter 1302.
    433: 14, # SHARED (t4 *Confirmatio per factum mirabile.* at 433R ~0.17, below para 21
             # closing 433R ~0.155). nn.1-8 bon-luc-c17-v5-10 (para 21 tail; anchors L 1-7 / R 8).
             # nn.9-14 PENDING for bon-luc-c17-v11-19 (n.9 *Cfr. supra pag. 425, nota 12.* at para
             # 22's *Iesus*, n.10 *Vide supra n. 1 ...* at *mirabili*, n.11 *Vers. 15.* at *ibi*,
             # n.12 *Psalm. 147, 12. et 14 ...*, n.13 *Vers. 17 ...*, n.14 *Psalm. 38, 2.*; all
             # 433R). Blocks L 1-7 / R 8-14; no runover. Gutter 1190 (skew 18 px; one split).
             # COMPLETE: nn.9-14 are bon-luc-c17-v11-19's (para 22 *Iesus*, *mirabili*, *ibi*;
             # para 23 *Psalmus*, *quarto*, *Psalmus*; all 433R), read on the plate 2026-11-16.
             # Gutter 1194 for the region 433R 0.20-0.75.
    434: 16, # bon-luc-c17-v11-19 (paras 23 tail-27). Anchors L 1-8 / R 9-16; blocks L 1-8 / R 9-16.
             # No runover. Gutter 1295.
    435: 15, # bon-luc-c17-v11-19 (paras 27 tail-31). Anchors L 1-7 / R 8-15; blocks L 1-7 head / R 7
             # tail 8-15: n.7 RUNS OVER THE GUTTER (*... quae occurrentes curat, qui | occursus est
             # per poenitentiam ...*). Gutter 1176.
    436: 15, # bon-luc-c17-v11-19 (paras 31 tail-34). Anchors L 1-8 / R 9-15; blocks L 1-8 / R 9-15.
             # No runover. Gutter 1290.
    437: 10, # SHARED (t3 *Curiositas Iudaeorum confutatur dupliciter.* at 437L ~0.38, below para 34
             # closing 437L ~0.37). nn.1-4 bon-luc-c17-v11-19 (para 34 tail; all 437L). nn.5-10
             # PENDING for bon-luc-c17-v20-30 (n.5 *Vide supra c. 11. n. 36.* at para 35's
             # *curiositas*; nn.6-10 below it, 437L/R). Blocks L 1-6 head / R 6 tail 7-10: n.6
             # RUNS OVER THE GUTTER (read at 0.3x; the next builder re-derives it). Gutter 1162.
             # COMPLETE: nn.5-10 are bon-luc-c17-v20-30's (para 35 *curiositas*5, *Augustinum*6,
             # *decimo octavo*7 on 437L; 437R *ibi*8, para 36 *primo*9, para 37 *dixit*10), read on
             # the plate 2026-11-16. n.6 RUNS OVER THE GUTTER (left block foot -> head of the right
             # block, *... Cfr. supra c. 14. n. 40. seqq.*), confirmed at 1.6x. Gutter 1162.
    438: 13, # bon-luc-c17-v20-30 (paras 37 tail-40 head). Anchors L 1-7 / R 8-13; blocks L 1-4 / R
             # 5-13 (the left block, n.3 Jerome on Joel, underruns the column split). No runover. Gutter 1294 (band 1268-1321,
             # island 1288-1301).
    439: 15, # bon-luc-c17-v20-30 (paras 40 tail-44 head; t4 *De ratione huius reprehensionis tria.*
             # above para 41, 439L). Anchors L 1-9 / R 10-15; blocks L 1-9 / R 10-15. No runover.
             # Gutter 1178.
    440: 12, # bon-luc-c17-v20-30 (paras 44 tail-46). Anchors L 1-5 / R 6-12; blocks L 1-9 head / R 9
             # tail 10-12: n.9 RUNS OVER THE GUTTER (*... Superius respicitur Gen. 6, 14: Fac tibi |
             # arcam de lignis levigatis ...*). Gutter 1298.
    441: 13, # bon-luc-c17-v20-30 (paras 47-49 head). Anchors L 1-6 / R 7-13; blocks L 1-8 / R 9-13.
             # No runover. Gutter 1159.
    442: 12, # bon-luc-c17-v20-30 (paras 49 tail-50). Anchors L 1-7 / R 8-12; blocks L 1-8 / R 9-12.
             # No runover. Gutter 1318.
    443: 12, # bon-luc-c17-v20-30 (paras 50 tail-52). Anchors L 1-6 / R 7-12; blocks L 1-2 / R 3-12.
             # No runover. Gutter 1163.
    444: 15, # SHARED. para 52 of bon-luc-c17-v20-30 closes at 444L ~0.10 (... in saecula saeculorum
             # ».) with NO anchor in its three lines; para 53 *In illa die*1 opens below. nn.1-15
             # ALL PENDING for bon-luc-c17-v31-37 (n.1 at para 53's *die*, n.2 *Vide supra n. 41.* at
             # *modum evadendi*). Read at 0.55x for count and ownership only. Gutter 1318 (rule wide).
             # COMPLETE: nn.1-15 are bon-luc-c17-v31-37's (para 53 *die*1, *evadendi*2, *ibi*3; para 54
             # on 444L 4-9; 444R 10-15), read on the plate 2026-11-16. Anchors L 1-9 / R 10-15; blocks
             # L 1-9 head / R 9 tail 10-15: n.9 RUNS OVER THE GUTTER (*... In fine Glossae textus ori- |
             # ginalis addit ...*). Gutter 1314 (rows 0.12-0.35) / 1322 (0.40-0.65), skew 8 px.
    445: 12, # bon-luc-c17-v31-37 (paras 55 tail-58 head). Anchors L 1-7 / R 8-12; blocks L 1-4 /
             # R 5-12. No runover. Gutter 1157.
    446: 13, # bon-luc-c17-v31-37 (paras 58-59). Anchors L 1-7 / R 8-13; blocks L 1-8 / R 9-13.
             # No runover. Gutter 1304 (0.10-0.35) / 1294 (0.40-0.65), skew 10 px.
    447: 14, # bon-luc-c17-v31-37 (paras 60-62 head). Anchors L 1-7 / R 8-14; blocks L 1-9 /
             # R 10-14. No runover. Gutter 1151.
    448: 11, # SHARED. para 62 of bon-luc-c17-v31-37 (Cap. XVII's LAST para) closes across the top
             # band of BOTH columns (~0.03-0.11; 448R *... et sic semper cum Domino erimus ».*);
             # full-measure CAPITULUM XVIII. at ~0.19; the 448L t4 *De persuasione studiositatis
             # exhibentur duo.* below it, then para 1 *Dicebat autem et parabolam*. nn.1-2
             # bon-luc-c17-v31-37's (*Ambrosius*1, *Psalmi*2, both 448L top band). nn.3-11 PENDING
             # for bon-luc-c18-v1-8 (n.3 *Cfr. supra c. 17. n. 35.* at para 1's *suffragia*). Blocks
             # L 1-6 / R 7-11. Gutter 1301 (0.25-0.45) / 1304 (0.45-0.65).
             # COMPLETE: nn.3-11 are bon-luc-c18-v1-8's (para 1 *suffragia*3, *ibi*4, *ibi*5;
             # para 2 *rogandus est*6, *Glossa*7 in 448L; 448R *Psalmo*8, *quinto*9, *Glossa*10,
             # *Hieronymus*11), read on the plate 2026-11-16. No runover. Gutter 1300 / 1304.
    449: 14, # bon-luc-c18-v1-8 (paras 2 tail-4). Anchors L 1-7 / R 8-14; blocks L 1-7 head /
             # R 7 tail 8-14: n.7 RUNS OVER THE GUTTER (*... post* | *quem Act. 1, 14 ...*).
             # Gutter 1161.
    450: 11, # bon-luc-c18-v1-8 (paras 4 tail-8). Anchors L 1-7 / R 8-11; blocks L 1-6 / R 7-11.
             # No runover. Gutter 1268 (0.10-0.35) / 1278 (0.40-0.65), skew 10 px.
    451: 10, # bon-luc-c18-v1-8 (paras 8 tail-11). Anchors L 1-5 / R 6-10; blocks L 1-4 / R 5-10.
             # No runover. Gutter 1175 (0.10-0.35) / 1168 (0.40-0.65), skew 7 px.
    452: 13, # SHARED. para 12 of bon-luc-c18-v1-8 (closing v. 8) ends at the foot of 452L
             # (... in manu iniquitatis nostrae ».); para 13 *Dixit autem*7 *ad quosdam* opens at
             # the head of 452R, no heading. nn.1-6 bon-luc-c18-v1-8's (all anchored 452L).
             # nn.7-13 PENDING for bon-luc-c18-v9-14 (n.7 *Cfr. supra pag. 448, nota 4.* at para
             # 13's *autem*). Blocks L 1-6 / R 7-13. Gutter 1263.
             # COMPLETE: nn.7-13 are bon-luc-c18-v9-14's (all anchored 452R: para 13 *autem*7,
             # *reverentiam*8, *ibi*9, *ibi*10, *personarum*11; para 14 *decimo*12, *undecimo*13),
             # read on the plate 2026-11-16. No runover. Gutter 1263.
    453: 15, # bon-luc-c18-v9-14 (paras 14 tail-16). Anchors L 1-6 / R 7-15; blocks L 1-7 head /
             # R 7 tail 8-15: n.7 RUNS OVER THE GUTTER (*... non aeris spatio,* | *non ipsa
             # retardetur ...*). Gutter 1169.
    454: 14, # bon-luc-c18-v9-14 (paras 16 tail-18). Anchors L 1-7 / R 8-14; blocks L 1-4 /
             # R 5-14. n.14 RUNS OVER THE PAGE (*... ubi docet, ad adipi-* | p.455 L head
             # *scendam et conservandam humilitatem ...*). Gutter 1299.
    455: 12, # bon-luc-c18-v9-14 (paras 19-22 head). Left block opens on p.454 n.14's runover tail.
             # Anchors L 1-8 / R 9-12; blocks L 1-5 / R 6-12. No runover. Gutter 1152.
    456: 16, # bon-luc-c18-v9-14 (paras 22 tail-24 head). Anchors L 1-8 / R 9-16; blocks L 1-5
             # head / R 5 tail 6-16: n.5 RUNS OVER THE GUTTER (*... Unctio, poena levis ...* |
             # *De modo, quo per haec remittuntur venialia ...*); n.16 RUNS OVER THE PAGE (*...
             # vel ab illo, subaudiendum* | p.457 L head *Pharisaeo, id est plus quam ille ».*).
             # Gutter 1299.
    457: 12, # SHARED. para 26 of bon-luc-c18-v9-14 closes 457R ~0.47 (... non irrationabiliter
             # iteratur.); para 27 *(Vers. 15.) Afferebant autem ad illum infantes*11 opens below,
             # no heading. Left block opens on p.456 n.16's runover tail. nn.1-10
             # bon-luc-c18-v9-14's (anchors L 1-6 / R 7-10). nn.11-12 PENDING for
             # bon-luc-c18-v15-17 (n.11 *Cfr. supra pag. 452, nota 9.* at para 27's *infantes*;
             # n.12 *Vide supra n. 13.* at *conversatione*). Blocks L 1-8 / R 9-12. Gutter 1158.
             # COMPLETE: nn.11-12 are bon-luc-c18-v15-17's (both anchored 457R in para 27, at
             # *infantes*11 and *conversatione*12; printed R), read on the plate 2026-11-16. No
             # runover. Gutter below para 26: 1159.
    458: 15, # bon-luc-c18-v15-17 (para 27 tail-29). Anchors L 1-8 / R 9-15; blocks L 1-9 /
             # R 10-15 (n.9 anchors right, prints left). No runover. Gutter 1282.
    459: 15, # bon-luc-c18-v15-17 (paras 29 tail-31). Anchors L 1-7 / R 8-15; blocks L 1-10 /
             # R 11-15 (nn.8-10 anchor right, print left). No runover. Gutter 1151.
    460: 13, # SHARED. para 33 of bon-luc-c18-v15-17 closes 460R ~0.16 (... ignis et vermis ».);
             # then the t4 *Secundo curiositas in possidendo confutatur dupliciter.*, para 34 *Et
             # interrogavit eum quidam etc.*, the t4 *Primo, commendando paupertatem
             # quadrupliciter.*, the un-numbered subdivisio, para 35 (Vers. 18.). nn.1-9
             # bon-luc-c18-v15-17's (anchors L 1-8 / R 9, n.9 at *Iudith nono*). nn.10-13 PENDING
             # for bon-luc-c18-v18-27 (n.10 *Cfr. supra c. 17. n. 35.* at para 34's *partis*).
             # Blocks L 1-6 / R 7-13. Gutter: 16 px skew, one split 1288.
             # COMPLETE: nn.10-13 are bon-luc-c18-v18-27's (all anchored 460R: n.10 *partis*, n.11
             # *decimo nono*, n.12 *ibi* in the subdivisio, n.13 *Glossa* in para 35; printed R),
             # read on the plate 2026-11-16. n.13 closes at the right block's foot; p.461's left
             # block opens on its own n.1 - no runover. Gutter below the stack: 1287.
    461: 13, # bon-luc-c18-v18-27 (paras 35 tail-37). Anchors L 1-5 / R 6-13; blocks L 1-3 /
             # R 4-13 (nn.4-5 anchor left, print right). No runover. Gutter 1157.
    462: 13, # bon-luc-c18-v18-27 (paras 37 tail-41 head). Anchors L 1-7 / R 8-13 (n.8 at
             # *Eccle-|siastici tertio* on 462R's first line); blocks L 1-7 / R 8-13. No runover.
             # Gutter 1318.
    463: 14, # bon-luc-c18-v18-27 (paras 41 tail-42). Anchors L 1-8 / R 9-14; blocks L 1-6 /
             # R 7-14 (nn.7-8 anchor left, print right). No runover. Gutter 1151.
    464: 15, # bon-luc-c18-v18-27 (paras 42 tail-44). Anchors L 1-9 / R 10-15; blocks L 1-9 /
             # R 10-15. No runover. Gutter 1308 (30 px band, inked rule 1297-1310).
    465: 15, # SHARED. para 46 of bon-luc-c18-v18-27 closes 465R ~0.17 (... impossibile apud
             # Deum omne verbum ».); para 47 *(Vers. 28.) Ait autem Petrus* opens directly below,
             # no heading. nn.1-9 bon-luc-c18-v18-27's (anchors L 1-8 / R 9, n.9 at 465R's
             # *secundae ad Corinthios nono*). nn.10-15 PENDING for bon-luc-c18-v28-43 (n.10
             # *Cfr. supra n. 34.* at para 47's *tertio*). Blocks L 1-7 / R 8-15. Gutter 1166.
             # Now COMPLETE: nn.10-15 bon-luc-c18-v28-43's (all anchored 465R; n.15 closes at
             # the right block's foot, p. 466's left block opens on its own n. 1, no runover).
    466: 13, # bon-luc-c18-v28-43 (paras 48-50 head). Anchors L 1-8 / R 9-13; blocks L 1-8 /
             # R 9-13. n.8 (Gregory, VII Moral.) runs over the GUTTER from the left block into
             # the head of the right. Gutter 1274.
    467: 16, # bon-luc-c18-v28-43 (paras 50 tail-53). Anchors L 1-9 / R 10-16; blocks L 1-7 /
             # R 8-16 (nn.8-9 anchor left, print right). n.14 prints *Vers. 35* without a
             # point, as printed. Gutter 1171.
    468: 14, # bon-luc-c18-v28-43 (paras 53 tail-55). Anchors L 1-5 / R 6-14; blocks L 1-5 /
             # R 6-14. No runover. Gutter 1280 (8 px drift, one split).
    469: 12, # bon-luc-c18-v28-43 (paras 55 tail-57). Anchors L 1-6 / R 7-12; blocks L 1-5 /
             # R 6-12 (n.6 anchors left, prints right). No runover. Gutter 1169.
    470: 11, # bon-luc-c18-v28-43 (paras 57 tail-60). Anchors L 1-5 / R 6-11; blocks L 1-5 /
             # R 6-11. No runover. Gutter 1282.
    471: 13, # bon-luc-c18-v28-43 (paras 60 tail-64). Anchors L 1-6 / R 7-13; blocks L 1-7 /
             # R 8-13 (n.7 anchors right, prints left). n.6 prints *Psalm. 77, 2* for Ps.
             # 87:2 (Quaracchi slip, transcribed as printed). Gutter 1163.
    472: 12, # SHARED - THE p. 472 GATE. para 66 (Cap. XVIII's LAST) runs 472L -> 472R and
             # closes 472R ~0.40 (... maior enim est omni laude ».); CAPITULUM XIX. full
             # measure ~0.43; the 472L t4 *Secundo confutat curiositatem in possidendo
             # approbando liberalitatem duplicem.* and Cap. XIX para 1 below. nn.1-7
             # bon-luc-c18-v28-43's (anchors L 1-4 / R 5-7; blocks L 1-6 / R 7-12, nn.5-6
             # anchor right, print left). nn.8-12 PENDING for the next interval's first
             # chunk (n.8 *Cfr. supra c. 18. n. 34.* at Cap. XIX para 1's *secundo*).
             # Gutter 1269 above CAPITULUM XIX., 1276 below.
             # Now COMPLETE: nn.8-12 bon-luc-c19-v1-10's (anchors L 8-10 / R 11-12: n.8
             # para 1 *secundo*, n.9 *ibi*, n.10 *caelum*, n.11 *ibi* (472R), n.12 *inardescit*);
             # all print in the right block. No runover onto p. 473.
    473: 14, # bon-luc-c19-v1-10 (paras 2 tail-7). Anchors L 1-6 / R 7-14; blocks L 1-7 /
             # R 8-14 (n.7 anchors right, prints left). n.2 sets Seneca's verse centred on
             # its own line. No runover. Gutter 1150.
    474: 11, # bon-luc-c19-v1-10 (paras 7 tail-8). Anchors L 1-4 / R 5-11; blocks L 1-3 /
             # R 4-11 (n.4 anchors left, prints right). n.3 (Augustine, Serm. 174) runs over the GUTTER: its tail (Gregor.,
             # XXVII. Moral. ... In cuius.) heads the right block above n.4. Gutter 1315.
    475: 12, # bon-luc-c19-v1-10 (paras 8 tail-10). Anchors L 1-6 / R 7-12; blocks L 1-5 /
             # R 6-12 (n.6 anchors left, prints right). No runover. Gutter 1139.
    476: 18, # bon-luc-c19-v1-10 (paras 10 tail-13). Anchors L 1-9 / R 10-18; blocks L 1-11 /
             # R 12-18 (nn.10-11 anchor right, print left). n.11 runs over the GUTTER: its
             # tail (legit virilitate ... Luc. 19, 8.) heads the right block. Gutter 1307.
    477: 13, # SHARED. para 14 (Vers. 10.; Cap. XIX's Zacchaeus member closes) ends 477L
             # ~0.54 (... salvus erit ».); para 15 *Haec illis audientibus etc.* opens
             # directly below, no heading. nn.1-5 bon-luc-c19-v1-10's (all anchored 477L,
             # para 13 tail-14). nn.6-13 PENDING for bon-luc-c19-v11-14 (n.6 at para 15's
             # *negligentiam*). Blocks L 1-7 / R 8-13. Gutter 1166.
             # Now COMPLETE: nn.6-13 bon-luc-c19-v11-14's (anchors L 6 / R 7-13: n.6 para 15
             # *negligentiam*, n.7 *ibi* at 477R's head, prints left). No runover.
    478: 14, # bon-luc-c19-v11-14 (paras 17 tail-19). Anchors L 1-6 / R 7-14; blocks L 1-8 /
             # R 9-14 (nn.7-8 anchor right, print left). n.14 (Augustine, City of God XIX
             # c. 15) runs over the PAGE: its tail (Etymolog. c. 27 ... conditio serviendi.)
             # heads p. 479's LEFT block above p. 479 n.1. Gutter 1293.
    479: 13, # bon-luc-c19-v11-14 (paras 19 tail-21). Anchors L 1-6 / R 7-13; blocks L 1-5 /
             # R 6-13 (n.6 anchors left, prints right). n.5 (Acts 1:15, Serm. 267) runs over
             # the GUTTER: its tail (Restrictio ergo verborum ... Eph. 4, 10-12.) heads the
             # right block above n.6. Gutter 1164.
    480: 13, # SHARED. para 21 (Vers. 14.) ends 480L ~0.635 (... ipsi autem spreverunt me ».);
             # para 22 *(Vers. 15.) Et factum est, ut rediret etc.* opens directly below, no
             # heading. nn.1-5 bon-luc-c19-v11-14's (all anchored 480L, para 21). nn.6-13
             # PENDING for bon-luc-c19-v15-19 (n.6 at para 22's *iudicii*; n.7 at *ibi*,
             # 480R head, prints left). Blocks L 1-7 / R 8-13. Gutter 1290.
             # Now COMPLETE: nn.6-13 bon-luc-c19-v15-19's (anchors L 6 / R 7-13: n.6 para 22
             # *iudicii*, n.7 *ibi* at 480R's head, prints left; n.13 *Psalmus*, 480R foot).
             # No runover. Gutter re-derived 1289 (band 1262-1317, island 1283-1296).
    481: 11, # bon-luc-c19-v15-19 (paras 23 tail-27). Anchors L 1-6 / R 7-11; blocks L 1-8 /
             # R 8 tail-11 (nn.7-8 anchor right, print left). n.8 (Gloss, *iussus est
             # praedicare*) runs over the GUTTER: its tail (dicare (ita etiam Beda) ... Eph. 4,
             # 3-5.) heads the right block above n.9. Gutter 1154.
    482: 14, # bon-luc-c19-v15-19 (paras 27 tail-29). Anchors L 1-6 / R 7-14; blocks L 1-6 /
             # R 7-14. No runover. Gutter 1296.
    483: 15, # SHARED. para 31 (un-versed, *Et notandum*) ends 483R ~0.33 (... hoc est
             # rebellium Iudaeorum.); para 32 *(Vers. 20.) Et tertius venit dicens etc.* opens
             # directly below, no heading. nn.1-10 bon-luc-c19-v15-19's (anchors L 1-6 /
             # R 7-10; nn.7-8 anchor right, print left). nn.11-15 PENDING for
             # bon-luc-c19-v20-28 (n.11 at para 32's *tertius*). Blocks L 1-8 / R 9-15.
             # Gutter 1154.
             # Now COMPLETE: nn.11-15 bon-luc-c19-v20-28's (all anchored 483R: n.11 para 32
             # *tertius*, n.12 *designantur*, n.13 *Glossa*, n.14 *Beda*, n.15 *Proverbiorum
             # undecimo*, 483R foot; all print right). No runover.
    484: 13, # bon-luc-c19-v20-28 (paras 32 tail-35). Anchors L 1-6 / R 7-13; blocks L 1-8 /
             # R 8 tail-13 (n.7 anchors right, prints left). n.8 (Matt. 11:29, the interlinear
             # Gloss *Quia homo austerus es*) runs over the GUTTER: its tail (Quia homo
             # austerus es, ... in Matth. 25, 24.) heads the right block above n.9. Gutter
             # 1292 (skewed: 1286 rows 0.10-0.40, 1299 rows 0.40-0.70).
    485: 15, # bon-luc-c19-v20-28 (paras 35 tail-39). Anchors L 1-7 / R 8-15; blocks L 1-6 /
             # R 7-15 (n.7 anchors left, prints right). n.15 (Augustine, II Qq. Evang. q. 46)
             # runs over the PAGE: its tail (ei datur, qui decem habebat ... bene utitur.)
             # heads p. 486's LEFT block above p. 486 n.1. Gutter 1159.
    486: 14, # bon-luc-c19-v20-28 (paras 39 tail-42). Anchors L 1-8 / R 9-14; blocks
             # L (p.485 n.15 tail) 1-7 / R 8-14 (n.8 anchors left, prints right). No runover.
             # Gutter 1271.
    487: 13, # SHARED. para 42 (Vers. 28.) ends 487L ~0.44 (... parabolam fuisse praemissam
             # ».); the t3 *Incredulitas Iudaeorum confutatur tum per facta tum per verba et
             # documenta.* stands below, then para 43. nn.1-4 bon-luc-c19-v20-28's (all
             # anchored 487L, para 42; n.4 at *Ratio supra*). nn.5-13 PENDING for
             # bon-luc-c19-v29-35 (n.5 at para 43's *Iesus*). Blocks L 1-9 head / R 9 tail-13
             # (n.9 runs over the gutter). Gutter 1139.
             # Now COMPLETE: nn.5-13 bon-luc-c19-v29-35's (anchors L 5-7 / R 8-13: n.5 para
             # 43 *Iesus*, n.6 *incredulitatem*, n.7 *vigesimo*, 487L; n.8 first *ibi*, n.9
             # second *ibi*, n.10 *gratiae*, n.11 *ad*, n.12 *Ambrosius*, n.13 *Hieronymus*,
             # 487R). n.9 runs over the GUTTER (tail *quo pro Exeunte ... infra n. 53. et 54.*
             # heads the right block). Gutter re-derived 1147 (rows 0.45-0.80: band 1119-1176).
    488: 11, # bon-luc-c19-v29-35 (paras 44 tail-46). Anchors L 1-5 / R 6-11; blocks L 1-4 /
             # R 5-11 (n.5 anchors left, prints right). n.11 (Jerome, III in Matth. 21) runs
             # over the PAGE: its tail (gis traxerat, synagoga intelligatur ... gentium
             # populus.) heads p. 489's LEFT block above p. 489 n.1. Gutter 1302.
    489: 12, # bon-luc-c19-v29-35 (paras 46 tail-48). Anchors L 1-5 / R 6-12; blocks
             # L (p.488 n.11 tail) 1-4 / R 5-12 (n.5 anchors left, prints right). No runover
             # of its own. Gutter 1153.
    490: 13, # bon-luc-c19-v29-35 (paras 48 tail-50). Anchors L 1-7 / R 8-13; blocks L 1-7 /
             # R 7 tail-13. n.7 (Petr. Comestor, Hist. schol.) runs over the GUTTER: its tail
             # (mune obsequium ... Etymolog. c. 1. n. 38.) heads the right block above n.8.
             # Gutter 1308.
    491: 15, # SHARED. para 52 (un-versed) ends 491R ~0.46 (... nec in tibiis » etc.); para 53
             # *Exeunte autem illo etc.* opens directly below, no heading. nn.1-12
             # bon-luc-c19-v29-35's (anchors L 1-7 / R 8-12). nn.13-15 PENDING for
             # bon-luc-c19-v36-40 (n.13 at para 53's *illo*, n.14 *tertio*, n.15 *ibi*, all
             # 491R). Blocks L 1-9 head / R 9 tail-15 (n.9 runs over the gutter). Gutter 1147
             # (rows 0.10-0.40: 1141; rows 0.40-0.75: 1153).
             # Now COMPLETE: nn.13-15 bon-luc-c19-v36-40's (n.13 *illo*, n.14 *tertio*, n.15
             # first *ibi*, all 491R; all three print in the right block after n.12; no
             # runover among them). Re-derived on the plate.
    492: 15, # bon-luc-c19-v36-40 (paras 54-56). Anchors L 1-8 / R 9-15; blocks L 1-7 /
             # R 8-15 (n.8 anchors left, prints right). No runover. Gutter 1299.
    493: 14, # bon-luc-c19-v36-40 (paras 56 tail-59). Anchors L 1-6 / R 7-14; blocks
             # L 1-6 head / R 6 tail-14. n.6 (Apoc. 1, 7 ... Malach. 3, 1. seq. et) runs over
             # the GUTTER: its tail (Luc. 12, 43 ... per nimiam.) heads the right block above
             # n.7. Gutter 1170.
    494: 11, # bon-luc-c19-v36-40 (paras 59 tail-62). Anchors L 1-6 / R 7-11; blocks L 1-2 /
             # R 3-11 (nn.3-6 anchor left, print right). No runover. Gutter 1291.
    495: 12, # SHARED. para 62 (un-versed) ends 495L ~0.62 (... deplorans excidium
             # Ierusalem, civitatis regalis.); the t4 *Pietatem pontificalem promissam se
             # habere, ostendit per quatuor.* stands below (~0.64), then para 63 (Vers. 41.).
             # nn.1-5 bon-luc-c19-v36-40's (all anchored 495L above the t4). nn.6-12 PENDING
             # for bon-luc-c19-v41-48 (n.6 at para 63's *secundo*, 495R). Blocks L 1-7 head /
             # R 7 tail-12 (n.7 runs over the gutter). Gutter 1152.
             # Now COMPLETE: nn.6-12 bon-luc-c19-v41-48's (n.6 *secundo*, n.7 *plorans*,
             # n.8 *Iacobi quarto*, n.9 *Psalmus*, n.10 *Ioannis undecimo*, n.11 *cantat*,
             # n.12 *Psalmus*, all 495R). Re-derived on the plate, no correction.
    496: 15, # bon-luc-c19-v41-48 (paras 64 tail-66). Anchors L 1-8 / R 9-15; blocks
             # L 1-6 head / R 6 tail-15. n.6 (interlinear Gloss, ... quae im-) runs over the
             # GUTTER: its tail (minet, et tu ... pag. 340, nota 2.) heads the right block.
             # Gutter 1295.
    497: 13, # bon-luc-c19-v41-48 (paras 66 tail-69). Anchors L 1-6 / R 7-13; blocks L 1-9 /
             # R 10-13 (nn.7-9 anchor right, print left). No runover. Gutter 1170.
    498: 12, # bon-luc-c19-v41-48 (paras 69 tail-71; the t4 *Aequitatem iudicialem ...*
             # 498L ~0.20). Anchors L 1-5 / R 6-12; blocks L 1-6 / R 7-12 (n.6 anchors right,
             # prints left). No runover. Gutter 1289 (rows 0.25-0.70).
    499: 12, # bon-luc-c19-v41-48 (paras 71 tail-73; the t4 *Auctoritatem magistralem ...*
             # 499R ~0.31). Anchors L 1-7 / R 8-12; blocks L 1-5 / R 6-12 (nn.6-7 anchor
             # left, print right). No runover. Gutter 1168.
    500: 16, # bon-luc-c19-v41-48 (paras 73 tail-75). Anchors L 1-8 / R 9-16; blocks
             # L 1-11 / R 12-16 (nn.9-11 anchor right, print left). No runover. Gutter 1287.
             # p.501: para 75 closes across the top band of BOTH columns (... vitam aeternam
             # habebunt ».) above the full-measure CAPITULUM XX.; the top band carries NO
             # anchor, so ALL of p.501's notes are bon-luc-c20-v1-9's (n.1 at para 1's
             # *documenta*). bon-luc-c19-v41-48 owns none of p.501.
    501: 11, # bon-luc-c20-v1-9 owns ALL (paras 1-3 under CAPITULUM XX. ~0.16; verified by
             # anchor, the top band (c.19 para 75) carries none). Anchors L 1-5 / R 6-11;
             # blocks L 1-8 head / R 8 tail-11; n.8 a GUTTER runover (Chrysostom, Op. imperf.).
             # Gutter 1184.
    502: 11, # bon-luc-c20-v1-9 (paras 3 tail-7). Anchors L 1-6 / R 7-11; blocks L 1-4 /
             # R 5-11 (nn.5-6 anchor left, print right). No runover. Gutter 1289.
    503: 14, # bon-luc-c20-v1-9 (paras 8-11). Anchors L 1-6 / R 7-14; blocks L 1-7 / R 8-14
             # (n.7 anchors right, prints left). No runover. Gutter 1162.
    504: 14, # SHARED: nn.1-9 bon-luc-c20-v1-9 (paras 11 tail-13), nn.10-14 bon-luc-c20-v10-18
             # (para 14 opens 504R ~0.31: n.10 *vindemiae*, n.11 *Iudaicae*, n.12 *ibi*,
             # n.13 *prophetalis*, n.14 *Glossa* (para 15); re-derived on the plate, no
             # correction). Anchors L 1-7 / R 8-14; blocks L 1-7 head / R 7 tail-14; n.7 a
             # GUTTER runover. Gutter 1278.
    505: 14, # bon-luc-c20-v10-18 (paras 15 tail-17). Anchors L 1-8 / R 9-14; blocks L 1-7 /
             # R 8-14 (n.8 anchors left, prints right). No runover. Gutter 1146.
    506: 14, # bon-luc-c20-v10-18 (paras 17 tail-19). Anchors L 1-7 / R 8-14; blocks L 1-8 head /
             # R 8 tail-14; n.8 (interlinear Gloss, Bede ... Sed sem-) a GUTTER runover.
             # Gutter 1288 (skewed: 1283 upper / 1293 lower).
    507: 15, # bon-luc-c20-v10-18 (paras 19 tail-22). Anchors L 1-7 / R 8-15; blocks L 1-7 head /
             # R 7 tail-15; n.7 a GUTTER runover (Codd. A C D G omittunt ...); n.15 (Augustine,
             # de Cons. Evang. II c.70) a PAGE runover: its tail (commemorat dicens ... hoc est
             # Absit.) heads p.508's LEFT block. Gutter 1154.
    508: 14, # bon-luc-c20-v10-18 (paras 22 tail-24). Register opens mid-sentence (p.507 n.15's
             # tail), then nn.1-4 left. Anchors L 1-7 / R 8-14; blocks L 1-4 / R 5-14 (nn.5-7
             # anchor left, print right). No runover of its own. Gutter 1298 (skewed: 1292
             # upper / 1304 lower).
    509: 12, # SHARED: nn.1-4 bon-luc-c20-v10-18 (para 24 tail, closing 509L ~0.44), nn.5-12
             # bon-luc-c20-v19-26 (para 25 *Et quaerebant principes sacerdotum* opens 509L
             # ~0.45: n.5 *pars*, n.6 *ibi* (Considerans), n.7 *illa* (hora), n.8 Prov. *nono*,
             # n.9 *istam*, n.10 Actuum *tertio*, n.11 *quarto*, n.12 *et* (traderent); re-derived,
             # no correction). Anchors L 1-7 / R 8-12; blocks L 1-9 / R 10-12. No runover.
             # Gutter 1164 (upper) / 1161 (rows 0.45-0.75).
    510: 12, # bon-luc-c20-v19-26 (paras 26 tail-30 head). Anchors L 1-7 / R 8-12; blocks
             # L 1-7 head / R 7 tail-12; n.7 (Vers. 6. -- De triplici veritate ... doctri-|nae)
             # a GUTTER runover. n.4 prints *Matth. 32, 16* (Quaracchi slip for 22, 16).
             # Gutter 1298.
    511: 14, # bon-luc-c20-v19-26 (paras 30 tail-33 head). Anchors L 1-6 / R 7-14; blocks
             # L 1-5 head / R 5 tail-14; n.5 (Ambrose IX in Luc. ... in Iacobo vel |Ioanne) a
             # GUTTER runover. n.1 prints *cfr. Matth. 20, 20* (Quaracchi slip for 22, 20).
             # Gutter 1164.
    512: 15, # SHARED: nn.1-5 bon-luc-c20-v19-26 (para 33 tail, closing 512L ~0.41 above the
             # t4 *Confutatio Sadducaeorum errantium ex ignorantia quoad duo.*), nn.6-15
             # bon-luc-c20-v27-40 (n.6 *secundo* in para 34 (Cfr. supra n. 1.), n.7 *ibi*
             # (Dixit autem ad illos), n.8 *ibi* (Et ait illis Iesus) 512L below the t4s;
             # nn.9-15 512R, paras 35-36 head; re-derived, no correction). Blocks L 1-8 /
             # R 9-15. No runover. Gutter 1302.
    513: 14, # bon-luc-c20-v27-40 (paras 36 tail-38). Anchors L 1-7 / R 8-14; blocks L 1-6
             # head / R 6 tail-14; n.6 (Vers. 51. 52. -- the corrupt-locus note ... Et post
             # congre-|garet in unum prosequitur) a GUTTER runover; n.14 (Glossa ordinaria
             # apud Lyranum ... Ibid. (etiam apud Strab.)|secundum Bedam ...) a PAGE runover,
             # completing at the HEAD of p.514's LEFT block. Gutter 1168 (band 1143-1194).
    514: 12, # bon-luc-c20-v27-40 (paras 38 tail-42 head). Anchors L 1-6 / R 7-12; blocks
             # L (513 n.14 tail) 1-4 / R 5-12. No runover of its own. Gutter 1294.
    515: 13, # bon-luc-c20-v27-40 (paras 42 tail-44). Anchors L 1-6 / R 7-13; blocks L 1-7 /
             # R 8-13. No runover. Gutter 1169 (band 1143-1195).
    516: 12, # SHARED: nn.1-8 bon-luc-c20-v27-40 (para 44 tail-46, ALL 516L: n.1 *ardenti*,
             # n.2 *octavo* (Isa. 28), n.3 *secundo* (Matth. 22), n.4 *tertio* (Act. 23), n.5
             # *confuderat*, n.6 *Glossa*, n.7 *nono* (Iob 9), n.8 *Psalmi*); para 46 closes
             # at the FOOT of 516L, the t4 *Secundo confutatur error circa mysterium
             # incarnationis, de quo tria.* heads 516R. nn.9-12 bon-luc-c20-v41-47 (all
             # 516R, para 47: n.9 *incarnationis* (Cfr. supra n. 34.), n.10 *Psalmo*, n.11
             # *primo*, n.12 *secundo*; re-derived, no correction). Blocks L 1-6 / R 7-12
             # (nn.7-8 anchor L, print R). Gutter 1292.
    517: 12, # bon-luc-c20-v41-47 (paras 48 tail-51). Anchors L 1-6 / R 7-12; blocks L 1-6 /
             # R 7-12. No runover. Gutter 1149 (band 1125-1174, 50 px, island flagged WIDE;
             # rows 0.10-0.40 give band 1125-1184, 60 px, 1154).
    518: 15, # bon-luc-c20-v41-47 (paras 51 tail-53; the 518L t4 *Informatio discipulorum
             # ad prudentiam* above para 52, the 518R t4 *Informatio ad cautelam quatuor
             # malorum* at the column's third line). Anchors L 1-9 / R 10-15; blocks L 1-6 /
             # R 7-15 (nn.7-9 anchor L, print R). No runover. Gutter 1308.
    519: 15, # bon-luc-c20-v41-47 (paras 53 tail-56). Anchors L 1-8 / R 9-15; blocks L 1-7 /
             # R 8-15 (n.8 anchors L, prints R). No runover. Gutter 1150.
    520: 11, # SHARED: nn.1-2 bon-luc-c20-v41-47 (para 56 tail, the top band of BOTH
             # columns above the full-measure CAPITULUM XXI. at ~0.24: n.1 *sexto* (Iob 36)
             # 520L, n.2 *tertio* (Matth. 23) 520R; both print in the LEFT block). nn.3-11
             # bon-luc-c21-v1-4's (Cap. XXI paras 1-2, below the capitulum: anchors L 3-7
             # (n.3 *secundo*, n.4 *pecuniae*, n.5 Nehemiae, n.6 Ezechielis, n.7 Ioannis) /
             # R 8-11; nn.5-7 anchor L and print R). Blocks L 1-4 / R 5-11. No runover.
             # Gutter 1286 (lower) / ~1285 (top band).
    521: 15, # bon-luc-c21-v1-4 (paras 2 tail-6 head). Anchors L 1-7 / R 8-15; blocks L 1-6 /
             # R 7-15 (n.7 *Gregorius* anchors L, prints R). No runover. Gutter 1171
             # (rows 0.10-0.40: band 1142-1201, 60 px, island 1168-1176).
    522: 13, # bon-luc-c21-v1-4 (paras 6 tail-8). Anchors L 1-5 / R 6-13; blocks L 1-9 head /
             # R 9 tail-13 (nn.6-9 anchor R, print L; n.9 Theophylact runs over the gutter
             # into the right block). Gutter 1288 (rows 0.10-0.40: band 1259-1318, 60 px).
    523: 12, # SHARED: nn.1-4 bon-luc-c21-v1-4 (para 8 tail, 523L above the t4 *Informatio ad
             # providentiam respectu futurorum.* at ~0.43; n.4 *Iacobi quarto*). nn.5-12
             # bon-luc-c21-v5-11's (para 9-11 head, below the t4: anchors L 5-6 (n.5 *tertio*,
             # n.6 *ibi*) / R 7-12). Blocks L 1-6 / R 7-12. No runover. Gutter 1170.
    524: 14, # bon-luc-c21-v5-11 (paras 11 tail-13). Anchors L 1-8 / R 9-14; blocks L 1-4 /
             # R 5-14 (nn.5-8 anchor L, print R). No runover. Gutter 1281 (rows 0.10-0.40:
             # band 1252-1310, 59 px, island 1277-1287).
    525: 13, # bon-luc-c21-v5-11 (paras 13 tail-15). Anchors L 1-7 / R 8-13; blocks L 1-4
             # head / R 4 tail-13 (n.4 Card. Hugo / Josephus runs over the gutter, *in Act.* |
             # *Apost. c. 29.*; nn.5-7 anchor L, print R). Gutter 1167 (band 1138-1196).
    526: 13, # bon-luc-c21-v5-11 (paras 15 tail-17). Anchors L 1-6 / R 7-13; blocks L 1-6 /
             # R 7-13 (exact). No runover. Gutter 1302 (band 1271-1333, 63 px).
    527: 12, # SHARED: n.1 bon-luc-c21-v5-11 (para 17 tail, 527L top, *Gregorius*, above
             # para 18 *Sed ante haec omnia* at ~0.16, the divisio cut). nn.2-12
             # bon-luc-c21-v12-19's: anchors L 2-6 (n.2 *perfectorum*, n.3 *ibi*, n.4 Act. 5,
             # n.5 Act. 6, n.6 *ad*) / R 7-12. Blocks L 1-8 head / R 8 tail-12 (nn.7-8 anchor R,
             # print L; n.8 Augustine Serm. 220 / Gregory runs over the gutter). Gutter 1172.
    528: 16, # bon-luc-c21-v12-19 (paras 20 tail-24). Anchors L 1-7 / R 8-16; blocks L 1-5 /
             # R 6-16 (nn.6-7 anchor L, print R). No runover. Gutter 1279 (rows 0.10-0.40:
             # band 1249-1309, 61 px, island 1277-1283).
    529: 12, # bon-luc-c21-v12-19 (paras 24 tail-26). Anchors L 1-6 / R 7-12; blocks L 1-6
             # head / R 6 tail-12 (n.6 Chrysostom on Joseph runs over the gutter, *lacessunt* |
             # *plura addit*). Gutter 1152 (band 1123-1182, 60 px, island 1148-1157).
    530: 12, # SHARED: nn.1-6 bon-luc-c21-v12-19 (para 26 tail-27, 530L above para 28 *Cum
             # autem videritis circumdari ab exercitu* at ~0.59, the divisio cut; n.6
             # *Hieronymus*). nn.7-12 bon-luc-c21-v20-24's (paras 28-30): anchors L 7 (*hic*) /
             # R 8-12 (n.8 *ibi*, n.9 Ezech. 4, n.10 *appropinquavit*, n.11 Apoc. 16, n.12
             # I Reg. 23). Blocks L 1-6 head / R 6 tail-12 (n.6 Card. Hugo / Gregory
             # runs over the gutter, c21-v12-19's). Gutter 1308 upper (band 1279-1340, 62 px);
             # lower region (rows 0.60-0.80) 1311 (band 1281-1342, 62 px, island 1310-1313).
    531: 14, # bon-luc-c21-v20-24 (paras 31 tail-35). Anchors L 1-8 / R 9-14; blocks L 1-3 /
             # R 4-14 (nn.4-8 anchor L, print R). No runover. Gutter 1134 (band 1103-1166,
             # 64 px, island 1133-1136).
    532: 11, # bon-luc-c21-v20-24 (paras 35 tail-39). Anchors L 1-6 / R 7-11; blocks L 1-7
             # head / R 7 tail-11 (n.7 Josephus / Comestor runs over the gutter, *Petr.
             # Comestor,* | *Histor. scholast.*; n.7 anchors R, prints L). Gutter 1303 (band
             # 1275-1331, 57 px, island 1298-1308, 15 windows within 5 px).
    533: 12, # SHARED: nn.1-4 bon-luc-c21-v20-24 (para 39 tail-40, 533L above para 41 *Et
             # erunt signa in sole* at ~0.43, the divisio cut; n.4 Matth. 24). nn.5-12
             # bon-luc-c21-v25-27's (paras 41-42): anchors L 5-7 (n.5 *quarto*, n.6 *ibi*, n.7
             # Gen. 1) / R 8-12 (n.8 *Psalmi*, n.9 Gen. 1, n.10 *Philosophus*, n.11 Ios. 10,
             # n.12 Isai. 38). Blocks L 1-10 head / R 10 tail-12 (n.10 Aristotle / Albert runs
             # over the gutter, *super flammam* | *alterius*; nn.8-10 anchor R, print L).
             # Gutter upper 1163 (band 1134-1192); lower region (rows 0.45-0.75) 1161 (band
             # 1130-1192, 63 px, island 1159-1164).
    534: 13, # bon-luc-c21-v25-27 (paras 42 tail-45). Anchors L 1-6 / R 7-13; blocks L 1-6 /
             # R 7-13. No runover. Gutter 1269 (band 1240-1299, 60 px, island 1266-1273).
    535: 13, # bon-luc-c21-v25-27 (paras 45 tail-47). Anchors L 1-6 / R 7-13; blocks L 1-4 /
             # R 5-13 (nn.5-6 anchor L, print R). No runover. Gutter 1165 (rows 0.30-0.60:
             # band 1137-1194, 58 px, island 1160-1171).
    536: 15, # SHARED: nn.1-4 bon-luc-c21-v25-27 (para 47 tail, 536L above para 48 *His autem
             # fieri incipientibus* at ~0.37, the divisio cut; n.4 Apoc. 21). nn.5-15
             # bon-luc-c21-v28-38's (paras 48-50): anchors L 5-8 (n.5 *secundo*, n.6 *Gregorius*,
             # n.7 *octavo* (Luc. 18), n.8 *octavo* (Rom. 8)) / R 9-15 (n.9 *duodecimo* (Rom.
             # 12) ... n.15 *tertio* (Matth. 3)). Blocks L 1-7 / R 8-15 (n.8 anchors L, prints
             # R). No runover. Gutter 1301 (rows 0.12-0.30 and 0.38-0.75 agree: band 1270-1332).
    537: 13, # bon-luc-c21-v28-38 (paras 50 tail-54). Anchors L 1-7 / R 8-13; blocks L 1-8 /
             # R 9-13 (n.8 anchors R, prints L). No runover. Gutter 1165 (rows 0.30-0.60: band
             # 1136-1195, 60 px, island 1161-1170; the 0.10-0.75 window's 15 px island WIDE).
    538: 16, # bon-luc-c21-v28-38 (paras 54 tail-57). Anchors L 1-11 / R 12-16; blocks L 1-10
             # head / R 10 tail-16 (n.10 Exod. 12 runs over the gutter, *id est* | *transitus
             # Domini*; n.11 anchors L, prints R). Gutter 1301 (band 1270-1332, 63 px).
    539: 15, # bon-luc-c21-v28-38 (paras 57 tail-60). Anchors L 1-8 / R 9-15; blocks L 1-10
             # head / R 10 tail-15 (n.10 Theophylact runs over the gutter, *Opor-* | *tet*;
             # nn.9-10 anchor R, print L). Gutter 1150 (rows 0.30-0.60: band 1119-1181, 63 px).
    540: 10, # THE p.540 GATE (Pars II closes). n.1 bon-luc-c21-v28-38's (para 60 tail,
             # *accelerare*, 540L top band, para 60 ends ~0.13). nn.2-10 bon-luc-c22-v1-13's
             # (PENDING cleared; anchors re-derived on crops: L 2 *hostia*, 3 *capitulo*, 4 *ibi*,
             # 5 *improbitatem* / R 6 *est* (*transitus est*), 7 *sexto*, 8 *duodecimo*,
             # 9 *septimo*, 10 *octavo*). Blocks L 1-6 head / R 6 tail-10 (n.6 Bede anchors R,
             # prints L, runs over the gutter). Gutter below CAPITULUM XXII. 1283 (rows 0.25-0.75:
             # band 1256-1310, 55 px, inked-rule island 1277-1288); top band 1275.
    541: 14, # bon-luc-c22-v1-13 (paras 3 tail-6). Anchors L 1-8 / R 9-14 = blocks. n.14 (Gen.
             # 37:28, Sixtine corrections / Bede / Ambrose) runs over the PAGE: it breaks at the
             # foot of the right block (*invenimus emptum*) and completes at the head of p.542's
             # LEFT block (*Ioseph, quia non omnibus ...*). Gutter 1173 (rows 0.10-0.70, 60 px).
    542: 14, # bon-luc-c22-v1-13 (paras 6 tail-10; the 542L t3 above para 8). p.542's left block
             # OPENS with p.541 n.14's tail; then nn.1-6. Anchors L 1-6 / R 7-14 = blocks. No
             # gutter runover. Gutter 1299 (rows 0.10-0.70, band 1269-1330, 62 px).
    543: 14, # bon-luc-c22-v1-13 (paras 10 tail-15). Anchors L 1-8 / R 9-14; blocks L 1-9 head /
             # R 9 tail-14 (n.9 anchors R, prints L, runs over the gutter: *Inferius pro Requirit
             # autem secretum ...*). Gutter 1160 upper (rows 0.10-0.40) / 1149 lower (0.40-0.70):
             # a 11 px walk, read with overlapping column crops.
    544: 17, # bon-luc-c22-v1-13 owns nn.1-14 (paras 15 tail-18; para 18 closes 544R ~0.47);
             # nn.15-17 bon-luc-c22-v14-23's (para 19 *Et cum facta esset hora* at 544R ~0.48, no
             # heading: n.15 *altaris*, n.16 *ibi* (*Et accepto pane*), n.17 *figurativi*).
             # Anchors L 1-8 / R 9-17; blocks L 1-8 head / R 8 tail-17 (n.8 runs over the gutter).
             # Gutter 1279 (rows 0.10-0.40, band 1248-1310, 63 px). nn.15-17 PENDING cleared by
             # bon-luc-c22-v14-23 (all three in 544R, printed in the R block); lower region (para 19)
             # gutter 1281 (rows 0.45-0.75, band 1251-1311, 61 px).
    545: 14, # bon-luc-c22-v14-23 (paras 20-24). Anchors L 1-7 / R 8-14; blocks L 1-8 head / R 8
             # tail-14 (n.8, I Cor. 13:10 + Heb. 10, anchors R, prints L, runs over the gutter).
             # Gutter 1170 (rows 0.10-0.70, band 1139-1201, 63 px).
    546: 14, # bon-luc-c22-v14-23 (paras 24 tail-26). Anchors L 1-7 / R 8-14 = blocks. Gutter 1270
             # (rows 0.10-0.40, band 1241-1300, 60 px; the 0.10-0.70 window's island flagged WIDE).
    547: 16, # bon-luc-c22-v14-23 (paras 26 tail-29). Anchors L 1-8 / R 9-16; blocks L 1-5 /
             # R 6-16 (nn.6-8 anchor L, print R; no runover). Gutter 1174 (rows 0.10-0.70, 63 px).
    548: 15, # bon-luc-c22-v14-23 (paras 29 tail-30). Anchors L 1-7 / R 8-15; blocks L 1-10 head /
             # R 10 tail-15 (nn.8-9 anchor R, print L; n.10, Augustine Ep. 43, anchors R, prints L,
             # runs over the gutter). Gutter 1298 (rows 0.40-0.70, band 1269-1327, 59 px).
    549: 12, # bon-luc-c22-v14-23 owns nn.1-11 (paras 31-33; para 33 closes 549R ~0.52); n.12
             # bon-luc-c22-v24-38's (the 549R t3 *Tertio, de provida eruditione discipulorum
             # dicuntur duo.* at ~0.53, para 34 below it: n.12 *tertio*, PENDING). Anchors
             # L 1-7 / R 8-12 = blocks. Gutter 1169 (rows 0.10-0.70, band 1138-1200, 63 px).
             # n.12 PENDING cleared by bon-luc-c22-v24-38 (anchor 549R *tertio* in para 34's
             # dividing sentence, printed last in the R block).
    550: 11, # bon-luc-c22-v24-38 (paras 34 tail-37). Anchors L 1-5 / R 6-11; blocks L 1-6 / R 7-11
             # (n.6, Judith 1 + the interlinear Gloss, anchors R, prints L; no runover).
             # Gutter 1301 (rows 0.10-0.70, band 1274-1329, 56 px, island 1294-1307).
    551: 11, # bon-luc-c22-v24-38 (paras 37 tail-40). Anchors L 1-5 / R 6-11; blocks L 1-6 head /
             # R 6 tail-11 (n.6, Prov. 17 / Eccli. [chapter wanting] + the Gloss, anchors R, prints
             # L, runs over the gutter). Gutter 1164 (rows 0.10-0.70, band 1134-1195, 62 px).
    552: 16, # bon-luc-c22-v24-38 (paras 40 tail-43). Anchors L 1-9 / R 10-16; blocks L 1-10 head /
             # R 10 tail-16 (n.10, the Gloss on Luke 22:31, anchors R, prints L, runs over the
             # gutter; n.3 set on n.2's last line). Gutter 1286 (rows 0.10-0.70, band 1256-1317).
    553: 15, # bon-luc-c22-v24-38 (paras 43 tail-47). Anchors L 1-7 / R 8-15; blocks L 1-7 head /
             # R 7 tail-15 (n.7, Augustine Serm. 137 / 79 app., runs over the gutter).
             # Gutter 1155 (rows 0.10-0.70, band 1128-1183, 56 px, island 1150-1161).
    554: 16, # bon-luc-c22-v24-38 (paras 47 tail-48). Anchors L 1-9 / R 10-16; blocks L 1-8 / R 9-16
             # (n.9, the Gloss on Luke 22:35, anchors L, prints R). n.16 (Ambrose X n.54) breaks
             # at the foot of the R block and completes at the HEAD of p.555's LEFT block (page
             # runover). Gutter 1310 (rows 0.10-0.70, band 1283-1338, 56 px, island 1305-1316).
    555: 12, # bon-luc-c22-v24-38 owns nn.1-8 (paras 49-50; para 50 closes 555R ~0.20); nn.9-12
             # bon-luc-c22-v39-46's (the 555R t3 *Quarto, de devota supplicatione Christi ad
             # Deum.* at ~0.22, para 51 below it: n.9 *Deum*, n.10 *Matthaei sexto*, n.11
             # *Matthaei decimo quarto*, n.12 *Hieronymus*; all anchor R, print R; n.12 re-read at
             # 2x: *… Vat. et non reconciliamur (!)*). L block opens with p.554
             # n.16's tail; anchors L 1-7 / R 8-12; blocks L 1-6 head / R 6 tail-12 (n.6 runs over
             # the gutter; n.7 anchors L, prints R). Gutter 1172 (rows 0.10-0.70, band 1143-1201).
    556: 15, # bon-luc-c22-v39-46 (paras 51 tail-54). Anchors L 1-8 / R 9-15; blocks L 1-9 / R 10-15
             # (n.9, Judith 9 + Eph. 3, anchors R, prints L). n.15 (III Sent. d.17 a.2 q.3, the
             # *advocatus* passage) breaks at the foot of the R block and completes at the HEAD of
             # p.557's LEFT block (page runover). Gutter 1299 (rows 0.10-0.70, band 1270-1329).
    557: 10, # bon-luc-c22-v39-46 (paras 54 tail-56). L block opens with p.556 n.15's tail; anchors
             # L 1-5 / R 6-10; blocks L 1-3 head / R 3 tail-10 (n.3, Bede in the Gloss, runs over
             # the gutter; nn.4-5 anchor L, print R; n.6 on n.5's last line). Gutter 1156.
    558: 13, # bon-luc-c22-v39-46 owns nn.1-10 (paras 56 tail-58; para 58 closes 558R ~0.38); nn.11-13
             # bon-luc-c22-v47-71's (the italic t2 *Secundo, de passione quoad sex concomitantia.*
             # at ~0.40, para 59 below it: n.11 *secundo*, n.12 *ibi* (Et viri), n.13 *capitulo
             # vigesimo tertio*; now OURS, re-derived on the plate). Anchors L 1-6 / R 7-13; blocks
             # L 1-6 head / R 6 tail-13 (n.6 runs over the gutter). Gutter 1308 (rows 0.05-0.38,
             # above the t2); 1305 below it (rows 0.42-0.80, band 1275-1335).
    559: 12, # bon-luc-c22-v47-71 (para 59 tail-63; the 559L t3 *De comprehensione Christi dicuntur
             # duo.* and t4 *De modo comprehensionis quatuor.*). n.5 (Gloss/Ambrose) runs over the
             # gutter L->R. Gutter 1158.
    560: 13, # bon-luc-c22-v47-71 (paras 63 tail-66). n.5 (Theophylact) runs over the gutter.
             # Gutter 1300.
    561: 12, # bon-luc-c22-v47-71 (paras 66 tail-70; the 561L t4 *Secundo, de negatione Petri
             # tanguntur quatuor.* above para 67). n.6 runs over the gutter. Gutter 1166.
    562: 15, # bon-luc-c22-v47-71 (paras 70 tail-74). n.8 (Augustine, de Consensu) runs over the
             # gutter. Gutter 1286.
    563: 17, # bon-luc-c22-v47-71 (paras 74 tail-77; the 563L t3 *De illusione Christi dicuntur duo.*
             # above para 75). n.12 (ps.-Jerome on Mark) runs over the gutter. Gutter 1164.
    564: 15, # bon-luc-c22-v47-71 (paras 77 tail-83). No runover. Gutter 1305.
    565: 14, # bon-luc-c22-v47-71 owns nn.1-12 (paras 83 tail-84; para 84 closes 565R ~0.57, n.11
             # *quinquagesimo tertio*, n.12 *secundi Regum sexto* in its text); nn.13-14 are
             # bon-luc-c23-v1-12's (CAPITULUM XXIII full measure ~0.585; t3 *De accusatione Christi
             # dicuntur duo.* 565L; para 1: n.13 *ter-|tio* 565R *Cfr. supra c. 22. n. 59.*, n.14
             # *Galilaeae* 565R *Vide supra c. 17, 11 ...*; re-derived on the plate at
             # bon-luc-c23-v1-12, PENDING cleared). Blocks L 1-9 / R 10-14.
             # Gutter 1183 (rows 0.10-0.50); 1186 below CAPITULUM XXIII (rows 0.62-0.80).
    566: 14, # bon-luc-c23-v1-12 (paras 1 tail-5 head). n.7 (Card. Hugo ... Luc. 20, 25) runs over
             # the gutter L->R. Blocks L 1-7 / R 7-14. Gutter 1283.
    567: 16, # bon-luc-c23-v1-12 (paras 5 tail-9; para 8 the divisio coram Herode, no heading).
             # No runover. Blocks L 1-9 / R 10-16. Gutter 1175.
    568: 16, # bon-luc-c23-v1-12 (paras 9 tail-12). No runover (n.2 set on n.1's last line).
             # Blocks L 1-7 / R 8-16. Gutter 1275.
    569: 13, # bon-luc-c23-v1-12 owns nn.1-9 (paras 12 tail-15; para 15 closes 569R ~0.27 above
             # the t3 *De Christi condemnatione dicuntur duo.*); nn.10-13 are bon-luc-c23-v13-31's
             # (para 16: n.10 *quarto*, n.11 *ibi* Vers. 26; n.12 at *iudice* in the divisio under
             # the t4, NOT *distortam* as the hand-off had it; n.13 *plebis*; re-derived on the plate
             # at bon-luc-c23-v13-31, PENDING cleared). Blocks L 1-6 / R 7-13. Gutter 1154 (rows
             # 0.08-0.26, above the t3); 1149 below it (rows 0.30-0.62, band 1119-1180).
    570: 12, # bon-luc-c23-v13-31 (paras 17 tail-23). n.6 (interlinearis ... crucifigit mysterio)
             # runs over the gutter L->R. Blocks L 1-6 / R 6-12; anchors L 1-6 / R 7-12.
             # Gutter 1293 (rows 0.10-0.40).
    571: 15, # bon-luc-c23-v13-31 (paras 24-27 head). No runover. Blocks L 1-7 / R 8-15; anchors
             # L 1-8 / R 9-15 (n.8 prints R, anchors L). Gutter 1159.
    572: 15, # bon-luc-c23-v13-31 (paras 27 tail-30; t4 *Deductio Christi ad crucifigendum* 572L
             # ~0.59 above para 30). n.9 (ordinaria ... Comment. in Ioan. c. 19. n. 40) runs over
             # the gutter L->R. Blocks L 1-9 / R 9-15; anchors L 1-6 / R 7-15. Gutter 1277.
    573: 16, # bon-luc-c23-v13-31 (paras 30 tail-33 head). No runover. Blocks L 1-7 / R 8-16;
             # anchors L 1-9 / R 10-16 (nn.8-9 print R, anchor L). Gutter 1149.
    574: 16, # bon-luc-c23-v13-31 (paras 33 tail-36). No runover. Blocks L 1-10 / R 11-16;
             # anchors L 1-7 / R 8-16 (nn.8-10 print L, anchor R). Gutter 1295. p.575: para 36's
             # last two lines head 575L above the t3 *De crucifixione Christi dicuntur duo.*, no
             # anchor in them; all of p.575's notes are bon-luc-c23-v32-43's.
    575: 11, # bon-luc-c23-v32-43 (paras 37-39 head; t3 *De crucifixione Christi dicuntur duo.*
             # 575L top; n.1 *quinto loco*). n.11 (Comestor ... Ambros. X. in Luc. n. 114 ... non
             # constat) runs over the PAGE 575R -> head of 576L. Right block opens n.10. Gutter 1151.
    576: 15, # bon-luc-c23-v32-43 (paras 39 tail-41 head). n.3 (Beda ... vexilla martyrii) runs over
             # the gutter L->R. Gutter 1310.
    577: 15, # bon-luc-c23-v32-43 (paras 41 tail-43 head). n.10 (ordinaria ... in Ioan. c. 19. n. 35.
             # seq. et 43.) runs over the gutter L->R. Gutter 1135.
    578: 15, # bon-luc-c23-v32-43 (paras 43 tail-45 head). n.7 (ori eius ... myrrhatum vinum) runs
             # over the gutter L->R. Right block opens on n.7's tail, then n.8. Gutter 1326.
    579: 14, # bon-luc-c23-v32-43 (paras 45 tail-49 head). n.8 (ordinaria ... supra pag. 253, nota 1)
             # runs over the gutter L->R. Blocks L 1-8 / R (8) 9-14. Gutter 1141.
    580: 14, # bon-luc-c23-v32-43 (paras 49 tail-52). No runover. Blocks L 1-8 / R 9-14; anchors
             # L 1-7 / R 8-14. Gutter 1325. p.581: para 52's last two lines head 581L above the t3
             # *De Christi morte et tumulatione dicuntur duo.*, no anchor in them; all of p.581's
             # notes are bon-luc-c23-v44-56's (n.1 at para 53 *tumulationem*).
    581: 13, # bon-luc-c23-v44-56 (paras 53-56 head; t3 *De Christi morte et tumulatione dicuntur
             # duo.* 581L top; n.1 *tumulationem*). n.3 *Vers. 14* = John 19:14 (anchor para 54
             # *Ioannis decimo nono*), not v. 44. Blocks L 1-9 / R 10-13; anchors L 1-7 / R 8-13.
             # No runover. Gutter 1152 (rows 0.20-0.70, below the t3).
    582: 10, # bon-luc-c23-v44-56 (paras 56 tail-59 head). n.7 (Beda III. in Marc. ... sequitur
             # Hieron.) runs over the gutter L->R. Blocks L 1-7 / R (7) 8-10; anchors L 1-5 /
             # R 6-10. Gutter 1300.
    583: 14, # bon-luc-c23-v44-56 (paras 59 tail-62). Blocks L 1-10 / R 11-14; anchors L 1-7 /
             # R 8-14. No runover. Gutter 1153.
    584: 17, # bon-luc-c23-v44-56 (paras 63-65 head). Blocks L 1-10 / R 11-17; anchors L 1-7 /
             # R 8-17. No runover. Gutter 1290.
    585: 13, # bon-luc-c23-v44-56 (paras 65 tail-69 head). Blocks L 1-5 / R 6-13 = anchors.
             # No runover. Gutter 1160.
    586: 13, # bon-luc-c23-v44-56 (paras 69 tail-72 head). Blocks L 1-5 / R 6-13; anchors L 1-7
             # / R 8-13 (nn.6-7 print R, anchor L). No runover. Gutter 1276.
    587: 12, # bon-luc-c23-v44-56 owns nn.1-4 (para 72's tail across the top band of both
             # columns: n.1 *iudicii*, n.2 *septimo* 587L; n.3 *misericordiae*, n.4 *ultimo*
             # 587R), above the full-measure CAPITULUM XXIV.; nn.5-12 are bon-luc-c24-v1-12's
             # (PENDING cleared by bon-luc-c24-v1-12, the total re-derived on the plate: 12).
             # Blocks L 1-9 / R (9) 10-12; ours anchor L 5-7 / R 8-12 (nn.8-9 print L, anchor R:
             # para 2 *paraverant*, *tertio*). n.9 (Vers. 6. et 8. Theophylact. ...) runs over the
             # gutter L->R. Gutter 1168 (rows 0.30-0.70, below CAPITULUM XXIV.).
    588: 17, # bon-luc-c24-v1-12 (paras 3 tail-6). Blocks L 1-11 / R (11) 12-17; anchors L 1-8 /
             # R 9-17 (nn.9-11 print L, anchor R). n.11 (Exod. ... Beda, VI. in Luc.) runs over
             # the gutter L->R. Gutter 1298.
    589: 13, # bon-luc-c24-v1-12 (paras 6 tail-10). Blocks L 1-6 / R 7-13 = anchors. No runover.
             # Gutter 1183.
    590: 14, # bon-luc-c24-v1-12 (paras 10 tail-14 head). Blocks L 1-8 / R (8) 9-14; anchors L 1-7
             # / R 8-14 (n.8 prints L, anchors R). n.8 (Beda, VI. in Luc. 24, 10) runs over the
             # gutter L->R. Gutter 1286.
    591: 11, # bon-luc-c24-v1-12 owns nn.1-7 (paras 14 tail-16; n.7 *Psalmus* 591R above the italic
             # t2 Secundo, de apparitione resurgentis); nn.8-11 are bon-luc-c24-v13-32's (PENDING
             # cleared by bon-luc-c24-v13-32, the total re-derived on the plate: 11; n.8 *resurgentis*
             # para 17, n.11 *Beda* para 18). Blocks L 1-4 / R 5-11; anchors L 1-6 / R 7-11 (nn.5-6
             # print R, anchor L). Gutter 1164.
    592: 13, # bon-luc-c24-v13-32 (paras 18 tail-21 head). Blocks L 1-5 / R 6-13; anchors L 1-7 /
             # R 8-13 (nn.6-7 print R, anchor L). No runover. Gutter 1291.
    593: 13, # bon-luc-c24-v13-32 (paras 21 tail-23). Blocks L 1-8 / R (8) 9-13; anchors L 1-6 /
             # R 7-13 (nn.7-8 print L, anchor R). n.8 (Gregor., Praefat. Moral. ... Theophylact.)
             # runs over the gutter L->R. Gutter 1157.
    594: 11, # bon-luc-c24-v13-32 (paras 24-31 head). Blocks L 1-9 / R (9) 10-11; anchors L 1-6 /
             # R 7-11 (nn.7-9 print L, anchor R). n.9 (Hieron. ... Radulph. Ardens ...) runs over
             # the gutter L->R. Gutter 1284.
    595: 12, # bon-luc-c24-v13-32 (paras 31 tail-34 head). Blocks L 1-7 / R 8-12; anchors L 1-5 /
             # R 6-12 (nn.6-7 print L, anchor R). n.12 (Gen. 9, 21 ... Isidor.) runs over the page
             # into the head of 596's left block. Gutter 1178.
    596: 14, # bon-luc-c24-v13-32 (paras 34 tail-37 head). Blocks L (595 n.12) 1-6 / R 7-14 =
             # anchors. No runover of its own. Gutter 1291 upper / 1310 lower (skew; 1300 used).
    597: 13, # bon-luc-c24-v13-32 (paras 37 tail-41 head). Blocks L 1-7 / R (7) 8-13; anchors L 1-6
             # / R 7-13 (n.7 prints L, anchors R). n.7 (Prov. 9 ... August., Serm. 239) runs over
             # the gutter L->R. Gutter 1172.
    598: 16, # bon-luc-c24-v13-32 owns nn.1-2 (para 41's tail, 598L top: n.1 *ardens*, n.2
             # *decimo octavo*), above the italic t2 Tertio, de certitudine apparitionis; nn.3-16 are
             # bon-luc-c24-v33-43's (n.3 *parte* para 42; re-derived at 0.85-1.0x, every digit and
             # the total). Blocks L 1-8 / R 9-16 = anchors (n.5 set at the right of n.4's last line).
             # Gutter 1298 (rows 0.05-0.40) / 1302 (rows 0.30-0.70).
    599: 14, # bon-luc-c24-v33-43 (paras 46 tail-50). Blocks L 1-9 head / R (9) 10-14; anchors L 1-8
             # / R 9-14 (n.9 prints L, anchors R). n.9 (August., III. de Consensu c. 25. n. 74) runs
             # over the gutter L->R. n.4 set at the right of n.3's last line. Gutter 1173.
    600: 16, # bon-luc-c24-v33-43 (paras 50 tail-55). Blocks L 1-10 head / R (10) 11-16; anchors
             # L 1-8 / R 9-16 (nn.9-10 print L, anchor R). n.10 (August., Epist. 102 ad Deogratias)
             # runs over the gutter L->R. n.5 set at the right of n.4's last line. Gutter 1277.
    601: 12, # SHARED: bon-luc-c24-v33-43 owns n.1 (para 55's tail, 601L top: *Sapientiae decimo
             # sexto*); para 56 (Vers. 44.) opens 601L ~0.14, nn.2-12 are bon-luc-c24-v44-53's
             # (PENDING cleared: re-derived at 0.8-0.85x, every digit and the total 12 confirmed;
             # n.2 *firmamentum* para 56). Blocks L 1-7 / R 8-12; anchors L 1-6 / R 7-12 (n.7
             # prints L, anchors R, para 57 *Glossa*). Gutter 1166 (rows 0.20-0.70).
    602: 16, # bon-luc-c24-v44-53 (paras 59 tail-62 head; the italic t2 *Quarto, de divulgatione
             # iam cognitae veritatis.* at 602L ~0.38). Blocks L 1-7 / R 8-16; anchors L 1-8 / R
             # 9-16 (n.8 prints R, anchors L, para 60 *Actuum vigesimo tertio*). n.9 set at the right
             # of n.8's last line. Gutter 1285 (rows 0.10-0.35) / 1296 (rows 0.42-0.75).
    603: 14, # bon-luc-c24-v44-53 (paras 62 tail-65 head). Blocks L 1-10 head / R (10) 11-14;
             # anchors L 1-7 / R 8-14 (nn.8-10 print L, anchor R). n.10 (III Reg. 18, 44 ... Gregor.
             # homil. 29) runs over the gutter L->R. Gutter 1166 (rows 0.20-0.70).
    604: 7,  # bon-luc-c24-v44-53 (paras 65 tail-66; THE WORK CLOSE: para 66 ends 604R ~0.39 on
             # *... in saecula saeculorum. Amen.*, no colophon; p.605 = the Appendix half-title).
             # Blocks L 1-3 / R 4-7; anchors L 1-4 / R 5-7 (n.4 prints R, anchors L, para 66
             # *Psalmi*). Gutter 1304 (rows 0.05-0.38) / 1306 (register).
    # APPENDIX, work 1: Expositio Threnorum Ieremiae Prophetae (pp. 607-651; rulings 160-171,
    # manual-review/appendix-threni-pilot-scouting.md; ruling 165's table is the manifest).
    607: 9,  # bon-thren-prooem (paras 1-3; displays EXPOSITIO THRENORUM IEREMIAE PROPHETAE. + PROOEMIUM.
             # UNANCHORED). Blocks L 1-4 / R 5-9; anchors L 1-4 / R 5-9. Gutter 1159 (rows 0.30-0.75) /
             # 1164 (register).
    608: 12, # bon-thren-prooem (paras 3 tail-7). Blocks L 1-7 / R 8-12; anchors L 1-6 / R 7-12 (n.7 prints L,
             # anchors R, para 5 *Isaias*). Gutter 1308.
    609: 17, # bon-thren-prooem (paras 7 tail-14). Blocks L 1-9 / R 10-17; anchors L 1-8 / R 9-17 (n.9 prints L,
             # anchors R, para 10 *Glossulis*). Gutter 1168 (body and register).
    610: 7,  # SHARED: bon-thren-prooem owns nn.1-4 (paras 14 tail-16; para 16 ends ~0.33 above the full-measure
             # INCIPIT EXPOSITIO THRENORUM. + Capitulum I.); nn.5-7 are bon-thren-c1-v1-7's (Cap. I para 1
             # *captivationem*, para 2 *Aleph*, *Isaias*; n.5 prints at the foot of the LEFT block, anchors R).
             # Blocks L 1-5 / R 6-7. Gutter 1296 (rows 0.10-0.30) / 1301 (rows 0.50-0.75, below the
             # INCIPIT stack) / 1303 (register).
    611: 12, # bon-thren-c1-v1-7 (paras 2 tail-6). Blocks L 1-6 / R 7-12 (n.6 runs over the gutter);
             # anchors L 1-6 / R 7-12. Gutter 1153 (rows 0.10-0.70) / 1161 (register).
    612: 10, # bon-thren-c1-v1-7 (paras 7-11). Blocks L 1-6 / R 7-10; anchors L 1-3 / R 4-10 (nn.4-6
             # print L, anchor R). Gutter 1294 / 1296 (register).
    613: 13, # bon-thren-c1-v1-7 (paras 11 tail-16). Blocks L 1-6 / R 7-13 (n.6 runs over the gutter);
             # anchors L 1-5 / R 6-13 (n.6 prints L, anchors R). Gutter 1165 (body and register).
    614: 14, # bon-thren-c1-v1-7 (paras 16 tail-20). Blocks L 1-7 / R 8-14; anchors L 1-7 / R 8-14.
             # n.9 cites *supra pag. 614, notam 9* (so printed: the locus is p.613 n.9). Gutter 1297 / 1302.
    615: 11, # bon-thren-c1-v1-7 (paras 20 tail-24). Blocks L 1-6 / R 7-11 (n.6 runs over the gutter);
             # anchors L 1-6 / R 7-11. Gutter 1158 / 1151 (register).
    616: 11, # SHARED: bon-thren-c1-v1-7 owns nn.1-7 (paras 24 tail-25; para 25 ends 616R ~0.11 above
             # `26. (Vers. 8.). HETH.`); nn.8-11 are bon-thren-c1-v8-11's (paras 27-28, all anchored
             # and printed R: *Ieremias*, *praevaricaverunt*, *Glossa*, *Heli*). PENDING cleared.
             # Blocks L 1-5 / R 6-11; c1-v1-7's anchors all L (nn.6-7 print R, anchor L). Gutter 1300 / 1309.
    617: 12, # bon-thren-c1-v8-11 (paras 28 tail-33). Blocks L 1-7 / R 8-12; anchors L 1-6 / R 7-12
             # (n.7 *Nahum* para 31 prints L, anchors R). n.2 cites *Ps. 82, 15* (so printed: 82:17).
             # Gutter 1183 (rows 0.10-0.70; band 1159-1207).
    618: 13, # bon-thren-c1-v8-11 (paras 33 tail-37). Blocks L 1-7 / R 8-13; anchors L 1-6 / R 7-13
             # (n.7 *Deuteronomium* para 35 prints L, anchors R). Gutter 1291 (rows 0.10-0.70).
    619: 12, # SHARED: bon-thren-c1-v8-11 owns nn.1-2 (para 37 tail, ends 619L ~0.29 above
             # `38. (Vers. 12.). LAMED.`; anchors and blocks L); nn.3-12 are bon-thren-c1-v12-22's
             # (paras 38-40; n.3 *multiplicis* para 38). PENDING cleared. Blocks L 1-6 / R 7-12;
             # anchors L 1-6 / R 7-12. n.7 cites *Cap. 6, 5. 6.* (so printed: Isa. 5:5-6).
             # Gutter 1174 (rows 0.10-0.70).
    620: 13, # bon-thren-c1-v12-22 (paras 40 tail-42). Blocks L 1-6 / R 7-13; anchors L 1-7 / R 8-13
             # (n.7 *quo* para 41 prints R, anchors L). Gutter 1281 (rows 0.10-0.70; band 1254-1309).
    621: 14, # bon-thren-c1-v12-22 (paras 42 tail-46). Blocks L 1-8 / R 9-14; anchors L 1-5 / R 6-14
             # (nn.6-8 print L, anchor R). Gutter 1152 (rows 0.10-0.70; band 1123-1181).
    622: 14, # bon-thren-c1-v12-22 (paras 46 tail-50). Blocks L 1-6 / R 7-14 (n.6 runs over the gutter);
             # anchors L 1-6 / R 7-14. Gutter 1300 (rows 0.10-0.70; band 1272-1329).
    623: 12, # bon-thren-c1-v12-22 (paras 50 tail-54). Blocks L 1-8 / R 9-12 (n.8 runs over the gutter);
             # anchors L 1-6 / R 7-12 (nn.7-8 print L, anchor R). Gutter 1164 (band 1138-1191).
    624: 12, # bon-thren-c1-v12-22 (paras 54 tail-58). Blocks L 1-6 / R 7-12 (n.6 runs over the gutter);
             # anchors L 1-6 / R 7-12. n.2 cites *Psalm. 30, 19* (so printed: 30:10). n.9 carries the
             # Corrigenda addendum (t. VII p. 858, ruling 169). Gutter 1312 (band 1283-1341).
    625: 9,  # SHARED: bon-thren-c1-v12-22 owns nn.1-4 (paras 58 tail-60; para 60 ends 625R ~0.37 above
             # `Capitulum II.` at ~0.39; anchors L 1-2 / R 3-4, all print L); nn.5-9 are bon-thren-c2-v1-10's
             # (Cap. II paras 1-2; n.5 the `Monitum ad lectores.`, anchored *obtexit*, opens at the foot of
             # the LEFT block and runs over the gutter into the RIGHT; nn.6-9 R). PENDING cleared.
             # Gutter 1183 (rows 0.05-0.36) / 1180 (rows 0.40-0.75, below the heading; band 1151-1209).
    626: 6,  # bon-thren-c2-v1-10 (paras 2 tail-4). Blocks L 1-2 / R 3-6; anchors L 1-3 / R 4-6
             # (n.3 *Glossam* para 3 prints R, anchors L). Gutter 1278 (rows 0.10-0.70; band 1251-1305).
    627: 7,  # bon-thren-c2-v1-10 (paras 4 tail-10). Blocks L 1-3 / R 4-7; anchors L 1-3 / R 4-7.
             # Gutter 1174 (band 1149-1200).
    628: 8,  # bon-thren-c2-v1-10 (paras 10 tail-14). Blocks L 1-5 / R 6-8; anchors L 1-4 / R 5-8
             # (n.5 *Levitico* para 12 prints L, anchors R). Gutter 1291 (band 1264-1319).
    629: 7,  # bon-thren-c2-v1-10 (paras 14 tail-17). Blocks L 1-5 / R 6-7; anchors L 1-4 / R 5-7
             # (n.5 *Osee* para 15 prints L, anchors R). Gutter 1171 (band 1145-1198).
    630: 7,  # bon-thren-c2-v1-10 (paras 17 tail-20). Blocks L 1-3 / R 4-7; anchors L 1-4 / R 5-7
             # (n.4 *infra* para 18 prints R, anchors L). Gutter 1280 (band 1256-1304).
    631: 10, # SHARED: bon-thren-c2-v1-10 owns nn.1-6 (paras 20 tail-21; para 21 ends 631R ~0.08 above
             # `22. (Vers. 11.). CAPH.`; all anchored and printed L); nn.7-10 are bon-thren-c2-v11-22's
             # (n.7 *Iob* para 22 prints L, anchors R; nn.8-10 R). PENDING cleared by
             # bon-thren-c2-v11-22 (paras 22-23; all four re-derived on the plate, n.7 *Iob* 631R,
             # n.8 *Psalmus*, n.9 *Matthaeus*, n.10 *Isaias*). Gutter 1176 (rows 0.05-0.75; band 1154-1198).
    632: 9,  # bon-thren-c2-v11-22 (paras 24-27). Blocks L 1-3 / R 4-9; anchors L 1-6 / R 7-9
             # (nn.4-6 *Matthaeus*, *adhortantur*, *Ioannes* print R, anchor L). Gutter 1297 (band 1276-1319).
    633: 9,  # bon-thren-c2-v11-22 (paras 27 tail-31). Blocks L 1-4 / R 5-9; anchors L 1-5 / R 6-9
             # (n.5 *Isaias* para 29 prints R, anchors L). n.9's 'n. 32' has its second digit
             # damaged (lower half uninked), read 32 on sense. Gutter 1174 (band 1152-1197).
    634: 6,  # bon-thren-c2-v11-22 (paras 31 tail-37). Blocks L 1-3 / R 4-6; anchors L 1-2 / R 3-6
             # (n.3 *imprecantur* para 35 prints L, anchors R). Gutter 1276 (band 1260-1292).
    635: 11, # bon-thren-c2-v11-22 (paras 37 tail-40). Blocks L 1-5 / R (5 cont.) 6-11; anchors
             # L 1-5 / R 6-11. n.5 (the Glosses, Paschasius) runs over the gutter L -> R.
             # Gutter 1168 (band 1146-1191).
    636: 5,  # bon-thren-c2-v11-22 (paras 40 tail-44 + the un-numbered moraliter close; Cap. II ends
             # 636R ~0.78, Capitulum III. at the head of p. 637). Blocks L 1-3 / R 4-5; anchors
             # L 1 / R 2-5 (nn.2-3 *Isaias*, *Apostolus* para 43 print L, anchor R). Gutter 1298
             # (band 1276-1320).
    637: 10, # bon-thren-c3-v1-18 (Capitulum III. at the head of the leaf, unanchored; paras 1-4).
             # Blocks L 1-4 / R 5-10; anchors L 1-3 / R 4-10 (n.4 *substantiarum* para 2 prints L,
             # anchors R). Gutter 1173 (rows 0.12-0.75 below the heading; band 1143-1203).
    638: 11, # bon-thren-c3-v1-18 (paras 4 tail-8). Blocks L 1-7 / R 8-11; anchors L 1-5 / R 6-11
             # (nn.6-7 *Psalmus*, *Baruch* print L, anchor R). Gutter 1296 (band 1274-1318).
    639: 9,  # bon-thren-c3-v1-18 (paras 8 tail-14). Blocks L 1-6 / R 7-9 (n.6, Augustine on
             # Tychonius, runs over the gutter L -> R); anchors L 1-4 / R 5-9 (nn.5-6 print L,
             # anchor R). Gutter 1167 (band 1144-1191).
    640: 11, # bon-thren-c3-v1-18 (paras 15-20; para 21 opens 640R ~0.71, its three lines
             # unanchored, so p. 640 forwards nothing to bon-thren-c3-v19-42). Blocks L 1-8 /
             # R 9-11 (n.8 *tanio* runs over the gutter L -> R); anchors L 1-5 / R 6-11
             # (nn.6-8 print L, anchor R). Gutter 1298 (band 1277-1319).
    641: 10, # bon-thren-c3-v19-42 (paras 21-26; nothing inherited from p. 640). Blocks L 1-5 /
             # R 6-10; anchors L 1-5 / R 6-10. Gutter 1158 (rows 0.05-0.75, band 1137-1180).
    642: 11, # bon-thren-c3-v19-42 (paras 26 tail-35). LEAF SIZE CHANGES HERE: 2427x3872 from
             # p. 642 (2476x3921 through p. 641). Blocks L 1-4 / R 5-11; anchors L 1-6 / R 7-11
             # (nn.5-6 *Matthaeus*, *Isaias* paras 29-30 print R, anchor L). Gutter 1250
             # (band 1228-1268).
    643: 9,  # bon-thren-c3-v19-42 (paras 35 tail-44). Blocks L 1-5 / R 6-9; anchors L 1-4 /
             # R 5-9 (n.5 *Psalmus* para 40 prints L, anchors R). Gutter 1164 (band 1140-1191).
    644: 9,  # SHARED: bon-thren-c3-v19-42 owns n.1 only (para 44's close across the top of 644L,
             # *peccatorum*); nn.2-9 are bon-thren-c3-v43-66's (para 45 *Samech*, *Operuisti in
             # furore*, opens 644L ~0.16; n.2 at *compassionem*). Blocks L 1-4 / R 5-9 (as seen
             # at 0.25x; c3-v43-66 to verify its own). Gutter 1245 (rows 0.03-0.15, band 1228-1259).
             # bon-thren-c3-v43-66 VERIFIED: n.2 anchors *ibi* after *compassionem* (para 45);
             # blocks L 1-4 / R 5-9 CONFIRMED; anchors L 1-5 / R 6-9 (n.5 *Isaias* para 47 prints
             # R, anchors L). Gutter for its region 1252 (rows 0.16-0.75, band 1223-1281).
    645: 10, # bon-thren-c3-v43-66 (paras 51 tail-57). Blocks L 1-4 / R 5-10; anchors L 1-4 /
             # R 5-10. Gutter 1166 (window median; the profile's band is 20 px, centre rule faint).
    646: 10, # bon-thren-c3-v43-66 (paras 57 tail-65). Blocks L 1-5 / R 6-10; anchors L 1-5 /
             # R 6-10. Gutter 1241 (band 1219-1263).
    647: 9,  # SHARED: bon-thren-c3-v43-66 owns nn.1-3 (paras 66-68, above `Capitulum IV.` at
             # ~0.30); nn.4-9 are bon-thren-c4-v1-22's (n.4 *Rabanus* in Cap. IV para 1). Blocks
             # L 1-6 / R 7-9 (as seen at 0.25x). Gutter 1165 for the upper region (rows 0.04-0.28).
             # bon-thren-c4-v1-22 verified nn.4-9: n.4 *Rabanum* (para 1, L), n.5 *Apocalypsis*
             # (L), n.6 *Matthaei* (para 1's close, R; prints L), nn.7-9 para 2 (R). Gutter 1159
             # for the lower region (rows 0.30-0.80, band 1130-1189).
    648: 10, # bon-thren-c4-v1-22 (paras 3-7). Blocks L 1-4 / R 5-10; anchors L 1-4 / R 5-10.
             # Gutter ~1244 (band 1227-1259; wide centre-rule island).
    649: 6,  # bon-thren-c4-v1-22 (paras 7 tail-11). Blocks L 1-2 / R 3-6; anchors the same.
             # Gutter ~1165 (band 1143-1187).
    650: 8,  # bon-thren-c4-v1-22 (paras 12-17). Blocks L 1-4 / R 5-8; anchors L 1-5 / R 6-8
             # (n.5 *Proverbia* para 13 prints R, anchors L). Gutter ~1244 (band 1222-1266).
    651: 10, # bon-thren-c4-v1-22 (paras 17 tail-22, then `EXPLICIT.`). Blocks L 1-6 / R 7-10,
             # n.6 running over the gutter (L foot -> R head); anchors L 1-5 / R 6-10. Gutter 1158.
    # APPENDIX, work 2: Expositio Orationis Dominicae (pp. 652-655; rulings 172-176,
    # manual-review/appendix-oratio-dominica-pilot-scouting.md). ONE chunk, bon-orat.
    652: 12, # bon-orat (paras 1-4; display EXPOSITIO ORATIONIS DOMINICAE. UNANCHORED, no running head).
             # Blocks L 1-3 / R 4-12; anchors L 1-5 / R 6-12 (nn.4-5 print R, anchor L). Gutter 1248.
    653: 13, # bon-orat (para 4 tail-8). Blocks L 1-3 / R 4-13; anchors L 1-7 / R 8-13 (nn.4-7 print R,
             # anchor L). Gutter 1176.
    654: 15, # bon-orat (para 8 tail-12). Blocks L 1-5 / R 6-15; anchors L 1-8 / R 9-15 (nn.6-8 print R,
             # anchor L). Gutter 1222.
    655: 5,  # bon-orat (para 12 tail-13; no EXPLICIT, a short rule ~0.55, the rest blank; p.656 blank).
             # Blocks L 1-3 (n.3 over the gutter) / R 4-5; anchors L 1-2 / R 3-5. Gutter ~1140.
}

# Vol VIII (Tome VIII). Opusc. I, De triplici via (pp. 3-27; Vol VIII ruling 25).
# Ten pages were plate-counted at the work-close gate, the other fifteen
# (3, 4, 6, 7, 8, 9, 10, 12, 14, 15, 16, 21, 22, 25, 27) on the 300 dpi plates
# when ruling 25 was applied; all 25 agree with the built files.
# ⚠ p. 18 carries TWO registers: the work's (nn. 1-2, ids `p18-N`) and,
# under *Notae ad additamenta*, the additamenta register (nn. 1-4, ids
# `p18a-N`, Vol VIII ruling 26). The second is keyed "18a".
KNOWN_TOTALS_VOL8 = {
    3: 6,  # c1; n.6 runs over gutter and page (tail at head of p.4 L). Plate-counted at the ruling 25 (2026-11-26).
    4: 10, # c1; block L opens with p.3 n.6's tail. Plate-counted at the ruling 25 (2026-11-26).
    5: 12, # c1. Plate-counted at the gate (2026-11-26).
    6: 10, # c1. Plate-counted at the ruling 25 (2026-11-26).
    7: 8,  # c1. Plate-counted at the ruling 25 (2026-11-26).
    8: 11, # c2. Plate-counted at the ruling 25 (2026-11-26).
    9: 12, # c2. Plate-counted at the ruling 25 (2026-11-26).
    10: 15, # c2. Plate-counted at the ruling 25 (2026-11-26).
    11: 8,  # nn.1-7 c2, n.8 c3. Plate-counted at the gate (2026-11-26).
    12: 14, # c3. Plate-counted at the ruling 25 (2026-11-26).
    13: 13, # c3. Plate-counted at the gate (2026-11-26).
    14: 12, # c3. Plate-counted at the ruling 25 (2026-11-26).
    15: 11, # c3. Plate-counted at the ruling 25 (2026-11-26).
    16: 13, # c3. Plate-counted at the ruling 25 (2026-11-26).
    17: 12, # c3. Plate-counted at the gate (2026-11-26).
    18: 2,  # work register nn.1-2, c3. Plate-counted at the gate (2026-11-26).
    19: 13, # nn.1-12 add2, n.13 add3 (runs over the page onto p.20 L). Plate-counted at the gate (2026-11-26).
    20: 5,  # add3. Plate-counted at the gate (2026-11-26).
    21: 10, # add3. Plate-counted at the ruling 25 (2026-11-26).
    22: 12, # add3. Plate-counted at the ruling 25 (2026-11-26).
    23: 8,  # nn.1-5 add3, nn.6-8 add4. Plate-counted at the gate (2026-11-26).
    24: 8,  # add4; n.2 carries the Corrigenda row. Plate-counted at the gate (2026-11-26).
    25: 1,  # add4. Plate-counted at the ruling 25 (2026-11-26).
    26: 11, # add4. Plate-counted at the gate (2026-11-26).
    27: 7,  # add4; work ends under an ornamental rule. Plate-counted at the ruling 25 (2026-11-26).
    "18a": 4,  # Notae ad additamenta: n.1 add1 (PROLOGUS heading), nn.2-4 add2. Gate.
    # Opusc. II, Soliloquium (bon-sol-).
    28: 7,  # sol-prol; n.4 runs over the gutter. Plate-counted at bon-sol-prol (2026-11-26).
    29: 9,  # nn.1-7 sol-prol, nn.8-9 sol-c1-n1-9 (Cap. I paras 1-2). Plate-counted at bon-sol-prol (2026-11-26).
    30: 9,  # sol-c1-n1-9; n.4 runs over the gutter, carries the Corrigenda row (c. 5. n. 14). Plate-counted at bon-sol-c1-n1-9 (2026-11-26).
    31: 13, # sol-c1-n1-9; n.10 carries the Corrigenda row (n. 42. notam 2.). Plate-counted at bon-sol-c1-n1-9 (2026-11-26).
    32: 9,  # sol-c1-n1-9; n.6 runs over the gutter. Plate-counted at bon-sol-c1-n1-9 (2026-11-26).
    33: 8,  # n.1 sol-c1-n1-9 (Cap. I para 9), nn.2-8 sol-c1-n10-28 (paras 10-13). Plate-counted at bon-sol-c1-n1-9, re-counted at bon-sol-c1-n10-28 (2026-11-26).
    34: 11, # sol-c1-n10-28; n.7 runs over the gutter. Plate-counted at bon-sol-c1-n10-28 (2026-11-26).
    35: 13, # sol-c1-n10-28. Plate-counted at bon-sol-c1-n10-28 (2026-11-26).
    36: 8,  # sol-c1-n10-28; n.4 runs over the gutter. Plate-counted at bon-sol-c1-n10-28 (2026-11-26).
    37: 10, # sol-c1-n10-28; n.6 runs over the gutter. Plate-counted at bon-sol-c1-n10-28 (2026-11-26).
    38: 9,  # nn.1-8 sol-c1-n10-28 (paras 25-28), n.9 sol-c1-n29-46 (para 29); n.6 runs over the gutter, carries the Corrigenda row (infra n. 39.). Plate-counted at bon-sol-c1-n10-28 (2026-11-26).
    39: 12, # sol-c1-n29-46; n.9 runs over the gutter; n.1 carries the Corrigenda row (Epist. 55.). Plate-counted at bon-sol-c1-n29-46 (2026-11-26).
    40: 10, # sol-c1-n29-46; n.10 runs over the page onto p.41 L. Plate-counted at bon-sol-c1-n29-46 (2026-11-26).
    41: 7,  # sol-c1-n29-46; n.4 runs over the gutter, n.7 over the page onto p.42 L; nn.3-4 carry Corrigenda rows. Plate-counted at bon-sol-c1-n29-46 (2026-11-26).
    42: 5,  # sol-c1-n29-46; n.2 runs over the gutter. Plate-counted at bon-sol-c1-n29-46 (2026-11-26).
    43: 7,  # sol-c1-n29-46. Plate-counted at bon-sol-c1-n29-46 (2026-11-26).
    44: 7,  # nn.1-5 sol-c1-n29-46 (end of Cap. I), nn.6-7 sol-c2-n1-12 (Cap. II para 1). Plate-counted at bon-sol-c1-n29-46, re-counted at bon-sol-c2-n1-12; n.7 runs over the page onto p.45 L (2026-11-26).
    45: 8,  # sol-c2-n1-12; block L opens with p.44 n.7's tail; n.3 runs over the gutter. Plate-counted at bon-sol-c2-n1-12 (2026-11-26).
    46: 12, # sol-c2-n1-12; n.9 runs over the gutter. Plate-counted at bon-sol-c2-n1-12 (2026-11-26).
    47: 12, # sol-c2-n1-12. Plate-counted at bon-sol-c2-n1-12 (2026-11-26).
    48: 12, # sol-c2-n1-12. Plate-counted at bon-sol-c2-n1-12 (2026-11-26).
    49: 10, # nn.1-6 sol-c2-n1-12 (paras 11-12), nn.7-10 sol-c2-n13-20 (para 13); n.8 runs over the gutter, n.10 over the page onto p.50. Plate-counted at bon-sol-c2-n1-12 ; re-counted at bon-sol-c2-n13-20 (2026-11-26).
    50: 5,  # sol-c2-n13-20; block L opens with p.49 n.10's tail; n.4 runs over the gutter, carries the Corrigenda row (Serm. 32.). Plate-counted at bon-sol-c2-n13-20 (2026-11-26).
    51: 12, # sol-c2-n13-20. Plate-counted at bon-sol-c2-n13-20 (2026-11-26).
    52: 9,  # nn.1-2 sol-c2-n13-20 (paras 19-20), nn.3-9 sol-c3 (Cap. III paras 1-3); n.5 runs over the gutter. Plate-counted at bon-sol-c2-n13-20; re-counted at bon-sol-c3 (2026-11-26).
    53: 13, # sol-c3; n.5 runs over the gutter, n.13 over the page onto p.54. Plate-counted at bon-sol-c3 (2026-11-26).
    54: 9,  # sol-c3; block L opens with p.53 n.13's tail; n.5 runs over the gutter. Plate-counted at bon-sol-c3 (2026-11-26).
    55: 12, # sol-c3; no runover. Plate-counted at bon-sol-c3 (2026-11-26).
    56: 9,  # nn.1-8 sol-c3 (Cap. III paras 12-14), n.9 sol-c4-n1-8 (Cap. IV para 1). Plate-counted at bon-sol-c3; re-counted at bon-sol-c4-n1-8 (2026-11-26).
    57: 9,  # sol-c4-n1-8; n.5 runs over the gutter. Plate-counted at bon-sol-c4-n1-8 (2026-11-26).
    58: 10, # sol-c4-n1-8; n.7 runs over the gutter. Plate-counted at bon-sol-c4-n1-8 (2026-11-26).
    59: 9,  # n.1 sol-c4-n1-8 (para 8), nn.2-9 sol-c4-n9-19 (paras 9-12); n.6 runs over the gutter. Plate-counted at bon-sol-c4-n1-8; re-counted at bon-sol-c4-n9-19 (2026-11-26).
    60: 10, # sol-c4-n9-19; n.5 runs over the gutter. Plate-counted at bon-sol-c4-n9-19 (2026-11-26).
    61: 9,  # sol-c4-n9-19; n.6 runs over the gutter. Plate-counted at bon-sol-c4-n9-19 (2026-11-26).
    62: 8,  # nn.1-7 sol-c4-n9-19 (paras 17-19), n.8 sol-c4-n20-27 (para 20). Plate-counted at bon-sol-c4-n9-19 ; re-counted at bon-sol-c4-n20-27 (2026-11-26).
    63: 9,  # sol-c4-n20-27; n.4 runs over the gutter. Plate-counted at bon-sol-c4-n20-27 (2026-11-26).
    64: 8,  # sol-c4-n20-27; n.6 runs over the gutter, n.8 over the page onto p.65 L. Corrigenda row is to the TEXT (fugendo). Plate-counted at bon-sol-c4-n20-27 (2026-11-26).
    65: 10, # sol-c4-n20-27; block L opens with p.64 n.8's tail; n.3 runs over the gutter. Plate-counted at bon-sol-c4-n20-27 (2026-11-26).
    66: 10, # sol-c4-n20-27; n.10 runs over the page onto p.67 L. Plate-counted at bon-sol-c4-n20-27 (2026-11-26).
    67: 4,  # sol-c4-n20-27; block L opens with p.66 n.10's tail; + the editors' unanchored closing statement (not counted). Work ends; ornamental rule, no EXPLICIT. Plate-counted at bon-sol-c4-n20-27 (2026-11-26).
    # Opusc. III, Lignum vitae (bon-lv-).
    68: 5,  # lv-prol; n.1 the editors' text-policy note. Plate-counted at bon-lv-prol (2026-11-27).
    69: 7,  # lv-prol; n.7 runs over the gutter. Plate-counted at bon-lv-prol (2026-11-27).
    70: 1,  # lv-prol (capitula table, anchor on finis optatus); runs over the gutter; leaf edge, forwards nothing. Plate-counted at bon-lv-prol (2026-11-27).
    71: 10, # lv-m1; n.1 on the Fructus I heading, n.8 on a versicle; n.3 runs over the gutter. Plate-counted at bon-lv-m1 (2026-11-27).
    72: 12, # lv-m1; n.4 on a versicle; n.7 runs over the gutter. Corrigenda row is to the TEXT (in cuno). Plate-counted at bon-lv-m1 (2026-11-27).
    73: 11, # lv-m1; n.2 on a versicle; n.6 runs over the gutter. Plate-counted at bon-lv-m1 (2026-11-27).
    74: 11, # lv-m1; n.3 on a versicle; no runover. Plate-counted at bon-lv-m1 (2026-11-27).
    75: 13, # nn.1-4 lv-m1 (para 16), nn.5-13 lv-m2 (paras 17-18, below the in-column DE MYSTERIO PASSIONIS.); n.7 runs over the gutter. Plate-counted at bon-lv-m1 (2026-11-27).
    76: 10, # lv-m2; Fructus V/VI split 5/5 by anchor; no runover. Plate-counted at bon-lv-m2 (2026-11-27).
    77: 10, # lv-m2; n.5 runs over the gutter. Plate-counted at bon-lv-m2 (2026-11-27).
    78: 13, # lv-m2; n.9 runs over the gutter. Plate-counted at bon-lv-m2 (2026-11-27).
    79: 9,  # lv-m2; n.4 anchors left, prints right; no runover. Plate-counted at bon-lv-m2 (2026-11-27).
    80: 10, # ALL lv-m2 (paras 31-32); DE MYSTERIO GLORIFICATIONIS., Fructus IX, its versicle and 3 lines of para 33 unanchored: forwards 10/0. n.4 runs over the gutter. Plate-counted at bon-lv-m2 (2026-11-27).
    81: 10, # lv-m3; n.5 runs over the gutter. Plate-counted at bon-lv-m3 (2026-11-27).
    82: 9,  # lv-m3; n.2 on the para 37 versicle; Fructus IX/X 1/8; n.3 runs over the gutter. Plate-counted at bon-lv-m3 (2026-11-27).
    83: 10, # lv-m3; n.1 on the para 40 versicle; X/XI 4/6; no runover. Plate-counted at bon-lv-m3 (2026-11-27).
    84: 12, # lv-m3; n.8 on the para 45 versicle; XI/XII 7/5; n.6 runs over the gutter. Plate-counted at bon-lv-m3 (2026-11-27).
    85: 13, # lv-m3; n.7 anchors right, prints left; no runover. Plate-counted at bon-lv-m3 (2026-11-27).
    86: 4,  # MAIN register, all lv-m3 (para 49); n.4 runs over the gutter. The second register (Notae ad additamentum, p86a nn.1-3) is bon-lv-add's, to be entered as "86a": 3. Plate-counted at bon-lv-m3 (2026-11-27).
    "86a": 3,  # Notae ad additamentum, all lv-add: n.1 on the ADDITAMENTUM heading (runs over the gutter), n.2 *versu*, n.3 *dignificans*. p.87 has NO register (blank below the text). Plate-counted at bon-lv-add (2026-11-27).
    # Opusc. IV, De quinque festivitatibus (bon-fest-).
    88: 5,  # fest-c1; Prologus nn.1-3, Fest. I nn.4-5; no runover. Plate-counted at bon-fest-c1 (2026-11-28).
    89: 9,  # fest-c1; no runover. Plate-counted at bon-fest-c1 (2026-11-28).
    90: 10, # fest-c1; n.10 the Vatican interpolation (Tu ergo, o anima...); no runover. Plate-counted at bon-fest-c1 (2026-11-28).
    91: 9,  # fest-c1; n.1 the Vatican interpolation; Fest. I/II 1/8; n.4 runs over the gutter. Plate-counted at bon-fest-c1 (2026-11-28).
    92: 10, # fest-c1; n.9 the Vatican interpolation; Fest. II/III 1/9; n.7 runs over the gutter. Plate-counted at bon-fest-c1 (2026-11-28).
    93: 9,  # fest-c1; n.5 the Vatican interpolation; Fest. III/IV 2/7; n.5 runs over the gutter. Plate-counted at bon-fest-c1 (2026-11-28).
    94: 9,  # fest-c1; n.2 the Vatican interpolation; Fest. IV/V 4/5; no runover. Plate-counted at bon-fest-c1 (2026-11-28).
    95: 7,  # MAIN register, all fest-c1 (Fest. V paras 3-4, above Explicit.); n.4 runs over the gutter. The second register (Notae ad additamentum, p95a nn.1-3, n.3 running over onto p.96) is bon-fest-add1's, to be entered as "95a": 3. Plate-counted at bon-fest-c1 (2026-11-28).
    "95a": 3,  # Notae ad additamentum, all fest-add1: n.1 *in te*, n.2 *corruerunt*, n.3 *nocte illa*; n.3 runs over the PAGE onto the head of p.96's left register (unnumbered, above p.96 n.1). Plate-counted at bon-fest-add1 (2026-11-28).
    96: 11, # nn.1-6 fest-add1 (n.6 *refectionem Angelorum*), nn.7-11 fest-add2 (n.7 *doctoribus*, Add. II); one register, restarting at 1, no heading; n.4 runs over the gutter. Entered whole at bon-fest-add1 (2026-11-28).
    97: 14, # all fest-add2 (Add. II paras (a)-(b)); L nn.1-8 / R nn.9-14; n.4 prints *Marc. 66, 22.* (so printed); no runover. Plate-counted at bon-fest-add2 (2026-11-28).
    98: 11, # all fest-add2 (para (c)); the work's last leaf (p.99 opens Opusc. V); L nn.1-8 / R nn.9-11; n.6's anchor printed as 8 (keyed p98-6); no runover. Plate-counted at bon-fest-add2 (2026-11-28).
    # Opusc. V, Tractatus de praeparatione ad Missam (bon-praep, one chunk; rulings 133-144).
    99: 4,  # praep; n.1 on the PROLOGUS heading (runs over the gutter), n.2 Prologus, nn.3-4 Cap. I. Plate-counted at bon-praep (2026-11-29).
    100: 10, # praep; L nn.1-5 / R nn.6-10; no runover. Plate-counted at bon-praep (2026-11-29).
    101: 11, # praep; L nn.1-6 / R nn.7-11; no runover. Plate-counted at bon-praep (2026-11-29).
    102: 11, # praep; n.2 the Bede attribution; n.7 runs over the gutter. Plate-counted at bon-praep (2026-11-29).
    103: 12, # praep; n.4 codex E's Offertory addition; L nn.1-5 / R nn.6-12; no runover. Plate-counted at bon-praep (2026-11-29).
    104: 10, # praep; n.10 codex B ends the work after Cap. I para 15; n.6 runs over the gutter. Plate-counted at bon-praep (2026-11-29).
    105: 10, # praep; Cap. I/II 9/1 (n.10 at Cap. II para 1 *ignis*); n.8 *Num. 10.* = para 10 above, NOT Numbers; no runover. Plate-counted at bon-praep (2026-11-29).
    106: 8,  # praep; the work's last leaf (Explicit.; p.107 opens Opusc. VI); n.4 runs over the gutter. Plate-counted at bon-praep (2026-11-29).
    # Opusc. VI, De perfectione vitae ad Sorores (bon-pvs-*, four chunks of paired capitula; rulings 158-170).
    107: 7,  # pvs-c1-2; n.1 on the PROLOGUS heading, nn.2-7 Prologus para 1-2 (n.7 the mater/soror note); n.5 runs over the gutter. Plate-counted at bon-pvs-c1-2 (2026-11-30).
    108: 10, # pvs-c1-2; Prologus/Cap. I 1/9 (n.2 at Cap. I para 1 *perfectionis*); n.5 runs over the gutter. Plate-counted at bon-pvs-c1-2 (2026-11-30).
    109: 11, # pvs-c1-2; all Cap. I (Cap. I ends at the leaf's foot; p.110 opens Cap. II); n.6 runs over the gutter. Plate-counted at bon-pvs-c1-2 (2026-11-30).
    110: 10, # pvs-c1-2; all Cap. II; L nn.1-6 / R nn.7-10; no runover. Plate-counted at bon-pvs-c1-2 (2026-11-30).
    111: 10, # pvs-c1-2; all Cap. II; n.4 runs over the gutter. Plate-counted at bon-pvs-c1-2 (2026-11-30).
    112: 10, # SHARED leaf -- Cap. II/III split 8/2: nn.1-8 pvs-c1-2 (Cap. II paras 7-8; n.7 runs over the gutter), nn.9-10 pvs-c3-4 (Cap. III para 1 *Evangelio*, *Victore*; n.10 runs over the PAGE onto p.113). Entered whole at bon-pvs-c1-2 (2026-11-30).
    113: 11, # pvs-c3-4; all Cap. III; the L block opens with p.112 n.10's page-runover tail, then nn.1-7 / R nn.8-11; no gutter runover. Plate-counted at bon-pvs-c3-4 (2026-11-30).
    114: 10, # pvs-c3-4; all Cap. III; L nn.1-5 / R nn.6-10; no runover. Plate-counted at bon-pvs-c3-4 (2026-11-30).
    115: 10, # pvs-c3-4; Cap. III/IV split 5/5 inside the chunk (n.6 at Cap. IV para 1 *peccatum*); no runover. Plate-counted at bon-pvs-c3-4 (2026-11-30).
    116: 11, # pvs-c3-4; all Cap. IV; L nn.1-6 / R nn.7-11; no runover. Plate-counted at bon-pvs-c3-4 (2026-11-30).
    117: 11, # SHARED leaf -- Cap. IV/V split 3/8: nn.1-3 pvs-c3-4 (Cap. IV para 5), nn.4-11 pvs-c5-6 (Cap. V para 1 *tepidus* on); n.6 runs over the gutter (c5-6's). Entered whole at bon-pvs-c3-4 (2026-11-30).
    118: 11, # pvs-c5-6; all Cap. V; L nn.1-8 / R nn.9-11; n.8 runs over the gutter. Plate-counted at bon-pvs-c5-6 (2026-11-30).
    119: 8,  # pvs-c5-6; all Cap. V; L nn.1-5 / R nn.6-8; n.5 runs over the gutter (Richard's sentence). Plate-counted at bon-pvs-c5-6 (2026-11-30).
    120: 12, # pvs-c5-6; Cap. V/VI split 5/7 inside the chunk (n.6 at Cap. VI para 1 *semper*); L nn.1-7 / R nn.8-12; n.7 runs over the gutter. Plate-counted at bon-pvs-c5-6 (2026-11-30).
    121: 12, # pvs-c5-6; all Cap. VI; L nn.1-8 / R nn.9-12; n.8 runs over the gutter. Plate-counted at bon-pvs-c5-6 (2026-11-30).
    122: 10, # pvs-c5-6; all Cap. VI; L nn.1-5 / R nn.6-10; no runover. Plate-counted at bon-pvs-c5-6 (2026-11-30).
    123: 11, # pvs-c5-6; all Cap. VI; L nn.1-6 / R nn.7-11; n.6 runs over the gutter (the Bernardine hymn note). Plate-counted at bon-pvs-c5-6 (2026-11-30).
    124: 8,  # SHARED leaf -- Cap. VI/VII split 0/8: Cap. VI para 11's last lines stand on the leaf UNANCHORED; nn.1-8 all pvs-c7-8 (Cap. VII paras 1-2, n.1 *proficere*; n.3 runs over the gutter per scouting). Entered whole at bon-pvs-c5-6 (2026-11-30).
    125: 8,  # pvs-c7-8; Cap. VII/VIII split 3/5 inside the chunk (n.4 at Cap. VIII para 1 *praemium*); L nn.1-5 / R nn.6-8; no runover. Plate-counted at bon-pvs-c7-8 (2026-11-30).
    126: 11, # pvs-c7-8; all Cap. VIII; L nn.1-6 / R nn.7-11; n.11 runs over the PAGE (completes at the head of p. 127's left block). Plate-counted at bon-pvs-c7-8 (2026-11-30).
    127: 2,  # pvs-c7-8; the work's last leaf (Cap. VIII para 8 + doxology, ornament, lower leaf blank); p.126 n.11's tail heads the left block; n.2 runs over the gutter (the codices' explicits). Plate-counted at bon-pvs-c7-8 (2026-11-30).
    # Opusc. VII, De regimine animae (bon-regim, one chunk; rulings 187-199).
    128: 9,  # regim; n.1 on the title line DE REGIMINE ANIMAE (the p.758 Corrigenda row at its line 19); L block n.1 alone / R nn.2-9; no runover. Plate-counted at bon-regim (2026-11-30).
    129: 12, # regim; L nn.1-6 / R nn.6-12; n.6 runs over the gutter. Plate-counted at bon-regim (2026-11-30).
    130: 14, # regim; the work's last leaf (Explicit.; p.131 opens Opusc. VIII); L nn.1-8 / R nn.9-14; no runover. Plate-counted at bon-regim (2026-11-30).
    # Opusc. VIII, De sex alis Seraphim (bon-alis-*, four body chunks + the additamentum; rulings 218-232).
    131: 6,  # alis-c1-2; Prologus/Cap. I split 2/4 (n.2 *peritias* ends the Prologus; nothing on a heading); n.3 runs over the gutter. Plate-counted at bon-alis-c1-2 (2026-11-30).
    132: 12, # alis-c1-2; all Cap. I; L nn.1-6 / R nn.7-12; no runover. Plate-counted at bon-alis-c1-2 (2026-11-30).
    133: 7,  # alis-c1-2; Cap. I/II split 2/5 (n.3 at Cap. II para 2 *vigesimo quinto*); L nn.1-4 / R nn.5-7; no runover. Plate-counted at bon-alis-c1-2 (2026-11-30).
    134: 8,  # alis-c1-2; all Cap. II; L nn.1-5 / R nn.6-8; no runover. Plate-counted at bon-alis-c1-2 (2026-11-30).
    135: 8,  # alis-c1-2; all Cap. II; L nn.1-3 / R nn.4-8; no runover (n.2 is the bare *Num. 7.* para pointer). Plate-counted at bon-alis-c1-2 (2026-11-30).
    136: 7,  # SHARED leaf -- Cap. II/III split 3/4: nn.1-3 alis-c1-2 (Cap. II paras 16-17), nn.4-7 alis-c3-4 (Cap. III paras 1-3); L nn.1-5 / R nn.6-7. Entered whole at bon-alis-c1-2 (2026-11-30).
    137: 14, # alis-c3-4; all Cap. III; L nn.1-10 / R nn.10-14; n.10 runs over the gutter (n.14 the Bernard Serm. 23 in Cant. note). Plate-counted at bon-alis-c3-4 (2026-11-30).
    138: 6,  # alis-c3-4; Cap. III para 9's tail on the leaf is UNANCHORED, all six notes Cap. IV's (p.124's case); L nn.1-2 / R nn.3-6; no runover. Plate-counted at bon-alis-c3-4 (2026-11-30).
    139: 11, # alis-c3-4; all Cap. IV; L nn.1-6 / R nn.7-11; no runover. Plate-counted at bon-alis-c3-4 (2026-11-30).
    140: 9,  # SHARED leaf -- Cap. IV/V split 6/3: nn.1-6 alis-c3-4 (Cap. IV paras 9-10; n.3 the bare *Num. 7.* para pointer), nn.7-9 alis-c5-6 (Cap. V paras 1-2); L nn.1-5 / R nn.5-9; n.5 runs over the gutter. Entered whole at bon-alis-c3-4 (2026-11-30).
    141: 9,  # alis-c5-6; all Cap. V (paras 2-8); L nn.1-6 / R nn.7-9; no runover. Plate-counted at bon-alis-c5-6 (2026-11-30).
    142: 9,  # alis-c5-6; Cap. V/VI seam inside the chunk, split 5/4 by anchor (nn.1-5 Cap. V para 9, nn.6-9 Cap. VI paras 1-2); L nn.1-4 / R nn.5-9; no runover. Plate-counted at bon-alis-c5-6 (2026-11-30).
    143: 7,  # alis-c5-6; all Cap. VI; L nn.1-3 / R nn.4-7; no runover (n.2 the rationale / Glossa / Hexaem. coll. 14 note). Plate-counted at bon-alis-c5-6 (2026-11-30).
    144: 9,  # alis-c5-6; all Cap. VI; L nn.1-4 / R nn.5-9; no runover (n.3 the Du Cange *Contenance* note, ruling 228). Plate-counted at bon-alis-c5-6 (2026-11-30).
    145: 9,  # alis-c5-6; all Cap. VI; L nn.1-5 / R nn.6-9; no runover. Plate-counted at bon-alis-c5-6 (2026-11-30).
    146: 7,  # alis-c5-6; all Cap. VI; L nn.1-5 / R nn.5-7; n.5 runs over the gutter. Plate-counted at bon-alis-c5-6 (2026-11-30).
    147: 8,  # SHARED leaf -- Cap. VI/VII split 6/2: nn.1-6 alis-c5-6 (Cap. VI paras 19-20; n.6 the *inscriptio capitulorum* note), nn.7-8 alis-c7 (Cap. VII paras 1-2); L nn.1-5 / R nn.6-8; no runover. Entered whole at bon-alis-c5-6 (2026-11-30).
    148: 12, # alis-c7; all Cap. VII (paras 2-5); L nn.1-5 / R nn.6-12; no runover. Plate-counted at bon-alis-c7 (2026-11-30).
    149: 10, # alis-c7; all Cap. VII (paras 5-11; n.7 *Supra n. 4.* intra-work, n.10 *Num. 7, 89*); L nn.1-7 / R nn.8-10; no runover. Plate-counted at bon-alis-c7 (2026-11-30).
    150: 8,  # alis-c7; all Cap. VII (paras 12-15; n.8 the codex's *Finit tractatus*); L nn.1-4 / R nn.5-8; no runover. Plate-counted at bon-alis-c7 (2026-11-30).
    151: 7,  # Cap. VII para 15's tail UNANCHORED (p.124's case): all seven notes alis-add (n.1 on ADDITAMENTUM, nn.2-7 in the tabula); L n.1 head / R n.1 tail + nn.2-7; n.1 runs over the gutter. Entered whole at bon-alis-c7, re-counted on the plate at bon-alis-add (2026-11-30): 42 rubrics, L 22 / R 20.
    # Opusc. IX, Officium de passione Domini (bon-offpass, one chunk; rulings 256-269).
    152: 10, # offpass; n.1 on the title line OFFICIUM DE PASSIONE DOMINI; L nn.1-7 head / R n.7 tail + nn.8-10; n.7 runs over the gutter, n.10 over the PAGE (tail at the head of p.153 L). Plate-counted at bon-offpass (2026-11-30).
    153: 8,  # offpass; L block opens with p.152 n.10's unnumbered tail, nn.1-3 head / R n.3 tail + nn.4-8; n.3 runs over the gutter, n.8 over the PAGE (tail at the head of p.154 L). Plate-counted at bon-offpass (2026-11-30).
    154: 8,  # offpass; L block opens with p.153 n.8's unnumbered tail, nn.1-6 head (nn.3, 4 share a line) / R n.6 tail + nn.7-8; n.6 runs over the gutter; n.7 on the AD PRIMAM heading. Plate-counted at bon-offpass (2026-11-30).
    155: 8,  # offpass; L nn.1-4 / R nn.5-8; no runover; n.5 on the AD TERTIAM heading. Plate-counted at bon-offpass (2026-11-30).
    156: 7,  # offpass; L nn.1-5 head / R n.5 tail + nn.6-7; n.5 runs over the gutter. Plate-counted at bon-offpass (2026-11-30).
    157: 7,  # offpass; L nn.1-4 head / R n.4 tail + nn.5-7 (nn.5, 6 share a line); n.4 runs over the gutter. Plate-counted at bon-offpass (2026-11-30).
    158: 1,   # offpass; the work's last leaf (ornamental tailpiece, no Explicit; p.159 opens Opusc. X); L n.1 head / R n.1 tail; n.1 runs over the gutter. Plate-counted at bon-offpass (2026-11-30).
    # Opusc. X, Vitis mystica (bon-vit-*, six body chunks + nine Additamenta chunks; rulings 287-305).
    159: 7,  # vit-c1-2; Prologus/Cap. I split 4/3 (n.1 on PROLOGUS, n.5 on Cap. I's subtitle); L nn.1-3 / R nn.3-7; n.3 runs over the gutter. Plate-counted at bon-vit-c1-2 (2026-12-01).
    160: 8,  # vit-c1-2; Cap. I/II split 5/3 (n.6 on Cap. II's subtitle); L nn.1-8 / R n.8 tail (the note-borne interpolation); n.8 runs over the gutter. Plate-counted at bon-vit-c1-2 (2026-12-01).
    161: 9,  # vit-c1-2; all Cap. II; L nn.1-9 / R n.9 cont.; n.9 runs over the gutter AND the page (tail at the head of p.162's left register, before p.162 n.1; c1-2's, not c3-4's). Plate-counted at bon-vit-c1-2 (2026-12-01).
    162: 7,  # vit-c3-4; Cap. III heads the leaf; L block opens with p.161 n.9's unnumbered tail (c1-2's), then nn.1-4 / R n.4 tail + nn.5-7; n.1 on Cap. III's subtitle; n.4 runs over the gutter. Plate-counted at bon-vit-c3-4 (2026-12-01).
    163: 11, # vit-c3-4; L nn.1-6 head / R n.6 tail + nn.7-11; n.6 runs over the gutter. Plate-counted at bon-vit-c3-4 (2026-12-01).
    164: 12, # vit-c3-4; L nn.1-6 head / R n.6 tail + nn.7-12; n.6 runs over the gutter. Plate-counted at bon-vit-c3-4 (2026-12-01).
    165: 10, # vit-c3-4; Cap. III/IV split 2/8 (n.3 on Cap. IV's subtitle); L nn.1-6 head / R n.6 tail + nn.7-10; n.6 runs over the gutter. Plate-counted at bon-vit-c3-4 (2026-12-01).
    166: 12, # vit-c3-4; L nn.1-6 / R nn.7-12; no runover. Plate-counted at bon-vit-c3-4 (2026-12-01).
    167: 11, # vit-c3-4; L nn.1-7 head / R n.7 tail + nn.8-11; n.7 runs over the gutter. Plate-counted at bon-vit-c3-4 (2026-12-01).
    168: 7,  # BOUNDARY LEAF Cap. IV/V: nn.1-4 are vit-c3-4's (Cap. IV para 5); n.5 on Cap. V's subtitle, nn.6-7 Cap. V para 1 are vit-c5-6's (landed 2026-12-01). L nn.1-3 head / R n.3 tail + nn.4-7; n.3 runs over the gutter; n.7 runs over the PAGE onto p.169's left register (c5-6's). Plate-counted at bon-vit-c3-4, re-read at bon-vit-c5-6 (2026-12-01).
    169: 10, # vit-c5-6; all Cap. V; L block opens with p.168 n.7's unnumbered tail (~25 lines), then nn.1-4 head / R n.4 tail + nn.5-10; n.4 runs over the gutter. Plate-counted at bon-vit-c5-6 (2026-12-01).
    170: 14, # vit-c5-6; all Cap. V; L nn.1-8 head / R n.8 tail + nn.9-14; n.8 runs over the gutter. Plate-counted at bon-vit-c5-6 (2026-12-01).
    171: 10, # vit-c5-6; Cap. V/VI split 7/3 (n.8 on Cap. VI's subtitle); L nn.1-5 head / R n.5 tail + nn.6-10; n.5 runs over the gutter. Plate-counted at bon-vit-c5-6 (2026-12-01).
    172: 9,  # BOUNDARY LEAF Cap. VI/VII: nn.1-6 are vit-c5-6's (Cap. VI paras 2-3); n.7 on Cap. VII's subtitle, nn.8-9 Cap. VII paras 1-2 are vit-c7-13's (landed 2026-12-01). L nn.1-7 head / R n.7 tail + nn.8-9; n.7 runs over the gutter (c7-13's). Plate-counted at bon-vit-c5-6 (2026-12-01).
    173: 7,  # vit-c7-13; Cap. VII/VIII split 4/3 (n.5 on Cap. VIII's subtitle); L nn.1-4 head / R n.4 tail + nn.5-7; n.4 runs over the gutter. Plate-counted at bon-vit-c7-13 (2026-12-01).
    174: 9,  # vit-c7-13; Cap. VIII/IX split 5/4 (n.6 on Cap. IX's subtitle); L nn.1-2 / R nn.3-9; n.9 runs over the PAGE (tail at the head of p.175's left register). Plate-counted at bon-vit-c7-13 (2026-12-01).
    175: 9,  # vit-c7-13; Cap. IX/X split 5/4 (n.6 on Cap. X's subtitle); L block opens with p.174 n.9's unnumbered tail, then nn.1-4 head / R n.4 tail + nn.5-9; n.4 runs over the gutter, n.9 over the page. Plate-counted at bon-vit-c7-13 (2026-12-01).
    176: 7,  # vit-c7-13; Cap. X/XI split 5/2 (n.6 on Cap. XI's subtitle); L block opens with p.175 n.9's tail, then nn.1-4 head / R n.4 tail + nn.5-7; n.4 runs over the gutter, n.7 over the page. Plate-counted at bon-vit-c7-13 (2026-12-01).
    177: 11, # vit-c7-13; all Cap. XI; L block opens with p.176 n.7's tail, then nn.1-6 head / R n.6 tail + nn.7-11; n.6 runs over the gutter, n.11 over the page. Plate-counted at bon-vit-c7-13 (2026-12-01).
    178: 8,  # vit-c7-13; Cap. XII heads the leaf (n.1 on its subtitle); L block opens with p.177 n.11's tail, then nn.1-7 head / R n.7 tail + n.8; n.7 runs over the gutter, n.8 over the page. Plate-counted at bon-vit-c7-13 (2026-12-01).
    179: 8,  # BOUNDARY LEAF Cap. XIII/XIV: Cap. XIII heads the leaf; nn.1-6 are vit-c7-13's (n.1 on Cap. XIII's subtitle); nn.7-8 vit-c14-17's (n.7 on Cap. XIV's subtitle, n.8 Cap. XIV para 1), landed at bon-vit-c14-17. L block opens with p.178 n.8's tail (~28 lines), then n.1 / R nn.2-8; no gutter runover. Plate-counted at bon-vit-c7-13, re-read at bon-vit-c14-17 (2026-12-01).
    180: 11, # vit-c14-17; Cap. XIV/XV split 2/9 (n.3 on Cap. XV's subtitle); L block nn.1-7 / R nn.8-11; no runover. Plate-counted at bon-vit-c14-17 (2026-12-01).
    181: 11, # vit-c14-17; all Cap. XV; L block nn.1-7 head / R n.7 tail + nn.8-11; n.7 runs over the gutter. Plate-counted at bon-vit-c14-17 (2026-12-01).
    182: 10, # vit-c14-17; Cap. XV para 4 tail, XVI, XVII (subtitles of XVI and XVII unanchored); L block nn.1-5 head / R n.5 tail + nn.6-10; n.5 runs over the gutter. Plate-counted at bon-vit-c14-17 (2026-12-01).
    183: 9,  # BOUNDARY LEAF Cap. XVII/XVIII: nn.1-2 are vit-c14-17's (Cap. XVII para 1 tail, top ~0.14 of the leaf); nn.3-9 vit-c18-24's (n.3 on Cap. XVIII's subtitle, nn.4-9 Cap. XVIII), landed at bon-vit-c18-24. L block nn.1-5 / R nn.6-9; no runover. Plate-counted at bon-vit-c14-17, re-read at bon-vit-c18-24 (2026-12-01).
    184: 10, # vit-c18-24; Cap. XIX/XX within the chunk (XX's subtitle unanchored); L block nn.1-7 head / R n.7 tail + nn.8-10; n.7 runs over the gutter. Plate-counted at bon-vit-c18-24 (2026-12-01).
    185: 9,  # vit-c18-24; Cap. XX tail, XXI, XXII (subtitles unanchored); L block nn.1-6 head / R n.6 tail + nn.7-9; n.6 runs over the gutter. Corrigenda row (col. II lin. 6 a fine, indicarent -> iudicarent) applied in the body. Plate-counted at bon-vit-c18-24 (2026-12-01).
    186: 12, # vit-c18-24; Cap. XXII para 2 tail, XXIII (subtitle unanchored); L block nn.1-5 head / R n.5 tail + nn.6-12; n.5 runs over the gutter. Plate-counted at bon-vit-c18-24 (2026-12-01).
    187: 11, # vit-c18-24; Cap. XXIII para 1 tail-2, XXIV (n.9 on XXIV's subtitle); L block nn.1-6 / R nn.7-11; no runover. Plate-counted at bon-vit-c18-24 (2026-12-01).
    188: 11, # vit-c18-24; all Cap. XXIV; L block nn.1-6 head / R n.6 tail + nn.7-11; n.6 runs over the gutter, n.11 over the PAGE (its tail heads p.189's body register). Plate-counted at bon-vit-c18-24 (2026-12-01).
    189: 6,  # FIRST (body) register, all vit-c18-24 (Cap. XXIV paras 3-4, the genuine end, Amen n.6 at ~0.29): L block opens with p.188 n.11's tail, then nn.1-4 head / R n.4 tail + nn.5-6; n.4 runs over the gutter. The SECOND register (Notae ad additamenta, p189a nn.1-8, under the centred heading ~0.86) is bon-vit-add1-3's, to be entered as "189a": 8. Plate-counted at bon-vit-c18-24 (2026-12-01).
    "189a": 8,  # SECOND register (Notae ad additamenta), all vit-add1-3 (Add. I): n.1 on the ADDITAMENTUM I heading, nn.2-8 paras 20-21; L nn.1-4 / R nn.5-8; no runover. Plate-counted at bon-vit-add1-3 (2026-12-01).
    190: 17, # vit-add1-3; Add. I/II split 3/14 (n.4 on the ADDITAMENTUM II heading); L nn.1-8 / R nn.9-17; no runover. Plate-counted at bon-vit-add1-3 (2026-12-01).
    191: 18, # vit-add1-3; Add. II/III split 3/15 (n.4 on the ADDITAMENTUM III heading; n.13 on Caput XI's subtitle); L nn.1-9 / R nn.10-18; no runover; leaf edge (Add. IV heads p.192). Plate-counted at bon-vit-add1-3 (2026-12-01).
    192: 16, # vit-add4-n50-63; ADDITAMENTUM IV heads the leaf (n.1 on the heading; leaf edge from p.191), opening + para 50, Caput XVI (n.11 on its subtitle), XVII (n.16 on its subtitle); L block nn.1-9 head / R n.9 tail + nn.10-16; n.9 runs over the gutter. Plate-counted at bon-vit-add4-n50-63 (2026-12-01).
    193: 17, # vit-add4-n50-63; Caput XVII paras 53-56; L block nn.1-8 / R nn.9-17; no runover. Plate-counted at bon-vit-add4-n50-63 (2026-12-01).
    194: 18, # vit-add4-n50-63; Caput XVII paras 56-58; L block nn.1-8 head / R n.8 tail + nn.9-18; n.8 runs over the gutter. Plate-counted at bon-vit-add4-n50-63 (2026-12-01).
    195: 19, # vit-add4-n50-63; Caput XVII paras 58-61, Caput XVIII (n.19 on its subtitle); L block nn.1-10 head / R n.10 tail + nn.11-19; n.10 runs over the gutter. Plate-counted at bon-vit-add4-n50-63 (2026-12-01).
    196: 14, # BOUNDARY LEAF Caput XVIII/XIX (Add. IV a/b): nn.1-6 are vit-add4-n50-63's (Caput XVIII paras 62-63, left column to ~0.60); nn.7-14 vit-add4-n64-79's (n.7 on Caput XIX's subtitle, nn.8-14 paras 64-65). L block nn.1-6 / R nn.7-14; no runover. Plate-counted at bon-vit-add4-n50-63, confirmed at bon-vit-add4-n64-79 (2026-12-01).
    197: 17, # vit-add4-n64-79; Caput XIX paras 65-68; L block nn.1-9 / R nn.10-17; no runover. Plate-counted at bon-vit-add4-n64-79 (2026-12-01).
    198: 18, # vit-add4-n64-79; Caput XIX para 68 end, Caput XX (n.1 on its subtitle), XXI (n.4 on its subtitle) paras 69-72; L block nn.1-10 / R nn.11-18; no runover. Plate-counted at bon-vit-add4-n64-79 (2026-12-01).
    199: 17, # vit-add4-n64-79; Caput XXII (n.1 on its subtitle) paras 73-75, Caput XXIII (n.15 inside its subtitle, on corrodunt) para 76; L block nn.1-9 / R nn.10-17; no runover. Plate-counted at bon-vit-add4-n64-79 (2026-12-01).
    200: 20, # vit-add4-n64-79; Caput XXIII paras 76-79; L block nn.1-11 / R nn.12-20; no runover. Plate-counted at bon-vit-add4-n64-79 (2026-12-01).
    201: 18, # BOUNDARY LEAF Caput XXIII/XXIV (Add. IV b/c): nn.1-6 are vit-add4-n64-79's (para 79, left column to ~0.50); nn.7-18 vit-add4-n80-92's (n.7 on Caput XXIV's subtitle, nn.8-14 paras 80-81, n.15 on Caput XXV's subtitle, nn.16-18 para 82). L block nn.1-9 + n.10 head / R n.10 tail + nn.11-18; n.10 runs over the gutter (vit-add4-n80-92's ledger line). Plate-counted at bon-vit-add4-n64-79, confirmed at bon-vit-add4-n80-92 (2026-12-01).
    202: 19, # vit-add4-n80-92; Caput XXV paras 82-84; L block nn.1-11 + n.12 head / R n.12 tail + nn.13-19; n.12 runs over the gutter. Plate-counted at bon-vit-add4-n80-92 (2026-12-01).
    203: 18, # vit-add4-n80-92; Caput XXV para 84 end, Caput XXVI (n.2 on its subtitle) paras 85-86; L block nn.1-11 / R nn.12-18; no runover. Plate-counted at bon-vit-add4-n80-92 (2026-12-01).
    204: 13, # vit-add4-n80-92; Caput XXVI paras 86-87, Caput XXVII (n.9 on its subtitle) paras 88-89; L block nn.1-8 / R nn.9-13; no runover. Plate-counted at bon-vit-add4-n80-92 (2026-12-01).
    205: 16, # vit-add4-n80-92; Caput XXVII paras 89-92; L block nn.1-8 + n.9 head / R n.9 tail + nn.10-16; n.9 runs over the gutter. Plate-counted at bon-vit-add4-n80-92 (2026-12-01).
    206: 16, # BOUNDARY LEAF Caput XXVII/XXVIII (Add. IV c/d): nn.1-3 are vit-add4-n80-92's (para 92, left column to ~0.39); nn.4-16 vit-add4-n93-107's (n.4 on Caput XXVIII's subtitle, nn.5-16 paras 93-95). L block nn.1-8 / R nn.9-16; no runover. Plate-counted at bon-vit-add4-n80-92, confirmed at bon-vit-add4-n93-107 (2026-12-01).
    207: 17, # vit-add4-n93-107; Caput XXVIII paras 95-97, Caput XXIX (n.14 on its subtitle) para 98; L block nn.1-8 / R nn.9-17; no runover. Plate-counted at bon-vit-add4-n93-107 (2026-12-01).
    208: 18, # vit-add4-n93-107; Caput XXIX paras 98-101; L block nn.1-9 / R nn.10-18; no runover. Plate-counted at bon-vit-add4-n93-107 (2026-12-01).
    209: 19, # vit-add4-n93-107; Caput XXIX paras 101-103, Caput XXX (n.14 inside its subtitle, on nostri) paras 104-105; L block nn.1-10 / R nn.11-19; no runover. nn.16 and 19 print as "10" (worn 6/9); fixed by sequence and by the note. Plate-counted at bon-vit-add4-n93-107 (2026-12-01).
    210: 18, # vit-add4-n93-107; Caput XXX paras 105-107; L block nn.1-10 / R nn.11-18; no runover. Plate-counted at bon-vit-add4-n93-107 (2026-12-01).
    211: 17, # BOUNDARY LEAF Caput XXX/XXXI (Add. IV d/e): nn.1-6 are vit-add4-n93-107's (para 107, left column to ~0.52); nn.7-17 vit-add4-n108-120's (n.7 on Caput XXXI's subtitle, nn.8-17 para 108). L block nn.1-10 / R nn.11-17; no runover. Plate-counted at bon-vit-add4-n93-107, confirmed at bon-vit-add4-n108-120 (2026-12-01).
    212: 14, # vit-add4-n108-120; Caput XXXI paras 108-111; L block nn.1-7 / R nn.8-14; no runover. Plate-counted at bon-vit-add4-n108-120 (2026-12-01).
    213: 17, # vit-add4-n108-120; Caput XXXI paras 111-114; L block nn.1-9 / R nn.10-17; no runover. Plate-counted at bon-vit-add4-n108-120 (2026-12-01).
    214: 14, # vit-add4-n108-120; Caput XXXI paras 114-115, Caput XXXII (n.10 on its subtitle) para 116; L block nn.1-7 / R nn.8-14; no runover. Plate-counted at bon-vit-add4-n108-120 (2026-12-01).
    215: 13, # vit-add4-n108-120; Caput XXXII paras 117-119; L block nn.1-5 + n.6 head / R n.6 tail + nn.7-13; n.6 runs over the gutter. Plate-counted at bon-vit-add4-n108-120 (2026-12-01).
    216: 11, # BOUNDARY LEAF Add. IV / Add. V: nn.1-6 are vit-add4-n108-120's (paras 119-120, both columns to ~0.43); nn.7-11 vit-add5's (n.7 on the full-measure ADDITAMENTUM V heading, n.8 on Caput XLII's subtitle, nn.9-11 paras 134-135). L block nn.1-5 / R nn.6-11; no runover. Plate-counted at bon-vit-add4-n108-120, confirmed at bon-vit-add5 (2026-12-01).
    217: 13, # vit-add5; Caput XLII paras 135-137 (the Lucan Pharsalia IV 373-381 block); L block nn.1-7 / R nn.7 tail + 8-13; n.7 runs over the gutter. Plate-counted at bon-vit-add5 (2026-12-01).
    218: 14, # vit-add5; Caput XLII paras 138-140, Caput XLIII (n.13 on its subtitle) para 141; L block nn.1-6 / R nn.7-14; no runover. Plate-counted at bon-vit-add5 (2026-12-01).
    219: 15, # vit-add5; Caput XLIII paras 141-144; L block nn.1-8 / R nn.9-15; no runover. Plate-counted at bon-vit-add5 (2026-12-01).
    220: 14, # vit-add5; Caput XLIII paras 144-147; L block nn.1-6 / R nn.7-14; no runover. Plate-counted at bon-vit-add5 (2026-12-01).
    221: 17, # BOUNDARY LEAF Add. V / Add. VI: nn.1-14 are vit-add5's (para 148, Caput XLIV with n.9 on its subtitle, para 149 to ~0.52 of the right column); nn.15-17 vit-add6-n153-159's (n.15 on the full-measure ADDITAMENTUM VI heading, nn.16-17 para 153). L block nn.1-9 / R nn.10-17; no runover. Plate-counted at bon-vit-add5, confirmed at bon-vit-add6-n153-159 (2026-12-01).
    222: 16, # vit-add6-n153-159; paras 153-157, Caput XLV (n.12 on its subtitle); L block nn.1-6 / R nn.7-16; no runover. Plate-counted at bon-vit-add6-n153-159 (2026-12-01).
    223: 17, # BOUNDARY LEAF Caput XLV / XLVI (Add. VI a/b): nn.1-16 are vit-add6-n153-159's (paras 157-159, right column to ~0.62); n.17 vit-add6-n160-177's (on Caput XLVI's subtitle). L block nn.1-7 / R nn.8-17; no runover. Plate-counted at bon-vit-add6-n153-159, confirmed at bon-vit-add6-n160-177 (2026-12-01).
    224: 15, # vit-add6-n160-177; paras 160-163; L block nn.1-8 / R nn.8-15; n.8 runs over the gutter. Plate-counted at bon-vit-add6-n160-177 (2026-12-01).
    225: 13, # vit-add6-n160-177; paras 163-167; L block nn.1-6 / R nn.7-13; no runover. Plate-counted at bon-vit-add6-n160-177 (2026-12-01).
    226: 15, # vit-add6-n160-177; paras 167-170; L block nn.1-9 / R nn.9-15; n.9 runs over the gutter. Plate-counted at bon-vit-add6-n160-177 (2026-12-01).
    227: 15, # vit-add6-n160-177; paras 170-173; L block nn.1-6 / R nn.7-15; no runover. Plate-counted at bon-vit-add6-n160-177 (2026-12-01).
    228: 15, # vit-add6-n160-177; paras 173-176; L block nn.1-6 / R nn.7-15; no runover. Plate-counted at bon-vit-add6-n160-177 (2026-12-01).
    229: 5, # vit-add6-n160-177; paras 176-177 and cod. A's Explicit (n.5); L block nn.1-3 / R nn.3-5; n.3 runs over the gutter. The work's last page (p. 230 blank). Plate-counted at bon-vit-add6-n160-177 (2026-12-01).
    233: 5, # apol-prol; Prologus heading n.1 (the editors' scholion) + nn.2-5 in para 1; L block n.1 head / R n.1 tail + nn.2-5; n.1 runs over the gutter. Work-opening leaf. Plate-counted at bon-apol-prol (2026-12-03).
    234: 6, # apol-prol; Prologus paras 2-3 + capitula table; L block nn.1-4 / R nn.5-6; no runover. p. 235 opens Cap. I. Plate-counted at bon-apol-prol (2026-12-03).
    235: 8, # apol-c1; Cap. I opens at the head of the leaf (CAPITULUM I. + subtitle unanchored), paras 1-3; anchors L 1-4 / R 5-8; L block nn.1-7 / R n.8; no runover. Plate-counted at bon-apol-c1 (2026-12-03).
    236: 10, # apol-c1; paras 3-6; L block nn.1-7 / R nn.8-10; no runover. Plate-counted at bon-apol-c1 (2026-12-03).
    237: 9, # apol-c1; paras 6-7; L block nn.1-6 / R nn.7-9; no runover. Plate-counted at bon-apol-c1 (2026-12-03).
    238: 11, # apol-c1; paras 7-10; L block nn.1-7 / R nn.8-11; no runover. Plate-counted at bon-apol-c1 (2026-12-03).
    239: 9, # BOUNDARY LEAF Cap. I/II: nn.1-5 are apol-c1's (paras 10-11, left column to ~0.52; Cap. I ends *quam subiecti.*); nn.6-9 are apol-c2's (n.6 anchors Cap. II para 1 *sententias*, nn.7-9 paras 1-2); L block nn.1-8 head / R n.8 tail + n.9, n.8 (Gregory, Moral. XXI) runs over the gutter and is c2's. Plate-counted at bon-apol-c1 (2026-12-03).
    240: 13, # apol-c2; paras 2-6; L block nn.1-7 head / R n.7 tail + nn.8-13; n.7 (Augustine, Soliloq.) runs over the gutter. Plate-counted at bon-apol-c2 (2026-12-03).
    241: 8, # apol-c2; paras 6-9; L block nn.1-3 head / R n.3 tail + nn.4-8; n.3 (Glossa on I Cor. 6, 7) runs over the gutter; nn.6 and 7 print on one line. Plate-counted at bon-apol-c2 (2026-12-03).
    242: 13, # apol-c2; paras 9-12; L block nn.1-6 / R nn.7-13; no runover. Plate-counted at bon-apol-c2 (2026-12-03).
    243: 11, # apol-c2; paras 12-15; L block nn.1-5 / R nn.6-11; no runover. Plate-counted at bon-apol-c2 (2026-12-03).
    244: 10, # BOUNDARY LEAF Cap. II/III: nn.1-8 are apol-c2's (para 15 to its end *nulla tamen est infectus labe peccati.*, right column ~0.475); nn.9-10 are apol-c3's (n.9 anchors Cap. III para 1 *quidve*, n.10 para 2 *reducit*); L block nn.1-4 / R nn.5-10, no runover. Cap. III opens mid-leaf at ~0.52. Plate-counted at bon-apol-c2 (2026-12-03).
    245: 10, # apol-c3; paras 2-6; L block nn.1-6 / R nn.7-10; no runover. Plate-counted at bon-apol-c3 (2026-12-03).
    246: 10, # apol-c3; paras 6-10; L block nn.1-5 head / R n.5 tail + nn.6-10; n.5 (Luke 6, 40 with Bonav., Comment. in Luc.) runs over the gutter. Plate-counted at bon-apol-c3 (2026-12-03).
    247: 11, # apol-c3; paras 10-13; L block nn.1-7 head / R n.7 tail + nn.8-11; n.7 (Psalm. 131, 2) runs over the gutter. Plate-counted at bon-apol-c3 (2026-12-03).
    248: 12, # apol-c3; paras 13-17; L block nn.1-3 / R nn.4-12, no runover. Plate-counted at bon-apol-c3 (2026-12-03).
    249: 10, # apol-c3; paras 17-19; L block nn.1-4 / R nn.5-10, no runover; footer carries signature mark `S. Bonav. - Tom. VIII.` + `32`, not a note. Plate-counted at bon-apol-c3 (2026-12-03).
    250: 11, # apol-c3; paras 19-23; L block nn.1-7 head / R n.7 tail + nn.8-11; n.7 (Dionys., de Eccl. Hier.) runs over the gutter. Plate-counted at bon-apol-c3 (2026-12-03).
    251: 13, # apol-c3; paras 23-26; L block nn.1-6 / R nn.7-13, no runover. Plate-counted at bon-apol-c3 (2026-12-03).
    252: 10, # BOUNDARY LEAF Cap. III/IV: NONE of the ten is apol-c3's. Cap. III closes in the top six lines (para 26 to *vel ex protervitate contempsit.*, ~0.18) with no anchor; `Capitulum IV.` stands full measure at ~0.18 and ALL ten notes are apol-c4's by body anchor (n.1 anchors Cap. IV para 1 *munitum*); L block nn.1-6 head / R n.6 tail + nn.7-10; n.6 (Glossa on Phil. 1, 23, Petrus Lombardus) runs over the gutter. Plate-counted at bon-apol-c3 (2026-12-03).
    253: 12, # apol-c4; paras 2-6; L block nn.1-7 head / R n.7 tail + nn.8-12; n.7 (Augustine, Enarrat. in Ps. 93) runs over the gutter. Plate-counted at bon-apol-c4 (2026-12-03).
    254: 10, # apol-c4; paras 6-10; L block nn.1-6 / R nn.7-10; no runover. Plate-counted at bon-apol-c4 (2026-12-03).
    255: 6, # apol-c4; paras 10-14; L block nn.1-4 head / R n.4 tail + nn.5-6; n.4 (Ambrose, Epist. 21, Peter's flight) runs over the gutter. Plate-counted at bon-apol-c4 (2026-12-03).
    256: 8, # apol-c4; paras 14-18; L block nn.1-4 head / R n.4 tail + nn.5-8; n.4 (Bede/Glossa on Matt. 26, 56) runs over the gutter. Plate-counted at bon-apol-c4 (2026-12-03).
    257: 8, # BOUNDARY LEAF Cap. IV/V: nn.1-6 are apol-c4's (paras 18 tail-20, Cap. IV closes at *ad ima.* in the right column ~0.53; n.1 anchors para 18 *erat*, n.6 para 20 *superius*); nn.7-8 are apol-c5's (n.7 anchors Cap. V para 1 *Lucas*, n.8 *Corinthios*); `Capitulum V.` stands full measure at ~0.53; L block nn.1-7 head / R n.7 tail + n.8; n.7 (Glossa ordinaria on Luc. 1, 15) runs over the gutter and is c5's. Footer carries signature mark `S. Bonav. - Tom. VIII.` + `33`, not a note. Plate-counted at bon-apol-c4 (2026-12-03).
    258: 14, # apol-c5; paras 1-4; L block nn.1-7 / R nn.8-14; no runover. Plate-counted at bon-apol-c5 (2026-12-03).
    259: 11, # apol-c5; paras 4-8; L block nn.1-7 head / R n.7 tail + nn.8-11; n.7 (Glossa interlinearis on 1 Cor. 8, 8) runs over the gutter. Plate-counted at bon-apol-c5 (2026-12-03).
    260: 11, # apol-c5; paras 8-11; L block nn.1-6 head / R n.6 tail + nn.7-11; n.6 (the codices note on iucunda) runs over the gutter. Plate-counted at bon-apol-c5 (2026-12-03).
    261: 10, # apol-c5; paras 12-14; L block nn.1-4 / R nn.5-10; no runover. Plate-counted at bon-apol-c5 (2026-12-03).
    262: 9, # apol-c5; paras 15-18; L block nn.1-5 head / R n.5 tail + nn.6-9; n.5 (Augustine, Conf. X c. 31) runs over the gutter. Plate-counted at bon-apol-c5 (2026-12-03).
    263: 11, # apol-c5; paras 18-21; L block nn.1-4 / R nn.5-11; no runover. Plate-counted at bon-apol-c5 (2026-12-03).
    264: 11, # apol-c5; paras 21-25; L block nn.1-8 / R nn.9-11; no runover. Plate-counted at bon-apol-c5 (2026-12-03).
    265: 12, # apol-c5; paras 25-30; L block nn.1-7 head / R n.7 tail + nn.8-12; n.7 (Augustine's passage, De doctr. christ.) runs over the gutter. Footer carries signature mark `S. Bonav. - Tom. VIII.` + `34`, not a note. Plate-counted at bon-apol-c5 (2026-12-03).
    266: 8, # BOUNDARY LEAF Cap. V/VI: nn.1-4 are apol-c5's (paras 30-31, Cap. V closes at *semetipsum prius ipse configit.* ~0.40; n.1 anchors para 30 *carnis*, n.4 para 31 *doloso*); nn.5-8 are apol-c6's (n.5 anchors Cap. VI para 1 *novae*, n.6 *praedicans*, n.7 *eum*, n.8 *circumstantiarum*); `Capitulum VI.` stands full measure at ~0.42; L block nn.1-6 head / R n.6 tail + nn.7-8; n.6 (Secundum A fuit vel Fr. Robertus de Vegli...) runs over the gutter and is c6's. Plate-counted at bon-apol-c5 (2026-12-03).
    267: 8, # apol-c6; paras 2-6; L block nn.1-6 head / R n.6 tail + nn.7-8; n.6 (Ioan. 14, 28 ... III. Sent. d. 17) runs over the gutter. Plate-counted at bon-apol-c6 (2026-12-03).
    268: 10, # apol-c6; paras 6-9; L block nn.1-5 / R nn.6-10; no runover. Plate-counted at bon-apol-c6 (2026-12-03).
    269: 9, # apol-c6; paras 9-12; L block nn.1-5 head / R n.5 tail + nn.6-9; n.5 (the two Glossae on Matth. 4) runs over the gutter. Plate-counted at bon-apol-c6 (2026-12-03).
    270: 9, # apol-c6; paras 12-16; L block nn.1-8 head / R n.8 tail + n.9; n.8 (Dan. 3, 92 and the original text's variants) runs over the gutter. Plate-counted at bon-apol-c6 (2026-12-03).
    271: 9, # apol-c6; paras 16-20; L block nn.1-5 / R nn.6-9; no runover. Cap. VI closes at *... in posterum gaudeamus.*; p. 272 opens Cap. VII (not yet counted). Plate-counted at bon-apol-c6 (2026-12-03).
    272: 11, # apol-c7-a; paras 1-3; L block nn.1-7 + n.8 head / R n.8 tail + nn.9-11; n.8 (Bernard, Serm. 1 in Festo omnium Sanct.) runs over the gutter. Cap. VII opens at the head of the leaf (`Capitulum VII.` + two-line subtitle unanchored). Plate-counted at bon-apol-c7-a (2026-12-03).
    273: 9, # apol-c7-a; paras 3-6; L block nn.1-6 / R nn.7-9; no runover. Footer signature mark `S. Bonav. - Tom. VIII.` + `35`, not a note. Plate-counted at bon-apol-c7-a (2026-12-03).
    274: 12, # apol-c7-a; paras 6-8; L block nn.1-5 / R nn.6-12; no runover. Plate-counted at bon-apol-c7-a (2026-12-03).
    275: 11, # apol-c7-a; paras 8-11; L block nn.1-7 / R nn.8-11; no runover. Plate-counted at bon-apol-c7-a (2026-12-03).
    276: 12, # apol-c7-a; paras 11-14; L block nn.1-5 + n.6 head / R n.6 tail + nn.7-12; n.6 (Rabanus on Matth. 19, 21) runs over the gutter. Plate-counted at bon-apol-c7-a (2026-12-03).
    277: 11, # apol-c7-a; paras 15-17; L block nn.1-3 + n.4 head / R n.4 tail + nn.5-11; n.4 (Bernard, Declamationes VIII) runs over the gutter; n.11 (Chrysostom on Matth., textual note) runs over the PAGE into p. 278's footer. Plate-counted at bon-apol-c7-a (2026-12-03).
    278: 6, # apol-c7-a; paras 17-20; footer opens with the tail of p. 277 n.11, then nn.1-3 + n.4 head (L) / n.4 tail + nn.5-6 (R); n.4 (Gregory's Dialogues, Isaac) runs over the gutter. Plate-counted at bon-apol-c7-a (2026-12-03).
    279: 9, # BOUNDARY LEAF Cap. VII first/second half (cut at para 20/21): nn.1-4 are apol-c7-a's (para 20: n.1 *textus*, n.2 *Beda*, n.3 *Lucae*, n.4 *Rabanus*); nn.5-9 are apol-c7-b's (para 21 n.5 *Nepotianum*, n.6 *homilia*; para 22 n.7 *Nepotianum*, n.8 *Heliodorum*, n.9 *Simonis et Iesu*); para 20 ends *... intelligentia sane capiatur.* at the head of the right column, para 21 begins directly beneath it; L block nn.1-6 / R nn.7-9; no runover. Plate-counted at bon-apol-c7-a (2026-12-03). Re-derived on the plate at bon-apol-c7-b (2026-12-03): nn.5-9 owned by c7-b as forwarded; no runover.
    280: 11, # apol-c7-b; paras 22-25; L block nn.1-6 + n.7 head / R n.7 tail + nn.8-11; n.7 (Ambrose, De Officiis II c.26 n.132) runs over the gutter. Plate-counted at bon-apol-c7-b (2026-12-03).
    281: 12, # apol-c7-b; paras 25-29; L block nn.1-6 head / R n.6 tail + nn.7-12; n.6 (Gregory, Moralia V; Bonav. IV Sent. d.15) runs over the gutter; footer signature mark `S. Bonav. - Tom. VIII.` + `36`, not a note. Plate-counted at bon-apol-c7-b (2026-12-03).
    282: 11, # apol-c7-b; paras 29-31; L block nn.1-6 head / R n.6 tail + nn.7-11; n.6 (Augustine contra Adimantum c.18) runs over the gutter. Plate-counted at bon-apol-c7-b (2026-12-03).
    283: 14, # apol-c7-b; paras 31-34; L block nn.1-7 head / R n.7 tail + nn.8-14; n.7 (Abdias, historia certaminis Apostolorum) runs over the gutter. Plate-counted at bon-apol-c7-b (2026-12-03).
    284: 9, # apol-c7-b; paras 34-38; L block nn.1-6 head / R n.6 tail + nn.7-9; n.6 (Chrysostom hom. 64 on John) runs over the gutter. Plate-counted at bon-apol-c7-b (2026-12-03).
    285: 9, # apol-c7-b; paras 38-40; L block nn.1-5 head / R n.5 tail + nn.6-9; n.5 (Bede on Luke 22) runs over the gutter. Plate-counted at bon-apol-c7-b (2026-12-03).
    286: 10, # BOUNDARY LEAF Cap. VII / Cap. VIII: nn.1-2 are apol-c7-b's (para 40: n.1 *extremis*, n.2 *qui ait*; Cap. VII closes in the three-line strip at the head of the leaf); nn.3-10 are apol-c8's (para 1 n.3 *odibile bonum* onward; n.5 and n.6 and n.8 cite back to pp. 233-235 and 279); L block nn.1-5 / R nn.6-10; no runover seen. Plate-counted at bon-apol-c7-b (2026-12-03).
    287: 11, # apol-c8; paras 3-5; L block nn.1-5 + n.6 head / R n.6 tail + nn.7-11; n.6 (Ezechiel 45, Gregory II Homil. in Ezech.) runs over the gutter. Plate-counted at bon-apol-c8 (2026-12-03).
    288: 11, # apol-c8; paras 5-8; L block nn.1-5 + n.6 head / R n.6 tail + nn.7-11; n.6 (Matth. 19, 27 / Baruch 3, 38) runs over the gutter. Plate-counted at bon-apol-c8 (2026-12-03).
    289: 12, # apol-c8; paras 8-11; L block nn.1-6 + n.7 head / R n.7 tail + nn.8-12; n.7 (Ambrose, De Officiis III c.2 n.9) runs over the gutter; footer signature mark `S. Bonav. - Tom. VIII.` + `37`, not a note. Plate-counted at bon-apol-c8 (2026-12-03).
    290: 10, # apol-c8; paras 11-14; L block nn.1-4 + n.5 head / R n.5 tail + nn.6-10; n.5 (Ambrose cited above n.9, Eccle. 7, 12, editions' readings) runs over the gutter. Plate-counted at bon-apol-c8 (2026-12-03).
    291: 15, # apol-c8; paras 15-17; L block nn.1-7 / R nn.8-15; n.15 (Isai. 24, 2, textus originalis) runs over the PAGE into the head of p. 292's footer. Plate-counted at bon-apol-c8 (2026-12-03).
    292: 12, # apol-c8; paras 17-19; footer opens with the tail of p. 291 n.15 (not counted here), then L block nn.1-5 head / R n.5 tail + nn.6-12; n.5 (Ambrose Libr. I c.30 n.154, 2 Cor. 8, 15) runs over the gutter. Plate-counted at bon-apol-c8 (2026-12-03).
    293: 12, # apol-c8; paras 19-22; L block nn.1-5 / R nn.6-12; no runover. Plate-counted at bon-apol-c8 (2026-12-03).
    294: 7, # BOUNDARY LEAF Cap. VIII / Cap. IX: nn.1-4 are apol-c8's (para 22 n.1 *Maria*; para 23 n.2 *dicebat*, n.3 *ibidem*, n.4 *diripi*; Cap. VIII closes at *... sed illicitum rapere aliena.* ~0.43 of the leaf); nn.5-7 are apol-c9's (para 1 n.5 *Dei*, para 1 n.6 *mortem*, para 2 n.7 *sunt*); `Capitulum IX.` stands full measure at ~0.46; L block nn.1-2 / R nn.3-7; no runover. Plate-counted at bon-apol-c8 (2026-12-03); nn.5-7 re-derived at bon-apol-c9 (2026-12-03).
    295: 15, # apol-c9; paras 2-5; L block nn.1-8 / R nn.9-15; no runover. Plate-counted at bon-apol-c9 (2026-12-03).
    296: 15, # apol-c9; paras 5-9; L block nn.1-7 / R nn.8-15; no runover. Plate-counted at bon-apol-c9 (2026-12-03).
    297: 8, # apol-c9; paras 9-11; L block nn.1-5 / R nn.6-8; no runover; footer signature mark `S. Bonav. - Tom. VIII.` + `38`, not a note. Plate-counted at bon-apol-c9 (2026-12-03).
    298: 11, # apol-c9; paras 11-15; L block nn.1-5 + n.6 head / R n.6 tail + nn.7-11; n.6 (textus originalis, Dan. 3, 87) runs over the gutter. Plate-counted at bon-apol-c9 (2026-12-03).
    299: 13, # apol-c9; paras 15-17; L block nn.1-8 head / R n.8 tail + nn.9-13; n.8 (IV. Reg. 1, 8 and 2, 13) runs over the gutter. Plate-counted at bon-apol-c9 (2026-12-03).
    300: 10, # apol-c9; paras 17-19; L block nn.1-8 head / R n.8 tail + nn.9-10; n.8 (Declamationes de colloquio Simonis cum Iesu, XXXVI. n.42 / XL. n.49) runs over the gutter. Plate-counted at bon-apol-c9 (2026-12-03).
    301: 9, # apol-c9; paras 20-22; L block nn.1-5 head / R n.5 tail + nn.6-9; n.5 (Eusebius, Cap. 37) runs over the gutter. Plate-counted at bon-apol-c9 (2026-12-03).
    302: 11, # apol-c9; paras 22-26; L block nn.1-6 head / R n.6 tail + nn.7-11; n.6 (Greek, neminem aversans) runs over the gutter. Plate-counted at bon-apol-c9 (2026-12-03).
    303: 9, # apol-c9; paras 26-29; L block nn.1-4 head / R n.4 tail + nn.5-9; n.4 (textus originalis on Chrysostom hom. 38) runs over the gutter. Plate-counted at bon-apol-c9 (2026-12-03).
    304: 10, # BOUNDARY LEAF Cap. IX / Cap. X: n.1 is apol-c9's (para 29 n.1 *latronum*, Matth. 21, 13; Cap. IX closes at *... assumamus armaturam.* ~0.12 of the leaf); nn.2-10 are apol-c10's (para 1 n.2 *cupiditas* onward; to be re-derived there); `Capitulum X.` stands full measure at ~0.21. Plate-counted at bon-apol-c9 (2026-12-03). nn.2-10 re-derived at bon-apol-c10 (2026-12-03): n.2 *cupiditas*, n.3 *mortem*, n.4 *tribuit*, n.5/n.6 *magistrum* x2, n.7 *perversum*, n.8 *superstitiosa*, n.9 *consequentis*, n.10 *dixit*; L block nn.1-5 / R nn.6-10; no runover.
    305: 11, # apol-c10; paras 4-5; L block nn.1-6 head / R n.6 tail + nn.7-11; n.6 (Faustus, quotidiano con- | tentus cibo) runs over the gutter. Plate-counted at bon-apol-c10 (2026-12-03).
    306: 15, # apol-c10; paras 5-8; L block nn.1-9 head / R n.9 tail + nn.10-15; n.9 (Luc. 3, 17, arborum posita est) runs over the gutter. Plate-counted at bon-apol-c10 (2026-12-03).
    307: 13, # apol-c10; paras 8-9; L block nn.1-8 head / R n.8 tail + nn.9-13; n.8 (Gregory Nazianzen Orat. 6, post silentium, | praesente patre) runs over the gutter. Plate-counted at bon-apol-c10 (2026-12-03).
    308: 10, # apol-c10; paras 9-12; L block nn.1-7 head / R n.7 tail + nn.8-10; n.7 (Can. 57, a successori- | bus placuit custodiri) runs over the gutter. Plate-counted at bon-apol-c10 (2026-12-03).
    309: 11, # apol-c10; paras 12-16 (the four communitates); L block nn.1-4 / R nn.5-11; no runover. Plate-counted at bon-apol-c10 (2026-12-03).
    310: 9, # BOUNDARY LEAF Cap. X / Cap. XI: nn.1-9 are ALL apol-c10's by body anchor (paras 16-19: quia, communitate, ecclesiasticae, carnalis, praedicat, contentus, mendacium, primae, requirat); Cap. X closes at *... ab erroris devio revocare.* ~0.60 of the leaf; `Capitulum XI.` stands full measure at ~0.68; no Cap. XI anchor on p.310 (para 1 carries none), so c11 starts p.311 at n.1; L block nn.1-6 head / R n.6 tail + nn.7-9; n.6 (1 Tim. 6, 8, et quibus | tegamur) runs over the gutter. Plate-counted at bon-apol-c10 (2026-12-03).
    311: 12, # apol-c11; paras 1-4; L block nn.1-5 / R nn.6-12 (n.6 anchors in the L column); no runover. Plate-counted at bon-apol-c11 (2026-12-03).
    312: 7, # apol-c11; paras 4-7; L block nn.1-5 head / R n.5 tail + nn.6-7; n.5 (Digest, essent proprie- | tates) runs over the gutter. Plate-counted at bon-apol-c11 (2026-12-03).
    313: 12, # apol-c11; paras 8-11; L block nn.1-6 / R nn.7-12; no runover. Plate-counted at bon-apol-c11 (2026-12-03).
    314: 10, # apol-c11; paras 11-14; L block nn.1-3 / R nn.4-10 (nn.4-5 anchor in the L column); no runover. Plate-counted at bon-apol-c11 (2026-12-03).
    315: 11, # apol-c11; paras 14-17; L block nn.1-5 head / R n.5 tail + nn.6-11; n.5 (edd. Quod, verum etiam uni- | versalem) runs over the gutter. Plate-counted at bon-apol-c11 (2026-12-03).
    316: 12, # BOUNDARY LEAF Cap. XI / Cap. XII: nn.1-6 are apol-c11's by body anchor (humilitas, textum, columbarum, spiritu, fovere, fiat); Cap. XI closes at *... et spiritus salvus fiat* ~0.27 of the leaf; `Capitulum XII.` stands full measure at ~0.30; nn.7-12 are apol-c12-a's (para 1 n.7 antiquus, n.8 quam, n.9 nodos, n.10 excrescent; para 2 n.11 quarto, n.12 suae); L block nn.1-7 / R n.7 tail + nn.8-12; n.7 (Gen. 3, 1 / Exod. 1, 22) runs over the gutter. Plate-counted at bon-apol-c11 (2026-12-03); nn.7-12 re-derived (owner, anchors, digits, n.7 gutter runover) at bon-apol-c12-a (2026-12-03).
    317: 14, # apol-c12-a; paras 3-5; L block nn.1-10 / R nn.11-14; no runover (n.9 `Cap. 5, 1.` shares the line of n.8's end). Plate-counted at bon-apol-c12-a (2026-12-03).
    318: 14, # apol-c12-a; paras 5-8; L block nn.1-8 / R nn.9-14; no runover (n.2 shares the line of n.1). Plate-counted at bon-apol-c12-a (2026-12-03).
    319: 9, # apol-c12-a; paras 8-11; L block nn.1-6 head / R n.6 tail + nn.7-9; n.6 (Jerome / Gratian on monachus, haec etymologia | nominis monachi) runs over the gutter; n.9 (Du Cange on gyrovagues and sarabaites) breaks off at the foot of the right block, quod isti monachi Aegyptiorum, and runs over the PAGE into p.320's footer. Plate-counted at bon-apol-c12-a (2026-12-03).
    320: 14, # apol-c12-a; paras 11-14; footer opens with the tail of p.319 n.9 (lingua sarabaitae, sive remobothitae nuncupantur ... Vide Bonav., Qq. disput. de Perfect. evang. q. 2. a. 3. ad 12.), then L block nn.1-7 / R nn.8-14; no gutter runover; n.7 `Num. 3. seqq.` is a bare Num. = internal back-reference to para 3 ff. Plate-counted at bon-apol-c12-a (2026-12-03).
    321: 8, # apol-c12-a; paras 14-17; L block nn.1-3 / R nn.4-8; no runover; footer signatures `S. Bonav. - Tom. VIII.` and `41` are the printer's, not notes. Plate-counted at bon-apol-c12-a (2026-12-03).
    322: 12, # apol-c12-a; paras 17-20; L block nn.1-5 head / R n.5 tail + nn.6-12; n.5 (Aristotle, Ethics II c. 7: Vocatur poli- | tica) runs over the gutter. Plate-counted at bon-apol-c12-a (2026-12-03).
    323: 13, # BOUNDARY LEAF Cap. XII first/second half (cut at para 20/21): nn.1-6 are apol-c12-a's by body anchor (para 20: recedat, Canticis, Lucinium, Timotheum, Iesus, Laudibus); nn.7-13 are apol-c12-b's (para 21 n.7 purgati ... para 22 n.13 Beda; PENDING cleared at bon-apol-c12-b); para 20 ends *... de excessu vitioso culpare.* in the left column (~0.66), para 21 begins directly beneath; L block nn.1-7 head / R n.7 tail + nn.8-13; n.7 (Macrobius / Plotinus, collat. 6. n. 27- | 31) runs over the gutter and is apol-c12-b's. Plate-counted at bon-apol-c12-a (2026-12-03).
    324: 9, # apol-c12-b; paras 21-24; L block nn.1-5 head / R n.5 tail + nn.6-9; n.5 (Cyprian / Augustine, Pharisaei, qui | erant avari et deridebant eum) runs over the gutter. Plate-counted at bon-apol-c12-b (2026-12-03).
    325: 15, # apol-c12-b; paras 24-28; L block nn.1-8 / R nn.9-15; no runover (n.2 shares n.1's line). Plate-counted at bon-apol-c12-b (2026-12-03).
    326: 12, # apol-c12-b; paras 28-31; L block nn.1-4 / R nn.5-12; no runover. Plate-counted at bon-apol-c12-b (2026-12-03).
    327: 12, # apol-c12-b; paras 31-33; L block nn.1-4 / R nn.5-12; no runover; Greek note n.1 copied as printed. Plate-counted at bon-apol-c12-b (2026-12-03).
    328: 14, # apol-c12-b; paras 33-37; L block nn.1-6 head / R n.6 tail + nn.7-14; n.6 (Augustine on Ps. 103) runs over the gutter. Plate-counted at bon-apol-c12-b (2026-12-03).
    329: 9, # apol-c12-b; paras 37-40; L block nn.1-6 head / R n.6 tail + nn.7-9; n.6 runs over the gutter; n.9 (Lyra / Rabanus on Ecclus. 27:1) breaks off at the foot of the right block, sicque, and runs on at the head of p.330's footer. Footer signatures S. Bonav. - Tom. VIII. and 42 are the printer's. Plate-counted at bon-apol-c12-b (2026-12-03).
    330: 4, # apol-c12-b; END OF THE WORK; paras 40 tail-41; footer opens with the tail of p.329 n.9, then L block nn.1-2 / R nn.3-4; no gutter runover. Plate-counted at bon-apol-c12-b (2026-12-03).
    # Opusc. XII, Epistola de tribus quaestionibus (bon-trib, one chunk; rulings 388-398). Plate-counted at bon-trib (2026-12-05).
    331: 6, # trib; work-opening leaf; n.1 on the title line AD MAGISTRUM INNOMINATUM (cod. P rubric, cod. L addition, the variants policy); L block n.1 head / R n.1 tail + nn.2-6; n.1 runs over the gutter.
    332: 13, # trib; L block nn.1-9 head / R n.9 tail + nn.10-13; n.9 (Quo elongati) runs over the gutter; n.13 (Nicholas III, Exiit qui seminat) breaks off at the foot of the right block and runs on at the head of p.333's footer.
    333: 13, # trib; footer opens with the tail of p.332 n.13 (not counted here), then L block nn.1-7 head / R n.7 tail + nn.8-13; n.7 runs over the gutter.
    334: 11, # trib; L block nn.1-6 head / R n.6 tail + nn.7-11; n.6 runs over the gutter.
    335: 12, # trib; L block nn.1-8 head / R n.8 tail + nn.9-12; n.8 runs over the gutter.
    336: 6, # trib; END OF THE WORK (Explicit); L block nn.1-6 head / R n.6 tail; n.6 (cod. L's closing addition, the editors' gloss, A B E's explicit) runs over the gutter.
    # Opusc. XIII, Determinationes quaestionum circa Regulam Fratrum Minorum (bon-det-*, eight chunks; rulings 414-422). Plate-counted at bon-det-p1-q1-6 (2026-12-05).
    337: 6, # det-p1-q1-6; work-opening leaf; n.1 on the display line PARS I (editors' note on the work's two parts, rendered in full, ruling 419); nn.2-6 Prologus; no gutter runover.
    338: 12, # det-p1-q1-6; Q. I-II (and the head of Q. II's Respondeo); n.12 carries the Corrigenda correction 3, 11 -> 3, 1 (tr-corrigenda-p338, ruling 420); no gutter runover.
    339: 9, # det-p1-q1-6; Q. II tail and Q. III; no gutter runover.
    340: 14, # det-p1-q1-6; Q. III tail, Q. IV and Q. V; n.8 RUNS OVER THE GUTTER.
    341: 11, # det-p1-q1-6; Q. V tail and Q. VI; n.6 prints in a block other than its anchor's (block vs anchor, see Notes); no further runover.
    342: 10, # det-p1-q1-6 / det-p1-q7-14 SHARED leaf (boundary at the Quaest. VII heading, ~0.48 of the leaf): nn.1-3 are q1-6's by body anchor (Q. VI's fivefold sin); nn.4-10 are q7-14's (n.4 anchors the Q. VII rubric *pauperes*; n.6 is a block-vs-anchor case). Landed at bon-det-p1-q7-14.
    343: 11, # det-p1-q7-14; Q. VIII tail, Q. IX; no gutter runover.
    344: 10, # det-p1-q7-14; Q. IX tail, Q. X; no gutter runover.
    345: 8, # det-p1-q7-14; Q. XI-XIII and the head of Q. XIV; no gutter runover.
    346: 10, # det-p1-q7-14; Q. XIV; n.6 RUNS OVER THE GUTTER.
    347: 14, # det-p1-q7-14 / det-p1-q15-19 SHARED leaf (boundary at the Quaestio XV heading, ~0.63 of the leaf): nn.1-6 are q7-14's by body anchor, nn.7-14 are q15-19's (n.7 anchors the Q. XV rubric *Ordinem*); n.6 RUNS OVER THE GUTTER (q7-14's). Landed at bon-det-p1-q15-19.
    348: 14, # det-p1-q15-19; Q. XVI tail, Q. XVII and the head of Q. XVIII; no gutter runover.
    349: 12, # det-p1-q15-19; Q. XVIII tail, Q. XIX; n.7 RUNS OVER THE GUTTER.
    350: 14, # det-p1-q15-19; Q. XIX; no gutter runover.
    351: 8, # det-p1-q15-19 / det-p1-q20-27 SHARED leaf (boundary at the Quaestio XX heading, ~0.19 of the leaf): n.1 is q15-19's by body anchor (Q. XIX's close, *dimittit*), nn.2-8 are q20-27's (n.2 anchors *intelligit*); n.4 RUNS OVER THE GUTTER (q20-27's). Landed at bon-det-p1-q20-27.
    352: 16, # det-p1-q20-27; Q. XXI tail, Q. XXII; L block nn.1-8 / R block nn.9-16; no gutter runover.
    353: 13, # det-p1-q20-27; Q. XXII tail, Q. XXIII, Q. XXIV head; L block nn.1-7 / R block nn.8-13; nn.3 and 4 share one printed line; no gutter runover.
    354: 10, # det-p1-q20-27; Q. XXIV tail, Q. XXV; L block nn.1-4 / R block nn.5-10; no gutter runover.
    355: 11, # det-p1-q20-27; Q. XXV tail, Q. XXVI, Q. XXVII head; L block nn.1-5 / R block nn.6-11; no gutter runover.
    356: 9, # det-p1-q20-27 / det-p2-q1-3 SHARED leaf (Pars I ends at ~0.22 of the leaf, then the centred PARS II.): nn.1-5 are Pars I q.27's by body anchor (landed at bon-det-p1-q20-27), nn.6-9 are p2-q1-3's (n.6 anchors the Pars II Q. I rubric); n.6 RUNS OVER THE GUTTER (p2-q1-3's). Landed at bon-det-p2-q1-3.
    357: 7, # det-p2-q1-3; Q. I tail; anchors L 1-4 / R 5-7; blocks L nn.1-7 head / R n.7 tail; n.7 RUNS OVER THE GUTTER (nn.5-6 print in the left block, anchored right).
    358: 11, # det-p2-q1-3; Q. I tail; anchors L 1-7 / R 8-11; blocks L nn.1-6 / R nn.7-11 (n.7 prints right, anchored left); no gutter runover.
    359: 5, # det-p2-q1-3; Q. I tail, Q. II head; anchors L 1-4 / R 5; blocks L nn.1-4 head / R n.4 tail + n.5; n.4 RUNS OVER THE GUTTER.
    360: 8, # det-p2-q1-3 / det-p2-q4-9 SHARED leaf (boundary at the Quaestio IV heading, ~0.28 of the right column): nn.1-5 are q1-3's by body anchor (n.5 anchors autem in Q. III's close), nn.6-8 are q4-9's (n.6 dividentis, n.7 reputantur, n.8 Nam, all in Q. IV); blocks L nn.1-4 / R nn.5-8; no gutter runover. Landed at bon-det-p2-q4-9.
    361: 5, # det-p2-q4-9; Q. IV tail, Q. V head; anchors L 1-2 / R 3-5; blocks L n.1 head / R n.1 tail + nn.2-5; n.1 RUNS OVER THE GUTTER (nn.3-5 print right, n.2 anchored left prints right).
    362: 7, # det-p2-q4-9; Q. V, Q. VI, Q. VII head; anchors L 1-5 / R 6-7; blocks L nn.1-4 / R nn.5-7 (n.5 prints right, anchored left); no gutter runover.
    363: 4, # det-p2-q4-9; Q. VII, Q. VIII; anchors L 1-2 / R 3-4; blocks L n.1 head / R n.1 tail + nn.2-4 (n.2 prints right, anchored left); n.1 RUNS OVER THE GUTTER.
    364: 7, # det-p2-q4-9; Q. VIII tail, Q. IX; anchors L 1-5 / R 6-7; blocks L nn.1-5 head / R n.5 tail + nn.6-7; n.5 RUNS OVER THE GUTTER.
    365: 10, # det-p2-q4-9 / det-p2-q10-16 SHARED leaf (boundary at the Quaestio X heading, ~0.45 of the leaf, left column): nn.1-2 are q4-9's by body anchor (n.1 iure, n.2 docet, Q. IX's close), nn.3-10 are q10-16's (n.3 anchors Respondeo in Q. X, n.4 destinatus, n.5 Iudaeos, n.6 Episcopis, n.7 sicut, n.8 in, n.9 Domino, n.10 annui); blocks L nn.1-2 head / R n.2 tail + nn.3-10; n.2 RUNS OVER THE GUTTER (q4-9's). Landed at bon-det-p2-q10-16.
    366: 9, # det-p2-q10-16; Q. X tail, Q. XI, Q. XII; anchors L 1-4 / R 5-9; blocks L nn.1-4 head / R n.4 tail + nn.5-9; n.4 RUNS OVER THE GUTTER.
    367: 10, # det-p2-q10-16; Q. XIII, Q. XIV, Q. XV head; anchors L 1-6 / R 7-10; blocks L nn.1-6 / R nn.7-10; no gutter runover.
    368: 6, # det-p2-q10-16; Q. XV tail, Q. XVI; anchors L 1-3 / R 4-6; blocks L nn.1-5 head / R n.5 tail + n.6 (n.4 prints left, anchored right); n.5 RUNS OVER THE GUTTER.
    369: 4, # det-p2-q10-16 / det-p2-q17-22 SHARED leaf (boundary at the Quaestio XVII heading, head of the right column): nn.1-2 are q10-16's by body anchor (n.1 offenderent, n.2 terrae, Q. XVI's close), nn.3-4 are q17-22's (n.3 anchors Ordini in Q. XVII, n.4 Regula nostra); blocks L nn.1-2 + n.3 head / R n.3 tail + n.4; n.3 RUNS OVER THE GUTTER (q17-22's).
    370: 12, # det-p2-q17-22; Q. XVIII tail, Q. XIX, Q. XX head; anchors L 1-3 / R 4-12; blocks L nn.1-7 / R nn.8-12 (n.4-7 print left, anchored right); no gutter runover.
    371: 9, # det-p2-q17-22; Q. XX, Q. XXI head; anchors L 1-5 / R 6-9; blocks L nn.1-4 / R nn.5-9 (n.5 prints right, anchored left); no gutter runover.
    372: 7, # det-p2-q17-22; Q. XXI tail, Q. XXII head; anchors L 1-4 / R 5-7; blocks L nn.1-4 / R nn.5-7; no gutter runover.
    373: 9, # det-p2-q17-22; Q. XXII (the eight reasons); anchors L 1-4 / R 5-9; blocks L nn.1-4 / R nn.5-9; no gutter runover.
    374: 2, # det-p2-q17-22, THE WORK'S LAST LEAF (four body lines, centred Expliciunt, two notes; p.375 opens Opusc. XIV): anchors R 1-2 (addere, legens); blocks L n.1 + n.2 head / R n.2 tail; n.2 RUNS OVER THE GUTTER.
    # Opusc. XIV, Quare Fratres Minores praedicent et confessiones audiant (bon-quare, bon-quare-add; rulings 441-451). Plate-counted at bon-quare (2026-12-06).
    375: 8, # quare; OPUSCULUM XIV display leaf (n.1 on the last display word AUDIANT, cod. B / ed. 1's incipit); blocks L nn.1-4 head / R n.4 tail + nn.5-8; n.4 RUNS OVER THE GUTTER.
    376: 13, # quare; blocks L 1-6 / R 7-13; no gutter runover.
    377: 8, # quare; blocks L 1-5 / R 6-8; no gutter runover.
    378: 11, # quare; blocks L 1-3 / R 4-11; no gutter runover.
    379: 10, # quare; blocks L 1-6 / R 7-10; no gutter runover.
    380: 10, # quare; blocks L 1-5 / R 6-10 (n.5 prints in the left block, anchors in the right column: block vs anchor); no gutter runover.
    381: 9, # quare / quare-add SHARED leaf (the bare Explicit. at ~0.54, then ADDITAMENTUM. full measure at ~0.58): the MAIN register nn.1-9 is ALL bon-quare's by body anchor (nn.1-4 ¶ 19, nn.5-9 ¶ 20); n.9 (the editors' four reasons) RUNS OVER THE GUTTER into the right block, where its continuation is set in larger type. The second register `Notae ad additamentum` ("381a", n.1 anchored on *effectus*) is bon-quare-add's, entered below as "381a": 1.
    "381a": 1, # quare-add; `Notae ad additamentum` n.1 (*effectus*, Aristotle / Avicenna): RUNS OVER THE GUTTER (L ends `vide Aristot.,` | R opens `II. Phys. text. 37`). Plate-counted at bon-quare-add (2026-12-06).
    382: 7, # quare-add; the proem's tail + Add. paras 1-4; anchors L 1-3 / R 4-7; blocks L nn.1-5 head / R n.5 tail + nn.6-7; n.5 RUNS OVER THE GUTTER (L ends `II. Com-` | R opens `ment. in Isai.`). Gutter 1165.
    383: 8, # quare-add; Add. paras 5-9 (head); anchors L 1-3 / R 4-8; blocks L nn.1-3 / R nn.4-8; no gutter runover. Gutter 954.
    384: 6, # quare-add; Add. para 9 (the Videmus series, ordinal marginalia Primo-Undecimo, Duodecimo), paras 10-11 head; anchors L 1-3 / R 4-6; blocks L nn.1-3 / R nn.4-6; no gutter runover. Gutter 1157.
    385: 4, # quare-add, THE WORK'S LAST LEAF (para 11 tail, 12, 13, centred Explicit Additamentum. at ~0.45; the register 4 notes; ornamental rule ~0.70); anchors L 1-2 / R 3-4; blocks L nn.1-2 / R nn.3-4; no gutter runover. Gutter 974.
    386: 8, # sand (Opusc. XV); display stack + paras 1-3 head; plate-counted; no gutter runover. Gutter 974.
    387: 12, # sand; paras 3 tail-6 head; n.8 RUNS OVER THE GUTTER (tail at head of the right block). Plate-counted.
    388: 8, # sand; paras 6 tail-9; n.6 RUNS OVER THE GUTTER. Plate-counted.
    389: 13, # sand; paras 10-13 head; no gutter runover. Plate-counted.
    390: 9, # sand, THE WORK'S LAST LEAF (paras 13 tail-16, centred Explicit); no gutter runover. Plate-counted.
    # Opusc. XVI, Expositio super Regulam Fratrum Minorum (bon-exreg-*, ten chunks; rulings 489-500). Plate-counted at bon-exreg-c1 (2026-12-07).
    391: 8, # exreg-c1; display stack (n.1 on MINORUM) + bull (n.2 on Regulae) + Confirmatio nn.1-3; no gutter runover.
    392: 12, # exreg-c1; Confirmatio tail and Cap. I Rule block; n.7 RUNS OVER THE GUTTER.
    393: 10, # exreg-c1; Cap. I Expositio; n.10 RUNS OVER THE PAGE into the head of p. 394's left block.
    394: 10, # exreg-c1; n.6 RUNS OVER THE GUTTER; the unnumbered head of the left block is p. 393 n. 10's tail.
    395: 11, # exreg-c1; n.6 RUNS OVER THE GUTTER; small-face Juvenal verse in the body.
    396: 12, # exreg-c1; Cap. I tail (to the end of n. 11); CLEAN LEAF BREAK 396 | 397, nothing shared, nothing pending; no runover.
    397: 6,  # exreg-c2; Cap. II opens clean at the top; n.3 RUNS OVER THE GUTTER.
    398: 13, # exreg-c2; n.4 RUNS OVER THE GUTTER.
    399: 11, # exreg-c2; block split 1-5 L / 6-11 R, no runover.
    400: 11, # exreg-c2; block split 1-6 L / 7-11 R; nn.8 and 9 share a printed line.
    401: 9,  # SHARED LEAF: nn.1-6 = exreg-c2-n1-12 (n.5 RUNS OVER THE GUTTER); nn.7-9 = exreg-c2-n13-26 (anchored in nn. 13-14). Complete.
    402: 13, # exreg-c2-n13-26; block split 1-5 L / 6-13 R; n.5 RUNS OVER THE GUTTER.
    403: 13, # exreg-c2-n13-26; block split 1-6 L / 7-13 R; n.6 RUNS OVER THE GUTTER; n.13 RUNS OVER THE PAGE into p.404 L head.
    404: 10, # exreg-c2-n13-26; block split 1-6 L / 7-10 R; head of L = p.403 n.13 tail; n.6 RUNS OVER THE GUTTER; n.10 RUNS OVER THE PAGE into p.405 L head.
    405: 10, # exreg-c2-n13-26; block split 1-6 L / 7-10 R; head of L = p.404 n.10 tail; n.6 RUNS OVER THE GUTTER.
    406: 10, # exreg-c2-n13-26; block split 1-4 L / 5-10 R, no runover. SHARED LEAF with bon-exreg-c3 (Cap. III heading below n.26) but ALL ten notes are exreg-c2-n13-26's; nothing pending for c3.
    407: 10, # exreg-c3; block split 1-8 L / 9-10 R; n.8 RUNS OVER THE GUTTER (Psalm. 49, 23 ... Expositio quatuor Magistrorum, ubi / insinuatur ...). SHARED LEAF with exreg-c3 only (the leaf's first body lines are the Cap. III Rule block).
    408: 9, # exreg-c3; block split 1-5 L / 6-9 R; n.5 RUNS OVER THE GUTTER (Enarrat. in Ps. 6 ... Quaternario in cor- / pus, ternario ...).
    409: 10, # exreg-c3; block split 1-5 L / 6-10 R; n.5 RUNS OVER THE GUTTER (... per numerum 77 non / solum significari ...); n.9 and n.10 share the last line of R.
    410: 10, # exreg-c3; block split 1-5 L / 6-10 R, no runover; n.8 is a long Bernard note wholly in R.
    411: 11, # exreg-c3; block split 1-8 L / 9-11 R; n.8 RUNS OVER THE GUTTER (... cum infirmos in / bono opere curat ...). SHARED LEAF: Cap. IV heading and Rule block begin below n.15 in R; all eleven notes anchor in Cap. III text, nothing pending for exreg-c4-n1-11.
    412: 9, # exreg-c4-n1-11; block split 1-5 L / 6-9 R; n.5 RUNS OVER THE GUTTER (... Idcirco omnia ea quorum est permutatio, com- / parabilia esse ...). Gutter 1149.
    413: 12, # exreg-c4-n1-11; block split 1-6 L / 7-12 R; n.6 RUNS OVER THE GUTTER (... dimitte largitorem, ut sua / ipse distribuat ...).
    414: 14, # exreg-c4-n1-11; block split 1-9 L / 10-14 R; n.9 RUNS OVER THE GUTTER (... probatur aperte ex Opusc. / XI. Apologia pauperum ...); n.6 and n.7 share one printed line in L.
    415: 10, # exreg-c4-n1-11; block split 1-5 L / 6-10 R; n.5 RUNS OVER THE GUTTER (Luc. 22, 35: ... et pera etc. / Cfr. 8, 1. seqq. ...).
    416: 11, # SHARED LEAF (Cap. IV n.12 *Cum dicit: Sufficit discipulo etc.* begins in L at ~0.36 of the leaf): nn.1-4 are exreg-c4-n1-11's by body anchor (supra, quarto, lapidandus, passioni; all in nn.10-11), nn.5-11 are exreg-c4-n12-22's (Apostolus, perseverent, superius, residentes, Videntes, Consideratione, Hedibiam; all in nn.12-14). Blocks L 1-6 / R 7-11; no runover, both blocks open numbered.
    417: 13, # exreg-c4-n12-22; block split 1-8 L / 9-13 R; no runover (n.8 closes L, then the signature line S. Bonav. - Tom. VIII., not an entry; R opens numbered); the folio signature 53 is not an entry.
    418: 10, # exreg-c4-n12-22; block split 1-8 L (n.8 begins at the foot) / 8 tail-10 R; n.8 RUNS OVER THE GUTTER (... Vide etiam Expositionem quatuor Magistrorum in / c. 4, ubi dicitur ...). Gutter 1156.
    419: 12, # SHARED LEAF (Cap. V heading and Rule block begin in L below n.22): nn.1-6 are exreg-c4-n12-22's by body anchor (Isaiae vigesimo primo, Regula, ipsius, historia, commutata, colliguntur; all in n.22), nn.7-12 are exreg-c5-6's (otiosa, acquirendi, est, tertio, tertio, octavo; anchors in Cap. V nn.1-2), now FILLED. Blocks L 1-6 / R 6 tail-12; n.6 RUNS OVER THE GUTTER (Matth. 7, 16 ... aut de / tribulis ficus? Isai. 7, 24 ...). Gutter 965.
    420: 9,  # exreg-c5-6; block split 1-6 L / 6 tail-9 R; n.6 RUNS OVER THE GUTTER (Isidor. ... Cfr. Hieron., / Comment. in Eccle. 5, 9 ...). Gutter 1142.
    421: 13, # exreg-c5-6; block split 1-7 L (n.7 begins at the foot) / 7 tail-13 R; n.7 RUNS OVER THE GUTTER (Libr. I. Digest ... Cfr. ibid. / lex In tantum (6.) ...); nn.1 and 2 share a printed line. Gutter 965.
    422: 14, # exreg-c5-6; block split 1-9 L (n.9 begins at the foot) / 9 tail-14 R; n.9 RUNS OVER THE GUTTER (Can. 2 ... violarunt et / « nobis praesentibus ...); nn.4 and 5 share a printed line. Gutter 1147.
    423: 14, # exreg-c5-6; block split 1-4 L / 5-14 R; no runover. Gutter 959.
    424: 11, # exreg-c5-6; block split 1-4 L (n.4 begins at the foot) / 4 tail-11 R; n.4 RUNS OVER THE GUTTER (... miserunt eis / praedicatores ab Ierosolymis ...). Gutter 1169.
    425: 11, # SHARED LEAF (Cap. VII heading, Rule block and n.1 begin in R below Cap. VI n.26): nn.1-10 are exreg-c5-6's by body anchor (quinto, prohibente, viventium, supra, consolatio, sanos, socialitatem, horrorem, tertio, septimo; all in Cap. VI nn.25-26), n.11 is exreg-c7-9's (anchors on occidentali in Cap. VII n.1; filled at exreg-c7-9, 2026-12-07). Blocks L 1-6 (then the signature line S. Bonav. - Tom. VIII., not an entry) / R 7-11; the sheet number 54 is not an entry; no runover. Gutter 964.
    426: 11, # exreg-c7-9; block split 1-5 L / 6-11 R; no runover. Gutter 1148.
    427: 7,  # exreg-c7-9; block split 1-5 L (n.6 begins at the foot) / 6 tail-7 R; n.6 RUNS OVER THE GUTTER (Dionysius De Caelesti Hierarchia ... Cfr. tom. II. / pag. 262, nota 5 ...). Gutter 974.
    428: 12, # exreg-c7-9; block split 1-7 L (n.8 begins at the foot) / 8 tail-12 R; n.8 RUNS OVER THE GUTTER (Dionysius De Ecclesiastica Hierarchia ... secundum quam divinus hierarches / perfectus omnium habebit ...). Gutter 1147.
    429: 14, # exreg-c7-9; block split 1-10 L / 11-14 R; no gutter runover; n.14 (Gregory IX Quo elongati) RUNS OVER THE PAGE (... sed qui, / head of p. 430 L footer: examinatione indigere creduntur ...). Gutter 969.
    430: 9,  # exreg-c7-9; the footer OPENS with the tail of p. 429 n.14 (unnumbered, not counted here), then block L 1-3 / R 4-9; no runover. Gutter 1154.
    431: 6,  # SHARED LEAF (Cap. IX n.13 ends in L at ~0.20, then the centred (CAPITULUM X.)): n.1 is exreg-c7-9's by body anchor (profitentur, in Cap. IX n.13), nn.2-6 are exreg-c10's (austri, secundo, quarto, tertio, disciplinae; all in Cap. X nn.1-2). Block L 1-4 / R 5-6; no runover. Gutter 962.
    432: 10, # exreg-c10; block split 1-3 L (n.3 begins at the foot) / 3 tail-10 R; n.3 RUNS OVER THE GUTTER (Expositio quatuor Magistrorum in c. 10 ... Fratres necessario / tenentur. - Secundam explicationem ...). n.7 prints Regula ad servos Dei, n. 11 (Corrigenda p. 758 reads n. 10; see tr-corrigenda-p432). Gutter 1148.
    433: 10, # exreg-c10; block split 1-7 L (n.7 begins at the foot) / 7 tail-10 R; n.7 RUNS OVER THE GUTTER (... Vat. propter istam distinctionem, / ed. 1 ibi legit ...); n.10 RUNS OVER THE PAGE (... occulte sub susurrio / head of p. 434 L footer: detrahentes ». August., Enarrat. in Ps. 132 ...). The sheet number 53 and signature S. Bonav. - Tom. VIII. are not entries. Gutter 963.
    434: 11, # exreg-c10; the footer OPENS with the tail of p. 433 n.10 (unnumbered, not counted here), then block L 1-5 / R 6-11; no runover (n.10 and n.11 share the last printed line). Gutter 1147.
    435: 10, # SHARED LEAF (Cap. X n.11 ends in L, then the centred (CAPITULUM XI.)): n.1 is exreg-c10's by body anchor (caelorum, in Cap. X n.11); nn.2-10 are exreg-c11-12's (anchors in Cap. XI): anchors turpitudinis, probabiliter, concurrentibus, credo, Dominus, inquinatur, Damiani, Gregorii, praecedentis; blocks L 1-9 (n.9 begins) / R 9 (continues) and 10; n.9 runs over the gutter; n.10 crosses to p. 436 (page runover). Gutter 975.
    436: 6,   # exreg-c11-12; the footer OPENS with the tail of p. 435 n.10 (unnumbered, not counted here), then block L 1-2 (n.2 begins) / R 2 (continues), 3-6; n.2 runs over the gutter. Anchors Placuit, tertio, licentiam, sanctae, secundo, Quaeritur. Gutter 1143.
    437: 10,  # exreg-c11-12 (the work's last leaf; ends Amen.); blocks L 1-8 (n.8 begins) / R 8 (continues), 9, 10; n.8 runs over the gutter. Anchors transgressio, similibus, ubi, particulari, convertatur, conclusiva, declarationem, Decembris, possidendum, commendetur. Gutter 972.
    438: 7,  # sermo-n1-22 (Opusc. XVII opens); n.4 runs over the gutter; n.7 crosses to p. 439 (page runover). Gutter 1135.
    439: 10, # sermo-n1-22; the footer OPENS with the tail of p. 438 n.7 (unnumbered, not counted here), then n.5 runs over the gutter. Gutter 972.
    440: 13, # sermo-n1-22; no runover (left block nn.1-8, right nn.9-13). Gutter 1139.
    441: 11, # sermo-n1-22; no runover. Gutter 988.
    442: 11, # sermo-n1-22; blocks L 1-4 / R 5-11 (n.5 anchors in the LEFT body column, prints at the head of the right block); no runover. Gutter 1135.
    443: 10, # SHARED LEAF (¶ 22 ends, ¶ 23 opens): nn.1-9 are sermo-n1-22's by body anchor, n.10 (Cap. 11, 37, anchor Hebraeos in ¶ 23) is sermo-n23-41's (landed; nothing PENDING). n.6 runs over the gutter. Gutter 987.
    444: 11, # sermo-n23-41; blocks L 1-7 (n.7 begins) / R 7 (continues), 8-11; n.7 runs over the gutter; nn.5-6 share a printed line. Gutter about 1124.
    445: 5,  # sermo-n23-41; blocks L 1-3 (n.3 begins) / R 3 (continues), 4-5; n.3 runs over the gutter. Gutter 988.
    446: 9,  # sermo-n23-41; blocks L 1-4 (n.4 begins) / R 4 (continues), 5-9; n.4 runs over the gutter (carries tr-corrigenda-p446, not counted). Gutter 1151.
    447: 6,  # sermo-n23-41; blocks L 1-5 (n.5 begins) / R 5 (continues), 6; n.5 runs over the gutter. Gutter 954.
    448: 6,  # sermo-n23-41 (the work's last leaf; ends at the Explicit, apparatus below it); blocks L 1-4 (n.4 begins) / R 4 (continues), 5-6; n.4 runs over the gutter. Gutter: body 1165, register about 1172.
    449: 4,  # narb-c1-3 (Opusc. XVIII); n.1 runs over the gutter (L to R, new paragraph). Gutter 962-968.
    450: 7,  # narb-c1-3; n.4 runs over the gutter (generali- | bus). Gutter 1147-1153.
    451: 5,  # narb-c1-3; n.3 runs over the gutter (sine | consutura). Gutter 963-966.
    452: 3,  # narb-c1-3; n.1 runs over the gutter (de proximo | non necessaria). Gutter 1156-1158.
    453: 11, # narb-c1-3 nn.1-4 (amoveantur, aurifrigiatos, utantur in bracket, de illa; Rubr. III) / nn.5-11 narb-c4-6 (n.5 at hora sexta, Rubr. IV; Trier nn.5 and 11). Gutter 977-980.
    454: 10, # narb-c4-6; no runover. Gutter 1148.
    455: 6,  # narb-c4-6; n.5 (Trier) runs over the gutter. Gutter 966-968.
    456: 10, # narb-c4-6; no runover. Gutter 1138-1142.
    457: 6,  # narb-c4-6 nn.1-2 (suam, provinciali) / narb-c7-9 nn.3-6 (iniungant, quia, autem, carcere; Rubr. VII). No runover. Gutter 984-985.
    458: 5,  # narb-c7-9; no runover. Gutter 1135.
    459: 2,  # narb-c7-9; no runover. Gutter 982.
    460: 2,  # narb-c7-9; no runover. Gutter 1152.
    461: 6,  # narb-c7-9 nn.1-5 (ex, provincialis, Fratrum, conventualem, commorari; Rubr. IX) / narb-c10-12 n.6 (noverunt, Rubr. X). No runover. Gutter 953-955.
    462: 7,  # narb-c10-12 nn.1-7 (divisio, fuerunt, dicant, Qui, contingit, quandocumque, differatur; Rubr. X-XI). Block 4/3, anchors 4/3 (n.5 anchors in the right column; block-vs-anchor read separately). No runover. Gutter 1149.
    463: 2,  # narb-c10-12 nn.1-2 (suae Custodiae, maioris partis; Rubr. XI). Block 1/1, anchors 1/1. No runover. Gutter 960.
    464: 11, # narb-c10-12 nn.1-3 (et, in, Adventum; Rubr. XI-XII) / narb-def nn.4-11 (sint, ab, communitatem, verius, amovendas, exstirpetur, etiam, servitores; Definitiones). n.4 runs over the gutter. Gutter 1166-1168.
    465: 11, # narb-def nn.1-11 (anchors L 1-10, R 11 at est clementer; blocks L 1-7 head / R 7 tail-11). n.7 runs over the gutter. Gutter 966.
    466: 2,  # narb-def nn.1-2 (frigiatos; RUBRICAE BREVIARII heading). n.2 runs over the gutter. Gutter 1154.
    467: 5,  # narb-def n.1 (positis, Rubricae Breviarii close) / narb-add nn.2-5 (n.2 on the ADDITAMENTUM heading, n.3 Praecipitur etiam, n.4 faciant, n.5 ire); n.2 runs over the gutter. Gutter 979-981.
    468: 9,  # epoff (Opusc. XIX, Epistolae officiales); blocks L 1-2 (n.2 begins) / R 2 (continues), 3-9; n.2 runs over the gutter. Gutter 1148 (footer rows).
    469: 11, # epoff; no runover (blocks L 1-6, R 7-11). Gutter 978.
    470: 12, # epoff; blocks L 1-5 (n.5 begins) / R 5 (continues), 6-12; n.5 runs over the gutter. Gutter 1152.
    471: 9,  # epoff; blocks L 1-6, R 7-9; no runover. Gutter 979.
    472: 6,  # epoff; n.1 alone in the left block, nn.2-6 in the right; n.6 runs over the PAGE into the left block of p. 473 (Bonelli's Prodromus quotation completes there). Gutter 1148.
    473: 8,  # epoff nn.1-8 (n.6's tail heads the left block, not counted); n.3 runs over the gutter (the list of Ministers General); a printer's signature numeral 60 at the foot of the right block. Gutter 963.
    474: 9,  # epoff (the work's last leaf; ends at the Epistola VII Datum, ornamental rule below the footers); blocks L 1-5, R 6-9; no runover. Gutter 1165.
    475: 5,  # regnov-c1-2 (Opusc. XX); n.4 runs over the gutter (saepe | dum oro). Gutter 953.
    476: 10, # regnov-c1-2; n.5 runs over the gutter (ubi fuerint | immoderata). Gutter 1146.
    477: 10, # regnov-c1-2; n.10 runs over the PAGE into the left block of p. 478 (its tail heads that block, not counted). Gutter 959.
    478: 11, # regnov-c1-2; the tail of p. 477 n.10 heads the left block (not counted); nn.1-5 L / 6-11 R, no gutter runover. Gutter 1154.
    479: 8,  # SHARED. regnov-c1-2 nn.1-4 (Prophetam, Propheta, Psalmo, Paulo; Cap. II) / regnov-c3-6 nn.5-8 (n.5 at praecedentem, Cap. III); n.4 runs over the gutter (cfr. supra | Opusc. VI). Gutter 957 (top block), 954 (lower).
    480: 11, # regnov-c3-6 (Cap. III tail-IV); n.7 runs over the gutter (anchor annuatim, right col last line; tail ends declara- | tur ... pos- | sit). Gutter 1148.
    481: 10, # regnov-c3-6 (Cap. IV tail-V); n.7 runs over the gutter (anchor Augustinus; tail ends ha- | bentem adhuc voluntatem). Split blocks L nn.1-6 + n.7 tail / R n.7 end + nn.8-10. Gutter 941.
    482: 10, # regnov-c3-6 (Cap. V tail-VI); blocks L nn.1-5 / R nn.6-10, no runover. Gutter 1178.
    483: 11, # SHARED. regnov-c3-6 nn.1-7 (Cap. VI ¶¶ 2-4; n.6 prints the worn numeral 0, read 6 by anchor Hieronymus and sequence) / regnov-c7-12 nn.8-11 (Cap. VII: occupet, Apostolo, meam, tibi); n.5 runs over the gutter (anchor calidis, right col; ci- | bis calida). Gutter 960 body, 957 apparatus (c3-6 measured 967/958 on other windows).
    484: 8,  # regnov-c7-12 (Cap. VIII-IX); n.1 is Cap. VIII's title anchor; n.7 runs over the gutter (anchor Hieronymus, left col; tail ends addit: Et | Isidorus). Gutter 1183-1192.
    485: 9,  # regnov-c7-12 (Cap. X); n.5 runs over the gutter (anchor Ambrosius, left col; tail ends Ps. 38. | n. 3.). Gutter 939 body, 940 apparatus.
    486: 7,  # regnov-c7-12 (Cap. XI nn.1-6, Cap. XII n.7); blocks L nn.1-3 / R nn.4-7, no runover. Gutter 1183.
    487: 9,  # SHARED. regnov-c7-12 nn.1-4 (Cap. XII: Propheta, Propheta, Augustinus, Salomone) / regnov-c13-16 nn.5-9 (Cap. XIII: Apostolus, Propheta, dicens, Bernardus, Propheta; all filled); n.4 runs over the gutter (anchor Salomone, right col; tail ends Femina decepit, quis bene tutus erit? | Codd. B C L addunt). Gutter 949 body, 955 apparatus.
    488: 12, # regnov-c13-16 (Cap. XIV); n.1 is Cap. XIV's title anchor (De humili obedientia); n.6 runs over the gutter (tail ends subdidit in hoc | solo gaudet, si quod).
    489: 9,  # regnov-c13-16 (Cap. XV nn.1-6, Cap. XVI nn.7-9; n.7 is Cap. XVI's title anchor; n.8 prints the worn numeral 6, read 8 by anchor ibi and sequence 7, 6, 9, ruling 605); n.5 runs over the gutter (anchor Augustinus; tail ends inter opera Au- | gust.).
    490: 6,  # regnov-c13-16 (Cap. XVI tail, the work's last leaf; ends at the printed Explicit); n.6 (Cod. B ending + the Vatican additamentum, ruling 601) runs over the gutter (tail ends bonae in- | dolis). Gutter 1166 body, 1172 apparatus.
    491: 10, # memor-prol (Opusc. XXI, the Epistola viginti quinque memorialia); n.4 runs over the gutter (stultum fieri | in parte ista). Gutter 953.
    492: 14, # memor-prol; blocks L / R, no runover. Gutter 1178.
    493: 13, # SHARED. memor-prol nn.1-4 (Prologus tail ¶ 7 + Memorialia generalia: fugienda, collium aeternorum, probatae, Filii sui) / memor-spec nn.5-13 (Memorialia specialia 1-6: rubric 1 title anchor, desperes, expurgato, colligari, Altissimi, renuensque, offendisse, haberi, requiras; n.7 runs over the gutter, chunk 2's). Gutter 953.
    494: 10, # memor-spec (Memorialia specialia 6-14); n.5 runs over the gutter (anchor custodiam, left col; first part at the foot of the left block, perfecte restringens, | edd. diligentissime restringas). Gutter 1165.
    495: 11, # memor-spec (memorials 14 tail-21): nn.1-10 memorials 15-20, n.11 anchors in memorial 21's first line (misericordia, Codd. E F G divina largitio.); blocks L nn.1-3 / R nn.4-11, no runover. Gutter 948.
    496: 12, # memor-spec (memorials 21 tail-24); blocks L nn.1-7 / R nn.8-12, no runover. Gutter 1174.
    497: 10, # memor-spec (memorial 24 tail, memorial 25, Conclusio); n.5 runs over the gutter (anchor iustis; first part ends quam sit mors certa | et hora eius incerta). Gutter 969.
    498: 5,  # memor-spec (closing paragraph + printed Explicit, the work's last leaf); blocks L nn.1-3 / R nn.4-5, no runover; n.5 carries the Codd. C F addition (ruling 622). Gutter 1176.
    499: 9,  # imit (Opusc. XXII, the Epistola de imitatione Christi; display leaf: title anchor n.1, ¶¶ 1-3); n.6 splits block from anchor (anchor eum in the LEFT body column, entry at the head of the RIGHT block). Gutter 954 body / 953 footers.
    500: 12, # imit (¶¶ 4-6 to "quod ad"); nn.1-5 L, 6-12 R; n.12 runs over the PAGE (completes unnumbered at the head of p. 501's left block). Gutter 1167 / 1173.
    501: 10, # imit (¶ 6 end-¶ 11 to "scilicet quando tu"); nn.1-4 L, 5-10 R; n.10 runs over the PAGE (completes unnumbered at the head of p. 502's left block, postu- | labat). Gutter 961 / 957.
    502: 9,  # imit (¶ 11 end, ¶¶ 12-15); nn.1-4 L, 5-9 R; n.4 runs over the GUTTER (anchor sacrificium, left column; first part ends propriam voluntatem, et | hoc est quod magis placet Deo). Gutter 1158 / 1166.
    503: 5,  # imit (the Arsenius quotation's end, ¶ 16, the unnumbered closing paragraph, the printed Explicit = the work's last leaf); nn.1-3 L, 4-5 R, no runover; n.3 splits block from anchor (anchor oratione in the RIGHT column, entry in the LEFT block). Gutter 955 / 953.
    504: 10, # leg-prol-c1 (Opusc. XXIII, the Legenda maior; display leaf: title anchor n.1, Prologus ¶¶ 1-2); n.1 runs over the GUTTER (left block holds only its opening, ending punctio- | nes et litteram exemplaris); blocks L n.1 / R nn.2-10, anchors nn.2-6 left / 7-10 right (nn.2-6 anchor left, print right). Gutter 1181 body.
    505: 6,  # leg-prol-c1 (Prologus ¶¶ 2 end-5 with the capitula list, EXPLICIT PROLOGUS, INCIPIT VITA, Cap. I title n.5 and ¶ 1 n.6); blocks L nn.1-2 / R nn.3-6, no runover; anchors nn.1-4 left, n.5 on the title heading, n.6 left. Gutter 963 body / 960 footers.
    506: 9,  # leg-prol-c1 (Cap. I ¶ 1 end-¶ 4 to "despiceret"); blocks L nn.1-3 / R nn.4-9, no runover; anchors nn.1-5 left / 6-9 right (nn.4-5 anchor left, print right). Gutter 1177 / 1175 / 1174.
    507: 8,  # SHARED. leg-prol-c1 nn.1-7 (Cap. I ¶ 4 end-¶ 6: comparare, deportavit, inenarrabilibus, eius, evangelicum, propheticum, ora) / leg-c2-3 n.8 (anchored on the Cap. II title; entry Thom. a Celano ... Quaracchi 1897; landed); blocks L nn.1-5 / R nn.6-8, no runover; anchors nn.1-4 left / 5-7 right (n.5 anchors right at gelicum, prints left). Gutter 956 upper body / 953 below the Cap. II heading / 951 footers.
    508: 11, # leg-c2-3 (Cap. II ¶ 1 from "non modica fuit" to ¶ 4 "oblatus est autem ei mantellus"); blocks L nn.1-5 (n.5 over the GUTTER, ending Ps. 141, 7: Libera) / R n.5 cont.-11; anchors nn.1-6 left / 7-11 right (n.6 anchors left, prints right). Gutter 1172 / 1177 / 1176.
    509: 7,  # leg-c2-3 (Cap. II ¶ 4 end-¶ 8 to "quid esset facturus"); blocks L nn.1-3 / R nn.4-7, no runover; anchors nn.1-4 left / 5-7 right (n.4 anchors left, prints right). Gutter 956 / 957 / 958.
    510: 12, # leg-c2-3 (n.1 Cap. II end, anchored triformiter at the head of the RIGHT column; n.2 the Cap. III title; nn.3-12 Cap. III ¶¶ 1-4 and the opening of ¶ 5); blocks L nn.1-6 / R nn.7-12, no runover; anchors n.1 right, n.2 title (full measure), nn.3-9 left, nn.10-12 right (n.1 anchors right and prints left; nn.7-9 anchor left, print right). Gutter 1154 head / 1153 body / 1153 footers.
    511: 10, # leg-c2-3 (Cap. III ¶ 5 end-¶ 8 to "iuxta quam stabat arbor"); blocks L nn.1-5 + head of n.6 / R n.6 tail-10; n.6 runs over the GUTTER (left ends "ubi de Ioanne dicitur,", right opens "quod « fuit praedicans"); anchors nn.1-4 left / 5-10 right (n.5 anchors right, prints left). Gutter 963 body / 963 footers.
    512: 8,  # leg-c2-3 (Cap. III ¶ 8 end-¶ 10 and the close of Cap. III; Cap. IV opens p. 513, so nothing PENDING); blocks L nn.1-2 head / R n.2 tail-8; n.2 (the Hieronymus addition) runs over the GUTTER (left ends "quando beatum Franci-", right opens "scum tanquam ignotum"); anchors nn.1-4 left / 5-8 right (nn.3-4 anchor left, print right). Gutter 1190 head / 1186 / 1183 / 1181 body, 1182 footers.
    513: 7,  # leg-c4-5 (Cap. IV title n.1 and ¶¶ 1-4); no runover.
    514: 12, # leg-c4-5 (Cap. IV ¶ 4 end-¶ 8).
    515: 9,  # leg-c4-5 (Cap. IV ¶ 8 end-¶ 11); n.6 runs over the GUTTER.
    516: 10, # leg-c4-5 (nn.1-4 Cap. IV end; nn.5-10 Cap. V title and ¶¶ 1-2).
    517: 7,  # leg-c4-5 (Cap. V ¶ 2-¶ 6); blocks L nn.1-4 / R nn.5-7, no runover.
    518: 10, # leg-c4-5 (Cap. V ¶ 6-¶ 9); n.6 runs over the GUTTER.
    519: 11, # SHARED. leg-c4-5 nn.1-8 (Cap. V ¶ 9 end-¶ 12; n.5 over the GUTTER) / leg-c6-7 nn.9-11 (Cap. VI title n.9, ¶ 1 nn.10-11; landed at bon-leg-c6-7).
    520: 9,  # leg-c6-7 (Cap. VI ¶ 1 end-¶ 4 to "Quod"); blocks L nn.1-5 / R nn.6-9, no runover; anchors nn.1-5 left / 6-9 right. Gutter 1168 body / 1171 footers.
    521: 10, # leg-c6-7 (Cap. VI ¶ 4 end-¶ 7); blocks L nn.1-5 / R nn.6-10, no runover; anchors agree. Gutter 971 / 964.
    522: 11, # leg-c6-7 (Cap. VI ¶¶ 8-11, end of Cap. VI); blocks L nn.1-5 / R nn.6-11; n.6 anchors at the left column foot and prints first in the right block. Gutter 1167 / 1170.
    523: 12, # leg-c6-7 (Cap. VII title n.1 and ¶¶ 1-4 to "quod non"); blocks L nn.1-6 / R nn.7-12, no runover; anchors nn.1-7 left / 8-12 right (n.7 anchors at the left column foot, prints first in the right block). Gutter 954 body / 955 footers.
    524: 10, # leg-c6-7 (Cap. VII ¶ 4 end-¶ 7); blocks L nn.1-6 / R nn.7-10, no runover; anchors nn.1-6 left / 7-10 right (agree). Gutter 1168 body / 1171 footers.
    525: 12, # leg-c6-7 (Cap. VII ¶¶ 8-12 to "misericorditer"); blocks L nn.1-6 / R nn.7-12; n.6 (Sathianum, Corrigenda row) runs over the GUTTER (left ends "edd. Sa-", right opens "thianum"); anchors nn.1-7 left / 8-12 right (n.7 anchors left, prints right). Gutter 972 body / 970 footers.
    526: 10, # SHARED. leg-c6-7 nn.1-4 (Cap. VII ¶ 12 end-¶ 13: saxo durissimo, inferius, Moysi, tam) / leg-c8-9 nn.5-10 (n.5 anchors on the Cap. VIII title; n.6 Apostolum, whose entry runs over the GUTTER into the right block; nn.7-10 Cap. VIII ¶¶ 1-3). Blocks L nn.1-6 / R n.6 tail-10; anchors nn.1-2 left, nn.3-4 right (nn.3-4 anchor right, print left). Gutter 1155 body / 1158 footers.
    527: 9,  # leg-c8-9 (Cap. VIII ¶ 3 end-¶ 6); blocks L nn.1-5 / R nn.6-9, no runover; anchors nn.1-4 left / 5-9 right (n.5 anchors right, prints left). Gutter 963 body / 959 footers.
    528: 9,  # leg-c8-9 (Cap. VIII ¶ 6 end-¶ 9); blocks L nn.1-5 / R nn.6-9; n.5 runs over the GUTTER (left ends 'erga Franci-', right opens 'scum)'); anchors nn.1-7 left / 8-9 right. Gutter 1175 body / 1179 footers.
    529: 8,  # leg-c8-9 (Cap. VIII ¶ 9 end-¶ 11, end of Cap. VIII); blocks L nn.1-5 / R nn.6-8, no runover; anchors nn.1-3 left / 4-8 right (nn.4-5 anchor right, print left). Gutter 967 body / 965 footers.
    530: 12, # leg-c8-9 (Cap. IX title n.1, ¶¶ 1-3 to 'pauper'); blocks L nn.1-9 + head of 10 / R rest of 10, 11-12; n.10 runs over the GUTTER ('(29.' / 'Sept.)'); n.12 runs onto the NEXT LEAF (page runover, unnumbered tail at the head of p.531 left block); anchors n.1 title, nn.2-6 left, nn.7-12 right. Gutter 1162 body / 1161 footers.
    531: 9,  # leg-c8-9 (Cap. IX ¶ 3 end-¶ 6 to 'Sed cum'); register opens with the unnumbered p.530 n.12 tail; blocks L tail + nn.1-4 / R nn.5-9, no runover; anchors nn.1-4 left / 5-9 right. Gutter 973 body / 976 footers.
    532: 12, # leg-c8-9 (Cap. IX ¶ 6 end-¶ 8 to 'ecclesiis'); blocks L nn.1-4 / R nn.5-12, no runover; anchors nn.1-8 left / 9-12 right (nn.5-8 anchor left, print right). Gutter 1157 body / 1158 footers.
    533: 9,  # SHARED. leg-c8-9 nn.1-3 (Cap. IX ¶ 8 end-¶ 9; all print in the left block, no runover) / leg-c10-11 nn.4-9 (n.4 anchors on the Cap. X title; n.5 left block, GUTTER runover into the right; n.9 right). Gutter 963 body / 960 footers.
    534: 7,  # leg-c10-11 (Cap. X ¶¶ 3-4 ...); anchors L nn.1-4 / R nn.5-7, blocks the same. Gutter 1153-1159 body / 1161-1162 footers.
    535: 8,  # leg-c10-11: nn.1-5 Cap. X (A), nn.6-8 Cap. XI (B; n.6 anchors on the Cap. XI heading, nn.7-8 in ¶ 1); n.3 runs over the GUTTER; blocks L nn.1-3 / R nn.4-8. Gutter 965-970 body / 972 footers.
    536: 12, # leg-c10-11 (Cap. XI ¶¶ 2-5); blocks L nn.1-6 / R nn.7-12, no runover; anchors nn.1-6 left / 7-12 right. Gutter 1164 body / 1163 footers.
    537: 12, # leg-c10-11 (Cap. XI ¶ 5 end-¶ 9 to 'Accipe'); blocks L nn.1-8 / R nn.9-12; n.12 runs onto the NEXT LEAF (page runover, unnumbered tail at the head of p.538 left block); anchors nn.1-6 left / 7-12 right (nn.7-8 anchor right, print left). Gutter 973 body / 962 footers.
    538: 8,  # leg-c10-11 (Cap. XI ¶ 9 end-¶ 14, end of Cap. XI; Cap. XII is on p.539); register opens with the unnumbered p.537 n.12 tail; blocks L tail + nn.1-4 / R nn.5-8, no runover; anchors nn.1-3 left / 4-8 right (n.4 anchors right, prints left). Gutter 1163 body / 1169 footers.
    539: 10, # leg-c12-13 (Cap. XII; the heading carries n.1); anchors and blocks as in the chunk Notes. Gutter 965-969 body.
    540: 9,  # leg-c12-13 (Cap. XII); nn.4-6 anchor right, print left. Gutter 1171-1172 body.
    541: 14, # leg-c12-13 (Cap. XII); n.8 runs over the GUTTER (left ends 'Codd. C D G H et Acta SS.', right opens '*Mevanii*'); n.9 anchors left, prints right. Gutter 972-974 body.
    542: 10, # SHARED. leg-c12-13 n.1 (Cap. XII ¶ 12, anchored on *confirmata*) + nn.2-10 (Cap. XIII; n.2 anchors on the Cap. XIII title). Blocks L nn.1-4 / R nn.5-10, no runover; anchors nn.3-6 left / 7-10 right (nn.5-6 anchor left, print right). Gutter 1159 body / 1160 footers.
    543: 9,  # leg-c12-13 (Cap. XIII ¶ 3 end-¶ 7 to 'fructus'); blocks L nn.1-6 / R nn.7-9, no runover; anchors nn.1-5 left / 6-9 right (n.6 anchors right, prints left). Gutter 970 body / 967 footers.
    544: 12, # leg-c12-13 (Cap. XIII ¶ 7 end-¶ 9 to 'sigillum'); blocks L nn.1-6 / R nn.7-12, no runover; anchors nn.1-5 left / 6-12 right (n.6 anchors right, prints left). Gutter 1163 body / 1162 footers.
    545: 10, # SHARED. leg-c12-13 nn.1-7 (Cap. XIII ¶ 9 end-¶ 10, end of Cap. XIII; blocks L nn.1-4 / R nn.5-7, no runover) / leg-c14-15 nn.8-10 (Cap. XIV heading anchors n.8 on the subtitle, n.9 on *cruci confixus*, n.10 on *niteretur*; blocks: nn.8-10 print R). Gutter 985 body (lower region) / 987 footers.
    546: 7,  # leg-c14-15 (Cap. XIV ¶ 2 end-¶ 5 to 'admonitione'); blocks L nn.1-4 / R nn.5-7, no runover; anchors nn.1-6 left / n.7 right (nn.5-6 anchor left, print right). Gutter 1160 body / 1158 footers.
    547: 5,  # leg-c14-15 (Cap. XIV ¶ 5 end-¶ 6, Cap. XV ¶¶ 1-2 to 'candore'); n.4 RUNS OVER THE GUTTER (left block ends 'tanquam speciale opusculum', right opens 'edidit (Supplement.'); n.5 anchors left, prints right. Gutter 967 body (upper) / 964 (Cap. XV region) / 965 footers.
    548: 11, # leg-c14-15 (Cap. XV ¶ 2 end-¶ 7 to 'et omnium'); blocks L nn.1-5 / R nn.6-11; n.5 RUNS OVER THE GUTTER (left ends 'qui diu dubitavit. Ille', right opens 'etenim dubitando'); anchors nn.1-7 left / 8-11 right (nn.6-7 anchor left, print right). Gutter 1144 body / 1141 footers.
    549: 11, # SHARED. leg-c14-15 nn.1-6 (Cap. XV ¶ 7 end-¶ 9 and the printed Explicit, anchor n.6) / bon-leg-m1-3 nn.7-11 (anchor 7 on the § I subtitle; entries 7-11 print R). Blocks L nn.1-6 / R nn.7-11; anchors nn.1-3 left / nn.4-6 right. Gutter 968 body (upper) / 972 (lower) / 974 footers.
    550: 12, # bon-leg-m1-3 (§ I ¶¶ 2-5); no runover. Gutter 1160 body / 1164 footers.
    551: 7,  # bon-leg-m1-3 nn.1-5 § I ¶ 6 / epilogue, nn.6-7 § II (n.6 anchors on the `§ II.` subtitle, n.7 on *vocavit* ¶ 1). Gutter 966 body (upper) / 964 (lower) / 958 footers.
    552: 8,  # bon-leg-m1-3 § II ¶¶ 2-6 to 'dolorosis'; nn.1-8 anchored in order, no runover. Gutter 1180 body / 1184 lower / 1186 footers.
    553: 7,  # bon-leg-m1-3 § II ¶¶ 6 end-8, § III ¶¶ 1-2 to 'Quo abiit'; n.4 RUNS OVER THE GUTTER (left block ends '...ad basilicam', right opens 'in honorem S. Francisci aedificatam (an. 1230); cfr. supra c. 15, n. 8.'). Gutter 981 body / 979 lower / 977 footers.
    554: 10, # bon-leg-m1-3 § III ¶¶ 2 end-8 to 'fuit graviter'; n.5 RUNS OVER THE GUTTER (left block ends 'Inferius pro exenium', right opens '(munus) edd. eadem notione xenium'). Gutter 1156 body / 1156 lower / 1152 footers.
    555: 11, # SHARED. bon-leg-m1-3 nn.1-7 (§ II/§ III ¶¶ 8 end-12, all in the LEFT footer block region; n.1 anchors *verbum* ¶ 8, n.7 *Albo* ¶ 12) / bon-leg-m4-8 nn.8-11 (n.8 on the full-measure `§ IV.` subtitle, n.9 on *Barulitano* ¶ 1 of § IV; Gutter 969 body / 970 lower / 973 footers.
    556: 11, # bon-leg-m4-8 § IV ¶¶ 1 end-5, unanchored `§ V.` heading and ¶ 1; n.6 RUNS OVER THE GUTTER (left block ends '...fuisse de Esculo', right opens '(Asculo in Piceno)'). Gutter 1150 body / 1143 footers.
    557: 11, # bon-leg-m4-8 § V ¶¶ 2-5; n.6 RUNS OVER THE GUTTER (left ends '...Burgundiae est. Codd.', right opens 'B I bene substituunt Alifia'); nn.4-5 share one printed line. Gutter 986 body / 983 footers.
    558: 7,  # bon-leg-m4-8 § VI ¶¶ 1-5 to 'faciem'; n.4 RUNS OVER THE GUTTER (left ends 'In fine propo-', right opens 'sitionis L legit:'). Gutter 1151 body / 1160 footers.
    559: 8,  # bon-leg-m4-8 § VI ¶ 5 end, § VII ¶¶ 1-6 to 'Illuminatus vocatus'; n.3 RUNS OVER THE GUTTER (left ends 'In provincia sancti Angeli', right opens 'requiescit Fogiae'); nn.6-7 share one printed line. Gutter 965 body / 968 footers.
    560: 9,  # bon-leg-m4-8 § VII ¶¶ 6 end-7, § VIII ¶¶ 1-2; n.4 RUNS OVER THE GUTTER (left ends '[Wadding. et', right opens 'ed. Sedul. Guillermus]'). Gutter 1166 body / 1161 footers.
    561: 11, # SHARED. bon-leg-m4-8 nn.1-9 (§ VIII ¶¶ 3-7; nn.6-7 share one printed line; no runover) / bon-leg-m9-10 nn.10-11 (n.10 on the `§ IX.` subtitle, n.11 on *Symo*). Gutter 966 body / 961 footers.
    562: 10, # bon-leg-m9-10 § IX ¶ 1 end-¶ 4, § X ¶ 1 to 'non modicum'; nn.1-5 L / nn.6-10 R; no runover. Gutter 1158-1163 body / 1164 footers.
    563: 12, # bon-leg-m9-10 § X ¶ 1 end-¶ 5 to 'ad sua loca'; n.6 RUNS OVER THE GUTTER (left ends '...Brucus pro bru-', right opens 'chus, Gr. βροῦχος'). Gutter 963-964 body / 965 footers.
    564: 9,  # bon-leg-m9-10 § X ¶ 5 end-¶ 9, Explicit; n.1 RUNS OVER THE GUTTER (left ends '...saecularium admira-', right opens 'tione, qui tunc aderant'). Gutter 1158-1164 body / 1168 footers.
    565: 7,  # legm-t1-2 (Opusc. XXIV, the Legenda minor; display leaf: INCIPIT anchor n.1, section 1 Lessons 1-3); blocks L nn.1-2 / R nn.3-7, no runover; anchors nn.1-5 left (n.1 INCIPIT, n.2 Lectio prima), n.6 left, n.7 right. Gutter 986 body / 957-1074 footers (rule 983-986).
    566: 10, # legm-t1-2 (section 1 Lessons 4-7 and the head of Lesson 8); blocks L nn.1-6 / R nn.7-10, no runover. Gutter 1134 body / footers.
    567: 11, # legm-t1-2 (tail of Lesson 8, Lesson 9, the section 2 title n.3, section 2 Lessons 1-3); blocks L nn.1-6 / R nn.7-11, n.9 wraps inside its block, no runover. Gutter 975-979 body / 984 footers.
    568: 10, # legm-t1-2 (section 2 Lesson 3 end-Lesson 7 to 'adeo vigorem'); blocks L nn.1-4 / R nn.5-10, no runover. Gutter 1161 body / 1158 footers.
    569: 12, # SHARED. legm-t1-2 nn.1-5 (section 2 Lesson 7 end, Lessons 8-9: obtinuit ... conversorum; n.5 four lines) / legm-t3-4 nn.6-12 (section 3 title, Lessons 1-2: n.6 Ibid. c. 5. n. 1. 2. -- Cod. A praemittit Tertia die ... n.12 Cod. M subiiceret; n.11 wraps to a second line shared with n.12); blocks L nn.1-5 / R nn.6-12. Gutter 976-977 body / 976 footers.
    570: 10, # legm-t3-4 (section 3 Lesson 2 end-Lesson 6 to 'ac si idem vir sanctus ut'); blocks L nn.1-4 / R nn.5-10, n.4 three lines, no runover. n.7 Ibid. c. 9. n. 1. et c. 8. n. 6.
    571: 12, # legm-t3-4 (section 3 Lesson 6 end-Lesson 9, section 4 title unanchored, Lessons 1-2 to 'nitebantur ipsum'); blocks L nn.1-5 / R nn.6-12, nn.8-9 share a line, no runover. Gutter 970.
    572: 12, # legm-t3-4 (section 4 Lesson 2 end-Lesson 6); blocks L nn.1-6 / R nn.7-12, nn.8-9 share a line, no runover. Gutter 1151. Footers read once (rulings 693/694).
    573: 10, # SHARED. legm-t3-4 nn.1-8 (section 4 Lessons 7-9 to 'introiret.'; L nn.1-5 / R nn.6-8) / legm-t5-6 nn.9-10 (section 5 title, Lesson 1: n.9 on Lectio prima, n.10 on Christus). Gutter 965. Footers read once (rulings 693/694).
    574: 11, # legm-t5-6 (section 5 Lesson 1 end-Lesson 6, the break 574 | 575 paragraph-clean); blocks L nn.1-6 / R nn.7-11 (n.6 Sap. 16, 24 flush right on n.5's line), no runover.
    575: 10, # legm-t5-6 (section 5 Lessons 7-9, section 6 title unanchored, Lessons 1-2 begun to 'ideo'); blocks L nn.1-5 / R nn.6-10, no runover. Footers read once (rulings 693/694).
    576: 12, # legm-t5-6 (section 6 Lesson 2 end-Lesson 6, Lesson 7 begun to 'et quod'); leaf shifted right (L 285-1185 / R 1205-2090); blocks L nn.1-5 / R nn.6-12, no runover. Footers read once (rulings 693/694).
    577: 13, # SHARED. legm-t5-6 nn.1-7 (section 6 Lesson 7 end, Lessons 8-9 to 'firmaverunt.'; L nn.1-6 / R n.7 = anchor 'Lectio nona') / legm-t7 nn.8-13 (section 7 title unanchored, Lesson 1 n.8 on the heading, n.9 'ascendens', n.10 'corpusque', Lesson 2 n.11 on the heading, nn.12-13; right column; the nn.8-13 are the right-hand block, one line each, no runover). Gutter about 960. Footers read once (rulings 693/694).
    578: 11, # legm-t7 (section 7 Lessons 3-7 to 'leprosos'); blocks L nn.1-5 / R nn.6-11 (n.3 four lines; n.5 Gen. 48, 10 runs over the GUTTER, its last words `senectute. Ibid. v. 14 ... crucis.` are the first two lines of the right block, no page-crossing); leaf shifted right (L about 255-1140 / R about 1150-2040, right marginalia clipped). Footers read once (rulings 693/694).
    579: 7, # legm-t7 (section 7 Lesson 7 end, Lessons 8-9, Amen, the EXPLICIT; the work ends here); blocks L nn.1-5 / R nn.6-7 (n.6 two lines, n.7 three lines), no runover. Footers read once (rulings 693/694).
    583: 11, # bon-spd-prol-c1-2 (App. Opusc. I opens; display-title anchor n.1, Prologus nn.2-11).
    584: 14, # bon-spd-prol-c1-2 (Prologus end, Pars I, Cap. I-II; L block nn.1-7 / R nn.8-14); no runover.
    585: 14, # SHARED by body anchor: nn.1-4 bon-spd-prol-c1-2 (Cap. II end) / nn.5-14 bon-spd-c3-4 (Cap. III-IV on; L block nn.1-8 / R block nn.9-14; n.8 runs over the GUTTER). Plate-counted 14 at the build (2026-12-13).
    586: 15, # bon-spd-c3-4 (Cap. IV ¶4 end-¶9 to *ut qui dat*); blocks L / R, n.9 runs over the GUTTER. Plate-counted at the build (2026-12-13).
    587: 14, # SHARED by body anchor: nn.1-10 bon-spd-c3-4 (Cap. IV ¶9 end-¶12, ends at *renuntiat voluntati.*; L block nn.1-6 / R block to n.14; n.6 runs over the GUTTER) / nn.11-14 bon-spd-c5-6 (Cap. V on; n.11 anchored in the Cap. V title *vitanda*). Plate-counted 14 at the build (2026-12-13).
    588: 16, # bon-spd-c5-6 (Cap. V ¶2 end-¶7 to *intemperantiae et praesumtionis est*); blocks L / R, n.9 runs over the GUTTER (left block ends `subli-`, right block `miores`). Plate-counted 16 at the build (2026-12-13).
    589: 15, # bon-spd-c5-6 (Cap. V ¶7 end-¶8, Cap. VI ¶¶1-4 head); blocks L nn.1-9 / R nn.10-15 = anchors; no runover. Plate-counted 15 at the build (2026-12-13).
    590: 15, # bon-spd-c5-6 (Cap. VI ¶4 end-¶8); blocks L nn.1-7 / R nn.8-15 = anchors; no runover; n.12 carries the Corrigendum (590 nota 12, ed. 1 -> ed. 2). Plate-counted 15 at the build (2026-12-13).
    591: 15, # SHARED by body anchor: nn.1-6 bon-spd-c5-6 (Cap. VI ¶¶9-10, ends at *agetur.*; L block nn.1-7) / nn.7-15 bon-spd-c7-10 (n.7 anchored on the sub-head *Secundo, de ipsa disciplina*; R block nn.8-15). Plate-counted 15 at the build (2026-12-13).
    592: 9,  # bon-spd-c7-10 (Cap. VIII ¶1 end, Cap. IX ¶¶1-4, Cap. X ¶¶1-3 head); blocks L nn.1-4 / R nn.5-9 = anchors; no runover. Plate-counted 9 at the build (2026-12-13).
    593: 15, # SHARED by body anchor: nn.1-5 bon-spd-c7-10 (Cap. X ¶3 end, above the `Capitulum XI.` heading; L register nn.1-8 / R register nn.9-15); nn.6-15 bon-spd-c11-14 (n.6 anchored on the Cap. XI title). No runover. Plate-counted 15 at the build (2026-12-13).
    594: 15, # bon-spd-c11-14 (Cap. XII ¶3 end, Cap. XIII ¶¶1-2); blocks L nn.1-9 / R nn.9(cont.)-15, n.9 runs over the GUTTER. Plate-counted 15 at the build (2026-12-13).
    595: 13, # SHARED by body anchor: nn.1-3 bon-spd-c11-14 (Cap. XIV, above the `Capitulum XV.` heading; L block nn.1-6 / R block nn.7-13); nn.4-13 bon-spd-c15-17 (n.4 anchored on the Cap. XV title). No runover. Plate-counted 13 at the build (2026-12-14).
    596: 10, # bon-spd-c15-17 (Cap. XV ¶¶5-12); blocks L nn.1-5 / R nn.6-10 = anchors; no runover. Plate-counted 10 at the build (2026-12-14).
    597: 10, # bon-spd-c15-17 (Cap. XV end, Cap. XVI ¶¶1-5 head); blocks L / R = anchors; no runover. Plate-counted 10 at the build (2026-12-14).
    598: 12, # bon-spd-c15-17 (Cap. XVI ¶5 end-¶6, Cap. XVII ¶¶1-4 head); blocks L nn.1-5 / R nn.6-12, n.5 runs over the GUTTER (`praescribun-`/`tur.`). Plate-counted 12 at the build (2026-12-14).
    599: 14, # bon-spd-c15-17 (Cap. XVII ¶4 end-¶9); blocks L nn.1-6 / R nn.7-14 = anchors; no runover. Plate-counted 14 at the build (2026-12-14).
    600: 15, # SHARED by body anchor: nn.1-6 bon-spd-c15-17 (Cap. XVII ¶¶10-11, L col above the `Capitulum XVIII.` heading); nn.7-15 the next chunk (n.7 anchored on the Cap. XVIII title; n.9 `secundo`, n.10 `circa ea`, n.11 the Cap. XIX title, n.12 `dicitur`, n.13 `probemus`, n.14 `tibiarum`, n.15 `inepti`). L block nn.1-9 / R block nn.10-15. Plate-counted 15 at the build (2026-12-14).
    601: 15, # bon-spd-c18-21 (Cap. XIX ¶2 end, Cap. XX ¶¶1-5 head); blocks L nn.1-8 / R nn.9-15 = anchors; no runover. Plate-counted 15 at the build (2026-12-14).
    602: 16, # bon-spd-c18-21 (Cap. XX ¶5 end-¶7, Cap. XXI ¶¶1-2 head); blocks L nn.1-7 / R nn.8-16; n.16 (`Du Cange, Glos-`) runs on to the top of the L footer block of p.603 (page crossing). Plate-counted 16 at the build (2026-12-14).
    603: 15, # bon-spd-c18-21 (Cap. XXI ¶2 end-¶6 head); blocks L (tail of p.602 n.16, nn.1-5) / R (rest of n.5, nn.6-15); n.5 runs over the GUTTER. Plate-counted 15 at the build (2026-12-14).
    604: 15, # SHARED by body anchor: nn.1-6 bon-spd-c18-21 (Cap. XXI ¶6 end-¶7, L col above the `Capitulum XXII.` heading); nn.7-15 the next chunk (n.7 anchored on the Cap. XXII title; n.8 `quando`, n.9 `ambigit`, n.10 `etiam`, n.11 `virgis`, n.12 `Hugo`, n.13 `sed`, n.14 `Benedictus`, n.15 `decretum`). L block nn.1-9 / R block nn.10-15; no runover. Plate-counted 15 at the build (2026-12-14).
    605: 18, # bon-spd-c22-24 (Cap. XXII ¶3 end-¶6, no chapter heading); blocks L nn.1-9 / R nn.10-18 = anchors; no runover. Plate-counted 18 at the build (2026-12-14).
    606: 14, # bon-spd-c22-24 (Cap. XXII end, Cap. XXIII, Cap. XXIV ¶1); blocks nn.1-14 = anchors; n.14 (`levavit et`) runs on to the top of the L footer block of p.607 (page crossing). Plate-counted 14 at the build (2026-12-14).
    607: 14, # SHARED by body anchor: nn.1-5 bon-spd-c22-24 (Cap. XXIV ¶¶2-3, L col above the `Capitulum XXV.` heading; anchors `quidem`, `membra`, `agitur`, `quodammodo`, `tibias`); nn.6-14 the next chunk (n.6 anchored on the Cap. XXV title; n.7 `attendi`, n.8 `Petrus` (runs over the GUTTER), n.9 `indicant`, n.10 `contradicitur`, n.11 `lata`, n.12 `quando`, n.13 `sapit`, n.14 `Emortui`); top of the L block = run-on of p.606 n.14. Plate-counted 14 at the build (2026-12-14).
    608: 14, # bon-spd-c25-29 (Cap. XXV ¶3 end-¶7, Cap. XXVI ¶1 head); blocks L nn.1-6 / R nn.7-14, n.7 runs from the L block into the top of the R block (footer run-on); n.9 marker prints worn (settled by sequence). Plate-counted 14 at the build (2026-12-14).
    609: 13, # bon-spd-c25-29 (Cap. XXVI end, Cap. XXVII, Cap. XXVIII ¶1 and ¶2 head); blocks L nn.1-8 / R nn.9-13 = anchors; n.8 last word unresolved (`vet`|`atio.`). Plate-counted 13 at the build (2026-12-14).
    610: 14, # bon-spd-c25-29 (Cap. XXVIII ¶2 end, Cap. XXIX ¶¶1-3 head); blocks L nn.1-6 / R nn.7-14 = anchors; no runover. Plate-counted 14 at the build (2026-12-14).
    611: 11, # SHARED by body anchor: nn.1-2 bon-spd-c25-29 (Cap. XXIX end, L col above the `Capitulum XXX.` heading; anchors `uniformitatem`, `omnibus`); nn.3-11 the next chunk (n.3 the Cap. XXX title `hospitio`, n.4 `nimis`, n.5 `obviatur`, n.6 `Apostolus`, n.7 `quidam`, n.8 `meridiano`, n.9 `expediat`, n.10 `superstitiosum`, n.11 `dimitti`; L block nn.1-8 / R block nn.9-11). Plate-counted 11 at the build (2026-12-14).
    612: 13, # bon-spd-c30-32 (Cap. XXX ¶4 end-¶7, Cap. XXXI ¶1 head); blocks nn.1-13 = anchors; no runover. Plate-counted 13 at the build (2026-12-14).
    613: 18, # bon-spd-c30-32 (Cap. XXXI end, Cap. XXXII ¶¶1-2 head); nn.1-18 = anchors; no runover. Plate-counted 18 at the build (2026-12-14).
    614: 15, # bon-spd-c30-32 (Cap. XXXII ¶2 end-¶7, Pars I Explicit, n.15); L block nn.1-9 / R block nn.10-15 = anchors; no runover. Plate-counted 15 at the build (2026-12-14).
    615: 13, # bon-spd-p2-c1-3 (Pars II head, intro, Cap. I ¶¶1-5; L block nn.1-8 / R block nn.9-13; n.8 runs over the GUTTER, ledgered). Plate-counted 13 at the build (2026-12-14).
    616: 13, # bon-spd-p2-c1-3 (Cap. I end, Cap. II ¶¶1-2 head; L block nn.1-7 / R block nn.8-13); no runover. Plate-counted 13 at the build (2026-12-14).
    617: 15, # bon-spd-p2-c1-3 (Cap. II ¶2 end-end, Cap. III ¶1 head); L block nn.1-6 / R block nn.7-15; n.6 runs over the GUTTER (ledgered). Plate-counted 15 at the build (2026-12-14).
    618: 15, # bon-spd-p2-c1-3 (Cap. III ¶1 end-¶7 head); L block nn.1-8 / R block nn.9-15; n.8 runs over the GUTTER (ledgered). Plate-counted 15 at the build (2026-12-14).
    619: 17, # SHARED by body anchor: nn.1-4 bon-spd-p2-c1-3 (Cap. III ¶7 end, ¶8; anchors `socialitate`, `offendis`, `pauca`, `Fratribus`) / nn.5-17 bon-spd-p2-c4-6 (n.5 `Firmacula`, n.6 `quidam`, n.7 `cupiunt`, n.8 Cap. V title, nn.9-17 Cap. V; L block nn.1-8 / R block nn.9-17; no runover). Plate-counted 17 at the build (2026-12-14).
    620: 13, # bon-spd-p2-c4-6 (Cap. V ¶3 end-¶7, Cap. VI title and ¶1 head); L block nn.1-5 / R block nn.6-13; no runover. Plate-counted 13 at the build (2026-12-14).
    621: 16, # bon-spd-p2-c4-6 (Cap. VI ¶1 end-¶6 head); L block nn.1-8 / R block nn.9-16; no runover. Plate-counted 16 at the build (2026-12-14).
    622: 13, # bon-spd-p2-c4-6 (Cap. VI ¶6 end-¶9, Explicit SPECULUM DISCIPLINAE); L block nn.1-7 / R block nn.8-13; no runover. Plate-counted 13 at the build (2026-12-14).
    623: 10, # bon-scon-prooem (App. Opusc. II opens; display-title anchor n.1, Prooemium).
    624: 11, # bon-scon-prooem (Prooemium paras 3-7).
    625: 10, # SHARED by body anchor: n.1 bon-scon-prooem (Prooemium end) / nn.2-10 bon-scon-c1-a (Cap. I on). Total counted 10 on the plate.
    626: 12, # bon-scon-c1-a (Cap. I paras 6-14); no runover. Plate-counted at the build (2026-12-13).
    627: 12, # bon-scon-c1-a (Cap. I paras 14-19, ends at *ita et de invidia est dicendum.*); no runover. Plate-counted at the build (2026-12-13).
    628: 13, # bon-scon-c1-b (Cap. I paras 20-25 begun; ¶20 opens the leaf, the clean cut from c1-a). Plate-counted at the build (2026-12-13).
    629: 9, # bon-scon-c1-b (Cap. I paras 25-30). Plate-counted at the build (2026-12-13).
    630: 14, # bon-scon-c1-b (Cap. I paras 30-38). Plate-counted at the build (2026-12-13).
    631: 10, # SHARED by body anchor: nn.1-3 bon-scon-c1-b (Cap. I end, paras 38 cont.-40: n.1 *Speculo*, n.2 *Matthaei quinto*, n.3 *dictum est*) / nn.4-10 bon-scon-c2 (Cap. II on; L block nn.1-5 / R nn.6-10, no runover). Plate-counted at the build (2026-12-13).
    632: 18, # bon-scon-c2 (Cap. II paras 4-12 begun; L block nn.1-8 / R nn.9-18); no runover. Plate-counted at the build (2026-12-13).
    633: 13, # bon-scon-c2 (Cap. II paras 12-18 begun; L nn.1-6 / R nn.7-13); no runover. Plate-counted at the build (2026-12-13).
    634: 13, # bon-scon-c2 (Cap. II paras 18-28 begun; L nn.1-5 / R nn.6-13); no runover. Plate-counted at the build (2026-12-13).
    635: 11, # SHARED by body anchor: nn.1-2 bon-scon-c2 (Cap. II end, ¶28 cont.-30: n.1 *Augustinus dicit*, n.2 *rationem*) / nn.3-11 bon-scon-c3 (Cap. III on, from *Canonica sua*). Total counted 11 on the plate (L nn.1-5 / R nn.6-11).
    636: 10, # bon-scon-c3-a (Cap. III paras 6-14; L nn.1-5 / R nn.6-10); no runover. Plate-counted at the build (2026-12-13).
    637: 11, # bon-scon-c3-a (Cap. III paras 15-21 begun; L nn.1-5 / R nn.6-11); no runover. Plate-counted at the build (2026-12-13).
    638: 13, # bon-scon-c3-a (Cap. III paras 21-29 begun); no runover. Plate-counted at the build (2026-12-13).
    639: 11, # SHARED by body anchor: nn.1-3 bon-scon-c3-a (Cap. III paras 29 cont.-30: n.1 *affectu*, n.2 *qui*, n.3 *Apostolum ad Romanos*) / nn.4-11 bon-scon-c3-b (from para 31 *Tertius ramus carnalis concupiscentiae*: n.4 *dictum est*). No runover. Plate-counted at the build (2026-12-13).
    640: 12, # bon-scon-c3-b (Cap. III paras 35 cont.-41 begun; L nn.1-6 / R nn.7-12); no runover. Plate-counted at the build (2026-12-13).
    641: 11, # bon-scon-c3-b (Cap. III paras 42-50 begun; L nn.1-6 / R nn.7-11); no runover. Plate-counted at the build (2026-12-13).
    642: 10, # bon-scon-c3-b (Cap. III paras 50 cont.-56, the end of Cap. III; L nn.1-4 / R nn.5-10); no runover. Plate-counted at the build (2026-12-13).
    643: 2, # bon-scon-epilogus (NOT Cap. III): the leaf opens with the Epilogus heading, so n.1 *Apostolum* and n.2 *contumelia* are both the Epilogus chunk's by body anchor. Plate-counted 2026-12-13 (hand-off).
    644: 1, # bon-scon-epilogus (Epilogus, second leaf): n.1 *ementis*, one-line footer; no runover. Plate-counted at the build (2026-12-13).
    645: 1, # bon-scon-epilogus (Epilogus, last leaf, to the Explicit): n.1 on `recurrat`, the editors' footer; no runover. Plate-counted at the build (2026-12-13).
    646: 10, # bon-sgv-prol-c1-8 (App. Opusc. III opens; Prologus heading anchor n.1, Cap. I). Plate-counted at the build (2026-12-13).
    647: 17, # bon-sgv-prol-c1-8 (Cap. I end, Cap. II-IV begun). Plate-counted at the build (2026-12-13).
    648: 14, # bon-sgv-prol-c1-8 (Cap. IV end-VIII). Plate-counted at the build (2026-12-13).
    649: 11, # SHARED by body anchor: nn.1-3 bon-sgv-prol-c1-8 (Cap. VIII tail) / nn.4-11 bon-sgv-c9-19 (Cap. IX on).
    650: 13, # bon-sgv-c9-19 (Cap. XII end-XV).
    651: 7, # bon-sgv-c9-19 (Cap. XVI-XIX); Cap. XX heading opens with no anchored note (chunk 3 bon-sgv-c20-30).
    652: 4, # bon-sgv-c20-30 (Cap. XX Dist. II-XXIV).
    653: 8, # bon-sgv-c20-30 (Cap. XXV-XXIX).
    654: 6, # bon-sgv-c20-30 (Cap. XXIX end-XXX); work ends at the Explicit.
    655: 12, # bon-ccs (App. Opusc. IV opens; display heading anchor n.1 + paragraphs 1-4 to *providerent*). Plate-counted at the build (2026-12-12).
    656: 14, # bon-ccs (paragraph 4 end-9 head). Plate-counted at the build (2026-12-12).
    657: 9, # bon-ccs (paragraph 9 tail-11, the Explicit; the work ends mid-leaf). Plate-counted at the build (2026-12-12).
    658: 10, # bon-cvh (App. Opusc. V opens; display heading anchor n.1, Divisio, Cap. I paragraphs 1-8). Plate-counted at the build (2026-12-13).
    659: 10, # bon-cvh (Cap. I paragraph 9, Cap. II paragraphs 1-4). Plate-counted at the build (2026-12-13).
    660: 15, # bon-cvh (Cap. II paragraphs 5-10 begun). Plate-counted at the build (2026-12-13).
    661: 15, # bon-cvh (Cap. II paragraph 10 end, Cap. III paragraphs 1-4 begun). Plate-counted at the build (2026-12-13).
    662: 9, # bon-cvh (Cap. III paragraph 4 end-7, the Explicit anchor n.9; the work ends mid-leaf). Plate-counted at the build (2026-12-13).
    663: 11, # bon-enov (App. Opusc. VI opens; display heading anchor n.1, salutation n.2, paragraphs 1-4 to *Oculos habent et non*). Plate-counted at the build (2026-12-13).
    664: 14, # bon-enov (paragraphs 4 end-11 begun; n.8 runs over the gutter). Plate-counted at the build (2026-12-13).
    665: 13, # bon-enov (paragraph 11 end-16 begun). Plate-counted at the build (2026-12-13).
    666: 8, # bon-enov (paragraph 16 end-18, closing paragraph, the Explicit; the work ends mid-leaf). Plate-counted at the build (2026-12-13).
    667: 6, # bon-rhy-laudismus (App. Opusc. VII opens; display heading anchors n.1-2, strophes 1-9). Plate-counted at the build (2026-12-13).
    668: 10, # bon-rhy-laudismus (strophes 10-28, full leaf). Plate-counted at the build (2026-12-13).
    669: 7, # nn.1-2 bon-rhy-laudismus (strophes 29-39 and the Explicit), nn.3-7 bon-rhy-philomena-a (heading anchor n.3, which runs over the gutter, then demulces, amicum, pia, elegi). Plate-counted at the builds (2026-12-13).
    670: 18, # bon-rhy-philomena-a (strophes 5-26; L block nn.1-8 / R nn.9-18). Plate-counted at the build (2026-12-13).
    671: 19, # bon-rhy-philomena-a (strophes 27-47; L block nn.1-10 / R nn.10-19, n.10 runs over the gutter, dolo-|res). Plate-counted at the build (2026-12-13).
    672: 16, # bon-rhy-philomena-b (strophes 48-68; L block nn.1-8 / R nn.9-16). Plate-counted at the build (2026-12-13).
    673: 17, # bon-rhy-philomena-b (strophes 69-86; L block nn.1-9 / R nn.10-17; the numeral of n.16 prints like 18, the body anchor is 16). Plate-counted at the build (2026-12-13).
    674: 11, # nn.1-2 bon-rhy-philomena-b, nn.3-11 bon-rhy-septem-verbis (piece III, from the heading; n.3 on the heading runs over the gutter). Plate-counted at the build (2026-12-13).
    675: 10, # bon-rhy-septem-verbis (nn.1-10; L block nn.1-5, n.5 runs over the gutter, R nn.5-10). Plate-counted at the build (2026-12-13).
    676: 8, # nn.1-3 bon-rhy-septem-verbis, nn.4-8 bon-rhy-meditatio (piece IV; n.4 on its heading runs over the gutter). Plate-counted at the build (2026-12-13).
    677: 8, # nn.1-5 bon-rhy-meditatio, nn.6-8 bon-rhy-corona (piece V; n.6 on its heading runs over the gutter). Plate-counted at the build (2026-12-13).
    678: 6, # bon-rhy-corona (nn.1-6; L block nn.1-5 with nn.4-5 side by side on one line, n.6 begins L and runs over the gutter into R). Plate-counted at the build (2026-12-13).
}

# Vol IX: notes per page, counted on the archive page image. pp. 30 and 34 are shared with sermons not yet built.
KNOWN_TOTALS_VOL9 = {
    8: 22,   # ars-n1-14, from the note to the title; the editors' introduction above it has none on this page
    9: 19,   # ars-n1-14
    10: 17,
    11: 15,  # all in ars-n1-14 (n. 15 opens at the foot without a note)
    12: 14,  # ars-n15-28
    13: 18,
    14: 16,  # n. 9 runs over the gutter
    15: 29,  # n. 14 runs over the gutter
    16: 24,  # nn. 1-15 ars-n15-28, nn. 16-18 ars-n29, nn. 19-24 ars-n30-41
    17: 12,  # ars-n30-41
    18: 13,  # n. 8 runs over the gutter
    19: 21,  # n. 1 ars-n30-41, nn. 2-21 ars-n42-51
    20: 13,  # ars-n42-51
    21: 6,
    23: 4,   # adventus-1-s1 (pp. 23-26 all s1); n. 1 runs over the gutter
    24: 10,
    25: 12,  # n. 3 runs over the gutter
    26: 10,  # n. 8 runs over the gutter
    27: 5,   # all s2 (s1 closes at the head of the page without a note); n. 1 runs over the gutter
    28: 12,
    29: 12,  # nn. 1-10 s2, nn. 11-12 s3 (n. 11 runs over the gutter)
    30: 23,  # nn. 1-7 s3, nn. 8-20 s4, nn. 21-23 s5
    31: 20,  # adventus-1-s5; n. 12 runs over the gutter
    32: 19,  # nn. 1-7 s5, nn. 8-17 s6 (n. 11 runs over the gutter), nn. 18-19 s7
    33: 20,  # nn. 1-6 s7, nn. 7-20 s8
    34: 18,  # all s9 (s8 closes at the head of the page without a note)
    35: 9,   # nn. 1-3 s9, nn. 4-6 s10, nn. 7-9 s11
    36: 18,  # nn. 1-13 s11, nn. 14-18 s12
    37: 23,  # nn. 1-14 s12, nn. 15-23 s13
    38: 14,  # nn. 1-3 s13, nn. 4-14 s14
    39: 19,  # nn. 1-5 s14, nn. 6-17 s15, nn. 18-19 s16
    40: 17,  # nn. 1-11 s16, nn. 12-17 s17
    41: 19,  # nn. 1-12 s18, nn. 13-19 s19
    42: 24,  # nn. 1-8 s19, nn. 9-22 s20, nn. 23-24 s21
    43: 16,  # nn. 1-4 s21, nn. 5-16 s22
    44: 14,  # all s22
    45: 10,  # nn. 1-3 s22, nn. 4-10 adventus-2-s1 (n. 6 runs over the gutter)
    46: 9,   # all adventus-2-s1
    47: 10,  # all s1
    48: 15,  # nn. 1-5 s1, nn. 6-15 s2 (n. 8 runs over the gutter)
    49: 26,  # nn. 1-6 s2, nn. 7-26 s3
    50: 16,  # nn. 1-4 s3, nn. 5-16 s4
    51: 14,  # nn. 1-8 s4, nn. 9-14 s5
    52: 18,  # nn. 1-15 s5, nn. 16-18 s6
    53: 17,  # all s6; n. 13 runs over the gutter
    54: 10,  # all s6
    55: 17,  # nn. 1-8 s6, nn. 9-15 s7, nn. 16-17 s8
    56: 15,  # all s9 (s8 closes at the head of the page without a note)
    74: 9,  # n. 1 Dominica III; nn. 2-9 adventus-4-s1
    75: 11,  # all s1
    76: 15,  # nn. 1-6 s1, nn. 7-15 s2
    77: 20,  # nn. 1-2 s2; nn. 3-13 s3 (n. 3 printed in s2, moved by the Corrigenda; runs over the gutter); nn. 14-20 s4
    78: 27,  # nn. 1-8 s5, nn. 9-27 s6
    79: 17,  # all s6
    80: 15,  # all s6; n. 9 printed without its numeral
    81: 18,  # all s6
    82: 19,  # nn. 1-11 s6, nn. 12-19 s7
    57: 8,  # all Dominica III Adventus Sermo I
    58: 12,  # adventus-3-s1
    59: 14,  # nn. 1-8 s1, nn. 9-14 s2 (n. 9 runs over the gutter)
    60: 13,  # adventus-3-s2
    61: 13,  # s2
    62: 16,  # s2
    63: 12,  # s2
    64: 8,  # s2 (nn. 2-8 its Collatio)
    65: 14,  # s2
    66: 15,  # s2
    67: 18,  # n. 1 s2, nn. 2-11 s3, nn. 12-18 s4
    68: 23,  # nn. 1-9 s4, nn. 10-17 s5, nn. 18-23 s6
    69: 19,  # n. 1 s6, nn. 2-9 s7, nn. 10-15 s8, nn. 16-19 s9
    70: 20,  # nn. 1-3 s9, nn. 4-9 s10, nn. 10-20 s11
    71: 12,  # n. 1 s11, nn. 2-3 s12, nn. 4-12 s13
    72: 16,  # nn. 1-13 s13, nn. 14-16 s14
    73: 13,  # adventus-3-s14
    83: 28,  # nn. 1-3 s7, nn. 4-18 s8, nn. 19-28 s9
    84: 32,  # nn. 1-3 s9, nn. 4-20 s10, nn. 21-32 s11
    85: 17,  # nn. 1-2 s11, nn. 3-14 s12 (n. 14 runs over the gutter), nn. 15-17 s13
    86: 24,  # nn. 1-7 s13, nn. 8-18 s14, nn. 19-20 s15, nn. 21-24 s16
    87: 24,  # nn. 1-12 s16, nn. 13-21 s17, nn. 22-24 s18
    88: 11,  # all vigilia-nativitatis-s1; adventus-4-s18 closes at the head without a note
    89: 21,  # all vigilia-nativitatis-s1
    90: 20,  # all s1
    91: 16,  # all s1
    92: 21,  # nn. 1-19 s1 (n. 12 runs over the gutter), nn. 20-21 s2
    93: 11,  # nn. 1-7 s2, nn. 8-9 s3, nn. 10-11 s4 (n. 10 runs over the gutter)
    94: 12,  # nn. 1-8 s4, nn. 9-12 s5
    95: 9,   # nn. 1-4 s6, nn. 5-9 s7 (s5 closes at the head without a note)
    96: 9,   # nn. 1-5 s8, nn. 6-9 s9
    97: 9,   # nn. 1-2 s9, nn. 3-7 s10, nn. 8-9 s11
    98: 13,  # all s11
    99: 9,   # nn. 1-6 s11, nn. 7-9 s12
    100: 10,  # all s12
    101: 16,  # all s12
    102: 10,  # nn. 1-6 vigilia-nativitatis, nn. 7-10 nativitas-domini-s1 (n. 7 runs over the gutter)
    103: 10,  # all s1
    104: 12,  # all s1
    105: 13,  # all s1
    106: 13,  # nn. 1-7 s1, nn. 8-13 s2 (n. 8 runs over the gutter)
    107: 8,   # all s2
    108: 12,  # all s2
    109: 14,  # all s2
    110: 11,  # nn. 1-7 s2, nn. 8-11 s3
    111: 13,  # all s3
    112: 16,  # nn. 1-15 s3, n. 16 s4
    113: 10,  # all s4
    114: 16,  # nn. 1-6 s5, nn. 7-16 s6
    115: 10,  # nn. 1-6 s6, nn. 7-10 s7
    116: 12,  # nn. 1-4 s8, nn. 5-10 s9, nn. 11-12 s10
    117: 13,  # nativitas-domini: nn. 1-6 s10, nn. 7-10 s11, nn. 11-13 s12
    118: 13,  # nn. 1-3 s12, nn. 4-7 s13, nn. 8-11 s14, nn. 12-13 s15
    119: 16,  # nn. 1-7 s15, nn. 8-14 s16, nn. 15-16 s17
    120: 12,  # nn. 1-4 s17, nn. 5-11 s18, n. 12 s19
    121: 10,  # nn. 1-8 s19, nn. 9-10 s20
    122: 12,  # nn. 1-3 s20, nn. 4-10 s21, nn. 11-12 s22
    123: 8,  # nn. 1-6 s22, nn. 7-8 s23
    124: 7,  # n. 1 s23, nn. 2-3 s24, nn. 4-5 s25, nn. 6-7 s26 (n. 6 runs over the gutter)
    125: 9,  # all s26
    126: 14,  # n. 1 s26, nn. 2-14 s27
    127: 10,  # all s27
    128: 13,  # nn. 1-3 s27, nn. 4-13 s28
    129: 11,  # nn. 1-3 s28, nn. 4-11 infra-octavam-nativitatis-s1
    130: 10,  # all infra-octavam-nativitatis-s1
    131: 6,  # all s1
    132: 11,  # nn. 1-8 s1, nn. 9-11 s2
    133: 13,  # nn. 1-5 s2, nn. 6-13 circumcisio s1 (n. 6 runs over the gutter)
    145: 10,  # all epiphania-s1
    146: 8,  # all s1
    147: 10,  # all s1
    148: 10,  # all s1
    149: 6,  # all s1 (nn. 4-6 its Collatio)
    150: 8,  # all s1
    151: 10,  # nn. 1-3 epiphania-s1, nn. 4-10 s2 (n. 4 runs over the gutter)
    152: 8,  # all s2
    153: 15,  # all s2
    154: 13,  # all s2
    155: 12,  # all s2 (nn. 5-12 its Schema)
    156: 15,  # nn. 1-8 epiphania-s2 Schema, nn. 9-15 s3 (n. 9 runs over the gutter)
    157: 11,  # epiphania-s3
    158: 11,  # s3
    159: 14,  # s3
    160: 8,  # s3 (nn. 4-8 its Schema)
    161: 9,  # nn. 1-4 s3, nn. 5-9 s4 (n. 5 runs over the gutter)
    162: 11,  # epiphania-s4
    163: 15,  # nn. 1-13 s4 (nn. 7-13 its Schema), nn. 14-15 s5
    164: 12,  # s5
    165: 11,  # nn. 1-2 s5, nn. 3-11 s6
    166: 13,  # nn. 1-2 s6, nn. 3-7 s7, nn. 8-9 s8, nn. 10-13 s9
    167: 12,  # nn. 1-5 s10, nn. 6-9 s11, nn. 10-12 s12
    168: 15,  # nn. 1-4 s12, nn. 5-11 s13, nn. 12-15 s14
    169: 11,  # n. 1 s14, nn. 2-4 s15, nn. 5-7 s16, nn. 8-11 s17
    170: 14,  # nn. 1-3 s18, nn. 4-6 s19, nn. 7-10 s20, nn. 11-14 s21
    179: 7,  # post-epiphaniam-2-s1 (the Octave above the heading has none)
    180: 8,
    181: 13, # nn. 10-13 its Schema
    182: 12, # n. 1 post-epiphaniam-2-s1 Schema, nn. 2-3 s2, nn. 4-12 s3
    216: 6,  # quadragesima-2-s1
    217: 8,  # quadragesima-2-s1
    218: 12,  # quadragesima-2-s1
    219: 12,  # nn. 1-2 quadragesima-2-s1, nn. 3-8 its s2, nn. 9-12 its s3
    220: 14,  # nn. 1-10 quadragesima-2-s3, nn. 11-14 its s4
    221: 11,  # nn. 1-3 quadragesima-2-s4, nn. 4-9 its s5, nn. 10-11 its feria-2
    222: 9,  # nn. 1-3 quadragesima-2-feria-2, nn. 4-9 quadragesima-3-s1
    223: 10,  # quadragesima-3-s1
    224: 12,  # nn. 1-8 quadragesima-3-s1, nn. 9-12 its s2
    225: 7,  # quadragesima-3-s2
    226: 12,  # quadragesima-3-s2
    227: 8,  # quadragesima-3-s2
    228: 8,  # quadragesima-3-s2
    229: 13,  # nn. 1-11 quadragesima-3-s2 (n. 10 runs over the gutter), nn. 12-13 its s3
    230: 11,  # nn. 1-6 quadragesima-3-s3, nn. 7-11 its s4
    231: 11,  # nn. 1-3 quadragesima-3-s4, nn. 4-9 its s5, nn. 10-11 quadragesima-4-s1
    306: 8,  # post-pascha-3-s1
    307: 9,  # post-pascha-3-s1
    308: 11,  # nn. 1-3 post-pascha-3-s1, nn. 4-7 its s2, nn. 8-11 its s3
    309: 8,  # nn. 1-4 post-pascha-3-s3 (n. 4 runs over the gutter), nn. 5-8 post-pascha-4-s1
    310: 8,  # post-pascha-4-s1
    311: 13,  # nn. 1-4 post-pascha-4-s1, nn. 5-11 its s2, nn. 12-13 post-pascha-5-s1
    312: 6,  # post-pascha-5-s1
    313: 10,  # nn. 1-8 post-pascha-5-s1, nn. 9-10 its s2
    314: 8,  # nn. 1-3 post-pascha-5-s2, nn. 4-8 ascensio-s1 (n. 4 runs over the gutter)
    315: 8,  # ascensio-s1
    316: 8,  # ascensio-s1
    317: 12,  # ascensio-s1
    318: 13,  # n. 1 ascensio-s1, nn. 2-13 ascensio-s2
    319: 12,  # nn. 1-7 ascensio-s2, nn. 8-9 s3, nn. 10-12 s4
    320: 14,  # nn. 1-11 ascensio-s4, nn. 12-14 s5
    321: 17,  # nn. 1-8 ascensio-s5, nn. 9-14 s6, nn. 15-17 s7
    322: 12,  # ascensio-s7
    323: 10,  # ascensio-s7
    324: 14,  # nn. 1-4 ascensio-s7, nn. 5-14 s8
    325: 15,  # ascensio-s8
    326: 8,  # nn. 1-3 ascensio-s8, nn. 4-8 s9
    327: 11,  # ascensio-s9
    328: 12,  # nn. 1-7 infra-octavam-ascensionis-s1, nn. 8-12 s2
    329: 11,  # infra-octavam-ascensionis-s2
    330: 9,  # nn. 1-5 infra-octavam-ascensionis-s2, nn. 6-9 pentecoste-s1
    331: 7,  # pentecoste s1
    332: 9,  # pentecoste s1
    333: 13,  # pentecoste nn. 1-4 s1, 5-13 s2
    334: 12,  # pentecoste s2; n. 12 runs on to p. 335
    335: 14,  # pentecoste nn. 1-6 s3, 7-12 s4, 13-14 s5
    336: 14,  # pentecoste nn. 1-12 s5, 13-14 s6
    337: 8,  # pentecoste nn. 1-3 s6, 4-8 s7
    338: 7,  # pentecoste s7
    339: 10,  # pentecoste nn. 1-7 s7, 8-10 s8
    340: 12,  # pentecoste s8
    341: 10,  # pentecoste nn. 1-3 s8, 4-10 s9
    342: 10,  # pentecoste s9
    343: 11,  # pentecoste s9
    344: 7,  # pentecoste s9
    345: 17,  # pentecoste nn. 1-4 s9, 5-17 s10
    346: 9,  # pentecoste s10
    347: 10,  # post-pentecosten-1-s1
    348: 10,  # post-pentecosten-1-s1 (n. 2 runs over the gutter)
    349: 12,  # nn. 1-4 post-pentecosten-1-s1, nn. 5-12 its s2 (n. 5 runs over the gutter)
    350: 12,  # post-pentecosten-1-s2
    351: 14,  # nn. 1-12 post-pentecosten-1-s2, nn. 13-14 trinitas
    352: 11,  # trinitas
    353: 10,  # trinitas
    354: 10,  # trinitas
    355: 11,  # trinitas
    356: 11,  # trinitas
    357: 10,  # nn. 1-6 trinitas, nn. 7-10 post-pentecosten-2-s1
    358: 6,  # post-pentecosten-2-s1
    359: 11,  # post-pentecosten-2-s1
    360: 13,  # nn. 1-2 post-pentecosten-2-s1, nn. 3-11 its s2, nn. 12-13 its s3
    361: 8,  # post-pentecosten-2-s3
    362: 7,  # post-pentecosten-2-s3
    363: 10,  # post-pentecosten-2-s3
    364: 10,  # nn. 1-5 post-pentecosten-2-s3, nn. 6-10 its s4 (n. 6 runs over the gutter)
    365: 9,  # post-pentecosten-2-s4
    366: 12,  # nn. 1-10 post-pentecosten-2-s4, nn. 11-12 post-pentecosten-3-s1
    367: 11,  # post-pentecosten-3-s1
    368: 9,  # post-pentecosten-3-s1
    369: 7,  # nn. 1-4 post-pentecosten-3-s1, nn. 5-7 its s2
    370: 13,  # nn. 1-3 post-pentecosten-3-s2, nn. 4-7 its s3, nn. 8-13 its s4
    371: 13,  # post-pentecosten-3-s4
    372: 15,  # nn. 1-13 post-pentecosten-3-s4 (nn. 3-13 its Schema), nn. 14-15 post-pentecosten-4-s1
    535: 10,  # nn. 1-4 translatio-francisci, nn. 5-10 antonius (n. 5 runs over the gutter)
    536: 12,  # antonius
    537: 8,  # antonius (n. 5 runs over the gutter)
    538: 9,  # nn. 1-6 antonius, nn. 7-9 ioannes-baptista-s1
    539: 4,
    540: 4,
    541: 7,
    542: 6,
    543: 9,  # nn. 1-4 ioannes-baptista-s1, nn. 5-9 its s2 (n. 5 runs over the gutter)
    544: 11,  # ioannes-baptista-s2
    545: 8,  # ioannes-baptista-s2
    546: 11,  # nn. 1-9 ioannes-baptista-s2, nn. 10-11 petrus-paulus-s1
    547: 10,  # petrus-paulus-s1
    548: 11,  # petrus-paulus-s1
    549: 11,  # nn. 1-5 petrus-paulus-s1, nn. 6-11 its s2 (n. 6 runs over the gutter)
    550: 8,  # petrus-paulus-s2 (n. 4 runs over the gutter)
    551: 10,  # petrus-paulus-s2
    552: 11,  # nn. 1-6 petrus-paulus-s2, nn. 7-11 its s3 (n. 7 runs over the gutter)
    553: 7,  # petrus-paulus-s3 (n. 4 runs over the gutter)
    554: 8,  # nn. 1-6 petrus-paulus-s3, nn. 7-8 maria-magdalena-s1
    555: 8,  # maria-magdalena-s1
    556: 10,  # maria-magdalena-s1
    557: 9,  # maria-magdalena-s1
    558: 10,  # nn. 1-3 maria-magdalena-s1, nn. 4-10 its s2
    559: 15,  # maria-magdalena-s2
    560: 11,  # nn. 1-5 maria-magdalena-s2, nn. 6-11 its s3
    561: 11,  # maria-magdalena-s3
    562: 13,  # nn. 1-10 maria-magdalena-s3, nn. 11-13 dominicus
    563: 11,  # dominicus
    564: 11,  # dominicus
    565: 13,  # nn. 1-11 dominicus, nn. 12-13 laurentius
    566: 10,  # laurentius
    567: 10,  # laurentius
    568: 11,  # laurentius
    134: 11,  # circumcisio-s1
    135: 8,  # circumcisio-s1
    136: 10,  # circumcisio-s1
    137: 8,  # circumcisio-s1
    138: 9,  # circumcisio-s1; n. 9 replaced by the corrigenda
    139: 15,  # nn. 1-10 s1, nn. 11-15 s2
    140: 13,  # nn. 1-5 s3, nn. 6-13 s4 (n. 6 runs over the gutter)
    141: 11,  # nn. 1-6 s4, nn. 7-11 s5
    142: 10,  # nn. 1-8 s6, nn. 9-10 s7
    143: 15,  # nn. 1-7 s7, nn. 8-10 s8, nn. 11-12 s9, nn. 13-15 s10
    144: 13,  # vigilia-epiphaniae: nn. 1-3 s1, nn. 4-7 s2, nn. 8-13 s3
    183: 8,  # n. 1-4 post-epiphaniam-2-s3; nn. 5-8 post-epiphaniam-3-s1; n. 5 runs over the gutter
    184: 7,  # post-epiphaniam-3-s1
    185: 6,  # post-epiphaniam-3-s1
    186: 10,  # nn. 1-5 s1 and its Schema; nn. 6-10 s2
    187: 13,  # n. 1 s2; nn. 2-13 s3; n. 8 runs over the gutter
    188: 8,  # post-epiphaniam-4-s1
    189: 6,  # post-epiphaniam-4-s1
    190: 8,  # nn. 1-2 s1, nn. 3-8 s2
    191: 16,  # nn. 1-9 s3, nn. 10-16 s4
    192: 12,  # n. 1 post-epiphaniam-4-s4, nn. 2-9 its s5 (n. 8 runs over the gutter), nn. 10-12 post-epiphaniam-5-s1
    171: 7,  # infra-octavam-epiphaniae-s1
    172: 8,  # all s1
    173: 12,  # all s1 (nn. 11-12 its Schema)
    174: 12,  # nn. 1-3 s1, nn. 4-8 s2, nn. 9-12 s3
    175: 17,  # nn. 1-11 s3, nn. 12-15 s4, nn. 16-17 s5
    176: 12,  # n. 1 s5, nn. 2-7 s6, nn. 8-12 s7 (n. 8 runs over the gutter)
    177: 14,  # nn. 1-12 s7, nn. 13-14 s8
    178: 13,  # nn. 1-2 s8, nn. 3-13 octava-epiphaniae s1-s3
    193: 8,  # post-epiphaniam-5-s1
    194: 6,  # post-epiphaniam-5-s1
    195: 11,  # n. 1 post-epiphaniam-5-s1, nn. 2-9 its s2, nn. 10-11 septuagesima
    196: 7,  # septuagesima
    197: 8,  # septuagesima
    198: 11,  # nn. 1-5 septuagesima, nn. 6-11 sexagesima
    199: 7,  # sexagesima
    200: 6,  # sexagesima; n. 4 runs over the gutter
    201: 7,  # nn. 1-4 sexagesima, nn. 5-7 quinquagesima
    202: 12,  # quinquagesima
    203: 12,  # quinquagesima; n. 7 runs over the gutter
    204: 7,  # nn. 1-4 quinquagesima, nn. 5-7 quadragesima-1-s1
    205: 7,  # quadragesima-1-s1
    206: 7,  # quadragesima-1-s1
    207: 11,  # quadragesima-1-s1
    208: 6,  # n. 1 quadragesima-1-s1, nn. 2-6 its s2; n. 2 runs over the gutter
    209: 8,  # quadragesima-1-s2
    210: 11,  # quadragesima-1-s2
    211: 8,  # quadragesima-1-s2
    212: 11,  # n. 1 quadragesima-1-s2, nn. 2-6 its feria-3, nn. 7-11 its feria-4
    213: 10,  # nn. 1-2 quadragesima-1-feria-4, nn. 3-10 its feria-5
    214: 11,  # nn. 1-6 quadragesima-1-feria-5, nn. 7-11 its feria-6
    215: 11,  # nn. 1-7 quadragesima-1-feria-6, nn. 8-11 quadragesima-2-s1
    232: 7,  # quadragesima-4-s1
    233: 9,  # quadragesima-4-s1
    234: 14,  # nn. 1-5 quadragesima-4-s1, nn. 6-14 its s2 (n. 8 runs over the gutter)
    235: 12,  # nn. 1-6 quadragesima-4-s2, nn. 7-12 its s3
    236: 10,  # n. 1 quadragesima-4-s3, nn. 2-6 its s4, nn. 7-10 its s5
    237: 10,  # nn. 1-4 quadragesima-4-s5, nn. 5-10 dominica-de-passione-s1 (n. 5 runs over the gutter)
    238: 7,  # dominica-de-passione-s1
    239: 7,  # nn. 1-5 dominica-de-passione-s1, nn. 6-7 its s2
    240: 11,  # nn. 1-4 dominica-de-passione-s2, nn. 5-11 its s3
    241: 15,  # nn. 1-3 dominica-de-passione-s3, nn. 4-11 its s4 (n. 9 runs over the gutter), nn. 12-15 dominica-in-palmis-s1
    242: 4,  # dominica-in-palmis-s1; n. 4 runs over the gutter
    243: 7,  # dominica-in-palmis-s1
    244: 6,  # nn. 1-3 dominica-in-palmis-s1, nn. 4-6 its s2 (n. 4 runs over the gutter)
    245: 16,  # nn. 1-12 dominica-in-palmis-s2, nn. 13-16 its s3
    246: 13,  # nn. 1-4 dominica-in-palmis-s3, nn. 5-13 in-palmis-feria-2 (n. 5 runs over the gutter)
    247: 8,  # nn. 1-2 in-palmis-feria-2, nn. 3-8 coena-domini-s1
    248: 11,  # coena-domini-s1
    249: 13,  # coena-domini-s1
    250: 13,  # nn. 1-2 coena-domini-s1, nn. 3-13 its s2
    251: 12,  # coena-domini-s2
    252: 9,  # coena-domini-s2
    253: 18,  # nn. 1-12 coena-domini-s2, nn. 13-18 its s3
    254: 14,  # coena-domini-s3
    255: 6,  # n. 1 coena-domini-s3, nn. 2-3 its s4, nn. 4-6 its s5
    256: 10,  # coena-domini-s5
    257: 11,  # coena-domini-s5
    258: 10,  # coena-domini-s5
    259: 9,  # nn. 1-5 coena-domini-s5, nn. 6-9 parasceve-s1
    260: 8,  # parasceve-s1
    261: 11,  # parasceve-s1
    262: 10,  # nn. 1-7 parasceve-s1, nn. 8-10 its s2
    263: 10,  # parasceve-s2
    264: 10,  # parasceve-s2
    265: 6,  # parasceve-s2
    266: 10,  # parasceve-s2
    267: 11,  # nn. 1-7 parasceve-s2, nn. 8-11 sabbatum-sanctum-s1
    268: 13,  # sabbatum-sanctum-s1; n. 13 runs over to p. 269
    269: 13,  # sabbatum-sanctum-s1
    270: 11,  # sabbatum-sanctum-s2
    271: 11,  # sabbatum-sanctum-s2
    272: 7,  # n. 1 sabbatum-sanctum-s2, nn. 2-7 resurrectio-s1
    273: 8,  # resurrectio-s1
    274: 8,  # resurrectio-s1
    275: 9,  # nn. 1-6 resurrectio-s1 (n. 3 runs over the gutter), nn. 7-9 its s2
    276: 15,  # nn. 1-11 resurrectio-s2, nn. 12-15 its s3
    277: 12,  # resurrectio-s3
    278: 12,  # resurrectio-s3
    279: 16,  # resurrectio-s3
    280: 15,  # nn. 1-10 resurrectio-s3, nn. 11-15 its s4
    281: 11,  # nn. 1-3 resurrectio-s4, nn. 4-11 pascha-feria-2 (n. 4 runs over the gutter)
    282: 15,  # pascha-feria-2
    283: 11,  # pascha-feria-2
    284: 10,  # pascha-feria-2
    285: 8,  # pascha-feria-2
    286: 7,  # pascha-feria-2
    287: 10,  # pascha-feria-2
    288: 12,  # pascha-feria-2
    289: 7,  # nn. 1-2 pascha-feria-2, nn. 3-7 dominica-in-albis-s1
    290: 11,  # dominica-in-albis-s1
    291: 10,  # nn. 1-7 dominica-in-albis-s1, nn. 8-10 its s2
    292: 12,  # n. 1 dominica-in-albis-s2, nn. 2-6 its s3, nn. 7-12 its s4
    293: 12,  # n. 1 dominica-in-albis-s4, nn. 2-10 its s5, nn. 11-12 post-pascha-2-s1
    294: 7,  # post-pascha-2-s1
    295: 11,  # post-pascha-2-s1
    296: 7,  # nn. 1-3 post-pascha-2-s1, nn. 4-7 its s2 (n. 4 runs over the gutter)
    297: 8,  # post-pascha-2-s2
    298: 10,  # post-pascha-2-s2
    299: 10,  # post-pascha-2-s2
    300: 10,  # nn. 1-10 post-pascha-2-s2 (nn. 8-10 its Schema)
    301: 10,  # nn. 1-3 post-pascha-2-s2 (Schema), nn. 4-10 its s3
    302: 13,  # post-pascha-2-s4 (its s3 ends here without a note)
    303: 16,  # nn. 1-7 post-pascha-2-s4, nn. 8-16 its s5 (n. 8 runs over the gutter)
    304: 11,  # post-pascha-2-s5
    305: 11,  # post-pascha-2-s5
    373: 9,  # post-pentecosten-4-s1
    374: 8,  # post-pentecosten-4-s1
    375: 11,  # n. 1 post-pentecosten-4-s1, nn. 2-8 its s2, nn. 9-11 post-pentecosten-5-s1
    376: 9,  # post-pentecosten-5-s1
    377: 8,  # post-pentecosten-5-s1
    378: 9,  # n. 1 post-pentecosten-5-s1, nn. 2-6 its s2 (n. 6 runs over the gutter), nn. 7-9 post-pentecosten-6-s1
    379: 7,  # post-pentecosten-6-s1
    380: 13,  # nn. 1-10 post-pentecosten-6-s1, nn. 11-13 its s2
    381: 10,  # nn. 1-2 post-pentecosten-6-s2, nn. 3-7 its s3, nn. 8-10 post-pentecosten-7-s1
    382: 9,  # post-pentecosten-7-s1
    383: 9,  # post-pentecosten-7-s1
    384: 17,  # nn. 1-7 post-pentecosten-7-s2, nn. 8-14 its s3, nn. 15-17 post-pentecosten-8-s1
    385: 9,  # post-pentecosten-8-s1
    386: 10,  # post-pentecosten-8-s1
    387: 15,  # nn. 1-3 post-pentecosten-8-s1, nn. 4-9 its s2, nn. 10-13 its s3, nn. 14-15 post-pentecosten-9-s1
    388: 8,  # post-pentecosten-9-s1
    389: 9,  # post-pentecosten-9-s1
    390: 9,  # nn. 1-2 post-pentecosten-9-s1, nn. 3-9 its s2 (n. 3 runs over the gutter)
    391: 13,  # post-pentecosten-9-s2
    392: 13,  # nn. 1-9 post-pentecosten-9-s2 (nn. 5-9 its Schema), nn. 10-13 post-pentecosten-10-s1
    393: 6,  # post-pentecosten-10-s1
    394: 11,  # nn. 1-3 post-pentecosten-10-s1, nn. 4-11 its s2
    395: 11,  # nn. 1-6 post-pentecosten-10-s3, nn. 7-11 post-pentecosten-11-s1
    396: 7,  # post-pentecosten-11-s1
    397: 9,  # nn. 1-7 post-pentecosten-11-s1, nn. 8-9 its s2
    398: 9,  # nn. 1-4 post-pentecosten-11-s2, nn. 5-9 post-pentecosten-12-s1
    399: 10,  # post-pentecosten-12-s1
    400: 7,  # post-pentecosten-12-s1
    401: 12,  # nn. 1-5 post-pentecosten-12-s1, nn. 6-12 its s2
    402: 11,  # nn. 1-5 post-pentecosten-12-s2, nn. 6-11 its s3
    403: 7,  # n. 1 post-pentecosten-12-s3, nn. 2-7 post-pentecosten-13-s1
    404: 7,  # post-pentecosten-13-s1
    405: 8,  # nn. 1-6 post-pentecosten-13-s1, nn. 7-8 its s2
    406: 13,  # nn. 1-4 post-pentecosten-13-s2, nn. 5-11 its s3, nn. 12-13 its s4
    407: 10,  # nn. 1-4 post-pentecosten-13-s4, nn. 5-10 post-pentecosten-14-s1
    408: 9,  # post-pentecosten-14-s1
    409: 10,  # post-pentecosten-14-s1
    410: 13,  # nn. 1-2 post-pentecosten-14-s1, nn. 3-13 its s2
    411: 7,  # post-pentecosten-15-s1
    412: 7,  # post-pentecosten-15-s1
    413: 9,  # nn. 1-4 post-pentecosten-15-s1, nn. 5-9 its s2
    414: 14,  # nn. 1-9 post-pentecosten-15-s3, nn. 10-14 its s4
    415: 8,  # post-pentecosten-16-s1
    416: 7,  # post-pentecosten-16-s1
    417: 9,  # nn. 1-6 post-pentecosten-16-s1, nn. 7-9 its s2
    418: 12,  # nn. 1-5 post-pentecosten-16-s2, nn. 6-10 its s3, nn. 11-12 post-pentecosten-17-s1
    419: 7,  # post-pentecosten-17-s1
    420: 9,  # post-pentecosten-17-s1
    421: 10,  # nn. 1-4 post-pentecosten-17-s1, nn. 5-10 its s2
    422: 12,  # nn. 1-3 post-pentecosten-17-s2, nn. 4-12 its s3
    435: 14,  # nn. 1-12 post-pentecosten-20, nn. 13-14 post-pentecosten-21-s1
    436: 5,  # post-pentecosten-21-s1
    437: 5,  # post-pentecosten-21-s1
    438: 7,  # nn. 1-3 post-pentecosten-21-s1, nn. 4-7 its s2
    439: 10,  # post-pentecosten-21-s2
    440: 14,  # nn. 1-8 post-pentecosten-21-s2, nn. 9-14 its s3
    441: 8,  # nn. 1-3 post-pentecosten-21-s3, nn. 4-8 post-pentecosten-22-s1
    423: 10,  # post-pentecosten-18-s1
    424: 7,  # post-pentecosten-18-s1
    425: 10,  # nn. 1-4 post-pentecosten-18-s1, nn. 5-10 its s2
    426: 12,  # nn. 1-2 post-pentecosten-18-s2, nn. 3-12 its s3
    427: 11,  # nn. 1-3 post-pentecosten-18-s3, nn. 4-11 post-pentecosten-19-s1
    428: 11,  # post-pentecosten-19-s1
    429: 13,  # nn. 1-4 post-pentecosten-19-s1, nn. 5-10 its s2, nn. 11-13 its s3
    430: 14,  # nn. 1-2 post-pentecosten-19-s3, nn. 3-6 its s4, nn. 7-12 its s5, nn. 13-14 post-pentecosten-20-s1
    431: 5,  # post-pentecosten-20-s1
    432: 8,  # post-pentecosten-20-s1
    433: 11,  # nn. 1-3 post-pentecosten-20-s1, nn. 4-11 its s2 (n. 4 runs over the gutter)
    434: 14,  # nn. 1-6 post-pentecosten-20-s2, nn. 7-12 its s3, nn. 13-14 its s4
    442: 9,  # post-pentecosten-22-s1
    443: 7,  # post-pentecosten-22-s1
    444: 10,  # nn. 1-2 post-pentecosten-22-s1, nn. 3-6 its s2, nn. 7-10 its s3
    450: 7,  # post-pentecosten-23-s1
    451: 7,  # post-pentecosten-23-s1
    452: 11,  # nn. 1-7 post-pentecosten-23-s1 (n. 7 runs over the gutter), nn. 8-11 its s2
    453: 13,  # nn. 1-2 post-pentecosten-23-s2, nn. 3-7 its s3, nn. 8-13 its s4
    454: 12,  # nn. 1-6 post-pentecosten-24-s1, nn. 7-12 its s2
    455: 15,  # nn. 1-4 post-pentecosten-24-s2, nn. 5-8 its s3, nn. 9-13 its s4, nn. 14-15 its s5
    456: 13,  # nn. 1-4 post-pentecosten-24-s5, nn. 5-13 its s6
    457: 10,  # post-pentecosten-24-s6
    458: 11,  # post-pentecosten-24-s6
    459: 11,  # post-pentecosten-24-s6
    460: 12,  # post-pentecosten-24-s6
    461: 3,  # post-pentecosten-24-s6; the last leaf of the Sermones de tempore
    445: 10,  # n. 1 post-pentecosten-22-s3, nn. 2-8 its s4, nn. 9-10 its s5
    446: 10,  # nn. 1-7 post-pentecosten-22-s5, nn. 8-10 its s6
    447: 8,  # post-pentecosten-22-s6
    448: 11,  # post-pentecosten-22-s6
    449: 8,  # nn. 1-5 post-pentecosten-22-s6, nn. 6-8 its Collatio
    463: 6,  # ssanct-andreas-s1; the first leaf of the Sermones de sanctis
    464: 9,  # ssanct-andreas-s1
    465: 8,  # ssanct-andreas-s1
    466: 10,  # ssanct-andreas-s1
    467: 9,  # nn. 1-4 ssanct-andreas-s1, nn. 5-9 its Collatio
    468: 11,  # ssanct-andreas-s1, Collatio
    469: 8,  # ssanct-andreas-s1, Collatio
    470: 8,  # ssanct-andreas-s2 (the Collatio of s1 ends here without a note)
    471: 11,  # ssanct-andreas-s2 (n. 5 runs over the gutter)
    472: 10,  # nn. 1-8 ssanct-andreas-s2, nn. 9-10 ssanct-nicolaus
    473: 7,  # ssanct-nicolaus
    474: 6,  # ssanct-nicolaus
    475: 9,  # ssanct-nicolaus
    476: 13,  # ssanct-nicolaus
    477: 7,  # ssanct-nicolaus
    495: 11,  # ioannes-evangelista s1, s2
    496: 14,  # ioannes-evangelista s2-s4
    497: 14,  # ioannes-evangelista s4-s7
    498: 16,  # ioannes-evangelista s7-s10
    499: 17,  # ioannes-evangelista s10-s14
    500: 12,  # ioannes-evangelista s14
    501: 10,  # nn. 1-7 ioannes-evangelista s14 (n. 7 runs over the gutter), nn. 8-10 agnes s1
    478: 12,  # nicolaus nn. 1-8, stephanus-s1 nn. 9-12
    479: 10,  # stephanus-s1
    480: 10,  # stephanus-s1
    481: 9,  # stephanus-s1
    482: 13,  # stephanus-s1
    483: 11,  # stephanus-s1
    484: 12,  # stephanus-s1
    485: 10,  # stephanus s1, s2; n. 5 runs over the gutter
    486: 7,  # stephanus-s2
    487: 10,  # stephanus-s2
    488: 9,  # stephanus-s2
    489: 12,  # stephanus s2-s4
    490: 14,  # stephanus s4-s7
    491: 13,  # stephanus s7-s10
    492: 12,  # stephanus s10-s12
    493: 15,  # stephanus s12-s14
    494: 13,  # stephanus-s14
    502: 15,  # agnes s1
    503: 10,  # agnes s1
    504: 9,  # agnes s1
    505: 12,  # nn. 1-9 agnes s1 (n. 8 runs over the gutter), nn. 10-12 agnes s2
    506: 5,  # agnes s2
    507: 4,  # agnes s2
    508: 7,  # agnes s2
    509: 8,  # agnes s2
    510: 9,  # nn. 1-6 agnes s2, nn. 7-9 vincentius
    511: 4,  # vincentius
    512: 10,  # vincentius
    513: 8,  # nn. 1-6 vincentius, nn. 7-8 agatha
    514: 9,  # nn. 1-3 agatha, nn. 4-9 mathias-s1 (n. 4 runs over the gutter)
    515: 7,  # mathias-s1
    516: 11,  # mathias-s1
    517: 10,  # nn. 1-8 mathias-s1, nn. 9-10 mathias-s2
    518: 10,  # mathias-s2
    519: 6,  # nn. 1-3 mathias-s2, nn. 4-6 marcus-s1 (n. 4 runs over the gutter)
    520: 8,  # marcus s1
    521: 7,  # marcus s1; n. 4 runs over the gutter
    522: 5,  # marcus s1; n. 3 runs over the gutter
    523: 8,  # marcus s1
    524: 10,  # nn. 1-6 marcus s1 (n. 6 runs over the gutter), nn. 7-10 s2
    525: 12,  # marcus s2
    526: 13,  # marcus s2
    527: 11,  # marcus s2
    528: 12,  # nn. 1-3 marcus s2, nn. 4-12 s3
    529: 8,  # marcus s3
    530: 16,  # nn. 1-10 marcus s3, nn. 11-16 philippus-iacobus
    531: 12,  # philippus-iacobus (n. 6 runs over the gutter)
    532: 13,  # philippus-iacobus
    533: 13,  # philippus-iacobus
    534: 10,  # translatio-francisci
    569: 11,  # nn. 1-9 laurentius, nn. 10-11 bartholomaeus
    570: 6,  # bartholomaeus
    571: 7,  # bartholomaeus
    572: 8,  # bartholomaeus
    573: 12,  # nn. 1-4 bartholomaeus, nn. 5-12 franciscus-s1
    574: 12,  # franciscus-s1
    575: 12,  # nn. 1-9 franciscus-s1, nn. 10-12 its s2
    576: 6,  # franciscus-s2
    577: 7,  # franciscus-s2
    578: 10,  # franciscus-s2 (n. 10 corrected, p. 753)
    579: 7,  # franciscus-s2
    580: 7,  # franciscus-s2
    581: 13,  # franciscus-s2
    582: 13,  # nn. 1-10 franciscus-s2, nn. 11-13 its s3
    583: 6,  # franciscus-s3
    584: 9,  # franciscus-s3
    585: 12,  # nn. 1-10 franciscus-s3, nn. 11-12 its s4
    586: 6,  # franciscus-s4
    587: 5,  # franciscus-s4
    588: 5,  # franciscus-s4
    589: 6,  # franciscus-s4
    590: 9,  # nn. 1-6 franciscus-s4, nn. 7-9 its s5 (n. 7 corrected, p. 753)
    591: 7,  # franciscus-s5
    592: 8,  # franciscus-s5
    593: 7,  # franciscus-s5 (n. 4 runs over the gutter)
    594: 8,  # franciscus-s5
    595: 9,  # franciscus-s5
    596: 9,  # franciscus-s5
    597: 9,  # franciscus-s5 (n. 9 runs over the gutter and on to p. 598)
    598: 8,  # omnes-sancti-s1 (the head of the notes is the end of p. 597 n. 9)
    599: 10,  # omnes-sancti-s1
    600: 12,  # nn. 1-9 omnes-sancti-s1, nn. 10-12 its s2 (n. 10 runs over the gutter)
    601: 9,  # omnes-sancti-s2
    602: 7,  # omnes-sancti-s2
    603: 10,  # omnes-sancti-s2 (n. 1 runs over the gutter)
    604: 10,  # omnes-sancti-s2
    605: 10,  # nn. 1-4 omnes-sancti-s2, nn. 5-10 dies-animarum-s1
    606: 11,  # dies-animarum-s1
    607: 11,  # nn. 1-7 dies-animarum-s1, nn. 8-11 its s2
    608: 11,  # dies-animarum-s2 (n. 1 runs over the gutter)
    609: 5,  # n. 1 dies-animarum-s2 (runs over the gutter), nn. 2-5 angeli-s1
    610: 8,  # angeli-s1-a
    611: 10,  # angeli-s1-a
    612: 8,  # angeli-s1-a
    613: 6,  # angeli-s1-a
    614: 5,  # nn. 1-3 angeli-s1-a, nn. 4-5 its -b
    615: 9,  # angeli-s1-b
    616: 10,  # angeli-s1-b (n. 5 runs over the gutter)
    617: 7,  # angeli-s1-b
    618: 10,  # nn. 1-7 angeli-s1-b, nn. 8-10 angeli-s2
    619: 10,  # nn. 1-8 angeli-s2, nn. 9-10 angeli-s3
    620: 12,  # nn. 1-5 angeli-s3, nn. 6-12 angeli-s4
    621: 10,  # angeli-s4
    622: 5,  # n. 1 angeli-s4, nn. 2-5 angeli-s5-a (n. 2 runs over the gutter)
    623: 5,  # angeli-s5-a
    624: 6,  # angeli-s5-a
    625: 5,  # angeli-s5-a
    626: 8,  # nn. 1-5 angeli-s5-a, nn. 6-8 its -b
    627: 4,  # angeli-s5-b
    628: 11,  # angeli-s5-b
    629: 7,  # angeli-s5-b
    630: 7,  # angeli-s5-b
    631: 3,  # angeli-s5-b (the end of the Sermones de sanctis)
    633: 5,  # purificatio-s1
    634: 7,  # purificatio-s1; n. 2 crosses the gutter
    635: 5,  # purificatio-s1
    636: 8,  # purificatio-s1
    637: 9,  # purificatio-s1, Collatio from n. 8
    638: 6,  # purificatio-s1 Collatio
    639: 9,  # purificatio-s1 Collatio
    640: 9,  # purificatio-nn. 1-7 s1, nn. 8-9 s2
    641: 6,  # purificatio-s2; n. 3 crosses the gutter
    642: 7,  # purificatio-s2
    643: 8,  # purificatio-s2
    644: 6,  # purificatio-s2, Collatio from n. 5
    645: 7,  # purificatio-s2 Collatio
    646: 7,  # purificatio-s2 Collatio
    647: 7,  # purificatio-s2 Collatio
    648: 11, # purificatio-nn. 1-4 s2, nn. 5-11 s3
    649: 13,  # nn. 1-11 purificatio-s3, nn. 12-13 purificatio-s4
    650: 8,  # purificatio-s4
    651: 8,  # purificatio-s4
    652: 11,  # purificatio-s4
    653: 10,  # nn. 1-8 purificatio-s4, nn. 9-10 purificatio-s5
    654: 9,  # purificatio-s5
    655: 8,  # purificatio-s5
    656: 8,  # purificatio-s5
    657: 10,  # nn. 1-2 purificatio-s5, nn. 3-10 annuntiatio-s1 (n. 3 runs over the gutter)
    658: 11,  # annuntiatio-s1 (n. 6 runs over the gutter)
    659: 12,  # nn. 1-10 annuntiatio-s1, nn. 11-12 annuntiatio-s2
    660: 8,  # annuntiatio-s2
    661: 8,  # annuntiatio-s2
    662: 6,  # annuntiatio-s2
    663: 6,  # annuntiatio-s2
    664: 8,  # annuntiatio-s2
    665: 10,  # annuntiatio-s2
    666: 12,  # annuntiatio-s2 (n. 7 runs over the gutter)
    667: 7,  # n. 1 annuntiatio-s2, nn. 2-7 annuntiatio-s3
    668: 7,  # annuntiatio-s3
    669: 8,  # annuntiatio-s3
    670: 7,  # annuntiatio-s3
    671: 10,  # nn. 1-7 annuntiatio-s3 (n. 7 runs over the gutter), nn. 8-10 annuntiatio-s4
    672: 9,  # annuntiatio-s4
    673: 8,  # annuntiatio-s4
    674: 6,  # annuntiatio-s4
    675: 8,  # annuntiatio-s4
    676: 6,  # annuntiatio-s4
    677: 9,  # nn. 1-7 annuntiatio-s4, nn. 8-9 annuntiatio-s5
    678: 7,  # annuntiatio-s5 (n. 1 runs over the gutter)
    679: 7,  # annuntiatio-s5 (n. 4 runs over the gutter)
    680: 8,  # annuntiatio-s5
    681: 9,  # annuntiatio-s5
    682: 7,  # nn. 1-3 annuntiatio-s5, nn. 4-7 annuntiatio-s6
    683: 7,  # annuntiatio-s6
    684: 5,  # annuntiatio-s6
    685: 8,  # annuntiatio-s6
    686: 10,  # annuntiatio-s6
    687: 10,  # nn. 1-6 annuntiatio-s6, nn. 7-10 assumtio-s1
    688: 10,  # assumtio-s1
    689: 10,  # assumtio-s1
    690: 9,  # assumtio-s1
    691: 8,  # nn. 1-3 assumtio-s1, nn. 4-8 assumtio-s2 (n. 4 runs over the gutter)
    692: 6,  # assumtio-s2
    693: 11,  # nn. 1-4 assumtio-s2, nn. 5-11 assumtio-s3
    694: 10,  # assumtio-s3
    695: 8,  # nn. 1-5 assumtio-s3, nn. 6-8 assumtio-s4 (n. 6 runs over the gutter)
    696: 6,  # assumtio-s4
    697: 11,  # assumtio-s4
    698: 12,  # assumtio-s4
    699: 11,  # assumtio-s5
    700: 10,  # nn. 1-7 assumtio-s5, nn. 8-10 assumtio-s6
    701: 19,  # assumtio-s6
    702: 10,  # assumtio-s6
    703: 11,  # assumtio-s6
    704: 10,  # assumtio-s6
    705: 11,  # assumtio-s6
    706: 9,  # nn. 1-7 assumtio-s6, nn. 8-9 nativitas-mariae-s1
    707: 9,  # nativitas-mariae-s1
    708: 12,  # nn. 1-8 nativitas-mariae-s1, nn. 9-12 nativitas-mariae-s2
    709: 10,  # nativitas-mariae-s2
    710: 10,  # nativitas-mariae-s2
    711: 11,  # nativitas-mariae-s2
    712: 9,  # n. 1 nativitas-mariae-s2, nn. 2-9 nativitas-mariae-s3
    713: 12,  # nn. 1-10 nativitas-mariae-s3, nn. 11-12 nativitas-mariae-s4
    714: 9,  # nativitas-mariae-s4
    715: 8,  # n. 1 nativitas-mariae-s4, nn. 2-8 nativitas-mariae-s5
    716: 10,  # nativitas-mariae-s5
    717: 9,  # nativitas-mariae-s5
    718: 10,  # nativitas-mariae-s5
    719: 13,  # n. 1 nativitas-mariae-s5, nn. 2-13 nativitas-mariae-s6
    720: 17,  # nativitas-mariae-s6
    721: 10,  # nn. 1-5 nativitas-mariae-s6, nn. 6-10 nativitas-mariae-s7 (n. 6 runs over the gutter)
    723: 5,  # sdiv-varii-s1 (n. 1 runs over the gutter)
    724: 7,  # sdiv-varii-s1
    725: 6,  # nn. 1-3 sdiv-varii-s1, nn. 4-6 sdiv-varii-s2
    726: 7,  # sdiv-varii-s2
    727: 11,  # sdiv-varii-s2
    728: 10,  # sdiv-varii-s2
    729: 10,  # nn. 1-7 sdiv-varii-s2, nn. 8-10 sdiv-varii-s3
    730: 12,  # sdiv-varii-s3
    731: 12,  # nn. 1-2 sdiv-varii-s3, nn. 3-12 sdiv-varii
}

KNOWN_TOTALS_BY_VOL = {
    "vol5": KNOWN_TOTALS,
    "vol6": KNOWN_TOTALS_VOL6,
    "vol7": KNOWN_TOTALS_VOL7,
    "vol8": KNOWN_TOTALS_VOL8,
    "vol9": KNOWN_TOTALS_VOL9,
}


def section(text, name):
    """Return the body of a `## name` section, up to the next `## ` heading."""
    m = re.search(r"^## %s\s*$" % re.escape(name), text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def main():
    # ⛔ AN ARGUMENT PARSER THAT GUESSES IS WORSE THAN ONE THAT FAILS. The first
    # cut of this block matched `--volume` with startswith() and partitioned on
    # "=", so `--volume vol6` (a space, not an equals) left vol at its default
    # and the script scanned **vol5** while printing an entirely plausible
    # verdict — the wrong volume, not an empty one. Caught the same day it was
    # written, and only because the `volume:` line below prints the denominator.
    # Every form is now accepted or REFUSED; nothing falls through to a default.
    vol = None
    argv = sys.argv[1:]
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg.startswith("--volume="):
            vol = arg.partition("=")[2]
        elif arg == "--volume":
            if i + 1 >= len(argv):
                sys.exit("--volume needs a value, e.g. --volume vol6")
            i += 1
            vol = argv[i]
        elif arg.startswith("--expect-max"):
            pass
        else:
            sys.exit("unrecognised argument %r — use --volume vol6 "
                     "or --expect-max=<page>:<n>" % arg)
        i += 1
    if vol is None:
        vol = "vol5"
    if vol not in KNOWN_TOTALS_BY_VOL:
        sys.exit("unknown volume %r (have %s)"
                 % (vol, ", ".join(sorted(KNOWN_TOTALS_BY_VOL))))
    vol_dir = os.path.join(REPO_ROOT, vol)
    expect = dict(KNOWN_TOTALS_BY_VOL[vol])
    for arg in sys.argv[1:]:
        if arg.startswith("--expect-max"):
            _, _, spec = arg.partition("=")
            pg, _, n = spec.partition(":")
            if pg and n:
                expect[int(pg)] = int(n)

    files = sorted(glob.glob(os.path.join(vol_dir, "*.md")))
    if not files:
        print("no chunks in %s/ — nothing to check" % vol)
        return 0
    print("volume: %s  (%d chunks, %d known page totals)"
          % (vol, len(files), len(expect)))

    owners = defaultdict(dict)   # page -> {note_number: [chunk, ...]}
    problems = []
    unregistered = []
    total_entries = 0

    print("Per-chunk label pairing")
    print("-" * 62)
    for path in files:
        name = os.path.basename(path)
        text = open(path, encoding="utf-8").read()
        la = section(text, "Latin")
        en = section(text, "English")
        app = section(text, "Apparatus")

        all_defs = re.findall(r"^\[\^([^\]]+)\]:", app, re.M)
        la_all = re.findall(r"\[\^([^\]]+)\]", la)
        en_all = re.findall(r"\[\^([^\]]+)\]", en)
        # TRANSLATOR'S NOTES (`[^tr-…]`, the dikaisune rule, 2026-09-15) are OURS,
        # not Quaracchi's: anchored in the ENGLISH ONLY, never in the Latin, never
        # counted as apparatus entries and never owning a printed page's footer.
        is_tr = lambda l: l.startswith("tr-")
        # A translator's note on a word that occurs ONLY inside an apparatus
        # entry's **En.** half has nowhere in `## English` to stand. Ruled
        # 2026-09-20 at the Vol VI Cap. I shakedown gate (first site:
        # `bon-eccl-c1-v12-15` p. 18 n. 1, *nec vacare ad hoc potest*): an
        # English-side anchor standing in an entry's **En.** half counts. Only
        # `tr-` labels may do this; Quaracchi's numbered entries are unaffected.
        app_anchor_lines = [l for l in app.splitlines()
                            if not re.match(r"^\[\^([^\]]+)\]:", l)]
        app_all = re.findall(r"\[\^([^\]]+)\]", "\n".join(app_anchor_lines))
        tr_defs = [d for d in all_defs if is_tr(d)]
        tr_la = [a for a in la_all if is_tr(a)]
        tr_en = [a for a in en_all if is_tr(a)] + [a for a in app_all if is_tr(a)]
        if tr_la:
            problems.append("%s: TRANSLATOR'S NOTE anchored in the LATIN %s"
                            % (name, sorted(set(tr_la))))
        if sorted(set(tr_defs)) != sorted(set(tr_en)):
            problems.append("%s: TRANSLATOR'S NOTE pairing — defs %s vs English anchors %s"
                            % (name, sorted(set(tr_defs)), sorted(set(tr_en))))
        defs = [d for d in all_defs if not is_tr(d)]
        la_anchors = [a for a in la_all if not is_tr(a)]
        en_anchors = [a for a in en_all if not is_tr(a)]
        total_entries += len(defs)

        dupes = sorted({d for d in defs if defs.count(d) > 1})
        if dupes:
            problems.append("%s: DUPLICATE defs %s" % (name, dupes))

        paired = sorted(defs) == sorted(la_anchors) == sorted(en_anchors)
        if not paired:
            missing_la = sorted(set(defs) - set(la_anchors))
            missing_en = sorted(set(defs) - set(en_anchors))
            orphan = sorted((set(la_anchors) | set(en_anchors)) - set(defs))
            detail = []
            if missing_la:
                detail.append("no Latin anchor: %s" % missing_la)
            if missing_en:
                detail.append("no English anchor: %s" % missing_en)
            if orphan:
                detail.append("anchored but undefined: %s" % orphan)
            problems.append("%s: PAIRING — %s" % (name, "; ".join(detail)))

        print("  %-24s %2d entries  La %2d  En %2d  %s"
              % (name, len(defs), len(la_anchors), len(en_anchors),
                 "ok" if paired and not dupes else "** FAIL **"))

        # `p<page>a-<n>` = a page's second register (Vol VIII ruling 26),
        # keyed "<page>a" so it never collides with the first.
        for pg, reg, num in re.findall(r"^\[\^p(\d+)(a?)-(\d+)\]:", app, re.M):
            key = int(pg) if not reg else "%s%s" % (pg, reg)
            owners[key].setdefault(int(num), []).append(name)

    print()
    print("Footer ownership by printed page")
    print("-" * 62)
    for pg in sorted(owners, key=lambda k: (int(str(k).rstrip("a")), str(k))):
        nums = owners[pg]
        top = max(nums)
        gaps = [i for i in range(1, top + 1) if i not in nums]
        doubles = sorted(n for n, who in nums.items() if len(who) > 1)
        known = expect.get(pg)
        pending = []
        if known is not None and known > top:
            pending = list(range(top + 1, known + 1))

        status = "ok"
        if gaps:
            problems.append("p.%s: INTERIOR GAP — notes %s owned by no chunk" % (pg, gaps))
            status = "** GAP %s **" % gaps
        if doubles:
            for n in doubles:
                problems.append("p.%s n.%d: DOUBLE-CLAIMED by %s" % (pg, n, nums[n]))
            status = "** DOUBLE %s **" % doubles

        line = "  p.%s: 1-%-2d (%d notes)  %s" % (pg, top, len(nums), status)
        if pending:
            line += "   PENDING n.%s -> not yet written" % (
                ",".join(str(p) for p in pending))
        elif known is None:
            # An unregistered page cannot be checked for a trailing shortfall:
            # with no recorded total, a page whose last notes are still
            # unwritten is indistinguishable from a page that is complete, and
            # it prints "ok". That is the failure mode this whole script exists
            # to prevent, so say so loudly rather than let it read as clean.
            line += "   ?? NOT IN KNOWN_TOTALS -- trailing notes unverifiable"
        print(line)

        if known is not None and top > known:
            problems.append(
                "p.%s: claims n.%d but the page is recorded as holding only %d"
                % (pg, top, known))
        if known is None:
            unregistered.append(pg)

    if unregistered:
        print()
        print("?? %d page(s) not in KNOWN_TOTALS: %s" % (
            len(unregistered), ", ".join("p.%s" % p for p in unregistered)))
        print("   Their trailing notes cannot be checked. Read the page's full")
        print("   footer register off the bands and add the total to KNOWN_TOTALS.")

    print()
    print("%d chunks, %d apparatus entries" % (len(files), total_entries))
    if problems:
        print()
        print("PROBLEMS (%d)" % len(problems))
        for p in problems:
            print("  - %s" % p)
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
