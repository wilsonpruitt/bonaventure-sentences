#!/usr/bin/env python3.11
"""show.py PAGE SCALE TAG word [word...]  (word may be 'word@k' for the k-th (1-based) match) : stacked crops of tsv words fuzzy-matching each word"""
import sys,json
from PIL import Image,ImageDraw
def ed(a,b):
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        p=d[:];d[0]=i
        for j,cb in enumerate(b,1): d[j]=min(p[j]+1,d[j-1]+1,p[j-1]+(ca!=cb))
    return d[-1]
p=int(sys.argv[1]);s=float(sys.argv[2]);tag=sys.argv[3]
W=json.load(open(f'/private/tmp/claude-501/s/697922392953/scratchpad/wb{p}.json'))
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')
tiles=[]
for q in sys.argv[4:]:
    k=None
    if '@' in q: q,k=q.split('@');k=int(k)
    import re
    cand=[w for w in W if ed(re.sub(r'\W','',w['t']).lower(),q.lower())<=max(1,len(q)//4)]
    if k: cand=cand[k-1:k]
    for w in cand:
        pad=6; c=im.crop((w['x0']-pad,w['y0']-pad,w['x1']+pad,w['y1']+pad)); c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
        t=Image.new('L',(c.width+260,c.height),255); t.paste(c,(0,0)); d=ImageDraw.Draw(t); d.text((c.width+8,4),f"{q} y{w['y0']} x{w['x0']}",fill=0); tiles.append(t)
if not tiles: print('none'); sys.exit()

pages=[];cur=[];h=0
for t in tiles:
    if h+t.height>1450 and cur: pages.append(cur);cur=[];h=0
    cur.append(t);h+=t.height+6
if cur: pages.append(cur)
for n,pg in enumerate(pages):
    Wd=max(t.width for t in pg);H=sum(t.height+6 for t in pg)
    o=Image.new('L',(Wd,H),255);y=0
    for t in pg:o.paste(t,(0,y));y+=t.height+6
    out=f'/private/tmp/claude-501/s/697922392953/scratchpad/w{p}_{tag}{n}.png';o.save(out);print(out,o.size)
