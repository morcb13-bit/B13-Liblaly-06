# 6冊目『物の形』第2章　水の角は4次元の影
# 整数と加算と比較だけで書く（度への換算は表示のためだけ、最後の照合にだけ使う）。
#
# (1) 梯子：n＋1 個の点を互いに等しく離して置き、中心から各点への腕の組（内積, 長さの2乗）を出す
#     n 次元の空間が要る。組を既約にすると (−1, n) になるか
# (2) 影：5 点の並び（n＝4）を、4 次元目を落とす向きを変えて 3 次元に落とす
#     落とす向きの位相 c＝p/q（c＝cos²θ）で、H どうしの組が (2p−5q, 2p＋10q) になるか
# (3) 照合（最後に一度だけ）：記録の角と比べる

from math import gcd, acos, degrees

def mul(a, b):
    neg = (a < 0) != (b < 0)
    a, b = abs(a), abs(b)
    s = 0
    for _ in range(b):
        s += a
    return -s if neg else s

def dot(a, b):
    s = 0
    for x, y in zip(a, b):
        s += mul(x, y)
    return s

def reduce_pair(a, b):
    g = gcd(abs(a), abs(b))
    return (a // g, b // g)

def arms(n):
    # n＋1 個の点 e_0..e_n（n＋1 次元の座標）を、重心が 0 になるよう (n＋1) 倍してずらす
    m = n + 1
    out = []
    for i in range(m):
        v = [-1] * m
        v[i] = n          # (n＋1)·e_i − (1,…,1)
        out.append(v)
    return out

print("(1) 梯子：n＋1 個の点を等しく離して置いたときの腕の組（内積：長さの2乗）")
ok1 = True
for n in range(1, 7):
    A = arms(n)
    pairs = set()
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            pairs.add(reduce_pair(dot(A[i], A[j]), dot(A[i], A[i])))
    one = len(pairs) == 1 and list(pairs)[0] == (-1, n)
    ok1 = ok1 and one
    p = list(pairs)[0]
    print(f"  n＝{n}（点 {n+1} 個、{n} 次元）：組 {sorted(pairs)}  {'OK' if one else 'NG'}   表示 {degrees(acos(p[0]/p[1])):.4f}°")
print("  判定：", "すべて (−1, n)" if ok1 else "NG")

print()
print("(2) 影：5 点（n＝4）の並びを 3 次元に落とす")
P = arms(4)                       # 5 次元の座標で書いた 5 点
H = P[0:3]; L = P[3]; F = P[4]
m = [-(H[0][k] + H[1][k] + H[2][k]) for k in range(5)]     # H の軸
u = [L[k] - F[k] for k in range(5)]                         # L−F の向き
mm = dot(m, m)
print(f"  H·H' ＝ {dot(H[0], H[1])}、|H|² ＝ {dot(H[0], H[0])}、H·m ＝ {dot(H[0], m)}、H·u ＝ {dot(H[0], u)}、|m|² ＝ {mm}")
def shadow_pair(p, q):
    # 面 P の位相 c＝p/q で回して 4 次元目を落とす。m 方向の成分だけが c 倍に縮む。
    # q·|m|² 倍した整数で：  内積 → q·(H·H')·|m|² − (q−p)·(H·m)(H'·m)
    hm0, hm1 = dot(H[0], m), dot(H[1], m)
    s = mul(mul(q, dot(H[0], H[1])), mm) - mul(q - p, mul(hm0, hm1))
    nn = mul(mul(q, dot(H[0], H[0])), mm) - mul(q - p, mul(hm0, hm0))
    return reduce_pair(s, nn)
ok2 = True
for (p, q) in [(1, 1), (7, 8), (3, 4), (5, 8), (1, 2), (1, 4), (0, 1)]:
    got = shadow_pair(p, q)
    want = reduce_pair(2 * p - 5 * q, 2 * p + 10 * q)
    ok = got == want
    ok2 = ok2 and ok
    print(f"  c＝{p}/{q}：組 {got}  式 (2p−5q, 2p＋10q) → {want}  {'OK' if ok else 'NG'}   表示 {degrees(acos(got[0]/got[1])):.4f}°")
print("  判定：", "式どおり" if ok2 else "NG")
# 負の対照：H を落とす向き u（m と直交）だけで回すと、H の影は変わらない
print("  負の対照：H·u ＝ 0 なので、u の側をどう回しても H どうしの組は (−1, 4) のまま")

print()
print("(3) 照合（記録は知識として参照。Hoy–Bunker 1979 の平衡構造 104.4776 ± 0.0019°）")
w = degrees(acos(-1 / 4))
lo, hi = 104.4776 - 0.0019, 104.4776 + 0.0019
print(f"  (−1, 4) の角 {w:.5f}°、記録の幅 [{lo:.4f}, {hi:.4f}] に入る：{lo <= w <= hi}")
print(f"  (−1, 3) の角 {degrees(acos(-1/3)):.5f}°、CH₄ の記録 109.4712°")
