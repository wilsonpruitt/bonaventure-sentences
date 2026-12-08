#!/usr/bin/env python3
"""Rule concordance (ruling 494 / 521): the Rule is translated ONCE, in the
Rule blocks (and the Bull, *Confirmatio Regulae*) of `vol8/bon-exreg-*.md`
(Opusc. XVI).  Every other work that quotes the Rule in guillemets reuses
that English word for word.  This script is the mechanism.

Usage
  tools/rule-concordance.py lookup "Latin fragment" ["another" ...]
      Finds the fragment in the Rule/Bull Latin (worn u/n, v/u, j/i ignored)
      and prints, for each hit, the smallest aligned clause pair and the whole
      block's English, so the English words can be lifted verbatim.  A fragment
      that is NOT a substring prints the nearest Rule clauses (a genuine Latin
      variant: translate the sub-runs from the blocks, document the rest).
  tools/rule-concordance.py check vol8/<chunk>.md [--verbose]
      The gate check.  Pairs the guillemet fragments of the Latin section with
      those of the English section (per numbered paragraph, in order).  For
      each fragment whose Latin is a substring of the Rule/Bull Latin (2+
      words), the English must be a substring (case, punctuation, spacing
      ignored) of the English of the same block.  Reports PASS / FAIL (the
      English drifted: fix) / VARIANT (Latin not a substring of the Rule: an
      exception to be listed in Notes) / NONRULE (no Rule match: Scripture,
      Fathers, Glosses).  Exit status 1 if any FAIL.
  tools/rule-concordance.py units
      Dump the aligned units (debugging).

The Rule corpus: every `> ` line of the Latin section against the same-numbered
`> ` line of the English section of each `vol8/bon-exreg-*.md`, plus the
paragraphs under `### Confirmatio Regulae` (the Bull), plus the italic lemma
pairs of the Exposition paragraphs (paired in order where the counts agree).
"""
import glob
import os
import re
import sys
import difflib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def nk(s):
    """Latin key: lowercase, strip markup, v->u, j->i, then u->n (worn u/n)."""
    s = re.sub(r'\[\^[^\]]*\]', '', s)
    s = s.replace('*', '').lower()
    s = s.replace('æ', 'ae').replace('œ', 'oe')
    s = s.replace('j', 'i').replace('v', 'u').replace('u', 'n')
    s = re.sub(r'[^a-z ]+', ' ', s)
    return ' '.join(s.split())


def ek(s):
    """English key: lowercase, strip markup and punctuation."""
    s = re.sub(r'\[\^[^\]]*\]', '', s)
    s = s.replace('*', '').lower().replace('’', "'")
    s = re.sub(r"[^a-z0-9' ]+", ' ', s)
    return ' '.join(s.split())


def sections(text):
    la = text.split('\n## English')[0]
    rest = text.split('\n## English')[1]
    en = rest.split('\n## Apparatus')[0]
    return la, en


def heading_paras(sec, head):
    """Paragraphs (blank-line separated) under `### head...`, to the next ###/####."""
    out = []
    m = re.search(r'^### ' + re.escape(head) + r'.*$', sec, re.M)
    if not m:
        return out
    body = sec[m.end():]
    m2 = re.search(r'^#{3,4} ', body, re.M)
    if m2:
        body = body[:m2.start()]
    for p in re.split(r'\n\s*\n', body.strip()):
        p = p.strip()
        if p and not p.startswith('<!--') and not p.startswith('---'):
            out.append(p)
    return out


def split_units(s):
    """Split at . ; : (not inside numbers like 10.)."""
    parts = re.split(r'(?<=[.;:])\s+', s.strip())
    return [p for p in parts if p]


