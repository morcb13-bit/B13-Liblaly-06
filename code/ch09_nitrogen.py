"""ch09_nitrogen.py  N2 を開く・NH3 を組む ── 格子に乗るか（整数のみ）

読み（走らせる前に固定）
  結合の形は監督の読み：単結合＝点、二重結合＝辺、三重結合＝面で共有。
  N2 は三重結合（面）、O2 は二重結合（辺、[知識]）、H2 は単結合。
  NH3 = N（A のギャスケット）＋ B の角のうち3つに H、1つに電子の対（H2O と同じ席の取り方）。
  「格子に乗る」= ギャスケットのすべての点が、段 k の立方格子（間隔 S/2^k）の格子点にある。

事前に決めた基準
  N1 N2（面で共有）の2個目の N は、どの段でも格子に乗らない点を持つ。乗れば NG。
  N2 O2（辺で共有）は全段で格子に乗る（対照）。乗らなければ NG。
  N3 H2（逆向きで辺）・H2O・NH3 は全段で格子に乗る。乗らなければ NG。
  N4 NH3 の T字の点が 0 になる段の組は (kH, kN) = (1,2),(2,3),(3,4) で、H2O と同じ。違えば NG。
  N5 格子に乗らない点の数を段ごとに数え、面で共有する点（共有点）以外がすべて格子外になるかを見る。
"""
src = open("ch08_mix.py").read().split("GA = {k:")[0]
exec(src)
from itertools import product
S = 3 * 64            # 面の鏡映 (4S/3) を整数に保つ
A0 = ((0, 0, 0), (S, S, 0), (S, 0, S), (0, S, S))
B0 = ((S, 0, 0), (0, S, 0), (0, 0, S), (S, S, S))
def corner(t, v): return [u for u in split(t) if v in u][0]
def mirror_x(t, x0): return tuple((2 * x0 - p[0], p[1], p[2]) for p in t)
q = 4 * S // 3
N2b = ((q, q, q),) + A0[1:]               # 面 x+y+z=2S での鏡映
O2b = mirror_x(A0, S)
Hc = [corner(B0, v) for v in B0]           # B の角4つ
H2b = mirror_x(Hc[3], S)

def on_lattice_count(pts, k):
    step = S >> k if (S % (1 << k) == 0) else None
    off = [p for p in pts if any(c % step for c in p)]
    return len(pts), len(off)

def atom(t, k): G = gasket(t, k); return G, verts(G)
def contacts(atoms):
    T = Sh = ov = 0
    for i in range(len(atoms)):
        for j in range(i + 1, len(atoms)):
            (Gi, Vi), (Gj, Vj) = atoms[i], atoms[j]
            ov += n_overlap(Gi, Gj); Sh += len(Vi & Vj)
            T += tjunction(Vi, Gj, Vj) + tjunction(Vj, Gi, Vi)
    return T, Sh, ov

print("格子に乗らない点（段 k の格子、間隔 S/2^k）")
n1 = n2 = n3 = True; n5 = True
for k in range(1, 5):
    VN = verts(gasket(A0, k)); VN2 = verts(gasket(N2b, k))
    tot, off = on_lattice_count(VN2, k); sh = len(VN & VN2)
    n1 &= off > 0; n5 &= (off == tot - sh)
    _, offO = on_lattice_count(verts(gasket(O2b, k)), k); n2 &= offO == 0
    # H 系（H は半分の大きさ：段 k の H は格子 k+1 に乗るかで見る）
    offH = sum(on_lattice_count(verts(gasket(t, k)), k + 1)[1] for t in (Hc[3], H2b) + tuple(Hc))
    n3 &= offH == 0
    print(f" k={k}  N2の2個目: 点{tot} 格子外{off} 共有{sh}   O2の2個目 格子外{offO}   H系 格子外{offH}")

print("\nNH3 と H2O の T字の点（H は B の角、N/O は A）")
fit_nh3, fit_h2o = [], []
for kH in range(1, 4):
    for kN in range(1, 5):
        tN = contacts([atom(A0, kN)] + [atom(Hc[i], kH) for i in range(3)])
        tO = contacts([atom(A0, kN)] + [atom(Hc[i], kH) for i in range(2)])
        if tN[0] == 0 and tN[2] == 0: fit_nh3.append((kH, kN))
        if tO[0] == 0 and tO[2] == 0: fit_h2o.append((kH, kN))
        print(f" kH={kH} kN={kN}  NH3: T={tN[0]} Sh={tN[1]} 重なり={tN[2]}   H2O: T={tO[0]} Sh={tO[1]}")
n4 = fit_nh3 == [(1, 2), (2, 3), (3, 4)] == fit_h2o

print()
print("N1 N2 の2個目は格子外の点を持つ:", "OK" if n1 else "NG")
print("N2 O2（辺）は格子に乗る:", "OK" if n2 else "NG")
print("N3 H2・H2O・NH3 の H は格子に乗る:", "OK" if n3 else "NG")
print("N4 NH3 が歪なく嵌まる組 =", fit_nh3, "H2O と同じ:", "OK" if n4 else "NG")
print("N5 共有点以外はすべて格子外:", "OK" if n5 else "NG")
