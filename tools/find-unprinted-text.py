#!/usr/bin/env python3
"""The reverse of find-missing-text.py: Latin of ours (a body paragraph or the Latin half of a note) whose words are not
on the printed pages of its file: invented, paraphrased or misplaced text. Words are compared by a key that forgives the
OCR's usual confusions, and a near-miss of one letter counts as found. Short notes (under 5 long words) are not judged.

  python3 tools/find-unprinted-text.py <folder with the djvu.xml files> [--max 0.6] [--tsv FILE]
"""
import collections, glob, html, os, re, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); SRC = sys.argv[1]
opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
MAX = float(opt("--max", .6)); TSV = opt("--tsv", None)
src = open("tools/find-missing-text.py", encoding="utf-8").read(); ns = {"__file__": os.path.abspath("tools/find-missing-text.py")}
exec(src[:src.index("rows = []")], ns); VOL, nm, key, words = ns["VOL"], ns["nm"], ns["key"], ns["words"]
def near(k, S, G):
    return k in S or any(k[:i] + k[i + 1:] in G or k[:i] + "?" + k[i + 1:] in G for i in range(len(k)))
rows = []
for v in VOL:
    page = {}
    for item, off, a, b in VOL[v]:
        obj = open(f"{SRC}/doctorisseraphic{item}bona.xml", errors="replace").read().split("<OBJECT")
        for p in range(a, b + 1):
            raw = " ".join(html.unescape(x) for x in re.findall(r"<WORD[^>]*>([^<]*)</WORD>", obj[p + off]))
            page[p] = {key(x) for x in words(re.sub(r"-\s+", "", raw)) + words(raw)}
    grams = {p: {y for k in S for i in range(len(k)) for y in (k[:i] + k[i + 1:], k[:i] + "?" + k[i + 1:])} | S for p, S in page.items()}
    R = []; n = 0; allsh = []
    for f in sorted(glob.glob(f"vol{v}/bon-*.md")):
        t = open(f, encoding="utf-8").read(); m = re.search(r"^printed_pages: (.*)$", t, re.M)
        P = [int(x) for x in re.findall(r"\d+", m[1])] if m else []
        if not P: continue
        S = set().union(*[page.get(p, set()) for p in range(P[0], P[-1] + 1)]); G = set().union(*[grams.get(p, set()) for p in range(P[0], P[-1] + 1)])
        la = t.split("\n## English")[0].split("\n## Latin")[-1]; units = [("body", x) for x in re.split(r"\n\s*\n", la)]
        units += [(x[1], x[2]) for x in re.finditer(r"^\[\^([^\]]+)\]:\s*\*\*La\.\*\*(.*)$", t, re.M)]
        for lab, x in units:
            w = [y for y in words(x) if len(y) > 4]
            if len(w) < 5 or x.strip().startswith("**Unanchored"): continue
            n += 1; hit = sum(near(key(y), S, G) for y in w) / len(w); allsh.append(hit)
            if hit < MAX: R.append((v, os.path.basename(f)[4:-3], lab, f"{P[0]}-{P[-1]}", len(w), round(hit, 2), re.sub(r"\s+", " ", x.strip())[:300]))
    rows += R; print(f"vol{v}: {n} units, median found {statistics.median(allsh):.0%}; under {MAX:.0%}: {len(R)} in {len({r[1] for r in R})} files (notes {sum(r[2] != 'body' for r in R)}, body {sum(r[2] == 'body' for r in R)}), {sum(r[4] for r in R)} long words")
if TSV: open(TSV, "w", encoding="utf-8").write("vol\tfile\tunit\tpages\tlong_words\tfound\tlatin\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows))
