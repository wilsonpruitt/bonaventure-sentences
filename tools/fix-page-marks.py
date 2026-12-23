#!/usr/bin/env python3
"""Vols I-IV: set `printed_pages` and the `<!-- page N -->` marks from the printed book itself.

Every run of three Latin words that stands on ONE page only of the archive's OCR (<item>_djvu.xml) votes for that page;
a path that can only stand still or go to the next page is fitted through a chunk's votes. That gives the pages a chunk
covers and where each page turns. Moves marks and rewrites page fields; a file whose words would change is refused.

  python3 tools/fix-page-marks.py <folder with the five djvu.xml files> [--write] [--show SUBSTRING]
"""
import collections, glob, html, os, re, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
SRC = sys.argv[1]; WRITE = "--write" in sys.argv; SHOW = sys.argv[sys.argv.index("--show") + 1] if "--show" in sys.argv else None
# item, PDF page - printed page, first and last printed page taken from it (pt 2 opens with its own title leaves)
VOL = {1: [("11", 102, 1, 416), ("12", -410, 417, 872)], 2: [("02", 22, 1, 2000)], 3: [("03", 22, 1, 2000)], 4: [("04", 20, 1, 2000)]}
MARK = re.compile(r"<!--\s*page\s+(\d+)\s*-->")
NEAR = 12          # a mark this many words from the turn is left where it stands
def nm(w):
    w = re.sub("[^a-z]", "", unicodedata.normalize("NFD", w.lower())); return w.replace("j", "i").replace("v", "u")
def book(v):
    pg = {}
    for item, off, a, b in VOL[v]:
        t = open(f"{SRC}/doctorisseraphic{item}bona.xml", errors="replace").read()
        for i, o in enumerate(t.split("<OBJECT")[1:], 1):
            if a <= i - off <= b: pg[i - off] = [w for w in map(nm, map(html.unescape, re.findall(r"<WORD[^>]*>([^<]*)</WORD>", o))) if len(w) > 2]
    ix = collections.defaultdict(set)
    for p, w in pg.items():
        for i in range(len(w) - 2): ix[tuple(w[i:i + 3])].add(p)
    return ix
def words(t):
    """(normal form, start offset) of each word of 3+ letters, footnote markers and comments skipped."""
    t2 = re.sub(r"<!--.*?-->|\[\^[^\]]*\]", lambda m: " " * len(m[0]), t, flags=re.S)
    return [(w, m.start()) for m in re.finditer(r"[^\W\d_]+", t2) for w in [nm(m[0])] if len(w) > 2]
def votes(ix, w):
    return [(i, next(iter(s))) for i in range(len(w) - 2) for s in [ix.get((w[i][0], w[i + 1][0], w[i + 2][0]))] if s and len(s) == 1]
def path(V):
    top = collections.Counter(p for _, p in V).most_common(1)[0][0]; pg = range(top - 14, top + 15); V = [x for x in V if x[1] in pg]
    cost = {p: 0 for p in pg}; back = []
    for q, p in V:
        new, bk = {}, {}
        for x in pg:
            c, y = min((cost[x], x), (cost.get(x - 1, 1e9) + 4, x - 1)); new[x] = c + (x != p); bk[x] = y
        back.append(bk); cost = new
    x = min(cost, key=cost.get); seq = []
    for bk, (q, p) in zip(reversed(back), reversed(V)): seq.append((q, x, p)); x = bk[x]
    return seq[::-1]
def bare(t): return re.sub(r"\s+", "", MARK.sub("", t))
def spot(t, lo, hi):
    """offset in t for a mark between offsets lo and hi (hi = start of the first word sure to be on the new page)."""
    gap = [m.end() for m in re.finditer(r"\n\s*\n", t[lo:hi])]
    if gap: return lo + gap[-1]
    a = t.rfind("\n\n", 0, hi); a = 0 if a < 0 else a + 2; b = t.find("\n\n", hi); b = len(t) if b < 0 else b; para = t[a:b]
    if re.match(r"\s*(#|>|- |\*\*|\||<)", para) and hi - a < 40 or re.match(r"\s*(#|>|- |\|)", para) or "\n" in para.strip():
        return a if hi - a <= b - hi else b
    k = hi                                             # stay outside italics and bold, brackets and note markers
    while k < b and (t[a:k].count("*") % 2 or t[a:k].count("**") % 2 or not t[k - 1].isspace()): k += 1
    return k if k < b else b
def put(t, marks):
    """t without marks, plus marks [(offset, page)]"""
    for off, p in sorted(marks, reverse=True):
        if off and off < len(t) and not t[off - 1].isspace() and not t[off].isspace():   # the page turns inside a word
            t = t[:off] + f"<!-- page {p} -->" + t[off:]; continue
        t = t[:off].rstrip() + ("\n\n" if t[:off].strip() else "\n") + f"<!-- page {p} -->\n\n" + t[off:].lstrip()
    return t
def paras(t):
    """paragraphs as the reader sees them: a paragraph broken by a page mark is one. -> [(start, end)]"""
    return [(m.start(), m.end()) for m in re.finditer(r"\S.*?(?=\n\s*\n|\Z)", t, re.S) if m[0].strip() != "---"]
