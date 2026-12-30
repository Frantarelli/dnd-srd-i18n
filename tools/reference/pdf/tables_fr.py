import json,sys,re
import os
W=os.environ.get('SRD_WORK','.')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import pdfspells as M
sys.argv=['x','FR']
t={x['name']:x for x in M.load('FR')[0]}; al={a[0]:a[2] for a in json.load(open(W+'/FR.align.json'))}
P=lambda i:t[al[i]]['paras']
def body(i): # párrafos sin tabla ni mejora
    return [p for p in P(i) if not p['tab'] and not re.match('Emplacement de niveau|Amélioration de sort',p['sub'])]
H={}
def tab1(title,rows): # tabla en un solo renglón, como el inglés
    return (f'Table : {title} ' if title else '')+'| '+' | '.join(rows[0])+' | |'+'|'.join('---' for _ in rows[0])+'| '+' '.join('| '+' | '.join(r)+' |' for r in rows[1:])
def tabn(rows): return '\n'.join(['| '+' | '.join(rows[0])+' |','|'+'|'.join('---' for _ in rows[0])+'|']+['| '+' | '.join(r)+' |' for r in rows[1:]])
b=[p['t'] for p in body('augury')]
H['augury']=b[0]+' '+tab1('Présages',[['Présage','Pour une issue qui s’annonce…'],['Fortune','favorable'],['Misère','défavorable'],['Fortune et misère','favorable et défavorable'],['Indifférence','ni favorable ni défavorable']])+' '+' '.join(b[1:])
b=[p['t'] for p in body('confusion')]
H['confusion']=b[0]+' '+tab1('',[['1d10','Comportement du tour'],['1','La cible n’entreprend aucune action et consacre tout son déplacement à se déplacer. Lancez 1d4 pour la direction : 1, nord ; 2, est ; 3, sud ; 4, ouest.'],['2–6','La cible ne se déplace pas et n’entreprend aucune action.'],['7–8','La cible ne se déplace pas et entreprend l’action Attaque pour effectuer une attaque de corps à corps contre une créature aléatoire à portée d’allonge. Si aucune créature n’est à portée d’allonge, la cible n’entreprend aucune action.'],['9–10','La cible agit et se déplace à sa guise.']])+' '+' '.join(b[1:])
b=[p['t'] for p in body('control-weather')]
E=['Stade','Conditions']; N=lambda *a:[[str(i+1),x] for i,x in enumerate(a)]
H['control-weather']=' '.join(b)+' '+tab1('Précipitations',[E]+N('Ciel dégagé','Quelques nuages','Ciel chargé ou brume au sol','Pluie, grêle ou neige','Pluie torrentielle, grêle battante ou blizzard'))+' '+tab1('Température',[E]+N('Caniculaire','Chaud','Doux','Frais','Froid','Glacial'))+' '+tab1('Vent',[E]+N('Calme','Vent modéré','Vent fort','Vent violent','Tempête'))
b=[p['t'] for p in body('creation')]
H['creation']=' '.join(b)+' '+tab1('Matières',[['Matière','Durée'],['Matière végétale','24 heures'],['Pierre ou cristal','12 heures'],['Métal précieux','1 heure'],['Gemme','10 minutes'],['Adamantium ou mithral','1 minute']])
b=[p['t'] for p in body('divine-word')]
H['divine-word']=' '.join(b)+'\n\n'+tabn([['Points de vie','Effet'],['0–20','La cible meurt.'],['21–30','La cible subit les états Assourdi, Aveuglé et Étourdi pendant 1 heure.'],['31–40','La cible subit les états Assourdi et Aveuglé pendant 10 minutes.'],['41–50','La cible subit l’état Assourdi pendant 1 minute.']])
HD='1/2 dégâts.'
def ray(c,d): return f'**{c}.** *Échec au JS :* 12d6 dégâts {d}. *JS réussi :* {HD}'
ind='*Échec au JS :* la cible subit l’état Entravé et effectue un jet de sauvegarde de Constitution à la fin de chacun de ses tours. Si elle se sauvegarde trois fois, l’état prend fin. Si elle rate trois fois le JS, elle subit l’état Pétrifié jusqu’à en être libérée par un effet tel que restauration suprême. Ces réussites et échecs n’ont pas besoin d’être consécutifs ; notez-les quelque part, jusqu’à ce que la cible atteigne un total de trois pour l’un ou l’autre.'
vio='*Échec au JS :* la cible subit l’état Aveuglé et effectue un jet de sauvegarde de Sagesse au début de votre tour suivant. En cas de réussite, l’état prend fin. En cas d’échec, l’état prend fin, et la créature est téléportée dans un autre plan d’existence (choisi par le MJ).'
b=[p['t'] for p in body('prismatic-spray')]
H['prismatic-spray']=' '.join(b)+'\n\n'+tabn([['1d8','Rayon'],['1',ray('Rouge','de feu')],['2',ray('Orange','d’acide')],['3',ray('Jaune','de foudre')],['4',ray('Vert','de poison')],['5',ray('Bleu','de froid')],['6','**Indigo.** '+ind],['7','**Violet.** '+vio],['8','**Spécial.** La cible est frappée par deux rayons. Lancez deux fois le dé, en rejouant tout 8.']])
b=[p['t'] for p in body('prismatic-wall')]; S=' Effets supplémentaires : '
H['prismatic-wall']='\n\n'.join(b)+'\n\n'+tabn([['Ordre','Effets'],['1',ray('Rouge','de feu')+S+'les attaques à distance non magiques ne peuvent traverser cette couche, détruite si elle subit au moins 25 dégâts de froid.'],
 ['2',ray('Orange','d’acide')+S+'les attaques à distance magiques ne peuvent traverser cette couche, détruite par un vent fort (comme celui produit par bourrasque).'],
 ['3',ray('Jaune','de foudre')+S+'la couche est détruite si elle subit au moins 60 dégâts de force.'],
 ['4',ray('Verte','de poison')+S+'le sort passe-muraille, ou un autre sort de niveau supérieur ou égal capable d’ouvrir un portail sur une surface solide, détruit cette couche.'],
 ['5',ray('Bleue','de froid')+S+'la couche est détruite si elle subit au moins 25 dégâts de feu.'],
 ['6','**Indigo.** '+ind+S+'les sorts ne peuvent pas traverser cette couche, détruite par la Lumière vive du sort lumière du jour.'],
 ['7','**Violette.** '+vio+S+'dissipation de la magie détruit cette couche.']])
