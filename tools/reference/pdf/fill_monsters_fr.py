# Arma data/fr/monsters.json con el texto del PDF, siguiendo la forma (viñetas y énfasis) del inglés del repositorio.
#   python fill_monsters_fr.py <salida.json>
import json, os, re, sys
W = os.environ.get('SRD_WORK', '.')
A = {m['name']: m for m in json.load(open(f'{W}/EN.monsters.json'))}; B = {m['name']: m for m in json.load(open(f'{W}/FR.monsters.json'))}
al = json.load(open(f'{W}/FR.mon-align.json')); EN = json.load(open('data/en/monsters.json'))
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
# Erratas del PDF
out['sphinx-of-valor.actions.2.desc'] = out['sphinx-of-valor.actions.2.desc'].replace('90 m', '150 m')  # el tercer rugido: 500 pies en inglés
json.dump({k: out[k] for k in EN if k in out}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=2)
miss = [k for k in EN if k not in out and not k.endswith('.summary')]
print(len(out), 'textos; faltan', len(miss), [k for k in miss if not re.match(r'^[^.]+\.desc$', k)])
for r in rep: print(r)
