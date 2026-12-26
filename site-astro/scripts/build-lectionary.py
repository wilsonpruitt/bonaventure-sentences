#!/usr/bin/env python3
"""Reading citations of the Roman Lectionary (1998/2002 USA), Sundays, solemnities and feasts.

Source: Felix Just, S.J., https://catholic-resources.org/Lectionary/1998USL.htm (free for
not-for-profit use with credit and a link; /lectionary carries both). Only citations are kept.
Run by hand; the JSON it writes is committed, so the site build needs no network.
"""
import html, json, pathlib, re, urllib.request

BASE = "https://catholic-resources.org/Lectionary/1998USL-"
PAGES = ["Advent", "Christmas", "Lent", "Easter", "OrdinaryA", "OrdinaryB", "OrdinaryC", "Solemnities"]
OUT = pathlib.Path(__file__).resolve().parent.parent / "src/data/roman-lectionary.json"
LABELS = ["First reading", "Psalm", "Second reading", "Acclamation", "Gospel"]


def cell(c):
    c = re.sub(r"<br[^>]*>", " | ", c, flags=re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip(" |")


def rows(page):
    req = urllib.request.Request(BASE + page + ".htm", headers={"User-Agent": "Mozilla/5.0"})
    raw = urllib.request.urlopen(req).read()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError:
        t = raw.decode("cp1252")
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S | re.I):
        yield [cell(x) for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S | re.I)]


def main():
    out = []
    for page in PAGES:
        for c in rows(page):
            # Sunday tables: date, number, name, then five readings.
            if len(c) == 8 and c[1].isdigit():
                num, name, readings, dates = int(c[1]), c[2], c[3:8], c[0]
            # Feast table: number, date and name, rank, first, psalm, second, gospel, years.
            elif len(c) == 8 and c[0].isdigit():
                num, name, dates = int(c[0]), c[1], ""
                readings = [c[3], c[4], c[5], "", c[6]]
            else:
                continue
            out.append({"num": num, "page": page, "name": name, "dates": dates,
                        "readings": [[l, r] for l, r in zip(LABELS, readings) if r and r != "x"]})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(len(out), "rows ->", OUT)


if __name__ == "__main__":
    main()
