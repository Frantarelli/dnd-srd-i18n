"""Compara conjuros y criaturas con Compendio SRD 2024 (https://github.com/Ismaelbase/compendio-srd), que extrajo los mismos PDF
por su cuenta. Solo señala diferencias: cada una se resuelve contra el PDF oficial y nada se copia de allá.
Uso: python compare_compendio.py <idioma> <carpeta del clon de compendio-srd>"""
import json,re,difflib,sys
from collections import Counter
L,R=sys.argv[1],sys.argv[2]+'/datos/'
D=__file__.rsplit('/tools/',1)[0]+'/data/'
ALIAS={'antipathy-sympathy':'antipathysympathy','blindness-deafness':'blindnessdeafness','enlarge-reduce':'enlargereduce'}
def flat(o):
  if isinstance(o,str): return o
  if isinstance(o,list): return ' '.join(flat(x) for x in o)
  if isinstance(o,dict): return ' '.join(flat(v) for k,v in o.items() if k not in('t','clave','lead','sup','pies','p','grupo'))
  return ''
def tok(s):
  s=re.sub(r'<[^>]+>',' ',s).replace('’',"'").replace('−','-').replace('œ','oe').lower()
  return re.findall(r"[^\W_]+",s)
for cat,f in(('monsters','criaturas'),('spells','conjuros')):
  mine=json.load(open(f'{D}{L}/{cat}.json'));ref={ALIAS.get(x['id'],x['id']):x[L] for x in json.load(open(R+f+'.json'))}
  g={}
  for k,v in mine.items():
    if not k.endswith('.summary'): g.setdefault(k.split('.')[0],[]).append((k,v))
  tot=0;bad=[]
  print('##',cat,'solo mías',sorted(set(g)-set(ref)),'solo ref',sorted(set(ref)-set(g)))
  for i,ts in g.items():
    if i not in ref: continue
    pool=tok(flat(ref[i]));s=' '.join(pool);tr=set(zip(pool,pool[1:],pool[2:]))
    for k,v in ts:
      t=tok(v);tot+=1
      if ' '.join(t) in s: continue
      m=[j for j in range(len(t)-2) if (t[j],t[j+1],t[j+2]) not in tr]
      if m or len(t)<3: bad.append((k,' '.join(t[max(0,m[0]-1):m[-1]+4]) if m else ' '.join(t)))
  print(tot,'textos; distintos',len(bad))
  for b in bad: print('  ',b[0],'|',b[1][:170])