def load_corpus():
    blocks = []   # dicts: src, la, en, units [(la,en)]
    for f in sorted(glob.glob(os.path.join(ROOT, 'vol8', 'bon-exreg-*.md'))):
        name = os.path.basename(f)[:-3]
        text = open(f, encoding='utf-8').read()
        la, en = sections(text)
        L = [l[2:] for l in la.split('\n') if l.startswith('> ')]
        E = [l[2:] for l in en.split('\n') if l.startswith('> ')]
        assert len(L) == len(E), (name, len(L), len(E))
        for i, (a, b) in enumerate(zip(L, E)):
            blocks.append(dict(src=f'{name} Rule block {i + 1}', la=a, en=b))
        BL = heading_paras(la, 'Confirmatio Regulae')
        BE = heading_paras(en, 'Confirmation of the Rule')
        BL = [p for p in BL if not p.startswith('*(')]
        BE = [p for p in BE if not p.startswith('*(')]
        if BL and len(BL) == len(BE):
            for i, (a, b) in enumerate(zip(BL, BE)):
                blocks.append(dict(src=f'{name} Bull para {i + 1}', la=a, en=b))
        elif BL:
            blocks.append(dict(src=f'{name} Bull (unpaired {len(BL)}/{len(BE)})',
                               la=' '.join(BL), en=' '.join(BE)))
        # italic lemma pairs from the numbered Exposition paragraphs
        lp = [p for p in re.split(r'\n\s*\n', la) if re.match(r'\d+\. ', p)]
        ep = [p for p in re.split(r'\n\s*\n', en) if re.match(r'\d+\. ', p)]
        if len(lp) == len(ep):
            for i, (a, b) in enumerate(zip(lp, ep)):
                ia = re.findall(r'(?<![\w*])\*([^*]+?)\*(?![\w*])', a)
                ib = re.findall(r'(?<![\w*])\*([^*]+?)\*(?![\w*])', b)
                if len(ia) == len(ib):
                    for x, y in zip(ia, ib):
                        if len(x.split()) >= 2:
                            blocks.append(dict(src=f'{name} lemma n.{a.split(".")[0]}',
                                               la=x, en=y, lemma=True))
    for b in blocks:
        ul, ue = split_units(b['la']), split_units(b['en'])
        b['units'] = list(zip(ul, ue)) if len(ul) == len(ue) else [(b['la'], b['en'])]
        b['nkla'] = nk(b['la'])
        b['ekeng'] = ek(b['en'])
    return blocks


def find_hits(blocks, frag):
    k = nk(frag)
    hits = []
    for b in blocks:
        if re.search(r'(?<![a-z])' + re.escape(k) + r'(?![a-z])', b['nkla']):
            hits.append(b)
    return k, hits


def nearest(blocks, frag, n=3):
    k = nk(frag)
    w = k.split()
    best = []
    for b in blocks:
        if b.get('lemma'):
            continue
        for ul, ue in b['units']:
            kk = nk(ul)
            r = difflib.SequenceMatcher(None, w, kk.split(), autojunk=False).ratio()
            best.append((r, b['src'], ul, ue))
    best.sort(key=lambda t: -t[0])
    return best[:n]


def cmd_lookup(frags):
    blocks = load_corpus()
    for fr in frags:
        k, hits = find_hits(blocks, fr)
        print(f'=== {fr}')
        if not hits:
            print('   NOT a substring of the Rule/Bull Latin. Nearest clauses:')
            for r, src, ul, ue in nearest(blocks, fr):
                print(f'   [{r:.2f}] {src}\n      LA: {ul}\n      EN: {ue}')
            continue
        seen = set()
        for b in hits:
            if b['src'] in seen:
                continue
            seen.add(b['src'])
            print(f'   HIT {b["src"]}')
            for ul, ue in b['units']:
                if k in nk(ul):
                    print(f'      unit LA: {ul}\n      unit EN: {ue}')
            if len(b['units']) == 1 or not any(k in nk(u) for u, _ in b['units']):
                print(f'      block EN: {b["en"]}')