def lift(t):
    """t with its page marks taken out, and [(number, offset of the text after it)]. As on the site, a sentence the
    mark broke in two is whole again; a mark at a real paragraph break leaves the break."""
    out, ms, k = "", [], 0
    for x in MARK.finditer(t):
        out += t[k:x.start()]; k = x.end(); nxt = t[k:].lstrip(); pre = out.rstrip()
        gap = len(out) > len(pre) or t[k:k + 1].isspace()
        whole = pre and nxt and not re.match(r"[#>|<-]|\d+\.\s|\*\*", nxt) and not re.match(r"[#>|<-]", pre[pre.rfind("\n") + 1:]) and (
            re.match(r"[^\W\d_]", nxt) and nxt[0].islower() or not re.search(r"[.!?»)\]*\"”]$", pre))
        out = pre + ("" if not pre else " " if whole and gap else "" if whole else "\n\n") if pre else "\n"
        ms.append((int(x[1]), len(out))); k = len(t) - len(nxt)
    return out + t[k:], ms
stat = collections.Counter(); todo = []
for v in VOL:
    ix = book(v); files = sorted(glob.glob(f"vol{v}/bon-sent*.md"))
    # a page the OCR could not read gives few votes to anyone: nothing is decided on it
    seen = collections.Counter(p for f in files for _, p in votes(ix, words(MARK.sub("", open(f, encoding="utf-8").read().split("\n## English")[0]))))
    dim = {p for p in range(min(seen), max(seen) + 1) if seen[p] < 60}; print(f"vol{v}: pages the OCR cannot vouch for", {p: seen[p] for p in sorted(dim)})
    for f in files:
        t = open(f, encoding="utf-8").read(); cid = os.path.basename(f)[:-3]; stat["files"] += 1
        m = re.match(r"(---\n.*?\n---\n)(.*?\n## Latin[^\n]*\n)(.*?)(\n---\s*)?(\n## English[^\n]*\n)(.*?)(\n## (?:Apparatus|Notes|Scholion|Provenance)\b.*|\Z)", t, re.S)
        if not m: todo.append((cid, "shape not known")); continue
        head, top, la, r1, eh, en, app = m.group(1), m.group(2), m.group(3), m.group(4) or "", m.group(5), m.group(6), m.group(7)
        old = [int(x) for x in re.findall(r"\d+", (re.search(r"^printed_pages: (.*)$", head, re.M) or [0, ""])[1])]
        L0, lm = lift(la); W0 = words(L0); V = votes(ix, W0)
        if len(V) < 15: todo.append((cid, f"only {len(V)} votes", old)); continue
        s = path(V); agree = sum(x == p for _, x, p in s) / len(s)
        first, last = {}, {}
        for q, x, p in s:
            if x == p: first.setdefault(x, q); last[x] = q
        true = sorted(first)
        if true != list(range(true[0], true[-1] + 1)): todo.append((cid, "gap", true, old)); continue
        if dim & (set(true) | set(old) | {true[0] - 1, true[-1] + 1}): todo.append((cid, "touches an unreadable page: by hand", "body", true, "listed", old)); continue
        # a listed edge page the body does not reach may still hold notes or a scholion of the chunk
        A = collections.Counter(p for _, p in votes(ix, words(re.sub(r"\n## Notes.*?(?=\n## |\Z)", "", app, flags=re.S))))
        pages = list(true)
        while pages[0] - 1 in old and A[pages[0] - 1] >= 5: pages.insert(0, pages[0] - 1)
        while pages[-1] + 1 in old and A[pages[-1] + 1] >= 5: pages.append(pages[-1] + 1)
        # --- Latin marks
        mk = [(sum(1 for _, a in W0 if a < o), n, o) for n, o in lm]   # (word index, number, offset in L0)
        want, used, kept = [], set(), 0
        for p in true:
            if p == true[0]:
                c = [i for i, z in enumerate(mk) if z[0] <= 3][-1:]
                want.append((mk[c[0]][2] if c else len(L0) - len(L0.lstrip()), p)); used.update(c); continue
            lo, hi = last[p - 1] + 2, first[p]          # the turn is after word lo-ish and no later than word hi
            c = [i for i, z in enumerate(mk) if i not in used and lo - NEAR <= z[0] <= hi + NEAR]
            if c: i = min(c, key=lambda i: abs(mk[i][0] - hi)); used.add(i); want.append((mk[i][2], p)); kept += 1
            else: want.append((spot(L0, min(W0[min(lo, len(W0) - 1)][1], W0[hi][1]), W0[hi][1]), p))
        newla = put(L0, want) if [(o, p) for o, p in want] != [(z[2], z[1]) for z in mk] else la
        # --- English marks: only where the English has any
        newen, note = en, ""
        me = [int(x) for x in MARK.findall(en)]
        if me and (newla != la or me not in (true, true[1:])):
            E0, em = lift(en); ek = [(o, n) for n, o in em]; pl, pe = paras(L0), paras(E0)
            if me == [z[1] for z in mk] and len(mk) == len(true) and kept == len(true) - 1: ew = [(o, p) for (o, _), p in zip(ek, true)]
            elif len(pl) == len(pe):
                ew = []
                for o, p in want:
                    j = next((i for i, (a, b) in enumerate(pl) if o < b), len(pl) - 1); a, b = pl[j]; c, d = pe[j]
                    fr = max(0, o - a) / max(1, b - a)
                    near = [x for x, n in ek if c - 2 <= x <= d + 2 and n in (p, p - 1, p + 1)] if fr > 0.02 else []
                    if fr <= 0.02: ew.append((c, p)); continue
                    if len(near) == 1 and abs((near[0] - c) / max(1, d - c) - fr) < 0.2: ew.append((near[0], p)); continue
                    tgt = c + fr * (d - c); body = E0[c:d]
                    cut = [c + x.end() for x in re.finditer(r"[.;:?!,][\"”)*]*(?:\[\^[^\]]*\])*\s", body) if body[:x.end()].count("*") % 2 == 0]
                    ew.append((min(cut, key=lambda x: abs(x - tgt)) if cut and not re.match(r"[#>|-]", body) else (c if fr < .5 else d), p))
                if len({o for o, _ in ew}) < len(ew) or sorted(ew) != sorted(ew, key=lambda z: z[1]): note = "English marks collide"
            else:                                       # paragraphs differ: place by the footnote markers both sides share
                note_at = lambda T: {x[1]: x.start() for x in reversed(list(re.finditer(r"\[\^([^\]]+)\]", T)))}
                a, b = note_at(L0), note_at(E0); pts = [(0, 0)]
                for n in sorted(set(a) & set(b), key=a.get):
                    if a[n] > pts[-1][0] and b[n] > pts[-1][1]: pts.append((a[n], b[n]))
                pts.append((len(L0) + 1, len(E0))); ew = []; stat["English by notes"] += 1
                ends = [0] + [x.end() for x in re.finditer(r"[.;:?!][\"”)*]*(?:\[\^[^\]]*\])*\s+|\n\s*\n", E0) if E0[E0.rfind("\n\n", 0, x.end() - 1) + 1:x.end()].count("*") % 2 == 0 or "\n\n" in x[0]]
                for o, p in want:
                    if p == true[0]: ew.append((len(E0) - len(E0.lstrip()), p)); continue
                    (x0, y0), (x1, y1) = next((u, w) for u, w in zip(pts, pts[1:]) if u[0] <= o < w[0])
                    tgt = y0 + (o - x0) / (x1 - x0) * (y1 - y0); ew.append((min(ends, key=lambda x: abs(x - tgt)), p))
                if len({o for o, _ in ew}) < len(ew): note = "English marks collide"
            if ew and me[0] == old[0] + 1 and len(ew) > 1: ew = [x for x in ew if x[1] != true[0]]   # English that leaves the opening page unmarked
            if note: todo.append((cid, note, "marks", me, "should be", true))
            else: newen = put(E0, ew)
        newhead = head
        if pages != old or 'printed_pages: "' in head:
            newhead = re.sub(r"^printed_pages: .*$", f"printed_pages: {pages}", newhead, flags=re.M)
            po = 102 if v == 1 and pages[0] <= 410 else -410 if v == 1 else {2: 22, 3: 22, 4: 20}[v]
            newhead = re.sub(r"^pdf_pages: .*$", f"pdf_pages: {[p + po for p in pages]}", newhead, flags=re.M)
            def src(x):
                r = f"p. {pages[0]}" if len(pages) == 1 else f"pp. {pages[0]}–{pages[-1]}"
                y = re.sub(r"pp?\. \d+(?:[–-]\d+|(?:, \d+(?:[–-]\d+)?)+)?(?=\"?$|\)\"?$| \(vol| \(pt| \(raw| \(Dist| \(Petri)", r, x[0], count=1)
                if y == x[0] and r not in y: todo.append((cid, "source line by hand", r, x[0][-90:]))
                return y
            newhead = re.sub(r"^source: .*$", src, newhead, flags=re.M)
        new = newhead + top + newla + r1 + eh + newen + app
        if bare(newla) != bare(la) or bare(newen) != bare(en): todo.append((cid, "WORDS WOULD CHANGE")); continue
        if newhead != head: stat[f"vol{v} page list"] += 1
        if newla != la: stat[f"vol{v} Latin marks"] += 1
        if newen != en: stat[f"vol{v} English marks"] += 1
        if agree < .9: todo.append((cid, f"votes agree only {agree:.0%}", true, old))
        if SHOW and SHOW in cid: print(cid, "old", old, "new", pages, "body", true, "marks", [(z[0], z[1]) for z in mk], "votes first", first)
        if new != t:
            stat["changed"] += 1
            if WRITE: open(f, "w", encoding="utf-8").write(new)
for k, n in sorted(stat.items()): print(n, k)
print("LOOK AT", len(todo)); print(*todo, sep="\n")
