#!/usr/bin/env python3.11
"""nu.py PAGE x0 x1 y0 y1 : find text lines in column crop, classify n/u-like glyph runs.
returns list of lines: [(ytop,ybot,[(x0,x1,cls,topscore,botscore)...])]"""
import sys,numpy as np
from PIL import Image
def load(p): return np.array(Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')).astype(float)
def lines(a,x0,x1,y0,y1):
    ink=(a[y0:y1,x0:x1]<150)
    rp=ink.sum(1)
    # line bands: x-height rows densest. find row groups where rp>0 separated by empty rows
    out=[];inl=False
    # smooth threshold: rows with >=2 ink pixels
    for i,v in enumerate(rp):
        if v>=2 and not inl: s=i;inl=True
        elif v<2 and inl:
            inl=False
            if i-s>12: out.append((y0+s,y0+i))
    return out
def xband(a,x0,x1,ys,ye):
    ink=(a[ys:ye,x0:x1]<150); rp=ink.sum(1).astype(float)
    m=rp.max(); rows=np.where(rp>=0.45*m)[0]
    return ys+rows.min(), ys+rows.max()   # inclusive x-height band (approx)
def classify(a,x0,x1,ys,ye,thr=150):
    xt,xb=xband(a,x0,x1,ys,ye)
    H=xb-xt+1
    ink=(a[xt:xb+1,x0:x1]<thr)
    cols=ink.sum(0)>0
    runs=[];i=0;n=len(cols)
    while i<n:
        if cols[i]:
            j=i
            while j<n and cols[j]: j+=1
            runs.append((i,j));i=j
        else: i+=1
    res=[]
    for (i,j) in runs:
        w=j-i
        if not (10<=w<=19): continue
        g=ink[:,i:j]
        # require stems: left and right stem columns tall
        lc=g[:,:3].sum(0).max(); rc=g[:,-3:].sum(0).max()
        if lc<0.7*H or rc<0.7*H: continue
        # extent check: glyph must not extend much above/below xband (ascenders/descenders)
        full=(a[xt-6:xb+7,x0+i:x0+j]<thr)
        if full[:4].sum()>0 or full[-4:].sum()>0: continue
        gc=g.any(1); rr=np.where(gc)[0]
        gt,gb=rr.min(),rr.max()
        cw=slice(max(0,w//2-1),min(w,w//2+1+(w%2)))
        top=float(g[gt:gt+2,cw].any(0).mean()); bot=float(g[gb-1:gb+1,cw].any(0).mean())
        cls='n' if (top>=0.5 and bot<0.5) else 'u' if (bot>=0.5 and top<0.5) else '?'
        res.append((x0+i,x0+j,cls,round(top,2),round(bot,2),w))
    return xt,xb,res
if __name__=='__main__':
    p,x0,x1,y0,y1=map(int,sys.argv[1:6]); a=load(p)
    for ys,ye in lines(a,x0,x1,y0,y1):
        xt,xb,res=classify(a,x0,x1,ys,ye)
        print(ys,ye,xt,xb,''.join(r[2] for r in res))
