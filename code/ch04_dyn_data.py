# 第4章 動く図「三態の動き」用のデータ：水素の置き場（面・辺・点）と倒れ込みのつながり、同じ升の重なり
import runpy, json
ns = runpy.run_path("ch04_roll.py", run_name="lib")
places, cells, linked = ns["places"], ns["cells"], ns["linked"]
F, E, P = places["面"], places["辺"], places["点"]
ALL = [("F", H) for H in F] + [("E", H) for H in E] + [("P", H) for H in P]
C = [{frozenset(c) for c in cells(H, 1)} for _, H in ALL]
n = len(ALL)
adj = [[j for j in range(n) if j != i and linked(ALL[i][1], ALL[j][1])] for i in range(n)]
clash = [[j for j in range(n) if j != i and C[i] & C[j]] for i in range(n)]
json.dump({"kind": [k for k, _ in ALL], "H": [H for _, H in ALL], "adj": adj, "clash": clash},
          open("/tmp/ch04_dyn.json", "w"), separators=(",", ":"))
print(n, sum(len(a) for a in adj) // 2, sum(len(c) for c in clash) // 2)
