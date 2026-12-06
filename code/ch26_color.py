# ch26_color.py  第26章 色の力 ── 量子色力学を正十六胞体で読む
# 整数だけで数える。頂点は (軸, 符号)。軸 0 はレプトン、軸 1〜3 は色 r,g,b。
# 符号 +1 は u（レプトンなら ν）、−1 は d（レプトンなら e）。
# 電荷は (3s + c)/2（c はレプトン −3、色 +1）。単位は素電荷の 1/3。
from itertools import combinations, permutations, product

AX = [0, 1, 2, 3]
COL = [1, 2, 3]
V = [(a, s) for a in AX for s in (1, -1)]
cval = {0: -3, 1: 1, 2: 1, 3: 1}

def q(v):
    a, s = v
    t = 3 * s + cval[a]
    assert t % 2 == 0
    return t // 2

def adj(v, w):          # 正十六胞体の辺：軸が違えば結ばれる
    return v[0] != w[0]

def is_triangle(vs):    # 3 点が相異なり、どの 2 点も辺で結ばれる
    if len(set(vs)) != 3:
        return False
    return all(adj(x, y) for x, y in combinations(vs, 2))

def face_of(signs):     # signs = (s1, s2, s3) → 色の軸 1〜3 の頂点
    return tuple((COL[k], signs[k]) for k in range(3))

BARYON = [face_of(sg) for sg in product((1, -1), repeat=3)]
BSET = {frozenset(f) for f in BARYON}
NAME = {3: 'Δ⁺⁺(uuu)', 2: '陽子型(uud)', 1: '中性子型(udd)', 0: 'Δ⁻(ddd)'}
def nu(f):
    return sum(1 for v in f if v[1] > 0)
def charge(vs):
    return sum(q(v) for v in vs)
def lab(f):
    return ''.join(('u' if s > 0 else 'd') + 'rgb'[a - 1] for a, s in sorted(f))

out = []
def p(*a):
    out.append(' '.join(str(x) for x in a))

p('== 準備 ==')
p('頂点', len(V), '辺', sum(1 for x, y in combinations(V, 2) if adj(x, y)),
  '三角形', sum(1 for t in combinations(V, 3) if is_triangle(t)),
  'バリオンの面', len(BARYON))

# ---------- G1 ----------
def exchange(f, i, j):  # 色 i と色 j のクオークが色を入れ替える（符号は保つ）
    d = dict(f)
    d[i], d[j] = d[j], d[i]
    return tuple(sorted(d.items()))

p('\n== G1 交換しても面は面のまま ==')
n = ok = qok = 0
for f in BARYON:
    for i, j in combinations(COL, 2):
        g = exchange(f, i, j)
        n += 1
        if frozenset(g) in BSET:
            ok += 1
        if charge(g) == charge(f):
            qok += 1
p('交換', n, 'バリオンの面に着く', ok, '電荷が保たれる', qok)
G1 = (n == 24 and ok == 24 and qok == 24)

# 負の対照：一つだけが色を移す（同じ符号のまま i→j）
m = tri = 0
for f in BARYON:
    d = dict(f)
    for i in COL:
        for j in COL:
            if i == j:
                continue
            vs = [(a, s) for a, s in f if a != i] + [(j, d[i])]
            m += 1
            if is_triangle(vs):
                tri += 1
p('対照：一つだけ移る', m, '三角形に着く', tri)
G1c = (m == 48 and tri == 0)
p('G1', 'OK' if G1 else 'NG', '/ 対照', 'OK' if G1c else 'NG')

# ---------- G2 ----------
def components(nodes, links):
    par = {x: x for x in nodes}
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for a, b in links:
        par[find(a)] = find(b)
    comp = {}
    for x in nodes:
        comp.setdefault(find(x), []).append(x)
    return sorted(comp.values(), key=lambda c: (-max(nu(x) for x in c), len(c)))

nodes = [tuple(sorted(f)) for f in BARYON]
links = []
for f in nodes:
    for i, j in combinations(COL, 2):
        g = exchange(f, i, j)
        if g != f:
            links.append((f, g))
comps = components(nodes, links)
p('\n== G2 交換でつながる面 ==')
for c in comps:
    us = {nu(x) for x in c}
    p('成分の大きさ', len(c), NAME[nu(c[0])], '電荷', sorted({charge(x) for x in c}),
      'u の数', sorted(us), '面', ' '.join(lab(x) for x in c))
