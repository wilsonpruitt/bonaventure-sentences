import sys,math,os,glob
sys.path.insert(0,'tools')
from PIL import Image, ImageOps
import re
src=open('tools/gate-footer-bands.py').read()
G=eval(re.search(r'G=(\{.*?\})\n',src+'\n',re.S).group(1).replace('\n','')+'') if False else None
# parse G manually
txt=src.replace('\n','')
G={int(a):(int(b),int(c),int(d)) for a,b,c,d in re.findall(r'(\d{3}):\((\d+),(\d+),(\d+)\)',txt)}
p=int(sys.argv[1]); H=160
im=Image.open(f'raw/vision/vol8/p-{p}.png').convert('L')
bw=im.crop((200,0,1950,3317)).point(lambda v:255 if v<120 else 0)
prof=list(bw.resize((1,3317),Image.BOX).get_flattened_data())
gaps=[];s=None
for y in range(1600,3317):
    if prof[y]<0.5:
        if s is None:s=y
    else:
        if s is not None and y-s>=35:gaps.append((s,y))
        s=None
last=max(i for i in range(3317) if prof[i]>=0.5)
if len(sys.argv)>3: y0,y1=int(sys.argv[2]),int(sys.argv[3])
else:
    y1=last+15
    g=[x for x in gaps if x[0]>3000]
    if g: y1=g[0][0]+5
    y0=[x for x in gaps if x[0]<3000][-1][1]-10
if p in G: xL,dv,xR=G[p]
else:
    # no hand-measured geometry: estimate from the footer's column ink profile (ink x-range, widest zero-ink gap near the middle)
    fb=im.crop((0,y0,im.width,y1)).point(lambda v:255 if v<120 else 0)
    cp=list(fb.resize((im.width,1),Image.BOX).get_flattened_data())
    ink=[x for x in range(im.width) if cp[x]>0.01]
    xL,xR=ink[0],ink[-1]
    mid=(xL+xR)//2; best=(0,mid)
    for x0 in range(mid-250,mid+250):
        if cp[x0]<=0.01:
            x1=x0
            while x1<im.width and cp[x1]<=0.01: x1+=1
            if x1-x0>best[0]: best=(x1-x0,(x0+x1)//2)
    dv=best[1]; print('auto geometry',xL,dv,xR,'gap',best[0])
for f in glob.glob(f'/tmp/colcrop/{p}-*'): os.remove(f)
# Viewer downsamples images wider than 1568 px, so true 4x needs source strips <= 390 px wide (W=385 here; 8x = <= 195 px).
def split(a,b,W=385,ov=15):
    n=max(1,math.ceil((b-a-ov)/(W-ov)))
    w=(b-a+(n-1)*ov)/n
    return [(int(a+i*(w-ov)),int(a+i*(w-ov)+w)) for i in range(n)]
out=[]
for cn,(a,b) in (('L',(xL-8,dv-4)),('R',(dv+4,min(im.width,xR+40)))):
    for k,(x0,x1) in enumerate(split(a,b)):
        y=y0;i=0
        while y<y1:
            yy=min(y+H,y1)
            c=im.crop((x0,y,x1,yy))
            dark=sum(1 for v in c.get_flattened_data() if v<120)/(c.width*c.height)
            if dark>0.004:
                c=ImageOps.autocontrast(c,cutoff=1).resize((c.width*4,c.height*4),Image.LANCZOS)
                c.save(f'/tmp/colcrop/{p}-{cn}{k}-{i}.png');out.append(f'{cn}{k}-{i}')
            i+=1;y+=H-15
print(p,y0,y1,len(out),' '.join(out))
for cn,(a,b) in (('L',(xL-8,dv-4)),('R',(dv+4,min(im.width,xR+40)))):
    print(cn,'strip source widths',[x1-x0 for x0,x1 in split(a,b)],'x-ranges',split(a,b))
