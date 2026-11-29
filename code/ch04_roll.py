# 6冊目『物の形』第4章　水素は酸素の周りを転がるか（整数と加算と比較だけ）
# 倒れ込みの定め方：二つの置き場が、ちょうど一本の辺（頂点 2 つ）を分け合うとき、その辺を軸に
#   一方から他方へ倒れ込めるとする。どちらも酸素に付いたままの置き場であること。
# 予想：辺の置き場 42 は倒れ込みでひとつながりになり、酸素の 4 つの面の側をすべて回れる。
#       面の置き場 4 は、面どうしの倒れ込みを持たない。
# NG：辺の置き場がいくつもの島に分かれ、4 つの面の側を回れない。
# 負の対照：軸を水素の辺ではなく、辺を (1,1,0) ずらした線分にする（水素の頂点 2 つとして分け合えない）。
import runpy
ns = runpy.run_path("ch04_states.py", run_name="lib")
places, cells, O = ns["places"], ns["cells"], ns["O"]
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))

def edges(H): return {frozenset((H[i], H[j])) for i in range(4) for j in range(i + 1, 4)}
def linked(A, B): return len(set(A) & set(B)) == 2 and len(edges(A) & edges(B)) == 1
def linked_neg(A, B):
    sh = {frozenset(add(p, (1, 1, 0)) for p in e) for e in edges(A)}
    return len(sh & edges(B)) == 1 and A != B

def comps(L, f):
    n = len(L); adj = [[j for j in range(n) if j != i and f(L[i], L[j])] for i in range(n)]
    seen = [False] * n; out = []
    for s in range(n):
        if seen[s]: continue
        st = [s]; seen[s] = True; c = []
        while st:
            i = st.pop(); c.append(i)
            for j in adj[i]:
                if not seen[j]: seen[j] = True; st.append(j)
        out.append(sorted(c))
    return out, sum(len(a) for a in adj) // 2

# 酸素の 4 つの面の側：面の外向きの向き（反対の頂点から離れる側）
def side(H):
    c4 = tuple(sum(v[i] for v in H) for i in range(3))     # 中心の 4 倍
    s = set()
    for k in range(4):
        f = [O[i] for i in range(4) if i != k]
        # 面の外向き＝重心(×3)から反対の頂点を見た向きの逆。点 p が外側か：(3p − 3·重心) と (重心 − opp) の向きで判定
        g3 = tuple(f[0][i] + f[1][i] + f[2][i] for i in range(3))
        out = tuple(g3[i] - 3 * O[k][i] for i in range(3))   # 3·(重心 − 反対の頂点)
        rel = tuple(3 * c4[i] - 4 * g3[i] for i in range(3))        # 12·(中心 − 重心)
        if dot(rel, out) > 0: s.add(k)
    return s

print("(1) 一つの水素の倒れ込み")
res = {}
for k in ("面", "辺", "点"):
    L = places[k]
    cs, ne = comps(L, linked)
    cov = [len(set().union(*[side(L[i]) for i in c])) for c in cs]
    res[k] = (cs, ne, cov)
    print(f"  {k}：置き場 {len(L)}、倒れ込みの組 {ne}、島 {len(cs)}（大きさ {sorted([len(c) for c in cs], reverse=True)}）、いちばん大きな島が回る面の側 {cov[max(range(len(cs)), key=lambda i: len(cs[i]))]}/4")
# 面→辺、辺→点 の倒れ込み（付き方が変わる転がり）
def cross(a, b): return sum(1 for A in places[a] for B in places[b] if linked(A, B))
print(f"  付き方をまたぐ倒れ込み：面−辺 {cross('面','辺')}、辺−点 {cross('辺','点')}、面−点 {cross('面','点')}")
csE, neE, covE = res["辺"]
big = max(range(len(csE)), key=lambda i: len(csE[i]))
ok_edge = len(csE) == 1 and covE[big] == 4
ok_face = res["面"][1] == 0
cn, nn = comps(places["辺"], linked_neg)
print(f"  負の対照（軸を (1,1,0) ずらす）：辺の倒れ込みの組 {nn}、島 {len(cn)}")
print("  判定：", "OK" if ok_edge and ok_face and nn == 0 else "NG",
      f"（辺がひとつながりで 4 面の側を回る {ok_edge}、面は倒れ込みなし {ok_face}、負の対照で組 0 {nn == 0}）")

print()
print("(2) 二つの水素がいっしょに転がれるか（辺の組 765）：一歩に一つの水素が倒れ込み、もう一つと同じ升を使わない")
L = places["辺"]
C = [{frozenset(c) for c in cells(H, 1)} for H in L]
n = len(L)
pairs = [(i, j) for i in range(n) for j in range(i + 1, n) if not (C[i] & C[j])]
idx = {p: t for t, p in enumerate(pairs)}
nb = [[j for j in range(n) if j != i and linked(L[i], L[j])] for i in range(n)]
seen = [False] * len(pairs); sizes = []
for s in range(len(pairs)):
    if seen[s]: continue
    st = [s]; seen[s] = True; cnt = 0
    while st:
        t = st.pop(); cnt += 1; a, b = pairs[t]
        for a2 in nb[a]:
            if a2 == b or C[a2] & C[b]: continue
            q = (min(a2, b), max(a2, b)); u = idx[q]
            if not seen[u]: seen[u] = True; st.append(u)
        for b2 in nb[b]:
            if b2 == a or C[b2] & C[a]: continue
            q = (min(a, b2), max(a, b2)); u = idx[q]
            if not seen[u]: seen[u] = True; st.append(u)
    sizes.append(cnt)
sizes.sort(reverse=True)
print(f"  組 {len(pairs)}、島 {len(sizes)}（大きさ上位 {sizes[:5]}）")
