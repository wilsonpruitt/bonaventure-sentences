#!/usr/bin/env python3
"""tiles.py PAGE SCALE NAME x0 x1 y0:y1 [y0:y1 ...]  : same x-range, several y bands, laid side by side"""
import sys
from PIL import Image
p=int(sys.argv[1]);s=float(sys.argv[2]);name=sys.argv[3];x0=int(sys.argv[4]);x1=int(sys.argv[5])
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')
tiles=[]
for b in sys.argv[6:]:
    a,c=map(int,b.split(':'));t=im.crop((x0,a,x1,c));tiles.append(t.resize((int(t.width*s),int(t.height*s)),Image.LANCZOS))
W=sum(t.width+10 for t in tiles);H=max(t.height for t in tiles)
o=Image.new('L',(W,H),255);x=0
for t in tiles:o.paste(t,(x,0));x+=t.width+10
out=f'/private/tmp/claude-501/s/697922392953/scratchpad/t{p}_{name}.png';o.save(out);print(out,o.size)
