"""List one-letter non-words in the Latin of vol1-8 (candidates for the Vol VIII worn-forms recheck). Read-only."""
import re,glob,collections,json,random
W=re.compile(r"[^\W\d_]+")
lex=collections.Counter();en=collections.Counter();docs={}
for f in sorted(glob.glob('vol[1-8]/*.md')):
    t=open(f,encoding='utf8').read()
    a=t.find('\n## Latin');b=t.find('\n## English');c=t.find('\n## Apparatus');n=t.find('\n## Notes')
    la=t[a:b];en.update(w.lower() for w in W.findall(t[b:c if c>0 else None]))
    ap=t[c:n if n>c else None] if c>0 else ''
    docs[f]=(la,ap,t[n:] if n>0 else ''); lex.update(w.lower() for w in W.findall(la))
sub=[('n','u'),('u','n'),('c','e'),('e','c'),('f','t'),('t','f'),('i','t'),('t','i'),('l','i'),('i','l'),('o','c'),('c','o'),('b','h'),('h','b'),('m','in'),('ii','u'),('r','t'),('v','y')]
def fix(x):
    best=None
    for p,q in sub:
        idx=[m.start() for m in re.finditer(p,x)]
        for i in idx:
            y=x[:i]+q+x[i+len(p):]
            if lex[y]>=20 and lex[y]>=30*max(1,lex[x]) and (not best or lex[y]>lex[best]): best=y
    return best
out=[]
for f,(la,ap,no) in docs.items():
    for kind,part in(('body',la),('app',ap)):
        page=None
        for m in re.finditer(r'<!-- page (\d+)|\[\^p(\d+)-|p\. (\d+)|([^\W\d_]+)',part):
            if m[1]: page=int(m[1]);continue
            if kind=='app' and m[2]: page=int(m[2]);continue
            w=m[4]
            if not w or len(w)<4: continue
            x=w.lower()
            if lex[x]>6 or en[x]>0: continue
            y=fix(x)
            if y: out.append(dict(f=f,kind=kind,page=page,w=w,y=y,noted=w in no))
json.dump(out,open('/tmp/vol8-worn-candidates.json','w'))
c=collections.Counter((o['f'][:4],o['kind']) for o in out); print(c)
v8=[o for o in out if o['f'].startswith('vol8')]
print(len(v8),'noted',sum(o['noted'] for o in v8),'pages',len({o['page'] for o in v8}))
for v in('vol5','vol6','vol7'):
    print(v,[(o['w'],o['y'],o['noted']) for o in random.Random(1).sample([o for o in out if o['f'].startswith(v)],14)])
print([(o['w'],o['y']) for o in random.Random(1).sample(v8,30)])
