#!/usr/bin/env python3
"""Opusc. XXIV reuse PROPOSER (ruling 687), READ-ONLY. For a bon-legm chunk (or any file with the same Latin block) lists each run of >= N words
(default 5) that is word-for-word shared with a XXIII paragraph (vol8/bon-leg-*.md), with the XXIII English paragraph window to lift from.
Usage: python3 tools/legm-reuse-map.py vol8/bon-legm-t1-2.md [--min 5] [--tsv]   (--tsv prints ledger skeleton rows to fill in)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legm_reuse_lib import *
a = sys.argv[1:]; minlen = int(a[a.index("--min") + 1]) if "--min" in a else 5; tsv = "--tsv" in a
path = [x for x in a if x.endswith(".md")][0]
x3 = load_xxiii(); idx = build_index(x3); les, _, _ = load_xxiv(path)
for ls in les:
    w = norm_words(ls["la"]); rs = runs(w, idx, 4, minlen)
    if not rs: continue
    print("== %s (%d runs)" % (ls["label"], len(rs)))
    for (i, L, pid, pos) in rs:
        r = x3[pid]; run = " ".join(w[i:i + L]); en = norm_en(r["en"])
        ratio = pos / max(1, len(idx["_w"][pid])); c = int(ratio * len(en))
        win = " ".join(r["en"].split()[max(0, c - 25): c + L + 25])
        print("  [%d w] %s | XXIII %s %s\n      EN window: ...%s..." % (L, run, r["chunk"], plabel(r), win))
        if tsv: print("TSV\t%s\t%s\t%s\t%s\t\tverbatim" % (ls["label"], r["chunk"], plabel(r), run))
