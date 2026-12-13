#!/usr/bin/env python3
# usage: crop.py PAGE X0 X1 SCALE Y0 Y1 [Y2 ...]  -> strips Y0-Y1, Y1-Y2 ... (fractions); files s-PAGE-X0-YYY.png
import sys
from PIL import Image
p=sys.argv[1]; x0,x1,s=float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); ys=[float(v) for v in sys.argv[5:]]
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p}.png').convert('L')
W,H=im.size
for a,b in zip(ys,ys[1:]):
    c=im.crop((int(x0*W),int(a*H),int(x1*W),int(b*H)))
    c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    o=f'/private/tmp/claude-501/s/697922392953/scratchpad/s-{p}-{int(x0*100)}-{int(a*1000)}.png'
    c.save(o); print(o,c.size)
