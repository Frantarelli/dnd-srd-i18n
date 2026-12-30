# Extrae los conjuros del SRD 5.2.1 oficial (PDF) usando tipografía y sangría.
import pymupdf,sys,json,re,collections
import os
W=os.environ.get('SRD_WORK','.')
from collections import Counter
L=sys.argv[1]
START={'EN':('Spell Descriptions','Rules Glossary'),'FR':('Description des sorts','Glossaire de règles')}[L]
d=pymupdf.open(W+f'/{L}_x.pdf')
def lines(pg):
    out=[]
    for bl in pg.get_text('dict')['blocks']:
        for l in bl.get('lines',[]):
            sp=[(s['font'].split('+')[-1],round(s['size'],1),s['text'],s['origin'][1]) for s in l['spans'] if s['text']]
            if not ''.join(s[2] for s in sp).strip(): continue
            y=max(sp,key=lambda s:s[1])[3]
            if y>735 : continue
            x=l['bbox'][0]; out.append((0 if x<295 else 1,y,x,l['bbox'][2],sp))
    out.sort(key=lambda r:(r[0],round(r[1]),r[2])); return out
pages=[lines(p) for p in d]
def txt(sp): return ''.join(s[2] for s in sp)
# vocabulario para decidir los guiones de fin de línea
vocab=Counter()
for pg in pages:
    for r in pg:
        t=txt(r[4])
        for w in re.findall(r"[\w’'-]+",t.rstrip()): 
            if not w.endswith('-'): vocab[w.lower()]+=1
def join(a,b):
    a=a.rstrip(); b=b.lstrip()
    if a.endswith('\xad'): return a[:-1]+b
    if a.endswith(('-','‑')) and not a.endswith((' -','--')):
        A=re.search(r"([\w’'-]+)[-‑]$",a); B=re.match(r"[\w’'-]+",b)
        if A and B:
            u=(A[1]+B[0]).lower(); h=(A[1]+'-'+B[0]).lower()
            if vocab[h]>vocab[u]: return a[:-1]+'-'+b
            if vocab[u]==0==vocab[h]: ODD.append(A[1]+'-'+B[0])
            return a[:-1]+b
        return a[:-1]+b
    if a.endswith(('—',)): return a+b
    return a+' '+b
ODD=[]
first=[i for i,p in enumerate(pages) if any(START[0]==txt(r[4]).strip() and r[4][0][1]>14 for r in p)][0]
last=[i for i,p in enumerate(pages) if i>first and any(START[1]==txt(r[4]).strip() and r[4][0][1]>14 for r in p)][0]
print(L,'páginas',first,last,file=sys.stderr)
spells=[];cur=None
for pi in range(first,last+1):
    for col,y,x,x2,sp in pages[pi]:
        t=txt(sp); f,s=sp[0][0],sp[0][1]
        if s>14:
            if t.strip()==START[1] and pi==last: cur=None; break
            continue
        base=63 if col==0 else 313
        # columna: páginas pares/impares pueden correr el margen
        if 'GillSans-SemiBold' in f and abs(s-12)<0.3:
            if cur and not cur['lines']: cur['name']+=' '+t.strip()
            else:
                cur={'name':t.strip(),'page':pi,'lines':[]}; spells.append(cur)
            continue
        if cur is None: continue
        cur['lines'].append((pi,col,round(x),round(y),sp))
json.dump({'spells':spells},open(W+f'/{L}.raw.json','w'),ensure_ascii=False)
print(len(spells),[s['name'] for s in spells][:8],file=sys.stderr)
import pickle; pickle.dump(dict(vocab),open(W+f'/{L}.voc','wb'))
fonts=Counter()
for s in spells:
    for l in s['lines']:
        for p in l[4]: fonts[(p[0],p[1])]+=len(p[2])
print(fonts.most_common(30),file=sys.stderr)
xs=Counter((l[2]) for s in spells for l in s['lines']); print(sorted(xs.items(),key=lambda a:-a[1])[:24],file=sys.stderr)