b=[p['t'] for p in body('reincarnate')]
H['reincarnate']=b[0]+'\n\n'+tabn([['1d10','Espèce']]+N('Relancez le dé','Drakéide','Elfe','Gnome','Goliath','Halfelin','Humain','Nain','Orc','Tieffelin'))+'\n\n'+b[1]
b=[p['t'] for p in body('scrying')]
H['scrying']=b[0]+'\n\n'+tabn([['Votre connaissance de la cible est…','Modificateur au JS'],['indirecte (vous avez entendu parler d’elle)','+5'],['directe (vous l’avez rencontrée)','+0'],['intime (vous la connaissez)','−5']])+'\n\n'+tabn([['Vous disposez…','Modificateur au JS'],['de son portrait ou autre représentation','−2'],['d’un vêtement ou autre bien personnel','−4'],['d’un élément anatomique, mèche de cheveux ou rognure d’ongle','−10']])+'\n\n'+'\n\n'.join(b[1:])
b=body('teleport')
d='—'
fam=tabn([['Familiarité','Incident','Zone comparable','Déviation','Sur place'],['Cercle permanent',d,d,d,'01–00'],['Objet lié',d,d,d,'01–00'],['Grande familiarité','01–05','06–13','14–24','25–00'],['Vu plusieurs fois','01–33','34–43','44–53','54–00'],['Vu une fois ou décrit','01–43','44–53','54–73','74–00'],['Destination factice','01–50','51–00',d,d]])
bl='\n'.join('- '+re.sub('^•\\s*','',p['t']) for p in b if p['bul'])
sb=[f"**{p['sub']}** {p['t']}" for p in b if p['sub']]
H['teleport']=' '.join(p['t'] for p in b if not p['sub'] and not p['bul'])+'\n\n'+fam+'\n\n'+sb[0]+'\n\n'+bl+'\n\n'+'\n\n'.join(sb[1:])
def wrap(p,w='**_'): 
    q=re.sub('^•\\s*','',p['t']); return ('- ' if p['bul'] else '')+(f"{w}{p['sub']}{w[::-1]} " if p['sub'] else '')+q
