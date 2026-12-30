# Arma data/fr/monsters.json con el texto del PDF, siguiendo la forma (viñetas y énfasis) del inglés del repositorio.
#   python fill_monsters_fr.py <salida.json>
import json, os, re, sys
W = os.environ.get('SRD_WORK', '.')
A = {m['name']: m for m in json.load(open(f'{W}/EN.monsters.json'))}; B = {m['name']: m for m in json.load(open(f'{W}/FR.monsters.json'))}
al = json.load(open(f'{W}/FR.mon-align.json')); EN = json.load(open('data/en/monsters.json'))
VOC = set(re.findall(r'[^\W_]+', ' '.join(t for m in B.values() for e in m['e'] for t in e['p']).lower()))
def glue(m): return m[1] + m[2] if (m[1] + m[2]).lower() in VOC | {'contresort', 'étourdissant', 'déguisement', 'réparation'} else m[0]
n = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', s.lower()))
slug = {n(v): k[:-5] for k, v in EN.items() if k.count('.') == 1 and k.endswith('.name')}
def fr(t):
    t = re.sub(r'(\d) e (niveau|étage)', r'\1e \2', t).replace('’', "'").replace('« ', '«\u202f').replace(' »', '\u202f»')
    t = re.sub(r'\b([ck]?m)([23])\b', lambda m: m[1] + {'2': '²', '3': '³'}[m[2]], t)
    t = re.sub(r' ([;!?%])', '\u202f\\1', re.sub(r'\s+', ' ', t)); t = re.sub(r' :', '\u00a0:', t)
    return re.sub(r'(\d) (\d{3})\b', '\\1\u202f\\2', t).strip()
out = {}; rep = []; used = set()
for a, b, *_ in al['mons']: out[slug[n(a)] + '.name'] = fr(B[b]['name'])
AV, J1 = '- **À volonté\u00a0:**', '- **1/jour chacun\u00a0:**'
# el inglés del repositorio agrega una lista que el PDF no trae: la misma forma, con los nombres oficiales
SOLO = {'doppelganger.actions.1': AV + ' détection des pensées', 'ghost.actions.0': AV + ' forme éthérée', 'ice-devil.actions.1': AV,
        'imp.actions.0': AV + ' invisibilité', 'ice-mephit.actions.1': AV + '\n' + J1 + ' nappe de brouillard', 'pit-fiend.actions.3': AV,
        'night-hag.actions.2': AV + '\n' + J1 + ' songe, protection contre le mal et le bien, cercle magique'}
FREQ = r'(À volonté|\d ?/ ?jour(?: chacun)?)\s*:'
for a, ka, b, kb, *_ in al['ent']:
    ea, eb, s = A[a]['e'][ka], B[b]['e'][kb], slug[n(a)]
    c = [k for k in EN if k.startswith(f"{s}.{ea['s']}.") and k.endswith('.name') and k not in used and n(EN[k]) == n(ea['name'])]
    if not c: rep.append(('sin clave en el repo', a, ea['s'], ea['name'], eb['name'])); continue
    k = c[0]; used.add(k); out[k] = fr(eb['name'])
    e = EN[k[:-4] + 'desc']; t = ' '.join(eb['p'])
    t = t.replace('_', '')
    if '_Trigger' in e: t = re.sub(r'(Déclencheur|Conséquences?(?:—JS \w+)?)\s*:', '_\\1\u00a0:_', t)
    if '**' in e and '\n' in e:
        x = re.split(FREQ, t)
        opts = re.split(r'(Défense d’entrer|Eau vive|Pieu dans le cœur|Lumière du soleil)\. ', t)
        if len(opts) > 3: t = fr(opts[0]) + '\n\n' + '\n'.join(f'- **{fr(opts[i])}\u00a0:** {fr(opts[i+1])}' for i in range(1, len(opts), 2))
        elif len(x) == 1 and k[:-5] in SOLO: t = fr(t) + '\n\n' + SOLO[k[:-5]]
        elif len(x) > 1: t = fr(x[0]) + '\n\n' + '\n'.join(f'- **{fr(x[i])}\u00a0:** {fr(x[i+1])}' for i in range(1, len(x), 2))
        else: rep.append(('sin lista', k, t[:200]))
        if k.startswith('oni.'): t = t.replace('\n\n', '\n\n' + AV + '\n', 1)
        if '\n\n' not in e: t = t.replace('\n\n', '\n')
    elif k.startswith('gibbering-mouther.') and '\n' in e: t = fr(re.sub(r'\s*\b(1–4|5–6|7–8)\. ', r'§- \1 : ', t)).replace('§', '\n\n', 1).replace('§', '\n')
    elif k.startswith('rust-monster.reactions'): t = fr(t).replace('à Antennes', 'à **Antennes**')
    elif '\n' in e or '*' in e: rep.append(('forma', k, e[:300], t[:400])); t = fr(t)
    else: t = fr(t)
    out[k[:-4] + 'desc'] = t
