#!/usr/bin/env python3
"""Opusc. XXIV (Legenda minor sancti Francisci) register check (re-pointed copy of check-leg-register.py, ruling 688; the XXIII rows 665 bind unchanged; ruling 260 lesson form), READ-ONLY.
Adapted from tools/check-imit-register.py. Pairs Latin / English body paragraphs in vol8/bon-legm-*.md and, for each
governed term, lists the English words found in the aligned paragraph. Binding register: ruling 665 and the rows of the
scouting sheet manual-review/legenda-maior-pilot-scouting.md; earlier Vol VIII rulings (603/611/624/631/645/650) carry.
Usage: python3 tools/check-leg-register.py [--titles] [--ctx LABEL] [--paras]"""
import re, sys, collections, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import glob
CH = sorted(glob.glob(os.path.join(ROOT, "vol8", "bon-legm-*.md")))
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
 "conversatio (manner of life)": (r"\bconversation\w*|\bconversatione\b", r"\bmanner of life\b", r"\b(conversation|behaviou?r|way of life)\b"),
 "conversio (conversion)": (r"\bconversio\w*|\bconversion\w*", r"\bconver(?:sion|ted|t)\b", r"\b(turning|change of life)\b"),
 "pietas (compassion / piety, by object)": (r"\bpieta\w+|\bpie\b|\bpio\b", r"\b(compassion\w*|piety|piously)\b", r"\b(pity|devotion)\b"),
 "miseratio / miserari (compassion)": (r"\bmiserat\w+|\bmiseri\w+", r"\b(compassion\w*|mercy|mercifully|taking pity|pity)\b", r"\b(pitying)\b"),
 "signaculum (seal)": (r"\bsignacul\w+", r"\bseal\b", r"\b(sign|signet)\b"),
 "thau (Tau)": (r"\bthau\b|\btau\b", r"\bTau\b", r"\b(tau|T-shaped)\b"),
 "stigmata (stigmata)": (r"\bstigmat\w+", r"\bstigmata\b", r"\b(brands?|stigmas?)\b"),
 "signifer (standard-bearer)": (r"\bsignifer\w*", r"\bstandard-bearer\b", r"\b(banner-bearer|ensign)\b"),
 "seraphicus / Seraph (seraphic / Seraph)": (r"\bseraphic\w*|\bSeraph\b", r"\b(seraphic|Seraph)\b", r"\b(seraphical|seraphim)\b"),
 "canonizare / canonizatio (canonize / canonization)": (r"\bcanoniz\w+", r"\bcanoniz\w+", r"\b(sainthood|beatif\w+)\b"),
 "transitus mortis / transitus (passing)": (r"\btransitu\w*", r"\bpassing\b", r"\b(transit|decease)\b"),
 "speciosus (beautiful / comely; ruling 692)": (r"\bspeciosu\w*|\bspeciosa\w*", r"\b(beautiful|comely)\b", r"\b(spacious|spatious)\b"),
 "officium (by sense)": (r"\bofficium\b|\bofficio\b|\boffici\w+", r"\b(office|service|duty)\b", r"\b(function)\b"),
 "saeculum (world / secular)": (r"\bsaecular\w+|\bsaecul\w+", r"\b(secular|world)\b", r"\b(worldly|lay)\b"),
 "religio (Religion)": (r"\bReligio\w*", r"\bReligion\b", r"\b(religious life)\b"),
 "beatus (blessed)": (r"\bbeat[oia]\w*", r"\b(blessed)\b", r"\b(holy|saint)\b"),
 "frater (Brother / friar)": (r"\bFratr\w+|\bFrater\b", r"\b(Brothers?|friars?)\b", r"\b(brethren|monks?)\b"),
 "virtus (power / virtue)": (r"\bvirt\w+", r"\b(power|virtues?)\b", r"\b(strength|miracles?)\b"),
 "miraculum / prodigium (miracle / wonder)": (r"\bmirac\w+|\bprodig\w+|\bmirabil\w+", r"\b(miracles?|wonders?|marvellous)\b", r"\b(marvels?)\b"),
 "intelligentia / intellectus": (r"\bintelligenti\w+|\bintellect\w+", r"\b(intelligence|understanding)\b", r"\b(intellect)\b"),
 "quies / quietus": (r"\bqui[eé]\w+", r"\b(rest|quiet|peace)\b", r"\b(tranquil\w*)\b"),
 "Lectio (Lesson, ruling 260)": (r"\bLectio\b", r"\bLesson\b", r"\b(Reading|Lection)\b"),
 "Legenda (Major/Minor Life, never Legend)": (r"\bLegenda\b|\bLegendae\b", r"\bLife\b", r"\b(Legend)\b"),
 "phiala (phial)": (r"\bphial\w+", r"\bphials?\b", r"\b(vial|flask|cruet)\b"),
 "chirotheca (glove)": (r"\bchirothec\w+", r"\bgloves?\b", r"\b(gauntlet|mitten)\b"),
 "percussura / percussio (blow)": (r"\bpercussur\w+|\bpercussion\w*", r"\b(blow|blows)\b", r"\b(stroke|strike|percussion)\b"),
 "lutulentus (muddy)": (r"\blutulent\w+", r"\bmuddy\b", r"\b(miry|filthy)\b"),
 "suscitare (raise)": (r"\bsuscit\w+", r"\brais(?:e|ed|es|ing)\b", r"\b(roused|awakened|resurrected)\b"),
 "sepulcrum (sepulchre)": (r"\bsepulcr\w+", r"\bsepulchres?\b", r"\b(tomb|grave)\b"),
 "nauta (sailor)": (r"\bnaut\w+", r"\bsailors?\b", r"\b(mariner|seaman|seamen)\b"),
 "navicula (boat)": (r"\bnavicul\w+", r"\b(little boat|boat)\b", r"\b(skiff|barque)\b"),
 "naufragium (shipwreck)": (r"\bnaufrag\w+", r"\bshipwrecks?(ed)?\b", r"\b(wreck)\b"),
 "ancora (anchor)": (r"\banchor\w+|\bancor\w+", r"\banchors?\b", r"\b(grapnel)\b"),
 "vinculum (bond)": (r"\bvincul\w+", r"\b(bonds?|chains?)\b", r"\b(shackles?)\b"),
 "carcer (prison)": (r"\bcarcer\w*", r"\bprisons?\b", r"\b(jail|dungeon)\b"),
 "compes (fetters)": (r"\bcompe[sd]\w*", r"\bfetters?\b", r"\b(shackles?|manacles?)\b"),
 "equuleus (rack)": (r"\bequule\w+", r"\brack\b", r"\b(gibbet)\b"),
 "potestas (magistrate)": (r"\bpotestat\w+", r"\b(magistrates?|power|authority)\b", r"\b(podest\w+)\b"),
 "caecus (blind)": (r"\bcaec\w+", r"\bblind\w*\b", r"\b(sightless)\b"),
 "oculus (eye)": (r"\boculi\w*|\boculo\w*", r"\beyes?\b", r"\b(orbs?)\b"),
 "partus (childbirth)": (r"\bpartu\w*|\bparturi\w+", r"\b(childbirth|birth)\b", r"\b(travail)\b"),
 "castrum (castle)": (r"\bcastr\w+", r"\bcastles?\b", r"\b(stronghold)\b"),
 "lepra (leprosy)": (r"\blepr\w+", r"\blepro\w+|\blepers?\b", r"\b(leprosarium)\b"),
 "Terra Laboris (Terra di Lavoro, ruling 674)": (r"\bTerra Laboris\b", r"\bTerra di Lavoro\b", r"\b(Land of Labou?r|Labor)\b"),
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
