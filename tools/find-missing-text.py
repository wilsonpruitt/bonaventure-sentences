#!/usr/bin/env python3
"""All nine volumes: printed text that stands in none of our files. Reads each page of the archive's OCR (<item>_djvu.xml)
and reports runs of real Latin words that are absent from every file covering that page and from the volume at large.
Order-free and layout-free. It cannot judge a page the OCR could not read (listed), nor a loss of a few words.

  python3 tools/find-missing-text.py <folder with the djvu.xml files> [--window 14] [--vol 4] [--tsv FILE]
"""
import collections, glob, html, os, re, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); SRC = sys.argv[1]
opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
N = int(opt("--window", 14)); ONLY = opt("--vol", None); TSV = opt("--tsv", None)
# item, PDF page - printed page, first and last printed page
VOL = {1: [("11", 102, 1, 416), ("12", -410, 417, 861)], 2: [("02", 22, 1, 1016)], 3: [("03", 22, 1, 896)], 4: [("04", 20, 1, 1054)],
       5: [("05", 76, 1, 579)], 6: [("06", 42, 3, 634)], 7: [("07", 26, 3, 655)], 8: [("08", 130, 3, 68), ("08", 132, 69, 678)], 9: [("09", 28, 8, 731)]}
def nm(w):
    w = re.sub("[^a-z]", "", unicodedata.normalize("NFD", w.lower())); return w.replace("j", "i").replace("v", "u")
key = lambda w: re.sub("[ijlt]", "l", w).replace("n", "u").replace("c", "e").replace("m", "w")
def words(t): return [w for w in (nm(m[0]) for m in re.finditer(r"[^\W\d_]+", re.sub(r"<!--.*?-->|\[\^[^\]]*\]|-\s*\n\s*(?=[a-z])", "", t, flags=re.S))) if len(w) > 2]
def latin(t):
    """the Latin body, the Latin half of every note, and our own Notes section"""
    la, _, rest = t.partition("\n## English"); out = [la]; on = False
    for ln in rest.split("\n"):                         # notes keep one language to a line
        if "**La.**" in ln: out.append(ln.split("**En.**")[0]); on = True
        elif "**En.**" in ln or ln.startswith("## "): on = False
        elif out and len(out) > 1 and on: out.append(ln)
    return "\n".join(out + re.findall(r"\n## Notes.*", rest, re.S))
rows = []
for v in VOL:
    if ONLY and int(ONLY) != v: continue
    C, lex, big = [], collections.Counter(), set()
    for f in glob.glob(f"vol{v}/bon-*.md"):
        t = open(f, encoding="utf-8").read(); m = re.search(r"^printed_pages: (.*)$", t, re.M)
        w = words(latin(t)); k = [key(x) for x in w]
        C.append((os.path.basename(f)[4:-3], {int(x) for x in re.findall(r"\d+", m[1])} if m else set(), set(k))); lex.update(set(w)); big |= set(zip(k, k[1:]))
    dim, n = [], 0
    for item, off, a, b in VOL[v]:
        obj = open(f"{SRC}/doctorisseraphic{item}bona.xml", errors="replace").read().split("<OBJECT")
        for p in range(a, b + 1):
            raw = [html.unescape(x) for x in re.findall(r"<WORD[^>]*>([^<]*)</WORD>", obj[p + off])]
            w = [x for x in map(nm, raw) if len(x) > 2]; fs = [c for c in C if p in c[1]]
            if len(w) < 40: continue
            n += 1; near = set().union(*[c[2] for c in fs]) if fs else set(); k = [key(x) for x in w]
            if sum(x in lex for x in w) / len(w) < .5: dim.append(p)
            gone = [lex[x] >= 3 and len(x) > 4 and y not in near for x, y in zip(w, k)]; real = [lex[x] >= 3 and len(x) > 4 for x in w]; i = 0
            while i + N <= len(w):
                g, r = sum(gone[i:i + N]), sum(real[i:i + N])
                if g < 5 or g < .6 * r: i += 1; continue
                j = i + N
                while j < len(w) and sum(gone[max(i, j - 9):j + 1]) >= 3: j += 1
                h = sum(z in big for z in zip(k[i:j], k[i + 1:j])) / max(1, j - i - 1)
                if h <= .5: rows.append((v, p, round(i / len(w), 2), j - i, sum(gone[i:j]), round(h, 2), ",".join(c[0] for c in fs) or "NO FILE", " ".join(w[i:j])))
                i = j
    R = [r for r in rows if r[0] == v]
    print(f"vol{v}: {n} pages, {len(R)} runs on {len({r[1] for r in R})} pages, {sum(r[3] for r in R)} words; OCR poor on {dim}")
if TSV: open(TSV, "w", encoding="utf-8").write("vol\tpage\tplace_on_page\twords\tabsent\tfound_elsewhere\tfiles\tocr\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows))
