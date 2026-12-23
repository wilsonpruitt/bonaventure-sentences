#!/usr/bin/env python3.11
"""
build-citations.py — the opera-omnia citation extractor (INDEX-PLAN.md, Phase 0+).

Emits ONE ledger record per citation occurrence to index/citations.tsv. The scripture
index, the cross-reference index, the cited-by backlinks and the QA report are all
views over that single ledger — see tools/build-index-json.py.

FROZEN RULES THIS TOOL EMBODIES (do not "simplify" them away):
  * Derived, never hand-tagged. Zero writes under vol*/. Run it as often as you like.
  * Latin is the keying side. English bodies/apparatus are display-only and are NOT
    parsed — English punctuation drifts, Latin citation syntax is systematic.
  * Glob, never recurse: vol{N}/*.md only. vol1/_backup-*/ holds 538 stale files.
  * Never guess. A citation the parser cannot classify becomes a QA line, not a record
    with an invented target.
  * Census: the ledger's chunk roster must equal the vol*/ glob, asserted at exit
    (same pattern as tools/check-vol5-census.py).
  * Ruling 57 (C1, 2026-10-16): an `ibid. C, V` / `ibid. v. N` keeps its OWN
    coordinates and inherits only its BOOK (for `v. N`, book + chapter) — see
    resolve_coord_ibid(). Printed slips (C2) are filed as printed and annotated
    from PRINTED_SLIPS, never corrected. Capital `Ibid.` and body `ibidem` are
    NOT in scope (separately reported classes).

Usage:
    python3.11 tools/build-citations.py                     # all volumes
    python3.11 tools/build-citations.py --volumes 5         # pilot subset
    python3.11 tools/build-citations.py --volumes 1,5 --vol1-max-d 10
    python3.11 tools/build-citations.py --sample 50 --seed 7 > /dev/null
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS_JSON = os.path.join(ROOT, "tools", "scripture-books.json")
LEDGER = os.path.join(ROOT, "index", "citations.tsv")
QA_REPORT = os.path.join(ROOT, "manual-review", "citation-qa-report.md")
# NOT `citation-pilot-sample.md` — that is the FROZEN, hand-verified Phase 0 snapshot
# and must not be clobbered by a later `--sample` run.
SAMPLE_OUT = os.path.join(ROOT, "manual-review", "citation-sample-latest.md")

# Reused from tools/audit-style-formatting.py — apparatus labels are bare (`[^12]`,
# vols I-III) or page-qualified (`[^p210-1]`, vols IV-V). Both must parse.
LABEL_RE = r"[A-Za-z0-9-]+"
ANCHOR_RE = re.compile(rf"\[\^({LABEL_RE})\]")
APPARATUS_DEF_RE = re.compile(rf"^\[\^({LABEL_RE})\]:", re.MULTILINE)
# Unanchored editorial note block (Vol VIII ruling 68), id `p<N>-ed`.
UNANCHORED_BLOCK_RE = re.compile(r"^\*\*Unanchored, p\. (\d+)[^*]*\*\*", re.MULTILINE)

ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7,
         "VIII": 8, "IX": 9, "X": 10, "XI": 11, "XII": 12}
ROMAN_RE = r"(?:I{1,3}|IV|VI{0,3}|IX|XI{0,2}|X)"
BOOK_ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV"}

# A clause boundary resets the author-sigil lookback. Quaracchi separates independent
# segments of one note with an em-dash; `Cfr.`/`Vide` introduce a fresh citation.
# A colon is NOT a clause boundary here: it introduces quoted matter that still
# belongs to the author just named (`haec B. Albert. verba: *Dicunt quidam…* (I. Sent.
# d. 26. a. 10.)`). Splitting on it stranded the siglum and misfiled Albert's own
# distinction numbering as a Bonaventure self-reference.
CLAUSE_SPLIT_RE = re.compile(r"—|;|\bCfr\.|\bcfr\.|\bVide\b|\bvide\b")
# Within one author's citation CHAIN, `;` separates loci belonging to the same
# author (`Richard. a Med., hic a. 2. q. 3.; II. Sent. d. 23. a. 2. q. 1.; ibid. …`),
# so the chain lookback must not stop at it. `—`, `Cfr.` and `Vide` still start a
# fresh citation and do stop it.
CHAIN_SPLIT_RE = re.compile(r"—|\bCfr\.|\bcfr\.|\bVide\b|\bvide\b")


# --------------------------------------------------------------------------- config


def load_books():
    with open(BOOKS_JSON, encoding="utf-8") as fh:
        cfg = json.load(fh)

    abbrev_map, body_map, meta = {}, {}, {}
    for b in cfg["books"]:
        meta[b["key"]] = b
        for a in b.get("abbrev", []):
            abbrev_map[normalize_abbrev(a)] = b["key"]
        for f in b.get("body_forms", []):
            body_map[f] = b["key"]
    cfg["_abbrev_map"] = abbrev_map
    cfg["_body_map"] = body_map
    cfg["_meta"] = meta
    cfg["_author_sigla"] = sorted(cfg["authors"]["sigla"], key=len, reverse=True)
    return cfg


def normalize_abbrev(s: str) -> str:
    """Fold the variation that is punctuation-only, so `I Cor.` == `I. Cor.`."""
    s = s.strip().replace(".", " ")
    return re.sub(r"\s+", " ", s).strip().lower()


# ---------------------------------------------------------------------- chunk model


class Chunk:
    __slots__ = ("path", "cid", "volume", "book", "dist", "pars", "sectio", "art",
                 "quaestio", "ctype", "pages", "work", "division", "capitulum",
                 "latin_body", "scholion", "apparatus", "units", "paragraphs", "verses")

    def __init__(self, path):
        self.path = path
        raw = open(path, encoding="utf-8").read()
        fm = parse_frontmatter(raw)
        # Frontmatter ids are quoted (`id: "bon-brev-p5-c1"`). Strip them: an id
        # carrying literal quote characters can never match a target this tool
        # CONSTRUCTS (`bon-brev-p5-c6`), so work-relative refs silently resolved as
        # `forward` even when the chunk was already on disk.
        self.cid = (fm.get("id", "") or "").strip().strip('"').strip("'")
        self.volume = as_int(fm.get("volume"))
        self.book = as_int(fm.get("book"))
        self.dist = as_int(fm.get("distinctio"))
        self.pars = as_int(fm.get("pars"))
        self.sectio = as_int(fm.get("sectio"))
        self.art = as_int(fm.get("articulus"))
        self.quaestio = as_int(fm.get("quaestio"))
        self.ctype = (fm.get("type") or "").strip().strip('"')
        self.pages = parse_int_list(fm.get("printed_pages"))
        self.work = (fm.get("work") or "").strip().strip('"')
        self.division = as_int(fm.get("division"))
        self.capitulum = as_int(fm.get("capitulum"))
        # Ruling 116 (Vol VI Collationes in Ioannem, 2026-11-06): a capitulum chunk
        # lists the editors' collatio / annotatio numbers it holds, so `Collat. N`
        # and `annotat. N` land on a chunk. The Appendix restarts both numberings.
        self.units = {k: parse_int_list(fm.get(k)) for k in
                      ("collationes", "annotationes",
                       "appendix_collationes", "appendix_annotationes")}
        # Ruling 73 (Vol VI John commentary): a pericope chunk declares the range
        # of Quaracchi paragraph numbers it holds (`paragraphs: "58-75"`); the
        # numbering runs per chapter, so (chapter, n) names exactly one chunk.
        pm = re.match(r'^\s*"?(\d+)\s*-\s*(\d+)', str(fm.get("paragraphs") or ""))
        self.paragraphs = (int(pm.group(1)), int(pm.group(2))) if pm else None
        # Vol VII ruling 24 (Lucam): a Luke pericope chunk declares its verse range
        # (`verses: "5-17"`) under `division` = the chapter.
        vm = re.match(r'^\s*"?(\d+)\s*(?:-\s*(\d+))?', str(fm.get("verses") or ""))
        self.verses = ((int(vm.group(1)), int(vm.group(2) or vm.group(1))) if vm else None)
        if self.capitulum is None:
            cm = re.match(r"^bon-ioan-c(\d+)-", self.cid)
            if cm:
                self.capitulum = int(cm.group(1))
        body, schol, app = split_sections(raw)
        self.latin_body = body
        self.scholion = schol
        self.apparatus = app  # label -> Latin text of the entry


def parse_frontmatter(raw: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if km:
            out[km.group(1)] = km.group(2).strip()
    return out


def as_int(v):
    if v is None:
        return None
    m = re.search(r"\d+", str(v))
    return int(m.group()) if m else None


def parse_int_list(v):
    if not v:
        return []
    return [int(x) for x in re.findall(r"\d+", str(v))]


def split_sections(raw: str):
    """Latin body, Latin scholion, and the **La.** half of each apparatus entry.

    Mirrors build-content.mjs's extractLanguageBlock: a `## Latin` block terminates
    only on a sentinel heading, and `### Scholion` (which MUST be last in the block,
    per CLAUDE.md's parser gotcha) takes everything to the block's end.
    """
    sentinel = r"^## (?:Latin|English|Apparatus|Notes|Scholion)\b|^---\s*$"

    def block(name):
        m = re.search(rf"^## {name}\s*$", raw, re.M)
        if not m:
            return ""
        rest = raw[m.end():]
        stop = re.search(sentinel, rest, re.M)
        return rest[: stop.start()] if stop else rest

    latin = block("Latin")
    schol = ""
    sm = re.search(r"^### Scholion\s*$", latin, re.M)
    if sm:
        schol = latin[sm.end():]
        latin = latin[: sm.start()]

    apparatus = {}
    app_block = block("Apparatus")
    # Entries run from one `[^label]:` def — or one `**Unanchored, p. N…**` block
    # (Vol VIII ruling 68: an editorial note Quaracchi prints with no numeral and
    # no body anchor, read under the site's id `p<N>-ed`) — to the next.
    starts = [(m.start(), m.end(), m.group(1)) for m in APPARATUS_DEF_RE.finditer(app_block)]
    starts += [(m.start(), m.end(), f"p{m.group(1)}-ed")
               for m in UNANCHORED_BLOCK_RE.finditer(app_block)]
    starts.sort()
    for i, (_s, e, label) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(app_block)
        entry = app_block[e: end]
        # Keep only the Latin half. The **En.** line is display-only.
        la = re.search(r"\*\*La\.\*\*(.*?)(?=\*\*En\.\*\*|$)", entry, re.S)
        apparatus[label] = (la.group(1) if la else entry).strip()
    return latin, schol, apparatus


# ------------------------------------------------------------------ corpus indexes


def build_indexes(chunks):
    by_locus = {}          # (book, dist, pars, sectio, art, q_or_type) -> cid
    by_dist = defaultdict(list)   # (book, dist) -> [(coords, cid)]
    by_page = defaultdict(list)   # (volume, printed_page) -> [cid]
    by_id = {}

    for c in chunks:
        by_id[c.cid] = c
        if c.book and c.dist:
            tail = c.quaestio if c.quaestio else c.ctype
            coords = (c.pars, c.sectio, c.art, tail)
            by_locus[(c.book, c.dist) + coords] = c.cid
            by_dist[(c.book, c.dist)].append((coords, c.cid))
        for p in c.pages:
            by_page[(c.volume, p)].append(c.cid)
    return by_locus, by_dist, by_page, by_id


# Which volumes are translated end-to-end. A physical-page ref into an INCOMPLETE
# volume is `forward` (it will resolve itself when that work is translated), not
# `dangling` (which asserts a defect). Vol V is 10 works of which only the
# Breviloquium is under way — most of its pages legitimately have no owner yet.
# ⭐ Vol V went True when its tenth and last work closed (2026-09-19); Vol VI
# opened the same day and is one pericope in, so nearly every page 1-634 has no
# owner yet and a ref into it must read `forward`, never `dangling`.
# Vol VI is True from 2026-11-07 (body complete, pp. 3-634). Measured before flipping: ledger,
# QA report, authorities and every site data file byte-identical. The only behaviour it changes
# is resolve_page(): a `tom. VI. pag. N` with NO owning chunk is now `dangling` (QA-flagged)
# instead of `forward`; the unowned leaves are 104-106, 236-238, 533-534 (work half-titles and
# blanks) and the unchunked volume index (pp. 635+), none of which is cited today.
# Vol VII opened 2026-11-14 with bon-luc-prooem (pp. 3-7): nearly every page of it has no
# owner yet, so a ref into it reads `forward`, never `dangling` (the Vol VI 2026-09-19 shape).
# Vol VIII opened 2026-11-25 with bon-trip-c1; wired at the Opusc. I work-close gate (2026-11-26):
# nearly every page of it has no owner yet, so a ref into it reads `forward` (the Vol VII shape).
# Vol VII is True from 2026-11-26 (closed 2026-11-22, Vol VIII ruling 22), after the Vol VI-style
# before/after measure (see manual-review/vol8-triplici-via-workclose-gate.md § RULINGS APPLIED).
VOLUME_COMPLETE = {1: True, 2: True, 3: True, 4: True, 5: True, 6: True, 7: True, 8: False, 9: False}


# ------------------------------------------------------------------ ordinal parsing


def parse_ordinal_run(words, ordinals):
    """'decimo octavo' == 'octavo decimo' == 18. Returns None if not a clean run."""
    vals = [ordinals[w.lower()] for w in words if w.lower() in ordinals]
    if not vals or len(vals) != len(words):
        return None
    if len(vals) == 1:
        return vals[0]
    if len(vals) == 2:
        tens = [v for v in vals if v >= 20 or v == 10]
        units = [v for v in vals if v < 10]
        if len(tens) == 1 and len(units) == 1:
            return tens[0] + units[0]
    return None


# ---------------------------------------------------------------------- scanners
# Each scanner yields dicts; the driver stamps chunk/section/anchor and resolves.


def clause_before(text, pos, window=300, splitter=CLAUSE_SPLIT_RE):
    seg = text[max(0, pos - window): pos]
    parts = splitter.split(seg)
    return parts[-1] if parts else seg


OWN_AUTHOR_VOLUMES = {7}
ROMAN_DIST_VOLUMES = {7}


def OWN_AUTHOR_FREE(cfg):
    """The author sigla, minus Bonaventure's own (`Bonav.`) when the CITING chunk is in a
    volume listed in OWN_AUTHOR_VOLUMES (T7, ruling 37: Vol VII only). Vols I-VI keep the
    old behaviour: ~100 `Bonav.`-governed Sentences loci in the scholia/apparatus there
    read `authority` today, and re-filing them is a corpus-wide ruling, not this job's."""
    if cfg.get("_citing_volume") in OWN_AUTHOR_VOLUMES:
        return [a for a in cfg["_author_sigla"] if a != "Bonav."]
    return cfg["_author_sigla"]


def governed_by_author(text, pos, sigla, chain=False):
    cl = clause_before(text, pos, window=500 if chain else 300,
                       splitter=CHAIN_SPLIT_RE if chain else CLAUSE_SPLIT_RE)
    return next((s for s in sigla if s in cl), None)


POINT_VERSE_RE = re.compile(
    r"\.[ \t]*(\d{1,3})\b(?!\s*\.?\s*(?:Sent|q|d|a|n|c|p|pag|tom|text|lib|cap|art|dist|nota)\b)")


# D4 (rulings 94 / 103 / 113 / 144 / 147; resolver session 2026-11-07): a numbered book
# cited under its unnumbered form (`Reg*`, `Cor*`, `Petr*`, `Mach*`, `Tim*`, `Par*`,
# `Thess*`, `Esdr*`) while the TEXT states the numeral. REFINE ONLY: the numeral picks
# `<n><Group>` for the record that was already emitted; no record is added or removed.
#   body:      `primae ad Corinthios secundo`, `tertii Regum quarto`, `secundae ad Timotheum`
#   apparatus: `1. Cor. 4, 7` (Vols I-IV print the arabic digit), `I. ad Tim. 2, 6`, `[I: Cor.`
BODY_BOOK_NUMERAL = {
    "prima": 1, "primae": 1, "primi": 1,
    "secunda": 2, "secundae": 2, "secundi": 2,
    "tertia": 3, "tertiae": 3, "tertii": 3,
    "quarta": 4, "quartae": 4, "quarti": 4,
    # accusative / ablative (`Epistolam secundam ad Corinthios`, `primo Regum decimo`)
    "primam": 1, "primo": 1, "secundam": 2, "secundo": 2,
    "tertiam": 3, "tertio": 3, "quartam": 4, "quarto": 4,
}
BODY_BOOK_NUMERAL_RE = re.compile(
    r"(?<![A-Za-z\u00c0-\u00ff])(" + "|".join(sorted(BODY_BOOK_NUMERAL, key=len, reverse=True)) + r")\s+$",
    re.IGNORECASE)
# Apparatus numeral: roman or one arabic digit, before the book name, optionally via `ad`.
# The arabic digit is refused after a locus marker (`a. 1. Cor.` would be article 1).
APP_BOOK_NUMERAL_RE = re.compile(
    r"(?<![A-Za-z0-9\u00c0-\u00ff])(?<!\b[adqnpc]\. )(?<!pag\. )(?<!art\. )(?<!dist\. )(?<!dub\. )"
    r"([IVX]{1,3}|[1-4])[.:]?[ \t]+(?:Epist\.[ \t]+)?(?:ad[ \t]+)?$")


def numbered_book_key(star_key, n, meta):
    """`Cor*` + 2 -> `2Cor`, only when that numbered book exists in the table."""
    k = f"{n}{star_key[:-1]}"
    return k if k in meta else star_key


def body_numeral_before(text, pos):
    m = BODY_BOOK_NUMERAL_RE.search(text[max(0, pos - 14): pos])
    return BODY_BOOK_NUMERAL[m.group(1).lower()] if m else None


def apparatus_numeral_before(text, pos):
    m = APP_BOOK_NUMERAL_RE.search(text[max(0, pos - 20): pos])
    if not m:
        return body_numeral_before(text, pos)  # `tertii Reg. 3, 12` inside a note
    v = m.group(1)
    return int(v) if v.isdigit() else ROMAN.get(v)


def scan_scripture_apparatus(text, cfg):
    """Form A/C: `Rom. 1, 20` · `Ps. 61, 12` · `I. Cor. 15, 54` · `Gen. 1` (chapter only)."""
    abbrev_map, meta = cfg["_abbrev_map"], cfg["_meta"]
    pat = re.compile(
        r"(?<![A-Za-zÀ-ÿ])((?:[IVX]{1,3}\.?\s+)?[A-Z][A-Za-z]{1,11}\.?)"
        r"\s*(\d{1,3})\s*(?:,\s*(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?)?"
    )
    for m in pat.finditer(text):
        key = abbrev_map.get(normalize_abbrev(m.group(1)))
        if not key:
            continue
        # T1 (ruling 37): a book name at the end of one paragraph + the next paragraph's
        # number (`Vasthi et Esther.` / `98. (Vers. 53.)`) is not a citation.
        if re.search(r"\n[ \t]*\n", m.group(0)):
            continue
        # `in Ioan.` = Augustine's tractates on John, not the gospel (INDEX-PLAN #4).
        pre = text[max(0, m.start() - 6): m.start()].lower()
        if pre.endswith("in ") or pre.endswith("super "):
            continue
        if key == "Rom" and re.search(r"\bBrev(?:iar)?\.\s+$", text[max(0, m.start() - 12): m.start()]):
            continue                         # `Breviar. Roman. 3. Noct.` is the Roman Breviary, not Romans 3
        if key.endswith("*"):
            n = apparatus_numeral_before(text, m.start())
            if n:
                key = numbered_book_key(key, n, meta)
        chap, verse = int(m.group(2)), (int(m.group(3)) if m.group(3) else None)
        raw, vend = m.group(0), (int(m.group(4)) if m.group(4) else None)
        if key == "Iudae" and chap > 1:      # `Iud. 13, 18`: Jude has one chapter, so Judges is meant
            key = "Iudic"
        if verse is None and "\n" not in raw:
            # W41 (ruling 147): the point-for-comma misprint `Ps. 10. 7.` — `Book C. V.`
            # was filed chapter-level. Read the verse only when nothing that makes the
            # second number another coordinate (`Sent.`, `q.`, `n.` …) follows it, and
            # never across a paragraph break (`…et Iacob.` + reply numerals `1. 2.`).
            pm = POINT_VERSE_RE.match(text, m.end())
            if pm and key == "Ps":           # `Psalm. 104. 105. et 135`: a list of whole Psalms, not Ps 104:105
                more = re.match(r"\.?\s*(?:et\s+)?(\d{1,3})\b(?!\s*,)", text[pm.end():])
                if more and chap < int(pm.group(1)) < int(more.group(1)):
                    pm = None
            if pm:
                verse, raw = int(pm.group(1)), raw + pm.group(0)
        # Abbreviations that collide with a non-scripture sense are admitted only in
        # their fully specified `C, V` form — see `require_verse` in scripture-books.json.
        if verse is None and meta[key].get("require_verse"):
            continue
        yield {
            "cls": "scripture",
            "sub": "apparatus-explicit",
            "book": key,
            "chapter": chap,
            "verse": verse,
            "verse_end": vend,
            "raw": raw,
            "pos": m.start(),
            "conf": "A" if verse else "C",
            "over_chapters": chap > meta[key].get("chapters", 999),
        }


BOOK_UNNAMED_RE = re.compile(
    r"(?<![A-Za-z\u00c0-\u00ff])Libr\.\s*[IVX]{1,3}\.\s*\d{1,3}\s*,\s*\d{1,3}")


def scan_scripture_book_unnamed(text, cfg):
    """`Libr. II. 3, 1.` \u2014 a note that gives the BOOK NUMBER only, the book's NAME
    standing in the body (`dicitur in libro Machabaeorum`). Three are attested, all in
    the Collationes de septem donis, and the genre will keep producing them: a
    reportatio names its book aloud and the editor does not repeat it.

    It emits an UNRESOLVABLE record on purpose, as a barrier. Without it the citation
    is invisible to every scanner, and a following `ibid.` in the same note walks past
    it to the PREVIOUS note's verse and binds to the wrong BOOK \u2014 silently. Found at
    bon-don-c3 p. 472 n. 4, whose `ibid. 4, 23` (II Maccabees) was resolving to
    IV Kings 4:1, inherited from p. 472 n. 2. A wrong anchor is worse than none.

    `Libr. I. Reg. 12, 23` does NOT match: the book is named there, and the ordinary
    scripture scanner owns it.
    """
    for m in BOOK_UNNAMED_RE.finditer(text):
        yield {"cls": "scripture", "sub": "book-unnamed",
               "raw": m.group(0), "pos": m.start(), "conf": ""}


# D5 (rulings 103 / 113 / 147; resolver session 2026-11-07): body ordinals that emitted no
# record. (1) `<book form> ultimo / penultimo` (offset from the table's last chapter);
# (2) the NOMINATIVE evangelist, `narrat Matthaeus vigesimo octavo`, `Lucas undecimo[^3]`.
LAST_CHAPTER = {"ultimo": 0, "ultimum": 0, "penultimo": 1}
LAST_CHAPTER_RE = "ultimo|ultimum|penultimo"
EVANGELIST_NOM = {"Matthaeus": "Matth", "Marcus": "Marc", "Lucas": "Luc", "Ioannes": "Ioan"}
# One speech verb may stand between the name and the ordinal (`Lucas dicat vigesimo quarto`).
EVANGELIST_VERB = "dicit|dicat|ait|narrat|dixit|inquit|scribit|loquitur|refert|testatur|ponit"


def scan_scripture_evangelist(text, cfg):
    """Form B for the nominative evangelist. Unlike the genitive forms these are also
    ordinary names and adverbs (`Ioannes primo credidit` = the Baptist first believed;
    `beatus Ioannes decimo quarto Apocalypsis` names the book after the ordinal), so the
    ordinal is read as a chapter only when it is CLOSED like a citation: followed by a
    note anchor `[^…]`, or by `: . , ; )`, or by the end of the text. A bare `Ioannes
    duodecimo vocat` is therefore left unrecorded (precision over recall)."""
    meta, ordinals = cfg["_meta"], cfg["ordinals"]
    ow = "|".join(sorted(ordinals, key=len, reverse=True))
    pat = re.compile(
        rf"(?<![A-Za-zÀ-ÿ])({'|'.join(EVANGELIST_NOM)})(?:\s*,)?\s+(?:(?:{EVANGELIST_VERB})\s+)?"
        rf"((?:{ow})(?:\s+(?:{ow}))?|{LAST_CHAPTER_RE})(?![A-Za-zÀ-ÿ])(?=\s*(?:\[\^|[:.,;)]|$))")
    for m in pat.finditer(text):
        key = EVANGELIST_NOM[m.group(1)]
        tok = m.group(2).lower()
        if tok in LAST_CHAPTER:
            chap = meta[key]["chapters"] - LAST_CHAPTER[tok]
        else:
            chap = parse_ordinal_run(m.group(2).split(), ordinals)
            if chap is None:
                continue
        yield {
            "_d5": True,
            "cls": "scripture", "sub": "body-ordinal", "book": key, "chapter": chap,
            "verse": None, "verse_end": None, "raw": m.group(0), "pos": m.start(),
            "conf": "C", "over_chapters": chap > meta[key].get("chapters", 999),
        }


# Vol IX ruling 19 (Wilson, 2026-12-22): the body names ONLY THE BOOK and the note opens with
# chapter and verse (`dicitur in Ecclesiastico[^3]` + `Cap. 21, 2.`). Neither half is a citation
# alone, so no scanner saw it. The join is made only when the book's name is the LAST thing
# before the note's marker (one speech verb may stand between): then nothing else can own
# the note. Anything looser (a verse, `ibi`, `supra`, an author) is left unrecorded.
# The nominatives and ablatives a body uses when it gives no chapter; genitives come from
# `body_forms` in scripture-books.json.
BOOK_ONLY_FORMS = {
    "Gen": "Genesi Geneseos", "Exod": "Exodus Exodo", "Lev": "Leviticus Levitico",
    "Num": "Numeri Numeris", "Deut": "Deuteronomio", "Ios": "", "Iudic": "Iudicibus",
    "Tob": "Tobias Tobia", "Prov": "Proverbiis", "Cant": "Cantico Cantici",
    "Eccli": "Ecclesiasticus Ecclesiastico", "Isai": "Isaias Isaia", "Ierem": "Ieremias Ieremia",
    "Thren": "Threnis", "Ezech": "Ezechiel Ezechiele", "Dan": "Daniel Daniele",
    "Abd": "Abdias Abdia", "Ionas": "Ionas Iona", "Mich": "Michaeas Michaea",
    "Soph": "Sophonias Sophonia", "Agg": "Aggaeus Aggaeo", "Zach": "Zacharias Zacharia",
    "Malach": "Malachias Malachia", "Matth": "Matthaeus Matthaeo", "Marc": "Marcus Marco",
    "Luc": "Lucas Luca", "Ioan": "Ioannes Ioanne", "Act": "Actibus", "Iac": "Iacobus Iacobo",
}
# Accusatives: `per Isaiam` cites the book, `in / super Isaiam` is a commentary on it.
BOOK_ONLY_ACC = {
    "Gen": "Genesim", "Exod": "Exodum", "Lev": "Leviticum", "Num": "Numeros",
    "Deut": "Deuteronomium", "Tob": "Tobiam", "Prov": "Proverbia", "Eccle": "Ecclesiasten",
    "Cant": "Canticum Cantica", "Eccli": "Ecclesiasticum", "Isai": "Isaiam", "Ierem": "Ieremiam",
    "Ezech": "Ezechielem", "Dan": "Danielem", "Ioel": "Ioelem", "Mich": "Michaeam",
    "Zach": "Zachariam", "Malach": "Malachiam", "Matth": "Matthaeum", "Marc": "Marcum",
    "Luc": "Lucam", "Ioan": "Ioannem", "Act": "Actus", "Iac": "Iacobum", "Apoc": "Apocalypsim",
}
BOOK_ONLY_SPEAKER = {"Petrus": "Petr*", "Esdras": "Esdr*"}   # `Petrus[^4]: ...` + `Epist. I. c. 4, 13.`
BOOK_ONLY_AD = {"Rom", "Cor*", "Gal", "Eph", "Phil", "Col", "Thess*", "Tim*", "Tit", "Philem", "Hebr"}
# The marker stands on the wrong word: note 54 (`Cap. 1, 5. 6.`) is Wisdom 1:5, quoted just before.
BOOK_ONLY_REFUSED = {("bon-sent-I-d2-littera", "54")}
BOOK_ONLY_NOTE_RE = re.compile(
    r"\s*(?:(?P<kind>Libr|Epist)\.\s*(?P<n>I{1,3}|IV)\.\s*(?:c\.\s*)?|Cap\.\s*)"
    r"(?P<c>\d{1,3})\s*,\s*(?P<v>\d{1,3})(?:\s*[-\u2013]\s*(?P<ve>\d{1,3}))?(?!\d)")
BOOK_ONLY_NUM_RE = re.compile(
    r"(?<![A-Za-z\u00c0-\u00ff])(" + "|".join(sorted(BODY_BOOK_NUMERAL, key=len, reverse=True))
    + r")\s+(?:(?:libro|libri|librum|Epistola|Epistolae|Epistolam|Canonica|Canonicae)\s+)?(?:ad\s+)?$", re.IGNORECASE)
BOOK_ONLY_LIBER_NUM_RE = re.compile(
    r"\blib(?:ro|ri|rum)\s+(" + "|".join(sorted(BODY_BOOK_NUMERAL, key=len, reverse=True)) + r")\s+$",
    re.IGNORECASE)


def book_only_forms(cfg):
    if "_book_only" not in cfg:
        nom = {f: k for f, k in cfg["_body_map"].items() if k not in ("Ps", "Iudae")}
        nom.update({f: k for k, fs in BOOK_ONLY_FORMS.items() for f in fs.split()})
        nom.update(BOOK_ONLY_SPEAKER)
        acc = {f: k for k, fs in BOOK_ONLY_ACC.items() for f in fs.split()}
        alt = "|".join(map(re.escape, sorted({**nom, **acc, "Sapientia": 1}, key=len, reverse=True)))
        cfg["_book_only"] = (nom, acc, re.compile(
            rf"(?<![A-Za-z\u00c0-\u00ff])({alt})(?:\s+Apostolorum)?[*,:]*"
            rf"(?:\s+(?:{EVANGELIST_VERB}|dicens|dicentem))?[*,:]*\s*$"))
    return cfg["_book_only"]


def scan_book_only_note(label, note, body, cfg):
    """One record for the note `label`, or None. `body` is the text holding its marker."""
    m = BOOK_ONLY_NOTE_RE.match(note)
    at = body.find(f"[^{label}]") if m else -1
    if at < 0:
        return None
    nom, acc, tail = book_only_forms(cfg)
    before = re.sub(r"\s*<!--.*?-->\s*", " ", body[max(0, at - 260): at]).split("\n\n")[-1]
    b = tail.search(before)
    if not b:
        return None
    form, pre = b.group(1), before[: b.start()].replace("*", "")
    meta = cfg["_meta"]
    if re.search(r"\bsuper\s+(?:(?!ill|loc|verb)\w+\s+){0,4}$", pre):
        return None  # `Hieronymus super Epistolam ad Ephesios`: a commentary
    if form == "Sapientia":  # `in Sapientia` is the book; `clamat Sapientia` is a speaker
        if not re.search(r"\b(?:in|libro)\s+$", pre):
            return None
        key = "Sap"
    elif form in acc:
        if re.search(r"\bin\s+$", pre):
            return None
        key = acc[form]
    else:
        key = nom[form]
    if key in BOOK_ONLY_AD and not re.search(r"\bad\s+$", pre):
        return None
    nm = BOOK_ONLY_NUM_RE.search(pre) or BOOK_ONLY_LIBER_NUM_RE.search(pre)
    num = BODY_BOOK_NUMERAL[nm.group(1).lower()] if nm else None
    if form in BOOK_ONLY_SPEAKER and not m.group("kind"):
        return None  # a speaker's bare name (Petrus may be the Lombard): only with `Epist. I.` / `Libr. II.`
    if m.group("kind"):
        if num and num != ROMAN[m.group("n")]:
            return None
        num = ROMAN[m.group("n")]
        if not (key.endswith("*") or (key == "Ioan" and m.group("kind") == "Epist")):
            return None
    if key == "Ioan" and (m.group("kind") or re.search(
            r"(?i)\b(?:prima|secunda|terti)(?:|a|e|m|ae|am)\s+$", pre) or re.search(
            r"Canonic|Epistol|Apocalyps", pre[-40:])):
        key = f"{num}Ioan"  # John's letters: only with their number
        if key not in meta:
            return None
    elif key.endswith("*") and num:
        key = numbered_book_key(key, num, meta)
    chap = int(m.group("c"))
    if chap > meta[key].get("chapters", 999):
        return None
    # `_d5`: like the other body joins, never the antecedent of a BARE `ibid.` / `loc. cit.`
    # (measured here: 28 such binds, all but a few of them a Father's or Gratian's `ibid.`).
    return {"_d5": True, "cls": "scripture", "sub": "body-book-note", "book": key, "chapter": chap,
            "verse": int(m.group("v")), "verse_end": int(m.group("ve")) if m.group("ve") else None,
            "raw": m.group(0).strip(), "pos": m.end() - len(m.group(0).lstrip()), "conf": "B"}


IOAN_EPISTLE = {"primae": "1Ioan", "secundae": "2Ioan", "tertiae": "3Ioan"}
IOAN_EPISTLE_RE = re.compile(r"(?<![A-Za-zÀ-ÿ])(primae|secundae|tertiae)\s+$", re.IGNORECASE)


def scan_scripture_body(text, cfg):
    """Form B: `Ioannis decimo octavo` — ordinal chapter, verse supplied by the note."""
    body_map, meta, ordinals = cfg["_body_map"], cfg["_meta"], cfg["ordinals"]
    if not body_map:
        return
    forms = sorted(body_map, key=len, reverse=True)
    ow = "|".join(sorted(ordinals, key=len, reverse=True))
    # Two guards, both earned on the pilot sample:
    #  (1) a trailing letter-boundary — without it `actuum secundorum` ("of second
    #      acts") matched as `Actuum secundo` = Acts 2, because `secundo` is a prefix
    #      of `secundorum`;
    #  (2) CASE-SENSITIVE book forms. Several body forms are homographs of ordinary
    #      Latin nouns (`actuum`, `sapientiae`, `iob`), and Bonaventure sets a book
    #      name capitalised. Matching case-insensitively turns every such noun into a
    #      scripture citation.
    pat = re.compile(
        rf"(?<![A-Za-zÀ-ÿ])(?:ad\s+)?({'|'.join(map(re.escape, forms))}),?\s+"
        rf"((?:{ow})(?:(?:\s+|\s*<!-- page \d+ -->\s*)(?:{ow}))?|{LAST_CHAPTER_RE})(?![A-Za-zÀ-ÿ])",
        re.IGNORECASE,
    )
    # a page mark can fall inside the ordinal: `Ecclesiastici quadragesimo <!-- page 37 --> secundo`
    for m in pat.finditer(text):
        if not m.group(1)[0].isupper():
            continue
        if m.group(1).startswith("Genes") and text[: m.start()].endswith("super "):
            continue                         # `Augustinus super Genesis undecimo`: his eleventh book, not Gen 11
        key = body_map.get(m.group(1)) or body_map.get(m.group(1).capitalize())
        if not key:
            continue
        chap = parse_ordinal_run(re.sub(r"<!--.*?-->", " ", m.group(2)).split(), ordinals)
        last = m.group(2).lower() in LAST_CHAPTER
        if chap is None and not last:
            continue
        # D2 (rulings 94 / 147): `primae Ioannis secundo` is the FIRST EPISTLE, not the
        # Gospel — the epistle numeral stands before the book form and was dropped.
        if key == "Ioan":
            em = IOAN_EPISTLE_RE.search(text[max(0, m.start() - 12): m.start()])
            if em:
                key = IOAN_EPISTLE[em.group(1).lower()]
        elif key.endswith("*"):
            n = body_numeral_before(text, m.start())
            if n:
                key = numbered_book_key(key, n, meta)
        if last:
            # D5: `ultimo` = the book's last chapter, `penultimo` the one before it, from the
            # table's chapter count. An unnumbered `Regum ultimo` has no knowable last chapter
            # (Reg* is not one book): no record, never a guess.
            if key.endswith("*") or not meta[key].get("chapters"):
                continue
            chap = meta[key]["chapters"] - LAST_CHAPTER[m.group(2).lower()]
        yield {
            "_d5": last,
            "cls": "scripture",
            "sub": "body-ordinal",
            "book": key,
            "chapter": chap,
            "verse": None,
            "verse_end": None,
            "raw": re.sub(r"\s*<!--.*?-->\s*", " ", m.group(0)),
            "pos": m.start(),
            "conf": "C",  # upgraded to B if an anchored `Vers. N` joins it
            "over_chapters": chap > meta[key].get("chapters", 999),
        }


LOCUS_TAIL = (
    r"(?:\s*p\.\s*(?P<pars>[IVX]+|\d+)\.?)?"
    r"(?:\s*sect\.\s*(?P<sectio>[IVX]+|\d+)\.?)?"
    r"(?:\s*a\.\s*(?P<art>\d+)\.?)?"
    r"(?:\s*(?P<qkind>q|dub|quaest|dubium)\.?\s*(?P<q>\d+)\.?)?"
)


def scan_sentences(text, cfg):
    """`II. Sent. d. 38. a. 1. q. 2` — logical cross-book locus (or an authority's)."""
    pat = re.compile(
        # T13 (ruling 37): the distinction may be ROMAN (`III. Sent. d. XIII`).
        rf"(?:(?P<bk>{ROMAN_RE})\.?\s*)?Sent\.\s*(?:lit\.\s*Magistri,?\s*)?d\.\s*(?P<dist>\d+|[IVXL]{{1,5}}(?![A-Za-z]))\.?{LOCUS_TAIL}"
    )
    for m in pat.finditer(text):
        # T7 (ruling 37): `S. Bonav.` is the work's OWN author, not a foreign authority — the
        # guard runs without the `Bonav.` siglum (as scan_lucam does), so `S. Bonav., IV. Sent.
        # d. 4. …` is Bonaventure's own Sentences, not an excluded authority.
        author = governed_by_author(text, m.start(), OWN_AUTHOR_FREE(cfg))
        d = m.groupdict()
        # T13 scope: a ROMAN distinction (and the `lit. Magistri,` form) is accepted in Vol VII only. In Vols I-VI it would
        # add ~70 records (and 1 new QA flag) and re-bind some `ibid.` chains — deferred.
        if ((not d["dist"].isdigit() or "lit. Magistri" in m.group(0))
                and cfg.get("_citing_volume") not in ROMAN_DIST_VOLUMES):
            continue
        yield {
            "cls": "authority" if author else "crossref",
            "sub": "logical" if not author else f"authority:{author}",
            "book": ROMAN.get(d["bk"]) if d["bk"] else None,
            "dist": (int(d["dist"]) if d["dist"].isdigit() else roman_value(d["dist"])),
            "pars": roman_or_int(d["pars"]),
            "sectio": roman_or_int(d["sectio"]),
            "art": as_int(d["art"]),
            "q": as_int(d["q"]),
            "qkind": (d["qkind"] or "").rstrip("."),
            "raw": m.group(0).strip(),
            "pos": m.start(),
        }


SENT_LOCUS_RE = re.compile(
    rf"(?:(?P<bk>{ROMAN_RE})\.?\s*)?Sent\.\s*d\.\s*(?P<dist>\d+)\.?{LOCUS_TAIL}"
)
# Same shape, but introduced by a relative marker, so it carries NO book of its own
# (`bk` is absent -> the citing chunk's book is used).
REL_LOCUS_RE = re.compile(
    rf"\b(?:supra|infra)\.?\s*d\.\s*(?P<dist>\d+)\.?{LOCUS_TAIL}"
)


def last_locus_before(text, pos):
    """The most recent full `N. Sent. d. N …` locus before `pos`, or None.

    `ibid.` and a book-less `d. N` inherit from it. Without this a Vol V chunk's
    `ibid. d. 9. a. 1. q. 1` has no book to fall back on (work chunks carry no
    `book:` frontmatter) and every one reads as unresolvable.
    """
    # A locus inside a CLOSED parenthesis is an aside, not the chain's governor:
    #   `Cfr. de his II. Sent., in quo d. 17 …; d. 16. per totam (cfr. I. Sent. d. 3.
    #    p. II. a. 1. q. 1.), …; d. 25. p. I. …`
    # Here `d. 25` continues Book II; letting the parenthetical `I. Sent.` win moved
    # it to Book I. Skip any candidate whose parenthesis has already closed.
    spans = []
    depth, start = 0, None
    for i, ch in enumerate(text[:pos]):
        if ch == "(":
            if depth == 0:
                start = i
            depth += 1
        elif ch == ")" and depth:
            depth -= 1
            if depth == 0 and start is not None:
                spans.append((start, i))

    def parenthetical(q):
        return any(a < q < b for a, b in spans)

    # Inheritance follows the nearest preceding locus of ANY form. A `supra`/`infra
    # d. N` states the citing chunk's own book (bk=None -> falls back to it), and a
    # chain hanging off one — `explicat infra d. 45. a. 2. q. 1.; cfr. etiam d. 22.
    # …; d. 27. …` — must not reach past it to some far-earlier `III. Sent.`.
    last, last_is_rel = None, False
    for rx, is_rel in ((SENT_LOCUS_RE, False), (REL_LOCUS_RE, True)):
        for m in rx.finditer(text, 0, pos):
            if parenthetical(m.start()):
                continue
            if last is None or m.start() > last.start():
                last, last_is_rel = m, is_rel
    if not last:
        return None
    d = last.groupdict()
    d.setdefault("bk", None)
    d["_pos"] = last.start()
    d["_rel"] = last_is_rel
    return d


def author_between(text, start, end, sigla):
    """The author siglum (if any) named BETWEEN the inherited locus and this one.

    This is the discriminator for a citation chain that changes hands mid-note.
    `— B. Albert., hic a. 1. et d. 46. a. 11.` names a new author after the previous
    locus, so the continuation is Albert's. By contrast `Aristot., II Topic. c. 3 …,
    idem recurrit infra d. 8 … et d. 37 …` names its author BEFORE the locus the
    chain hangs off, so the continuation is still Bonaventure's own — the editors
    say *supra*/*infra* only of his work, never of another doctor's.
    """
    seg = text[start:end]
    hits = [(seg.rfind(s), s) for s in sigla if s in seg]
    hits = [h for h in hits if h[0] >= 0]
    return max(hits)[1] if hits else None


def scan_chain_continuation(text, cfg):
    """`Vide II. Sent. d. 2. p. II. a. 1. q. 1; d. 14. p. I. a. 1. q. 1.` — a chain
    that states `Sent.` ONCE and then lists further distinctions bare.

    Without this the second and later loci of every such chain are dropped: in the
    note above, two of three references were invisible to the ledger.
    """
    pat = re.compile(rf"(?<![.\w])d\.\s*(?P<dist>\d+)\.?{LOCUS_TAIL}")
    for m in pat.finditer(text):
        pre = text[max(0, m.start() - 14): m.start()]
        # Already owned by scan_sentences (`Sent. d. N`) or scan_relative
        # (`supra|infra|ibid d. N`).
        if re.search(r"Sent\.\s*$|(?:supra|infra|ibid)\.?\s*$", pre, re.I):
            continue
        prev = last_locus_before(text, m.start())
        if not prev:
            continue  # no governing book anywhere before it — never guess one
        # Governance is checked at the continuation's OWN position first: a chain can
        # start a new author mid-note (`— B. Albert., hic a. 1. et d. 46. a. 11.`),
        # where the inherited locus belongs to Bonaventure but the continuation does
        # not. Fall back to the inherited locus's governance.
        #
        # EXCEPT when the chain hangs off a `supra`/`infra` locus. The editors say
        # *supra*/*infra* only of Bonaventure's OWN work, never of another doctor's,
        # so such a chain is self-referential no matter which siglum stands nearby.
        # Without this, `Aristot., II Topic. c. 3 …, idem recurrit infra d. 8 … et
        # d. 37 …` and `S. Bonav. … in sensu S. Thom. ipse explicat infra d. 45 …;
        # d. 35. q. 2.` both lost real self-references to the authority class.
        author = author_between(text, prev["_pos"], m.start(), cfg["_author_sigla"])
        if author is None and not prev.get("_rel"):
            author = governed_by_author(text, prev["_pos"], cfg["_author_sigla"], chain=True)
        d = m.groupdict()
        yield {
            "cls": "authority" if author else "crossref",
            "sub": f"authority:{author}" if author else "chain-continuation",
            "book": ROMAN.get(prev["bk"]) if prev["bk"] else None,
            "dist": int(d["dist"]),
            "pars": roman_or_int(d["pars"]), "sectio": roman_or_int(d["sectio"]),
            "art": as_int(d["art"]), "q": as_int(d["q"]),
            "qkind": (d["qkind"] or "").rstrip("."),
            "raw": m.group(0).strip(), "pos": m.start(),
        }


# Ruling 57 (C1): the coordinates printed after a lower-case `ibid.` — `ibid. 41, 3`,
# `ibid. 1, 20-22`, `ibid. v. 11`, `ibid v. 22` (point dropped). Matched from just
# after the four letters `ibid`, so `ibidem` never qualifies. A bare number
# (`ibid. 54.`) is NOT matched: it may be a chapter or a verse, and guessing which
# is exactly what this ledger refuses to do — those stay with the bare-`ibid.` rule.
IBID_COORD_RE = re.compile(
    r"\.?\s*(?:v\.\s*(?P<v>\d{1,3})(?:\s*[-–]\s*(?P<vend>\d{1,3}))?"
    r"|(?P<c>\d{1,3})\s*,\s*(?P<cv>\d{1,3})(?:\s*[-–]\s*(?P<cvend>\d{1,3}))?)(?!\d)")


IBID_Q_RE = re.compile(r"\.?\s*(?:a\.\s*(?P<a>\d{1,2})\.?\s*)?q\.\s*(?P<q>\d{1,2})(?!\d)")


def scan_relative(text, cfg):
    """`supra d. 12` · `infra d. 43` · `ibid. d. 14` — same-book relative locus."""
    pat = re.compile(
        rf"\b(?P<rel>supra|infra|ibid|loc\. cit)\.?\s*(?:d\.\s*(?P<dist>\d+)\.?{LOCUS_TAIL})?"
    )
    for m in pat.finditer(text):
        d = m.groupdict()
        if not d["dist"]:
            if not d["rel"].lower().startswith(("loc", "ibid")):
                continue
            # `ibid. pag. 321, nota 4` inherits a TOME, not a locus — the page
            # scanner owns it. Emitting a locus record here duplicated the
            # preceding citation and pointed it at the wrong thing.
            if re.match(r"\.?\s*(?:pag|tom)\.", text[m.end(): m.end() + 8]):
                continue
            # Ruling 57 (C1): `ibid. 41, 3` / `ibid. v. 11` prints its OWN coordinates.
            # It is a scripture anaphor whose BOOK (and, for `v. N`, chapter) is
            # inherited and whose C:V is its own — never a Sentences inheritance, and
            # never a copy of the antecedent's verse. Resolved in resolve_anaphora().
            cm = (IBID_COORD_RE.match(text, m.start("rel") + 4)
                  if d["rel"] == "ibid" else None)
            if cm:
                yield {"cls": "crossref", "sub": "relative-bare", "dist": None,
                       "raw": text[m.start(): cm.end()].strip(), "pos": m.start(),
                       "rel": d["rel"], "ibid_coords": {
                           "chapter": as_int(cm.group("c")),
                           "verse": as_int(cm.group("v") or cm.group("cv")),
                           "verse_end": as_int(cm.group("vend") or cm.group("cvend")),
                           "kind": "v" if cm.group("v") else "cv"}}
                continue
            prev = (last_locus_before(text, m.start())
                    if d["rel"].lower().startswith("ibid") else None)
            if not prev:
                # Nothing to inherit — genuinely unresolvable, and recorded as such.
                # Vol VIII ruling 344 (the Opusc. X Gate B, the own-source barrier): in Vol VIII a
                # bare `loc. cit.` / `ibid.` directly preceded by an author siglum with comma
                # (`August., loc. cit.`, `Richard. a S. Vict., loc. cit.`) or by `Hoc`, or directly
                # followed by `c. N` / `n. N` (a work's chapter or number, never a verse), names
                # its OWN non-scripture source: it stays `unresolvable` and the walk never binds it
                # to the previous note's verse. Work-word anaphors (`ibid. II. homil. 25`,
                # `Cfr. ibid. enarrat. 2`) are not caught: J-37.
                own = (cfg.get("_citing_volume") == 8 and bool(
                    re.search(r"(?:\b[A-Z][a-z]+\.,|\bHoc)\s*$", text[max(0, m.start() - 14): m.start()])
                    or re.match(r"\.?\s*(?:c|n)\.\s*\d", text[m.end(): m.end() + 10])))
                yield {"cls": "crossref", "sub": "relative-bare", "dist": None,
                       "raw": m.group(0).strip(), "pos": m.start(), "rel": d["rel"],
                       "own_source": own}
                continue
            # `ibid.` inherits the GOVERNANCE of the locus it inherits from, not just
            # its coordinates: `Richard. a Med. … II. Sent. d. 23 …; ibid. d. 24. a. 3.
            # q. 5` is still Richard's numbering, not Bonaventure's.
            inherited_author = governed_by_author(text, prev["_pos"], cfg["_author_sigla"], chain=True)
            art, q, qkind = as_int(prev["art"]), as_int(prev["q"]), (prev["qkind"] or "").rstrip(".")
            raw_end = m.end()
            # W37 (ruling 147): `ibid. q. 2` / `ibid. a. 2. q. 1` prints its OWN article
            # and question; only the distinctio (and pars) are inherited. Without this the
            # record kept the antecedent's question (p. 610 n. 1 → II-d27-a2-q1 for q. 2).
            qm = IBID_Q_RE.match(text, m.start("rel") + 4) if d["rel"] == "ibid" else None
            # Only where the antecedent is the locus IMMEDIATELY before, in the same
            # chain (`II. Sent. d. 27. a. 2. q. 1. ad 3; ibid. q. 2`): no parenthesis or
            # dash between, the antecedent itself naming a question. A far-off antecedent
            # is the anaphora problem (D1), not this one, and is left as it was.
            gap = text[prev["_pos"]: m.start()]
            if qm and (prev["q"] is None or len(gap) > 60 or re.search(r"[()—]", gap)):
                qm = None
            if qm:
                if qm.group("a"):
                    art = int(qm.group("a"))
                q, qkind, raw_end = int(qm.group("q")), "q", qm.end()
            yield {
                "cls": "authority" if inherited_author else "crossref",
                "sub": f"authority:{inherited_author}" if inherited_author else "relative-inherited",
                "rel": d["rel"],
                "book": ROMAN.get(prev["bk"]) if prev["bk"] else None,
                "dist": int(prev["dist"]),
                "pars": roman_or_int(prev["pars"]), "sectio": roman_or_int(prev["sectio"]),
                "art": art, "q": q,
                "qkind": qkind,
                "raw": text[m.start(): raw_end].strip(), "pos": m.start(),
            }
            continue
        # `supra`/`infra` are intra-WORK relative — they always mean the citing
        # chunk's own book and must NOT inherit a book from a preceding citation.
        # (`infra d. 17. p. I. q. 4` in a Book I chunk, standing after a `III. Sent.`
        # reference, means Book I d. 17 — inheriting `III` made it read as dangling.)
        # `ibid. d. N` is the opposite: it explicitly points back at the last-named
        # book, which a Vol V work chunk has no `book:` of its own to supply.
        prev = last_locus_before(text, m.start()) if d["rel"].startswith("ibid") else None
        author = (governed_by_author(text, prev["_pos"], cfg["_author_sigla"], chain=True)
                  if prev else None)
        yield {
            "cls": "authority" if author else "crossref",
            "sub": f"authority:{author}" if author else "relative",
            "rel": d["rel"],
            "book": ROMAN.get(prev["bk"]) if prev and prev["bk"] else None,
            "dist": int(d["dist"]),
            "pars": roman_or_int(d["pars"]), "sectio": roman_or_int(d["sectio"]),
            "art": as_int(d["art"]), "q": as_int(d["q"]),
            "qkind": (d["qkind"] or "").rstrip("."),
            "raw": m.group(0).strip(), "pos": m.start(),
        }


def scan_page(text, cfg):
    """`supra pag. 120, nota 11` · `tom. III. pag. 773, nota 5` — physical-page locus."""
    pat = re.compile(
        # `tom\.?` — Quaracchi occasionally drops the abbreviating point (`bon-hex-c5`
        # p. 355 n. 1 `tom IV. pag. 107`); without it the tome was lost and the page
        # resolved into the CITING volume (mysterio Trinitatis work-close gate).
        rf"(?:\btom\.?\s+(?P<tom>{ROMAN_RE})\.?\s*)?"
        rf"(?:(?P<rel>supra|infra)\s+)?(?P<ibid>[Ii]bid\.?\s+)?pag\.\s*(?P<page>\d{{1,4}})"
        r"(?:\s*,\s*(?:in\s+)?nota\s*(?P<nota>\d+))?"
    )
    # `(?![IVX])`: without it ROMAN_RE's first alternative takes the `I` of `IV`/`IX`
    # and stops, so `tom. IV. … pag. 103` inherited tome I (work-close gate, 2026-09-15).
    tom_lookback = re.compile(rf"\btom\.?\s+({ROMAN_RE})(?![IVX])\.?")
    book_lookback = re.compile(rf"({ROMAN_RE})\.?\s*Sent\.")
    for m in pat.finditer(text):
        d = m.groupdict()
        tom = ROMAN.get(d["tom"]) if d["tom"] else None
        if tom is None and d["ibid"]:
            # `Vide II. Sent. d. 2 …; cfr. ibid. pag. 321, nota 4` — `ibid.` points at
            # the tome of the last-named Sentences book, NOT at the citing volume.
            lb = book_lookback.findall(text[:m.start()])
            if lb:
                tom = ROMAN.get(lb[-1])
            else:
                # `… allatam tom. II. pag. 506, nota 3. Cfr. ibid. pag. 700, nota 1`
                # (bon-don-c2, p. 465 n. 2): `ibid.` can point back at a bare
                # `tom. N.` with no `Sent.` anywhere in the note. Without this the
                # tome falls through to the CITING volume and the reference is
                # reported as a forward reference inside Vol V, which is wrong.
                lb = tom_lookback.findall(text[:m.start()])
                if lb:
                    tom = ROMAN.get(lb[-1])
        if tom is None and not d["rel"]:
            # A bare `pag. 738, nota 4` inherits the `tom. N` named earlier in the same
            # note — Quaracchi states the tome once and then lists pages. Without this
            # lookback every such page is measured against the CITING volume and reads
            # as dangling. `supra pag.` is explicitly same-volume and never inherits.
            # `;` separates pages of the SAME stated tome (`tom. IV. pag. 102, nota 3;
            # pag. 103, nota 10` — `bon-qmt-q5-a2` p. 93 n. 2), so this lookback uses the
            # CHAIN splitter, which stops only at `—`, `Cfr.`, `Vide` (work-close gate,
            # 2026-09-15). Stopping at `;` sent such pages into the citing volume.
            lb = tom_lookback.findall(clause_before(text, m.start(), window=400,
                                                    splitter=CHAIN_SPLIT_RE))
            if lb:
                tom = ROMAN.get(lb[-1])
        if tom is None and not d["rel"] and not d["ibid"] and re.search(
                r"\bp\.\s*[IVX]+\.,?\s*$", text[max(0, m.start() - 12): m.start()]):
            # `Mone, Hymni latini …, p. I. pag. 172` — the page of an outside book's part,
            # not a page of the citing volume; it makes no record (Vol VIII ruling 322,
            # the Vitis mystica Gate A: before it, `bon-pvs-c5-6` p. 123 n. 6 bound
            # falsely to `bon-vit-c5-6+bon-vit-c7-13`). One site in the corpus.
            continue
        if tom is None and not d["rel"] and not d["ibid"]:
            # T9 (ruling 37): `Cfr. Breviloq. Prolog. § 2, ubi (pag. 203, in nota 8.) …` —
            # a bare page in a parenthesis right after a named Vol V work is that work's
            # page in Vol V, not the citing volume's.
            if re.search(r"(?:Breviloq|Itiner|Hexa[eë]m)\w*\.[^()]{0,60}\(\s*$",
                         text[max(0, m.start() - 90): m.start()]):
                tom = 5
        yield {
            "cls": "crossref", "sub": "page",
            "tom": tom, "explicit_tom": bool(d["tom"]),
            "page": int(d["page"]), "nota": as_int(d["nota"]),
            "raw": m.group(0).strip(), "pos": m.start(),
        }


# Ruling 128 / 147 (D7): Bonaventure's own Hexaemeron cited by collatio —
# `Hexaëm. collat. 17` · `in Hexaëm. (tom. V.) collat. 1`. Keyed on `collat.` so the
# ~40 bare `Hexaëm` sites (Ambrose's, Basil's, Bede's Hexaemeron) are never touched.
HEX_COLLAT_RE = re.compile(
    r"Hexa[eë]m\w*\.\s*(?:\(tom\.\s*V\.\)\s*)?collat\.\s*(?P<cap>\d+)\.?")


def scan_work(text, cfg):
    """`Breviloq. p. V. c. 6` · `Itiner. c. 1` — work-relative locus."""
    hex_entry = next((e for e in cfg["works"]["entries"] if e["slug"] == "hexaemeron"), None)
    hex_spans = []
    if hex_entry:
        for m in HEX_COLLAT_RE.finditer(text):
            hex_spans.append((m.start(), m.end()))
            yield {
                "cls": "crossref", "sub": "work",
                "work": hex_entry["slug"], "pattern": hex_entry["chunk_pattern"],
                "pars": None, "cap": int(m.group("cap")),
                "raw": m.group(0).strip(), "pos": m.start(),
            }
    for entry in cfg["works"]["entries"]:
        for ab in entry["abbrev"]:
            pat = re.compile(
                re.escape(ab)
                + r"(?:\s*p\.\s*(?P<pars>[IVX]+|\d+)\.?)?"
                + r"(?:\s*(?:c|coll|q)\.\s*(?P<cap>\d+)\.?)?"
            )
            for m in pat.finditer(text):
                if any(s0 <= m.start() < s1 for s0, s1 in hex_spans):
                    continue  # the keyed collatio record above supersedes the cap-less one
                yield {
                    "cls": "crossref", "sub": "work",
                    "work": entry["slug"], "pattern": entry["chunk_pattern"],
                    "pars": roman_or_int(m.group("pars")),
                    "cap": as_int(m.group("cap")),
                    "raw": m.group(0).strip(), "pos": m.start(),
                }


def roman_or_int(v):
    if v is None:
        return None
    v = str(v).strip().rstrip(".")
    return ROMAN.get(v.upper(), as_int(v))


# ---------------------------------------------------------------------- resolution


def resolve_locus(rec, citing, by_locus, by_dist):
    """Logical/relative locus -> chunk id, with an honest resolution level."""
    book = rec.get("book") or citing.book
    dist = rec.get("dist")
    if book is None or dist is None:
        return "", "unresolvable"

    qkind = rec.get("qkind") or ""
    tail = rec.get("q")
    if qkind.startswith("dub"):
        # The corpus holds ONE `-dubia` chunk per distinction/pars carrying all its
        # dubia, so `dub. 4` names a unit INSIDE that chunk. Per the frozen rule
        # (granularity = chunk id) the number is display text on the link, not a
        # match coordinate — using it as one made every `dub. N` read as dangling.
        tail = "dubia"

    siblings = by_dist.get((book, dist), [])
    if not siblings:
        return "", "dangling"

    # A citation naming neither a question nor an article addresses the whole
    # distinction (`d. 2. per totam`). Stop there honestly rather than picking a chunk.
    if tail is None and rec.get("art") is None:
        return f"{BOOK_ROMAN.get(book, book)}:d{dist}", "distinctio"

    # Wildcard match: Quaracchi routinely OMITS a coordinate that is unambiguous in
    # the print — `IV. Sent. d. 15. p. I. q. 1` means p1-a1-q1, because that pars has
    # a single articulus. Treat every unstated coordinate as a wildcard and require a
    # UNIQUE survivor; more than one survivor is ambiguity, not a resolution.
    want = (rec.get("pars"), rec.get("sectio"), rec.get("art"), tail)
    hits = [cid for coords, cid in siblings
            if all(w is None or w == g for w, g in zip(want, coords))]
    if len(hits) == 1:
        return hits[0], "chunk"
    if len(hits) > 1:
        # An article named without a question addresses the whole article — the
        # article-level analogue of `d. N per totam`, not an ambiguity.
        level = "articulus" if tail is None else "ambiguous"
        return "+".join(sorted(hits)), level
    return "", "dangling"


def resolve_page(rec, citing, by_page, by_id=None):
    vol = rec.get("tom") or citing.volume
    ids = by_page.get((vol, rec["page"]), [])
    if len(ids) == 1:
        return ids[0], "chunk"
    if len(ids) > 1 and rec.get("nota") and by_id:
        # T6 (ruling 24 / 37): a page shared by several chunks is broken by its NOTE —
        # keep only the chunks that really carry apparatus note `p<page>-<nota>` (or,
        # for a chunk confined to that one page, note `<nota>`); one survivor is the target.
        pg, nt = rec["page"], str(rec["nota"])
        own = [i for i in ids if i in by_id and (
            f"p{pg}-{nt}" in by_id[i].apparatus
            or (nt in by_id[i].apparatus and by_id[i].pages
                and set(by_id[i].pages) == {pg}))]
        if len(own) == 1:
            return own[0], "chunk"
    if len(ids) > 1:
        return "+".join(ids), "page-multi"
    if not VOLUME_COMPLETE.get(vol, False):
        # The volume is only partly translated; this page has no owner YET.
        return f"tom{vol}:p{rec['page']}", "forward"
    return "", "dangling"


def resolve_work(rec, by_id):
    pat, pars, cap = rec["pattern"], rec.get("pars"), rec.get("cap")
    if cap is None:
        # A work named without a chapter (`Quaest. de scientia Christi`) addresses the
        # whole work — the work-level analogue of `d. N per totam`, not a failure.
        return f"work:{rec['work']}", "work"
    if "{pars}" in pat:
        if pars is None:
            return "", "unresolvable"
        cid = pat.format(pars=pars, cap=cap)
    else:
        cid = pat.replace("{cap}", str(cap)).replace("{coll}", str(cap)).replace(
            "{n}", str(cap)).replace("{q}", str(cap))
    if cid in by_id:
        return cid, "chunk"
    return cid, "forward"


# ------------------------------------------- Collationes in Ioannem units (r. 116)

CIOAN_WORK = "collationes-ioannem"
ROMAN_VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def roman_value(s):
    s = s.upper()
    if not s or any(ch not in ROMAN_VAL for ch in s):
        return None
    total = 0
    for i, ch in enumerate(s):
        v = ROMAN_VAL[ch]
        total += -v if i + 1 < len(s) and ROMAN_VAL[s[i + 1]] > v else v
    return total


# `coll\.` (lower case only): p. 589 n. 4's `supra coll. XVIII.` (W23, ruling 147).
CIOAN_COLL_RE = re.compile(
    r"\b(?:[Cc]ollat(?:io|ionem|ione|ionis|\.)|coll\.)\s*(?P<r>[IVXLC]+|\d{1,2})\b\.?(?:\s*n\.\s*\d+)?")
CIOAN_ANNOT_RE = re.compile(r"\b[Aa]nnotat(?:io|ionem|ione|ionis|\.)\s*(?P<a>\d+)")


def scan_cioan_units(text, cfg=None):
    """`Collat. XVIII. n. 3` · `supra collat. XXII. n. 2. et 3.` · `annotat. 22` —
    the editors' unit numbers, meaningful only inside the Collationes in Ioannem
    (the citing work's own; never applied to another work's chunks). Section
    headings (`### Collatio N.`) are display, not citations, and are skipped."""
    def is_heading(pos):
        ls = text.rfind("\n", 0, pos) + 1
        return text[ls:pos].lstrip().startswith("#")

    for m in CIOAN_COLL_RE.finditer(text):
        if is_heading(m.start()):
            continue
        # Another work's collationes (`Hexaem. collat. XX.`, `de Donis collat. III.`)
        # name THAT work just before the number — not this work's own unit.
        # The work may stand a parenthesis away (`in Hexaëm. (tom. V.) collat. 1.`), so look
        # back over the current clause (to the last `—`/`;`/newline), diaeresis included.
        clause = re.split(r"[—;\n]", text[max(0, m.start() - 60):m.start()])[-1]
        if re.search(r"Hexa[eë]m|Donis|Spirit\w*\s*S\.|Praecept", clause):
            continue
        r = m.group("r")
        n = int(r) if r.isdigit() else roman_value(r)
        if n is None:
            continue
        yield {"cls": "crossref", "sub": "cioan-unit", "kind": "collationes",
               "num": n, "raw": m.group(0).strip(), "pos": m.start()}
        # `Collat. XXV. n. 2. et XL. n. 1.` — a second collatio stated bare.
        end = m.end()
        while True:
            cm = re.compile(r"\.?\s*(?:seqq?\.\s*)?(?:et|,)\s*(?P<r>[IVXLC]+)\.\s*n\.\s*\d+").match(text, end)
            if not cm:
                break
            n2 = roman_value(cm.group("r"))
            if n2 is not None:
                yield {"cls": "crossref", "sub": "cioan-unit", "kind": "collationes",
                       "num": n2, "raw": cm.group(0).lstrip(". ").strip(), "pos": cm.start()}
            end = cm.end()
    for m in CIOAN_ANNOT_RE.finditer(text):
        if is_heading(m.start()):
            continue
        yield {"cls": "crossref", "sub": "cioan-unit", "kind": "annotationes",
               "num": int(m.group("a")), "raw": m.group(0).strip(), "pos": m.start()}


def build_unit_index(by_id):
    idx = defaultdict(list)
    for cid, c in by_id.items():
        if c.work != CIOAN_WORK:
            continue
        for kind, nums in c.units.items():
            for n in nums:
                idx[(kind, n)].append(cid)
    return idx


def resolve_cioan_unit(rec, unit_index):
    ids = unit_index.get((rec["kind"], rec["num"]), [])
    if len(ids) == 1:
        return ids[0], "chunk"
    if len(ids) > 1:
        return "+".join(sorted(ids)), "ambiguous"
    # Not built yet: the unit exists in the print and will self-resolve.
    tag = "coll" if rec["kind"] == "collationes" else "annot"
    return f"work:{CIOAN_WORK}:{tag}{rec['num']}", "forward"


# ------------------------------- Comment. in Ioan. c. N. n. M (W10, SITE-PLAN 3)

IOAN_WORK = "ioannem"
# Bonaventure's own John commentary, cited by chapter and Quaracchi paragraph
# (`supra Comment. in Ioan. c. 5. n. 57.`). NOT the pseudonymous commentary in
# Bonelli's Supplementum (`Comment. in Ioan. c. 14. n. 999. (Supplem. Bonelli…`),
# nor another author's (`Origenes, Comment. in Ioan. tom. 32. n. 19`), which
# cites by tome and is excluded by the required `c. N. n. M` shape.
IOAN_PARA_RE = re.compile(
    # T7: also `Comment. in Ioan. 1, 44. n. 91` (no `c.`, a verse between chapter and n.).
    r"Comment\.?\*?\s+in\s+Ioan\.?\*?\s+(?:c\.\s*)?(?P<c>\d+)\.?,?\s*(?:\d+\.?\s*,?\s*)?n\.\s*(?P<n>\d+)\.?"
)


def scan_ioan_paragraph(text, cfg):
    for m in IOAN_PARA_RE.finditer(text):
        if re.search(r"Bonelli|Suppl", text[m.end():m.end() + 60]):
            continue
        # T7: Bonaventure's own John commentary named by `S. Bonav.` is still his own.
        if governed_by_author(text, m.start(), OWN_AUTHOR_FREE(cfg)):
            continue
        yield {"cls": "crossref", "sub": "ioan-paragraph",
               "chap": int(m.group("c")), "n": int(m.group("n")),
               "raw": m.group(0).strip(), "pos": m.start()}


def build_paragraph_index(by_id):
    idx = defaultdict(list)
    for cid, c in by_id.items():
        if c.work == IOAN_WORK and c.paragraphs and c.capitulum:
            for n in range(c.paragraphs[0], c.paragraphs[1] + 1):
                idx[(c.capitulum, n)].append(cid)
    return idx


def resolve_ioan_paragraph(rec, para_index):
    ids = para_index.get((rec["chap"], rec["n"]), [])
    if len(ids) == 1:
        return ids[0], "chunk"
    if len(ids) > 1:
        return "+".join(sorted(ids)), "ambiguous"
    return "", "dangling"


# ------------- Comment. in Luc. c. N, v. M (Vol VII ruling 24, 2026-11-14)

LUC_WORK = "lucam"
# Bonaventure's own Luke commentary cited INBOUND from Vols I-VI by chapter + verse,
# in every printed shape the evidence sheet (§ 8) attests:
#   `Comment. in Luc. 3, 16` · `Comment in Luc. 22, 60` · `Comment. in Lucam, 17, 4`
#   `Comment. in Lucam c. 9. v. 34` · `c. 22, 19` · `c. 9. ad v. 28` · `ad 18, 25`
#   `Comment. in Luc. IX, 28` · `Comment. in Lucam (c. 6. n. 20.)`  (chapter + PARAGRAPH).
# Required lead is `Comment.? in Luc(am)?`, so other authors' commentaries (`Ambrosius,
# Expos. in Luc.`) never match, and `governed_by_author` drops any that follow another
# author's siglum. The chapter+verse sites were previously filed by the scripture
# scanners as Luc C:V at confidence A; `extract` now suppresses a scripture record that
# starts inside a span this class claims.
LUC_RE = re.compile(
    r"Comment\.?\*?\s+in\s+Luc(?:am|\.)?\*?\.?,?\s*\(?\s*"
    r"(?:ad\s+)?(?:c\.\s*)?(?P<c>\d{1,2}|[IVXL]+)\s*[.,]\s*"
    r"(?:ad\s+)?(?:(?P<k>[vn])\.\s*)?(?P<v>\d{1,3})\b\.?"
)


def luc_spans(text):
    """Character spans of the Luke-commentary citations in `text` (for the scripture
    scanners' double-count guard). Author-governed ones are NOT claimed."""
    return [(m.start(), m.end()) for m in LUC_RE.finditer(text)]


def scan_lucam(text, cfg):
    for m in LUC_RE.finditer(text):
        # `S. Bonav., Comment. in Luc.` is the work's OWN author, not a foreign one: the
        # guard runs without the `Bonav.` siglum (it would otherwise drop every site).
        # A `Bonav.` standing right before the title (`Similia habet Bonav. in Comment. in
        # Luc. 13, 21`) outranks an earlier clause's author (`apud Lyranum`).
        if "Bonav" not in text[max(0, m.start() - 20): m.start()] and governed_by_author(
                text, m.start(), [a for a in cfg["_author_sigla"] if a != "Bonav."]):
            continue
        c = m.group("c")
        chap = int(c) if c.isdigit() else roman_value(c)
        if not chap:
            continue
        yield {"cls": "crossref", "sub": "lucam", "chap": chap,
               "n": int(m.group("v")), "kind": "n" if m.group("k") == "n" else "v",
               "raw": m.group(0).strip(), "pos": m.start()}


# T12 + IV-d21 (ruling 37): Bonaventure's OWN Luke commentary cited from Vols I-VI in a form
# `LUC_RE` does not (and must not) match. An explicit two-row table, NOT a wider `LUC_RE`: a
# wider lead (`Expos(it). in Luc.`) would expose ~15 Ambrose / Bede `Exposit. in Luc.` sites to
# the author guard (one of them, bon-sent-IV-d18-p1-littera n. 7, names no author in the note).
#   chunk, section, raw text as printed, Luke chapter, verse, why
LUCAM_SITES = [
    ("bon-sent-IV-d21-p1-a1-q2", "apparatus:8", "Exposit. in Luc. 18, 13", 18, 13,
     "`S. Bonav. Exposit. in Luc. 18, 13` — Bonaventure's own Luke commentary (no Luke 18 chunk yet: forward)"),
    ("bon-ioan-c3-v13-16", "apparatus:p283-2", "Exposit. in cap. 3, 21. S. Lucae", 3, 21,
     "Bonelli's `interpres noster Exposit. in cap. 3, 21. S. Lucae` — Quaracchi treats it as this "
     "commentary (bon-luc-c3-v21-22 p. 83 n. 3: `Haec verba iuxta Bonelli allegavimus tom. VI. pag. 283, "
     "nota 2`); it lands on the Vat. addition moved into the apparatus, not on the printed body"),
]


def build_luc_index(by_id):
    """(chapter, verse) -> chunk ids, and (chapter, paragraph) -> chunk ids."""
    verse_idx, para_idx = defaultdict(list), defaultdict(list)
    for cid, c in by_id.items():
        if c.work != LUC_WORK or not c.division:
            continue
        if c.verses:
            for v in range(c.verses[0], c.verses[1] + 1):
                verse_idx[(c.division, v)].append(cid)
        if c.paragraphs:
            for n in range(c.paragraphs[0], c.paragraphs[1] + 1):
                para_idx[(c.division, n)].append(cid)
    return verse_idx, para_idx


def resolve_lucam(rec, luc_index):
    verse_idx, para_idx = luc_index
    key = (rec["chap"], rec["n"])
    ids = (para_idx if rec["kind"] == "n" else verse_idx).get(key, [])
    if len(ids) == 1:
        return ids[0], "chunk"
    if len(ids) > 1:
        return "+".join(sorted(ids)), "ambiguous"
    # Not built yet (Vol VII is partly translated): it will resolve itself.
    return f"lucam:{rec['chap']}:{'n' if rec['kind'] == 'n' else ''}{rec['n']}", "forward"


# ------------- Comment. in Eccle. C, V (Vol VII ruling 37 / T7, 2026-11-14)

ECCLE_WORK = "ecclesiasten"
# Bonaventure's own Ecclesiastes commentary (Vol VI) cited by chapter + verse:
# `Comment. in Eccle. 1, 8.` Same discipline as the Luke class: the lead is `Comment.`
# (so `Hieron. in Comment. in Eccle. ad 7, 8` is dropped by the author guard) and
# `Bonav.` is the work's own author.
ECCLE_RE = re.compile(
    r"Comment\.?\*?\s+in\s+Eccle(?:s|siast\w*)?\.?\*?,?\s*(?:ad\s+)?(?:c\.\s*)?"
    r"(?P<c>\d{1,2})\s*[.,]\s*(?:v\.\s*)?(?P<v>\d{1,3})\b\.?"
)


def scan_eccle(text, cfg):
    for m in ECCLE_RE.finditer(text):
        if governed_by_author(text, m.start(), [a for a in cfg["_author_sigla"] if a != "Bonav."]):
            continue
        yield {"cls": "crossref", "sub": "eccle", "chap": int(m.group("c")),
               "n": int(m.group("v")), "raw": m.group(0).strip(), "pos": m.start()}


def build_eccle_index(by_id):
    idx = defaultdict(list)
    for cid, c in by_id.items():
        if c.work == ECCLE_WORK and c.division and c.verses:
            for v in range(c.verses[0], c.verses[1] + 1):
                idx[(c.division, v)].append(cid)
    return idx


def resolve_eccle(rec, eccle_index):
    ids = eccle_index.get((rec["chap"], rec["n"]), [])
    if len(ids) == 1:
        return ids[0], "chunk"
    if len(ids) > 1:
        return "+".join(sorted(ids)), "ambiguous"
    return "", "dangling"


# ------------------------------------------- anchors inside the target (Phase 3)

ANCHOR_DUB_RE = re.compile(r"\bdub\.\s*(\d+)")
ANCHOR_NOTA_RE = re.compile(r"pag\.\s*(\d{1,4})\s*,\s*(?:in\s+)?nota\s*(\d+)")


def to_roman(n):
    out = ""
    for v, sym in ((50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out, n = out + sym, n - v
    return out


def assign_anchors(rows, by_id):
    """The `anchor` column: where INSIDE the target chunk a citation lands, as the
    id the site renders (src/lib/headings.ts; text-reader paragraph and footnote
    ids). Filled only where the citation itself names the unit; never guessed.
    The site build verifies every value against the rendered target page."""
    for r in rows:
        r["anchor"] = ""
        if r["class"] != "crossref" or r["resolution"] != "chunk":
            continue
        tgt, raw, sub = r["normalized_target"], r["raw_text"], r["subclass"]
        c = by_id.get(tgt)
        if not c:
            continue
        if sub == "cioan-unit":
            m = CIOAN_ANNOT_RE.search(raw)
            if m:
                r["anchor"] = f"annot-{int(m.group('a'))}"
            else:
                m = CIOAN_COLL_RE.search(raw)
                if m:
                    v = m.groupdict()
                    num = next((x for x in v.values() if x), None)
                    n = roman_value(num) if num and not num.isdigit() else (int(num) if num else None)
                    if n:
                        r["anchor"] = f"coll-{n}"
        elif sub == "ioan-paragraph":
            m = IOAN_PARA_RE.search(raw)
            if m:
                r["anchor"] = f"n-{int(m.group('n'))}"
        elif tgt.endswith("-dubia") or tgt.endswith("-dubium"):
            m = ANCHOR_DUB_RE.search(raw)
            # Only when the target really carries that dubium's label, as a
            # heading (`#### Dub. V.`) or a bold opener (`**Dub. V.**`). A cited
            # dubium the chunk does not hold (a printer's slip, or numbering
            # running on across a distinction's partes) gets no anchor.
            if m and re.search(rf"^(?:#{{3,4}}\s+|\*\*)Dub(?:ium)?\.\s*{to_roman(int(m.group(1)))}(?![IVXL])",
                               c.latin_body, re.M | re.I):
                r["anchor"] = f"dub-{int(m.group(1))}"
        if not r["anchor"]:
            m = ANCHOR_NOTA_RE.search(raw)
            if m:
                page, nota = m.group(1), m.group(2)
                if f"p{page}-{nota}" in c.apparatus:
                    r["anchor"] = f"fn-p{page}-{nota}"
                elif nota in c.apparatus and c.pages and set(c.pages) == {int(page)}:
                    r["anchor"] = f"fn-{nota}"


# -------------------------------------------------------------------------- driver


def nearest_anchor(text, pos, window=60):
    m = ANCHOR_RE.search(text, pos, pos + window)
    return m.group(1) if m else ""


VERS_RE = re.compile(r"\bVers?\.\s*(\d{1,3})")  # T11: `Ver. 14.` (a printed abbreviation)


# NOTE: Migne's anaphor set includes `Id.`/`Idem`; DO NOT port those two here. In
# Quaracchi's Latin `id` and `idem` are ordinary pronouns ("id est", "idem est"), and
# admitting them turned 88 anaphors into 823 in a 148-chunk pilot. Quaracchi's
# anaphoric forms are `Ibid.` and `loc. cit.` only.
def _closed_paren_spans(text, end):
    """(start, stop) of every parenthesis that has CLOSED before `end`."""
    spans, depth, start = [], 0, None
    for i, ch in enumerate(text[:end]):
        if ch == "(":
            if depth == 0:
                start = i
            depth += 1
        elif ch == ")" and depth:
            depth -= 1
            if depth == 0 and start is not None:
                spans.append((start, i))
    return spans


TARGET_BC_RE = re.compile(r"^(\S+) (\d+)")


def _book_chapter(target):
    m = TARGET_BC_RE.match(target or "")
    return (m.group(1), int(m.group(2))) if m else None


def _skip_as_antecedent(p):
    """Records a coordinate `ibid.` may not inherit from: an unresolved anaphor, or a
    BARE anaphor (rule 2 — a bare `ibid.` only copies, so inheriting through it
    drifts). A RESOLVED coordinate `ibid.` IS a valid antecedent: its chapter is its
    own (`Rom. 5, 12; ibid. 6, 23; ibid. v. 9` is Rom 6:9, not Rom 5:9)."""
    if p["subclass"] == "relative-bare":
        return True
    return bool(p["ibid_resolved"]) and not p.get("_coords")


# The printed slips of ruling 37/48 (C2 of ruling 57): Quaracchi's own wrong book,
# chapter or verse, transcribed as printed. The ledger FILES THEM AS PRINTED — the
# index is derived from the text and never emends it — and each gets a QA line
# naming the true passage, so the slip is visible rather than silently indexed.
# Keyed narrowly: (chunk, section, anchor label, filed target) must match EXACTLY ONE
# record; a stale or ambiguous entry is itself reported. Add a row only for a slip
# a chunk's Notes have recorded and a gate has ruled on. ⚠ VOL IX IS DIFFERENT (its ruling 29):
# there the record moves to the verse actually quoted, `raw_text` staying as printed.
PRINTED_SLIPS = [
    ("bon-sbmv-nativitas-mariae-s6", "apparatus:p720-8", "p720-8", "Ps 17:28", "Ps 17:29",
     "p. 720 n. 8 prints `Ps. 17, 28`; the body quotes `Quoniam tu illuminas lucernam meam, Domine`, Vulgate 17:29"),
    ("bon-sbmv-nativitas-mariae-s6", "apparatus:p720-15", "p720-15", "Ps 35:5", "Ps 35:6",
     "p. 720 n. 15 prints `Ps. 35, 5`; the body quotes `Domine, in caelo misericordia tua`, Vulgate 35:6"),
    ("bon-sbmv-nativitas-mariae-s7", "apparatus:p721-10", "p721-10", "Ps 35:9", "Ps 35:10",
     "p. 721 n. 10 prints `Ps. 35, 9`; the body quotes `Apud te est fons vitae`, Vulgate 35:10"),
    ("bon-sbmv-assumtio-s4", "apparatus:p698-1", "p698-1", "Ps 45:4", "Ps 45:5",
     "p. 698 n. 1 prints `Psalm. 45, 4. seq.`; the body quotes `Fluminis impetus laetificat civitatem Dei`, Ps 45:5"),
    ("bon-sbmv-annuntiatio-s6", "apparatus:p686-4", "p686-4", "Ps 9:3", "Ps 9:24",
     "p. 686 n. 4 prints `Ps. 9, 3` (counted from the second part of the Psalm); the body quotes `laudatur peccator in desideriis animae suae`, Vulgate 9:24"),
    ("bon-sbmv-assumtio-s6", "apparatus:p701-5", "p701-5", "Ps 88:36", "Ps 88:38",
     "p. 701 n. 5 prints `Ps. 88, 36`; the body quotes `testis in caelo fidelis`"),
    ("bon-sbmv-nativitas-mariae-s2", "apparatus:p711-8", "p711-8", "Ps 57:8", "Ps 57:9",
     "p. 711 n. 8 prints `Ps. 57, 8`; the body quotes `Supercecidit ignis, et non viderunt solem`"),
    ("bon-sbmv-nativitas-mariae-s3", "apparatus:p713-4", "p713-4", "Ps 64:9", "Ps 64:10",
     "p. 713 n. 4 prints `Psalm. 64, 9`; the body quotes `Visitasti terram et inebriasti eam`"),
    ("bon-sbmv-annuntiatio-s5", "apparatus:p679-6", "p679-6", "Ps 18:6", "Ps 18:7",
     "p. 679 n. 6 prints `Psalm. 18, 6`; the body quotes `qui se abscondat a calore eius` (p. 673 n. 3 has the right number)"),
    ("bon-sbmv-annuntiatio-s5", "apparatus:p680-7", "p680-7", "Eccli 19:12", "Eccli 18:12",
     "p. 680 n. 7 prints `Eccli. 19, 12`; the body quotes `misericordia ... super omnem carnem`"),
    ("bon-sbmv-annuntiatio-s5", "apparatus:p681-3", "p681-3", "Ps 44:2", "Ps 44:3",
     "p. 681 n. 3 prints `Ps. 44, 2`; the body quotes `diffusa est gratia in labiis tuis`"),
    ("bon-sbmv-assumtio-s3", "apparatus:p694-10", "p694-10", "Esth 11:10", "Esth 10:6",
     "p. 694 n. 10 prints `Esther 11, 10`; the words quoted, `rex accepit uxorem et voluit esse reginam`, are 10:6"),
    ("bon-sbmv-assumtio-s1", "apparatus:p690-8", "p690-8", "Ps 64:9", "Ps 64:10",
     "p. 690 n. 8 prints `Ps. 64, 9`; the verse the body quotes, `Visitasti terram et inebriasti eam`, is 64:10"),
    ("bon-sbmv-annuntiatio-s3", "apparatus:p667-4", "p667-4", "Ps 23:25", "Ps 43:25",
     "p. 667 n. 4 prints `Ps. 23, 25`; the verse it quotes, `Conglutinatus est in terra venter noster`, is Ps 43:25"),
    ("bon-sbmv-annuntiatio-s3", "apparatus:p671-3", "p671-3", "Prov 1:15", "Sap 1:15",
     "p. 671 n. 3 prints `Prov. 1, 15`; the body quotes `iustitia perpetua est et immortalis`"),
    ("bon-sbmv-purificatio-s3", "latin_body", "p649-4", "Iac 4:4", "Iac 1:4",
     "the body prints `Iacobi quarto`; the verse quoted, `Patientia opus perfectum habet`, is James 1:4"),
    ("bon-sbmv-purificatio-s4", "apparatus:p651-1", "p651-1", "3Reg 7:51", "3Reg 7:40",
     "p. 651 n. 1 prints `III. Reg. 7, 51`; the body quotes `perfecit Hiram omne opus regis Salomonis in templo Domini`"),
    ("bon-sbmv-purificatio-s4", "apparatus:p651-7", "p651-7", "Ps 47:9", "Ps 47:10",
     "p. 651 n. 7 prints `Ps. 47, 9`; the body quotes `Suscepimus, Deus, misericordiam tuam`"),
    ("bon-sbmv-purificatio-s4", "apparatus:p651-8", "p651-8", "Ps 84:7", "Ps 84:8",
     "p. 651 n. 8 prints `Psalm. 84, 7`; the body quotes `Ostende nobis, Domine, misericordiam tuam`"),
    ("bon-sbmv-purificatio-s4", "apparatus:p652-7", "p652-7", "Ps 17:6", "Ps 17:7",
     "p. 652 n. 7 prints `Psalm. 17, 6`; the body quotes `In tribulatione mea invocavi Dominum`"),
    ("bon-sbmv-purificatio-s5", "apparatus:p655-2", "p655-2", "Ps 6:6", "Ps 6:7",
     "p. 655 n. 2 prints `Ps. 6, 6`; the body quotes `Lavabo per singulas noctes lectum meum`"),
    ("bon-sbmv-purificatio-s5", "apparatus:p657-2", "p657-2", "Ps 41:4", "Ps 41:5",
     "p. 657 n. 2 prints `Ps. 41, 4`; the body quotes `Effudi in me animam meam`"),
    ("bon-sbmv-annuntiatio-s1", "apparatus:p657-6", "p657-6", "Ps 84:1", "Ps 84:2",
     "p. 657 n. 6 prints `Ps. 84, 1`; the body quotes `Benedixisti, Domine, terram tuam`"),
    ("bon-sbmv-annuntiatio-s1", "apparatus:p657-8", "p657-8", "Ps 103:11", "Ps 103:10",
     "p. 657 n. 8 prints `Psalm. 103, 11`; the body quotes `Inter medium montium pertransibunt aquae`"),
    ("bon-sbmv-annuntiatio-s1", "apparatus:p658-9", "p658-9", "Ps 92:6", "Ps 92:4",
     "p. 658 n. 9 prints `Psalm. 92, 6`; the body quotes `Mirabiles elationes maris`"),
    ("bon-sbmv-annuntiatio-s1", "apparatus:p659-3", "p659-3", "Ps 18:5", "Ps 18:6",
     "p. 659 n. 3 prints `Psalm. 18, 5`; the body quotes `In sole posuit tabernaculum suum`"),
    ("bon-sbmv-annuntiatio-s1", "apparatus:p659-5", "p659-5", "Ps 8:5", "Ps 8:6",
     "p. 659 n. 5 prints `Ps. 8, 5`; the body quotes `Minuisti eum paulo minus ab Angelis`"),
    ("bon-sbmv-purificatio-s1", "apparatus:p633-4", "p633-4", "Ps 11:6", "Ps 11:7",
     "p. 633 n. 4 prints `Psalm. 11, 6`; the body quotes `Eloquia Domini, eloquia casta`"),
    ("bon-sbmv-purificatio-s1", "apparatus:p634-5", "p634-5", "1Ioan 5:3", "1Ioan 5:8",
     "p. 634 n. 5 prints `I. Ioan. 5, 3`; the note itself quotes `Tres sunt, qui testimonium dant in terra: Spiritus et aqua et sanguis`"),
    ("bon-sbmv-purificatio-s1", "apparatus:p635-5", "p635-5", "Ps 54:19", "Ps 54:20",
     "p. 635 n. 5 prints `Ps. 54, 19`; the body quotes `non est illis commutatio`"),
    ("bon-sbmv-purificatio-s2", "apparatus:p641-5", "p641-5", "Ps 45:4", "Ps 45:5",
     "p. 641 n. 5 prints `Ps. 45, 4`; the body quotes `Sanctificavit tabernaculum suum Altissimus`"),
    ("bon-sbmv-purificatio-s2", "apparatus:p645-3", "p645-3", "Ps 6:6", "Ps 6:7",
     "p. 645 n. 3 prints `Ps. 6, 6. 7`; the body quotes `Lavabo per singulas noctes lectum meum` (v. 7) and `Turbatus est a furore oculus meus` (v. 8)"),
    ("bon-sbmv-purificatio-s2", "apparatus:p645-7", "p645-7", "Ps 103:16", "Ps 103:15",
     "p. 645 n. 7 prints `Psalm. 103, 16`; the body quotes `Ut exhilaret faciem in oleo`"),
    ("bon-sbmv-purificatio-s2", "apparatus:p647-6", "p647-6", "Ps 123:6", "Ps 123:7",
     "p. 647 n. 6 prints `Ps. 123, 6`; the body quotes `Anima nostra sicut passer erepta est`"),
    ("bon-ssanct-angeli-s3", "apparatus:p620-2", "p620-2", "Ps 35:3", "Ps 35:4",
     "p. 620 n. 2 prints `Ps. 35, 3`; the body quotes `Noluit intelligere, ut bene ageret`"),
    ("bon-ssanct-angeli-s3", "apparatus:p620-2", "p620-2", "Ps 57:4", "Ps 57:5",
     "p. 620 n. 2 prints `Ps. 57, 4`; the verse of the deaf asp is Ps 57:5"),
    ("bon-ssanct-angeli-s4", "apparatus:p621-8", "p621-8", "Ps 33:7", "Ps 33:8",
     "p. 621 n. 8 prints `Ps. 33, 7`; the body quotes `Immittet Angelus Domini`"),
    ("bon-ssanct-angeli-s5-a", "apparatus:p624-4", "p624-4", "Ps 44:1", "Ps 44:2",
     "p. 624 n. 4 prints `Psalm. 44, 1`; the body quotes `Eructavit cor meum verbum bonum`"),
    ("bon-ssanct-angeli-s5-b", "apparatus:p630-4", "p630-4", "Ps 33:7", "Ps 33:8",
     "p. 630 n. 4 prints `Psalm. 33, 7. seq.`; the body quotes `Immittet Angelus Domini`"),
    ("bon-ssanct-angeli-s2", "apparatus:p618-9", "p618-9", "Ps 137:2", "Ps 137:1",
     "p. 618 n. 9 prints `Psalm. 137, 2`; the thema `In conspectu Angelorum psallam tibi` is Ps 137:1"),
    ("bon-ssanct-angeli-s5-b", "apparatus:p630-1", "p630-1", "Ps 137:2", "Ps 137:1",
     "p. 630 n. 1 prints `Psalm. 137, 2`; the body quotes `In conspectu Angelorum psallam tibi`, Ps 137:1, and the first word of v. 2"),
    ("bon-ssanct-angeli-s5-b", "latin_body", "p628-1", "Isai 53:53", "Isai 53:2",
     "p. 628 n. 1 prints `Vers. 53, 2. seqq.` for `Cap. 53, 2`; the body names Isaias 53"),
    ("bon-ssanct-angeli-s5-b", "latin_body", "", "Ioan 21", "Apoc 21:10",
     "a wrong binding, NOT a slip of the print: `In Apocalypsi dicit Ioannes, vigesimo primo` is the Apocalypse (p629-4)"),
    ("bon-ssanct-angeli-s5-b", "apparatus:p627-4", "p627-4", "Luc 1:4", "Luc 1:48",
     "p. 627 n. 4 prints `Luc. 1, 4.`; the body quotes `Quia respexit humilitatem ancillae suae`, Luke 1:48"),
    ("bon-ssanct-omnes-sancti-s1", "apparatus:p598-7", "p598-7", "Ps 45:4", "Ps 45:5",
     "p. 598 n. 7 prints `Psalm. 45, 4. seq.`; the body quotes `Sanctificavit tabernaculum suum Altissimus`, Ps 45:5"),
    ("bon-ssanct-omnes-sancti-s1", "apparatus:p600-4", "p600-4", "Ps 20:4", "Ps 20:5",
     "p. 600 n. 4 prints `Psalm. 20, 4. seq.`; the body quotes `Vitam petiit a te`, Ps 20:5"),
    ("bon-ssanct-omnes-sancti-s1", "apparatus:p600-6", "p600-6", "Ps 65:11", "Ps 65:12",
     "p. 600 n. 6 prints `Psalm. 65, 11`; the body quotes `Transivimus per ignem et aquam`, Ps 65:12"),
    ("bon-ssanct-omnes-sancti-s1", "apparatus:p600-8", "p600-8", "Ps 35:8", "Ps 35:9",
     "p. 600 n. 8 prints `Psalm. 35, 8`; the body quotes `Inebriabuntur ab ubertate domus tuae`, Ps 35:9"),
    ("bon-ssanct-omnes-sancti-s2", "apparatus:p601-5", "p601-5", "Ps 47:1", "Ps 47:2",
     "p. 601 n. 5 prints `Ps. 47, 1. seq.`; the body quotes `Magnus Dominus et laudabilis nimis`, Ps 47:2"),
    ("bon-ssanct-omnes-sancti-s2", "apparatus:p601-6", "p601-6", "Ps 48:6", "Ps 48:7",
     "p. 601 n. 6 prints `Psalm. 48, 6`; the body quotes `qui confidunt in virtute sua`, Ps 48:7"),
    ("bon-ssanct-omnes-sancti-s2", "apparatus:p604-5", "p604-5", "Ps 57:8", "Ps 57:9",
     "p. 604 n. 5 prints `Ps. 57, 8`; the body quotes `supercecidit ignis, et non viderunt solem`, Ps 57:9"),
    ("bon-ssanct-dies-animarum-s1", "apparatus:p606-11", "p606-11", "Ps 108:16", "Ps 108:18",
     "p. 606 n. 11 prints `Ps. 108, 16`; the body quotes `Noluit benedictionem`, Ps 108:18"),
    ("bon-ssanct-dies-animarum-s1", "apparatus:p607-3", "p607-3", "Ps 41:3", "Ps 41:4",
     "p. 607 n. 3 prints `Ps. 41, 3`; the body quotes `Fuerunt mihi lacrymae meae panes`, Ps 41:4"),
    ("bon-ssanct-franciscus-s3", "apparatus:p583-3", "p583-3", "Ps 113:2", "Ps 113:11",
     "p. 583 n. 3 prints `Ps. 113, 2`; the body quotes `Omnia quaecumque voluit fecit`, Ps 113:11"),
    ("bon-ssanct-franciscus-s3", "apparatus:p584-6", "p584-6", "Ps 75:5", "Ps 75:6",
     "p. 584 n. 6 prints `Psalm. 75, 5`; the body quotes `Dormierunt somnum suum`, Ps 75:6"),
    ("bon-ssanct-franciscus-s3", "apparatus:p585-1", "p585-1", "Ps 6:6", "Ps 6:7",
     "p. 585 n. 1 prints `Ps. 6, 6`; the body quotes `Lavabo per singulas noctes lectum meum`, Ps 6:7"),
    ("bon-ssanct-franciscus-s3", "apparatus:p585-2", "p585-2", "Ps 50:18", "Ps 50:19",
     "p. 585 n. 2 prints `Psalm. 50, 18`; the body quotes `Cor contritum et humiliatum`, Ps 50:19"),
    ("bon-ssanct-franciscus-s4", "apparatus:p587-3", "p587-3", "Ps 10:4", "Ps 10:5",
     "p. 587 n. 3 prints `Ps. 10, 4. seq.`; the body quotes `Dominus, in caelo sedes eius`, Ps 10:5"),
    ("bon-ssanct-franciscus-s4", "apparatus:p590-6", "p590-6", "Ps 112:5", "Ps 112:6",
     "p. 590 n. 6 prints `Psalm. 112, 5`; the body quotes `humilia respicit`, Ps 112:6"),
    ("bon-ssanct-franciscus-s5", "apparatus:p591-1", "p591-1", "Ps 105:34", "Ps 105:35",
     "p. 591 n. 1 prints `Ps. 105, 34. seq.`; the body quotes `Commixti sunt inter gentes`, Ps 105:35"),
    ("bon-ssanct-franciscus-s5", "apparatus:p591-2", "p591-2", "Ps 17:26", "Ps 17:27",
     "p. 591 n. 2 prints `Ps. 17, 26`; the body quotes `Et cum perverso perverteris`, Ps 17:27"),
    ("bon-ssanct-franciscus-s5", "apparatus:p591-6", "p591-6", "Ps 44:10", "Ps 44:11",
     "p. 591 n. 6 prints `Psalm. 44, 10`; the body quotes `domum patris sui oblivisci`, Ps 44:11"),
    ("bon-ssanct-franciscus-s5", "apparatus:p596-7", "p596-7", "Ps 130:2", "Ps 130:1",
     "p. 596 n. 7 prints `Ps. 130, 2. seq.`; the body quotes `exaltat cor suum et ambulat in magnis`, Ps 130:1"),
    ("bon-ssanct-franciscus-s5", "apparatus:p597-4", "p597-4", "Ps 37:8", "Ps 37:9",
     "p. 597 n. 4 prints `Ps. 37, 8`; the body quotes `Afflictus sum et humiliatus sum nimis`, Ps 37:9"),
    ("bon-ssanct-bartholomaeus", "apparatus:p570-6", "p570-6", "Ps 127:4", "Ps 127:3",
     "p. 570 n. 6 prints `Psalm. 127, 4`; the body quotes `Filii tui sicut novellae olivarum`, Ps 127:3"),
    ("bon-ssanct-bartholomaeus", "apparatus:p571-5", "p571-5", "Ps 18:14", "Ps 18:15",
     "p. 571 n. 5 prints `Psalm. 18, 14`; the body quotes `Meditatio cordis mei in conspectu tuo semper`, Ps 18:15"),
    ("bon-ssanct-franciscus-s1", "apparatus:p573-9", "p573-9", "Ps 115:4", "Ps 115:13",
     "p. 573 n. 9 prints `Ps. 115, 4`; the body quotes `Calicem salutaris accipiam`, Ps 115:13"),
    ("bon-ssanct-franciscus-s2", "apparatus:p576-4", "p576-4", "Ps 115:6", "Ps 115:16",
     "p. 576 n. 4 prints `Psalm. 115, 6`; the body quotes `O Domine, quia ego servus tuus`, Ps 115:16"),
    ("bon-ssanct-franciscus-s2", "apparatus:p577-4", "p577-4", "Ps 21:6", "Ps 21:7",
     "p. 577 n. 4 prints `Ps. 21, 6`; the body quotes `Vermis et non homo`, Ps 21:7"),
    ("bon-ssanct-franciscus-s2", "apparatus:p578-8", "p578-8", "Ps 72:23", "Ps 72:24",
     "p. 578 n. 8 prints `Psalm. 72, 23`; the body quotes `Tenuisti manum dexteram meam`, Ps 72:24"),
    ("bon-ssanct-franciscus-s2", "apparatus:p582-3", "p582-3", "Ps 50:13", "Ps 50:14",
     "p. 582 n. 3 prints `Ps. 50, 13`; the body quotes `Redde mihi laetitiam salutaris tui`, Ps 50:14"),
    ("bon-ssanct-maria-magdalena-s1", "apparatus:p555-6", "p555-6", "Ps 50:18", "Ps 50:19",
     "p. 555 n. 6 prints `Ps. 50, 18`; the body quotes `Cor contritum et humiliatum`, Ps 50:19"),
    ("bon-ssanct-maria-magdalena-s1", "apparatus:p556-3", "p556-3", "Ps 17:9", "Ps 17:10",
     "p. 556 n. 3 prints `Ps. 17, 9. seq.`; the body quotes `Inclinavit caelos et descendit`, Ps 17:10"),
    ("bon-ssanct-maria-magdalena-s1", "apparatus:p556-8", "p556-8", "Ps 6:6", "Ps 6:7",
     "p. 556 n. 8 prints `Ps. 6, 6`; the body quotes `Lavabo per singulas noctes lectum meum`, Ps 6:7"),
    ("bon-ssanct-maria-magdalena-s1", "apparatus:p557-3", "p557-3", "Ps 56:4", "Ps 56:5",
     "p. 557 n. 3 prints `Ps. 56, 4`; the body quotes `acuunt dentes suos in sagittas`, Ps 56:5"),
    ("bon-ssanct-maria-magdalena-s1", "apparatus:p557-6", "p557-6", "Ps 41:1", "Ps 41:2",
     "p. 557 n. 6 prints `Ps. 41, 1. 3`; the body quotes `Quemadmodum desiderat cervus`, Ps 41:2"),
    ("bon-ssanct-dominicus", "apparatus:p564-8", "p564-8", "Ps 35:9", "Ps 35:10",
     "p. 564 n. 8 prints `Ps. 35, 9`; the body quotes `Apud te est fons vitae`, Ps 35:10"),
    ("bon-ssanct-laurentius", "apparatus:p567-2", "p567-2", "Ps 111:8", "Ps 111:9",
     "p. 567 n. 2 prints `Ps. 111, 8`; the body quotes `dispersit, dedit pauperibus`, Ps 111:9"),
    ("bon-ssanct-marcus-s1", "apparatus:p521-7", "p521-7", "Ps 45:4", "Ps 45:5",
     "p. 521 n. 7 prints `Psalm. 45, 4`; the body quotes `sanctificavit tabernaculum suum Altissimus`, Ps 45:5"),
    ("bon-ssanct-philippus-iacobus", "apparatus:p533-2", "p533-2", "Ps 54:21", "Ps 54:22",
     "p. 533 n. 2 prints `Ps. 54, 21`; the body quotes `Molliti sunt sermones eius super oleum`, Ps 54:22"),
    ("bon-ssanct-philippus-iacobus", "apparatus:p533-6", "p533-6", "Ps 4:7", "Ps 4:8",
     "p. 533 n. 6 prints `Ps. 4, 7`; the body quotes `A fructu frumenti, vini et olei sui multiplicati sunt`, Ps 4:8"),
    ("bon-ssanct-philippus-iacobus", "apparatus:p533-10", "p533-10", "Ps 88:20", "Ps 88:21",
     "p. 533 n. 10 prints `Psalm. 88, 20`; the body quotes `Inveni David servum meum`, Ps 88:21"),
    ("bon-ssanct-antonius", "apparatus:p536-4", "p536-4", "Ps 9:9", "Ps 9:10",
     "p. 536 n. 4 prints `Psalm. 9, 9`; the body quotes `Et factus est refugium pauperi`, Ps 9:10"),
    ("bon-ssanct-antonius", "apparatus:p536-8", "p536-8", "Ps 21:26", "Ps 21:27",
     "p. 536 n. 8 prints `Psalm. 21, 26`; the body quotes `Edent pauperes et saturabuntur`, Ps 21:27"),
    ("bon-ssanct-antonius", "apparatus:p538-4", "p538-4", "Ps 41:4", "Ps 41:5",
     "p. 538 n. 4 prints `Ps. 41, 4`; the body quotes `In voce exsultationis et confessionis`, Ps 41:5"),
    ("bon-ssanct-antonius", "apparatus:p538-5", "p538-5", "Ps 20:2", "Ps 20:3",
     "p. 538 n. 5 prints `Ps. 20, 2. seq.`; the body quotes `Desiderium animae eius tribuisti ei`, Ps 20:3-4"),
    ("bon-ssanct-petrus-paulus-s1", "apparatus:p547-10", "p547-10", "Ps 103:16", "Ps 103:15",
     "p. 547 n. 10 prints `Psalm. 103, 16`; the body quotes `Ut exhilaret faciem in oleo`, Ps 103:15"),
    ("bon-ssanct-petrus-paulus-s1", "apparatus:p548-7", "p548-7", "4Reg 3:24", "4Reg 2:24",
     "p. 548 n. 7 prints `IV. Reg. 3, 24`; the body quotes `Eliseus maledixit pueris, et duo ursi`, 4Reg 2:24"),
    ("bon-ssanct-petrus-paulus-s1", "apparatus:p548-9", "p548-9", "Ps 88:20", "Ps 88:21",
     "p. 548 n. 9 prints `Ps. 88, 20`; the body quotes `Inveni David, servum meum`, Ps 88:21"),
    ("bon-ssanct-stephanus-s1", "latin_body", "p480-3", "Rom 2:1", "Rom 5:1",
     "p. 480 prints `ad Romanos secundo`; the verse quoted is `Iustificati ex fide, pacem habeamus`, Rom 5:1-2"),
    ("bon-ssanct-stephanus-s1", "latin_body", "p481-2", "Eccli 47:1", "Eccli 46:1",
     "p. 481 prints `Ecclesiastici quadragesimo septimo`; the verse quoted is `Fortis in bello Iesus Nave`, Eccli 46:1-2 (so p. 484)"),
    ("bon-ssanct-stephanus-s4", "apparatus:p489-12", "p489-12", "Ps 8:5", "Ps 8:6",
     "p. 489 n. 12 prints `Psalm. 8, 5`; the body quotes `Gloria et honore coronasti eum`, Ps 8:6 (so p. 487 n. 10)"),
    ("bon-ssanct-stephanus-s11", "apparatus:p492-6", "p492-6", "Ps 50:13", "Ps 50:14",
     "p. 492 n. 6 prints `Ps. 50, 13`; the body quotes `Spiritu principali confirma me`, Ps 50:14"),
    ("bon-ssanct-nicolaus", "latin_body", "p475-1", "Tob 12:18", "Tob 12:8",
     "p. 475 n. 1 prints `Vers. 18`; the body quotes `Bona est oratio cum ieiunio et eleemosyna`, Tob 12:8"),
    ("bon-ssanct-agnes-s1", "apparatus:p501-10", "p501-10", "Ps 72:27", "Ps 72:28",
     "p. 501 n. 10 prints `Ps. 72, 27`; the body quotes `Mihi adhaerere Deo bonum est`, Ps 72:28"),
    ("bon-ssanct-agnes-s1", "apparatus:p504-8", "p504-8", "Ps 33:8", "Ps 33:9",
     "p. 504 n. 8 prints `Psalm. 33, 8`; the body quotes `Gustate et videte, quoniam suavis est Dominus`, Ps 33:9"),
    ("bon-ssanct-ioannes-evangelista-s13", "apparatus:p499-14", "p499-14", "Ps 51:8", "Ps 51:10",
     "p. 499 n. 14 prints `Ps. 51, 8`; the body quotes `Ego autem, sicut oliva fructifera in domo Dei`, Ps 51:10"),
    ("bon-ssanct-andreas-s1", "apparatus:p465-2", "p465-2", "Ps 41:2", "Ps 41:3",
     "p. 465 n. 2 prints `Ps. 41, 2`; the body quotes `Sitivit anima mea ad Deum fortem vivum`, Ps 41:3"),
    ("bon-stemp-post-pentecosten-18-s1", "apparatus:p424-3", "p424-3", "Rom 14:2", "Rom 15:4",
     "p. 424 n. 3 prints `Rom. 14, 2`; the body quotes `scripta sunt, ad nostram doctrinam scripta sunt`, Rom 15:4"),
    ("bon-stemp-post-pentecosten-18-s3", "apparatus:p426-6", "p426-6", "Ps 86:2", "Ps 86:3",
     "p. 426 n. 6 prints `Psalm. 86, 2`; the body quotes `Gloriosa dicta sunt de te, civitas Dei`, Ps 86:3"),
    ("bon-stemp-post-pentecosten-13-s1", "apparatus:p405-5", "p405-5", "Ps 43:3", "Ps 42:3",
     "p. 405 n. 5 prints `Ps. 43, 3`; the body quotes `adducat ... ad montem sanctum tuum`, Ps 42:3"),
    # chunk, section, anchor, target as filed, the passage meant, where recorded
    ("bon-sap-c1", "apparatus:p115-6", "p115-6", "Iob 6:2", "Iob 6:25",
     "ruling 37 — p. 115 n. 6 prints `Iob 6, 2`"),
    ("bon-sap-c3", "apparatus:p126-1", "p126-1", "Iob 24:19", "Iob 5:19",
     "ruling 57/C2 — p. 126 n. 1 prints `Iob 24, 19`"),
    ("bon-sap-c5", "latin_body", "p140-3", "1Cor 12:30", "1Cor 12:31",
     "ruling 57/C2 — body `ad Corinthios duodecimo` + n. 3 `Vers. 30`"),
    ("bon-sap-c11", "latin_body", "", "Prov 16", "Prov 24:16",
     "ruling 57/C2 — body p. 180 `Proverbiorum decimo sexto` (n. 9 gives 24, 16)"),
    ("bon-sap-c16", "latin_body", "p213-4", "Eccli 11:3", "Eccle 11:3",
     "ruling 48 — body p. 213 `Ecclesiastici undecimo` for Ecclesiastes"),
    ("bon-sap-c18", "latin_body", "p226-5", "Ezech 20:30", "Ezech 22:30",
     "ruling 48 — body p. 226 `Ezechielis vigesimo` + n. 5 `Vers. 30`"),
    # Vol VI rulings 126 / 145 (the p. 634 Collationes work-close gate): the
    # Collationes in Ioannem's nine and the Ioannem rows queued at rulings 103 / 113.
    ("bon-cioan-c1", "apparatus:p537-6", "p537-6", "Ps 75:2", "Ps 75:3",
     "ruling 126 — p. 537 n. 6 prints `Ps. 75, 2` (the title verse)"),
    ("bon-cioan-c4", "apparatus:p556-1", "p556-1", "Luc 16:10", "Luc 16:19",
     "ruling 126 — p. 556 n. 1 prints `Luc. 16, 10. seqq.`"),
    ("bon-cioan-c7", "apparatus:p571-1", "p571-1", "Exod 3:8", "Exod 23:8",
     "ruling 145 (W8) — p. 571 n. 1 prints `Exod. 3, 8.`"),
    ("bon-cioan-c8", "latin_body", "p574-4", "Ioan 8:26", "Ioan 8:16",
     "ruling 145 (W11) — body `Ioannis octavo` + n. 4 `Vers. 26.`"),
    ("bon-cioan-c9", "apparatus:p580-4", "p580-4", "Ps 39:2", "Ps 39:3",
     "ruling 145 (W14) — p. 580 n. 4 prints `Ps. 39, 2`"),
    ("bon-cioan-c10", "apparatus:p583-9", "p583-9", "Ps 79:1", "Ps 79:2",
     "ruling 145 (W17) — p. 583 n. 9 prints `Psalm. 79, 1.`"),
    ("bon-cioan-c11", "apparatus:p590-8", "p590-8", "Ps 115:5", "Ps 115:15",
     "ruling 145 (W20) — p. 590 n. 8 prints `Ps. 115, 5.`"),
    ("bon-cioan-c13", "apparatus:p598-2", "p598-2", "Ps 44:3", "Ps 44:4",
     "ruling 145 (W26) — p. 598 n. 2 prints `Ps. 44, 3`"),
    ("bon-cioan-c20", "apparatus:p622-4", "p622-4", "Isai 32:17", "Isai 32:18",
     "ruling 145 (W49) — p. 622 n. 4 prints `Sequitur Isai. 32, 17.`"),
    ("bon-ioan-c17-v20-23", "apparatus:p474-9", "p474-9", "Gal 3:18", "Gal 3:28",
     "ruling 113/145 — p. 474 n. 9 prints `Gal. 3, 18`"),
    ("bon-ioan-c18-v4-12", "apparatus:p481-8", "p481-8", "Act 3:3", "Act 4:3",
     "ruling 113/145 — p. 481 n. 8 prints `Act. 3, 3`"),
    ("bon-ioan-c20-v26-31", "apparatus:p518-11", "p518-11", "2Cor 15:53", "1Cor 15:53",
     "ruling 113/145 — p. 518 n. 11 prints `II. Cor. 15, 53`"),
    ("bon-ioan-c11-v1-6", "apparatus:p397-9", "p397-9", "Luc 8:7", "Luc 8:2",
     "ruling 103/145 — p. 397 n. 9 prints `Luc. 8, 7`"),
    ("bon-ioan-c13-v21-30", "apparatus:p432-9", "p432-9", "bon-ioan-c14-v1-14",
     "bon-ioan-c13-v21-30",
     "ruling 103/145 — p. 432 n. 9's page cross-reference lands in the wrong chunk "
     "(the passage meant is p. 430 n. 7)"),
    # Vol VIII ruling 123 (the Opusc. IV De quinque festivitatibus work-close gate).
    ("bon-fest-add2", "apparatus:p97-4", "p97-4", "Marc 66:22", "Marc 6:22",
     "ruling 123 — p. 97 n. 4 prints `Marc. 66, 22`"),
    # Vol VIII ruling 245 (the Opusc. VIII De sex alis Seraphim work-close gate).
    ("bon-alis-c1-2", "latin_body", "p131-3", "1Tim 3:13", "1Tim 3:14",
     "ruling 245 — body `ad Timotheum tertio` + n. 3 `Vers. 13. 14.`"),
    # Vol VIII ruling 319 (the Opusc. X Vitis mystica Gate A). p. 167 n. 3 `Psalm. 18, 6`
    # (→ Ps 44:3) waits for J-36: its note carries two `Ps 18:6` records.
    ("bon-vit-c3-4", "apparatus:p163-5", "p163-5", "Col 3:7", "Col 3:3",
     "ruling 319 — p. 163 n. 5 prints `Col. 3, 7`"),
    ("bon-vit-c3-4", "apparatus:p166-5", "p166-5", "Matth 27:25", "Matth 27:26",
     "ruling 319 — p. 166 n. 5 prints `Matth. 27, 25`"),
    # Vol VIII ruling 343 (the Opusc. X Gate B).
    ("bon-vit-add6-n160-177", "apparatus:p228-15", "p228-15", "2Cor 1:27", "2Cor 11:27",
     "ruling 343 — p. 228 n. 15 prints `II. Cor. 1, 27`"),
    ("bon-stemp-post-pentecosten-2-s3", "apparatus:p364-4", "p364-4", "Ioan 7:22", "Luc 7:22",
     "p. 364 n. 4 prints `Ioan. 7, 22`; the body reads `Lucae septimo: Caeci vident`"),
    ("bon-stemp-post-pentecosten-8-s1", "apparatus:p387-1", "p387-1", "Prov 8:21", "Prov 18:21",
     "p. 387 n. 1 prints `Prov. 8, 21`; the body quotes `mors et vita in manu linguae`, Prov 18:21"),
    # Vol IX ruling 29 (standing rule): the text keeps the printed number, the index names the verse quoted.
    # Each was compared with the Clementine text, 2026-12-22.
    ("bon-stemp-nativitas-domini-s2", "latin_body", "p110-6", "Gen 2:33", "Gen 2:23",
     "Vol IX ruling 29 — p. 110 n. 6 prints `Vers. 33`"),
    ("bon-stemp-nativitas-domini-s8", "latin_body", "p116-3", "Cant 2:14", "Cant 2:12",
     "Vol IX ruling 29 — p. 116 n. 3 prints `Vers. 14`"),
    ("bon-stemp-quadragesima-1-s1", "apparatus:p206-7", "p206-7", "1Tim 4:18", "1Tim 4:8",
     "Vol IX ruling 29 — p. 206 n. 7 prints `I. Tim. 4, 18`"),
    ("bon-stemp-post-pascha-2-s5", "apparatus:p304-3", "p304-3", "Rom 2:23", "Rom 3:23",
     "Vol IX ruling 29 — p. 304 n. 3 prints `Rom. 2, 23`"),
    ("bon-stemp-post-pascha-3-s1", "apparatus:p307-4", "p307-4", "Cant 2:6", "Cant 2:12",
     "Vol IX ruling 29 — p. 307 n. 4 prints `Cant. 2, 6`"),
    ("bon-stemp-post-pascha-3-s1", "apparatus:p307-7", "p307-7", "Gal 5:17", "Gal 6:17",
     "Vol IX ruling 29 — p. 307 n. 7 prints `Gal. 5, 17`"),
    ("bon-stemp-post-pascha-3-s1", "apparatus:p308-1", "p308-1", "Ps 29:11", "Ps 29:12",
     "Vol IX ruling 29 — p. 308 n. 1 prints `Ps. 29, 11`"),
    ("bon-stemp-ascensio-s4", "apparatus:p320-4", "p320-4", "Gal 9:26", "Gal 4:26",
     "Vol IX ruling 29 — p. 320 n. 4 prints `Gal. 9, 26`"),
    ("bon-stemp-ascensio-s9", "latin_body", "p327-3", "Matth 22:22", "Matth 22:4",
     "Vol IX ruling 29 — p. 327 n. 3 prints `Vers. 22`"),
    ("bon-stemp-post-pascha-2-s4", "apparatus:p302-12", "p302-12", "Ps 76:20", "Ps 76:21",
     "Vol IX ruling 29 — p. 302 n. 12 prints `Psalm. 76, 20`"),
    ("bon-stemp-coena-domini-s5", "apparatus:p257-8", "p257-8", "Ioan 18:5", "Ioan 13:5",
     "Vol IX ruling 29 — p. 257 n. 8 prints `Ioan. 18, 5`"),
    ("bon-stemp-coena-domini-s5", "apparatus:p257-1", "p257-1", "Eccle 10:18", "Eccle 10:17",
     "Vol IX ruling 29 — p. 257 n. 1 prints `Cap. 10, 18`"),
    ("bon-stemp-coena-domini-s5", "apparatus:p257-2", "p257-2", "Esth 2:17", "Esth 2:18",
     "Vol IX ruling 29 — p. 257 n. 2 prints `Cap. 2, 17`"),
    ("bon-stemp-coena-domini-s5", "apparatus:p257-7", "p257-7", "Isai 28:13", "Isai 28:12",
     "Vol IX ruling 29 — p. 257 n. 7 prints `Cap. 28, 13`"),
    ("bon-stemp-dominica-de-passione-s3", "latin_body", "p240-11", "Ioan 8:15", "Ioan 8:17",
     "Vol IX ruling 29 — p. 240 n. 11 prints `Vers. 15`"),
    ("bon-stemp-sexagesima", "apparatus:p200-6", "p200-6", "Eccli 39:14", "Eccli 39:17",
     "Vol IX ruling 29 — p. 200 n. 6 prints `Eccli. 39, 14`"),
    ("bon-stemp-epiphania-s21", "apparatus:p170-13", "p170-13", "Ps 35:16", "Ps 35:10",
     "Vol IX ruling 29 — p. 170 n. 13 prints `Ps. 35, 16`"),
    ("bon-stemp-epiphania-s3", "apparatus:p161-4", "p161-4", "Matth 13:43", "Matth 13:46",
     "Vol IX ruling 29 — p. 161 n. 4 prints `Matth. 13, 43`"),
    ("bon-stemp-vigilia-nativitatis-s12", "apparatus:p101-10", "p101-10", "Rom 9:29", "Rom 9:28",
     "Vol IX ruling 29 — p. 101 n. 10 prints `Rom. 9, 29`"),
    ("bon-stemp-vigilia-nativitatis-s1", "apparatus:p88-11", "p88-11", "Luc 1:21", "Matth 1:21",
     "Vol IX ruling 29 — p. 88 n. 11 prints `Luc. 1, 21`"),
    ("bon-stemp-adventus-4-s6", "latin_body", "p81-18", "Malach 3:19", "Malach 3:18",
     "Vol IX ruling 29 — p. 81 n. 18 prints `Vers. 19`"),
    ("bon-stemp-adventus-3-s1", "apparatus:p58-1", "p58-1", "Gen 3:9", "Gen 2:9",
     "Vol IX ruling 29 — p. 58 n. 1 prints `Gen. 3, 9`"),
    ("bon-stemp-adventus-3-s2", "apparatus:p61-7", "p61-7", "Gen 27:13", "Gen 37:13",
     "Vol IX ruling 29 — p. 61 n. 7 prints `Gen. 27, 13`"),
    ("bon-stemp-adventus-3-s13", "apparatus:p72-3", "p72-3", "Ps 35:9", "Ps 35:10",
     "Vol IX ruling 29 — p. 72 n. 3 prints `Psalm. 35, 9`"),
    ("bon-stemp-post-pentecosten-1-s2", "apparatus:p351-5", "p351-5", "Matth 25:43", "Matth 25:36",
     "Vol IX ruling 29 — p. 351 n. 5 prints `Matth. 25, 43`"),
    ("bon-stemp-post-pentecosten-22-s1", "apparatus:p441-5", "p441-5", "Ps 17:35", "Ps 17:36",
     "Vol IX ruling 29 — p. 441 n. 5 prints `Ps. 17, 35`"),
    ("bon-stemp-post-pentecosten-24-s1", "apparatus:p454-5", "p454-5", "Ps 138:15", "Ps 138:16",
     "Vol IX ruling 29 — p. 454 n. 5 prints `Psalm. 138, 15`"),
    ("bon-stemp-post-pentecosten-24-s5", "apparatus:p456-1", "p456-1", "Ps 35:9", "Ps 35:10",
     "Vol IX ruling 29 — p. 456 n. 1 prints `Psalm. 35, 9`"),
    ("bon-stemp-post-pentecosten-24-s6", "apparatus:p459-6", "p459-6", "Ps 20:10", "Ps 20:11",
     "Vol IX ruling 29 — p. 459 n. 6 prints `Psalm. 20, 10`"),
    ("bon-stemp-pentecoste-s9", "latin_body", "", "2Reg 33", "2Reg 23:6",
     "Vol IX ruling 29 — the body prints `secundi Regum trigesimo tertio`"),
]


# D1 + (4) (rulings 94 / 103 / 113 / 147; resolver session 2026-11-07, per-site): a bare
# `ibid.` / `loc. cit.` that the generic walk bound ACROSS A NOTE BOUNDARY to the previous
# note's last locus, when the anaphor's OWN note names its source before it. Every row was read
# against the note text; the table is explicit on purpose (a per-site judgement, not a rule) and
# is checked for staleness exactly like PRINTED_SLIPS.
#   "unbind"   the note's own author / title / work (`August., loc. cit.`, `In Ioan. Evang.
#              tr. 80. n. 3; ibid.`) is the antecedent, which is not a ledger locus: the record
#              goes back to `unresolvable`. NEVER a guess.
#   "retarget" `II. Sent. lit. Magistri, d. XV. c. 7, et ibid. Comment. a. 2. q. 3` names its own
#              locus (the Commentary on the same book and distinction).
D1_SITES = [
    ("bon-sent-IV-d10-p1-a1-q1", "apparatus:p217-10", "loc. cit.", "unbind-all"),  # Innocent III
    ("bon-sent-II-d13-a3-q1", "apparatus:p326-5", "loc. cit.", "unbind-all"),  # Augustine
    ("bon-sent-II-d28-a2-q3", "apparatus:p690-1", "ibid.", "unbind-all"),  # Bernard, On Grace and Free Choice
    ("bon-sent-IV-d11-p1-a1-q5", "apparatus:p249-12", "ibid.", "unbind-all"),  # the same work of Aristotle
    ("bon-sent-IV-d15-p2-a2-q2", "apparatus:1", "ibid.", "unbind-all"),  # Anselm, not 2 Cor 4
    ("bon-sent-IV-d15-p2-a2-q2", "apparatus:12", "ibid.", "unbind-all"),  # Gregory, Moralia
    ("bon-sent-IV-d17-p1-a2-q4", "apparatus:p432-4", "ibid.", "unbind-all"),  # the work of Augustine or Bernard just quoted
    ("bon-sent-I-d5-littera", "apparatus:38", "ibid", "unbind-all"),  # Augustine, Contra Maximinum
    ("bon-sent-I-d5-littera", "apparatus:p110-2", "ibid.", "unbind-all"),  # Augustine, De fide et symbolo
    ("bon-sent-I-d43-littera", "apparatus:7", "loc. cit.", "unbind-all"),  # Enchiridion
    ("bon-sent-IV-d16-p1-littera", "apparatus:5", "ibid.", "unbind-all"),  # Gratian and Augustine
    ("bon-sent-III-d9-a1-q1", "apparatus:2", "loc. cit.", "unbind-all"),  # Augustine on Ps. 98
    ("bon-sent-III-d9-a1-q1", "apparatus:5", "ibid.", "unbind-all"),  # the work named in the note before
    ("bon-sent-I-d44-a1-q2", "apparatus:p785-2", "ibid.", "unbind-all"),  # Aristotle, Ethics
    ("bon-sdiv-varii-s1", "apparatus:p723-1", "ibid.", "unbind-all"),  # `ibid. cod. ...` in the list of manuscripts is the same library, not Mich 6
    ("bon-sbmv-annuntiatio-s2", "latin_body", "ibid", "unbind-all"),  # `possent ibidem mutuo confoveri` is the adverb; `ratio ibidem redditur` is Eccli 9:5, already recorded from p661-8
    ("bon-sbmv-annuntiatio-s2", "apparatus:p666-7", "ibid.", "unbind"),  # Gregory on Ezechiel, not Isai 33
    ("bon-ars-n30-41", "apparatus:p16-24", "loc. cit.", "unbind"),  # Augustine, On Christian Doctrine IV, not Sap 6
    ("bon-ars-n30-41", "apparatus:p17-1", "loc. cit.", "unbind"),  # Augustine, On Christian Doctrine IV
    ("bon-ars-n30-41", "apparatus:p17-1", "ibid.", "unbind"),  # Augustine, On Christian Doctrine IV
    ("bon-sbmv-purificatio-s2", "latin_body", "ibid", "retarget", "Num 19:9"),  # `sicut ibidem dicitur` is the book of Numbers just quoted (p645-2), not 1 Tim 4
    ("bon-ssanct-dies-animarum-s1", "latin_body", "ibid", "retarget", "Act 11:24"),  # `et de Barnaba, ibidem` is the Acts (p606-6), not 2 Cor 11
    ("bon-ssanct-dies-animarum-s2", "latin_body", "ibid", "unbind"),  # `in Aegypto mortui et ibidem ... sepulti` is the adverb, not 2 Reg 14
    ("bon-ssanct-franciscus-s5", "apparatus:p593-7", "ibid.", "unbind"),  # Acta Sanctorum, life of Ignatius, not Eph 2
    ("bon-ssanct-laurentius", "apparatus:p566-2", "ibid", "unbind"),  # Surius, not James
    ("bon-ssanct-laurentius", "apparatus:p569-3", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-laurentius", "apparatus:p569-3", "ibid", "unbind"),  # Surius
    ("bon-ssanct-laurentius", "apparatus:p568-9", "ibid", "retarget", "Iudic 7:3"),  # `ibidem v. 3. et 7.` is Judges 7, not 1 Cor 11
    ("bon-ssanct-maria-magdalena-s2", "latin_body", "ibid", "retarget", "Eccli 40:20"),  # `Et ibidem dicitur: Vinum et musica` is Ecclesiasticus (p559-10), not Luke 7
    ("bon-ssanct-philippus-iacobus", "apparatus:p532-3", "ibid.", "unbind"),  # Aristotle, Meteorology IV
    ("bon-ssanct-philippus-iacobus", "apparatus:p531-2", "ibid.", "unbind"),  # Boethius, Consolation
    ("bon-ssanct-petrus-paulus-s3", "latin_body", "ibid", "unbind-all"),  # Matth 4:18-22 (in p553-7) and `et ibidem: Cupio dissolvi`, Phil 1:23 (in p554-5), not Matth 8
    ("bon-ssanct-vincentius", "apparatus:p512-8", "ibid.", "unbind"),  # Gregory, Moralia VI, not John 12,24
    ("bon-ssanct-mathias-s2", "latin_body", "ibid", "retarget", "Prov 24:30"),  # `dicitur ibidem: Per agrum hominis pigri` follows Proverbs 12 (p519-2), not Gen 1
    ("bon-ssanct-marcus-s1", "apparatus:p520-3", "ibid", "unbind"),  # Baronius, Annales
    ("bon-ssanct-agnes-s1", "apparatus:p503-4", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-agnes-s1", "apparatus:p505-6", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-agnes-s1", "apparatus:p505-9", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-agnes-s2", "apparatus:p507-2", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-agnes-s2", "apparatus:p508-2", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-agnes-s2", "apparatus:p508-3", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-agnes-s2", "apparatus:p508-7", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-ioannes-evangelista-s7", "apparatus:p498-2", "loc. cit.", "unbind"),  # Abdias
    ("bon-ssanct-agnes-s2", "latin_body", "ibid", "unbind-all"),  # `gloriatur ibidem: Ego murus` is Cant 8:10 (p506-5), `dicebat ibidem` Cant 2:14 (p509-1); the notes carry both
    ("bon-ssanct-agnes-s2", "apparatus:p506-4", "loc. cit.", "unbind"),  # Surius for the feast of S. Agnes
    ("bon-ssanct-stephanus-s14", "latin_body", "ibid", "unbind-all"),  # Augustine, City of God XXII, not Acts 6
    ("bon-ssanct-stephanus-s14", "apparatus:p494-9", "ibid.", "unbind"),  # City of God XXII, not p. 487
    ("bon-ssanct-stephanus-s14", "apparatus:p494-11", "ibid.", "unbind"),  # Lucian's letter, not p. 483
    ("bon-ssanct-andreas-s2", "apparatus:p471-8", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-andreas-s1", "apparatus:p463-2", "ibid.", "unbind"),  # `Prothema habetur ibid. c. 15, 4` is Proverbs 15, not the page of p463-1; the body carries it
    ("bon-ssanct-nicolaus", "apparatus:p473-3", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-nicolaus", "apparatus:p476-3", "loc. cit.", "unbind"),  # Mone, Hymni latini
    ("bon-ssanct-nicolaus", "apparatus:p476-4", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-nicolaus", "apparatus:p476-5", "loc. cit.", "unbind"),  # Mone
    ("bon-ssanct-nicolaus", "apparatus:p478-2", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-andreas-s1", "apparatus:p464-2", "loc. cit.", "unbind"),  # Surius, Vitae Sanctorum
    ("bon-ssanct-andreas-s1", "apparatus:p465-3", "loc. cit.", "unbind"),  # Surius
    ("bon-ssanct-andreas-s1", "apparatus:p467-3", "loc. cit.", "unbind"),  # Surius
    ("bon-stemp-post-pentecosten-12-s1", "apparatus:p399-2", "ibid.", "unbind"),  # `Bonav., ibid. dub. II. et III.` is II Sent. d. 17, not Exod 3,8
    ("bon-stemp-post-pentecosten-14-s1", "latin_body", "ibid", "unbind"),  # `ibidem: Quid cunctamur` is Augustine, Confessions VI, not Proverbs 2
    ("bon-stemp-post-pentecosten-9-s2", "latin_body", "ibid", "unbind"),  # `et ibidem: Intret in conspectu tuo` is Psalm 87, not 1 Peter 4,7; p391-7 carries it
    ("bon-stemp-pentecoste-s10", "apparatus:p346-2", "ibid.", "unbind"),  # the opusculum de Triplici Via, not Isa 4,4
    ("bon-stemp-resurrectio-s3", "latin_body", "ibid", "unbind"),  # `sequitur ibidem decimo quinto` is 2 Kings 15, not 14; p278-12 carries both
    ("bon-stemp-coena-domini-s1", "apparatus:p249-4", "ibid", "unbind"),
    ("bon-ioan-c10-v22-42", "apparatus:p393-13", "ibid.", "unbind"),
    ("bon-ioan-c11-v1-6", "apparatus:p395-5", "ibid.", "unbind"),
    ("bon-ssanct-ioannes-evangelista-s14", "apparatus:p501-2", "loc. cit.", "unbind"),
    ("bon-ssanct-ioannes-evangelista-s14", "apparatus:p501-3", "loc. cit.", "unbind"),
    ("bon-ioan-c12-v20-23", "apparatus:p417-6", "loc. cit.", "unbind"),
    ("bon-ioan-c12-v36-50", "apparatus:p424-4", "loc. cit.", "unbind"),
    ("bon-ioan-c13-v21-30", "apparatus:p431-9", "loc. cit.", "unbind"),
    ("bon-ioan-c14-v1-14", "apparatus:p436-7", "ibid.", "unbind"),
    ("bon-ioan-c14-v1-14", "apparatus:p439-2", "ibid.", "unbind"),
    ("bon-ioan-c14-v1-14", "apparatus:p440-2", "ibid.", "unbind"),
    ("bon-ioan-c15-v1-11", "apparatus:p448-11", "loc. cit.", "unbind"),
    ("bon-ioan-c15-v1-11", "apparatus:p449-13", "ibid.", "unbind"),
    ("bon-ioan-c16-v23-33", "apparatus:p466-4", "ibid.", "unbind"),
    ("bon-ioan-c16-v5-15", "apparatus:p460-2", "loc. cit.", "unbind"),
    ("bon-ioan-c17-v24-26", "apparatus:p476-5", "loc. cit.", "unbind"),
    ("bon-ioan-c18-v13-23", "apparatus:p484-6", "loc. cit.", "unbind"),
    ("bon-ioan-c18-v24-27", "apparatus:p485-6", "ibid.", "unbind"),
    ("bon-ioan-c18-v28-32", "apparatus:p487-5", "ibid.", "unbind"),
    ("bon-ioan-c18-v4-12", "apparatus:p480-7", "ibid.", "unbind"),
    ("bon-ioan-c19-v16-27", "apparatus:p498-7", "ibid.", "unbind"),
    ("bon-ioan-c19-v16-27", "apparatus:p499-6", "loc. cit.", "unbind"),
    ("bon-ioan-c2-v12-17", "apparatus:p274-10", "loc. cit.", "unbind"),
    ("bon-ioan-c2-v12-17", "apparatus:p274-13", "loc. cit.", "unbind"),
    ("bon-ioan-c2-v18-25", "apparatus:p277-9", "loc. cit.", "unbind"),
    ("bon-ioan-c20-v1-9", "apparatus:p506-11", "loc. cit.", "unbind"),
    ("bon-ioan-c20-v10-18", "apparatus:p510-8", "loc. cit.", "unbind"),
    ("bon-ioan-c20-v19-25", "apparatus:p513-7", "loc. cit.", "unbind"),
    ("bon-ioan-c20-v19-25", "apparatus:p513-8", "ibid.", "unbind"),
    ("bon-ioan-c3-v13-16", "apparatus:p283-7", "loc. cit.", "unbind"),
    ("bon-ioan-c3-v3-12", "apparatus:p281-3", "loc. cit.", "unbind"),
    ("bon-ioan-c4-v43-54", "apparatus:p303-4", "loc. cit.", "unbind"),
    ("bon-ioan-c4-v43-54", "apparatus:p303-6", "loc. cit.", "unbind"),
    ("bon-ioan-c6-v10-13", "apparatus:p322-6", "loc. cit.", "unbind"),
    ("bon-ioan-c6-v14-21", "apparatus:p324-5", "ibid.", "unbind"),
    ("bon-ioan-c6-v60-72", "apparatus:p338-7", "loc. cit.", "unbind"),
    ("bon-ioan-c8-v12-20", "apparatus:p357-9", "loc. cit.", "unbind"),
    ("bon-ioan-c8-v21-30", "apparatus:p362-11", "loc. cit.", "unbind"),
    ("bon-ioan-c8-v21-30", "apparatus:p362-11", "ibid.", "unbind"),
    ("bon-ioan-c8-v37-50", "apparatus:p368-5", "loc. cit.", "unbind"),
    ("bon-ioan-c8-v51-59", "apparatus:p371-11", "loc. cit.", "unbind"),
    ("bon-ioan-c9-v12-34", "apparatus:p379-14", "ibid.", "unbind"),
    ("bon-cioan-c1", "apparatus:p541-6", "ibid.", "unbind"),
    ("bon-ioan-c14-v15-24", "apparatus:p442-4", "loc. cit.", "unbind"),
    ("bon-ioan-c10-v11-21", "apparatus:p389-10", "ibid.", "retarget", "bon-sent-III-d2-a3-q1"),
    ("bon-ioan-c20-v19-25", "apparatus:p515-3", "ibid.", "retarget", "bon-sent-IV-d19-a1-q2"),
    ("bon-ioan-c5-v10-18", "apparatus:p308-11", "ibid.", "retarget", "bon-sent-II-d15-a2-q3"),
    ("bon-ioan-c8-v37-50", "apparatus:p368-8", "ibid.", "retarget", "bon-sent-II-d3-p2-a1-q1"),
    # Ruling 156 (Wilson, 2026-11-07): the 19 UNCERTAIN sites. 15 unbound (source not named in the
    # note / coordinate ibid.); 4 retargeted to the chunk the note itself names (John 14:9, 7:39, 1:42; Eccl. 9:1).
    ("bon-ioan-c11-v7-32", "apparatus:p400-3", "ibid.", "unbind"),
    ("bon-ioan-c17-v1-5", "apparatus:p468-1", "ibid.", "unbind"),
    ("bon-ioan-c17-v12-19", "apparatus:p473-5", "ibid.", "unbind"),
    ("bon-ioan-c17-v6-11", "apparatus:p470-5", "ibid.", "unbind"),
    ("bon-ioan-c18-v33-38", "apparatus:p489-5", "ibid", "unbind"),
    ("bon-ioan-c19-v1-16", "apparatus:p490-11", "ibid.", "unbind"),
    ("bon-ioan-c20-v19-25", "apparatus:p512-6", "ibid.", "unbind"),
    ("bon-ioan-c20-v19-25", "apparatus:p514-4", "ibid.", "unbind"),
    ("bon-ioan-c21-v18-23", "apparatus:p527-7", "ibid.", "unbind"),
    ("bon-ioan-c21-v9-14", "apparatus:p524-7", "ibid.", "unbind"),
    ("bon-ioan-c5-v31-39", "apparatus:p314-10", "loc. cit.", "unbind"),
    ("bon-ioan-c6-v41-52", "apparatus:p329-11", "ibid.", "unbind"),
    ("bon-ioan-c8-v12-20", "apparatus:p360-9", "ibid.", "unbind"),
    ("bon-ioan-c8-v51-59", "apparatus:p372-5", "ibid.", "unbind"),
    ("bon-ioan-prooem", "apparatus:p241-3", "ibid", "unbind"),
    ("bon-ioan-c12-v36-50", "apparatus:p424-6", "ibid.", "retarget", "bon-ioan-c14-v1-14"),
    ("bon-ioan-c3-v22-26", "apparatus:p286-10", "ibid.", "retarget", "bon-ioan-c7-v32-39"),
    ("bon-ioan-c21-v15-17", "apparatus:p525-7", "ibid.", "retarget", "bon-ioan-c1-v35-42"),
    ("bon-ioan-c21-v18-23", "apparatus:p528-11", "ibid.", "retarget", "bon-eccl-c9-v1-3"),
    # `Vers. 12. Loci duo, qui sequuntur, sunt ibid. c. 12, 36. et 1, 12.` — the body's
    # `Ioannis octavo`[^p568-5], so John 12:36 (the D7 run had moved it to bon-hex-c9).
    ("bon-serm-s4", "apparatus:p568-5", "ibid.", "retarget", "Ioan 12:36"),
    # Vol VIII ruling 345 (the Opusc. X Gate B): p. 190 n. 8 `Nescio vos; cfr. 25, 12: …; ibid.
    # v. 41` — the bare `25, 12` makes no record, so the coordinate ibid. took `Matth. 7, 23`
    # (Matt. 7 has 29 verses). The bare continuation is J-37's test case.
    ("bon-vit-add1-3", "apparatus:p190-8", "ibid. v. 41", "retarget", "Matth 25:41"),
    # Vol IX: `Vers. 8. seq. Glossa ... ; cfr. ibid. Glossa ordinaria` is the note's own verse (body: II Thess. 2).
    ("bon-stemp-adventus-1-s9", "apparatus:p34-15", "ibid.", "retarget", "2Thess 2:8"),
    # Vol IX: the antecedent is the note's own Aristotle / Dionysius, not a verse.
    ("bon-stemp-adventus-3-s2", "apparatus:p59-12", "loc. cit.", "unbind"),
    ("bon-stemp-adventus-3-s11", "apparatus:p70-20", "ibid.", "unbind"),
    # Vol IX, In Nativitate Domini: the antecedent is the note's own Augustine / Aristotle, not a verse.
    ("bon-stemp-nativitas-domini-s1", "apparatus:p105-4", "ibid.", "unbind"),
    ("bon-stemp-nativitas-domini-s1", "apparatus:p106-2", "loc. cit.", "unbind"),
    ("bon-stemp-nativitas-domini-s4", "apparatus:p113-6", "loc. cit.", "unbind"),
    ("bon-stemp-nativitas-domini-s4", "apparatus:p113-8", "loc. cit.", "unbind"),
    # Vol IX: `ibid. c. N, v` names a new chapter of the body's book (Isaias, Isaias, John).
    ("bon-stemp-nativitas-domini-s3", "apparatus:p112-8", "ibid.", "retarget", "Isai 26:1"),
    ("bon-stemp-nativitas-domini-s3", "apparatus:p112-15", "ibid.", "retarget", "Isai 65:17"),
    ("bon-stemp-nativitas-domini-s5", "apparatus:p114-6", "ibid.", "retarget", "Ioan 14:6"),
    # p. 146 n. 3 `Cap. 4, 4. 5; sequitur ibid. c. 4, 6` is Galatians; the body's `Item, ibidem` on p. 146 is Mark 10, 15 (n. 8)
    ("bon-stemp-epiphania-s1", "apparatus:p146-3", "ibid.", "retarget", "Gal 4:6"),
    ("bon-stemp-epiphania-s1", "latin_body", "ibid", "retarget", "Marc 10:15"),
    # p. 192 nn. 5-7: `Loc. cit.` is Aristotle, Meteorologica, not the Eccle. 1, 7 of n. 4
    ("bon-stemp-post-epiphaniam-4-s5", "apparatus:p192-5", "loc. cit.", "unbind"),
    ("bon-stemp-post-epiphaniam-4-s5", "apparatus:p192-6", "loc. cit.", "unbind"),
    ("bon-stemp-post-epiphaniam-4-s5", "apparatus:p192-7", "loc. cit.", "unbind"),
    # Vol IX, Circumcisio Domini: `ibid. c. N, v` names a new chapter of the body's book (II Cor., Isaias).
    ("bon-stemp-circumcisio-s1", "apparatus:p139-5", "ibid.", "retarget", "2Cor 12:9"),
    ("bon-stemp-circumcisio-s3", "apparatus:p140-4", "ibid.", "retarget", "Isai 26:8"),
    # p. 348 n. 2 `C. Constat ex dictis [2], ibid.` is Gregory in the canon, not the Eph. 4, 32 of n. 1
    ("bon-stemp-post-pentecosten-1-s1", "apparatus:p348-2", "ibid.", "unbind"),
]


def apply_d1_sites(per_chunk, qa):
    n = 0
    for entry in D1_SITES:
        cid, sec, raw, action = entry[:4]
        hits = [r for r in per_chunk.get(cid, [])
                if r["section"] == sec and r["raw_text"] == raw and r["ibid_resolved"]]
        if action == "unbind-all" and hits:   # one wrong binding repeated through a paragraph
            for r in hits:
                r["class"], r["subclass"] = "crossref", "relative-bare"
                r["normalized_target"], r["confidence"], r["resolution"] = "", "", "unresolvable"
                r["ibid_resolved"], r["antecedent"] = "", ""
            n += 1
            continue
        if len(hits) != 1:
            qa.append((cid, sec, raw, f"⚠ D1_SITES entry matched {len(hits)} records (expected 1) "
                                      "— the table is stale; fix the entry, not the chunk"))
            continue
        r = hits[0]
        if action == "unbind":
            r["class"], r["subclass"] = "crossref", "relative-bare"
            r["normalized_target"], r["confidence"], r["resolution"] = "", "", "unresolvable"
            r["ibid_resolved"], r["antecedent"] = "", ""
        else:
            tgt = entry[4]
            r["ibid_resolved"] = "yes"
            r["antecedent"] = "D1 per-site: " + r["antecedent"][:40]
            r["normalized_target"] = tgt
            if tgt.startswith("bon-"):
                r["class"], r["confidence"], r["resolution"] = "crossref", "", "chunk"
                r["subclass"] = "anaphor->logical"
            else:
                r["class"], r["confidence"], r["resolution"] = "scripture", "B", "verse"
                r["subclass"] = "anaphor->body-ordinal"
        n += 1
    return n


def unbind_scholion_verses(rows):
    """A scholion's `loc. cit.` / `ibid.` means the commentator just named, never the last Scripture verse of the
    body above it. Such a binding stands only if the scholion cites that verse itself. (2026-12-23: 131 records.)"""
    own = {(r["chunk_id"], r["normalized_target"]) for r in rows
           if r["section"] == "scholion" and r["class"] == "scripture" and not r["subclass"].startswith("anaphor")}
    n = 0
    for r in rows:
        if (r["section"] == "scholion" and r["class"] == "scripture" and r["subclass"].startswith("anaphor->")
                and (r["chunk_id"], r["normalized_target"]) not in own):
            r["class"], r["subclass"] = "crossref", "relative-bare"
            r["normalized_target"], r["confidence"], r["resolution"] = "", "", "unresolvable"
            r["ibid_resolved"], r["antecedent"] = "", ""
            n += 1
    return n


def apply_printed_slips(rows):
    """Annotate (never correct) the C2 printed slips. Returns QA-note tuples."""
    notes = []
    for cid, sec, lab, filed, meant, why in PRINTED_SLIPS:
        hits = [r for r in rows if r["chunk_id"] == cid and r["section"] == sec
                and r["anchor_label"] == lab and r["normalized_target"] == filed]
        if len(hits) == 1 and str(hits[0]["volume"]) == "9":
            # Vol IX ruling 29 (Wilson, 2026-12-22): the text keeps the printed number, the index
            # names the verse quoted. Vols I-VIII stay as printed under ruling 57.
            hits[0]["normalized_target"], hits[0]["resolution"] = meant, "verse"
            notes.append((cid, sec, hits[0]["raw_text"],
                          f"printed slip, printed `{filed}`; indexed at the verse quoted, "
                          f"`{meant}` ({why})"))
        elif len(hits) == 1:
            notes.append((cid, sec, hits[0]["raw_text"],
                          f"printed slip, filed as printed at `{filed}`; the passage is "
                          f"`{meant}` ({why})"))
        else:
            notes.append((cid, sec, filed,
                          f"⚠ PRINTED_SLIPS entry matched {len(hits)} records (expected 1) "
                          f"— the table is stale; fix the entry, not the chunk"))
    return notes


# T3 / T8 / T4 (ruling 37): CROSS-REFERENCES that Quaracchi printed wrongly (or that resolve to
# a target which does not carry the cited note). Same class as PRINTED_SLIPS: the record is KEPT,
# `raw_text` as printed, and listed in the QA report's slips table — never retargeted, never
# emended. What changes is the verdict: `resolution` becomes `unresolvable` and the target is
# blanked, so a standing `forward` / `dangling` / wrong `chunk` edge is retired by a recorded reason.
# Keyed narrowly: (chunk, section, raw_text) must match EXACTLY ONE record, else it is reported stale.
CROSSREF_SLIPS = [
    ("bon-sent-IV-d10-p1-a1-q3", "scholion", "tom. II. pag. 812",
     "A page of the *Summa* of Galitius, not of our Tome II. NOT a printed slip; no corpus target."),
    ("bon-sent-II-d32-dubia", "apparatus:34", "pag. 194",
     "`D'Argentré (Collectio iudiciorum t. I. pag. 194)`, an outside book. NOT a printed slip; no corpus target."),
    ("bon-sent-II-d32-dubia", "apparatus:34", "loc. cit.",
     "`Aegid. R. (loc. cit.)` resumes Giles of Rome, not a page of this edition. NOT a printed slip; no corpus target."),
    ("bon-sent-III-d9-a1-q1", "apparatus:p200-4", "pag. 83",
     "`Frassen., Scot. academic. tom. 8. pag. 83`, an outside book. NOT a printed slip; no corpus target."),
    ("bon-sdiv-varii-s3", "apparatus:p731-2", "pag. 312, nota 1",
     "`P. Fidelis a Fanna Ratio etc. pag. 312, nota 1` is a page of Fidelis a Fanna's Ratio novae collectionis, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-sent-IV-d6-p1-a1-q2", "apparatus:18", "tom. IX. pag. 689",
     "`ed. Migne tom. IX. pag. 689 sequ.` is Augustine in Migne (Vol IV was printed in 1889, before Tome IX). NOT a printed slip; no corpus target."),
    ("bon-sent-IV-d6-p1-a1-q2", "apparatus:19", "loc. cit.",
     "`loc. cit.` resumes Augustine in Migne from n. 18. NOT a printed slip; no corpus target."),
    ("bon-sbmv-assumtio-s4", "apparatus:p695-6", "pag. 192",
     "`P. Fidelis Ratio etc. pag. 192 seq.` is a page of Fidelis a Fanna's Ratio novae collectionis, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-sbmv-annuntiatio-s5", "apparatus:p682-3", "tom. III. pag. 389",
     "`ed. Vaticana (tom. III. pag. 389)` is a page of the Vatican edition of Bonaventure, not of the Quaracchi Tome III. NOT a printed slip; no corpus target."),
    ("bon-sbmv-annuntiatio-s5", "apparatus:p682-3", "pag. 389",
     "`in textu Vaticanae (pag. 389 col. II.)` is a page of the Vatican edition of Bonaventure. NOT a printed slip; no corpus target."),
    ("bon-sbmv-annuntiatio-s5", "apparatus:p682-3", "loc. cit.",
     "`Bonelli (loc. cit. col. 641)` is a column of Bonelli's Supplement, tom. III. NOT a printed slip; no corpus target."),
    ("bon-sbmv-annuntiatio-s5", "apparatus:p682-3", "pag. 22",
     "`ex Comment. Bonav. in Lucam pag. 22 n. 46-49` is a page of Tome VII (the Commentary on Luke, bon-luc-c1-v26-38; p. 678 n. 1 names the tome), not of Tome IX. NOT a printed slip."),
    ("bon-sbmv-assumtio-s1", "apparatus:p689-8", "pag. 235",
     "`Bonav., II. Sent. pag. 235, notam 1` is a page of Tome II (the Commentary on II Sent.), not of Tome IX. NOT a printed slip."),
    ("bon-sbmv-annuntiatio-s1", "apparatus:p657-3", "pag. 308",
     "`P. Fidelis a Fanna, Ratio novae collect. etc., pag. 308` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ars-n30-41", "apparatus:p18-8", "pag. 12",
     "`Ed. Augustae Taurin. an. 1833, pag. 12` is a page of the Turin edition of the Rhetorica ad Herennium, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-sbmv-purificatio-s1", "apparatus:p633-1", "pag. 190",
     "`et Ratio etc. pag. 190 seqq.` is a page of Fidelis a Fanna's Ratio novae collectionis, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-angeli-s5-a", "apparatus:p622-2", "pag. 395",
     "`la Scienza e la fede, volum. 76. pag. 395. seqq.` is a page of a Neapolitan periodical, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-angeli-s1-b", "apparatus:p615-6", "pag. 20",
     "`Bonav., II. Sent. pag. 20, notam 4` is a page of Tome II (the Commentary on II Sent.), not of Tome IX. NOT a printed slip."),
    ("bon-ssanct-omnes-sancti-s2", "apparatus:p600-10", "pag. 164",
     "`Uccelli, Sermones S. Thomae etc. pag. 164 seqq.` is a page of Uccelli's edition (Modena, 1869), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-omnes-sancti-s2", "apparatus:p600-10", "pag. 117",
     "`Sorbon. 816. pag. 117` is a page of the codex Paris, BnF 15956, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-omnes-sancti-s2", "apparatus:p600-10", "pag. 135",
     "`cfr. Lecoy pag. 135. et 462` is a page of Lecoy de la Marche's *La chaire française au moyen âge*, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-omnes-sancti-s2", "apparatus:p600-10", "pag. 191",
     "`P. Fidelis, Ratio etc. pag. 191` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-franciscus-s3", "apparatus:p582-11", "pag. 11",
     "`cod. n. 1265. pag. 11` is a page of a Vatican manuscript, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-franciscus-s3", "apparatus:p585-10", "pag. 267",
     "`Milleloq. August. auctore Ioan. Collierii, parte II. pag. 267` is a page of the *Milleloquium* of Augustine, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-franciscus-s4", "apparatus:p585-11", "pag. 13",
     "`cod. Vaticano pag. 13` is a page of a Vatican manuscript, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-franciscus-s5", "apparatus:p597-9", "pag. 291",
     "`P. Fidelis a Fanna, Ratio novae collectionis (pag. 291)` is a page of that book (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-franciscus-s5", "apparatus:p597-9", "pag. 469",
     "`Lecoy (loc. cit. pag. 469)` is a page of Lecoy de la Marche's *La chaire française*, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-maria-magdalena-s1", "apparatus:p554-7", "tom. V. pag. 44",
     "`Hauréau, tom. V. pag. 44` is a page of Hauréau's *Notices et Extraits*, not of Tome V of this edition. NOT a printed slip; no corpus target."),
    ("bon-ssanct-maria-magdalena-s1", "apparatus:p554-7", "pag. 292",
     "`P. Fidelis a Fanna Ratio etc., pag. 292` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-maria-magdalena-s2", "apparatus:p559-15", "pag. 72",
     "`Polyanthea Ios. Langii pag. 72` is a page of Joseph Lang's *Polyanthea*, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-translatio-francisci", "apparatus:p534-1", "pag. 469",
     "`Lecoy (La chaire Française etc. pag. 469)` is a page of Lecoy de la Marche's book, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-marcus-s1", "apparatus:p519-4", "pag. 298",
     "`P. Fidelis a Fanna, Ratio novae collectionis etc. pag. 298` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-marcus-s1", "apparatus:p519-4", "pag. 269",
     "`Echard O. P., Scriptores O. P. pag. 269` is a page of Echard's *Scriptores Ordinis Praedicatorum*, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-agnes-s2", "apparatus:p505-10", "tom. V. pag. 144",
     "`Hauréau, Notices et Extraits etc., tom. V. pag. 144-154` is a page of Hauréau, not of Tome V of this edition. NOT a printed slip; no corpus target."),
    ("bon-ssanct-stephanus-s1", "apparatus:p478-9", "pag. 150",
     "`Hauréau tom. 5. pag. 150` is a page of Hauréau, *Notices et Extraits*, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-stephanus-s1", "apparatus:p478-9", "pag. 143",
     "`P. Fideli a Fanna, Ratio novae Collect. pag. 143-159` are pages of that book (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-stephanus-s2", "apparatus:p488-1", "tom. II. pag. 571",
     "`Milleloquium (ed. Ioan. Collerii) tom. II. pag. 571` is a page of the *Milleloquium* of Augustine, not of Tome II of this edition. NOT a printed slip; no corpus target."),
    ("bon-ssanct-stephanus-s1", "apparatus:p483-7", "pag. 528",
     "`Acta Sanctorum, tom. II. Augusti pag. 528` is a page of the *Acta Sanctorum*, not of this edition. NOT a printed slip; no corpus target."),
    ("bon-ssanct-stephanus-s1", "apparatus:p483-7", "pag. 530",
     "`Acta Sanctorum, tom. II. Augusti pag. 530` is a page of the *Acta Sanctorum*, not of this edition. NOT a printed slip; no corpus target."),
    ("bon-ssanct-stephanus-s14", "apparatus:p494-13", "pag. 528",
     "`Acta Sanctorum, tom. II. Augusti pag. 528` is a page of the *Acta Sanctorum*, not of this edition. NOT a printed slip; no corpus target."),
    ("bon-ssanct-stephanus-s14", "apparatus:p494-13", "pag. 530",
     "`Acta Sanctorum, tom. II. Augusti pag. 530` is a page of the *Acta Sanctorum*, not of this edition. NOT a printed slip; no corpus target."),
    ("bon-ssanct-nicolaus", "apparatus:p472-9", "pag. 74",
     "`biblioth. Vaticanae n. 1265. pag. 74` is a page of the manuscript, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-nicolaus", "apparatus:p472-9", "pag. 296",
     "`Ratio novae collectionis etc. pag. 296` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-nicolaus", "apparatus:p474-6", "pag. 450",
     "`Mone, Hymni Lat. III. pag. 450. n. 1088` is a page of Mone's *Hymni latini*, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-nicolaus", "apparatus:p478-5", "pag. 344",
     "`Bonav., I. Sent. pag. 344, notam 11` is a page of Tome I (the Commentary on I Sent.), not of Tome IX. NOT a printed slip; the page-only reference is not resolved."),
    ("bon-ssanct-ioannes-evangelista-s1", "apparatus:p495-1", "pag. 132",
     "`P. Fidelis a Fanna, Ratio novae collectionis etc. pag. 132` is a page of that book (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-ssanct-ioannes-evangelista-s14", "apparatus:p500-3", "pag. 706, nota 8",
     "`Bonav., III. Sent. pag. 706, nota 8` is a page of Tome III of this edition, not of Tome IX. NOT a printed slip; the page-only reference is not resolved."),
    ("bon-ssanct-andreas-s1", "apparatus:p463-1", "pag. 305, nota 2",
     "`Cfr. Ratio etc., pag. 305, nota 2` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-post-pentecosten-22-s6", "apparatus:p447-6", "pag. 684",
     "`inter opera spuria Senecae, ed. Basil. 1529, pag. 684` is a page of the Basel Seneca of 1529, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-post-pentecosten-3-s1", "apparatus:p369-1", "d. 11. a. 3. q. 2.",
     "Printed slip. II Sent. d. 11 has two articles only; a. 2. q. 2 (on the increase of the guardian Angel's joy) is probably meant. The digits on the page are clear."),
    ("bon-stemp-post-pentecosten-2-s3", "apparatus:p360-12", "tom. IV. pag. 41",
     "`cfr. Hauréau, Notices et Extraits etc., tom. IV. pag. 41` is a page of Hauréau, not of Tome IV of this edition. NOT a printed slip; no corpus target."),
    ("bon-stemp-post-pentecosten-2-s3", "apparatus:p360-12", "pag. 295",
     "`P. Fidelis a Fanna, Ratio etc., pag. 295` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-post-pentecosten-1-s2", "apparatus:p349-5", "tom. IV. pag. 42",
     "`ab Hauréau, Notices et extraits etc., tom. IV. pag. 42` is a page of Hauréau's *Notices et extraits*, not of Tome IV of this edition. NOT a printed slip; no corpus target."),
    ("bon-stemp-post-pentecosten-1-s2", "apparatus:p349-5", "tom. III. pag. 280",
     "`ab Hauréau, Notices et extraits etc., ... tom. III. pag. 280 seq.` is a page of Hauréau's *Notices et extraits*, not of Tome III of this edition. NOT a printed slip; no corpus target."),
    ("bon-stemp-post-pentecosten-1-s2", "apparatus:p349-5", "pag. 296",
     "`P. Fidelis a Fanna, Ratio etc., pag. 296` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-pascha-feria-2", "apparatus:p284-1", "pag. 206",
     "`Aristotelis Fragmenta, Problemata, edit. Didot, vol. 4. pag. 206` is a page of the Didot Aristotle, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-parasceve-s1", "apparatus:p259-6", "pag. 192",
     "`Cfr. Ratio pag. 192, serm. 14` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-parasceve-s2", "apparatus:p262-8", "supra pag. 256, nota 4",
     "Printed slip. The note on Uccelli's edition, S and the Troyes codex is p. 255 n. 4 (bon-stemp-coena-domini-s5), which p. 267 n. 8 cites rightly; p. 256 n. 4 has nothing on them. The digits on the page are clear."),
    ("bon-stemp-sabbatum-sanctum-s1", "apparatus:p267-8", "pag. 135",
     "`Ex editione Uccelli pag. 135` is a page of Uccelli's edition (Modena, 1869), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-coena-domini-s1", "apparatus:p247-3", "tom. V. pag. 42",
     "`teste Hauréau, tom. V. pag. 42` is a page of Hauréau's *Notices et extraits*, not of Tome V of this edition. NOT a printed slip; no corpus target."),
    ("bon-stemp-coena-domini-s1", "apparatus:p248-2", "pag. 231, nota 2",
     "`In tomo IV. tribuitur Eusebio Emiss., sed cfr. ibi pag. 231, nota 2` is a page of Tome IV, not of Tome IX. NOT a printed slip."),
    ("bon-stemp-coena-domini-s1", "apparatus:p248-7", "pag. 198, nota 4",
     "`cfr. III. Sent. pag. 198, nota 4` is a page of Tome III (the Commentary on III Sent.), not of Tome IX. NOT a printed slip."),
    ("bon-stemp-coena-domini-s4", "apparatus:p255-2", "pag. 219",
     "`P. Fidele a Fanna (Ratio novae collectionis etc. pag. 219-221)` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-coena-domini-s5", "apparatus:p255-4", "pag. 106",
     "`S. Thomae... et S. Bonaventurae... Sermones anecdoti, pag. 106 seqq.` is a page of Uccelli's edition (Modena, 1869), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-coena-domini-s5", "apparatus:p255-4", "pag. 109",
     "`ex codice Parisiensi S. Victor. n. 945. pag. 109 seqq.` is a page of a manuscript, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-coena-domini-s5", "apparatus:p255-4", "tom. V. pag. 150",
     "`Hauréau, Notices et Extraits etc., tom. V. pag. 150` is a page of Hauréau, not of Tome V of this edition. NOT a printed slip; no corpus target."),
    ("bon-stemp-post-pascha-2-s5", "apparatus:p303-8", "tom. IV. pag. 41",
     "`cfr. Hauréau, Notices etc., tom. IV. pag. 41` is a page of Hauréau, not of Tome IV of this edition. NOT a printed slip; no corpus target."),
    ("bon-stemp-post-pascha-2-s5", "apparatus:p303-8", "pag. 295",
     "`Ratio novae collectionis pag. 295` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-quadragesima-3-s1", "apparatus:p223-8", "tom. I. pag. 190",
     "`Serm. de Moyse, ed. Venet. 1583, tom. I. pag. 190 col. I` is a page of the Venice Chrysostom of 1583, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-quadragesima-1-s2", "apparatus:p208-2", "pag. 189",
     "`Ratio novae collectionis etc. pag. 189 de cod. Trecensi et pag. 190 seqq. de cod. Oxoniensi` are pages of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-quadragesima-1-s2", "apparatus:p208-2", "pag. 190",
     "`Ratio novae collectionis etc. pag. 189 de cod. Trecensi et pag. 190 seqq. de cod. Oxoniensi` are pages of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-infra-octavam-epiphaniae-s7", "apparatus:p177-3", "tom. IV. pag. 857",
     "Printed slip. Tome IV p. 857 (d. 41, divisio and littera) has nothing on the twofold robe and no `ad 4`; p. 887 ad 3 (d. 43 a. 1 q. 3) has *stola secunda* with its own note to tom. III. pag. 390, nota 4, as here. 887 is probably meant; the digits on the page are clear."),
    ("bon-stemp-epiphania-s3", "apparatus:p156-9", "pag. 294",
     "`P. Fidelis a Fanna, Ratio novae collectionis etc., pag. 294` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-adventus-1-s3", "apparatus:p29-11", "pag. 90",
     "`a P. Fideli a Fanna (Ratio novae collectionis etc. pag. 90-135)` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-adventus-1-s6", "apparatus:p32-11", "pag. 401",
     "`Cfr. Kaulen, Einleitung in die h. Schrift (ed. 1876), pag. 401 et 412` is a page of a modern handbook, not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-adventus-1-s7", "apparatus:p32-18", "pag. 308",
     "`in P. Fidelis opusculo Ratio novae collectionis etc. pag. 308` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-ascensio-s1", "apparatus:p314-4", "pag. 192",
     "`Cfr. Ratio novae collectionis etc. pag. 192, sermo 15` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-ascensio-s7", "apparatus:p323-3", "pag. 395, nota 7",
     "`Cfr. Bonav., III. Sent. d. 18. dub. 3. (pag. 395, nota 7.)` is a page of Tome III (the third book of the Sentences), not of Tome IX. NOT a printed slip."),
    ("bon-stemp-epiphania-s1", "apparatus:p145-1", "pag. 294",
     "`Cfr. P. Fidelis a Fanna, Ratio novae collectionis etc., pag. 294` is a page of Fidelis a Fanna's *Ratio novae collectionis* (1874), not of Tome IX. NOT a printed slip; no corpus target."),
    ("bon-stemp-epiphania-s2", "apparatus:p151-6", "pag. 476",
     "`Cfr. Comment. in Luc., pag. 476 n. 11` is a page of Tome VII (the Commentary on Luke), not of Tome IX. NOT a printed slip."),
    ("bon-stemp-nativitas-domini-s6", "apparatus:p114-14", "pag. 428, nota 1",
     "`Cfr. Bonav., II. Sent. pag. 428, nota 1` is a page of Tome II (the Commentary on II Sent.), not of Tome IX. NOT a printed slip."),
    ("bon-cvh", "apparatus:p659-1", "pag. 7",
     "`apud Henr. de Hassia in Spec. animae, pag. 7` is a page of Henry of Hesse's *Speculum animae* (the edition the editors quote for Du Cange's *nihileitas*), not a page of this volume; the resolver filed it to bon-trip-c1 (Vol VIII p. 7). NOT a printed slip; no corpus target."),
    ("bon-cvh", "apparatus:p658-4", "ibid.",
     "`ibid. n. 4. de seq. numero` continues `Opusc. VI. de Perfectione vitae ad Sorores, c. 2. n. 2` (Vol VIII Opusc. VI, not yet built); there is no earlier resolvable crossref in the note, so it is left unresolved. NOT a printed slip."),
    ("bon-cvh", "apparatus:p662-8", "loc. cit.",
     "`apud Gregor., loc. cit. n. 20` refers back to p. 662 n. 3 (Gregory, *Moral.* IX c. 25), a patristic work outside this corpus's chunks; left unresolved. NOT a printed slip."),
    ("bon-cvh", "apparatus:p662-8", "ibid.",
     "`ibid. n. 21` continues the same Gregory, *Moral.* IX c. 25 locus; left unresolved. NOT a printed slip."),
    ("bon-imit", "apparatus:p503-1", "loc. cit.",
     "`(loc. cit. III. n. 190.)` refers back to the Vitis Patrum, Libr. III n. 190 (p. 502 n. 9), but the anaphor resolver filed it to the previous crossref in the chunk, bon-pvs-c3-4; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XXII work-close gate, ruling 651)"),
    ("bon-luc-c1-v67-80", "apparatus:p38-7", "supra pag. 1, nota 5",
     "T3 — `supra pag. 1, nota 5`: Vol VII's first printed page is p. 3, so there is no p. 1 note to "
     "point at; a Quaracchi slip (vol7 p. 88 gate sheet § 11), not a forward reference"),
    ("bon-luc-c2-v21-24", "apparatus:p54-10", "d. 8. p. II. dub. 2.",
     "T8 — `d. 8. p. II. dub. 2.` is a Quaracchi slip (plate-verified at the vol7 gate, sheet § 11); "
     "filed as printed, not retargeted"),
    ("bon-luc-c2-v1-7", "apparatus:p44-7", "tom. VI. pag. 91, nota 3",
     "T4 — `tom. VI. pag. 91, nota 3` was filed to `bon-eccl-c11-v1-10`, whose note does not match "
     "the citation (same note: `ibid. v. 45` is itself unresolved); unresolvable rather than a wrong `chunk`"),
    ("bon-apol-prol", "apparatus:p233-1", "pag. 149",
     "`V. tomo nostrae editionis pag. 149` names Vol V (the Quaestio disputata de paupertate, bon-qpe-q2-a2), but the scanner read the bare `pag.` into the citing volume and filed it to bon-alis-c7; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XI, bon-apol-prol; J-40 queued: a `V. tomo … pag.` / outside-work page barrier)"),
    ("bon-apol-prol", "apparatus:p233-1", "pag. 495",
     "`Chartular. pag. 495` cites Denifle's Chartularium Universitatis Parisiensis, not a page of this edition; NOT a printed slip, a wrong `forward` edge retired (bon-apol-prol; J-40)"),
    ("bon-apol-prol", "apparatus:p233-1", "ibid. pag. 497, nota 1",
     "`ibid. pag. 497, nota 1` continues the Chartularium (Denifle), not this volume's p. 497; a wrong `forward` edge retired (bon-apol-prol; J-40)"),
    ("bon-apol-prol", "apparatus:p233-1", "pag. 415, nota 2",
     "`Chartular. pag. 415, nota 2` cites Denifle's Chartularium, not this volume's p. 415; a wrong `forward` edge retired (bon-apol-prol; J-40)"),
    ("bon-apol-prol", "apparatus:p233-1", "ibid. pag. 415, nota 2",
     "`ibid. pag. 415, nota 2` continues the Chartularium (Denifle), not this volume's p. 415; a wrong `forward` edge retired (bon-apol-prol; J-40)"),
    ("bon-apol-c1", "apparatus:p235-8", "tom. I. pag. 239",
     "`Analecta Franciscana, tom. I. pag. 239. 270. et 272.` cites the Analecta (an outside work), but the scanner read `tom. I. pag. 239` as Vol I of this edition and filed it to bon-sent-I-d13-dubia; NOT a printed slip, a wrong `chunk` edge retired (bon-apol-c1; J-40)"),
    ("bon-det-p2-q17-22", "apparatus:p369-3", "tom. III. pag. 330",
     "`Chronica XXIV Generalium (Analecta Franciscana, Quaracchi 1897 tom. III. pag. 330)` cites the Analecta (an outside work), but the scanner read `tom. III. pag. 330` as Vol III of this edition and filed it to bon-sent-III-d15-a1-q1; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XIII, bon-det-p2-q17-22)"),
    ("bon-det-p2-q17-22", "apparatus:p369-3", "ibid. pag. 359",
     "`ibid. pag. 359` continues the Analecta Franciscana vol. III (the same note, the Chronicle of the XXIV Generals), not p. 359 of this volume; a wrong `page-multi` edge retired (Vol VIII Opusc. XIII, bon-det-p2-q17-22)"),
    ("bon-det-p2-q17-22", "apparatus:p374-1", "supra pag. 356, nota 1",
     "p. 374 n. 1 prints `nota 1` where the editors mean p. 356 n. 6 (their long note on the Liber apologeticus; p. 356 n. 1 is a Vat. variant of Pars I q. 27): a Quaracchi slip kept as printed (ruling 420); the standing `chunk` edge to p. 356 n. 1 retired (Vol VIII Opusc. XIII, bon-det-p2-q17-22)"),
    ("bon-exreg-c4-n12-22", "apparatus:p418-3", "pag. 250",
     "cites Sbaralea's *Bullarium Franciscanum* vol. II (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-II-d9-a1-q5`; NOT a printed slip, a wrong `page` edge retired (Vol VIII Opusc. XVI, bon-exreg-c4-n12-22; J-40 class)"),
    ("bon-quare", "apparatus:p377-7", "pag. 58",
     "cites Sbaralea's *Bullarium Franciscanum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-d2-a1-q4`; NOT a printed slip, a wrong `page` edge retired (Vol VIII Opusc. XIV, bon-quare; J-40 class, item 453)"),
    ("bon-quare", "apparatus:p380-1", "pag. 2",
     "cites Sbaralea's *Bullarium Franciscanum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-proem`; NOT a printed slip, a wrong `page` edge retired (Vol VIII Opusc. XIV, bon-quare; J-40 class, item 453)"),
    ("bon-quare", "apparatus:p380-1", "pag. 214",
     "cites Sbaralea's *Bullarium Franciscanum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-d11-a1-q2`; NOT a printed slip, a wrong `page` edge retired (Vol VIII Opusc. XIV, bon-quare; J-40 class, item 453)"),
    ("bon-quare", "apparatus:p380-1", "pag. 29",
     "cites Sbaralea's *Bullarium Franciscanum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-II-d1-p1-a2-q2`; NOT a printed slip, a wrong `page` edge retired (Vol VIII Opusc. XIV, bon-quare; J-40 class, item 453)"),
    ("bon-sand", "apparatus:p387-1", "pag. 497",
     "cites the Bollandists' *Acta Sanctorum* tom. XI (an outside work); the scanner read the page as a page of this edition and filed it to `tom11:p497`; NOT a printed slip, a wrong `page` edge retired (Vol VIII Opusc. XV, bon-sand; J-44 class, item 477)"),
    ("bon-sand", "apparatus:p387-4", "ibid.",
     "the *ibid.* means the Gloss of n. 3 (`nota praecedens`), not the Bollandist page; wrong coordinate-ibid. edge retired (Vol VIII Opusc. XV, bon-sand; item 477)"),    ("bon-exreg-c2-n13-26", "apparatus:p402-1", "pag. 605",
     "cites Sbaralea's *Bullarium Franciscanum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-d35-a1-q1+bon-sent-I-d35-a1-q2`; NOT a printed slip, a wrong `page-multi` edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n13-26)"),
    ("bon-exreg-c2-n13-26", "apparatus:p402-1", "pag. 134",
     "cites Sbaralea's *Bullarium Franciscanum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-II-d4-a1-q2`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n13-26)"),
    ("bon-exreg-c2-n13-26", "apparatus:p402-1", "pag. 219",
     "cites Sbaralea's *Bullarium Franciscanum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-II-d8-p1-a3-q1`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n13-26)"),
    ("bon-exreg-c2-n13-26", "apparatus:p402-9", "ibid",
     "the `ibid` is the word *ibidem* inside the Vat. quotation (*Quae autem ibidem dicuntur…*), not a back-reference; a wrong coordinate-ibid. edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n13-26)"),
    ("bon-exreg-c2-n13-26", "apparatus:p406-1", "pag. 62",
     "`Paris. 1571, pag. 62b` cites the Paris 1571 edition of the pseudo-Abdias *Historia certaminis Apostolorum* (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sol-c4-n20-27+bon-sol-c4-n9-19`; NOT a printed slip, a wrong `page-multi` edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n13-26)"),
    ("bon-exreg-c3", "apparatus:p408-4", "ibid.",
     "the `ibid.` (*ibid. in praecedentibus capp. agitur etiam de aliis partibus officii*) refers back to Almarius of Metz, *de Ecclesiasticis Officiis* (an outside work, named earlier in the same note), not to Bonaventure's *Comment. in Luc.* of p. 407 n. 9; a wrong coordinate-ibid. edge retired (Vol VIII Opusc. XVI, bon-exreg-c3)"),
    ("bon-exreg-c4-n1-11", "apparatus:p413-12", "pag. 78",
     "`pag. 78ª` is the page of the pseudo-Abdias *Historia certaminis Apostolorum* (libr. VI, an outside work) cited in the note, but the scanner read it as a page of this edition and filed it to `bon-lv-m2`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVI, bon-exreg-c4-n1-11)"),
    ("bon-exreg-c5-6", "apparatus:p421-4", "pag. 687",
     "`pag. 687-689` is the page range in the Basel 1529 edition of Seneca's works (an outside work, named in the same note); the scanner read it as a page of this edition and filed it to `tom8:p687`; NOT a printed slip, a wrong `page` edge retired (Vol VIII Opusc. XVI, bon-exreg-c5-6)"),
    ("bon-exreg-c5-6", "apparatus:p421-7", "ibid.",
     "the `ibid.` of `Cfr. ibid. lex In tantum (6.)` means the Digest, Libr. I tit. 8 named at the head of the same note, not Apologia pauperum p. 322 note 8; wrong coordinate-ibid. edge retired (Vol VIII Opusc. XVI, bon-exreg-c5-6)"),
    ("bon-exreg-c5-6", "apparatus:p422-6", "ibid.",
     "the `ibid.` of `Ibid. leg. In tantum...` means the Digest, Libr. I tit. 8 named at the head of the same note, not Epist. 130 (p. 295 note 14); wrong coordinate-ibid. edge retired (Vol VIII Opusc. XVI, bon-exreg-c5-6)"),
    ("bon-exreg-c7-9", "apparatus:p428-10", "ibid.",
     "the `ibid.` of `Cfr. ibid. Glossam ... vide etiam ibid. regulam 72` means the Decretals VI, Libr. V tit. 12 *de Regulis iuris* named at the head of the same note, not Apologia pauperum p. 251 note 3; wrong coordinate-ibid. edge retired (Vol VIII Opusc. XVI, bon-exreg-c7-9)"),
    ("bon-exreg-c7-9", "apparatus:p429-14", "pag. 287",
     "`Sbaralea, Bullar. Franciscan. tom. I. n. 325. pag. 287` is a page of the Bullarium Franciscanum, an outside work, not p. 287 of this edition; wrong page edge retired (Vol VIII Opusc. XVI, bon-exreg-c7-9)"),
    ("bon-exreg-c7-9", "apparatus:p429-14", "pag. 312",
     "`Sbaralea, loc. cit. n. 13. pag. 312` is a page of the Bullarium Franciscanum, an outside work, not p. 312 of this edition; wrong page edge retired (Vol VIII Opusc. XVI, bon-exreg-c7-9)"),
    ("bon-exreg-c7-9", "apparatus:p429-14", "pag. 347",
     "`Sbaralea, loc. cit. n. 60. pag. 347` is a page of the Bullarium Franciscanum, an outside work, not p. 347 of this edition; wrong page edge retired (Vol VIII Opusc. XVI, bon-exreg-c7-9)"),    ('bon-exreg-c2-n1-12', 'apparatus:p401-1', 'pag. 198',
     "cites Sbaralea's *Bullarium Franciscanum* tom. I (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-d10-a1-q2+bon-sent-I-d10-a1-q3`; NOT a printed slip, a wrong `page-multi` edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n1-12; item 502, J-44 class)"),
    ('bon-exreg-c2-n1-12', 'apparatus:p401-3', 'pag. 6',
     "cites Sbaralea's *Bullarium Franciscanum* tom. I (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-proem-q1+bon-sent-I-proem`; NOT a printed slip, a wrong `page-multi` edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n1-12; item 502, J-44 class)"),
    ('bon-exreg-c2-n1-12', 'apparatus:p401-3', 'pag. 198',
     "cites Sbaralea's *Bullarium Franciscanum* tom. I (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-d10-a1-q2+bon-sent-I-d10-a1-q3`; NOT a printed slip, a wrong `page-multi` edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n1-12; item 502, J-44 class)"),
    ('bon-exreg-c2-n1-12', 'apparatus:p401-3', 'pag. 312',
     "cites Sbaralea's *Bullarium Franciscanum* tom. I (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-d17-p2-a1-q2`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVI, bon-exreg-c2-n1-12; item 502, J-44 class)"),
    ('bon-exreg-c11-12', 'apparatus:p435-9', 'pag. 400',
     "cites Sbaralea's *Bullarium Franciscanum* tom. I (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sent-I-d22-dubia`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVI, bon-exreg-c11-12; item 502, J-44 class)"),
    ('bon-exreg-c4-n12-22', 'apparatus:p417-3', 'ibid',
     'the `ibid` is the word *ibidem* inside the Vat. variant (*et subinde D omittit ibidem*), not a back-reference; a wrong coordinate-ibid. edge retired (Vol VIII Opusc. XVI, bon-exreg-c4-n12-22; item 502)'),
    ("bon-narb-def", "apparatus:p466-2", "pag. 37",
     "`cit. Archiv. VI. pag. 37. 38.` cites Ehrle's article in the *Archiv für Litteratur- und Kirchengeschichte des Mittelalters* VI (an outside work), but the scanner read the page as a page of this edition and filed it to `bon-sol-c1-n10-28`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII, bon-narb-def)"),
    ("bon-narb-c1-3", "apparatus:p449-1", "pag. 405",
     "`pag. 405` is Salimbene, *Chronicon*, ed. Parm., an outside work, but the scanner read the page as a page of this edition and filed it to `bon-exreg-c2-n13-26`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-c1-3", "apparatus:p449-1", "loc. cit.",
     "`loc. cit.` repeats Salimbene's page (*Chronicon*, ed. Parm., p. 405), an outside work, but the scanner read the page as a page of this edition and filed it to `bon-exreg-c2-n13-26`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-c1-3", "apparatus:p449-1", "pag. 72",
     "`pag. 72` is Ehrle, *Archiv* VI, p. 72, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-lv-m1`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-c1-3", "apparatus:p449-1", "pag. 76",
     "`pag. 76` is Ehrle, *Archiv* VI, p. 76, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-lv-m2`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-c1-3", "apparatus:p449-1", "pag. 84",
     "`pag. 84 seqq.` is Ehrle, *Archiv* VI, p. 84, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-lv-m3`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-c1-3", "apparatus:p449-1", "ibid",
     "`ibid` repeats Ehrle's page (*Archiv* VI, p. 84), an outside work, but the scanner read the page as a page of this edition and filed it to `bon-lv-m3`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-c1-3", "apparatus:p449-1", "pag. 87",
     "`pag. 87` is Ehrle, *Archiv* VI, p. 87 (the text, pp. 87-138), an outside work, but the scanner read the page as a page of this edition and filed it to `bon-eccl-c10-v12-20 + bon-eccl-c11-v1-10`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-c1-3", "apparatus:p449-1", "pag. 1",
     "`pag. 1` is Ehrle, *Archiv* VI, pp. 1-86, an outside work, but the scanner read the page as a page of this edition and filed it to no chunk (dangling); NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-c1-3", "apparatus:p453-3", "pag. 95",
     "`conferatur E pag. 95` is Ehrle's edition, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-fest-add1 + bon-fest-c1`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-add", "apparatus:p467-2", "pag. 86",
     "`pag. 86` is Glassberger, *Analecta Franc.* II, p. 86, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-lv-add + bon-lv-m3`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-narb-add", "apparatus:p467-2", "pag. 42",
     "`pag. 42 seqq.` is Ehrle, loc. cit., p. 42, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-sol-c1-n29-46`; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XVIII work-close gate, ruling 562, bon-narb)"),
    ("bon-epoff", "apparatus:p468-1", "pag. 29",
     "`pag. 29 seqq.` is the *Chronologia historico-legalis*, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-sol-c1-n1-9 + bon-sol-prol` (page-multi); NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p468-1", "pag. 159",
     "`pag. 159` is Wadding, *Annales* II, p. 159, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-vit-c1-2`; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p468-1", "pag. 290",
     "`pag. 290` is Wadding, *Annales* II, p. 290, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-apol-c8`; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p470-1", "pag. 39",
     "`pag. 39` is Ehrle, *Archiv* VI, p. 39, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-sol-c1-n29-46`; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p472-1", "pag. 329",
     "`pag. 329. 350. 359` is the *Chronica XXIV Generalium* in *Analecta Franciscana* III, an outside work (the scanner took the first page only), an outside work, but the scanner read the page as a page of this edition and filed it to `bon-apol-c12-b`; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p472-2", "pag. 330",
     "`pag. 330` is the *Chronica XXIV Generalium* in *Analecta Franciscana* III, p. 330, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-apol-c12-b`; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p473-1", "loc. cit.",
     "`loc. cit.` repeats the *Analecta* page of p. 472 n. 2 (carried across the page by anaphora) while the note means Bonelli's *Supplementum*, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-apol-c12-b`; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p471-7", "ibid.",
     "`ibid. col. 1131` is Bonelli's *Supplementum* col. 1131 (the *Admonitio*), an outside work; the anaphor was inherited from `supra pag. 470` of n. 6, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-epoff`; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p471-7", "loc. cit.",
     "`loc. cit. col. 1144, nota 1` is Bonelli's *Supplementum*, an outside work; the anaphor was inherited from `supra pag. 470` of n. 6, an outside work, but the scanner read the page as a page of this edition and filed it to `bon-epoff`; NOT a printed slip, a wrong edge retired (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "apparatus:p472-5", "loc. cit.",
     "`loc. cit. n. 4. et 5.` is Wadding, *Annales* at the year 1264 (the work cited in n. 2), an outside work with no page of this edition to resolve to; a back-reference to an outside work, not a printed slip (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-epoff", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body (Letter II *ibidem examinata*, Letter III *ibidem praefatis temporibus* and *ibidem ad necessarium subsidium*), not a back-reference (Vol VIII Opusc. XIX, bon-epoff, rulings 572-580)"),
    ("bon-leg-prol-c1", "apparatus:p505-2", "tom. III. pag. 328",
     "`Analecta Franciscana, tom. III. pag. 328` cites the Analecta (an outside work), but the scanner read `tom. III. pag. 328` as Vol III of this edition and filed it to bon-sent-III-d15-littera; NOT a printed slip, a wrong `chunk` edge retired (Vol VIII Opusc. XXIII, bon-leg-prol-c1)"),
    ("bon-leg-prol-c1", "apparatus:p506-8", "loc. cit.",
     "`Wadding., loc. cit. n. 6` refers back to Wadding, *Apparatus ad Annales Minorum* (n. 7 of the same page), an outside work with no page of this edition to resolve to; a back-reference to an outside work, not a printed slip (Vol VIII Opusc. XXIII, bon-leg-prol-c1)"),
    ("bon-leg-c2-3", "apparatus:p507-8", "tom. III. pag. 2, nota 3",
     "`Analecta Franciscana, tom. III. pag. 2, nota 3` cites the Analecta (an outside work), but the scanner read `tom. III. pag. 2, nota 3` as Vol III of this edition and filed it to bon-sent-III-proem; NOT a printed slip, a wrong `chunk` edge retired; Vol VIII Opusc. XXIII, bon-leg-c2-3)"),
    ("bon-leg-c2-3", "apparatus:p510-6", "pag. 2",
     "`Chronica XXIV Generalium pag. 2` is the Analecta Franciscana III, p. 2, an outside work, but the scanner read the page as a page of this edition and filed it as a `forward` edge; NOT a printed slip, a wrong edge retired; Vol VIII Opusc. XXIII, bon-leg-c2-3)"),
    ("bon-leg-c2-3", "apparatus:p512-2", "tom. III. pag. 365",
     "`Analecta Franciscana, tom. III. pag. 365` cites the Analecta (an outside work), but the scanner read it as Vol III of this edition and filed it to two Sentences chunks; NOT a printed slip, a wrong `page-multi` edge retired; Vol VIII Opusc. XXIII, bon-leg-c2-3)"),
    ("bon-leg-c2-3", "apparatus:p512-2", "pag. 358",
     "`praenotata Chronica pag. 358` is the Analecta Franciscana III, p. 358, an outside work, but the scanner read the page as a page of this edition and filed it to bon-det-p2-q1-3; NOT a printed slip, a wrong edge retired; Vol VIII Opusc. XXIII, bon-leg-c2-3)"),
    ("bon-leg-c2-3", "apparatus:p512-7", "loc. cit.",
     "`Wadding., loc. cit. ad an. 1210, n. 13. seq.` refers back to Wadding, *Annales Minorum* (n. 2 of the same page), an outside work with no page of this edition to resolve to; a back-reference to an outside work, not a printed slip; Vol VIII Opusc. XXIII, bon-leg-c2-3)"),
    ("bon-leg-c2-3", "apparatus:p512-8", "tom. III. pag. 6, nota 4",
     "`Analecta Franciscana, tom. III. pag. 6, nota 4` cites the Analecta (an outside work), but the scanner read it as Vol III of this edition and filed it to two Sentences chunks; NOT a printed slip, a wrong `page-multi` edge retired; Vol VIII Opusc. XXIII, bon-leg-c2-3)"),
    ("bon-leg-c2-3", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body (Cap. II ¶ 8 *pedem fixit ibidem*), not a back-reference; Vol VIII Opusc. XXIII, bon-leg-c2-3)"),    ("bon-leg-c4-5", "apparatus:p513-3", "tom. III. pag. 713",
     "`Analecta Franciscana, tom. III. pag. 713` cites the Analecta (an outside work), but the scanner read it as Vol III of this edition and filed it to two Sentences chunks; NOT a printed slip, a wrong edge retired; Vol VIII Opusc. XXIII, bon-leg-c4-5)"),
    ("bon-leg-c4-5", "apparatus:p515-2", "tom. III. pag. 7",
     "`Analecta Franciscana, tom. III. pag. 7` cites the Analecta (an outside work), but the scanner read it as Vol III of this edition and filed it to two Sentences chunks; NOT a printed slip, a wrong edge retired; Vol VIII Opusc. XXIII, bon-leg-c4-5)"),
    ("bon-leg-c4-5", "apparatus:p515-7", "tom. III. pag. 23",
     "`Analecta Franciscana, tom. III. pag. 23` cites the Analecta (an outside work), but the scanner read it as Vol III of this edition and filed it to a Sentences chunk; NOT a printed slip, a wrong edge retired; Vol VIII Opusc. XXIII, bon-leg-c4-5)"),
    ("bon-leg-c4-5", "apparatus:p516-1", "tom. III. pag. 29",
     "`Analecta Franciscana, tom. III. pag. 29` cites the Analecta (an outside work), but the scanner read it as Vol III of this edition and filed it to a Sentences chunk; NOT a printed slip, a wrong edge retired; Vol VIII Opusc. XXIII, bon-leg-c4-5)"),
    ("bon-leg-c4-5", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body (Cap. IV ¶ 1 *Vacabant enim ibidem*, ¶ 6 *primus ibidem*), not a back-reference; Vol VIII Opusc. XXIII, bon-leg-c4-5)"),    ("bon-leg-c6-7", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body (Cap. VI ¶ 7 *sacras ibidem remansisse reliquias*, Cap. VII ¶ 12 *Aquae decursus ibidem ante non fuit*), not a back-reference; Vol VIII Opusc. XXIII, bon-leg-c6-7)"),
    ("bon-leg-c8-9", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body (Cap. VIII ¶ 11 *terminabatur ibidem*, Cap. IX ¶ 5 *moram ... ibidem*), not a back-reference; Vol VIII Opusc. XXIII, bon-leg-c8-9)"),
    ("bon-leg-c10-11", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body (Cap. XI ¶ 5 *dormiret ibidem*), not a back-reference; Vol VIII Opusc. XXIII, bon-leg-c10-11)"),
    ("bon-leg-c12-13", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body (Cap. XIII ¶ 1 *Quadragesimam ibidem*, ¶ 6 *morabatur ibidem*, ¶ 10 *stigmatum ibidem impressorum*), not a back-reference; Vol VIII Opusc. XXIII, bon-leg-c12-13)"),
    ("bon-leg-c14-15", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body (Cap. XV ¶ 5 *postremo ibidem locum primum quietis accepit*), not a back-reference; Vol VIII Opusc. XXIII, bon-leg-c14-15)"),
    ("bon-legm-t1-2", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body of section 2, Lesson 9 (`primus ibidem ministerii gessit officium`), not a back-reference (Vol VIII Opusc. XXIV, bon-legm-t1-2, rulings 680-693)"),
    ("bon-legm-t3-4", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body of section 4, Lesson 9 (`ibidem tectum domus super omnes subito corruit`), not a back-reference (Vol VIII Opusc. XXIV, bon-legm-t3-4, rulings 680-694)"),
    ("bon-legm-t5-6", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body of section 5, Lesson 5 (`terminabatnr ibidem`) and section 6, Lesson 5 (`ibidem moram traxisset`, `stigmatum ibidem impressorum`), not a back-reference (Vol VIII Opusc. XXIV, bon-legm-t5-6, rulings 680-694)"),
    ("bon-legm-t5-6", "apparatus:p575-6", "loc. cit.",
     "`Ibid., loc. cit.` points to the Legenda maior paragraph named by the note's own pointer in the same lesson (XXIII), not to a locus stored earlier in this chunk (Vol VIII Opusc. XXIV, bon-legm-t5-6)"),
    ("bon-legm-t5-6", "apparatus:p577-3", "loc. cit.",
     "`Ibid., loc. cit. n. 6.` points to the Legenda maior chapter cited by the preceding note (XXIII c. 13), not to a locus stored earlier in this chunk (Vol VIII Opusc. XXIV, bon-legm-t5-6)"),
    ("bon-legm-t5-6", "apparatus:p577-7", "loc. cit.",
     "`Ibid., loc. cit. n. 1. et c. 13. n. 3. 8. 10.` points to the Legenda maior chapter cited by the earlier notes of the lesson (XXIII c. 13), not to a locus stored earlier in this chunk (Vol VIII Opusc. XXIV, bon-legm-t5-6)"),
    ("bon-legm-t7", "latin_body", "ibid",
     "the `ibid` is the adverb *ibidem* (\"there\") in the Latin body of section 7, Lesson 3 (`ibidem mortis soluto debito`), not a back-reference (Vol VIII Opusc. XXIV, bon-legm-t7, rulings 680-694)"),
]


def apply_crossref_slips(rows, qa):
    """Retire the standing verdict of each CROSSREF_SLIPS record. Returns QA-note tuples."""
    notes = []
    for cid, sec, raw, why in CROSSREF_SLIPS:
        hits = [r for r in rows if r["chunk_id"] == cid and r["section"] == sec
                and r["class"] == "crossref" and r["raw_text"] == raw]
        if len(hits) != 1:
            notes.append((cid, sec, raw, f"⚠ CROSSREF_SLIPS entry matched {len(hits)} records "
                                         "(expected 1) — the table is stale; fix the entry, not the chunk"))
            continue
        r = hits[0]
        was = f"{r['resolution']} `{r['normalized_target']}`"
        r["normalized_target"], r["confidence"], r["resolution"] = "", "", "unresolvable"
        qa[:] = [q for q in qa if not (q[0] == cid and q[1] == sec and q[2] == raw)]
        label = ("unresolvable cross-reference, NOT a printed slip" if "NOT a printed slip" in why
                 else "printed slip, kept as printed")
        notes.append((cid, sec, raw, f"{label}; was {was}, now `unresolvable` ({why})"))
    return notes


W51_ON = os.environ.get("CITATIONS_W51") == "1"
W51_VERS_ONLY_RE = re.compile(r"\s*(?:\*[^*]*\*\s*)?Vers\.\s*\d+")
W51_STRIP_RE = re.compile(r"Vers\.\s*\d+(?:\.\s*et\s*\d+)?|\*[^*]*\*")
W51_LEMMA_RE = re.compile(r"^bon-(ioan|cioan|eccl|sap)-c(\d+)")
W51_LEMMA_BOOK = {"ioan": "Ioan", "cioan": "Ioan", "eccl": "Eccle", "sap": "Sap"}


def w51_antecedent(r, sec, chunk_rows, sections):
    """Pseudo-antecedent row (`normalized_target` = `Book C`) for a W51 note, or None."""
    label = sec.split(":", 1)[1]
    cands = {p["normalized_target"].split(":")[0] for p in chunk_rows
             if p["section"] == "latin_body" and p["class"] == "scripture"
             and p["anchor_label"] == label and _book_chapter(p["normalized_target"])}
    if len(cands) == 1:
        return {"normalized_target": cands.pop(), "subclass": "body-ordinal", "raw_text": "body join"}
    m = W51_LEMMA_RE.match(r["chunk_id"])
    if m:
        return {"normalized_target": f"{W51_LEMMA_BOOK[m.group(1)]} {int(m.group(2))}",
                "subclass": "lemma", "raw_text": "lemma"}
    body = sections.get("latin_body") or ""
    am = re.search(rf"\[\^{re.escape(label)}\](?!:)", body)
    if am:
        before = [p for p in chunk_rows if p["section"] == "latin_body" and p["class"] == "scripture"
                  and p["_order"][1] < am.start() and _book_chapter(p["normalized_target"])]
        if before:
            p = max(before, key=lambda q: q["_order"][1])
            return {"normalized_target": p["normalized_target"].split(":")[0],
                    "subclass": "lookback", "raw_text": p["raw_text"]}
    return None


def resolve_coord_ibid(i, r, chunk_rows, sections, cfg, qa):
    """Ruling 57 (C1). `ibid. C, V` takes the antecedent's BOOK and its own C:V;
    `ibid. v. N` the antecedent's book AND chapter and its own verse. The antecedent,
    in order of preference — and if none qualifies the record is LEFT UNRESOLVABLE,
    never guessed:

      (a) the nearest preceding SCRIPTURE locus in the SAME note, walking past a
          non-scripture or Sentences locus (`IV. Sent. d. 15 …; ibid. 5, 3` is not a
          Sentences reference: Sentences coordinates always carry `d.`). A locus inside
          a parenthesis that has closed is an aside and never governs (index rule 3).
          An author siglum named between that locus and the `ibid.` hands the chain
          to that author (index rule 5) — unresolvable. A `Libr. II. 3, 1` barrier
          (book named only in the body) stops the walk — unresolvable.
      (b) the BODY-ORDINAL join through the note's own anchor: `Vers. 21; ibid. 6, 3`
          — the note's first locus is the body's `<Book> <ordinal>`[^n], which is a
          body record, not a note record. One body book only; for `v. N` one chapter.
      (c) only when the `ibid.` OPENS its note (nothing numeric before it), the
          previous apparatus note's last citation, if it is scripture. A note that
          already has an uncaptured locus of its own (`Cap. 10, 4. Ibid. …`, `Vers.
          N; ibid. …` with no body join) is not allowed to reach across the boundary:
          that is how c12 p. 186 n. 2 became Ps 73:12 instead of Gen 6:3.
    """
    sec = r["section"]
    text = sections.get(sec) or ""
    pos = r["_order"][1]
    sigla = cfg["_author_sigla"]
    co = r["_coords"]
    spans = _closed_paren_spans(text, pos)
    # An author named inside a closed parenthesis is an aside too (`Comment. in Epist.
    # ad Rom. 7, 18. (inter opera S. Ambros.). Seq. locus est ibid. v. 22.`): mask
    # those spans before testing governance.
    atext = list(text)
    for a, b in spans:
        atext[a:b + 1] = " " * (b + 1 - a)
    atext = "".join(atext)
    ant, how = None, ""

    # (a) same note
    for j in range(i - 1, -1, -1):
        p = chunk_rows[j]
        if p["section"] != sec:
            break
        # A `loc. cit.` between the locus and the `ibid.` points somewhere the note
        # does not say (III d9 a1 q5 n. 4: `Psalm. 5, 8. — … loc. cit. v. 17. Cfr.
        # ibid. 6, 19` is I Cor 6:19, not Ps 6:19). The chain is unreadable: stop.
        if p["raw_text"].lower().startswith("loc"):
            r["_why"] = "a `loc. cit.` intervenes"
            return False
        if _skip_as_antecedent(p):
            continue
        ppos = p["_order"][1]
        if any(a < ppos < b for a, b in spans):
            continue
        if p["subclass"] == "book-unnamed":
            r["_why"] = "book named only in the body (`Libr. N.` barrier)"
            return False
        if p["class"] != "scripture":
            continue
        if author_between(atext, p["_end"], pos, sigla):
            r["_why"] = f"author `{author_between(atext, p['_end'], pos, sigla)}` named between"
            return False
        ant, how = p, "note"
        break

    if ant is None and sec.startswith("apparatus:"):
        who = author_between(atext, 0, pos, sigla)
        if who:
            r["_why"] = f"no scripture locus in the note; author `{who}` named before it"
            return False
        # (b) body-ordinal join
        label = sec.split(":", 1)[1]
        body = [p for p in chunk_rows if p["section"] == "latin_body"
                and p["subclass"] == "body-ordinal" and p["anchor_label"] == label]
        # `ibid. C, V` needs only the body's BOOK; `ibid. v. N` needs its chapter too.
        def join_key(p):
            bcj = _book_chapter(p["normalized_target"])
            if bcj is None:
                return None
            return bcj if co["kind"] == "v" else bcj[0]
        keys = {join_key(p) for p in body}
        if len(keys) == 1 and None not in keys:
            ant, how = body[0], "body"
        elif len(keys) > 1:
            r["_why"] = f"body join through [^{label}] names {len(keys)} different loci"
            return False
        # (c) the `ibid.` opens its note: inherit across the note boundary
        elif not re.search(r"\d", text[:pos]):
            for j in range(i - 1, -1, -1):
                p = chunk_rows[j]
                if not p["section"].startswith("apparatus:"):
                    break
                if p["raw_text"].lower().startswith("loc"):
                    r["_why"] = "opens its note; a `loc. cit.` precedes it"
                    return False
                if _skip_as_antecedent(p):
                    continue
                if p["class"] == "scripture" and p["subclass"] != "book-unnamed" \
                        and _book_chapter(p["normalized_target"]):
                    ant, how = p, "prev-note"
                else:
                    r["_why"] = "opens its note; the previous note's last citation is not scripture"
                    return False
                break
            if ant is None:
                r["_why"] = "no-antecedent"   # may still chain across chunks
                return False
        elif W51_ON and W51_VERS_ONLY_RE.match(text[:pos]) and not re.search(
                r"\d", W51_STRIP_RE.sub("", text[:pos])):
            # D6 / W51 — OFF BY DEFAULT (env CITATIONS_W51=1), awaiting Wilson's ruling: it
            # relaxes ruling 57 C1's "right not to guess". A note that is only `Vers. N; ibid.
            # v. M` names no book; the book (and for `v. M` the chapter) is taken from, in
            # order, (1) the body's scripture record anchored at this note, (2) the chunk's own
            # lemma (a commentary on John c. N is John N), (3) the nearest scripture record
            # before the anchor in the body, looking back past any non-scripture record.
            # Always confidence C: it is an inference, never a printed coordinate.
            ant, how = w51_antecedent(r, sec, chunk_rows, sections), "w51"
            if ant is None:
                r["_why"] = "W51: no body join, no lemma, no scripture before the anchor"
                return False
        else:
            r["_why"] = "the note has a locus of its own the ledger did not capture"
            return False

    if ant is None:
        r["_why"] = r.get("_why") or "no scripture antecedent"
        return False
    ok = apply_coord_ibid(r, ant, how, cfg, qa)
    if ok and how == "w51":
        r["confidence"] = "C"
        r["antecedent"] = f"W51 {ant['subclass']}: {ant['raw_text']}"[:60]
    return ok


def apply_coord_ibid(r, ant, how, cfg, qa, cross_chunk_prefix=""):
    bc = _book_chapter(ant["normalized_target"])
    if not bc:
        r["_why"] = "antecedent has no book"
        return False
    book, ach = bc
    co = r["_coords"]
    chap = ach if co["kind"] == "v" else co["chapter"]
    tgt = f"{book} {chap}:{co['verse']}"
    if co.get("verse_end"):
        tgt += f"-{co['verse_end']}"
    res = "verse"
    if chap > cfg["_meta"].get(book, {}).get("chapters", 999):
        res = "chapter-out-of-range"
        qa.append((r["chunk_id"], r["section"], r["raw_text"],
                   f"chapter {chap} exceeds {book}'s "
                   f"{cfg['_meta'][book].get('chapters')} — digit-confusion candidate"))
    r["class"] = "scripture"
    r["subclass"] = "anaphor->" + ant["subclass"].replace("anaphor->", "")
    r["normalized_target"] = tgt
    r["confidence"] = "B" if how == "body" else "A"
    r["resolution"] = res
    r["ibid_resolved"] = "cross-chunk" if cross_chunk_prefix else "yes"
    tag = {"body": "body: ", "prev-note": "prev note: "}.get(how, "")
    r["antecedent"] = (cross_chunk_prefix + tag + ant["raw_text"])[:60]
    r["_why"] = ""
    return True


ANAPHOR_NOTE_BOUNDARY_VOLUMES = {7}


def resolve_anaphora(chunk_rows, sections=None, cfg=None, qa=None):
    """Resolve bare `ibid.` / `loc. cit.` / `Id.` against the printed sequence.

    Ported from ~/patrologia `scripts/index-work.mjs` (Migne rule 9), which solved this
    first. The rules, and why each one matters here:

      1. **Document order is the only key.** An anaphor carries no target by nature, so
         it can be resolved at index time and never afterwards from the display string.
      2. **Resolve to the nearest preceding NON-anaphoric citation, walking past
         already-resolved anaphors** — otherwise a run of `ibid.`s chains onto itself
         and drifts.
      3. **An anaphor inherits its antecedent's BUCKET**, not just its target. A
         scripture `ibid.` is a scripture record; an `ibid.` after Augustine is an
         authority record and is correctly EXCLUDED rather than counted as a failure.
         This replaces guessing from surrounding words with reading the sequence.
      4. **The text is never rewritten.** `raw_text` keeps Quaracchi's `ibid.` verbatim;
         the inheritance is recorded in `ibid_resolved` / `antecedent`. It is an
         INFERENCE, not a correction, and must never read as an emendation of Quaracchi.
      5. **An anaphor with nothing before it is a real, countable failure** — reported,
         not hidden. It usually means a preceding citation failed to parse.

    Scoped to the chunk: an `ibid.` opening apparatus entry `[^16]` refers back to
    `[^15]`, which a per-entry lookback structurally cannot see. That blind spot was
    31% of this corpus's unresolved anaphora.
    """
    unresolved = 0
    for i, r in enumerate(chunk_rows):
        if r["subclass"] != "relative-bare":
            continue
        if r.get("_own"):  # ruling 344: names its own source
            unresolved += 1
            continue
        if r.get("_coords"):
            if sections is None or not resolve_coord_ibid(i, r, chunk_rows, sections, cfg, qa):
                unresolved += 1
            continue
        ant = None
        for j in range(i - 1, -1, -1):
            p = chunk_rows[j]
            # D5 records (`ultimo`, nominative evangelist) are never the antecedent of a
            # bare `ibid.` / `loc. cit.`: measured on the corpus, 5 of the 11 such binds
            # were editorial `Sum. loc. cit.` / `S. Thom., loc. cit.` / `Augustine, ibidem`
            # that the walk had correctly left unresolvable. Their COORDINATE `ibid. v. N`
            # (note-anchor join, ruling 57 b) is a different path and does use them.
            if p.get("_d5"):
                continue
            # T10 (ruling 37): in Vol VII an apparatus `ibid.` / `loc. cit.` never reaches
            # back into ANOTHER note — the note boundary ends the walk. (Vols I-VI keep the
            # across-note walk this docstring describes: it is the rule they were built on.)
            if (cfg and cfg.get("_citing_volume") in ANAPHOR_NOTE_BOUNDARY_VOLUMES
                    and r["section"].startswith("apparatus:")
                    and p["section"] != r["section"]):
                break
            if p["subclass"] != "relative-bare" and not p["ibid_resolved"]:
                ant = p
                break
        if ant is None:
            unresolved += 1
            continue
        r["class"] = ant["class"]
        r["subclass"] = f"anaphor->{ant['subclass']}"
        r["normalized_target"] = ant["normalized_target"]
        r["confidence"] = ant["confidence"]
        r["resolution"] = ant["resolution"]
        r["ibid_resolved"] = "yes"
        r["antecedent"] = ant["raw_text"][:60]
    return unresolved


def resolve_anaphora_across_chunks(chunks, per_chunk, cfg=None, qa=None):
    """Second pass: an `ibid.` opening a chunk's apparatus can point into the PREVIOUS
    chunk's footer, because a printed page's footnote register routinely splits across
    a chunk boundary ("per-page footer splits are the NORM" — repo CLAUDE.md).

    Deliberately narrow, so this reads a recorded fact instead of guessing an order:

      * **Apparatus entries only.** A scholion's or a running body's `ibid.` belongs to
        a different discourse; the previous chunk's scholion is a different scholion.
      * **Only when the two chunks SHARE a printed page** — that is what makes them one
        footnote register rather than two adjacent ones. Chunk order comes from
        `printed_pages`, which is recorded per chunk, not inferred from ids.
      * **Marked `cross-chunk`, not `yes`.** A cross-chunk inheritance is a weaker claim
        than a within-chunk one and must stay separately auditable.

    Measured on the full corpus: of 259 unresolved anaphora, 127 are in apparatus, and
    94 of those share a page with their predecessor. The other 165 are left alone.
    """
    order = {}
    for c in chunks:
        if c.pages:
            order.setdefault(c.volume, []).append(c)
    for v in order:
        order[v].sort(key=lambda c: (min(c.pages), c.cid))

    prev_of = {}
    for lst in order.values():
        for i in range(1, len(lst)):
            prev_of[lst[i].cid] = lst[i - 1]

    for c in chunks:
        prev = prev_of.get(c.cid)
        if not prev or not (set(c.pages) & set(prev.pages)):
            continue
        tail = None
        for r in reversed(per_chunk.get(prev.cid, [])):
            if (not r["subclass"].startswith("relative-bare") and r["ibid_resolved"] != "cross-chunk"
                    and not r.get("_d5")):
                tail = r
                break
        if tail is None:
            continue
        first_note = next((f"apparatus:{lab}" for lab in c.apparatus
                           if not lab.startswith("tr-")), None)
        for r in per_chunk.get(c.cid, []):
            if r["subclass"] != "relative-bare" or r["ibid_resolved"]:
                continue
            if r.get("_own"):  # ruling 344: names its own source
                continue
            if not r["section"].startswith("apparatus:"):
                continue
            # T10: with the note boundary in force (Vol VII) only the chunk's FIRST note can
            # be continued from the previous chunk's footer; a later note that found no
            # antecedent in its own note stays unresolvable.
            if c.volume in ANAPHOR_NOTE_BOUNDARY_VOLUMES:
                if r["section"] != first_note:
                    continue
                # ... and only if the note actually OPENS with the anaphor (an `ibid.` in
                # the middle of a note, after a work this ledger does not record, is not
                # a continuation of the previous chunk's footer).
                if not re.match(r"\s*(?:Vers\.\s*\d+\.?\s*[—-]?\s*)?(?:[Ii]bid|[Ll]oc\. cit)",
                                c.apparatus.get(r["section"].split(":", 1)[1], "")):
                    continue
            if r.get("_coords"):
                # Ruling 57: a coordinate `ibid.` crosses a chunk boundary only on the
                # same terms as a note boundary — it opened its note and found no
                # antecedent in this chunk at all — and only onto a scripture locus.
                if r.get("_why") == "no-antecedent":
                    if tail["class"] == "scripture" and tail["subclass"] != "book-unnamed":
                        apply_coord_ibid(r, tail, "prev-note", cfg, qa,
                                         cross_chunk_prefix=f"{prev.cid}: ")
                    else:
                        r["_why"] = "opens the chunk's first note; the previous chunk's last citation is not scripture"
                continue
            r["class"] = tail["class"]
            r["subclass"] = f"anaphor->{tail['subclass'].replace('anaphor->', '')}"
            r["normalized_target"] = tail["normalized_target"]
            r["confidence"] = tail["confidence"]
            r["resolution"] = tail["resolution"]
            r["ibid_resolved"] = "cross-chunk"
            r["antecedent"] = f"{prev.cid}: {tail['raw_text'][:48]}"

    return sum(1 for rs in per_chunk.values() for r in rs
               if r["subclass"] == "relative-bare" and not r["ibid_resolved"])


def extract(chunks, cfg, by_locus, by_dist, by_page, by_id):
    rows, qa = [], []
    per_chunk = {}
    unit_index = build_unit_index(by_id)
    para_index = build_paragraph_index(by_id)
    luc_index = build_luc_index(by_id)
    eccle_index = build_eccle_index(by_id)
    scanners = (scan_scripture_apparatus, scan_scripture_book_unnamed,
                scan_scripture_body, scan_scripture_evangelist,
                scan_sentences, scan_chain_continuation, scan_relative,
                scan_page, scan_work, scan_ioan_paragraph, scan_lucam,
                scan_eccle)

    for c in chunks:
        cfg["_citing_volume"] = c.volume
        # DOCUMENT ORDER is the resolution key for anaphora, so records are collected
        # per chunk and sorted before the `ibid.` pass runs. Apparatus entries arrive
        # from split_sections in file order, which is Quaracchi's printed order.
        sections = [("latin_body", c.latin_body), ("scholion", c.scholion)]
        # Translator's notes (`tr-` labels) are our voice, not Quaracchi's: never indexed
        # (ruling 24, Vol VI Ecclesiastes work-close gate, 2026-10-11).
        sections += [(f"apparatus:{lab}", txt) for lab, txt in c.apparatus.items()
                     if not lab.startswith("tr-")]
        chunk_rows = []

        for sec_i, (section, text) in enumerate(sections):
            if not text:
                continue
            is_app = section.startswith("apparatus:")
            app_label = section.split(":", 1)[1] if is_app else ""

            lucam_spans = luc_spans(text)
            joined = None
            # Where each chapter reference opens in the body: a note's `Vers. N` belongs to the LAST of
            # them before its marker (`Genesis trigesimo secundo. ...; Marci nono[^5]` + `Vers. 44` is Mark).
            opens = [] if is_app else sorted(q["pos"] for sc in (scan_scripture_body, scan_scripture_evangelist)
                                             for q in sc(text, cfg) if q.get("sub") == "body-ordinal")
            if is_app:
                host = c.latin_body if f"[^{app_label}]" in c.latin_body else c.scholion
                if (c.cid, app_label) not in BOOK_ONLY_REFUSED:
                    joined = scan_book_only_note(app_label, text, host or "", cfg)
            extra = ((lambda _t, _c: [joined]),) if joined else ()
            for scanner in scanners + extra + ((scan_cioan_units,) if c.work == CIOAN_WORK else ()):
                # Body ordinals are a body phenomenon; apparatus never uses them.
                if scanner in (scan_scripture_body, scan_scripture_evangelist) and is_app:
                    continue
                for rec in scanner(text, cfg):
                    # Ruling 24 (Lucam): a Luke-commentary citation is not also a Gospel verse.
                    if rec["cls"] == "scripture" and any(
                            a <= rec["pos"] < b for a, b in lucam_spans):
                        continue
                    # The join has read the book in the body: the `Libr. N.` barrier is not needed.
                    if joined and rec["sub"] == "book-unnamed" and rec["pos"] <= joined["pos"]:
                        continue
                    anchor = app_label if is_app else nearest_anchor(text, rec["pos"] + len(rec["raw"]))

                    # Tier B join: body chapter + anchor -> apparatus `Vers. N`.
                    if rec.get("sub") == "body-ordinal" and anchor and anchor in c.apparatus:
                        end = rec["pos"] + len(rec["raw"])
                        mark = ANCHOR_RE.search(text, end, end + 60)
                        later = next((p for p in opens if end <= p < mark.start()), None)
                        # `ad Galatas quinto; et ad Romanos septimo[^2]`: one pair, one note, and its `Vers.` is the first's
                        pair = later is not None and re.fullmatch(r"[;,.]?\s+et\s+(?:\w+\s+)?", text[end:later])
                        vm = None if later is not None and not pair else VERS_RE.search(c.apparatus[anchor])
                        if vm:
                            rec["verse"] = int(vm.group(1))
                            rec["conf"] = "B"

                    if rec["sub"] == "book-unnamed":
                        tgt, res, conf = "", "unresolvable", ""
                    elif rec["cls"] == "scripture":
                        tgt = f"{rec['book']} {rec['chapter']}"
                        if rec.get("verse"):
                            tgt += f":{rec['verse']}"
                            if rec.get("verse_end"):
                                tgt += f"-{rec['verse_end']}"
                        res = "verse" if rec.get("verse") else "chapter"
                        if rec.get("over_chapters"):
                            res = "chapter-out-of-range"
                            qa.append((c.cid, section, rec["raw"],
                                       f"chapter {rec['chapter']} exceeds {rec['book']}'s "
                                       f"{cfg['_meta'][rec['book']].get('chapters')} — digit-confusion candidate"))
                        conf = rec["conf"]
                    elif rec["cls"] == "authority":
                        tgt, res, conf = "", "excluded", ""
                    elif rec["sub"] in ("logical", "relative", "relative-inherited",
                                        "chain-continuation"):
                        tgt, res = resolve_locus(rec, c, by_locus, by_dist)
                        conf = ""
                        if res == "dangling":
                            qa.append((c.cid, section, rec["raw"],
                                       "target locus does not exist — digit-confusion candidate"))
                    elif rec["sub"] == "relative-bare":
                        tgt, res, conf = "", "unresolvable", ""
                    elif rec["sub"] == "page":
                        tgt, res = resolve_page(rec, c, by_page, by_id)
                        conf = ""
                        if res == "dangling":
                            qa.append((c.cid, section, rec["raw"],
                                       f"no chunk owns printed page {rec['page']} "
                                       f"of tom. {rec.get('tom') or c.volume}"))
                    elif rec["sub"] == "work":
                        tgt, res = resolve_work(rec, by_id)
                        conf = ""
                    elif rec["sub"] == "cioan-unit":
                        tgt, res = resolve_cioan_unit(rec, unit_index)
                        conf = ""
                    elif rec["sub"] == "ioan-paragraph":
                        tgt, res = resolve_ioan_paragraph(rec, para_index)
                        conf = ""
                        if res == "dangling":
                            qa.append((c.cid, section, rec["raw"],
                                       f"no pericope holds Ioan. c. {rec['chap']} n. {rec['n']}"))
                    elif rec["sub"] == "lucam":
                        tgt, res = resolve_lucam(rec, luc_index)
                        conf = ""
                    elif rec["sub"] == "eccle":
                        tgt, res = resolve_eccle(rec, eccle_index)
                        conf = ""
                        if res == "dangling":
                            qa.append((c.cid, section, rec["raw"],
                                       f"no Ecclesiastes chunk holds c. {rec['chap']} v. {rec['n']}"))
                    else:
                        continue

                    chunk_rows.append({
                        "chunk_id": c.cid, "volume": c.volume, "section": section,
                        "anchor_label": anchor, "class": rec["cls"],
                        "subclass": rec["sub"],
                        "raw_text": re.sub(r"\s+", " ", rec["raw"])[:120],
                        "normalized_target": tgt, "confidence": conf,
                        "resolution": res, "ibid_resolved": "",
                        "antecedent": "",
                        "_order": (sec_i, rec["pos"]),
                        "_end": rec["pos"] + len(rec["raw"]),
                        "_coords": rec.get("ibid_coords"),
                        "_d5": rec.get("_d5", False),
                        "_own": rec.get("own_source", False),
                    })

        for cid_, sec_, raw_, lchap, lverse, _why in LUCAM_SITES:
            if cid_ != c.cid:
                continue
            stext = dict(sections).get(sec_, "")
            at = stext.find(raw_)
            if at < 0:
                qa.append((c.cid, sec_, raw_, "⚠ LUCAM_SITES entry not found in its note — "
                                              "the table is stale; fix the entry, not the chunk"))
                continue
            tgt_, res_ = resolve_lucam({"chap": lchap, "n": lverse, "kind": "v"}, luc_index)
            chunk_rows.append({
                "chunk_id": c.cid, "volume": c.volume, "section": sec_,
                "anchor_label": sec_.split(":", 1)[1] if sec_.startswith("apparatus:") else "",
                "class": "crossref", "subclass": "lucam", "raw_text": raw_,
                "normalized_target": tgt_, "confidence": "", "resolution": res_,
                "ibid_resolved": "", "antecedent": "",
                "_order": ([n for n, _ in sections].index(sec_), at),
                "_end": at + len(raw_), "_coords": None, "_d5": False,
            })

        chunk_rows.sort(key=lambda r: r["_order"])
        resolve_anaphora(chunk_rows, dict(sections), cfg, qa)
        per_chunk[c.cid] = chunk_rows
        rows.extend(chunk_rows)

    resolve_anaphora_across_chunks(chunks, per_chunk, cfg, qa)
    apply_d1_sites(per_chunk, qa)
    unresolved_anaphora = sum(1 for rs in per_chunk.values() for r in rs
                              if r["subclass"] == "relative-bare" and not r["ibid_resolved"])
    return rows, qa, unresolved_anaphora


COLUMNS = ["chunk_id", "volume", "section", "anchor_label", "class", "subclass",
           "raw_text", "normalized_target", "confidence", "resolution",
           "ibid_resolved", "antecedent", "anchor"]


def dedupe(rows):
    """One record per occurrence. Overlapping scanners (a `pag.` inside a `Sent.`
    tail, say) can both fire; keep the first, drop exact duplicates."""
    seen, out = set(), []
    for r in rows:
        k = (r["chunk_id"], r["section"], r["class"], r["subclass"],
             r["raw_text"], r["normalized_target"])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--volumes", default="1,2,3,4,5,6,7,8,9",
                    help="volumes to EMIT records for. Resolution always indexes the "
                         "whole corpus — a vol5 cross-ref targets vols I-IV, so a "
                         "subset index would report the rest of the corpus as dangling.")
    ap.add_argument("--vol1-max-d", type=int, default=None,
                    help="pilot guard: only vol1 distinctions <= N")
    ap.add_argument("--out", default=LEDGER)
    ap.add_argument("--qa", default=QA_REPORT)
    ap.add_argument("--sample", type=int, default=0,
                    help="write N randomly sampled records to manual-review/ for hand-verification")
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()

    cfg = load_books()
    vols = [int(v) for v in args.volumes.split(",") if v.strip()]

    # Glob, never recurse — vol1/_backup-*/ holds 538 stale files (INDEX-PLAN.md).
    # ⛔ THE CORPUS RANGE IS DERIVED FROM VOLUME_COMPLETE, NEVER WRITTEN OUT.
    # It was once the literal (1, 2, 3, 4, 5), independent of --volumes: adding
    # a volume to the flag then emitted ZERO records for it, silently, because
    # no chunk of it was ever loaded into `corpus` to be filtered. The run
    # printed a clean summary with an UNCHANGED record total — the only tell.
    # Caught 2026-09-19 on Vol VI's first chunk. Resolution still always indexes
    # the WHOLE corpus, which is why this list is not `vols`.
    glob_ = __import__("glob").glob
    all_paths = [p for v in sorted(VOLUME_COMPLETE)
                 for p in sorted(glob_(os.path.join(ROOT, f"vol{v}", "*.md")))]
    corpus = [c for c in (Chunk(p) for p in all_paths) if c.cid]
    by_locus, by_dist, by_page, by_id = build_indexes(corpus)

    def in_scope(c):
        if c.volume not in vols:
            return False
        if c.volume == 1 and args.vol1_max_d is not None:
            return c.dist is not None and c.dist <= args.vol1_max_d
        return True

    chunks = [c for c in corpus if in_scope(c)]
    rows, qa, unresolved_anaphora = extract(chunks, cfg, by_locus, by_dist, by_page, by_id)
    rows = dedupe(rows)
    print("scholion loc. cit. freed from a body verse:", unbind_scholion_verses(rows))
    slip_notes = apply_printed_slips(rows) + apply_crossref_slips(rows, qa)
    assign_anchors(rows, by_id)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("\t".join(COLUMNS) + "\n")
        for r in rows:
            fh.write("\t".join(str(r[c]).replace("\t", " ") for c in COLUMNS) + "\n")

    # ---- census assertion (tools/check-vol5-census.py pattern) -------------------
    roster_ledger = {r["chunk_id"] for r in rows}
    roster_disk = {c.cid for c in chunks}
    silent = sorted(roster_disk - roster_ledger)

    write_qa(args.qa, chunks, rows, qa, silent, cfg, vols, slip_notes)
    if args.sample:
        write_sample(rows, args.sample, args.seed)

    report(chunks, rows, qa, silent, unresolved_anaphora)
    coord = [r for r in rows if r.get("_coords")]
    print(f"coordinate ibid. (r.57): {len(coord)}  honoured "
          f"{sum(1 for r in coord if r['ibid_resolved'])}  left unresolvable "
          f"{sum(1 for r in coord if not r['ibid_resolved'])}")
    print(f"printed slips (r.57 C2) : {sum(1 for n in slip_notes if not n[3].startswith('⚠'))} "
          f"annotated, {sum(1 for n in slip_notes if n[3].startswith('⚠'))} stale")
    return 0


def report(chunks, rows, qa, silent, unresolved_anaphora=0):
    scrip = [r for r in rows if r["class"] == "scripture"]
    cross = [r for r in rows if r["class"] == "crossref"]
    auth = [r for r in rows if r["class"] == "authority"]

    print(f"chunks scanned          : {len(chunks)}")
    print(f"ledger records          : {len(rows)}")
    print(f"  scripture             : {len(scrip)}")
    print(f"  crossref              : {len(cross)}")
    print(f"  authority (excluded)  : {len(auth)}")
    if scrip:
        tiers = Counter(r["confidence"] for r in scrip)
        tot = len(scrip)
        print("  scripture confidence  : " + "  ".join(
            f"{t}={tiers.get(t,0)} ({tiers.get(t,0)/tot:.0%})" for t in ("A", "B", "C")))
    if cross:
        res = Counter(r["resolution"] for r in cross)
        tot = len(cross)
        print("  crossref resolution   : " + "  ".join(
            f"{k}={v} ({v/tot:.0%})" for k, v in res.most_common()))
    within = sum(1 for r in rows if r["ibid_resolved"] == "yes")
    cross = sum(1 for r in rows if r["ibid_resolved"] == "cross-chunk")
    still = sum(1 for r in rows if r["subclass"] == "relative-bare" and not r["ibid_resolved"])
    print(f"  anaphora resolved     : {within} within-chunk + {cross} cross-chunk"
          f"  (unresolved: {still})")
    print(f"QA flags                : {len(qa)}")
    print(f"chunks with no citation : {len(silent)}")


def write_qa(path, chunks, rows, qa, silent, cfg, vols, slip_notes=()):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("# Citation QA report\n\n")
        fh.write("> Generated by `tools/build-citations.py` — **derived, do not hand-edit.**\n")
        fh.write(f"> Volumes scanned: {', '.join(map(str, vols))}. "
                 f"{len(chunks)} chunks, {len(rows)} ledger records.\n\n")

        fh.write("## Dangling and out-of-range citations\n\n")
        fh.write("Each line is a citation whose target should exist and does not, or a "
                 "scripture chapter beyond the book's length. Per CLAUDE.md these are "
                 "**digit-confusion candidates** (the 1/4 and 3/5 classes) — settle each "
                 "off the 450 dpi band, never off the raw.\n\n")
        if qa:
            fh.write("| Chunk | Section | Raw | Problem |\n|---|---|---|---|\n")
            for cid, sec, raw, why in sorted(qa):
                fh.write(f"| `{cid}` | {sec} | `{raw}` | {why} |\n")
        else:
            fh.write("_None._\n")

        # NOTE THE ANAPHORA THAT DID NOT RESOLVE — a count is not a defect list.
        una = [r for r in rows
               if r["subclass"] == "relative-bare" and not r["ibid_resolved"]]
        fh.write("\n## Unresolved anaphora (`ibid.` / `loc. cit.` with no antecedent)\n\n")
        fh.write("An anaphor carries no target of its own, so it is resolved from the "
                 "printed sequence or not at all. These found nothing to point at.\n\n"
                 "**Most are a SCOPE boundary, not a parser gap** (checked by hand on a "
                 "sample): they point at a patristic or philosophical work — `Aug. loc. "
                 "cit. c. 4. … ibid. c. 5.`, a note on Victorinus citing Porphyry — and "
                 "this ledger deliberately does not record non-Sentences authority "
                 "works. There is nothing to inherit because the antecedent was never "
                 "captured, by design. **They would resolve for free if the deferred "
                 "authorities index is ever built.** Read the list for the minority that "
                 "point at scripture or a Sentences locus; those are real parser gaps.\n\n")
        fh.write("Two classes are deliberately NOT chained across a chunk boundary: an "
                 "anaphor in a **scholion or running body** (a different discourse from "
                 "the previous chunk's), and one whose predecessor **shares no printed "
                 "page** (no common footnote register). Chaining either would be "
                 "inference, not reading.\n\n")
        if una:
            byvol = defaultdict(list)
            for r in una:
                byvol[r["volume"]].append(r)
            fh.write(f"**{len(una)} total** — "
                     + " · ".join(f"vol {v}: {len(rs)}" for v, rs in sorted(byvol.items()))
                     + "\n\n| Chunk | Section | Raw |\n|---|---|---|\n")
            for r in sorted(una, key=lambda r: (r["volume"], r["chunk_id"], r["section"])):
                fh.write(f"| `{r['chunk_id']}` | {r['section']} | `{r['raw_text']}` |\n")
        else:
            fh.write("_None._\n")

        fh.write("\n## Printed slips filed as printed (ruling 57, C2 override table)\n\n")
        fh.write("Quaracchi's own wrong book, chapter or verse, transcribed as printed "
                 "(rulings 37/48). The ledger indexes the text as printed and never "
                 "emends it; each slip is listed here with the passage meant. Source: "
                 "`PRINTED_SLIPS` in `tools/build-citations.py`.\n\n")
        if slip_notes:
            fh.write("| Chunk | Section | Raw | Note |\n|---|---|---|---|\n")
            for cid, sec, raw, why in slip_notes:
                fh.write(f"| `{cid}` | {sec} | `{raw}` | {why} |\n")
        else:
            fh.write("_None._\n")

        coord_un = [r for r in rows if r.get("_coords") and not r["ibid_resolved"]]
        fh.write("\n## Coordinate `ibid.` left unresolvable (ruling 57, C1)\n\n")
        fh.write("An `ibid. C, V` / `ibid. v. N` keeps its own coordinates and takes only "
                 "its BOOK (for `v. N`, book and chapter) from an antecedent. These found "
                 "no antecedent the rules allow, and are left unresolvable rather than "
                 "guessed. They also appear in the anaphora list above.\n\n")
        if coord_un:
            fh.write("| Chunk | Section | Raw | Why |\n|---|---|---|---|\n")
            for r in sorted(coord_un, key=lambda r: (r["volume"], r["chunk_id"], r["section"])):
                fh.write(f"| `{r['chunk_id']}` | {r['section']} | `{r['raw_text']}` | "
                         f"{r.get('_why') or ''} |\n")
        else:
            fh.write("_None._\n")

        fh.write("\n## Chunks contributing no citation record\n\n")
        fh.write("Expected for short divisio/littera chunks; a quaestio here is worth a look.\n\n")
        fh.write("\n".join(f"- `{c}`" for c in silent) if silent else "_None._")
        fh.write("\n")


def write_sample(rows, n, seed):
    rnd = random.Random(seed)
    picked = rnd.sample(rows, min(n, len(rows)))
    picked.sort(key=lambda r: (r["chunk_id"], r["section"]))
    os.makedirs(os.path.dirname(SAMPLE_OUT), exist_ok=True)
    with open(SAMPLE_OUT, "w", encoding="utf-8") as fh:
        fh.write("# Citation pilot — hand-verification sample\n\n")
        fh.write(f"> Generated by `--sample {n} --seed {seed}`. **Verdicts are blank: "
                 "fill them by reading each row against its own chunk file.** The frozen, "
                 "hand-verified Phase 0 snapshot is `citation-pilot-sample.md`.\n\n")
        fh.write("| # | Chunk | Section | Anchor | Class | Raw | Target | Conf | Resolution | Verdict |\n")
        fh.write("|---|---|---|---|---|---|---|---|---|---|\n")
        for i, r in enumerate(picked, 1):
            fh.write(f"| {i} | `{r['chunk_id']}` | {r['section']} | {r['anchor_label']} | "
                     f"{r['subclass']} | `{r['raw_text']}` | `{r['normalized_target']}` | "
                     f"{r['confidence']} | {r['resolution']} |  |\n")
    print(f"sample written          : {SAMPLE_OUT} ({len(picked)} records)")


if __name__ == "__main__":
    sys.exit(main())
