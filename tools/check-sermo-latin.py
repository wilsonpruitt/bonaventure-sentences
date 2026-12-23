#!/usr/bin/env python3.11
"""Three cheap comparisons that say WHERE TO LOOK in a finished Vol IX sermon. None is an authority to emend.

  A  finished Latin vs the text layer (PDF text of the same page).  Every departure, both ways. Catches the
     builder's own slips and omissions, and words the OCR dropped.
  B  finished Latin vs an INDEPENDENT OCR (tesseract, lat) of the archive page image. Aimed at the known gap: a
     misread that is still a real Latin word. If the text layer erred and the builder followed it, only a second
     reader can show it.
  C  italic quotations of 4+ words vs the Clementine Vulgate (nearest verse). The preacher and the codex quote
     freely, so a difference is a prompt to look at the plate, nothing more.

Read each reported spot on the image (tools/fetch-leaves.py --box). Usage:
  python3.11 tools/check-sermo-latin.py vol9/bon-stemp-adventus-1-s*.md        (body; add --notes for the footers)
Give all the finished sermons of a page run together; words of neighbouring sermons not given are ignored at the
two ends of the run only.
"""
import difflib, glob, os, re, subprocess, sys, tempfile, unicodedata
from collections import defaultdict
from PIL import Image
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = f"{ROOT}/raw/doctorisseraphic09bona.pdf"
VULG = os.environ.get("VULGATE_TSV", os.path.expanduser("~/textus/exports/testimonia-latin-bible/clementine-vulgate.tsv"))


def norm(w):
    w = unicodedata.normalize("NFKD", w.lower().replace("æ", "ae").replace("œ", "oe"))
    return re.sub(r"[^a-z0-9]", "", w).replace("j", "i")


def words(t):
    t = re.sub(r"(\w)[-¬]\s*\n\s*(\w)", r"\1\2", t)
    return [n for n in map(norm, re.sub(r"[—–\-]", " ", t).split()) if n]


def section(s, name):
    m = re.search(rf"^## {name}\s*$(.*?)(?=^## |\Z)", s, re.M | re.S)
    return m[1] if m else ""


def load(files):
    """page -> finished body words; page -> note words."""
    body, notes, ital = defaultdict(list), defaultdict(list), []
    for f in files:
        s = open(f, encoding="utf-8").read()
        page = None
        for part in re.split(r"(<!-- page \d+ -->)", section(s, "Latin")):
            m = re.match(r"<!-- page (\d+)", part)
            if m:
                page = int(m[1]); continue
            if page is None:
                continue
            clean = re.sub(r"\[\^[^\]]*\]", " ", part)
            for it in re.findall(r"\*([^*]+)\*", clean):
                if len(it.split()) >= 4:
                    ital.append((os.path.basename(f), page, it))
            body[page] += words(re.sub(r"[*>#]", " ", clean).replace("---", " "))
        for m in re.finditer(r"^\[\^p(\d+)-(\d+)\]:\s*\*\*La\.\*\*(.*?)\*\*En\.", section(s, "Apparatus"), re.M | re.S):
            notes[int(m[1])] += words(m[3].replace("*", " "))
    return body, notes, ital


def columns(page):
    """Crop boxes in reading order: body left, body right, notes left, notes right; marginal rubrics fall outside."""
    im = Image.open(f"{ROOT}/raw/vision/vol9/p-{page:03d}.png")
    a = np.asarray(im) < 130
    H, W = a.shape
    for level, top, foot, left in ((165, .1, .3, 150), (165, .42, .7, 150), (200, .1, .3, 150), (200, .42, .7, 150), (165, .3, .5, 150), (200, .1, .3, -10)):   # last: only the half right of the gutter, for a rule broken at it (p. 482); 200: a faint footer rule (pp. 76-77); the second band is for a page that opens under a full-width heading; the third for a broken gutter (p. 435)
        band = a[int(H * top):int(H * foot), int(W * .33):int(W * .67)]
        x = int(W * .33) + int(np.convolve(band.sum(0), np.ones(5), "same").argmax())
        part = np.asarray(im)[int(H * .4):int(H * .87), x - left:x + (150 if left > 0 else 200)] < level
        rows = np.array([part[i:i + 5].any(0).mean() for i in range(len(part) - 5)])   # short footer rule, slightly skewed
        if rows.max() > .8:
            break
    else:
        sys.exit(f"p. {page}: footer rule not found; NO page was compared")
    y = int(H * .4) + int(rows.argmax())
    side = [(max(0, x - 900), x - 9), (x + 9, min(W, x + 900))]
    return im, [(x0, t, x1, b) for t, b in ((int(H * .055), y - 4), (y + 10, int(H * .87)))[:1 + NOTES] for x0, x1 in side]


def textlayer(page):
    _, boxes = columns(page)
    return "\n".join(subprocess.run(
        ["pdftotext", "-r", "500", "-f", str(page + 28), "-l", str(page + 28), "-x", str(b[0]), "-y", str(b[1]),
         "-W", str(b[2] - b[0]), "-H", str(b[3] - b[1]), PDF, "-"], capture_output=True, text=True).stdout for b in boxes)


def tess(page):
    im, boxes = columns(page)
    out = []
    with tempfile.TemporaryDirectory(dir=f"{ROOT}/raw/vision/vol9") as d:   # not /tmp: Leptonica rewrites /tmp paths
        for i, b in enumerate(boxes):
            im.crop(b).save(f"{d}/{i}.png")
            r = subprocess.run(["tesseract", f"{d}/{i}.png", "-", "-l", "lat", "--psm", "4"], capture_output=True)
            out.append(r.stdout.decode("utf-8", "replace"))
    if not "".join(out).strip():
        sys.exit(f"tesseract read nothing on p. {page}: check B did not run")
    return "\n".join(out)


