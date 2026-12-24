#!/usr/bin/env python3
"""Build the downloadable PDFs of one work, English and Latin, for the site.

Uses the page-marker, footnote and heading code of build-latin-pdf.py and
build-english-pdf.py; only the cover and the file name differ from a tome.

    python3 tools/build-work-pdf.py breviloquium     # or: sentences-1, or: all
    -> site-astro/public/pdf/bonaventure-breviloquium-{english,latin}.pdf
"""
import importlib.util
import json
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), REPO / "tools" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bep = load("build-english-pdf")
blp = bep.blp
OUT = REPO / "site-astro" / "public" / "pdf"


def key(book):
    """File key: the slug, except the four Sentences books, which share one."""
    return f"sentences-{book['id']}" if book["slug"] == "sentences" else book["slug"]


TYPE_RANK = {"littera": 0, "littera-magistri": 0, "divisio": 1, "dubia": 3}


def printed_order(book):
    """Same rule as site-astro/src/lib/data.mjs: in a distinction with more than one
    pars, rank by first printed page, then pars, then type, so each pars closes
    before the next opens (content.json ranks type first)."""
    if book["slug"] != "sentences":
        return book
    for d in book["distinctions"]:
        qs = d["questions"]
        if d["id"] == 0 or not any((q.get("pars") or 0) > 1 for q in qs):
            continue

        def k(iq):
            i, q = iq
            return ((q.get("pages") or [0])[0], q.get("pars") or (99 if q["type"] == "dubia" else 0),
                    TYPE_RANK.get(q["type"], 2), q.get("articulus") or 0, q.get("quaestio") or 0, i)
        d["questions"] = [q for _, q in sorted(enumerate(qs), key=k)]
    return book


def build(book, lang):
    tome = book.get("tome", book["id"])
    roman = blp.ROMAN[tome]
    blp._last_page[0] = None
    if lang == "english":
        md, n = bep.tome_markdown([book])
        tpl = bep.template().replace(" Working copy, not for distribution.", " Translation licensed CC BY-NC 4.0.")
        tpl = tpl.replace("#text(size: 18pt)[Tome $tome$]", "#text(size: 22pt)[$worktitle$]")
        tpl = tpl.replace("Opera Omnia in English", "From the Opera Omnia, in English")
        title = book["titleEn"]
        doc, run = f"St. Bonaventure, {title} (English)", f"St. Bonaventure, {title}"
        sub = f"Quaracchi edition, volume {roman}, pages {book['pages'][0]}–{book['pages'][1]}"
    else:
        md, n = blp.tome_markdown([book], tome)
        tpl = blp.TEMPLATE.replace("#text(size: 18pt)[Tomus $tome$]", "#text(size: 22pt)[$worktitle$]")
        title = book["titleLa"]
        doc, run = f"S. Bonaventurae {title} (Latin)", f"S. Bonaventurae {title}"
        sub = f"Tomus {roman}, pp. {book['pages'][0]}–{book['pages'][1]}"
    # Footnotes restart at every level-1 and level-2 heading (distinction, part, chapter),
    # as Quaracchi's do, instead of running to 700+ through a whole book.
    for lvl, head in ((1, "#show heading.where(level: 1): it => { pagebreak(weak: true);"), (2, "#show heading.where(level: 2): it => { v(1.4em);")):
        assert head in tpl, f"level-{lvl} heading rule changed in the tome template"
        tpl = tpl.replace(head, head.replace("{ ", "{ counter(footnote).update(0); ", 1))
    assert "$worktitle$" in tpl, "cover text changed in the tome template"
    OUT.mkdir(parents=True, exist_ok=True)
    pdf = OUT / f"bonaventure-{key(book)}-{lang}.pdf"
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t / "text.md").write_text(md)
        (t / "template.typ").write_text(tpl)
        subprocess.run(["pandoc", str(t / "text.md"), "-f", "markdown-implicit_figures-auto_identifiers",
                        "-t", "typst", "--template", str(t / "template.typ"), "-o", str(t / "text.typ"),
                        "-V", f"tome={roman}", "-V", f"worktitle={title}", "-V", f"subtitle={sub}",
                        "-V", f"doctitle={doc}", "-V", f"runhead={run}", "-V", f"date={date.today().isoformat()}",
                        "-V", "outline2=true"], check=True)
        subprocess.run(["typst", "compile", str(t / "text.typ"), str(t / "raw.pdf")], check=True)
        subprocess.run(["qpdf", "--object-streams=generate", "--recompress-flate", "--compression-level=9",
                        str(t / "raw.pdf"), str(pdf)], check=True)
    pages = subprocess.run(["qpdf", "--show-npages", str(pdf)], capture_output=True, text=True).stdout.strip()
    print(f"{pdf.relative_to(REPO)}: {n} chunks, {pages} pages, {pdf.stat().st_size / 1e6:.1f} MB")


def main():
    data = json.loads(blp.CONTENT.read_text())
    args = sys.argv[1:]
    books = data if args == ["all"] else [b for b in data if key(b) in args]
    for book in books:
        printed_order(book)
        for lang in ("english", "latin"):
            try:
                build(book, lang)
            except Exception as e:  # keep going; report at the end
                print(f"FAILED {key(book)} {lang}: {e}", flush=True)


if __name__ == "__main__":
    main()
