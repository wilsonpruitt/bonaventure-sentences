# Gate helper (App. VII): python3 tools/gate-footer-bands.py <page> <y0> <y1> [H] -> /tmp/colcrop/<page>-{L1,L2,R1,R2}-<row>.png at true 4x.
import sys
from PIL import Image, ImageOps
p=int(sys.argv[1]); y0=int(sys.argv[2]); y1=int(sys.argv[3]); H=int(sys.argv[4]) if len(sys.argv)>4 else 300
G={667:(95,965,1839),668:(346,1161,2038),669:(139,1009,1879),670:(247,1130,2124),671:(123,991,1861),672:(257,1134,2119),673:(122,1000,1868),674:(265,1140,2113),675:(127,998,1869),676:(261,1140,2117),677:(90,960,1833),678:(264,1142,2124)}
xL,dv,xR=G[p]
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p}.png').convert('L')
strips={'L1':(xL-8,xL+452),'L2':(dv-456,dv-4),'R1':(dv+4,dv+464),'R2':(xR-456,xR+8)}
out=[]
for name,(x0,x1) in strips.items():
    y=y0;i=0
    while y<y1:
        yy=min(y+H,y1)
        c=im.crop((x0,y,x1,yy))
        dark=sum(1 for v in c.get_flattened_data() if v<120)/(c.width*c.height)
        if dark>0.004:
            c=ImageOps.autocontrast(c,cutoff=1).resize((c.width*4,c.height*4),Image.LANCZOS)
            fn=f'/tmp/colcrop/{p}-{name}-{i}.png'
            c.save(fn); out.append((name,i,y,yy,round(dark,3)))
        i+=1; y+=H-20
for o in out: print(o)