# Restos de composición: punto suelto del nombre, espacios que faltan
for k, v in out.items():
    v = re.sub(r'^[.\s]+', '', v); v = re.sub(r'([a-zé])\.(Échec|Touché)', r'\1. \2', v); v = re.sub(r'(\d) ([+-])(\d\))', r'\1 \2 \3', v)
    v = re.sub(r'([^\W_\d]+)- ([^\W_\d]+)', glue, v)
    out[k] = re.sub(r'([a-zé)]),([a-zé])', r'\1, \2', v)
# Erratas del PDF y reglas que dicen otra cosa que el inglés, comprobadas una por una
FIX = [
 ('sphinx-of-valor.actions.2.desc', '90 m', '150 m'),
 ('chain-devil.reactions.0.desc', "jusqu'à la fin de son tour suivant", "jusqu'à la fin de son tour"),
 ('cloaker.bonus_actions.1.desc', 'démarre son tour sous', 'démarre ou termine son tour sous'),
 ('cultist-fanatic.bonus_actions.0.name', 'spirituelle 2/jour)', 'spirituelle (2/jour)'),
 ('giant-ape.actions.0.desc', 'une Sphère de 1,50 m centrée', 'une Sphère de 1,50 m de rayon centrée'),
 ('giant-goat.actions.0.desc', 'le chèvre', 'la chèvre'),
 ('giant-scorpion.actions.1.desc', 'deux de Pince', 'deux de Griffe'),
 ('guardian-naga.actions.1.desc', "remplacer l'une de ces attaques", "remplacer n'importe laquelle de ces attaques"),
 ('kraken.actions.0.desc', "en un espace inoccupé qui n'est", "en un espace qui n'est"),
 ('lemure.special_abilities.0.desc', 'du sortbénédiction', 'du sort bénédiction'),
 ('marilith.reactions.0.desc', "touchée par jet d'attaque", "touchée par un jet d'attaque"),
 ('mummy.actions.0.desc', 'le momie', 'la momie'), ('mummy-lord.actions.1.desc', 'le momie', 'la momie'),
 ('mummy-lord.actions.4.desc', 'le Sagesse', 'la Sagesse'),
 ('otyugh.actions.0.desc', 'de le cible', 'de la cible'),
 ('remorhaz.bonus_actions.0.desc', 'dans un espace situé dans un rayon de 1,50 m et', 'dans un espace situé dans un rayon de 1,50 m de lui et'),
 ('shield-guardian.special_abilities.0.desc', "l'Artificiel ayant", 'le garde ayant'),
 ('swarm-of-crawling-claws.actions.0.name', 'Nuée de sénestres', 'Nuée de mains agrippeuses'),
 ('swarm-of-insects.special_abilities.0.desc', 'peut peut', 'peut'),
 ('tarrasque.special_abilities.0.desc', 'Si La', 'Si la'),
 ('werewolf.actions.0.desc', ': La cible', ': la cible'),
 ('young-bronze-dragon.actions.3.desc', 'repoussée du dragon sur 12 m', "repoussée du dragon sur un maximum de 12 m"),
 ('adult-bronze-dragon.actions.4.desc', 'illusion mineure, ', ''), ('ancient-bronze-dragon.actions.4.desc', 'illusion mineure, ', ''),
 ('harpy.actions.1.desc', "mais si elle doit traverser un terrain dangereux (comme une fosse de lave), elle peut réitérer le JS, même chose chaque fois", "mais avant de traverser un terrain dangereux (comme de la lave ou une fosse), elle réitère le JS, de même que chaque fois"),
 ('black-pudding.actions.0.desc', 'un malus cumulatif de', 'un malus de'), ('gray-ooze.actions.0.desc', 'un malus cumulatif de', 'un malus de'),
]
FIX += [(k + '.desc', 'ne peut pas être métamorphosé', 'ne peut pas se métamorphoser') for k in ('clay-golem.special_abilities.2', 'flesh-golem.special_abilities.2', 'iron-golem.special_abilities.1', 'stone-golem.special_abilities.0')]
FIX += [(k + '.desc', a, 'sans composantes de sort') for k, a in (('imp.actions.0', 'sans composante matérielle'), ('quasit.actions.0', 'sans composante matérielle'), ('sprite.actions.2', 'sans composante matérielle'), ('cloaker.bonus_actions.1', 'sans composantes matérielles'))]
for k, a, b in FIX:
    x = out[k].replace('\u00a0', ' '); 
    if a not in x: print('NO ESTÁ', k, a, '|', x[:300]); continue
    i = x.index(a); out[k] = out[k][:i] + b + out[k][i + len(a):]
json.dump([(k, a, b) for k, a, b in FIX], open(W + '/FR.mon-fix.json', 'w'), ensure_ascii=False)
json.dump({k: out[k] for k in EN if k in out}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=2)
miss = [k for k in EN if k not in out and not k.endswith('.summary')]
print(len(out), 'textos; faltan', len(miss), [k for k in miss if not re.match(r'^[^.]+\.desc$', k)])
for r in rep: print(r)
