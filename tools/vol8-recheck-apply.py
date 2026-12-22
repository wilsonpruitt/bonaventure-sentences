#!/usr/bin/env python3
"""Apply or verify the Vol VIII worn-forms recheck (ruling 815) from manual-review/vol8-worn-forms-verdicts.tsv.

  python3 tools/vol8-recheck-apply.py apply            change the Latin: one word per `restore` row, nothing else
  python3 tools/vol8-recheck-apply.py verify <commit>  word diff of the vol8 Latin since <commit> against the TSV

A row is found by its unique_context (it must occur exactly once in the file) and the nth whole-word
occurrence of `published` inside it. Every place is found before anything is changed, so a context
that holds another damaged word still matches.
"""
import collections, csv, difflib, glob, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
TSV = "manual-review/vol8-worn-forms-verdicts.tsv"
ROWS = [r for r in csv.DictReader(open(TSV, encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE) if r["verdict"] == "restore"]


def places(rows, text):
    out = []
    for r in rows:
        c, w = r["unique_context"], r["published"]
        if text.count(c) != 1: sys.exit(f"context not unique: {r['file']} {w} | {c}")
        a = text.index(c)
        m = [m for m in re.finditer(r"(?<![^\W\d_])" + re.escape(w) + r"(?![^\W\d_])", c)][int(r["occurrence_in_context"]) - 1]
        out.append((a + m.start(), a + m.end(), r["image_prints"]))
    if len({p[0] for p in out}) != len(out): sys.exit("two rows at one place: " + rows[0]["file"])
    return sorted(out, reverse=True)


# our own asides, once printed inside the Latin of a note and deleted with this recheck: left out of the diff
ASIDE = re.compile(r" ?\((?:so printed|printed so|printed [^)]*)\)")


def latin(t):
    """Words, numbers and note markers of the Latin body and of each La. note, in order."""
    a, b = t.find("\n## Latin"), t.find("\n## English")
    body = t[a:b]
    n = t.find("\n## Notes"); app = t[b:n if n > 0 else None]
    la = "\n".join(re.findall(r"^\[\^(?!tr-)[^\]]+\]:\s*\*\*La\.\*\*.*$", app, re.M))
    body, la = ASIDE.sub("", body), ASIDE.sub("", la)
    return [re.findall(r"\[\^[^\]]+\]|[^\W_]+", x) for x in (body, la)]


if sys.argv[1:2] == ["apply"]:
    by = collections.defaultdict(list)
    for r in ROWS: by["vol8/" + r["file"]].append(r)
    plan = {f: places(rs, open(f, encoding="utf8").read()) for f, rs in by.items()}
    for f, ps in plan.items():
        t = open(f, encoding="utf8").read()
        for a, b, w in ps: t = t[:a] + w + t[b:]
        open(f, "w", encoding="utf8").write(t)
    print("applied", sum(map(len, plan.values())), "of", len(ROWS), "rows in", len(plan), "files")
elif len(sys.argv) == 3 and sys.argv[1] == "verify":
    gone = [r for r in ROWS if "stands inside our own" in r["remark"]]  # the word went with the aside that held it
    want = collections.Counter((r["file"], r["published"], r["image_prints"]) for r in ROWS if r not in gone); got = collections.Counter(); other = []
    marks = 0
    for f in sorted(glob.glob("vol8/*.md")):
        old = subprocess.run(["git", "show", f"{sys.argv[2]}:{f}"], capture_output=True, text=True).stdout; new = open(f, encoding="utf8").read()
        mk = lambda t: re.findall(r"\[\^[^\]]+\]:?", t[t.find("\n## Latin"):t.find("\n## Notes")])
        if mk(old) != mk(new): other.append((f, "note markers differ"))
        marks += len(mk(new))
        for o, n in zip(latin(old), latin(new)):
            for op, i, j, k, l in difflib.SequenceMatcher(None, o, n, autojunk=False).get_opcodes():
                if op == "replace" and j - i == l - k:
                    for x, y in zip(o[i:j], n[k:l]): got[os.path.basename(f), x, y] += 1
                elif op == "replace" and (r := next((r for r in ROWS if r["file"] == os.path.basename(f) and re.sub(r"\W", "", r["published"]) == "".join(o[i:j])), None)): got[r["file"], r["published"], " ".join(n[k:l])] += 1
                elif op != "equal": other.append((f, " ".join(o[i:j]), "->", " ".join(n[k:l])))
    norm = lambda c: collections.Counter({k: v for k, v in c.items() if v})
    print("rows", len(ROWS), "| inside a deleted aside", len(gone), "| expected", sum(want.values()), "| word changes found", sum(got.values()), "| note markers", marks)
    print("in the TSV, not in the diff:", dict(norm(want - got))); print("in the diff, not in the TSV:", dict(norm(got - want)))
    print("other changes (deletions, asides):"); [print("  ", *x) for x in other]
else: sys.exit(__doc__)
