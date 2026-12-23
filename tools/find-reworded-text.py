#!/usr/bin/env python3
"""Paraphrase finder: Latin of ours whose WORD ORDER is not the printed page's. For each body paragraph or note it takes the
share of our neighbouring word pairs that stand together on the file's printed pages (OCR confusions forgiven), and
compares it with what is usual for the same file, so that a badly scanned page does not cry wolf. find-unprinted-text.py
compares single words and misses a paraphrase that keeps the vocabulary.

  python3 tools/find-reworded-text.py <folder with the djvu.xml files> [--tsv FILE] [--file PATH ...]
"""
import glob, html, os, re, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); SRC = sys.argv[1]
TSV = sys.argv[sys.argv.index("--tsv") + 1] if "--tsv" in sys.argv else None
ONLY = sys.argv[sys.argv.index("--file") + 1:] if "--file" in sys.argv else None
src = open("tools/find-missing-text.py", encoding="utf-8").read(); ns = {"__file__": os.path.abspath("tools/find-missing-text.py")}
exec(src[:src.index("rows = []")], ns); VOL, nm, key, words = ns["VOL"], ns["nm"], ns["key"], ns["words"]
OURS = re.compile(r"numbered footnote|Numeri infra|Notae numeratae|rendered with|editur|redditur|\*\*En\.\*\*|Editorial note|Marginal gloss|\[Marker|Quaracchi|bon-|page-qualified|apparatus", re.I)
rows = []
for v in VOL:
    files = ONLY or sorted(glob.glob(f"vol{v}/bon-*.md"))
    if ONLY and not re.search(rf"vol{v}/", ONLY[0]): continue
    page = {}
    for item, off, a, b in VOL[v]:
        obj = open(f"{SRC}/doctorisseraphic{item}bona.xml", errors="replace").read().split("<OBJECT")
        for p in range(a, b + 1):
            raw = " ".join(html.unescape(x) for x in re.findall(r"<WORD[^>]*>([^<]*)</WORD>", obj[p + off])); page[p] = set()
            for t in (raw, re.sub(r"-\s+", "", raw)):
                k = [key(x) for x in words(t)]; page[p] |= set(zip(k, k[1:])) | {(x, z) for x, z in zip(k, k[2:])}    # a stray word may stand between
    n = bad = 0
    for f in files:
        t = open(f, encoding="utf-8").read(); m = re.search(r"^printed_pages: (.*)$", t, re.M); P = [int(x) for x in re.findall(r"\d+", m[1])] if m else []
        if not P: continue
        S = set().union(*[page.get(p, set()) for p in range(P[0], P[-1] + 1)])
        la = t.split("\n## English")[0].split("\n## Latin")[-1]; U = [("body", x) for x in re.split(r"\n\s*\n", la)]
        U += [(x[1], x[2]) for x in re.finditer(r"^\[\^([^\]]+)\]:\s*\*\*La\.\*\*(.*)$", t, re.M)]; got = []
        for lab, x in U:
            k = [key(y) for y in words(x)]
            if len(k) < 12 or OURS.search(x): continue
            got.append((sum(z in S for z in zip(k, k[1:])) / (len(k) - 1), lab, len(k), re.sub(r"\s+", " ", x.strip())))
        if not got: continue
        mid = statistics.median(g[0] for g in got); n += len(got)
        for s, lab, w, x in got:
            if s < .35 and s < mid - .3 or s < .5 and s < mid - .35 and w > 25: rows.append((v, os.path.basename(f)[4:-3], lab, f"{P[0]}-{P[-1]}", w, round(s, 2), round(mid, 2), x[:260])); bad += 1
    print(f"vol{v}: {n} units, {bad} suspect")
if TSV: open(TSV, "w", encoding="utf-8").write("vol\tfile\tunit\tpages\twords\tpairs_found\tusual_in_file\tlatin\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows))
if ONLY: print(*[r[1:7] + (r[7][:90],) for r in rows], sep="\n")
