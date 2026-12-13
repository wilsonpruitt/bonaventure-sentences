# STATE — draft-bon-rhy-philomena (chunk -a BUILT and registered; chunk -b NOT started)

`vol8/bon-rhy-philomena-a.md` = pp. 669 (from heading) - 671, strophes 1-47, 42 notes (5/18/19), cut on the page/strophe boundary at the foot of p. 671. Registered (KNOWN_TOTALS_VOL8 669:7 670:18 671:19, WORKS division 2 "Philomena", ledger `p.669 n.3:gutter, p.671 n.10:gutter`). Suite clean (apparatus, census, validate, style, tsc, build; live flags only older p. 419).

## -a debts (carry to the gate)
1. NO true second visual body pass on pp. 669-671 (pass 2 was tesseract differential + 6-7x on ~70 flagged words). Run a 2x strip pass.
2. Footers read once at 2.8-3x; second 4x read is the gate's.
3. Borderlines listed in the chunk's Notes (seusim, ruumpitur, mirificus, parvulus, iucunditatem, cui 42.1, animos).

## -b to do: pp. 672-674, strophes 48-end (about 50-55). Plates p-672, p-673, p-674 exist at 300 dpi (2130x3317). p-672 extracted.
Tools here: `crop.py PAGE x0 y0 x1 y1 SCALE tag`, `tiles.py` (same x, several y bands), `mcrop.py` (stack 6x word boxes), `net.py` (tesseract differential; noisy), `ocr.py`. Text layer predictions: `raw/doctorisseraphic08bona_djvu.txt` lines ~121720-122362 (pp. 672-674).
Layout lessons: body y 285-2170, two columns (left x 130-910, right x 1010-1900 on p. 671; p. 670 left 270-1010, right 1130-1990; check each page); footers y ~2250-3070 in two blocks with a rule between (left block x 170-1120, right 1140-2010) - crop each block with 100 px slack so line ends are not cut; 3x strips of ~400 px; left margin x 0-300 for marginalia, right margin x 1900-2130 (clipped heads). n/u: closed flat top = n, open top = u; verify at 6-7x on boxes ~150 px wide.
Anchors: footnote ids `pNNN-k`, `-b` continues p. 672 n. 1 (p. 671 note 19 is the last of -a). Front matter id `bon-rhy-philomena-b`, division 2; register -b: KNOWN_TOTALS_VOL8 672-674, ledger row, and the piece's end (where piece III *Meditatio* begins, check on p. 674 or 675: the Index says the next piece heading page).

## UPDATE 2026-12-13: -a catch-up done (pass 2 at 2x + per-site reads, 11 restorations; footers 4x PARTIAL, digit pass only, rest owed to the gate; see the chunk's Notes).

## HANDOFF 2026-12-13 (budget stop, between steps of p673)
Done: p672 fully (body, pass 2, net partial, footers 4x, apparatus: p/672_app.md, text p/672_final.txt). p673 body + pass 2 (p/673_final.txt). p673 footers: left block read at 4x, right block nn.10-14 read; see p/673_app_partial.md (contains re-read flags).
Owed: p673 footers right block end (nn.15-17/18, recount; strips halves.py 673 1015 1990 y2150-2330 not yet viewed), clean wording of nn.9 and 14; -us/-um net sweep pp.672-673 at 5x; ALL of p674 (body pass 1+2, net, Explicit, piece III start, footers split by body anchor); English; chunk assembly; registry; suite; git rm this dir; resume.md top block. Nothing in vol8/ or registry has been touched; no commit.
Marginalia: p672 left "Ad Sextam." at str.48; p673 right "Ad Nonam." at str.78; p674 margins not yet looked at.
Tools (python3.11) in this dir: strips.py halves.py px.py wb.py show.py mcrop.py diffocr.py (nu.py abandoned).
