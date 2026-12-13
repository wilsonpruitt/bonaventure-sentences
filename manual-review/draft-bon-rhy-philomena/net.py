#!/usr/bin/env python3.11
"""net.py TRANSCRIPT PAGE x0 y0 x1 y1 [x0 y0 x1 y1 ...] : tokens of the transcript that differ from djvu-free tesseract lat/eng readings of the crops (printed ordered)."""
import sys,re,subprocess,tempfile,os,unicodedata
from PIL import Image
t=open(sys.argv[1],encoding='utf8').read(); p=int(sys.argv[2]); boxes=[int(x) for x in sys.argv[3:]]
def toks(s):
    s=re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹*]','',s)
    return [w for w in re.findall(r"[A-Za-zÆæŒœ]+",s)]
T=toks(t)
src={}
for lang in ('lat','eng'):
    txt=''
    for i in range(0,len(boxes),4):
        x0,y0,x1,y1=boxes[i:i+4]
        im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L').crop((x0,y0,x1,y1))
        im=im.resize((im.width*3,im.height*3),Image.LANCZOS); f=tempfile.mktemp(suffix='.png'); im.save(f)
        txt+=subprocess.run(['tesseract',f,'-','-l',lang,'--psm','6'],capture_output=True,text=True).stdout+'\n'; os.remove(f)
    src[lang]=set(toks(txt))
import collections
for w in T:
    miss=[l for l in src if w not in src[l]]
    if miss: print(w,'<- not in',','.join(miss))
