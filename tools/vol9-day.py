#!/usr/bin/env python3.11
"""Vol IX, one liturgical day: what to build, and all its checks in one go with short output.

  python3.11 tools/vol9-day.py show <day-slug>          the day's ids, pages, units, corrigenda; e.g. show adventus-2
  python3.11 tools/vol9-day.py text <first>-<last>      the text layer of those printed pages, column by column
  python3.11 tools/vol9-day.py check vol9/<files>       expand notes, compare the Latin, then every audit and build
Prints problems and denominators only. A step that scanned nothing says so.
"""
import csv, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
PREFIX = {"sermones-de-tempore": "bon-stemp-", "sermones-de-sanctis": "bon-ssanct-", "sermones-de-beata-virgine": "bon-sbmv-", "sermones-de-diversis": "bon-sdiv-"}
SETUP = "manual-review/vol9-pilot-setup.md"


def run(*cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    return r.returncode, (r.stdout + r.stderr).strip().split("\n")


def show(slug):
    days = json.load(open("site/scripts/lib/sermon-days.json", encoding="utf-8"))
    hit = [(w, d) for w, L in days.items() for d in L if d["slug"] == slug] or sys.exit(f"no day `{slug}`")
    w, d = hit[0]; a, b = d["pages"]
    print(f"work {w} | division {d['division']} | {d['la']} | {d['en']} | {d.get('date', 'movable')} | pp. {a}-{b} | id {PREFIX[w]}{slug}-s<N>")
    for r in csv.DictReader(open("manual-review/vol9-scout-sermons.tsv", encoding="utf-8"), delimiter="\t"):
        if r["liturgical_day"].split(" (")[0] == d["la"] and int(r["start_page"]) >= a:
            print("  " + " | ".join(str(r[k]) for k in ("sermon_no", "thema", "start_page", "end_page", "latin_words_est", "flags")))
    rows = [x.strip(" ·-") for l in open(SETUP, encoding="utf-8") if l.startswith("  - p. ") for x in re.split(r" · (?=p\. )", l.strip())]
    rows = [x for x in rows if a <= int(re.match(r"p\. (\d+)", x)[1]) <= b]
    print("corrigenda:", *(rows or ["none on these pages"]), sep="\n  ")
    print("built so far:", ", ".join(sorted(f for f in os.listdir("vol9") if f.startswith(PREFIX[w] + slug))) or "nothing")


def check(files):
    ok = True
    def step(name, cmd, keep):
        nonlocal ok
        code, out = run(*cmd); lines = keep(out); print(f"== {name}" + (f" (exit {code})" if code else "")); print("\n".join("  " + l[:4000] for l in lines))
        return code
    py = "python3.11"; ids = [os.path.basename(f)[:-3] for f in files]
    ok &= step("notes", [py, "tools/expand-notes.py", *files], lambda o: o) == 0
    seen = []
    def latin(o): seen.extend(o); return [re.sub(r"^\s+", "", l) for l in o]
    ok &= step("Latin against two OCRs and the Vulgate: look up each on the image", [py, "tools/check-sermo-latin.py", *files], latin) == 0
    m = re.search(r"pages \[([\d, ]*)\]", " ".join(seen)); done = {int(l.split()[1]) for l in seen if re.match(r"p\. \d+ B:", l)}
    lost = sorted({int(p) for p in m[1].split(",") if p.strip()} - done) if m else ["all"]
    if lost: ok = False; print(f"  FAILED: pages not compared: {lost}")
    def owners(o):
        i = next((k for k, l in enumerate(o) if l.startswith("Footer")), 0); return [l.strip() for l in o[i:] if re.search(r"GAP|DOUBLE|PENDING|NOT IN KNOWN|entries|claimed|problem", l) and "PROBLEMS" not in l]
    step("note ownership by page (gaps are right only for sermons not yet built)", [py, "tools/check-vol5-apparatus.py", "--volume", "vol9"], owners)
    ok &= step("runover roster", [py, "tools/check-vol5-census.py"], lambda o: [l for l in o if l.startswith("vol9") or re.search("agree|missing|not in|absent", l, re.I)]) == 0
    step("[?] flags", [py, "tools/check-live-flags.py", "vol9"], lambda o: o[:6])
    def style(o):
        out, on = [], False
        for l in o:
            if l.startswith("## "): on = any(i in l for i in ids)
            if on: out.append(l)
        return out + [l for l in o if l.startswith("Total")]
    step("style", [py, "tools/polish-style-scan.py", "vol9"], style)
    step("citations", [py, "tools/build-citations.py"], lambda o: [l for l in o if re.search(r"scanned|ledger records|QA", l)])
    rows = [l.rstrip("\n").split("\t") for l in open("index/citations.tsv", encoding="utf-8") if l.split("\t")[0] in ids]
    print(f"  {len(rows)} records for these files; page references to look at (a page of an OUTSIDE book needs a CROSSREF_SLIPS row):")
    print("\n".join(f"    {r[0]} {r[3]} {r[6]} -> {r[7]} {r[9]}" for r in rows if r[4] == "crossref") or "    none")
    ok &= step("site data", ["node", "site/scripts/build-content.mjs"], lambda o: o[-2:]) == 0
    print("== ", "steps ran; read the lines above" if ok else "A STEP FAILED"); sys.exit(not ok)


a = sys.argv[1:]
if a == ["show"]:
    for w, L in json.load(open("site/scripts/lib/sermon-days.json", encoding="utf-8")).items():
        print(w, *(f"{d['slug']} (pp. {d['pages'][0]}-{d['pages'][1]})" for d in L), sep="\n  ")
elif len(a) == 2 and a[0] == "show": show(a[1])
elif len(a) == 2 and a[0] == "text":
    src = open("tools/check-sermo-latin.py", encoding="utf-8").read(); ns = {"__file__": os.path.abspath("tools/check-sermo-latin.py")}
    exec(src[:src.index("NOTES = ")] + "NOTES = True\n", ns)
    x, _, y = a[1].partition("-")
    run("python3.11", "tools/fetch-leaves.py", "vol9", a[1])
    for p in range(int(x), int(y or x) + 1): print(f"### p. {p}\n" + re.sub(r"\n{2,}", "\n", ns["textlayer"](p)))
elif len(a) > 1 and a[0] == "check": check(a[1:])
else: sys.exit(__doc__)
