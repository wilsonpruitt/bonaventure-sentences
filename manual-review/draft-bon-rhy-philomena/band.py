import sys
from PIL import Image
p,x0,x1,y0,y1,bh=map(int,sys.argv[1:7]); s=float(sys.argv[7]); tag=sys.argv[8]
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')
mid=(x0+x1)//2; hw=600
n=0; y=y0
while y<y1:
    parts=[im.crop((x0,y,x0+hw,y+bh)),im.crop((x1-hw,y,x1,y+bh))]
    parts=[t.resize((int(t.width*s),int(t.height*s)),Image.LANCZOS) for t in parts]
    o=Image.new('L',(parts[0].width,sum(t.height+6 for t in parts)),255); yy=0
    for t in parts: o.paste(t,(0,yy)); yy+=t.height+6
    out=f'/private/tmp/claude-501/s/697922392953/scratchpad/b{p}_{tag}_{n}.png'; o.save(out); print(out,o.size); n+=1; y+=bh-35
