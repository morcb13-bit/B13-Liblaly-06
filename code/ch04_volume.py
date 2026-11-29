# はみ出した水素がスッポリ嵌る小さな立方格子（一辺 1）で、水分子が占める立方体の数を数える（整数だけ）
import runpy
ns = runpy.run_path("ch04_states.py", run_name="lib")
places, cells = ns["places"], ns["cells"]
def unit_cubes(H):
    # 水素の 1 段目の小さな正四面体それぞれが嵌る一辺 1 の立方体（最小の角）
    out = []
    for c in cells(H, 1):
        lo = tuple(min(p[i] for p in c) for i in range(3))
        hi = tuple(max(p[i] for p in c) for i in range(3))
        assert all(hi[i] - lo[i] == 1 for i in range(3))      # 一辺 1 の立方体にちょうど嵌る
        out.append(lo)
    return out
def outside(u): return not all(0 <= u[i] <= 3 for i in range(3))
O_vol = 4 * 4 * 4
print(f"酸素の立方体（一辺 4）：一辺 1 の立方体 {O_vol} 個")
print("水素のギャスケットの小さな正四面体は、どれも一辺 1 の立方体にちょうど嵌る（下の数え上げで確認）")
print()
print("水素 1 つ：酸素の立方体の外へはみ出す一辺 1 の立方体の数")
for k in ("面", "辺", "点"):
    hist = {}
    for H in places[k]:
        n = sum(1 for u in unit_cubes(H) if outside(u))
        hist[n] = hist.get(n, 0) + 1
    print(f"  {k}：{dict(sorted(hist.items()))}")
print()
print("水分子（水素 2 つ）：占める一辺 1 の立方体の数（酸素の立方体 64 ＋ はみ出し）")
summ = {}
for k in ("面", "辺", "点"):
    L = places[k]; C = [{frozenset(c) for c in cells(H, 1)} for H in L]
    U = [set(unit_cubes(H)) for H in L]
    hist = {}; tot = 0; n = 0
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if C[i] & C[j]: continue
            out = {u for u in (U[i] | U[j]) if outside(u)}
            v = O_vol + len(out)
            hist[v] = hist.get(v, 0) + 1; tot += v; n += 1
    summ[k] = (tot, n)
    print(f"  {k}：組 {n}、占める立方体 {dict(sorted(hist.items()))}、合計 {tot}")
print()
print("平均（総和 ÷ 組数）を整数のまま比べる：")
for k in ("面", "辺", "点"):
    tot, n = summ[k]
    q, r = divmod(tot, n)
    print(f"  {k}：{tot}/{n}＝{q} 余り {r}")
# 順に増えるか：面 < 辺 < 点 を、総和/組数 の比較を掛け算に直して判定
(tf, nf), (te, ne), (tp, np_) = summ["面"], summ["辺"], summ["点"]
print("  面 < 辺：", tf * ne < te * nf, "　辺 < 点：", te * np_ < tp * ne)

# 図に使う例：液体は 70、気体は 72 を占める組
import json
def pick(k, want):
    L = places[k]; C = [{frozenset(c) for c in cells(H, 1)} for H in L]; U = [set(unit_cubes(H)) for H in L]
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if C[i] & C[j]: continue
            out = sorted({u for u in (U[i] | U[j]) if outside(u)})
            if O_vol + len(out) == want: return (L[i], L[j], out)
json.dump({"solid": pick("面", 64), "liquid": pick("辺", 70), "gas": pick("点", 72)}, open("/tmp/ch04_vol_ex.json", "w"))
