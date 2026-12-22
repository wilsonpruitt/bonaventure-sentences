#!/usr/bin/env python3.11
"""Vol VIII against the archive's page images: locate our Latin words on the page and cut contact sheets.

How the worn-forms recheck (ruling 815) was made; needs Pillow, tesseract with `lat`, pdftotext.
  python3.11 tools/vol8-recheck-locate.py fetch 13-20,257     page JPEGs, one at a time, cached in $VOL8_CACHE (default /tmp/vol8-leaves)
  python3.11 tools/vol8-recheck-locate.py ocr                 tesseract every cached page without a .tsv
  python3.11 tools/vol8-recheck-locate.py disagree 257        words of those pages that neither OCR reads as we do
  python3.11 tools/vol8-recheck-locate.py sheet OUT.png file.md:word[:page] ...     crops, 24 to a sheet, for reading
The two OCRs are tesseract on the JPEG and the PDF's own text layer. Leaf n = printed + 129 (pp. 1-68), + 131 after.
The OCR only says where to look: the reading is made by eye on the crop.
"""
import collections, difflib, glob, html, os, re, subprocess, sys, time, urllib.request
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';C=os.environ.get('VOL8_CACHE','/tmp/vol8-leaves')
def load():
    for f in sorted(glob.glob(R+'vol8/*.md')):
        t=open(f,encoding='utf8').read()
        a=t.find('\n## Latin');b=t.find('\n## English');c=t.find('\n## Apparatus');n=t.find('\n## Notes')
        e=n if n>0 else len(t)
        yield f,t,dict(latin=(a,b),english=(b,c if c>0 else e),app=(c,e) if c>0 else (e,e),notes=(e,len(t)))
W=re.compile(r"[^\W\d_]+")
def sk(w):  # confusable skeleton
    w=w.lower().replace('æ','ae').replace('œ','oe').replace('j','i')
    w=w.replace('m','nn').replace('u','n').replace('v','n').replace('ii','n').replace('li','h').replace('e','c').replace('o','c').replace('b','h').replace('t','i').replace('f','i').replace('l','i').replace('r','i')
    return w
def ours(f,t,s):
    """yield (page,kind,start,end,word) for Latin tokens"""
    a,b=s['latin'];page=None
    for m in re.finditer(r'<!-- page (\d+)[^>]*-->|<!--.*?-->|\[\^[^\]]*\]|<[^>]+>|(?:&\w+;)|([^\W\d_]+)',t[a+9:b]):
        if m[1]: page=int(m[1])
        elif m[2]: yield page,'body',a+9+m.start(),a+9+m.end(),m[2]
    c,d=s['app']
    for m in re.finditer(r'^\[\^(p(\d+)-[^\]]+)\]:\s*\*\*La\.\*\*(.*)$',t[c:d],re.M):
        for w in re.finditer(r'<[^>]+>|([^\W\d_]+)',m[3]):
            if w[1]: yield int(m[2]),'app',c+m.start(3)+w.start(),c+m.start(3)+w.end(),w[1]
def tess(p):
    L=[]
    for r in open(C+f'/p-{p:03d}.tsv',encoding='utf8').read().split('\n')[1:]:
        r=r.split('\t')
        if len(r)<12 or r[0]!='5' or not r[11].strip(): continue
        x,y,w,h=map(int,r[6:10]); L.append((tuple(r[2:5]),[x,y,x+w,y+h],r[11],float(r[10])))
    out=[];i=0
    while i<len(L):
        ln,bx,tx,cf=L[i]
        if re.search(r'[^\W\d_][-—¬=]$',tx) and i+1<len(L) and L[i+1][0]!=ln:
            tx2=L[i+1][2]; j=tx[:-1]+tx2
            ws=W.findall(j)
            if ws: 
                for k in ws: out.append((k,[bx,L[i+1][1]],cf))
            i+=2;continue
        for k in W.findall(tx): out.append((k,[bx],cf))
        i+=1
    return out
