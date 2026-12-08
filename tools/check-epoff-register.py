#!/usr/bin/env python3
"""Opusc. XIX (Epistolae officiales) register check, READ-ONLY (ruling 577: the Narbonne register binds).
Adapted from tools/check-narb-register.py: same machinery, glob = vol8/bon-epoff.md, Letter-specific verbs added.
For each legislative / office verb, list the English rendering(s) in the aligned
paragraph of vol8/bon-epoff.md.  Usage: python3 tools/check-narb-register.py [--paras] [--ctx VERB]
Alignment is by body paragraph index within each chunk (Latin / English sections)."""
import re, sys, glob, collections, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = sorted(glob.glob(os.path.join(ROOT, "vol8", "bon-epoff.md")))
def sections(t):
    m = {}
    cur = None
    for ln in t.split("\n"):
        if ln.startswith("## "): cur = ln[3:].strip(); m[cur] = []; continue
        if cur: m[cur].append(ln)
    return m
def paras(lines):
    out = []; buf = []
    for ln in lines:
        if ln.startswith("[^") or ln.startswith("    ") or ln.startswith("<!--") or ln.startswith("#") or ln.startswith(">"):
            if buf: out.append(" ".join(buf)); buf = []
            continue
        if not ln.strip():
            if buf: out.append(" ".join(buf)); buf = []
            continue
        if re.fullmatch(r"\*[^*]+\*\.?", ln.strip()) and not buf:  # printed Latin title line under an English heading
            continue
        buf.append(ln.strip())
    if buf: out.append(" ".join(buf))
    return out
# Latin stem regex -> label ; English candidate regexes
VERBS = {
 "statuimus/statuit": (r"\bstatu(?:imus|it|untur|tum)\b", r"\b(decree[sd]?|establish\w*|ordain\w*|enact\w*|appoint\w*|determine\w*|fix\w*|settle\w*|set)\b"),
 "ordinamus/ordinat": (r"\bordina(?:mus|t|ntur|tum|ri)\b", r"\b(ordain\w*|ordered?|appoint\w*|arrange\w*|decree\w*|direct\w*|regulat\w*)\b"),
 "definimus/definit": (r"\bdefini(?:mus|t|untur|tum)\b", r"\b(defin\w+|determin\w+)\b"),
 "praecipimus/praecipit": (r"\bpraeci(?:pimus|pit|piunt|pitur|piatur|pimus)\b|\bpraecept\w+", r"\b(command\w*|precept\w*|order\w*|bid\w*|enjoin\w*)\b"),
 "iniungimus/iniungit": (r"\biniung\w+|\binjung\w+|\binjunx\w+|\biniunx\w+|\binjunct\w+", r"\b(enjoin\w*|impos\w+|command\w*|charg\w+|lay\w*|inflict\w*|assign\w*)\b"),
 "volumus": (r"\bvolumus\b", r"\b(we will|we wish|we desire|we want|will)\b"),
 "inhibemus": (r"\binhibe\w+", r"\b(forbid\w*|prohibit\w*|restrain\w*|inhibit\w*|interdict\w*)\b"),
 "prohibemus": (r"\bprohibe\w+", r"\b(forbid\w*|prohibit\w*|restrain\w*|inhibit\w*|interdict\w*)\b"),
 "interdicimus": (r"\binterdic\w+", r"\b(interdict\w*|forbid\w*|prohibit\w*)\b"),
 "mandat/mandamus": (r"\bmand(?:at|amus|ant|ari|etur|atur|ent)\b|\bmandatum\b", r"\b(command\w*|charg\w+|enjoin\w*|bid\w*|order\w*|mandate\w*)\b"),
 "iubet/iubemus": (r"\biu(?:b|ss)\w+|\bjub\w+|\bjuss\w+", r"\b(bid\w*|command\w*|order\w*|charg\w+|enjoin\w*|direct\w*)\b"),
 "monemus/exhortamur": (r"\bmone\w+|\bexhort\w+|\badmone\w+", r"\b(admonish\w*|exhort\w*|warn\w*|urge\w*)\b"),
 "cippi": (r"\bcipp\w+", r"\b(box\w*|chest\w*|alms[- ]box\w*|trunk\w*)\b"),
 "quaestuaria": (r"\bquaestuar\w+|\bquestuar\w+", r"\b(gain\w*|profit\w*|trad\w+|commerc\w+|money-?mak\w+)\b"),
 "Discreti": (r"\bDiscret\w+|\bdiscret\w+", r"\b(Discreets?|discreet\w*|delegates?|discretes?)\b"),
 "Definitores": (r"\bDefinitor\w+", r"\b(Definitors?|definers?|diffinitors?)\b"),
 "Visitatores": (r"\bVisitator\w+", r"\b(Visitors?|Visitat\w+|visitors?)\b"),
 "Vicarius": (r"\bVicari\w+", r"\b(Vicars?|vicars?)\b"),
 "Custos": (r"\bCusto\w+|\bCustodi\w+", r"\b(Custod\w+|custod\w+|keepers?)\b"),
 "Guardianus": (r"\bGuardian\w+", r"\b(Guardians?|guardians?|Wardens?)\b"),
 "conventus": (r"\b[Cc]onvent\w+", r"\b(conventual\w*|convents?|Convents?|assembl\w+|gathering\w*)\b"),
 "locus": (r"\bloc(?:us|o|i|um|is)\b", r"\b(places?|houses?|locales?|sites?)\b"),
 "ieiunet": (r"\bieiun\w+", r"\b(fast\w*)\b"),
 "disciplina": (r"\bdisciplin\w+", r"\b(disciplines?|scourg\w+|discipline\w*)\b"),
 "carcer": (r"\bcarcer\w*", r"\b(prison\w*|jail\w*|cell\w*)\b"),
 "expellantur": (r"\bexpell\w+|\bexpuls\w+", r"\b(expel\w*|expulsion|cast out|drive\w*|dismiss\w*)\b"),
 "puniantur": (r"\bpuni\w+", r"\b(punish\w*|penalt\w+|penance)\b"),
 "studium": (r"\bstudi\w+", r"\b(stud\w+|house of study)\b"),
 "hebdomadarius": (r"\bhebdomadari\w+", r"\b(hebdomadar\w+|week'?s? officiant|weekly)\b"),
 "mando/iniungo": (r"\bmando\b|\bmandes\b|\bmandetis\b|\bmandavi\b|\biniungo\b", r"\b(charg\w+|enjoin\w*|command\w*|bid\w*|order\w*)\b"),
 "concedo": (r"\bconcedo\b|\bconcedatis\b|\bconcedunt\w*|\bconcessi\w+", r"\b(grant\w*|concede\w*|allow\w*|concession\w*)\b"),
 "volo": (r"\bvolo\b|\bvolens\b|\bvoluit\b|\bvoluerit\b", r"\b(I will|will|wish\w*|willed|desir\w+)\b"),
 "Occurrit": (r"\bOccurrit\b|\boccurrit\b", r"\b(there occurs|occurs|meets?|presents?)\b"),
 "Sorores": (r"\bSoror\w+|\bDomina\w+ pauper\w+|\bpauper\w+ Domina\w+", r"\b(Sisters?|Poor Ladies|Ladies)\b"),
 "Religio": (r"\bReligion\w+|\bReligio\b", r"\b(religious life|religious order|Order|religion|Religious)\b"),
 "Ministri": (r"\bMinist\w+", r"\b(Ministers?|ministries|ministry|services?|minister)\b"),
 "duplex": (r"\bduplex|\bsemiduplex", r"\b(double|semi-?double)\b"),
}
def run(ctxverb=None, show_paras=False):
    tot = collections.defaultdict(collections.Counter)
    where = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for f in CH:
        t = open(f, encoding="utf-8").read(); s = sections(t)
        lat = paras(s.get("Latin", [])); en = paras(s.get("English", []))
        name = os.path.basename(f)[4:-3]
        if show_paras: print(name, "Latin paras", len(lat), "English paras", len(en))
        n = min(len(lat), len(en))
        for i in range(n):
            for lab, (lr, er) in VERBS.items():
                hits = re.findall(lr, lat[i])
                if not hits: continue
                eh = [m.group(0).lower() for m in re.finditer(er, en[i], re.I)]
                key = ",".join(sorted(set(eh))) or "(none in aligned para)"
                for _ in hits: pass
                tot[lab][key] += len(hits)
                where[lab][key][name] += len(hits)
                if ctxverb and lab == ctxverb:
                    for m in re.finditer(lr, lat[i]):
                        a = max(0, m.start()-60); print(f"[{name} ¶{i+1}] LA …{lat[i][a:m.end()+50]}…")
                    for m in re.finditer(er, en[i], re.I):
                        a = max(0, m.start()-60); print(f"      EN …{en[i][a:m.end()+50]}…")
    if not ctxverb:
        for lab in VERBS:
            if not tot[lab]: continue
            print(f"\n{lab}  (Latin occurrences by aligned-paragraph English candidate set)")
            for k, c in tot[lab].most_common(12):
                print(f"   {c:3d}  {k}   <{', '.join(f'{a}:{b}' for a,b in where[lab][k].items())}>")
