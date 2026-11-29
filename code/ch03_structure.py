# 金属の網の構造：位置（体心立方）と、腕のつながり（どの隣と頂点を共有するか）を整数で数える
A3 = [(3, 3, 3), (3, -3, -3), (-3, 3, -3), (-3, -3, 3)]
N = 6
atoms = [(i, j, k) for i in range(N) for j in range(N) for k in range(N) if i % 2 == j % 2 == k % 2]
pos = {n: (6*n[0], 6*n[1], 6*n[2]) for n in atoms}
def tips(n):
    s = 1 if n[0] % 2 == 0 else -1
    p = pos[n]
    return {(p[0]+s*a[0], p[1]+s*a[1], p[2]+s*a[2]) for a in A3}
T = {n: tips(n) for n in atoms}
def d2(a, b): return sum((x-y)*(x-y) for x, y in zip(a, b))
# 最も近い隣（距離² 108）と、そのうち頂点を共有する組
near = []; bonded = []
for a in range(len(atoms)):
    for b in range(a+1, len(atoms)):
        u, v = atoms[a], atoms[b]
        if d2(pos[u], pos[v]) == 108:
            near.append((u, v))
            if T[u] & T[v]: bonded.append((u, v))
print(f"原子 {len(atoms)}、最も近い隣の組（距離² 108）{len(near)}、そのうち頂点を共有してつながる組 {len(bonded)}")
# 中の原子の隣の数
inner = [n for n in atoms if all(1 <= x <= N-2 for x in n)]
c = inner[0]
nn = [v for u, v in near if u == c] + [u for u, v in near if v == c]
nb = [v for u, v in bonded if u == c] + [u for u, v in bonded if v == c]
print(f"中の原子 {c}：最も近い隣 {len(nn)}、腕でつながる隣 {len(nb)}")
# つながりの成分
adj = {n: set() for n in atoms}
for u, v in bonded: adj[u].add(v); adj[v].add(u)
seen = set(); comps = []
for n in atoms:
    if n in seen: continue
    st = [n]; comp = []
    seen.add(n)
    while st:
        x = st.pop(); comp.append(x)
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    comps.append(comp)
big = sorted(comps, key=len, reverse=True)
print(f"つながりの成分 {len(comps)}、大きいもの {[len(c) for c in big[:4]]}")
# 成分の判別：番地 n を 2 で割った和の偶奇（偶数の番地なら (i+j+k)/2 、奇数なら (i+j+k-3)/2）
def label(n):
    if n[0] % 2 == 0: return ((n[0] + n[1] + n[2]) // 2) % 2
    return ((n[0] + n[1] + n[2] - 3) // 2) % 2
lab_ok = all(len({label(x) for x in comp}) == 1 for comp in comps)
print(f"各成分の中で、ラベル（番地の半分の和の偶奇）が一つにそろう：{lab_ok}")
# 二つの網どうしは接するか（頂点の共有）
net0 = [n for n in atoms if label(n) == 0]; net1 = [n for n in atoms if label(n) == 1]
touch = sum(1 for u in net0 for v in net1 if T[u] & T[v])
print(f"網 0：原子 {len(net0)}、網 1：原子 {len(net1)}、二つの網の間で頂点を共有する組 {touch}")
# 一つの網の偶数側の原子が面心立方の位置にあるか：偶数の番地 2m で m の和が偶数
ev = [n for n in net0 if n[0] % 2 == 0]
fcc = all(((n[0]//2 + n[1]//2 + n[2]//2) % 2) == 0 for n in ev)
print(f"網 0 の偶数側の原子は、番地の半分 m の和が偶数（面心立方の位置）：{fcc}")
