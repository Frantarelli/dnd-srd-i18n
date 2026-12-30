# Empareja las criaturas de dos PDF por su ficha (números), y sus entradas por números, largo y nombres ya aprendidos.
#   python align_monsters.py FR   ->  $SRD_WORK/FR.mon-align.json
import json, os, re, sys
from collections import Counter, defaultdict
import numpy as np
from scipy.optimize import linear_sum_assignment as lsa
W = os.environ.get('SRD_WORK', '.'); L = sys.argv[1]
A = json.load(open(f'{W}/EN.monsters.json')); B = json.load(open(f'{W}/{L}.monsters.json'))
def nums(s, en):
    s = s.replace('−', '-').replace('–', '-').replace(' ', ' '); s = re.sub(r'(\d)[  \u202f](\d{3})\b', r'\1\2', s); s = re.sub(r'(\d),(\d{3})\b', r'\1\2', s) if en else s
    if en:
        s = re.sub(r'(\d+)[- ](?:feet|foot|ft)', lambda m: f'{int(m[1])*.3:g}m', s); s = re.sub(r'(\d+) miles?', lambda m: f'{int(m[1])*1.5:g}km', s)
    else:
        s = re.sub(r'(\d+),(\d+)', lambda m: f'{float(m[1]+"."+m[2]):g}', s); s = re.sub(r'(\d) (k?m)\b', r'\1\2', s)
    return Counter(re.findall(r'\d+d\d+|[+-]?\d+(?:\.\d+)?(?:k?m)?', s))
def sim(a, b):
    t = sum((a | b).values()); return sum((a & b).values()) / t if t else 1
head = lambda m, en: nums(' '.join(re.sub(r'\t', ' ', h) for h in m['head']), en)
HA, HB = [head(m, 1) for m in A], [head(m, 0) for m in B]
sec = lambda m: Counter(e['s'] for e in m['e'])
S = np.array([[sim(a, b) - .15 * sum(((sec(x) - sec(y)) + (sec(y) - sec(x))).values()) for b, y in zip(HB, B)] for a, x in zip(HA, A)])
E = lambda e, en: nums(e['name'] + ' ' + ' '.join(e['p']), en)
def deep(i, j):  # con las entradas, para desempatar fichas gemelas
    return sim(sum((E(e, 1) for e in A[i]['e']), Counter()), sum((E(e, 0) for e in B[j]['e']), Counter()))
for i in range(len(A)):
    for j in np.argsort(-S[i])[:6]: S[i, j] += .5 * deep(i, j)
r, c = lsa(-S); pairs = []
for i, j in zip(r, c):
    o = np.sort(np.delete(S[i], j))[-1]; pairs.append((i, j, round(float(S[i, j]), 2), round(float(S[i, j] - o), 2)))
lex = defaultdict(Counter); base = lambda n: re.sub(r'\s*\(.*', '', n).strip().lower()
for turn in range(4):
    out = []
    for i, j, s, gap in pairs:
        for q in ('special_abilities', 'actions', 'bonus_actions', 'reactions', 'legendary_actions'):
            a = [k for k, e in enumerate(A[i]['e']) if e['s'] == q]; b = [k for k, e in enumerate(B[j]['e']) if e['s'] == q]
            if not a or not b: continue
            M = np.zeros((len(a), len(b)))
            for x, ka in enumerate(a):
                for y, kb in enumerate(b):
                    ea, eb = A[i]['e'][ka], B[j]['e'][kb]; la, lb = sum(map(len, ea['p'])) + 1, sum(map(len, eb['p'])) * .87 + 1
                    l = lex[base(ea['name'])]; v = l[base(eb['name'])] / max(1, sum(l.values()))
                    M[x, y] = sim(E(ea, 1), E(eb, 0)) + .5 * min(la, lb) / max(la, lb) + (1.5 * v if turn else 0)
            rr, cc = lsa(-M)
            for x, y in zip(rr, cc):
                g = M[x, y] - max([M[x, z] for z in range(len(b)) if z != y], default=0) if len(b) > 1 else 9
                out.append((i, j, a[x], b[y], round(float(M[x, y]), 2), round(float(g), 2)))
    lex = defaultdict(Counter)
    for i, j, ka, kb, s, g in out: lex[base(A[i]['e'][ka]['name'])][base(B[j]['e'][kb]['name'])] += max(.1, min(g, 1))
json.dump({'mons': [(A[i]['name'], B[j]['name'], s, g) for i, j, s, g in pairs], 'ent': [(A[i]['name'], ka, B[j]['name'], kb, s, g) for i, j, ka, kb, s, g in out]}, open(f'{W}/{L}.mon-align.json', 'w'), ensure_ascii=False)
print(len(pairs), 'criaturas;', len(out), 'entradas')
print('fichas flojas:', [(A[i]['name'], B[j]['name'], s, g) for i, j, s, g in pairs if s < 1.35 or g < .1])
print('entradas flojas:', sum(1 for o in out if o[5] < .25))
for k, v in lex.items():
    if len(v) > 1: print(' ', k, dict((a, round(b, 1)) for a, b in v.most_common(4)))