if __name__ == "__main__":
    a = sys.argv[1:]
    run(ctxverb=a[a.index("--ctx")+1] if "--ctx" in a else None, show_paras="--paras" in a)

# ---- English-wide verb census (no alignment needed): python3 tools/check-narb-register.py --census
ENG = ["decree","ordain","define","command","enjoin","impose","charge","bid","forbid","prohibit","interdict","will","wish","desire","appoint","establish","order","direct","require","admonish","exhort","warn","urge","inhibit","prescribe","commission","instruct","ask","wills"]
def census():
    rx = {w: re.compile(r"\b(?:we |he |they |it |who |that |let |shall |hereby )?(%s(?:s|d|ed|es|ing|e)?)\b" % w, re.I) for w in ENG}
    import io
    print("%-12s" % "stem", *["%7s" % os.path.basename(f)[4:-3] for f in CH])
    rows = collections.defaultdict(dict)
    for f in CH:
        t = open(f, encoding="utf-8").read(); s = sections(t)
        en = "\n".join(s.get("English", []))
        en = re.sub(r"\[\^[^\]]+\]", "", en)
        for w, r in rx.items():
            forms = collections.Counter(m.group(1).lower() for m in re.finditer(r"\b(%s\w*)" % w, en, re.I))
            rows[w][os.path.basename(f)[4:-3]] = forms
    for w in ENG:
        tot = sum(sum(c.values()) for c in rows[w].values())
        if tot: print("%-12s" % w, *["%7d" % sum(rows[w].get(os.path.basename(f)[4:-3], {}).values()) for f in CH], "  ", dict(sum(rows[w].values(), collections.Counter()).most_common(6)))
if "--census" in sys.argv: census()
