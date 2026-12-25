#!/usr/bin/env python3
"""Apply a reviser's edits to the English of one Vol IX sermon, refusing anything that disturbs its structure.

  python3 tools/revise-english.py <id> [--edits FILE] [--write]

Rules: manual-review/vol9-revision/RULES.md. Only the text between `## English` and `## Apparatus` can change.
"""
import json, os, re, sys, difflib
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
write = "--write" in args
args = [a for a in args if a != "--write"]
edits = None
if "--edits" in args:
    k = args.index("--edits"); edits = args[k + 1]; del args[k:k + 2]
sid = args[0]
path = f"{ROOT}/vol9/{sid}.md"
edits = edits or f"{ROOT}/manual-review/vol9-revision/edits/{sid}.json"
s = open(path, encoding="utf-8").read()
i, j = s.index("\n## English\n"), s.index("\n## Apparatus\n")
old = new = s[i:j]
data = json.load(open(edits, encoding="utf-8"))
bad = []
for n, e in enumerate(data, 1):
    if e.get("kind") not in ("style", "error"): bad.append(f"edit {n}: kind must be style or error")
    if e.get("kind") == "error" and not e.get("why"): bad.append(f"edit {n}: an error needs `why`")
    c = new.count(e["old"])
    if c != 1: bad.append(f"edit {n}: found {c} times: {e['old'][:70]!r}"); continue
    new = new.replace(e["old"], e["new"])
marks = lambda t: re.findall(r"\[\^[^\]]+\]|<!-- page \d+ -->|^#+ .*$|^> .*$", t, re.M)
if marks(old) != marks(new):
    bad.append("markers, page marks, headings or headnotes changed: " + "; ".join(
        d for d in difflib.ndiff(marks(old), marks(new)) if d[0] in "+-")[:600])
if len(old.split("\n\n")) != len(new.split("\n\n")): bad.append("paragraph count changed")
for q in "«»":
    if old.count(q) != new.count(q): bad.append(f"count of {q} changed")
for p in new.split("\n\n"):
    if p.count("*") % 2: bad.append("odd number of * in: " + p[:80])
if "—" in "".join(e["new"] for e in data) and new.count("—") > old.count("—"): bad.append("a dash was added")
ital = lambda t: Counter(re.sub(r"\[\^[^\]]+\]", "", x).strip(" ,.;:!?") for x in re.findall(r"\*([^*]+)\*", t))
gone, came = ital(old) - ital(new), ital(new) - ital(old)
for x in gone: print("  italics gone:", x[:160])
for x in came: print("  italics new :", x[:160])
a, b = old.split(), new.split()
share = 1 - difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
print(f"{sid}: {len(data)} edits ({sum(e.get('kind') == 'error' for e in data)} errors); words {len(a)} -> {len(b)}; changed {share:.1%}")
if bad:
    print("REFUSED\n  " + "\n  ".join(bad)); sys.exit(1)
if write:
    open(path, "w", encoding="utf-8").write(s[:i] + new + s[j:]); print("written")
else:
    print("dry run ok")
