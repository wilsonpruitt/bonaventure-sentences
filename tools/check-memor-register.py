#!/usr/bin/env python3
"""Opusc. XXI (Epistola continens viginti quinque memorialia) register check across the two chunks, READ-ONLY.
Adapted from tools/check-regnov-register.py. Pairs Latin / English body paragraphs per chunk
(vol8/bon-memor-*.md) and, for each governed term, lists the English words found in the aligned
paragraph; prints heading pairs. Binding register: rulings 603/611 (Narbonne / Regula novitiorum) and 624.
Usage: python3 tools/check-memor-register.py [--titles] [--ctx LABEL] [--paras]"""
import re, sys, glob, collections, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = sorted(glob.glob(os.path.join(ROOT, "vol8", "bon-memor-*.md")), key=lambda f: (0 if "prol" in f else 1, f))
def sections(t):
    m, cur = {}, None
    for ln in t.split("\n"):
        if ln.startswith("## "): cur = ln[3:].strip(); m[cur] = []; continue
        if cur: m[cur].append(ln)
    return m
def paras(lines):
    out, buf = [], []
    for ln in lines:
        if ln.startswith("<!--"): continue  # page markers on their own line fall mid-paragraph; do not split there
        if ln.startswith(("[^", "    ", "#", ">")) or not ln.strip():
            if buf: out.append(" ".join(buf)); buf = []
            continue
        buf.append(ln.strip())
    if buf: out.append(" ".join(buf))
    return out
