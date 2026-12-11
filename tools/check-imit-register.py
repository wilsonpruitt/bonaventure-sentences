#!/usr/bin/env python3
"""Opusc. XXII (Epistola de imitatione Christi) register check, READ-ONLY.
Adapted from tools/check-memor-register.py. Pairs Latin / English body paragraphs in vol8/bon-imit.md and,
for each governed term, lists the English words found in the aligned paragraph. Binding register: rulings
603/611/624/631 and the new rows of ruling 645 (gratia/gratiae, officium, humiliare, consolatio/utilitas,
quiesce, otium, speculum sine macula, Vitis Patrum, sanctus Pater).
Usage: python3 tools/check-imit-register.py [--titles] [--ctx LABEL] [--paras]"""
import re, sys, collections, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = [os.path.join(ROOT, "vol8", "bon-imit.md")]
def sections(t):
    m, cur = {}, None
    for ln in t.split("\n"):
        if ln.startswith("## "): cur = ln[3:].strip(); m[cur] = []; continue
        if cur: m[cur].append(ln)
    return m
def paras(lines):
    out, buf = [], []
    for ln in lines:
        if ln.startswith("<!--"): continue
        if ln.startswith(("[^", "    ", "#", ">")) or not ln.strip():
            if buf: out.append(" ".join(buf)); buf = []
            continue
        buf.append(ln.strip())
    if buf: out.append(" ".join(buf))
    return out
# label: (Latin regex, English regex of the ruled rendering, English regex of known OFF-table renderings)
TERMS = {
 "regratiari (give thanks in return)": (r"\bregratia\w+", r"\bgive thanks in return\b", r"\b(thank\w*|requite\w*)\b"),
 "gratiae (thanks, para 1)": (r"\bmaiores gratiae\b", r"\bthanks\b", r"\b(graces?)\b"),
 "gratia (grace)": (r"\bgrati(?:a|am)\b", r"\bgrace\b", r"\b(favou?r|thanks)\b"),
 "officium (office / service / tasks)": (r"\boffici\w+", r"\b(office|lowliest service|menial tasks)\b", r"\b(duty|duties|function)\b"),
 "humiliare (humble)": (r"\bhumili[ao]\w*", r"\bhumbl\w+|\bhumbling\b|\bhumility\b", r"\b(abase\w*|lowl\w+)\b"),
 "consolatio / utilitas": (r"\bconsolation\w*|\butilitat\w+", r"\b(consolation|advantage)\b", r"\b(comfort|profit|usefulness)\b"),
 "quiesce (be at rest)": (r"\bquiesce\b|\bqniesce\b", r"\bbe at rest\b", r"\b(be quiet|rest)\b"),
 "otium (idleness)": (r"\botiosus\b|\botium\b", r"\b(idle|idleness)\b", r"\b(leisure|ease)\b"),
 "speculum sine macula (spotless mirror)": (r"\bspeculum sine macula\b", r"\bspotless mirror\b", r"\b(unspotted|stainless|immaculate)\b"),
 "Vitis Patrum (Lives of the Fathers)": (r"\bVitis (?:sanctorum )?Patrum\b", r"\bLives of the (?:holy )?Fathers\b", r"\b(Vitae Patrum|Sayings of the Fathers|Lives of the Saints)\b"),
 "sanctus Pater (holy Father)": (r"\bsanct[oa]s? Patre\b|\bPater sanctus\b|\bPatre sancto\b", r"\bholy Father\b", r"\b(saintly|blessed Father)\b"),
 "Frater Minor (Friar Minor)": (r"\bFrater Minor\b", r"\bFriar Minor\b", r"\b(Minorite|Lesser Brother)\b"),
 "confrater (fellow-brother / fellow-friar)": (r"\bconfratr\w+", r"\bfellow-(?:friar|brother)\b", r"\b(confrere|colleague)\b"),  # ruling 650: SCOPED row. "fellow-brother" where the confrater is a monk or recluse of the Vitis Patrum (imit. para 5, p. 500 n. 6); "fellow-friar" where speaker and confrater are Friars Minor (bon-memor-prol, 4 sites). Binding on Opusc. XXIII-XXIV.
 "obedientia/obedire": (r"\bobedi\w+|\bobedien\w+", r"\b(obey\w*|obedien\w+|obedient)\b", r"\b(compl\w+|submi\w+)\b"),
 "servire (serve)": (r"\bservi(?:re|at|ant|as|endum|ens|et|ret)\b", r"\bserv(?:e|es|ed|ing)\b", r"\b(minister\w*|wait\w*|attend\w*)\b"),
 "servitium (service)": (r"\bservitiu\w*|\bservitia\b|\bservitio\b|\bservitiorum\b|\bservitiorun\b", r"\bservices?\b", r"\b(duties|chores|tasks)\b"),
 "studium (eagerness)": (r"\bstudi\w+|\bstudea\w+", r"\b(eager\w*)\b", r"\b(zeal|diligen\w+|study)\b"),
 "Missa (Mass)": (r"\bMissas\b", r"\bMasses\b", r"\b(services|liturgies)\b"),
 "carissime (dearest)": (r"\bcarissim\w+", r"\bdearest\b", r"\b(beloved|dear)\b"),
 "exemplum (example)": (r"\bexempl\w+", r"\bexamples?\b", r"\b(model|pattern)\b"),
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
