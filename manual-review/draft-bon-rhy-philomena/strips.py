import sys
from PIL import Image
# strips.py PAGE x0 x1 y0 y1 H SCALE tag
p,x0,x1,y0,y1,H=map(int,sys.argv[1:7]); s=float(sys.argv[7]); tag=sys.argv[8]
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')
y=y0;n=0
while y<y1:
    c=im.crop((x0,y,x1,min(y+H,y1+40)));c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    out=f'/private/tmp/claude-501/s/697922392953/scratchpad/s{p}_{tag}_{n}.png';c.save(out);print(out,c.size,y);n+=1;y+=H-40
