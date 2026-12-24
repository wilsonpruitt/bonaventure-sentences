#!/usr/bin/env python3
"""Build an English-only reading PDF for a Quaracchi tome.

Companion to tools/build-latin-pdf.py (shares its page-marker, bracket and
heading helpers). Reads site/src/data/content.json (run
`node site/scripts/build-content.mjs` first so it is current) and writes
export/pdf/bonaventure-tomus-<N>-english.pdf. Not for the site: export/ is
gitignored.

Per chunk: the English body, then the English scholion if any. The apparatus
becomes page footnotes: the editors' notes in our English (`en`), and our
translator's notes (`tr-` entries) marked "Tr." Printed Quaracchi page breaks
become small bracketed page numbers, as in the Latin PDF. Our editorial
blockquotes about the apparatus are dropped; quoted verse stays.

    python3 tools/build-english-pdf.py 6 7
"""

import importlib.util
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("blp", REPO / "tools" / "build-latin-pdf.py")
blp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(blp)

CONTENT = blp.CONTENT
OUT_DIR = blp.OUT_DIR
ROMAN = blp.ROMAN

TOME_TITLES = {
    6: ("Commentaries on Holy Scripture",
        "On Ecclesiastes, on the Book of Wisdom, on the Gospel of John, and the Collations on John"),
    7: ("Commentary on the Gospel of Saint Luke", None),
}

# Works the editors print in an Appendix as doubtful; a line under the work title.
WORK_NOTES = {
    20: "Printed by the Quaracchi editors in the Appendix to Tome VII as at the least doubtful (*saltem dubium*).",
    21: "Printed by the Quaracchi editors in the Appendix to Tome VII as at the least doubtful (*saltem dubium*).",
}


def division_title_en(title):
    m = re.match(r"Capitulum ([IVXLC]+)(?::\s*(.*))?$", title)
    if m:
        return f"Chapter {m.group(1)}" + (f": *{m.group(2)}*" if m.group(2) else "")
    m = re.match(r"Collatio ([IVXLC]+)(?::\s*(.*))?$", title)
    if m:
        return f"Collation {m.group(1)}" + (f": *{m.group(2)}*" if m.group(2) else "")
    # The part's own title is kept as printed: the data holds no English for it.
    m = re.match(r"Pars ([IVXLC]+)(?::\s*(.*))?$", title)
    if m:
        return f"Part {m.group(1)}" + (f": *{m.group(2)}*" if m.group(2) else "")
    if title == "Prologus":
        return "Prologue"
    return title


def chunk_markdown(q, key):
    app = {}
    for e in q.get("apparatus", []):
        en = (e.get("en") or "").strip()
        if not en:
            continue
        if e["id"].startswith("tr-"):
            en = f"*Tr.* {en}"
        app[e["id"]] = en
    used = []

    def fn(m):
        fid = m.group(1)
        if fid in app:
            if fid not in used:
                used.append(fid)
            return f"[^{key}-{fid}]"
        return ""

    parts = []
    for field, label in (("english", None), ("englishScholion", "Scholion")):
        t = q.get(field) or ""
        if not t.strip():
            continue
        t = blp.drop_editorial_quotes(t)
        t = re.sub(r"^\s*-{3,}\s*$", "", t, flags=re.M)
        t = re.sub(r"\[\^([^\]]+)\]", fn, t)
        t = blp.escape_brackets(t)
        t = blp.page_markers(t)
        t = blp.shift_headings(t)
        if label:
            t = f"#### {label}\n\n{t}"
        parts.append(t.strip())
    if not parts:
        return ""
    defs = []
    for fid in used:
        note = blp.escape_brackets(re.sub(r"\s+", " ", app[fid]).strip())
        defs.append(f"[^{key}-{fid}]: {note}")
    return "\n\n".join(parts) + "\n\n" + "\n".join(defs) + "\n"


