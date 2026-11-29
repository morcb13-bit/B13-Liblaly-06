# 水素の付き方ごとに、分子（酸素の立方体 [0,4]³ と水素のギャスケット）を収める立方体を、
# 一辺 2 の小さな立方体の番地にそろえて数える。はみ出しの量も数える（整数だけ）
import runpy
ns = runpy.run_path("ch04_states.py", run_name="lib")
places = ns["places"]
def floor2(x): return x - (x % 2)
def ceil2(x): return x if x % 2 == 0 else x + 1
print("付き方ごとの、はみ出しと、分子を収める立方体")
summary = {}
for k in ("面", "辺", "点"):
    out_hist = {}; size_hist = {}
    for H in places[k]:
        xs = [v for v in H] + [(0, 0, 0), (4, 4, 4)]
        out = max(max(-min(v[i] for v in H), max(v[i] for v in H) - 4, 0) for i in range(3))
        lo = [floor2(min(p[i] for p in xs)) for i in range(3)]
        hi = [ceil2(max(p[i] for p in xs)) for i in range(3)]
        size = max(hi[i] - lo[i] for i in range(3))
        out_hist[out] = out_hist.get(out, 0) + 1
        size_hist[size] = size_hist.get(size, 0) + 1
    summary[k] = (out_hist, size_hist)
    print(f"  {k}：はみ出しの量 {dict(sorted(out_hist.items()))}、収める立方体の一辺 {dict(sorted(size_hist.items()))}")

print()
print("水分子（水素 2 つ）を収める立方体：二つの水素の組ごと（同じ升を使う組は除く）")
cells = ns["cells"]
for k in ("面", "辺", "点"):
    L = places[k]; size_hist = {}; out_hist = {}
    C = [{frozenset(c) for c in cells(H, 1)} for H in L]
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if C[i] & C[j]: continue
            xs = L[i] + L[j] + [(0, 0, 0), (4, 4, 4)]
            lo = [floor2(min(p[a] for p in xs)) for a in range(3)]
            hi = [ceil2(max(p[a] for p in xs)) for a in range(3)]
            size = max(hi[a] - lo[a] for a in range(3))
            size_hist[size] = size_hist.get(size, 0) + 1
    print(f"  {k}：組 {sum(size_hist.values())}、収める立方体の一辺 {dict(sorted(size_hist.items()))}")

# 図に使う例：液体は一辺 6、気体は一辺 8 の組で、水素どうしが離れたもの
import json
def pick(k, want):
    L = places[k]; C = [{frozenset(c) for c in cells(H, 1)} for H in L]
    best = None
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if C[i] & C[j]: continue
            xs = L[i] + L[j] + [(0, 0, 0), (4, 4, 4)]
            lo = [floor2(min(p[a] for p in xs)) for a in range(3)]
            hi = [ceil2(max(p[a] for p in xs)) for a in range(3)]
            if max(hi[a] - lo[a] for a in range(3)) == want and sum(hi[a] - lo[a] for a in range(3)) >= 2 * want + 2:
                return (L[i], L[j], lo)
    return None
ex = {"solid": pick("面", 4), "liquid": pick("辺", 6), "gas": pick("点", 8)}
json.dump(ex, open("/tmp/ch04_lat_ex.json", "w"))
print({k: (v[2] if v else None) for k, v in ex.items()})