def lexicon():
    """Words the Vulgate or two or more finished chunks attest: what counts as a real Latin word here."""
    n = defaultdict(int)
    for l in open(VULG, encoding="utf-8"):
        for w in words(l.split("\t")[-1]):
            n[w] += 2
    for v in range(1, 9):
        for f in glob.glob(f"{ROOT}/vol{v}/*.md"):
            for w in set(words(re.sub(r"\[\^[^\]]*\]|[*>#]", " ", section(open(f, encoding="utf-8").read(), "Latin")))):
                n[w] += 1
    return {w for w, c in n.items() if c >= 2}


def report(tag, mine, theirs, lex):
    """Print a difference only if it can matter: another REAL word stands there, a word of ours is absent there,
    a real word there is absent from ours, or a digit differs. A garble that is no Latin word is only counted."""
    ops = difflib.SequenceMatcher(None, mine, theirs, autojunk=False).get_opcodes(); shown = garble = 0
    for k, (op, i1, i2, j1, j2) in enumerate(ops):
        if op == "equal" or (i1 == i2 and k in (0, len(ops) - 1)):
            continue
        a, b = mine[i1:i2], theirs[j1:j2]
        if "".join(a) == "".join(b):
            continue                                            # same letters, split differently
        close = difflib.SequenceMatcher(None, "".join(a), "".join(b)).ratio()
        real = [w for w in b if w in lex and len(w) > 2 and w not in a]
        gap = abs(len("".join(a)) - len("".join(b))) > 5      # a word lost next to a garble
        if gap or any(w.isdigit() for w in a) or (not b and any(len(w) > 2 for w in a)) or (not a and (real or max(map(len, b)) > 6)) \
                or (a and real and (len(a) == len(b) or close < .5)) or (len(a) > 2 and close < .5):
            shown += 1
            print(f"  {tag} ...{' '.join(mine[max(0, i1 - 3):i1])} [{' '.join(a) or '-'}] / [{' '.join(b)[:90] or '-'}]")
        else:
            garble += 1
    return f"{shown} to look at, {garble} plain OCR garbles not shown"


NOTES = "--notes" in sys.argv                # notes are read by eye, every one; the OCRs scramble their paired layout


def against(mine, theirs):
    """{index in ours: their word} wherever one word of ours meets one different word of theirs."""
    return {i1 + n: theirs[j1 + n] for op, i1, i2, j1, j2 in
            difflib.SequenceMatcher(None, mine, theirs, autojunk=False).get_opcodes()
            if op == "replace" and i2 - i1 == j2 - j1 for n in range(i2 - i1)}


def scrape(ours, them):
    """The usual print damage, not another word: a letter lost, or i / t read as l."""
    t = lambda w: re.sub("[it1]", "l", w)
    it = iter(t(ours))
    return all(c in it for c in t(them))


files = sorted((a for a in sys.argv[1:] if a != "--notes"), key=lambda f: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", f)]) or sys.exit("give the chunk files")
body, notes, ital = load(files)
print(f"{len(files)} chunk(s), pages {sorted(body)}, {sum(map(len, body.values()))} body words, {sum(map(len, notes.values()))} note words, {len(ital)} quotations")
lex = lexicon()
print(f"lexicon {len(lex)} forms. Finished words it does not know (typo or rare word, look):",
      ", ".join(sorted({w for p in body for w in body[p] + notes[p] if w not in lex and not w.isdigit()})))
for p in sorted(body):
    if body[p]:
        mine = body[p] + (notes[p] if NOTES else [])
        ta, tb = words(textlayer(p)), words(tess(p))
        print(f"p. {p} A: {report('A', mine, ta, lex)}")
        print(f"p. {p} B: {report('B', mine, tb, lex)}")
        da, db = against(mine, ta), against(mine, tb)
        both = [i for i in da if db.get(i) == da[i] and (da[i] in lex or not scrape(mine[i], da[i]))]
        for i in both:
            print(f"  BOTH OCRs AGREE AGAINST US ...{' '.join(mine[max(0, i - 3):i])} [{mine[i]}] / [{da[i]}]")

verses = [l.rstrip("\n").split("\t") for l in open(VULG, encoding="utf-8")][1:]
vw = [(f"{v[1]} {v[2]},{v[3]}", words(v[-1])) for v in verses]
idx = defaultdict(set)
for k, (_, w) in enumerate(vw):
    for g in zip(w, w[1:]):
        idx[g].add(k)
print("C: quotations against the Clementine text")
for f, p, it in ital:
    q = words(it); score = defaultdict(int)
    for g in zip(q, q[1:]):
        for k in idx.get(g, ()):
            score[k] += 1
    if not score:
        continue
    k = max(score, key=score.get)
    if score[k] < 2:
        continue
    v = vw[k][1] + (vw[k + 1][1] if k + 1 < len(vw) else [])
    d = [(op, q[a:b], v[c:e]) for op, a, b, c, e in difflib.SequenceMatcher(None, q, v, autojunk=False).get_opcodes()
         if op != "equal" and not (op == "insert" and (a == 0 or a == len(q)))]
    if d:
        print(f"  p. {p} {vw[k][0]}: " + "; ".join(f"[{' '.join(a) or '-'}] / [{' '.join(b)[:60] or '-'}]" for _, a, b in d))