def alignpage(toks,T):
    a=[sk(x[4]) for x in toks];b=[sk(x[0]) for x in T]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False);R={}
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal':
            for k in range(i2-i1): R[i1+k]=(j1+k,'eq')
        elif op=='replace':
            A=''.join(a[i1:i2]);
            if i2-i1==j2-j1:
                for k in range(i2-i1): R[i1+k]=(j1+k,'rep')
            elif i2-i1<=12 and j2-j1<=20:
                # best fuzzy
                j=j1
                for k in range(i1,i2):
                    best=max(range(j,j2),key=lambda q:difflib.SequenceMatcher(None,a[k],b[q]).ratio(),default=None)
                    if best is not None and difflib.SequenceMatcher(None,a[k],b[best]).ratio()>=.6: R[k]=(best,'fz');j=best+1
    return R
def order(L):
    L=[w for w in L if w[1].strip()]
    if not L: return L
    x0=sorted(w[0][0] for w in L)[len(L)//50];x1=sorted(w[0][2] for w in L)[-len(L)//50-1];mid=(x0+x1)/2
    best=min(range(int(mid-50),int(mid+50)),key=lambda g:(sum(1 for w in L if w[0][0]<g<w[0][2]),abs(g-mid)))
    out=[]
    for side in(0,1):
        C=sorted([w for w in L if ((w[0][0]+w[0][2])/2>best)==bool(side)],key=lambda w:(w[0][1]+w[0][3])/2)
        ln=[];ly=None
        for w in C:
            y=(w[0][1]+w[0][3])/2
            if ly is None or y-ly<5: ln.append(w)
            else: out+=sorted(ln,key=lambda q:q[0][0]);ln=[w]
            ly=y if ly is None or len(ln)==1 else ly*.7+y*.3
        out+=sorted(ln,key=lambda q:q[0][0])
    return out
def loc(i,toks,MT,MA,W,H):
    """boxes in jpeg px, source, context score"""
    for M,name in((MT,'te'),(MA,'ab')):
        if i in M:
            n=sum(1 for d in(-4,-3,-2,-1,1,2,3,4) if i+d in M and 0<=i+d<len(toks) and toks[i+d][5].lower()[:3]==M[i+d][0].lower()[:3])
            b=M[i][1]
            if name=='ab': sc=W/511.0; b=[[v*sc for v in q] for q in b]
            return b,name,n
    return None
def cell(im,boxes,cw,s,target=True):
    W,H=im.size;out=[]
    if len(boxes)==1:
        x0,y0,x1,y1=boxes[0];cx=(x0+x1)/2;w=cw/s;a=max(0,min(W-w,cx-w/2))
        parts=[((a,min(y0,y1-30)-9,a+w,y1+12),(x0-a,x1-a))]
    else:
        w=cw/s/2-3;(x0,y0,x1,y1),(u0,v0,u1,v1)=boxes
        a=x1+14-w;parts=[((a,min(y0,y1-30)-9,a+w,y1+12),(x0-a,x1-a)),((u0-14,min(v0,v1-30)-9,u0-14+w,v1+12),(14,14+u1-u0))]
    h=int(58*s);C=Image.new('L',(cw,h+4),255);d=ImageDraw.Draw(C);X=0
    for (a,b,c,e),(t0,t1) in parts:
        cy=(b+e)/2;b=cy-29;e=cy+29
        cr=im.crop((int(a),int(b),int(c),int(e))).resize((int((c-a)*s),h),Image.LANCZOS);C.paste(cr,(int(X),0))
        d.line([(X+t0*s,h+1),(X+t1*s,h+1)],fill=0,width=3);X+=int((c-a)*s)+6
    return C
def build(items,path,cols=3,s=1.65,gap=8):
    """items: (label,page,boxes)"""
    cw=(1560-gap*(cols-1))//cols;ch=int(58*s)+4+18+4
    rows=(len(items)+cols-1)//cols;assert rows*ch<=1568
    Sx=Image.new('L',(1560,rows*ch),255);d=ImageDraw.Draw(Sx);cache={}
    for k,(lab,p,bx) in enumerate(items):
        if p not in cache: cache={p:Image.open(C+f'/p-{p:03d}.jpg').convert('L')}
        x=(k%cols)*(cw+gap);y=(k//cols)*ch
        Sx.paste(cell(cache[p],bx,cw,s),(x,y+18));d.text((x+2,y),str(lab),fill=0,font=F)
        d.line([(x,y),(x+cw,y)],fill=170)
    Sx.save(path)

def textlayer(p):
    x=subprocess.run(['pdftotext','-bbox','-f',str(p+(130 if p<=68 else 132)),'-l',str(p+(130 if p<=68 else 132)),R+'raw/doctorisseraphic08bona.pdf','-'],capture_output=True,text=True,errors='replace').stdout
    L=order([([float(m[i]) for i in(1,2,3,4)],html.unescape(m[5])) for m in re.finditer(r'xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*)</word>',x)]);r=[];i=0
    while i<len(L):
        b,t=L[i]
        if re.search(r'[^\W\d_][-—¬=]$',t) and i+1<len(L) and L[i+1][0][1]>b[1]+4:
            r+=[(k,[b,L[i+1][0]],0) for k in W.findall(t[:-1]+L[i+1][1])];i+=2;continue
        r+=[(k,[b],0) for k in W.findall(t)];i+=1
    return r
def spec(s):
    for q in s.split(','):
        a,_,b=q.partition('-');yield from range(int(a),int(b or a)+1)
def located(P):
    """tokens of pages P, and for each index its (word, boxes, how) in tesseract and in the text layer"""
    toks=[(os.path.basename(f),)+x for f,t,s in load() for x in ours(f,t,s) if x[0] in P];MT={};MA={}
    for p in P:
        for M,T in((MT,tess(p)),(MA,textlayer(p))):
            for k in('body','app'):
                I=[i for i,x in enumerate(toks) if x[1]==p and x[2]==k]
                for q,(j,z) in alignpage([toks[i][1:] for i in I],T).items(): M[I[q]]=(T[j][0],T[j][1],z)
    return toks,MT,MA
a=sys.argv[1:]
if len(a)==2 and a[0]=='fetch':
    os.makedirs(C,exist_ok=True)
    for p in spec(a[1]):
        fn=C+f'/p-{p:03d}.jpg'
        if os.path.exists(fn): continue
        b=urllib.request.urlopen(f'https://archive.org/download/doctorisseraphic08bona/page/n{p+(129 if p<=68 else 131)}.jpg',timeout=120).read()
        open(fn,'wb').write(b);print(fn,len(b));time.sleep(.7)
elif a==['ocr']:
    for j in sorted(glob.glob(C+'/p-*.jpg')):
        if not os.path.exists(j[:-4]+'.tsv'): subprocess.run(['tesseract',j,j[:-4],'-l','lat','--psm','3','--dpi','300','tsv'],capture_output=True)
elif len(a)==2 and a[0]=='disagree':
    toks,MT,MA=located(list(spec(a[1])))
    for i,x in enumerate(toks):
        o=[M[i][0] for M in(MT,MA) if i in M]
        if x[5].lower() not in [w.lower() for w in o]: print(x[1],x[2],x[0],x[5],'| tesseract, text layer:',*o)
elif len(a)>2 and a[0]=='sheet':
    from PIL import Image,ImageDraw,ImageFont
    F=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',15);want=[q.split(':') for q in a[2:]];items=[]
    pages=sorted({int(q[2]) for q in want if len(q)>2}) or sys.exit('give the page of each word')
    toks,MT,MA=located(pages)
    for f,w,p in want:
        for i,x in enumerate(toks):
            if x[0]==f and x[5]==w and x[1]==int(p):
                l=loc(i,toks,MT,MA,*Image.open(C+f'/p-{x[1]:03d}.jpg').size)
                if l: items.append((len(items)+1,x[1],l[0]));print(len(items),f,w,p,'neighbours matched',l[2],'of 8')
    build(items[:24],a[1],cols=4,s=1.3)
else: sys.exit(__doc__)
