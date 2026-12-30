# Une cada conjuro oficial traducido con su id y lo vuelca en las claves del repositorio.
import json,re,sys
import os
W=os.environ.get('SRD_WORK','.')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pdfspells as M
LG=sys.argv[1] if len(sys.argv)>1 else 'FR'
en,_=M.load('EN'); tr,_=M.load(LG); tr=[x for x in tr if x['head'] and x['fields']]
R=json.load(open(M.D+'en/spells.json'))
norm=lambda s:re.sub(r'[^a-z]','',s.lower())
ids={norm(v):k[:-5] for k,v in R.items() if k.endswith('.name')}
for e in en: e['id']=ids.get(norm(e['name']))
print('sin id',[e['name'] for e in en if not e['id']])
U={'feet':.3,'foot':.3,'ft':.3,'miles':1.5,'mile':1.5}
def nums(o,L):
    t=' '.join(p['sub']+' '+p['t'] for p in o['paras'])+' '+' '.join(o['fields'])
    t=t.replace('’',"'")
    if L=='EN':
        t=re.sub(r'(\d),(\d{3})',r'\1\2',t)
        t=re.sub(r'(\d+)[- ](feet|foot|ft|miles|mile)\b',lambda m:'%g'%round(int(m[1])*U[m[2]],2),t)
    else:
        t=re.sub(r'(\d) (\d{3})\b',r'\1\2',t); t=re.sub(r'(\d+),(\d+)',lambda m:'%g'%float(m[1]+'.'+m[2]),t)
    return M.Counter(re.findall(r'\d+d\d+|\d+(?:\.\d+)?',t))
def score(e,f):
    a,b=e['N'],f['N']; i=sum((a&b).values()); u=sum((a|b).values()) or 1
    return i/u - abs(len(e['paras'])-len(f['paras']))*.02 - abs(1-1.15*e['len']/max(1,f['len']))*.3
for L,l in(('EN',en),(LG,tr)):
    for o in l: o['N']=nums(o,L); o['I']=M.info(o,L); o['len']=sum(len(p['t']) for p in o['paras'])
import collections,itertools
G=collections.defaultdict(lambda:([],[]))
for e in en: G[e['I']][0].append(e)
for f in tr: G[f['I']][1].append(f)
bad=[k for k,v in G.items() if len(v[0])!=len(v[1])]
print('grupos',len(G),'desparejos',[(k[0],k[1],sorted(k[2]),[e['name'] for e in G[k][0]],[f['name'] for f in G[k][1]]) for k in bad])
P=[]
left=([],[])
for k,(a,b) in G.items():
    if len(a)==len(b): 
        best=max(itertools.permutations(b),key=lambda q:sum(score(x,y) for x,y in zip(a,q))) if len(a)<8 else None
        P+= [(x,y,score(x,y),len(a)) for x,y in zip(a,best)]
    else: left[0].extend(a); left[1].extend(b)
if left[0]:
    c=sorted(((score(x,y)+(x['I'][0]==y['I'][0])+(x['I'][1]==y['I'][1]),i,j) for i,x in enumerate(left[0]) for j,y in enumerate(left[1])),reverse=True); ui=set();uj=set()
    for s,i,j in c:
        if i in ui or j in uj: continue
        ui.add(i);uj.add(j);P.append((left[0][i],left[1][j],s,99))
json.dump([(e['id'],e['name'],f['name'],round(s,2),n) for e,f,s,n in P],open(W+f'/{LG}.align.json','w'),ensure_ascii=False)
if __name__=='__main__':
    P.sort(key=lambda p:p[2]); print(len(P)); print([ (e['name'],f['name'],round(s,2),n) for e,f,s,n in P[:45]])
    print('—'); print('; '.join(f"{e['name']}={f['name']}" for e,f,s,n in sorted(P,key=lambda p:p[0]['name'])))
