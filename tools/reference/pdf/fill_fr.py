import json,re,sys
import os
W=os.environ.get('SRD_WORK','.')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pdfspells as M
LG='FR'; OUT=W+'/fr-spells.json'
tr,_=M.load(LG); tr={x['name']:x for x in tr if x['head'] and x['fields']}
R=json.load(open(M.D+'en/spells.json'))
AL=json.load(open(W+f'/{LG}.align.json'))
UP={'FR':r'(?:Emplacement de niveau supérieur|Amélioration de sort mineur)'}[LG]
clean=lambda t:re.sub(r'\b([ck]?m)([23])\b',lambda m:m[1]+{'2':'²','3':'³'}[m[2]],re.sub(r'\s+',' ',t)).replace("’","'").replace('« ','«\u202f').replace(' »','\u202f»').strip()
def fr_space(t): # espacios finos del francés, uniformes
    t=re.sub(r' ([;!?%])','\u202f\\1',t); t=re.sub(r' :','\u00a0:',t)
    return re.sub(r'(\d) (\d{3})\b','\\1\u202f\\2',t)
try: HAND=json.load(open(W+f'/{LG}.hand.json'))
except FileNotFoundError: HAND={}
def merge(ps,L):
    # une párrafos contiguos cuando el inglés del repo los trae pegados
    n,k=len(ps),len(L)
    if n<k: return None
    tot=sum(len(p['t']) for p in ps)/sum(map(len,L)); INF=1e9
    en=[(bool(re.match(r'^(- |\* )?(\*\*|\*|_)',l)),len(l)*tot,l.startswith('- ')) for l in L]
    B=[[INF]*(k+1) for _ in range(n+1)]; T={}; B[0][0]=0
    for j in range(1,k+1):
        for i in range(1,n+1):
            for h in range(i):
                g=ps[h:i]
                if B[h][j-1]>=INF or any(p['sub'] or p['bul'] for p in g[1:]): continue
                if bool(g[0]['sub'])!=en[j-1][0] : continue
                c=B[h][j-1]+abs(sum(len(p['t']) for p in g)-en[j-1][1])
                if c<B[i][j]: B[i][j]=c; T[i,j]=h
    if B[n][k]>=INF: return None
    out=[];i,j=n,k;desc=[]
    while j:
        h=T[i,j]; g=ps[h:i]; q=dict(g[0]); q['t']=' '.join(p['t'] for p in g); out.insert(0,q); desc.insert(0,i-h); i,j=h,j-1
    return out,desc
def main():
    out={};rep=[]
    pos={k:i for i,k in enumerate(R)}
    for id_,en,fr,_,_ in sorted(AL,key=lambda a:pos[a[0]+'.name']):
        o=tr[fr]; out[id_+'.name']=o['name']
        ps=[dict(p) for p in o['paras']]; hi=None
        for i,p in enumerate(ps):
            if re.match(UP,p['sub']): hi=i
        if hi is not None:
            h=ps[hi:]; ps=ps[:hi]
            if len(h)>1: rep.append((id_,'extra tras mejora',[x['sub']+x['t'][:50] for x in h[1:]]))
            h[0]=dict(h[0]); hl=' '.join(filter(None,[x['t'] for x in h])) if len(h)==1 else h[0]['t']; ps+=h[1:]
        e=R[id_+'.desc']; L=[l for l in e.split('\n') if l.strip()]
        if id_+'.desc' in HAND: d=HAND[id_+'.desc']; tab=False
        else:
            tab=any(p['tab'] for p in ps) or o['stat']
            if tab: rep.append((id_,'tabla/perfil',len(L),len(ps)))
            if len(L)==1:
                d=' '.join((('• ' if p['bul'] and not p['t'].startswith('•') else '')+(p['sub']+' ' if p['sub'] else '')+p['t']) for p in ps)
                n=len(re.findall(r'\*+_?[^*]+_?\*+',e))
                if '*' in e: rep.append((id_,'énfasis en 1 renglón',re.findall(r'.{12}\*+_?[^*]+_?\*+.{8}',e)))
            elif not tab and (len(ps)==len(L) or merge(ps,L)):
                if len(ps)!=len(L): rep.append((id_,'unidos',len(ps),'→',len(L),merge(ps,L)[1])); ps=merge(ps,L)[0]
                it=iter(ps); d=[]
                for l in e.split('\n'):
                    if not l.strip(): d.append(''); continue
                    p=next(it); t=re.sub(r'^•\s*','',p['t']); s=p['sub']
                    w=re.match(r'^(\s*- )?(\*\*\*|\*\*_|\*\*|_|\*)?',l)
                    cw=w[2] or next((x[1] for x in (re.match(r'^(?:\s*- )?(\*\*\*|\*\*_|\*\*|_)',z) for z in e.split('\n')) if x),'')
                    if s: s=cw+s+cw[::-1]
                    if bool(s)!=bool(w[2]): rep.append((id_,'subtítulo distinto',l[:40],(p['sub']+' '+t)[:40]))
                    d.append((w[1] or '')+(s+' ' if s else '')+t)
                d='\n'.join(d)
            else:
                rep.append((id_,'renglones',len(L),len(ps))); d='\n\n'.join((p['sub']+' ' if p['sub'] else '')+p['t'] for p in ps)
        if id_=='plant-growth': d=d.replace('tirer profit de croissance végétale','tirer profit de *croissance végétale*')
        out[id_+'.desc']=fr_space(clean(d)) if '\n' not in d else '\n'.join((re.match(r'\s*',x)[0] if x.lstrip().startswith('- ') else '')+fr_space(clean(x)) if x.strip() else x for x in d.split('\n'))
        if hi is not None: out[id_+'.higher_level']=fr_space(clean(hl))
        if (hi is not None)!=(id_+'.higher_level' in R): rep.append((id_,'mejora distinta',hi,id_+'.higher_level' in R))
        c=next(f for f in o['fields'] if f.startswith('Composante')); m=re.search(r'\((.*)\)\s*$',c)
        if m: out[id_+'.material']=fr_space(clean(m[1]))
        if bool(m)!=(id_+'.material' in R): rep.append((id_,'material',c,R.get(id_+'.material')))
    # Erratas del PDF francés, contrastadas con los otros cuatro PDF oficiales
    def fix(k,a,b):
        assert out[k].count(a)==1,(k,a); out[k]=out[k].replace(a,b)
    N=" Le nuage s'éloigne de 3 m de vous au début de chacun de vos tours, dans la direction de votre choix."
    fix('meteor-swarm.desc',N,''); out['incendiary-cloud.desc']+=N
    fix('sleet-storm.desc','6 m de diamètre','6 m de rayon')
    for k in ('chill-touch.desc','ice-knife.desc'): out[k]+='.'
    json.dump(out,open(OUT,'w'),ensure_ascii=False,indent=2)
    return rep,out
if __name__=='__main__':
    rep,out=main(); print(len(out),len(rep))
    for r in rep: print(r)
    miss=[k for k in R if not k.endswith('.summary') and k not in out]; print('faltan',miss); print('sobran',[k for k in out if k not in R])
