import json,re,sys,difflib
import os
W=os.environ.get('SRD_WORK','.')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pdfspells as M
en,_=M.load('EN'); R=json.load(open(M.D+'en/spells.json'))
nz=lambda s:re.sub(r'[^a-z]','',s.lower())
ids={nz(v):k[:-5] for k,v in R.items() if k.endswith('.name')}
W=lambda t:re.findall(r"[a-z0-9]+",re.sub(r"[’']",'',t.lower().replace('−','-').replace('-','')))
for o in en:
    i=ids[nz(o['name'])]; b=' '.join(p['sub']+' '+p['t'] for p in o['paras'])
    b=re.sub(r'(Using a Higher-Level Spell Slot|Cantrip Upgrade)\.','',b)
    c=next((f for f in o['fields'] if f.startswith('Comp')),'')
    if not c: print('CAMPOS',o['name'],o['fields'])
    m=re.search(r'\((.*)\)\s*$',c); b+=' '+(m[1] if m else '')
    r=' '.join(R.get(i+s,'') for s in('.desc','.higher_level','.material'))
    if o['stat'] or 'Table:' in r or '|' in r: 
        r=r.replace('Table:','')
    a,z=W(r),W(b)
    if ''.join(a)==''.join(z): continue
    sm=difflib.SequenceMatcher(None,a,z,autojunk=False)
    df=[(' '.join(a[x:y]),' '.join(z[u:v])) for t,x,y,u,v in sm.get_opcodes() if t!='equal' and ''.join(a[x:y])!=''.join(z[u:v])]
    if df: print(i,'| repo→pdf',[(p[0][:110],p[1][:110]) for p in df][:7])
