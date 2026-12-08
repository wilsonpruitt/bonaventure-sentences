#!/usr/bin/env python3
"""Opusc. XX (Regula novitiorum) register check across the four chunks, READ-ONLY.
Adapted from tools/check-narb-register.py. Pairs Latin / English body paragraphs per chunk
(vol8/bon-regnov-*.md) and, for each governed term, lists the English words found in the aligned
paragraph; prints chapter-title pairs. Usage: python3 tools/check-regnov-register.py [--titles] [--ctx LABEL] [--paras]"""
import re, sys, glob, collections, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = sorted(glob.glob(os.path.join(ROOT, "vol8", "bon-regnov-*.md")), key=lambda f: int(re.search(r"c(\d+)", f).group(1)))
def sections(t):
    m, cur = {}, None
    for ln in t.split("\n"):
        if ln.startswith("## "): cur = ln[3:].strip(); m[cur] = []; continue
        if cur: m[cur].append(ln)
    return m
def paras(lines):
    out, buf = [], []
    for ln in lines:
        if ln.startswith("<!--"): continue  # page markers fall mid-paragraph; do not split there
        if ln.startswith(("[^", "    ", "#", ">")) or not ln.strip():
            if buf: out.append(" ".join(buf)); buf = []
            continue
        buf.append(ln.strip())
    if buf: out.append(" ".join(buf))
    return out
# label: (Latin regex, English regex of the ruled rendering, English regex of known OFF-table renderings)
TERMS = {
 "honestas/honestus (seemliness/seemly)": (r"\bhonest\w+", r"\b(seemly|seemliness|seemlily)\b", r"\b(honou?r\w*|honest\w*|decorous\w*|decen\w+|respectabl\w+|propriet\w+)\b"),
 "servitium (service)": (r"\bservit\w+", r"\bservices?\b", r"\b(servitude|duties|chores|tasks|offices?|ministr\w+)\b"),
 "servire (serve)": (r"\bservi(?:re|at|ant|as|endum|ens|et|ret)\b", r"\bserv(?:e|es|ed|ing)\b", r"\b(minister\w*|wait\w*|attend\w*)\b"),
 "comestio/comedere (eating)": (r"\bcomest\w+|\bcomed\w+|\bcomedas\b", r"\b(eat|eats|eating|ate|eaten)\b", r"\b(meals?|dining|dine\w*|feast\w*)\b"),
 "paropsis (dishes)": (r"\bparops\w+", r"\bdishes\b", r"\b(bowls?|plates?|cups?|platters?)\b"),
 "appodiare (lean)": (r"\bappodia\w+", r"\blean\w*\b", r"\b(rest\w*|support\w*|recline\w*|sit)\b"),
 "Religio (by sense)": (r"\b[Rr]eligion\w+|\b[Rr]eligio\b|\b[Rr]eligios\w+", r"\b(religious|religious life|the Order|an? order)\b", r"\b(religion)\b"),
 "obedientia/obedire": (r"\bobedi\w+|\bobedien\w+", r"\b(obey\w*|obedien\w+|obedient)\b", r"\b(compl\w+|submi\w+)\b"),
 "praelatus (prelate)": (r"\bpraelat\w+", r"\b(prelates?)\b", r"\b(superiors?|rulers?|prefects?)\b"),
 "subditus (subject)": (r"\bsubdit\w+", r"\b(subjects?|subordinates?)\b", r"\b(inferiors?|underlings?)\b"),
 "Discreti": (r"\bDiscret\w+", r"\b(Discreets?)\b", r"\b(delegates?|discretes?)\b"),
 "saeculares (seculars)": (r"\bsaecular\w+", r"\b(seculars?|secular)\b", r"\b(laymen|laity|worldlings)\b"),
 "Guardianus": (r"\bGuardian\w+", r"\b(Guardians?)\b", r"\b(guardians?|Wardens?)\b"),
 "Vicarius": (r"\b[Vv]icari\w+", r"\b(Vicars?)\b", r"\b(vicars?)\b"),
 "Fratres (Friars)": (r"\bFratr\w+", r"\b(Friars?|brothers?|Brothers?|brethren|friars?)\b", r"\b(friars)\b"),
 "Ordo (Order)": (r"\bOrdin\w+|\bOrdo\b", r"\bOrder\b", r"\b(order|religion)\b"),
 "Regula (Rule)": (r"\bRegul\w+", r"\b(Rule|Rules|rule|rules)\b", r"\b(Regula)\b"),
 "Missa (Mass)": (r"\bMiss(?:a|am|as|ae)\b", r"\bMass(?:es)?\b", r"\b(service)\b"),
 "Completorium (Compline)": (r"\bCompletori\w+", r"\bCompline\b", r"\b(evensong)\b"),
 "Matutinum (Matins)": (r"\bMatutin\w+", r"\bMatins\b", r"\b(morning prayer|lauds)\b"),
 "cella (cell)": (r"\bcell(?:a|am|as|is|ae)\b", r"\bcells?\b", r"\b(room|chamber|dormitory)\b"),
 "refectorium (refectory)": (r"\brefector\w+", r"\brefectory\b", r"\b(dining[- ]hall|dining room)\b"),
 "chorus/coro (choir)": (r"\bchor[oui]s?\b|\bcoro\b", r"\bchoir\b", r"\b(chorus|quire)\b"),
 "collegium (company)": (r"\bcolleg\w+", r"\b(company|companies)\b", r"\b(college|fellowship|assembly)\b"),
 "pro posse": (r"\bpro posse\b", r"\bas (?:far|much) as\b", r"\b(to the best)\b"),
}
def run(ctx=None, show_paras=False):
    tot = collections.defaultdict(collections.Counter); off = collections.defaultdict(list); unal = collections.Counter()
    for f in CH:
        s = sections(open(f, encoding="utf-8").read())
        lat = paras(s.get("Latin", [])); en = paras(s.get("English", []))
        name = os.path.basename(f)[11:-3]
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
