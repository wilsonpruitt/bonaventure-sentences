#!/usr/bin/env python3
"""Opusc. XXIV vs XXIII reuse CHECKER (ruling 687), READ-ONLY. For every vol8/bon-legm-*.md:
 (a) each ledger row (manual-review/legm-reuse-ledger.tsv) is verified: its lesson exists; the Latin run is in the XXIV lesson and in the cited XXIII paragraph
     (normalised); the English run is in the XXIV English lesson and, unless the status begins `varies`, is a verbatim substring of the cited XXIII English paragraph;
 (b) UNDECLARED: any shared Latin run of >= 6 words (shingle index over all XXIII Latin) not covered by a ledger Latin run is listed;
 (c) POINTERS: each `c. N. n. M.` pointer in the lesson's apparatus (Ibid./Cfr. eadem Legenda/Cfr. Legenda maior ...) must land on an existing XXIII paragraph and the cited paragraphs
     must cover >= 30% of the lesson's distinct words of 5+ letters, else `suspect digit` (the best-covering paragraph of the chapter is printed).
Usage: python3 tools/check-legm-reuse.py [path ...] [--min 6] [--no-pointers]   Exit 1 if any flag."""
import sys, os, re, glob, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legm_reuse_lib import *
a = sys.argv[1:]; minlen = int(a[a.index("--min") + 1]) if "--min" in a else 6
files = [x for x in a if x.endswith(".md")] or sorted(glob.glob(os.path.join(ROOT, "vol8", "bon-legm-*.md")))
x3 = load_xxiii(); idx = build_index(x3)
by = {}
for i, r in enumerate(x3): by.setdefault((r["chap"], r["num"]), []).append(i)
led = []
lp = os.path.join(ROOT, "manual-review", "legm-reuse-ledger.tsv")
if os.path.exists(lp):
    led = list(csv.DictReader(open(lp, encoding="utf-8"), delimiter="\t"))
def has(seq, sub):
    n = len(sub)
    return n > 0 and any(seq[i:i + n] == sub for i in range(len(seq) - n + 1))
flags = 0
for path in files:
    les, text, blocks = load_xxiv(path); lab = {l["label"]: l for l in les}
    print("== %s: %d lessons" % (os.path.basename(path), len(les)))
    mine = [r for r in led if r["xxiv_lesson"] in lab]
    declared = {}
    for r in mine:
        L = lab[r["xxiv_lesson"]]; lw = norm_words(r["latin_run"])
        xs = [x for x in x3 if x["chunk"] == r["xxiii_chunk"] and plabel(x) == r["xxiii_para"]]
        if not xs: print("  FLAG row %s: no XXIII para %s %s" % (r["xxiv_lesson"], r["xxiii_chunk"], r["xxiii_para"])); flags += 1; continue
        x = xs[0]
        if not has(norm_words(L["la"]), lw): print("  FLAG %s: Latin run not in XXIV lesson: %s" % (r["xxiv_lesson"], r["latin_run"][:60])); flags += 1
        if not has(norm_words(x["la"]), lw): print("  FLAG %s: Latin run not in XXIII %s: %s" % (r["xxiv_lesson"], r["xxiii_para"], r["latin_run"][:60])); flags += 1
        ew = norm_en(r["english_run"])
        if not has(norm_en(L["en"]), ew): print("  FLAG %s: English run not in XXIV English: %s" % (r["xxiv_lesson"], r["english_run"][:60])); flags += 1
        if not has(norm_en(x["en"]), ew):
            print("  FLAG %s: English run DIVERGES from XXIII %s %s: %s" % (r["xxiv_lesson"], r["xxiii_chunk"], r["xxiii_para"], r["english_run"][:60])); flags += 1
        declared.setdefault(r["xxiv_lesson"], []).append(lw)
    for l in les:
        w = norm_words(l["la"]); dec = declared.get(l["label"], [])
        for (i, L, pid, pos) in runs(w, idx, 4, minlen):
            seg = w[i:i + L]
            if not any(has(d, seg[:6]) or has(seg, d[:6]) or has(seg, d) or has(d, seg) for d in dec if d and len(d) >= 4):
                print("  UNDECLARED %s [%d w] %s | XXIII %s %s" % (l["label"], L, " ".join(seg)[:90], x3[pid]["chunk"], plabel(x3[pid]))); flags += 1
    if "--no-pointers" in a: continue
    app = {m.group(1): m.group(2) for m in re.finditer(r"^\[\^(p\d+[a-z]?-\d+)\]: \*\*La\.\*\* (.*)$", text, re.M)}
    for l in les:
        wl = set(w for w in norm_words(l["la"]) if len(w) >= 5)
        for fid in re.findall(r"\[\^(p\d+[a-z]?-\d+)\]", l["la"]):
            note = app.get(fid, "")
            m = re.search(r"c\. (\d+)\. n\. ([\d. et]+)", note) if re.match(r"(Ibid\.|Cfr\. eadem Legenda|Cfr\. Legenda maior|Cfr\. eandem Legendam)", note) else None
            pm = re.search(r"Prolog\.\s*n\. ([\d. et]+)", note)
            targets = []
            if m: targets.append((int(m.group(1)), [int(n) for n in re.findall(r"\d+", m.group(2))]))
            if pm: targets.append((0, [int(n) for n in re.findall(r"\d+", pm.group(1))]))
            if re.search(r"Prolog\. et c\. 1", note) and not m: targets.append((0, [1])); targets.append((1, [1]))
            for ch, ns in targets:
                cov = set(); miss = []
                for n in ns:
                    ids = by.get((ch, n), [])
                    if not ids: miss.append(n); continue
                    for pid in ids: cov |= set(w for w in idx["_w"][pid] if len(w) >= 5)
                frac = len(wl & cov) / max(1, len(wl))
                best = max(((len(wl & set(idx["_w"][i])) / max(1, len(wl)), x3[i]["num"]) for i, r in enumerate(x3) if r["chap"] == ch and r["num"]), default=(0, None))
                tag = "ok" if (not miss and frac >= 0.30) else "SUSPECT DIGIT"
                if tag != "ok": flags += 1
                print("  pointer %s %s: c. %s n. %s -> %s cover %.0f%% (best para of c. %s: n. %s %.0f%%)%s" % (l["label"], fid, ch, ns, tag, frac * 100, ch, best[1], best[0] * 100, (" MISSING para %s" % miss) if miss else ""))
print("flags:", flags); sys.exit(1 if flags else 0)