b=body('guards-and-wards'); g=[wrap(p) for p in b]
x='\n\n'.join(g[:7])+'\n\n'+'\n'.join(g[7:])
for n in ('Lumières dansantes','Bouche magique','Nuage nauséabond','Suggestion'): assert '- '+n in x; x=x.replace('- '+n,f'- *{n}*',1)
for n in ('verrou magique','toile d’araignée','protections et sceaux'):
    assert n in x,(n); x=x.replace(n,f'*{n}*',1)
H['guards-and-wards']=x
# «Réalité remodelée» trae en un párrafo lo que el inglés separa en dos
b=body('wish'); g=[wrap(p) for p in b]
i=[k for k,p in enumerate(b) if p['sub'].startswith('Réalité')][0]
assert ' De même, souhaiter mettre' in g[i]; g[i]=g[i].replace(' De même, souhaiter mettre','\n\nDe même, souhaiter mettre')
x='\n\n'.join(g)
def star(x,n,times):
    c=0
    def f(m):
        nonlocal c; c+=1; return f'*{m[0]}*' if c in times else m[0]
    return re.sub(n,f,x)
x=star(x,r'\bSouhait\b',(1,)); x=x.replace('restauration suprême','*restauration suprême*',1); x=x.replace('lancer souhait est','lancer *souhait* est').replace('relancer souhait','relancer *souhait*')
print('wish *',x.count('*'),json.load(open(M.D+'en/spells.json'))['wish.desc'].count('*')); 
x=x.replace('résultat. Souhait peut','résultat. *Souhait* peut'); assert x.count('*')==38; H['wish']=x
# perfiles
def block(name,sub,top,stats,mid,secs):
    o=['> #### '+name,'>','> *'+sub+'*','>']
    for a,b in top: o+=[f'> **{a}** {b}','>']
    o+=['> | Valeur | Score | Mod | JS |'.replace('Valeur | Score','Caractéristique | Valeur'),'> |---|---|---|---|']
    for a,s in zip(['For','Dex','Con','Int','Sag','Cha'],stats):
        m=(s-10)//2; m=f'+{m}' if m>=0 else str(m); o.append(f'> | {a} | {s} | {m} | {m} |')
    o.append('>')
    for a,b in mid: o+=[f'> **{a}** {b}','>']
    for t_,es in secs:
        o+=['> ##### '+t_,'>']
        for a,b in es: o+=[f'> **_{a}_** {b}','>']
    while o[-1]=='>': o.pop()
    return '\n'.join(o)
FP='aucun (PX 0 ; BM égal à votre bonus de maîtrise)'
B={}
B['animate-objects']=block('Objet animé','Artificiel de taille TG ou inférieure, non aligné',[('CA','15'),('Pv','10 (taille M ou inférieure), 20 (G), 40 (TG)'),('Vitesse','9 m')],(16,10,10,3,3,1),
 [('Immunités','poison, psychiques ; Charmé, Effrayé, Empoisonné, Épuisement, Paralysé'),('Sens','Vision aveugle 9 m ; Perception passive 6'),('Langues','comprend les langues que vous parlez'),('FP',FP)],
 [('Actions',[('Coup. Corps à corps :','bonus égal à votre modificateur d’attaque des sorts, allonge 1,50 m. *Touché :* dégâts de force égaux à 1d4 + 3 (taille M ou inférieure), 2d6 + 3 + votre modificateur de caractéristique d’incantation (G), ou 2d12 + 3 + votre modificateur de caractéristique d’incantation (TG).')])])
B['find-steed']=block('Monture d’outre-monde','Céleste, Fée ou Fiélon (à votre convenance) de taille G, Neutre',[('CA','10 + 1 par niveau du sort'),('Pv','5 + 10 par niveau du sort (la monture dispose d’un nombre de DV [d10] égal au niveau du sort)'),('Vitesse','18 m, vol 18 m (sort du 4e niveau ou plus)')],(18,12,14,6,12,8),
 [('Sens','Perception passive 11'),('Langues','télépathie 1,5 km (fonctionne uniquement avec vous)'),('FP',FP)],
 [('Traits',[('Lien vital.','Lorsque vous récupérez des points de vie par un sort du 1er niveau ou supérieur, la monture en récupère autant si vous vous trouvez à 1,50 m ou moins d’elle.')]),
 ('Actions',[('Coup d’outre-monde. Corps à corps :','bonus égal à votre modificateur d’attaque des sorts, allonge 1,50 m. *Touché :* 1d8 plus le niveau du sort dégâts radiants (Céleste), psychiques (Fée) ou nécrotiques (Fiélon).')]),
 ('Actions Bonus',[('Contact guérisseur (Céleste uniquement ; recharge après un Repos long).','Une créature dans un rayon de 1,50 m de la monture récupère un nombre de points de vie égal à 2d8 + le niveau du sort.'),
 ('Foulée féerique (Fée uniquement ; recharge après un Repos long).','La monture se téléporte avec son cavalier en un espace inoccupé de votre choix dans un rayon de 18 m.'),
 ('Regard fiélon (Fiélon uniquement ; recharge après un Repos long). JS Sagesse :','votre DD de sauvegarde des sorts, une créature dans un rayon de 18 m que la monture voit. *Échec :* la cible subit l’état Effrayé jusqu’à la fin de votre tour suivant.')])])