sizes = [len(c) for c in comps]
one_step = all(any((a, b) in links or (b, a) in links for _ in [0])
               for c in comps for a, b in combinations(c, 2))
p('成分の大きさの並び', sizes, '成分の中はどの 2 面も一回の交換で移る', one_step)
G2 = (sizes == [1, 3, 3, 1]) and all(len({nu(x) for x in c}) == 1 for c in comps)

# 層をまたぐもの：一つのクオークが対蹠へ（W、電荷の差 ±3）
wl = set()
for f in nodes:
    for a in COL:
        g = tuple(sorted((x, -s if x == a else s) for x, s in f))
        wl.add((nu(f), nu(g)))
p('W（一つが対蹠へ）でつながる層 (u の数)', sorted(wl))

# 負の対照：符号の違う色の辺も交換に許す
links2 = list(links)
for f in nodes:
    d = dict(f)
    for i, j in combinations(COL, 2):
        e = dict(d)
        e[j], e[i] = -d[i], -d[j]
        links2.append((f, tuple(sorted(e.items()))))
comps2 = components(nodes, links2)
p('対照：符号の違う辺も許す 成分の大きさ', [len(c) for c in comps2])
G2c = (len(comps2) == 1)
p('G2', 'OK' if G2 else 'NG', '/ 対照', 'OK' if G2c else 'NG')

# 8 面を符号の組 (s1,s2,s3) として立方体の頂点に置いたときの形（数えるだけ）
def sv(f):
    return tuple(s for a, s in sorted(f))
def ham(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)
for c in comps2:
    pts = [sv(x) for x in c]
    p('4 点の組', ' '.join(lab(x) for x in c), 'u の数', sorted(nu(x) for x in c),
      '2 点の違う符号の数', sorted({ham(x, y) for x, y in combinations(pts, 2)}))
p('交換の三角形（陽子型）の 3 点の違う符号の数',
  sorted({ham(sv(x), sv(y)) for c in comps if len(c) == 3 and nu(c[0]) == 2 for x, y in combinations(c, 2)}))
p('W の移り（一つが対蹠へ）の違う符号の数',
  sorted({ham(sv(f), tuple(-s if k == a else s for k, s in enumerate(sv(f)))) for f in nodes for a in range(3)}))

# ---------- G3 ----------
P = [tuple(sorted(f)) for f in BARYON if nu(f) == 2]
N = [tuple(sorted(f)) for f in BARYON if nu(f) == 1]
def shared(a, b):
    return len(set(a) & set(b))
PN = [(a, b) for a in P for b in N if shared(a, b) == 2]
p('\n== G3 色を回しても重陽子は崩れない ==')
p('辺を共有する pn', len(PN), ' pp', sum(1 for a, b in combinations(P, 2) if shared(a, b) == 2),
  ' nn', sum(1 for a, b in combinations(N, 2) if shared(a, b) == 2))

def perm_face(f, sg):   # 色の並べ替え sg（1..3 → 1..3）
    return tuple(sorted((sg[a], s) for a, s in f))
SG = [dict(zip(COL, pm)) for pm in permutations(COL)]
keep = 0
orbit = set()
start = PN[0]
for a, b in PN:
    for sg in SG:
        a2, b2 = perm_face(a, sg), perm_face(b, sg)
        if shared(a2, b2) == 2:
            keep += 1
for sg in SG:
    orbit.add((perm_face(start[0], sg), perm_face(start[1], sg)))
p('同時に回す', len(PN) * len(SG), '共有が保たれる', keep, '一つの組から回して届く組', len(orbit))
G3 = (keep == 36 and len(orbit) == 6 and orbit == set(PN))

# 負の対照：陽子だけに交換をかける
tot = kept = nt = ntk = 0
for a, b in PN:
    for i, j in combinations(COL, 2):
        a2 = exchange(a, i, j)
        tot += 1
        k = shared(a2, b) == 2
        kept += k
        if a2 != a:
            nt += 1
            ntk += k
p('対照：陽子だけ交換', tot, '共有が保たれる', kept, '（うち面が変わる交換', nt, '→ 保たれる', str(ntk) + '）')
G3c = (kept < tot)
p('G3', 'OK' if G3 else 'NG', '/ 対照', 'OK' if G3c else 'NG')

p('\n== 判定 ==')
p('G1', 'OK' if G1 and G1c else 'NG', ' G2', 'OK' if G2 and G2c else 'NG', ' G3', 'OK' if G3 and G3c else 'NG')
print('\n'.join(out))
open('ch26_out.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