def tome_markdown(books):
    md, n = [], 0
    for b in books:
        md.append(f"# {b.get('titleEn') or b['title']}\n")
        if b["id"] in WORK_NOTES:
            md.append(f"::: {{.worknote}}\n{WORK_NOTES[b['id']]}\n:::\n")
        for dv in b["distinctions"]:
            md.append(f"## {division_title_en(dv['title'])}\n")
            for q in dv["questions"]:
                n += 1
                body = chunk_markdown(q, f"c{n}")
                if body:
                    md.append(body)
    return "\n\n".join(md), n


def template():
    t = blp.TEMPLATE
    t = t.replace('author: "S. Bonaventura"', 'author: "St. Bonaventure"')
    t = t.replace('lang: "la"', 'lang: "en"')
    start = t.index("#page(numbering: none, header: none)[\n  #v(5cm)")
    end = t.index("#page(numbering: none, header: none)[\n  #align(center, text(size: 17pt, smallcaps[Index]))")
    cover = r"""#page(numbering: none, header: none)[
  #v(5cm)
  #align(center)[
    #text(size: 13pt, smallcaps[The Works of the Seraphic Doctor])\
    #v(0.3em)
    #text(size: 26pt)[St. Bonaventure]\
    #v(0.3em)
    #text(size: 14pt, smallcaps[Opera Omnia in English])
    #v(2.2em)
    #text(size: 18pt)[Tome $tome$]
    #v(1em)
    #text(size: 14pt, style: "italic")[$subtitle$]
    $if(subtitle2)$#v(0.4em)
    #text(size: 12.5pt)[$subtitle2$]$endif$
    #v(1fr)
    #text(size: 9.5pt)[A literal English translation of the Quaracchi edition (Ad Claras Aquas, 1882–1902),\ with the editors' apparatus in English. bonaventure.wrootpress.com]
    #v(0.6em)
    #text(size: 8.5pt, fill: luma(90))[Numbers in brackets mark the printed pages of the Quaracchi tome. Footnotes are the editors' apparatus in English,\ renumbered continuously; notes marked _Tr._ are the translator's. Working copy, not for distribution. Built $date$.]
  ]
  #v(2cm)
]
"""
    t = t[:start] + cover + t[end:]
    t = t.replace("smallcaps[Index]", "smallcaps[Contents]")
    return t


def build(tome, data):
    books = [b for b in data if b.get("tome", b["id"]) == tome]
    books.sort(key=blp.first_printed_page)
    blp._last_page[0] = None
    md, n = tome_markdown(books)
    work = OUT_DIR / f"tomus-{tome}"
    work.mkdir(parents=True, exist_ok=True)
    (work / "english.md").write_text(md)
    sub, sub2 = TOME_TITLES[tome]
    tpl = work / "template-en.typ"
    tpl.write_text(template())
    typ = work / "english.typ"
    args = [
        "pandoc", str(work / "english.md"), "-f", "markdown-implicit_figures-auto_identifiers",
        "-t", "typst", "--template", str(tpl), "-o", str(typ),
        "-V", f"tome={ROMAN[tome]}", "-V", f"subtitle={sub}",
        "-V", f"doctitle=St. Bonaventure, Opera Omnia, Tome {ROMAN[tome]} (English)",
        "-V", f"runhead=St. Bonaventure, Works, Tome {ROMAN[tome]}",
        "-V", f"date={date.today().isoformat()}",
        "-V", "outline2=true",
    ]
    if sub2:
        args += ["-V", f"subtitle2={sub2}"]
    subprocess.run(args, check=True)
    pdf = OUT_DIR / f"bonaventure-tomus-{tome}-english.pdf"
    subprocess.run(["typst", "compile", str(typ), str(pdf)], check=True)
    print(f"Tome {ROMAN[tome]}: {n} chunks -> {pdf}")


def main():
    tomes = [int(a) for a in sys.argv[1:]] or sorted(TOME_TITLES)
    data = json.loads(CONTENT.read_text())
    for t in tomes:
        build(t, data)


if __name__ == "__main__":
    main()
