#!/usr/bin/env python3
"""crop.py PAGE X0 Y0 X1 Y1 SCALE [tag]  (pixel coords of the 300-dpi plate); writes to scratchpad."""
import sys
from PIL import Image
p,x0,y0,x1,y1=map(int,sys.argv[1:6]); s=float(sys.argv[6]); tag=sys.argv[7] if len(sys.argv)>7 else ''
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')
c=im.crop((x0,y0,x1,y1)); c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
out=f'/private/tmp/claude-501/s/697922392953/scratchpad/c{p}_{x0}_{y0}_{s}{tag}.png'; c.save(out); print(out,c.size)
