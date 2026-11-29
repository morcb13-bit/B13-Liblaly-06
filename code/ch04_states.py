# 6冊目『物の形』第4章　物質の三態
# 整数と加算と比較だけで書く。
# (0) 再現：酸素（2 段）に水素（1 段）を 面・辺・点 で付ける置き場の数（その9：4・42・94）、
#     分け合う頂点の数、二つの水素の組の数と腕の角の種類（その9：組 6・765・4179、角 1・26・158）
# (1) 検定3：水素のギャスケットを一辺 2 の小さな立方体の番地で読む（a 自分の空いた小立方体／b 隣の小立方体／c またがる）
# (2) 検定4：体積の梯子（立方体・正四面体・ギャスケット・正八面体の穴）
from math import gcd

def half(v):
    neg = v < 0; v = abs(v); h = 0
    while h + h < v: h += 1
    assert h + h == v
    return -h if neg else h
def mid(p, q): return tuple(half(p[k] + q[k]) for k in range(3))
def cells(V, d):
    if d == 0: return [tuple(V)]
    out = []
    for i in range(4): out += cells([mid(V[i], V[j]) for j in range(4)], d - 1)
    return out
def pts(V, d): return {p for c in cells(V, d) for p in c}
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def dot(a, b): return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]

O = [(0, 0, 0), (4, 4, 0), (4, 0, 4), (0, 4, 4)]
O_pts = pts(O, 2)
O_cells = {frozenset(c) for c in cells(O, 2)}
OC = (2, 2, 2)
E = [(0, 0, 0), (2, 2, 0), (2, 0, 2), (0, 2, 2)]      # 偶の向き
D = [(2, 0, 0), (0, 2, 0), (0, 0, 2), (2, 2, 2)]      # 鏡の向き

def attach(H):
    Hc = {frozenset(c) for c in cells(H, 1)}
    if Hc & O_cells: return None                          # 酸素の升と重なる
    for skip in range(4):
        f = [H[i] for i in range(4) if i != skip]
        six = set(f) | {mid(f[0], f[1]), mid(f[1], f[2]), mid(f[0], f[2])}
        if six <= O_pts: return "面"
    for i in range(4):
        for j in range(i + 1, 4):
            if {H[i], H[j], mid(H[i], H[j])} <= O_pts: return "辺"
    if any(v in O_pts for v in H): return "点"
    return None

places = {"面": [], "辺": [], "点": []}
R = range(-4, 7)
for name, T in (("E", E), ("D", D)):
    for tx in R:
        for ty in R:
            for tz in R:
                if (tx + ty + tz) % 2: continue
                H = [add(v, (tx, ty, tz)) for v in T]
                k = attach(H)
                if k: places[k].append(H)

print("(0) 再現")
for k in ("面", "辺", "点"):
    sv = sorted({sum(1 for v in H if v in O_pts) for H in places[k]})
    print(f"  {k}：置き場 {len(places[k])}、分け合う頂点の数 {sv}")

def center(H): return tuple(half(half(H[0][i] + H[1][i] + H[2][i] + H[3][i])) for i in range(3))
def key(a, b):
    d = dot(a, b); n, m = d * d, dot(a, a) * dot(b, b); g = gcd(n, m)
    return ((d > 0) - (d < 0), n // g, m // g)
for k in ("面", "辺", "点"):
    L = places[k]; ks = set(); npair = 0
    for i in range(len(L)):
        ci = {frozenset(c) for c in cells(L[i], 1)}
        for j in range(i + 1, len(L)):
            cj = {frozenset(c) for c in cells(L[j], 1)}
            if ci & cj: continue                           # 二つの水素が同じ升を使う組は除く
            npair += 1
            ks.add(key(sub(center(L[i]), OC), sub(center(L[j]), OC)))
    print(f"  {k}：二つの水素の組 {npair}、腕の角の種類 {len(ks)}" + ("（余弦 −1/3 の一つ）" if ks == {(-1, 1, 9)} else ""))

# ---------------- (1) 検定3 ----------------
print()
print("(1) 検定3：一辺 2 の小さな立方体の番地で読む（大きな立方体は [0,4]³）")
def classify(H):
    lo = tuple(min(v[i] for v in H) for i in range(3)); hi = tuple(max(v[i] for v in H) for i in range(3))
    aligned = all(hi[i] - lo[i] == 2 and lo[i] % 2 == 0 for i in range(3))
    if not aligned: return "c"
    inside = all(0 <= lo[i] and hi[i] <= 4 for i in range(3))
    return "a" if inside else "b"
res = {}
for k in ("面", "辺", "点"):
    cnt = {"a": 0, "b": 0, "c": 0}
    for H in places[k]: cnt[classify(H)] += 1
    res[k] = cnt
    n = len(places[k])
    print(f"  {k}：a（自分の空いた小立方体）{cnt['a']}、b（隣の小立方体）{cnt['b']}、c（またがる）{cnt['c']}　／ {n}")
ok1 = res["面"]["a"] == len(places["面"])
ok2 = (res["辺"]["b"] + res["辺"]["c"] > 0) or (res["点"]["b"] + res["点"]["c"] > 0)
# 点のほうが a の割合が低いか（整数で：a点·n辺 < a辺·n点）
low = res["点"]["a"] * len(places["辺"]) < res["辺"]["a"] * len(places["点"])
print(f"  面はすべて a：{ok1}　辺・点に b か c が出る：{ok2}　点のほうが a の割合が低い：{low}")
print("  判定：", "OK" if ok1 and ok2 else "NG")
neg = [[add(v, (1, 1, 0)) for v in H] for H in places["面"]]
print(f"  負の対照（面の水素を (1,1,0) ずらす）：{[classify(H) for H in neg]}")

# ---------------- (2) 検定4 ----------------
print()
print("(2) 検定4：体積の梯子（いちばん小さな正四面体を 1 とする。6 倍体積は行列式で整数に）")
def det6(a, b, c): return abs(a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))
ok4 = True
for k in range(5):
    s = 2 ** k
    T = [(0, 0, 0), (s, s, 0), (s, 0, s), (0, s, s)]
    unit = det6((1, 1, 0), (1, 0, 1), (0, 1, 1))          # いちばん小さな正四面体の 6 倍体積
    tet = det6(sub(T[1], T[0]), sub(T[2], T[0]), sub(T[3], T[0])) // unit
    cube = 6 * s * s * s // unit
    gas = len(cells(T, k))
    holes = tet - gas
    # 穴の内訳：段 j で抜く正八面体は 4^(j−1) 個、大きさは小さな正四面体 4·8^(k−j) 個分
    hsum = sum((4 ** (j - 1)) * 4 * (8 ** (k - j)) for j in range(1, k + 1))
    ok = cube == 3 * tet and tet == 8 ** k and gas == 4 ** k and holes == hsum
    ok4 = ok4 and ok
    print(f"  段 {k}：立方体 {cube}、正四面体 {tet}、ギャスケット {gas}、穴 {holes}（いちばん小さな穴 1 つは 4、段ごとの和 {hsum}）  {'OK' if ok else 'NG'}")
print("  判定：", "OK（立方体＝正四面体×3、いちばん小さな穴 1 つを埋めると 4 増える）" if ok4 else "NG")
