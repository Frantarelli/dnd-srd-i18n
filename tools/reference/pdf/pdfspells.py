import json,re,sys,pickle
import os
W=os.environ.get('SRD_WORK','.')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../data/')
LG=sys.argv[1] if len(sys.argv)>1 else 'FR'
SCH={'EN':'Abjuration Conjuration Divination Enchantment Evocation Illusion Necromancy Transmutation'.split(),
 'FR':'Abjuration Invocation Divination Enchantement Évocation Illusion Nécromancie Transmutation'.split()}
CLS={'EN':'Bard Cleric Druid Paladin Ranger Sorcerer Warlock Wizard'.split(),'FR':'Barde Clerc Druide Paladin Rôdeur Ensorceleur Occultiste Magicien'.split()}
FLD={'EN':['Casting Time','Range','Component','Duration'],'FR':['Temps d’incantation','Portée','Composante','Durée']}
def txt(sp): return ''.join(s[2] for s in sp)
def load(L):
    voc=pickle.load(open(W+f'/{L}.voc','rb')); odd=[]
    def join(a,b):
        a=a.rstrip(); b=b.lstrip()
        if not a: return b
        if a.endswith('\xad'): return a[:-1]+b
        if a.endswith(('-','‑')) and len(a)>1 and a[-2]!=' ':
            A=re.search(r"([\w’'-]+)[-‑]$",a); B=re.match(r"[\w’'-]+",b)
            if A and B:
                u=(A[1]+B[0]).lower(); h=(A[1]+'-'+B[0]).lower()
                if A[1].isdigit() or h in ('sous-bois',): return a+b
                if voc.get(h,0)>voc.get(u,0): return a[:-1]+'-'+b
                if not voc.get(u,0): odd.append(A[1]+'-'+B[0])
            return a[:-1]+b
        if a.endswith('—'): return a+b
        return a+' '+b
    out=[]
    for s in json.load(open(W+f'/{L}.raw.json'))['spells']:
        o=dict(name=s['name'].replace('’',"'"),page=s['page']+1,head='',fields=[],paras=[],stat=[],bold=[])
        st='head'
        for pi,col,x,y,sp in s['lines']:
            t=txt(sp).replace('\u2003',' ').replace('\xa0',' ').replace('\u202f',' '); f=sp[0][0]; f=next((p[0] for p in sp if p[2].strip()),f)
            if st=='head':
                if 'Italic' in f and 'Cambria' in f: o['head']=join(o['head'],t); continue
                st='fields'
            if st=='fields':
                if 'GillSans' in f:
                    if 'SemiBold' in f or not o['fields']: o['fields'].append(t.strip())
                    else: o['fields'][-1]=join(o['fields'][-1],t.strip())
                    continue
                st='body'
            if 'Optima' in f or (o['stat'] and 'Cambria' not in f) or f.startswith('GillSans-SemiBold-SC'): o['stat'].append((f,t)); continue
            ind=x in (70,71,72,320,321,322)
            sub=None
            lead=''.join(p[2] for p in sp if 'BoldItalic' in p[0]) if 'BoldItalic' in f else ''
            isb=t.strip().startswith('•')
            tab='GillSans' in f
            marg=x in (62,63,64,312,313,314)
            il=''
            if f in('Cambria-Italic','Cambria-Bold') and marg:
                for p in sp:
                    if p[0]==f or not p[2].strip(): il+=p[2]
                    else: break
                if not re.match(r'^[A-ZÀ-Ý].*[.:]\s*$',il.strip()): il=''
            seg=re.sub(r'\s+',' ',t)
            # cursiva suelta
            ital=[p[2].strip() for p in sp if p[0]=='Cambria-Italic' and p[2].strip()]
            cur=o['paras'][-1] if o['paras'] else None
            new = lead or il or isb or ind or tab or not o['paras'] or (o['paras'][-1]['tab'] and not tab)
            hang=o['paras'] and o['paras'][-1]['bul'] and not isb and not lead and x not in (63,64,313,314)
            if hang: new=False
            if cur and cur.get('hang') and not lead and not il and not isb and not tab: new=marg
            if lead and o['paras'] and o['paras'][-1].get('leadopen') : new=False
            if new: o['paras'].append(dict(sub='',t='',bul=isb,tab=tab,it=[]))
            p=o['paras'][-1]
            if il:
                p['sub']=il.strip(); p['t']=seg[len(re.sub(r'\s+',' ',il)):].strip(); p['hang']=True; p['leadopen']=False
            elif lead:
                rest=''.join(q[2] for q in sp if 'BoldItalic' not in q[0])
                p['sub']=join(p['sub'],lead.strip()); p['leadopen']=not rest.strip()
                p['t']=join(p['t'],rest.strip()) if p['t'] else rest.strip()
            else:
                p['leadopen']=False; p['t']=join(p['t'],seg.strip())
            p['it']+=ital
        out.append(o)
    return out,odd
def info(o,L):
    h=o['head']; lv=re.search(r'\d',h); lv=int(lv[0]) if lv else 0
    sc=[i for i,x in enumerate(SCH[L]) if x.lower() in h.lower()]
    cl=frozenset(i for i,x in enumerate(CLS[L]) if re.search(r'\b'+x+r'\b',h))
    return lv,(sc or [None])[0],cl
if __name__=='__main__':
    en,o1=load('EN'); fr,o2=load(LG); fr=[x for x in fr if x['head'] and x['fields']]
    json.dump(dict(en=en,tr=fr),open(W+'/m.json','w'),ensure_ascii=False,indent=1)
    print(len(en),len(fr)); print('odd',o2[:80],len(o2))
    print('con perfil',[ (x['name'],x['page']) for x in fr if x['stat']]); 
    print('tablas',[ (x['name'],sum(p['tab'] for p in x['paras'])) for x in fr if any(p['tab'] for p in x['paras'])])
    print('campos raros',[(x['name'],x['fields']) for x in fr if len(x['fields'])!=4])
    print([ (x['name'],info(x,LG)) for x in fr if None in info(x,LG) or not info(x,LG)[2]])
    print([ (x['name'],info(x,'EN')) for x in en if None in info(x,'EN') or not info(x,'EN')[2]])