def guillemets(sec):
    """Fragments « ... » in a section, tagged by numbered paragraph."""
    out = []
    para = 0
    for p in re.split(r'\n\s*\n', sec):
        m = re.match(r'(\d+)\. ', p)
        if m:
            para = int(m.group(1))
        for f in re.findall(r'«\s*(.+?)\s*»', p, re.S):
            out.append((para, f))
    return out


# Fragments whose English is a documented lifted-with-ellipsis exception (the
# Latin is a Rule substring, the English adds the verbs' own subject): listed in
# the chunk's Notes; counted VARIANT instead of FAIL.  Keys are nk()-normalised.
LISTED_EXCEPTIONS = {nk('Moneo et exhortor fratres meos in Domino Iesu Christo')}


def cmd_check(path, verbose=False):
    blocks = load_corpus()
    text = open(path, encoding='utf-8').read()
    la, en = sections(text)
    gl, ge = guillemets(la), guillemets(en)
    fail = 0
    counts = dict(PASS=0, FAIL=0, VARIANT=0, NONRULE=0, SHORT=0)
    if len(gl) != len(ge):
        print(f'!! guillemet counts differ: La {len(gl)} / En {len(ge)}')
        # per-paragraph diagnostics
        from collections import Counter
        cl, ce = Counter(p for p, _ in gl), Counter(p for p, _ in ge)
        for p in sorted(set(cl) | set(ce)):
            if cl[p] != ce[p]:
                print(f'   para {p}: La {cl[p]} / En {ce[p]}')
        return 1
    ruleLa = ' | '.join(b['nkla'] for b in blocks if not b.get('lemma'))
    for (p, a), (q, b) in zip(gl, ge):
        k = nk(a)
        nw = len(k.split())
        hits = [bl for bl in blocks if not bl.get('lemma')
                and re.search(r'(?<![a-z])' + re.escape(k) + r'(?![a-z])', bl['nkla'])]
        if nw < 2 and not hits:
            counts['SHORT'] += 1
            continue
        if hits:
            e = ek(b)
            ok = any(e and e in bl['ekeng'] for bl in hits)
            if ok:
                counts['PASS'] += 1
                if verbose:
                    print(f'PASS   ¶{p}: {a[:70]}')
            elif k in LISTED_EXCEPTIONS:
                # ruling 530: a quotation that begins mid-clause keeps the Latin
                # verbs' own subject; the lifted-with-ellipsis exception is
                # listed in the chunk's Notes, so it is a VARIANT, not a FAIL
                counts['VARIANT'] += 1
                print(f'VARIANT ¶{p} [listed exception, ruling 530]: LA {a}\n          EN {b}')
            else:
                counts['FAIL'] += 1
                fail += 1
                print(f'FAIL   ¶{p}: LA {a}\n          EN {b}')
                for bl in hits[:1]:
                    print(f'          block EN: {bl["en"][:200]}')
        else:
            r = nearest(blocks, a, 1)
            if r and nw >= 4 and r[0][0] >= 0.55:
                counts['VARIANT'] += 1
                print(f'VARIANT ¶{p} [{r[0][0]:.2f}]: LA {a}\n          EN {b}\n          near: {r[0][2][:160]}')
            else:
                counts['NONRULE'] += 1
                if verbose:
                    print(f'NONRULE ¶{p}: {a[:80]}')
    print('SUMMARY', counts, f'(total {len(gl)})')
    return 1 if fail else 0


def cmd_units():
    for b in load_corpus():
        print('##', b['src'])
        for ul, ue in b['units']:
            print('  LA', ul[:120])
            print('  EN', ue[:120])


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    c = sys.argv[1]
    if c == 'lookup':
        cmd_lookup(sys.argv[2:])
    elif c == 'check':
        sys.exit(cmd_check(sys.argv[2], '--verbose' in sys.argv))
    elif c == 'units':
        cmd_units()
    else:
        print(__doc__)
        sys.exit(2)
