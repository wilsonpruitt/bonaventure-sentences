#!/usr/bin/env python3.11
"""Vol IX: expand short note lines in a chunk's `## Apparatus` into the full La / En form, in place.

Write   p179-2 Vers. 11.                                   (a pure reference: the English is made by rule)
        p179-3 Habetur in solo C. || Found in C alone.     (anything else: Latin || English, both by hand)
        tr-codex || Translator's note: ...                 (English only)
A line without `||` that holds a word this file does not know is REFUSED, never guessed at. Lines already in the
full form are left alone. Then prints the marker check: every note once in each language, every marker with a note.

Usage: python3.11 tools/expand-notes.py vol9/<chunk>.md ...
"""
import re, sys

BOOKS = dict(Gen="Gen.", Exod="Exod.", Lev="Lev.", Levit="Lev.", Num="Num.", Deut="Deut.", Ios="Jos.", Iudic="Judges", Ruth="Ruth",
    Reg="Kings", Par="Par.", Esdr="Esd.", Tob="Tob.", Iudith="Judith", Esth="Esth.", Iob="Job", Psalm="Ps.", Ps="Ps.",
    Prov="Prov.", Eccle="Eccles.", Cant="Cant.", Sap="Wisd.", Eccli="Ecclus.", Isai="Isa.", Ierem="Jer.", Thren="Lam.",
    Baruch="Baruch", Ezech="Ezech.", Dan="Dan.", Osee="Osee", Ioel="Joel", Amos="Amos", Ionas="Jonas", Mich="Mich.",
    Habac="Hab.", Soph="Soph.", Agg="Agg.", Zach="Zach.", Malach="Mal.", Mach="Mach.", Matth="Matt.", Marc="Mark",
    Luc="Luke", Ioan="John", Act="Acts", Rom="Rom.", Cor="Cor.", Gal="Gal.", Eph="Eph.", Ephes="Eph.", Philipp="Phil.",
    Coloss="Col.", Col="Col.", Thess="Thess.", Tim="Tim.", Tit="Tit.", Hebr="Heb.", Iac="Jas.", Petr="Pet.", Iudae="Jude",
    Apoc="Apoc.", Vers="Vers.", Cap="Chap.")
WORDS = {"sequitur": "there follows", "sequuntur": "there follow", "Sequitur": "There follows", "Sequuntur": "There follow",
    "respicitur": "the allusion is to", "respiciuntur": "the allusions are to", "et": "and", "deinde": "then", "dein": "then",
    "Respicitur": "The allusion is to", "Respiciuntur": "The allusions are to", "Libr": "Book", "infra": "below", "ibid": "ibid.", "Cfr": "Cf.", "cfr": "cf.", "v": "v.", "c": "c.", "n": "n.", "seq": "f.", "seqq": "ff."}


def english(la):
    out = []
    for tok in re.findall(r"[^\W\d_]+\.?|\d+(?:-\d+)?|[;,.—:]", la):
        w = tok.rstrip(".")
        if re.fullmatch(r"\d+(-\d+)?|[;,.—:]", tok): out.append(tok)
        elif re.fullmatch(r"I{1,3}|IV", w): out.append(w)
        elif w in BOOKS: out.append(BOOKS[w])
        elif w in WORDS: out.append(WORDS[w])
        else: return None, tok
    s = " ".join(out)
    s = re.sub(r" ([;,.:])", r"\1", s)
    s = re.sub(r"(\d)\. (ff?\.|and|c\.|v\.)", r"\1 \2", s)            # `10. seq.` -> `10 f.`; `17. et` -> `17 and`
    s = re.sub(r"(\d)\. (?=\d)", r"\1, ", s)                           # `6. 7` -> `6, 7`
    s = re.sub(r"\.{2,}", ".", s)
    return (s if s.endswith(".") else s + "."), None


bad = 0
for f in sys.argv[1:] or sys.exit("give the chunk files"):
    t = open(f, encoding="utf-8").read()
    a = t.index("\n## Apparatus\n") + len("\n## Apparatus\n"); b = t.index("\n## Notes\n", a)
    out, n = [], 0
    for line in t[a:b].split("\n"):
        m = re.match(r"^((?:p\d+[a-z]*-|tr-)[\w-]+)\s+(.+)$", line)
        if not m: out.append(line); continue
        lab, body = m[1], m[2].strip()
        if "||" in body:
            la, en = (x.strip() for x in body.split("||", 1))
        else:
            la, (en, unknown) = body, english(body)
            if en is None:
                print(f"{f}: {lab}: I do not know `{unknown}`; give the English after ||"); bad = 1; out.append(line); continue
        n += 1
        out += [f"[^{lab}]: **En.** {en}", ""] if lab.startswith("tr-") else [f"[^{lab}]: **La.** {la}", "", f"     **En.** {en}", ""]
    new = t[:a] + re.sub(r"\n{3,}", "\n\n", "\n".join(out)) + t[b:]
    if n: open(f, "w", encoding="utf-8").write(new)
    L, E = (new[new.index(f"\n## {x}\n"):new.index(f"\n## {y}\n")] for x, y in (("Latin", "English"), ("English", "Apparatus")))
    marks = lambda s: re.findall(r"\[\^([\w-]+)\]", s)
    defs = re.findall(r"^\[\^([\w-]+)\]:", new, re.M); own = [d for d in defs if not d.startswith("tr-")]
    ok = marks(L) == own and [x for x in marks(E) if not x.startswith("tr-")] == own and set(defs) - set(own) == {x for x in marks(E) if x.startswith("tr-")}
    print(f"{f}: {n} expanded; {len(own)} notes, markers in order in both languages: {'yes' if ok else 'NO'}")
    bad |= not ok
sys.exit(bad)
