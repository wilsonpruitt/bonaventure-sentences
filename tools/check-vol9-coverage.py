#!/usr/bin/env python3.11
"""Whole-page coverage of vol9, whatever the page's layout: is any passage of the page missing from our Latin, or any
of ours missing from the page? Order-free, so a full-width heading cannot hide text from it (check-sermo-latin.py reads
columns and compares less on such a page). Word sets, not readings: it finds lost or doubled passages, not wrong letters.

  python3.11 tools/check-vol9-coverage.py [first-last]
"""
import collections, glob, os, re, subprocess, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
PDF = "raw/doctorisseraphic09bona.pdf"
def norm(w):
    w = unicodedata.normalize("NFD", w.lower()); w = re.sub(r"[^a-z]", "", w)
    return w.replace("j", "i").replace("v", "u")
def key(w): return re.sub(r"[ijlt1]", "l", w).replace("n", "u").replace("c", "e").replace("m", "w")   # one key for the usual confusions
def ws(t): return [w for w in map(norm, re.sub(r"[—–\-]", " ", re.sub(r"(\w)[-¬]\s*\n\s*(\w)", r"\1\2", t)).split()) if len(w) > 3]
page = collections.defaultdict(list); lex = collections.Counter()
for f in sorted(glob.glob("vol9/*.md")):
    t = open(f, encoding="utf-8").read(); la = t[t.index("\n## Latin"): t.index("\n## English")]
    rub = t[t.rfind("\n## Notes"):]
    for m in re.finditer(r"\[\^p(\d+)-\d+\]: \*\*La\.\*\*(.*?)(?=\*\*En\.|\n\n|\Z)", t, re.S): page[int(m[1])] += [("n", w) for w in ws(m[2])]
    p = None
    for part in re.split(r"(<!-- page \d+ -->)", la):
        m = re.match(r"<!-- page (\d+)", part)
        if m: p = int(m[1]); page[p] += [("r", w) for w in ws(rub)]
        elif p: x = ws(re.sub(r"\[\^[^\]]*\]", "", part)); page[p] += [("b", w) for w in x]; lex.update(x)
a, b = (map(int, sys.argv[1].split("-")) if len(sys.argv) > 1 else (min(page), max(page)))
bad = 0; done = 0
for p in range(a, b + 1):
    if p not in page: continue
    raw = subprocess.run(["pdftotext", "-f", str(p + 28), "-l", str(p + 28), PDF, "-"], capture_output=True, text=True).stdout
    theirs = {key(w) for w in ws(raw)}; ours = {key(w) for q in (p - 1, p, p + 1) for _, w in page.get(q, [])}
    # 1: lines of the page whose real words are not in our text
    run, miss = [], []
    for line in raw.split("\n") + [""]:
        x = [w for w in ws(line) if lex[w] > 1]
        if len(x) >= 3 and sum(key(w) in ours for w in x) / len(x) < .5: run.append(line.strip())
        elif len(x) >= 3 or not line: 
            if len(run) >= 2: miss.append(" / ".join(run)[:200])
            run = []
    # 2: stretches of ours that the page does not have
    mine = [w for k, w in page[p] if k == "b"]
    extra = [" ".join(mine[i:i + 12]) for i in range(0, max(1, len(mine) - 11), 12) if sum(key(w) in theirs for w in mine[i:i + 12]) < 4]
    share = sum(key(w) in theirs for w in mine) / max(1, len(mine)); done += 1
    if miss or len(extra) > 1 or share < .75:
        bad += 1; print(f"p. {p}: {share:.0%} of our words on the page" + "".join(f"\n   PAGE ONLY {m}" for m in miss) + "".join(f"\n   OURS ONLY {e}" for e in extra[:4]))
print(f"{done} pages compared, {bad} to look at")
