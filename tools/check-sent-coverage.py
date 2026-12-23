#!/usr/bin/env python3
"""Vols I-IV: is any passage of the printed page missing from our Latin or notes? Runs of page words whose three-word
runs are nowhere in the volume's files. Usage: check-sent-coverage.py <folder with the djvu.xml files> [min run, 25]"""
import collections, glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(f"{ROOT}/tools/fix-page-marks.py", encoding="utf-8").read(); ns = {"__file__": f"{ROOT}/tools/fix-page-marks.py"}
exec(src[:src.index("def votes(")].replace("    return ix\n", "    return pg\n"), ns)
N = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 25
key = lambda w: re.sub("[ijlt]", "l", w).replace("n", "u").replace("c", "e").replace("m", "w")
for v in ns["VOL"]:
    ours = set(); lex = set()
    for f in glob.glob(f"vol{v}/*.md"):
        w = [key(x) for x, _ in ns["words"](re.sub(r"\n## English.*?(?=\n## Apparatus|\Z)", "", open(f, encoding="utf-8").read(), flags=re.S))]
        lex |= set(w); ours |= {(a, b) for a, b in zip(w, w[1:])}
    pg = ns["book"](v); top = max(p for p in pg if any(True for _ in pg[p])); n = 0
    end = {1: 861, 2: 1016, 3: 896, 4: 1054}[v]; dim = []
    for p in range(1, end + 1):
        w = pg.get(p, []); k = [key(x) for x in w]; n += 1
        if not w: print(f"vol{v} p. {p}: no OCR"); continue
        hit = [(a, b) in ours for a, b in zip(k, k[1:])] + [False]; share = sum(hit) / len(hit)
        known = sum(x in lex for x in k) / len(k)
        if known < .55: dim.append(p); continue
        i = 0
        while i < len(w):                                # a run may hold a chance hit or two, never three in ten
            if hit[i]: i += 1; continue
            j = i
            while j < len(w) and sum(hit[max(i, j - 9):j + 1]) < 3: j += 1
            good = sum(x in lex for x in k[i:j])
            if j - i >= N and good / (j - i) > .6: print(f"vol{v} p. {p} ({share:.0%} of page ours): {j - i} words: {' '.join(w[i:j])[:230]}")
            i = j + 1
    print(f"vol{v}: {n} pages, not judged (OCR too poor): {dim}")
