# Gate helper (App. VII; right column now tiled to xR+40 so no gap on even leaves): python3 tools/gate-footer-bands.py <page> <y0> <y1> [H] -> /tmp/colcrop/<page>-{L1,L2,R1,R2}-<row>.png at true 4x.
import sys
from PIL import Image, ImageOps
p=int(sys.argv[1]); y0=int(sys.argv[2]); y1=int(sys.argv[3]); H=int(sys.argv[4]) if len(sys.argv)>4 else 300
G={583:(94,946,1830),584:(305,1164,2116),585:(113,965,1846),635:(105,985,1900),634:(282,1159,2090),631:(88,995,1870),633:(165,995,1870),632:(282,1159,2034),629:(60,1000,1800),630:(255,1150,2060),626:(278,1148,2048),627:(130,960,1860),628:(280,1150,2040),623:(98,957,1846),624:(289,1149,2041),625:(105,987,1925),646:(270,1150,2030),647:(102,973,1846),648:(265,1148,2030),667:(95,965,1839),668:(346,1161,2038),669:(139,1009,1879),670:(247,1130,2124),671:(123,991,1861),672:(257,1134,2119),673:(122,1000,1868),674:(265,1140,2113),675:(127,998,1869),676:(261,1140,2117),677:(90,960,1833),678:(264,1142,2124),649:(109,988,1842),650:(268,1158,2112),651:(104,959,1841),652:(276,1153,2028),653:(115,988,1919),654:(250,1129,2005),636:(282,1159,2034),
    637:(105,985,1850),638:(291,1167,2050),639:(97,963,1840),640:(275,1162,2045),641:(97,978,1856),642:(270,1160,2050),643:(165,985,1820),644:(266,1147,2027),645:(105,1070,1850),}
xL,dv,xR=G[p]
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p}.png').convert('L')
# Viewer downsamples images wider than 1568 px, so true 4x needs source strips <= 390 px wide (W=385; 8x = <= 195 px). Whole L and R columns tiled with 15 px overlap.
import math
def split(a,b,W=385,ov=15):
    n=max(1,math.ceil((b-a-ov)/(W-ov)))
    w=(b-a+(n-1)*ov)/n
    return [(int(a+i*(w-ov)),int(a+i*(w-ov)+w)) for i in range(n)]
MARGIN=40
strips={}
for cn,(a,b) in (('L',(xL-8,dv-4)),('R',(dv+4,min(im.width,xR+MARGIN)))):
    for k,xs in enumerate(split(a,b)): strips[f'{cn}{k+1}']=xs
for name,(x0,x1) in strips.items(): print(name,'source width',x1-x0,'x',x0,x1)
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
