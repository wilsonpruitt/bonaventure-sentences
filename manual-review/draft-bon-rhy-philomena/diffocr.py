import sys,re,difflib
# diffocr.py mine.txt ocr_lines_start ocr_lines_end : report word-level differences vs the djvu text layer
mine=open(sys.argv[1]).read()
raw=open('/Users/wilsonpruitt/bonaventure-sentences/raw/doctorisseraphic08bona_djvu.txt').read().split('\n')
ocr='\n'.join(raw[int(sys.argv[2])-1:int(sys.argv[3])])
def toks(t): 
    t=re.sub(r'\^\d+','',t); return re.findall(r"[A-Za-zÆæŒœ]+",t)
a=toks(mine); b=toks(ocr)
sm=difflib.SequenceMatcher(None,[x.lower() for x in a],[x.lower() for x in b],autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op,' '.join(a[max(0,i1-1):i2+1]),'||',' '.join(b[max(0,j1-1):j2+1]))
