"""Shared helpers for tools/legm-reuse-map.py and tools/check-legm-reuse.py (Opusc. XXIV vs XXIII; ruling 687). READ-ONLY."""
import re, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROM = {"I":1,"II":2,"III":3,"IV":4,"V":5,"VI":6,"VII":7,"VIII":8,"IX":9,"X":10,"XI":11,"XII":12,"XIII":13,"XIV":14,"XV":15}

def norm_words(s):
    s = re.sub(r"\[\^[^\]]*\]", " ", s)
    s = s.lower().replace("æ", "ae").replace("œ", "oe")
    s = re.sub(r"[^a-z\s]", " ", s.replace("j", "i").replace("v", "u"))
    # worn-type tolerance: a restored printed non-word (nt, enm, cnm, fnit ...) must still match the sound XXIII word, so n is folded to u on both sides
    # H printed without its crossbar (Iloc, Ilic) and the two n-printed-as-o forms of p. 568 (chunk 1)
    s = re.sub(r"\bil(?=[io]c\b)", "h", s).replace("annuntiaos", "annuntians").replace("digoatione", "dignatione")
    return s.replace("n", "u").split()

def norm_en(s):
    s = re.sub(r"\[\^[^\]]*\]", " ", s).lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return s.split()

def split_blocks(text):
    m = {}; cur = None
    for line in text.split("\n"):
        h = re.match(r"^## (\S.*)$", line)
        if h: cur = h.group(1).strip(); m[cur] = []; continue
        if cur is not None: m[cur].append(line)
    return {k: "\n".join(v) for k, v in m.items()}

def paras(block):
    return [p.strip() for p in re.split(r"\n\s*\n", block) if p.strip() and p.strip() != "---"]

def _units(block):
    """Paragraph units of a block: page-only comment paragraphs dropped, a glued `### heading` line split into its own unit."""
    out = []
    for p in paras(block):
        for part in re.split(r"\n(?=###? )", p):
            q = re.sub(r"^(?:<!--.*?-->\s*)+", "", part).strip()
            if q and q != "---": out.append(q)
    return out

def load_xxiii():
    """Return list of dicts: chunk, chap (0 = Prologus, 1-15, 'M9' = Miracula section), num, la, en (paired by index of units within a chunk)."""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "vol8", "bon-leg-*.md"))):
        t = open(f, encoding="utf-8").read(); b = split_blocks(t)
        la, en = _units(b.get("Latin", "")), _units(b.get("English", ""))
        chunk = os.path.basename(f)[:-3]
        chap = 0 if "prol" in chunk else None
        for i, p in enumerate(la):
            h = re.match(r"^### (?:Capitulum|Caput) ([IVX]+)\.", p)
            hs = re.match(r"^### § ([IVX]+)\.", p)
            if h: chap = ROM.get(h.group(1), chap)
            elif hs: chap = "M%d" % ROM.get(hs.group(1), 0)
            if p.startswith("#"): continue
            m = re.match(r"^(\d+)\. ", p)
            e = en[i] if i < len(en) else ""
            out.append(dict(chunk=chunk, chap=chap, num=int(m.group(1)) if m else None, la=p, en=e))
    return out

def load_xxiv(path):
    """Lessons of one bon-legm chunk: list of dicts: label, la, en (paired by order of #### lesson headings)."""
    t = open(path, encoding="utf-8").read(); b = split_blocks(t)
    fm = re.search(r"^sections:\s*\"?(\d+)", t, re.M); s0 = int(fm.group(1)) if fm else 1
    def lessons(block):
        res = []; want = False
        for p in paras(block):
            if p.startswith("####"): want = True; continue
            if p.startswith("#"): continue
            if want: res.append(p); want = False
        return res
    la, en = lessons(b.get("Latin", "")), lessons(b.get("English", ""))
    out = []
    for i, p in enumerate(la):
        out.append(dict(label="S%d L%d" % (s0 + i // 9, i % 9 + 1), la=p, en=en[i] if i < len(en) else ""))
    return out, t, b

def runs(words, idx, k=4, minlen=5):
    """Maximal shared runs of >= minlen words between `words` and the index idx: shingle(k) -> [(para_id, pos)]. Yields (start, length, para_id, pos)."""
    found = {}; n = len(words); i = 0; res = []
    while i + k <= n:
        sh = tuple(words[i:i + k]); best = None
        for pid, pos in idx.get(sh, []):
            L = k; pw = idx["_w"][pid]
            while i + L < n and pos + L < len(pw) and words[i + L] == pw[pos + L]: L += 1
            if best is None or L > best[1]: best = (pid, L, pos)
        if best and best[1] >= minlen:
            res.append((i, best[1], best[0], best[2])); i += best[1]
        else: i += 1
    return res

def build_index(x3, k=4):
    idx = {"_w": []}
    for pid, r in enumerate(x3):
        w = norm_words(r["la"]); idx["_w"].append(w)
        for j in range(len(w) - k + 1): idx.setdefault(tuple(w[j:j + k]), []).append((pid, j))
    return idx

def plabel(r): return ("Prol" if r["chap"] == 0 else ("c%s" % r["chap"])) + (" n%s" % r["num"] if r["num"] else "")
