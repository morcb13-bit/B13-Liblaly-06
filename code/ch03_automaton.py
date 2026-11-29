# 三つの結合を一つの規則で：元素の形（外側の電子 v）だけを入れ、ギャスケットを置いて数える
# 規則（すべての組に同じものを当てる）
#   1. つなげる手 h ＝ v（v ≤ 4）／ 8−v（v ≥ 4）、空いた手 e ＝ 4−v（v < 4）／ 0
#   2. 二つとも空いた手がある → 体心立方の位置で、隣の向きを逆（A・−A）に置く
#      二つとも空いた手がない   → 手の数 k＝min(h₁, h₂) で、k＝1〜3 なら 点・辺・面 で折り返して重ねる、k＝4 なら逆向きの網
#      片方だけ空いた手がある   → 体心立方の位置で、向きをそろえて（A・A）置く
#   3. 置いたギャスケットが共有する点を数え、電子の動きを決める
# 整数と加算と比較だけ
def half(v):
    neg = v < 0; v = abs(v); h = 0
    while h + h < v: h += 1
    assert h + h == v
    return -h if neg else h
def mid(p, q): return tuple(half(p[k] + q[k]) for k in range(3))
def gpts(V, d=1):
    if d == 0: return set(V)
    out = set()
    for i in range(4): out |= gpts([mid(V[i], V[j]) for j in range(4)], d - 1)
    return out
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
A = [(6, 6, 6), (6, -6, -6), (-6, 6, -6), (-6, -6, 6)]
def hands(v): return v if v <= 4 else 8 - v
def empty(v): return 4 - v if v < 4 else 0
def plane_reflect(p, n, d):
    t = 2 * (dot(n, p) - d); nn = dot(n, n); assert t % nn == 0
    return tuple(x - (t // nn) * y for x, y in zip(p, n))

def run(name, v1, v2):
    e1, e2 = empty(v1), empty(v2)
    if e1 > 0 and e2 > 0:
        P = A; Q = [add((12, 12, 12), tuple(-x for x in a)) for a in A]        # 逆向き
        kind = "金属"
        el = "空いた手を渡り歩く"
    elif e1 == 0 and e2 == 0:
        k = min(hands(v1), hands(v2))
        P = A
        if k == 1: Q = [sub(add(A[0], A[0]), p) for p in A]
        elif k == 2: Q = [sub(add(A[0], A[1]), p) for p in A]
        elif k == 3: Q = [plane_reflect(p, (1, 1, -1), 6) for p in A]
        else: Q = [add((12, 12, 12), tuple(-x for x in a)) for a in A]
        kind = "共有（" + {1: "点", 2: "辺", 3: "面", 4: "網"}[k] + "）"
        el = "分け合う"
    else:
        P = A; Q = [add((12, 12, 12), a) for a in A]                           # 向きをそろえる
        kind = "イオン"
        small, big = (v1, v2) if v1 < v2 else (v2, v1)
        el = f"{small} 個が移り切る（{small}→0、{big}→{big + small}）"
    shared = len(gpts(P) & gpts(Q))
    print(f"  {name:8s} v＝({v1},{v2})  空いた手 ({e1},{e2})  → {kind:8s} 共有する点 {shared:2d}  電子：{el}")
    return kind, shared

print("一つの規則で数える（ギャスケットは 1 段、頂点 ±6）")
cases = [("Na", 1, 1), ("Mg", 2, 2), ("Al", 3, 3), ("C", 4, 4), ("Si", 4, 4),
         ("N₂", 5, 5), ("O₂", 6, 6), ("F₂", 7, 7), ("Cl₂", 7, 7),
         ("NaCl", 1, 7), ("MgO", 2, 6), ("CsCl", 1, 7), ("LiF", 1, 7)]
res = {n: run(n, a, b) for n, a, b in cases}
print()
print("確かめ：")
print("  金属の共有点 1（頂点で接合）：", all(res[n] == ("金属", 1) for n in ("Na", "Mg", "Al")))
print("  共有の点・辺・面で 1・3・6：", (res["F₂"][1], res["O₂"][1], res["N₂"][1]) == (1, 3, 6))
print("  C・Si は金属と同じ形の網（共有点 1）で、空いた手 0：", res["C"] == ("共有（網）", 1) and res["Si"] == ("共有（網）", 1))
print("  イオンの共有点 0：", all(res[n][1] == 0 for n in ("NaCl", "MgO", "CsCl", "LiF")))