B['giant-insect']=block('Insecte géant','Bête de taille G, non alignée',[('CA','11 + niveau du sort'),('Pv','30 + 10 par niveau du sort au-delà du 4e'),('Vitesse','12 m, escalade 12 m, vol 12 m (guêpe uniquement)')],(17,13,15,4,14,3),
 [('Sens','Vision dans le noir 18 m ; Perception passive 12'),('Langues','comprend les langues que vous parlez'),('FP',FP)],
 [('Traits',[('Pattes d’araignée.','L’insecte peut parcourir les parois les plus difficiles à escalader, y compris les plafonds, sans passer par un test de caractéristique.')]),
 ('Actions',[('Attaques multiples.','L’insecte effectue autant d’attaques que la moitié du niveau de ce sort (arrondir à l’inférieur).'),
 ('Piqûre toxique. Corps à corps :','bonus égal à votre modificateur d’attaque des sorts, allonge 3 m. *Touché :* 1d6 + 3 + niveau du sort dégâts perforants, plus 1d4 dégâts de poison.'),
 ('Jet de toile (araignée uniquement). À distance :','bonus égal à votre modificateur d’attaque des sorts, portée 18 m. *Touché :* 1d10 + 3 + niveau du sort dégâts contondants, et la vitesse de la cible tombe à 0 jusqu’au début du tour suivant de l’insecte.')]),
 ('Actions Bonus',[('Crachat venimeux (mille-pattes uniquement). JS Constitution :','votre DD de sauvegarde des sorts, une créature que l’insecte voit dans un rayon de 3 m. *Échec :* la cible subit l’état Empoisonné jusqu’au début du tour suivant de l’insecte.')])])
B['summon-dragon']=block('Esprit draconique','Dragon de taille G, Neutre',[('CA','14 + niveau du sort'),('Pv','50 + 10 par niveau du sort au-delà du 5e'),('Vitesse','9 m, nage 9 m, vol 18 m')],(19,14,17,10,14,14),
 [('Résistances','acide, feu, froid, foudre, poison'),('Immunités','Charmé, Effrayé, Empoisonné'),('Sens','Vision aveugle 9 m, Vision dans le noir 18 m ; Perception passive 12'),('Langues','draconique, comprend les langues que vous connaissez'),('FP',FP)],
 [('Traits',[('Résistances partagées.','Lorsque vous convoquez l’esprit, choisissez l’une de ses Résistances aux dégâts. Vous bénéficiez de la Résistance au type de dégâts choisi jusqu’à la fin du sort.')]),
 ('Actions',[('Attaques multiples.','L’esprit effectue autant d’attaques de Saignée que la moitié du niveau de ce sort (arrondir à l’inférieur) et il recourt à Souffle.'),
 ('Saignée. Corps à corps :','bonus égal à votre modificateur d’attaque des sorts, allonge 3 m. *Touché :* 1d6 + 4 + le niveau du sort dégâts perforants.'),
 ('Souffle. JS Dextérité :','DD égal à votre DD de sauvegarde des sorts, chaque créature dans un cône de 9 m. *Échec :* 2d6 dégâts d’un type auquel l’esprit a la Résistance (vous choisissez à l’incantation du sort). *Réussite :* 1/2 dégâts.')])])
for i,s in B.items():
    b=body(i); H[i]=('\n\n' if i=='find-steed' else ' ').join(wrap(p) for p in b)+'\n\n'+s
json.dump({k+'.desc':v for k,v in H.items()},open(W+'/FR.hand.json','w'),ensure_ascii=False,indent=1)
