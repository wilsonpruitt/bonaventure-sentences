import sys
from PIL import Image, ImageFilter
# halves.py PAGE x0 x1 y0 y1 H SCALE tag -> for each y-strip, left half and right half (overlap 30px) stacked side by side? no: separate files
p,x0,x1,y0,y1,H=map(int,sys.argv[1:7]); s=float(sys.argv[7]); tag=sys.argv[8]
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L')
mid=(x0+x1)//2
y=y0;n=0
while y<y1:
    for k,(a,b) in enumerate(((x0,mid+25),(mid-25,x1))):
        c=im.crop((a,y,b,min(y+H,y1+40)));c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
        out=f'/private/tmp/claude-501/s/697922392953/scratchpad/h{p}_{tag}_{n}{"ab"[k]}.png';c.save(out)
    print(n,y);n+=1;y+=H-35
