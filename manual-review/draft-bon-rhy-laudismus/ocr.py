#!/usr/bin/env python3
"""ocr.py PAGE x0 y0 x1 y1 [lang]  -> tesseract lines of a crop at 3x (psm 6)."""
import sys,subprocess,tempfile,os
from PIL import Image
p,x0,y0,x1,y1=map(int,sys.argv[1:6]); lang=sys.argv[6] if len(sys.argv)>6 else 'lat'
im=Image.open(f'/Users/wilsonpruitt/bonaventure-sentences/raw/vision/vol8/p-{p:03d}.png').convert('L').crop((x0,y0,x1,y1))
im=im.resize((im.width*3,im.height*3),Image.LANCZOS)
f=tempfile.mktemp(suffix='.png'); im.save(f)
print(subprocess.run(['tesseract',f,'-','-l',lang,'--psm','6'],capture_output=True,text=True).stdout)
os.remove(f)