# label: (Latin regex, English regex of the ruled rendering, English regex of known OFF-table renderings)
TERMS = {
 "memorialia (memorials)": (r"\bmemorial\w+", r"\bmemorials?\b", r"\b(memoranda|memorandum|reminders?|memorabilia|mementos?)\b"),
 "colligatio (bond)": (r"\bcolligation\w+", r"\bbonds?\b", r"\b(attachments?|ties|fetters|entanglements?)\b"),
 "despectus (contempt)": (r"\bdespectu\w*", r"\b(contempt|self-contempt)\b", r"\b(disdain|scorn|abasement)\b"),
 "paupertas (poverty)": (r"\bpaupertat\w+", r"\bpoverty\b", r"\b(penury|indigence|want)\b"),
 "custodia (guarding)": (r"\bcustodi\w+", r"\b(guarding|guard)\b", r"\b(custody|keeping|watch)\b"),
 "accidia (accidie)": (r"\baccidi\w+", r"\baccidie\b", r"\b(sloth|acedia|listlessness)\b"),
 "singulares (particular)": (r"\bsingulares\b", r"\bparticular\b", r"\b(special|singular|exclusive)\b"),
 "consortium (company)": (r"\bconsorti\w+", r"\b(company|companies)\b", r"\b(fellowship|association|society)\b"),
 "iuvenes imberbes (beardless youths)": (r"\bimberbes\b", r"\bbeardless youths\b", r"\b(young men|boys|lads)\b"),
 "servire (serve)": (r"\bservi(?:re|at|ant|as|endum|ens|et|ret)\b", r"\bserv(?:e|es|ed|ing)\b", r"\b(minister\w*|wait\w*|attend\w*)\b"),
 "servitium (service)": (r"\bservitiu\w*|\bservitia\b", r"\bservices?\b", r"\b(duties|chores|tasks|offices?)\b"),
 "servitus (servitude)": (r"\bservitut\w+", r"\bservitude\b", r"\b(slavery|bondage|service)\b"),  # ruling 631 (work-close gate): a different Latin word from servitium
 "obedientia/obedire": (r"\bobedi\w+|\bobedien\w+", r"\b(obey\w*|obedien\w+|obedient)\b", r"\b(compl\w+|submi\w+)\b"),
 "praelatus (prelate)": (r"\bpraelat\w+", r"\b(prelates?)\b", r"\b(superiors?|rulers?|prefects?)\b"),
 "maiores (superiors)": (r"\bmaioribus\b", r"\b(superiors?)\b", r"\b(elders?|greater)\b"),
 "quietus (quiet)": (r"\bquiet\w+", r"\b(quiet|rest)\b", r"\b(calm\w*|still\w*)\b"),  # ruling 631: quies/quietem "rest" (noun), quietus "quiet" (adjective), ratified as built
 "vacare (be free for)": (r"\bvacare\b", r"\bfree for\b", r"\b(rest\w*|leisure|devote\w*|have time)\b"),
 "accusatio (accusation)": (r"\baccusation\w*", r"\baccusation\b", r"\b(charge|denunciation|self-reproach)\b"),
 "defectus (defects)": (r"\bdefectus\b", r"\bdefects?\b", r"\b(failings?|faults?|shortcomings?)\b"),
 "omissiones (omissions)": (r"\bomissiones\b", r"\bomissions\b", r"\b(omittings?)\b"),
 "commissiones (commissions)": (r"\bcommissiones\b", r"\bcommissions\b", r"\b(committings?)\b"),
 "viscera (bowels)": (r"\bviscer\w+", r"\bbowels\b", r"\b(entrails|innermost|compassion\w*|heart)\b"),
 "reputatio (reckoning)": (r"\breputatione\b|\breputes\b|\breputans\b", r"\b(reckon\w*)\b", r"\b(reputation|esteem\w*)\b"),
 "servus inutilis (useless servant)": (r"\bservum inutilem\b", r"\buseless servant\b", r"\b(unprofitable|worthless)\b"),
 "indefessus (unwearied)": (r"\bindefess\w+", r"\b(unwearied|unwearying)\b", r"\b(tireless|untiring)\b"),
 "proelia (battles)": (r"\bproelia\b", r"\bbattles\b", r"\b(struggles|conflicts)\b"),
 "Frater (brother)": (r"\b[Ff]ratr\w+|\bfrater\b|\bconfrater\b", r"\b(brothers?|Brothers?|fellow-friar)\b", r"\b(friars?|brethren)\b"),
 "Creator": (r"\bCreator\w*", r"\b(Creator)\b", r"\b(Maker)\b"),
 "tribulatio (tribulation)": (r"\btribulation\w+", r"\b(tribulations?)\b", r"\b(afflictions?|trials?)\b"),
 "exemplum (example)": (r"\bexempl\w+", r"\bexamples?\b", r"\b(model|pattern)\b"),
 "pro posse": (r"\bquantum potes\b", r"\bas (?:far|much) as you can\b", r"\b(to the best)\b"),
}
def run(ctx=None, show_paras=False):
    tot = collections.defaultdict(collections.Counter); off = collections.defaultdict(list)
    for f in CH:
        s = sections(open(f, encoding="utf-8").read())
        lat = paras(s.get("Latin", [])); en = paras(s.get("English", []))
        name = os.path.basename(f)[4:-3]
        if show_paras or len(lat) != len(en): print(f"{name}: Latin paras {len(lat)} English paras {len(en)}" + ("" if len(lat)==len(en) else "  <-- MISALIGNED"))
        for i in range(min(len(lat), len(en))):
            for lab, (lr, ok, bad) in TERMS.items():
                n = len(re.findall(lr, lat[i]))
                if not n: continue
                okh = [m.group(0).lower() for m in re.finditer(ok, en[i])] or [m.group(0).lower() for m in re.finditer(ok, en[i], re.I)]
                badh = [m.group(0) for m in re.finditer(bad, en[i], re.I)]
                key = ",".join(sorted(set(okh))) or "(none of the ruled word in aligned para)"
                tot[lab][key] += n
                if badh and not okh: off[lab].append((name, i + 1, badh))
                if ctx == lab:
                    for m in re.finditer(lr, lat[i]): print(f"[{name} ¶{i+1}] LA …{lat[i][max(0,m.start()-50):m.end()+40]}…")
                    for m in re.finditer(ok + "|" + bad, en[i], re.I): print(f"      EN …{en[i][max(0,m.start()-50):m.end()+40]}…")
    if not ctx:
        for lab in TERMS:
            if tot[lab]:
                print(f"\n{lab}"); [print(f"   {c:3d}  {k}") for k, c in tot[lab].most_common(8)]
                if off[lab]: print("   OFF-TABLE only:", off[lab][:8])
def titles():
    for f in CH:
        t = open(f, encoding="utf-8").read(); s = sections(t)
        la = [l for l in s.get("Latin", []) if l.startswith("### ")]; en = [l for l in s.get("English", []) if l.startswith("### ")]
        print(os.path.basename(f), "| frontmatter title_en:", re.search(r'title_en: "(.*)"', t).group(1))
        for a, b in zip(la, en): print("   ", re.sub(r"\[\^[^\]]+\]", "", a[4:]), "  ==>  ", re.sub(r"\[\^[^\]]+\]", "", b[4:]))
        if len(la) != len(en): print("    HEADING COUNT MISMATCH", len(la), len(en))
if __name__ == "__main__":
    a = sys.argv[1:]
    if "--titles" in a: titles()
    else: run(ctx=a[a.index("--ctx")+1] if "--ctx" in a else None, show_paras="--paras" in a)
