# 金属の網で、電子の席（二つの原子の頂点が出会う点）がどんな格子に乗るかを整数で調べる
A3 = [(3, 3, 3), (3, -3, -3), (-3, 3, -3), (-3, -3, 3)]
N = 8
atoms = [(i, j, k) for i in range(N) for j in range(N) for k in range(N) if i % 2 == j % 2 == k % 2]
cnt = {}
for n in atoms:
    s = 1 if n[0] % 2 == 0 else -1
    for a in A3:
        t = (6*n[0] + s*a[0], 6*n[1] + s*a[1], 6*n[2] + s*a[2])
        cnt[t] = cnt.get(t, 0) + 1
seats = {t for t, m in cnt.items() if m == 2}
# 中ほどの範囲だけを見る（端の欠けを避ける）
lo, hi = 12, 6*(N-1) - 12
inner = {t for t in seats if all(lo <= x <= hi for x in t)}
print(f"席の数（中ほど）{len(inner)}")
# 座標を 3 で割った余り・6 で割った余り
print("座標はすべて 3 の奇数倍（6 で割って 3 余る）：", all(x % 6 == 3 for t in inner for x in t))
# 候補：一辺 6 の立方格子 (3+6a, 3+6b, 3+6c) のうち、どれだけが席か
cand = {(x, y, z) for x in range(lo, hi+1) for y in range(lo, hi+1) for z in range(lo, hi+1) if x % 6 == 3 and y % 6 == 3 and z % 6 == 3}
print(f"一辺 6 の立方格子の点 {len(cand)}、そのうち席 {len(cand & inner)}")
# 席どうしの最も近い距離² と、その向き
pts = sorted(inner)
from itertools import combinations
dmin = min(sum((a-b)**2 for a, b in zip(p, q)) for p, q in combinations(pts[:300], 2))
print(f"席どうしの最も近い距離² {dmin}")
c = min(inner, key=lambda t: sum((x - (lo+hi)//2)**2 for x in t))
nb = sorted((q[0]-c[0], q[1]-c[1], q[2]-c[2]) for q in inner if sum((a-b)**2 for a, b in zip(q, c)) == dmin)
print(f"中の席 {c} の最も近い席の向き（{len(nb)} 本）：{nb}")
# 立方格子か：最も近い向きが ±軸方向の 6 本か
axis = all(sum(1 for x in v if x != 0) == 1 for v in nb) and len(nb) == 6
print(f"最も近い席が軸方向の 6 本（単純立方格子）：{axis}、その一辺：{int(dmin**0.5) if axis else None}")
# 席の集合が、一辺 L の単純立方格子そのものか（どの軸方向にも L 進んだ先が席）
if axis:
    L = int(dmin**0.5)
    closed = all(((t[0]+L, t[1], t[2]) in seats) and ((t[0], t[1]+L, t[2]) in seats) and ((t[0], t[1], t[2]+L) in seats) for t in inner if all(x + L <= hi for x in t))
    print(f"一辺 {L} の単純立方格子として閉じる：{closed}")

print()
print("電子の渡り歩き：席から、同じギャスケットの別の頂点（辺でつながる席）へ移る")
owners = {}
for n in atoms:
    s = 1 if n[0] % 2 == 0 else -1
    T = [(6*n[0] + s*a[0], 6*n[1] + s*a[1], 6*n[2] + s*a[2]) for a in A3]
    for t in T:
        owners.setdefault(t, []).append(T)
def hops(t):
    out = set()
    for T in owners.get(t, []):
        for q in T:
            if q != t and q in seats: out.add((q[0]-t[0], q[1]-t[1], q[2]-t[2]))
    return out
H = hops(c)
print(f"中の席 {c} から移れる向き（{len(H)} 本）：{sorted(H)}")
e = [(0, 6, 6), (6, 0, 6), (6, 6, 0)]
three_axes = H == {v for b in e for v in (b, tuple(-x for x in b))}
print(f"移れる向きは ±e1, ±e2, ±e3（e1=(0,6,6), e2=(6,0,6), e3=(6,6,0)）の 6 本：{three_axes}")
# どの中の席でも同じか
same = all(hops(t) == H for t in inner if len(hops(t)) == 6)
print(f"中の席はどれも同じ 6 本：{same}")
# 小さな立方体（e1, e2, e3 で張る 8 点）がすべて席か
def cube_ok(t):
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1):
                p = tuple(t[x] + i*e[0][x] + j*e[1][x] + k*e[2][x] for x in range(3))
                if p not in seats: return False
    return True
print(f"中の席から e1・e2・e3 で張った 8 点がすべて席（立方体の角になる）：{cube_ok(c)}")
d = lambda a, b: a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
print(f"e1·e1＝{d(e[0], e[0])}、e1·e2＝{d(e[0], e[1])}（同じ長さで、軸どうしの組は (36, 72)）")
print(f"ギャスケットが嵌る立方体：一辺 6、一辺の 2 乗 36。電子の格子の一辺の 2 乗 {d(e[0], e[0])}＝36×{d(e[0], e[0]) // 36}")

print()
# 席は、一辺 6 の立方格子 (3+6a, 3+6b, 3+6c) のうち a+b+c が偶数の点（正四面体 A の角）とちょうど一致するか
def idx(t): return tuple((x - 3) // 6 for x in t)
evenA = {p for p in cand if sum(idx(p)) % 2 == 0}
print(f"中ほどの範囲で、席 {len(inner)}、a+b+c が偶数の点 {len(evenA)}、一致：{inner == evenA}")
# 一辺 12 の立方体 1 個あたり：原子・席・一辺 6 の立方体の数
L = 12
atoms_in = sum(1 for n in atoms if all(0 <= 6*x < L for x in n))
seats_in = sum(1 for t in seats if all(0 <= x < L for x in t))
print(f"一辺 12 の立方体 1 個あたり：原子 {atoms_in}、席 {seats_in}、一辺 6 の立方体 {(L//6)**3}（そのうちギャスケットが嵌る立方体 {atoms_in}）")
