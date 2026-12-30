# Extrae las criaturas del SRD 5.2.1 oficial (PDF): ficha y entradas (nombre + texto) por sección.
#   python monsters.py EN   ->  $SRD_WORK/EN.monsters.json
import json, os, re, sys
from collections import Counter
import pymupdf
W = os.environ.get('SRD_WORK', '.'); L = sys.argv[1]
SECT = {
 'EN': {'Traits': 'special_abilities', 'Actions': 'actions', 'Bonus Actions': 'bonus_actions', 'Reactions': 'reactions', 'Legendary Actions': 'legendary_actions'},
 'FR': {'Traits': 'special_abilities', 'Actions': 'actions', 'Actions Bonus': 'bonus_actions', 'Réactions': 'reactions', 'Actions Légendaires': 'legendary_actions'},
}[L]
d = pymupdf.open(f'{W}/{L}_x.pdf')
txt = lambda sp: ''.join(s[2] for s in sp)
def lines(pg):
    out = []
    for bl in pg.get_text('dict')['blocks']:
        for l in bl.get('lines', []):
            sp = [(s['font'].split('+')[-1], round(s['size'], 1), s['text'], s['origin'][1]) for s in l['spans'] if s['text']]
            if not txt(sp).strip(): continue
            y = max(sp, key=lambda s: s[1])[3]
            if y > 745: continue
            x = l['bbox'][0]; out.append((0 if x < 300 else 1, y, x, sp))
    out.sort(key=lambda r: (r[0], round(r[1]), r[2])); return out
pages = [lines(p) for p in d]
vocab = Counter(w.lower() for pg in pages for r in pg for w in re.findall(r"[\w’'-]+", txt(r[3]).rstrip()) if not w.endswith('-'))
def join(a, b):
    if a.endswith('\xad'): return a[:-1] + b.lstrip()
    a2, b2 = a.rstrip(), b.lstrip()
    m, n = re.search(r"([\w’']+(?:-[\w’']+)*)[-‑]$", a2), re.match(r"[\w’'-]+", b2)
    if m and n and (a2 == a or vocab[(m[1] + n[0]).lower()]):
        u, h = (m[1] + n[0]).lower(), (m[1] + '-' + n[0]).lower()
        return a2[:-1] + ('-' if vocab[h] > vocab[u] else '') + b2
    if a2.endswith('—'): return a2 + b2
    return a2 + ' ' + b2
mons = []; cur = None; ent = None; sec = None
start = next(i for i, p in enumerate(pages) if any(r[3][0][1] > 20 and re.match(r'Monsters A|Monstres de A', txt(r[3])) for r in p) and i > 200)
for pi in range(start, len(pages)):
    for col, y, x, sp in pages[pi]:
        f, s = sp[0][0], sp[0][1]; t = txt(sp).strip()
        if s > 16: ent = None; continue
        if 'GillSans-SemiBold' in f and 14 < s < 16:
            if cur and not cur['head'] and not cur['e'] and cur['y'][0] == (pi, col): cur['name'] += ' ' + t
            else: cur = {'name': t, 'page': pi + 1, 'y': [(pi, col)], 'head': [], 'e': []}; mons.append(cur)
            sec = ent = None; continue
        if cur is None: continue
        if f == 'GillSans' and abs(s - 12) < .3:
            sec = SECT.get(t); ent = None
            if sec is None: print('SECCIÓN', cur['name'], t, file=sys.stderr)
            continue
        if sec is None: cur['head'].append(t); continue
        base = min((r[2] for r in pages[pi] if r[0] == col and r[3][0][1] == 9.5), default=x)
        # nombre de la entrada: el tramo inicial en negrita cursiva (puede seguir en el renglón siguiente)
        k = 0
        while k < len(sp) and ('BoldItalic' in sp[k][0] or (not sp[k][2].strip() and k + 1 < len(sp) and 'BoldItalic' in sp[k + 1][0])): k += 1
        nm = txt(sp[:k]); rest = sp[k:]
        body = ''.join(f'_{q[2].strip()}_ ' if 'Italic' in q[0] and q[2].strip() else q[2] for q in rest)
        if k:
            if ent and not ent['p'] and not ent['name'].rstrip().endswith('.'): ent['name'] = join(ent['name'], nm)
            else: ent = {'s': sec, 'name': nm, 'p': []}; cur['e'].append(ent)
            if body.strip(): ent['p'].append(body)
            continue
        if ent is None:
            cur.setdefault('intro', []).append(t); continue
        if s < 9.3: cur.setdefault('raro', []).append(t); continue
        if not ent['p']: ent['p'].append(body)
        elif x - base > 4.5 and x - base < 12 and not ent['p'][-1].endswith('\xad'): ent['p'].append(body)
        else: ent['p'][-1] = join(ent['p'][-1], body)
def clean(s):
    s = re.sub(r'_\s+_', ' ', s).replace('\xad', '').replace('\xa0', ' ').replace('\t', ' ')
    s = re.sub(r'[ \u2009\u202f]+', ' ', s); s = re.sub(r"([^\W_]+)-[ _]+([^\W_]+)", lambda m: m[1] + m[2] if vocab[(m[1] + m[2]).lower()] else m[0], s)
    return re.sub(r' ([,.)])', r'\1', s).strip()
for m in mons:
    del m['y']
    for e in m['e']:
        e['name'] = clean(e['name']).rstrip('.').strip(); e['p'] = [clean(p) for p in e['p'] if clean(p)]
json.dump(mons, open(f'{W}/{L}.monsters.json', 'w'), ensure_ascii=False, indent=1)
print(L, len(mons), 'criaturas', Counter(e['s'] for m in mons for e in m['e']), 'raros', [(m['name'], m['raro'][:2]) for m in mons if m.get('raro')][:8], file=sys.stderr)
