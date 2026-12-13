#!/usr/bin/env python3
"""mcrop.py PAGE SCALE TAG x0,y0,x1,y1 [...]  stacks several zoomed boxes into one image (scratchpad)."""
import sys
from PIL import Image
p=int(sys.argv[1]); s=float(sys.argv[2]); tag=sys.argv[3]
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')
tiles=[]
for b in sys.argv[4:]:
    x0,y0,x1,y1=map(int,b.split(',')); c=im.crop((x0,y0,x1,y1)); tiles.append(c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS))
W=max(t.width for t in tiles); H=sum(t.height+8 for t in tiles)
o=Image.new('L',(W,H),255); y=0
for t in tiles: o.paste(t,(0,y)); y+=t.height+8
out=f'/private/tmp/claude-501/s/697922392953/scratchpad/m{p}_{tag}.png'; o.save(out); print(out,o.size)
