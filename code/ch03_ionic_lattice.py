# イオン結合を立方格子に載せる：一辺 12 の立方体（座標 2 倍）一つずつにイオンのギャスケットを嵌め、
# 番地の偶奇で Na と Cl を交互に置く（向きはすべて A）。接点と電子の席を整数で数える
def half(v):
    neg = v < 0; v = abs(v); h = 0
    while h + h < v: h += 1
    assert h + h == v
    return -h if neg else h
def mid(p, q): return tuple(half(p[k] + q[k]) for k in range(3))
def gasket_pts(V, d):
    if d == 0: return set(V)
    out = set()
    for i in range(4): out |= gasket_pts([mid(V[i], V[j]) for j in range(4)], d - 1)
    return out
A = [(6, 6, 6), (6, -6, -6), (-6, 6, -6), (-6, -6, 6)]       # 一辺 12 の立方体 (±6) の一つおきの角
N = 4
ions = {}
for i in range(N):
    for j in range(N):
        for k in range(N):
            c = (12*i, 12*j, 12*k)
            ions[(i, j, k)] = ("Na" if (i + j + k) % 2 == 0 else "Cl", c)
G = {n: gasket_pts([tuple(c[x] + a[x] for x in range(3)) for a in A], 1) for n, (_, c) in ions.items()}
keys = list(ions)
shared = sum(1 for a in range(len(keys)) for b in range(a + 1, len(keys)) if G[keys[a]] & G[keys[b]])
print("(a) すべての立方体に詰める（面を共有）")
print(f"  イオン {len(ions)}（Na {sum(1 for v in ions.values() if v[0]=='Na')}、Cl {sum(1 for v in ions.values() if v[0]=='Cl')}）、隣り合う立方体は面を共有")
print(f"  ギャスケットどうしが点を共有する組：{shared}（異符号の隣とは共有する面の中心、同符号の斜め隣とは角で接する）")
c = (1, 1, 1)
nb = [(c[0]+d[0], c[1]+d[1], c[2]+d[2]) for d in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]]
print(f"  中のイオン {c}（{ions[c][0]}）の面で接する隣 6 つ：{[ions[n][0] for n in nb]}")
# 立方体の角（席）の種類：その角を持つ立方体ごとに、A の角か B の角か
corners = {}
for n, (kind, cc) in ions.items():
    for sx in (-6, 6):
        for sy in (-6, 6):
            for sz in (-6, 6):
                p = (cc[0]+sx, cc[1]+sy, cc[2]+sz)
                isA = (sx * sy * sz) > 0
                corners.setdefault(p, []).append((kind, isA))
inner = {p: v for p, v in corners.items() if len(v) == 8}
types = {}
for p, v in inner.items():
    na = {a for k, a in v if k == "Na"}; cl = {a for k, a in v if k == "Cl"}
    t = ("Na の A・Cl の B" if na == {True} and cl == {False} else
         "Na の B・Cl の A" if na == {False} and cl == {True} else "混ざる")
    types[t] = types.get(t, 0) + 1
print(f"  8 つの立方体に囲まれた角 {len(inner)}：{types}")
print("  → 接点ができるので、接点のないイオン結合には合わない")

print()
print("(b) 金属と同じ並び（番地が全部偶数・全部奇数、一辺 12 の立方体の中心 12n）で、向きを A・A にそろえる")
def place(cells, orient):
    G = {}
    for n in cells:
        c = (12*n[0], 12*n[1], 12*n[2]); s = orient(n)
        G[n] = gasket_pts([(c[0]+s*a[0], c[1]+s*a[1], c[2]+s*a[2]) for a in A], 1)
    ks = list(G)
    return sum(1 for a in range(len(ks)) for b in range(a+1, len(ks)) if G[ks[a]] & G[ks[b]])
bcc = [(i, j, k) for i in range(5) for j in range(5) for k in range(5) if i % 2 == j % 2 == k % 2]
print(f"  原子 {len(bcc)}。向き A・−A（金属）で点を共有する組 {place(bcc, lambda n: 1 if n[0]%2==0 else -1)}、向き A・A（イオン）で {place(bcc, lambda n: 1)}")
print("  隣（全部偶数と全部奇数）は 8 つ、すべて反対の側（偶数＝Na、奇数＝Cl）")

print()
print("(c) 一つおきの立方体（中心 24n、番地の偶奇で Na・Cl）に置く岩塩型")
rs = [(i, j, k) for i in range(4) for j in range(4) for k in range(4)]
def place2(cells):
    G = {}
    for n in cells:
        c = (24*n[0], 24*n[1], 24*n[2])
        G[n] = gasket_pts([(c[0]+a[0], c[1]+a[1], c[2]+a[2]) for a in A], 1)
    ks = list(G)
    return sum(1 for a in range(len(ks)) for b in range(a+1, len(ks)) if G[ks[a]] & G[ks[b]])
print(f"  イオン {len(rs)}、点を共有する組 {place2(rs)}、隣 6 つはすべて反対の側")
