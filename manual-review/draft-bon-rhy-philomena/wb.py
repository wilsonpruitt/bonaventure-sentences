#!/usr/bin/env python3.11
"""wb.py PAGE  -> builds scratchpad wb<PAGE>.json : word boxes (page coords) from tesseract lat tsv per crop given in CROPS env 'x0,y0,x1,y1;...'"""
import sys,os,json,subprocess,tempfile
from PIL import Image
p=int(sys.argv[1]); crops=[tuple(map(int,c.split(','))) for c in sys.argv[2].split(';')]
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')
words=[]
for ci,(x0,y0,x1,y1) in enumerate(crops):
    c=im.crop((x0,y0,x1,y1)); S=3; c=c.resize((c.width*S,c.height*S),Image.LANCZOS)
    f=tempfile.mktemp(suffix='.png'); c.save(f)
    out=subprocess.run(['tesseract',f,'-','-l','lat','--psm','6','tsv'],capture_output=True,text=True).stdout
    os.remove(f)
    for ln in out.split('\n')[1:]:
        a=ln.split('\t')
        if len(a)<12 or not a[11].strip(): continue
        l,t,w,h=int(a[6]),int(a[7]),int(a[8]),int(a[9])
        words.append(dict(t=a[11],x0=x0+l//S,y0=y0+t//S,x1=x0+(l+w)//S,y1=y0+(t+h)//S,c=ci,line=int(a[4])+100*int(a[2]) ))
json.dump(words,open(f'/private/tmp/claude-501/s/697922392953/scratchpad/wb{p}.json','w'))
print(len(words))
