# 6冊目『物の形』第3章　点・辺・面 ── 共有・イオン・金属結合
# 整数と加算と比較だけで書く。
# (0) 席とギャスケット（水）：A の席＝酸素のギャスケットの頂点、B の席＝面で付いた水素が接する角
# (1) 共有結合：正四面体のギャスケット A（頂点 ±3·2^k）と、点・辺・面で折り返した相手のギャスケット
#     中心どうしの長さ²、共有するギャスケットの点の数、空いた頂点の並び
# (2) イオン結合：立方格子に載せる（面で詰める・体心立方の位置で向きをそろえる・一つおきの岩塩型）。接点の数
# (3) 金属結合：番地が全部偶数か全部奇数の点に置き、偶数は A、奇数は −A の向きにギャスケットを伸ばす
#     腕の先（頂点）が出会う点と席を数える
# (4) 検定 FR（2026-10-14 に事前登録して凍結した規則と分類表を、そのまま走らせ直す）
import random
def half(v):
    neg = v < 0; v = abs(v); h = 0
    while h + h < v: h += 1
    assert h + h == v
    return -h if neg else h
def mid(p, q): return tuple(half(p[k] + q[k]) for k in range(3))
def corners(o, s): return [(o[0]+i, o[1]+j, o[2]+k) for i in (0, s) for j in (0, s) for k in (0, s)]
def par(p, o, s): return ((p[0]-o[0]) + (p[1]-o[1]) + (p[2]-o[2])) // s % 2   # 0 なら A、1 なら B

print("(a) 水：一辺 4 の立方体。A の席＝酸素のギャスケットの頂点、B の席＝面で付いた水素が接する角か")
o = (0, 0, 0); S = 4
A = [p for p in corners(o, S) if par(p, o, S) == 0]
B = [p for p in corners(o, S) if par(p, o, S) == 1]
O = [(0, 0, 0), (4, 4, 0), (4, 0, 4), (0, 4, 4)]
print("  A の席 ＝ 酸素の 4 頂点：", sorted(A) == sorted(O))
outer = []
for skip in range(4):
    f = [O[i] for i in range(4) if i != skip]
    m = [mid(f[0], f[1]), mid(f[1], f[2]), mid(f[0], f[2])]
    fourth = tuple(m[0][k] + m[1][k] + m[2][k] - 4 for k in range(3))   # Σ中点 − 2×中心(2,2,2)
    outer.append(fourth)
print("  面で付いた水素 4 通りの外側の頂点：", sorted(outer))
print("  それが B の席 4 つと一致：", sorted(outer) == sorted(B))
print("  酸素 v＝6：A の 4 席＋B の 2 席が埋まり、残る B の 2 席に水素が 1 個ずつ電子を持って入る → 8")


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def dot3(a, b): return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def gasket_pts(V, d):
    if d == 0: return set(V)
    out = set()
    for i in range(4): out |= gasket_pts([mid(V[i], V[j]) for j in range(4)], d - 1)
    return out
def point_reflect(p, m2): return sub(m2, p)
def plane_reflect(p, n, dd):
    t = 2 * (dot3(n, p) - dd); nn = dot3(n, n)
    assert t % nn == 0
    return tuple(x - (t // nn) * y for x, y in zip(p, n))

print()
print("(1) 共有結合：ギャスケットを点・辺・面で重ねる")
for k in (1, 2):
    s3 = 3 * (2 ** k)
    A = [(s3, s3, s3), (s3, -s3, -s3), (-s3, s3, -s3), (-s3, -s3, s3)]
    GA = gasket_pts(A, k)
    cases = {
        "点（単結合）": [point_reflect(p, add(A[0], A[0])) for p in A],
        "辺（二重結合）": [point_reflect(p, add(A[0], A[1])) for p in A],
        "面（三重結合）": [plane_reflect(p, (1, 1, -1), s3) for p in A],
    }
    print(f"  段 {k}（頂点 ±{s3}、ギャスケットの点 {len(GA)}）")
    for name, Bv in cases.items():
        GB = gasket_pts(Bv, k)
        cB = tuple(sum(p[i] for p in Bv) // 4 for i in range(3))
        d2 = dot3(cB, cB)
        shared_v = [p for p in A if p in Bv]
        freeA = [p for p in A if p not in Bv]; freeB = [p for p in Bv if p not in A]
        line = f"    {name}：相手の中心 {cB}、中心どうしの長さ² {d2}、共有する頂点 {len(shared_v)}、共有するギャスケットの点 {len(GA & GB)}"
        print(line)
        if k == 1:
            fr_ = freeA + freeB
            if len(fr_) == 6:
                # 互い違い：自由頂点を軸に沿って見る（軸 = cB）。A 側 3 点と B 側 3 点
                print(f"      空いた頂点 A 側 {freeA}、相手側 {freeB}")
            if len(fr_) == 4:
                n = cross(sub(fr_[1], fr_[0]), sub(fr_[2], fr_[0]))
                cop = dot3(n, sub(fr_[3], fr_[0])) == 0
                print(f"      空いた頂点 4 つ {fr_}、同じ平面に乗る：{cop}（法線 {n}）")
            if len(fr_) == 2:
                col = all(c == 0 for c in cross(sub(fr_[0], cB), sub(fr_[1], cB))) and all(c == 0 for c in cross(fr_[0], cB))
                print(f"      空いた頂点 2 つ {fr_}、二つの中心を結ぶ軸の上に乗る：{col}")
print("  長さ²（段 1）は 432 : 144 : 48 ＝ 9 : 3 : 1 になるか（下の出力で確認）")

print()
print("(2) イオン結合：ギャスケットが嵌る立方体（座標 2 倍で一辺 12）の立方格子に載せる")
import subprocess, sys
print(subprocess.run([sys.executable, "-I", "ch03_ionic_lattice.py"], capture_output=True, text=True).stdout.rstrip())
print("  電子：Na の 1 個が Cl の空いた席へ移り切る（Na 1→0、Cl 7→8）")
print()
print("(3) 金属結合：番地が全部偶数か全部奇数の点に、偶数は A、奇数は −A の向きでギャスケットを置く（位置 6n、頂点 ±3、段 1 は座標 2 倍で）")
atoms = []
for i in range(5):
    for j in range(5):
        for k in range(5):
            if i % 2 == j % 2 == k % 2:
                atoms.append((i, j, k))
A3 = [(3, 3, 3), (3, -3, -3), (-3, 3, -3), (-3, -3, 3)]
tips = {}
for n in atoms:
    sgn = 1 if n[0] % 2 == 0 else -1
    for a in A3:
        t = (6*n[0] + sgn*a[0], 6*n[1] + sgn*a[1], 6*n[2] + sgn*a[2])
        tips[t] = tips.get(t, 0) + 1
meet = [t for t, m in tips.items() if m == 2]
over = [t for t, m in tips.items() if m > 2]
print(f"  原子 {len(atoms)}（偶 {sum(1 for n in atoms if n[0]%2==0)}、奇 {sum(1 for n in atoms if n[0]%2==1)}）、腕の先 {sum(tips.values())}、二つの原子で出会う点 {len(meet)}、三つ以上 {len(over)}、席（出会う点 × 2）{2*len(meet)}")
# 中のギャスケット（段 1、座標 2 倍）で、出会う点が両方のギャスケットの頂点であること
def gk(n):
    sgn = 1 if n[0] % 2 == 0 else -1
    V = [(12*n[0] + 2*sgn*a[0], 12*n[1] + 2*sgn*a[1], 12*n[2] + 2*sgn*a[2]) for a in A3]
    return gasket_pts(V, 1)
g0, g1 = gk((0, 0, 0)), gk((1, 1, 1))
print(f"  隣どうし (0,0,0)・(1,1,1) のギャスケット（段 1）が共有する点：{len(g0 & g1)}（頂点 1 つで接合）")
print("  一つの原子：腕 4 本、出会う点 2 つ分、席 4。出す電子と空いた席：Na 1→3、Mg 2→2、Al 3→1、C・Si 4→0")

# ---------------- (4) 検定 FR ----------------
print()
print("(4) 検定 FR（事前登録の規則と分類表のまま）")
V = {}
for e in "Li Na K Rb Cs".split(): V[e] = 1
for e in "Be Mg Ca Sr Ba".split(): V[e] = 2
for e in "B Al Ga In Tl".split(): V[e] = 3
for e in "C Si Ge Sn Pb".split(): V[e] = 4
for e in "N P As Sb Bi".split(): V[e] = 5
for e in "O S Se Te Po".split(): V[e] = 6
for e in "F Cl Br I At".split(): V[e] = 7
ELEM = {}
for e in "Li Na K Rb Cs Be Mg Ca Sr Ba Al Ga In Tl Sn Pb Bi".split(): ELEM[e] = "金属"
for e in "C N P O S Se F Cl Br I".split(): ELEM[e] = "共有"
ELEM_UNDECIDED = "B Si Ge As Sb Te Po At".split()
COMP = [
    ("NaCl", "Na", "Cl", "イオン"), ("KBr", "K", "Br", "イオン"), ("LiF", "Li", "F", "イオン"), ("MgO", "Mg", "O", "イオン"),
    ("CaF2", "Ca", "F", "イオン"), ("CaO", "Ca", "O", "イオン"), ("Na2O", "Na", "O", "イオン"), ("K2S", "K", "S", "イオン"),
    ("MgCl2", "Mg", "Cl", "イオン"), ("BaCl2", "Ba", "Cl", "イオン"),
    ("CO2", "C", "O", "共有"), ("CS2", "C", "S", "共有"), ("CCl4", "C", "Cl", "共有"), ("SiO2", "Si", "O", "共有"),
    ("SiC", "Si", "C", "共有"), ("NCl3", "N", "Cl", "共有"), ("PCl3", "P", "Cl", "共有"), ("SO2", "S", "O", "共有"),
    ("SF6", "S", "F", "共有"), ("OF2", "O", "F", "共有"), ("BN", "B", "N", "共有"), ("GaAs", "Ga", "As", "共有"),
    ("NaK", "Na", "K", "金属"), ("CaMg2", "Ca", "Mg", "金属"), ("Mg17Al12", "Mg", "Al", "金属"),
]
COMP_UNDECIDED = "AlCl3 BeCl2 AlN LiAl".split()

def side(v): return "D" if v <= 3 else "S"
def pred_elem(v): return "金属" if side(v) == "D" else "共有"
def pred_comp(v1, v2):
    a, b = side(v1), side(v2)
    if a == "D" and b == "D": return "金属"
    if a == "S" and b == "S": return "共有"
    return "イオン"

def score(Vm):
    ce = sum(1 for e, r in ELEM.items() if pred_elem(Vm[e]) == r)
    cc = sum(1 for _, x, y, r in COMP if pred_comp(Vm[x], Vm[y]) == r)
    return ce, cc

ce, cc = score(V)
FR = ce + cc
miss_e = [e for e, r in ELEM.items() if pred_elem(V[e]) != r]
miss_c = [n for n, x, y, r in COMP if pred_comp(V[x], V[y]) != r]
base_e = sum(1 for r in ELEM.values() if r == "共有")
base_c = sum(1 for *_, r in COMP if r == "共有")
BASE = base_e + base_c
print(f"  FR：単体 {ce}/{len(ELEM)}、化合物 {cc}/{len(COMP)}、合計 {FR}/{len(ELEM) + len(COMP)}")
print(f"  外れ：単体 {miss_e}、化合物 {miss_c}")
print(f"  基準線（すべて共有）：単体 {base_e}、化合物 {base_c}、合計 {BASE}")

scored = sorted(set(ELEM) | {x for _, x, _, _ in COMP} | {y for _, _, y, _ in COMP})
rng = random.Random(13)
T = 10000
tot = 0
hist = {}
ge = 0
lo, hi = 10**9, -1
for _ in range(T):
    vals = [V[e] for e in scored]
    rng.shuffle(vals)
    Vm = dict(V)
    for e, v in zip(scored, vals):
        Vm[e] = v
    a, b = score(Vm)
    s = a + b
    tot += s
    hist[s] = hist.get(s, 0) + 1
    lo, hi = min(lo, s), max(hi, s)
    if s >= FR:
        ge += 1
print(f"  負の対照（v のくじ引き、シード 13、{T} 回）：総和 {tot}、最小 {lo}、最大 {hi}、FR 以上を取った回数 {ge}")
c1 = FR >= BASE + 3
c2 = T * FR >= tot + 3 * T
print(f"  判定：基準線より 3 以上多い {FR} ≥ {BASE}+3 → {c1}；負の対照の平均より 3 以上多い {T * FR} ≥ {tot}+{3 * T} → {c2}")
print("  FR：", "OK" if c1 and c2 else "NG")
print(f"  判定不能：単体 {len(ELEM_UNDECIDED)}（{' '.join(ELEM_UNDECIDED)}）、化合物 {len(COMP_UNDECIDED)}（{' '.join(COMP_UNDECIDED)}）")
# 図のために分布を書き出す
with open("ch03_fr_hist.txt", "w") as f:
    for s in sorted(hist):
        f.write(f"{s} {hist[s]}\n")


# ---------------- (5) 構造：金属の網と、つなげる手の数 ----------------
print()
print("(5) 構造")
import subprocess, sys
print(subprocess.run([sys.executable, "-I", "ch03_structure.py"], capture_output=True, text=True).stdout.rstrip())
print("  つなげる手（v ≤ 4 なら v、v ≥ 4 なら 8−v）と空いた手：")
for v in range(1, 8):
    hands = v if v <= 4 else 8 - v
    empty = 4 - v if v < 4 else 0
    print(f"    v＝{v}：つなげる手 {hands}、空いた手 {empty}")

# ---------------- (6) 検定 MS ----------------
print()
print("(6) 検定 MS：同じ周期で v＝1〜4 の凝集エネルギー（kJ/mol×10）が v の順に増えるか")
MS = [("第2周期", [("Li", 1580), ("Be", 3200), ("B", 5610), ("C", 7110)]),
      ("第3周期", [("Na", 1070), ("Mg", 1450), ("Al", 3270), ("Si", 4460)]),
      ("第4周期", [("K", 901), ("Ca", 1780), ("Ga", 2710), ("Ge", 3720)]),
      ("第5周期", [("Rb", 822), ("Sr", 1660), ("In", 2430), ("Sn", 3030)]),
      ("第6周期", [("Cs", 776), ("Ba", 1830), ("Tl", 1820), ("Pb", 1960)])]
def inc(xs): return all(xs[i] < xs[i + 1] for i in range(len(xs) - 1))
ok_rows = 0
for name, row in MS:
    vals = [e for _, e in row]
    r = inc(vals); ok_rows += r
    print(f"  {name}：{' < '.join(f'{n} {e}' for n, e in row)}　→ {'順' if r else '崩れる'}")
print(f"  順にそろう周期：{ok_rows}/5　判定：{'OK' if ok_rows >= 4 else 'NG'}（4 以上で OK）")
rng = random.Random(13); T = 10000; tot = 0; ge = 0; hist = {}
for _ in range(T):
    c = 0
    for _, row in MS:
        vals = [e for _, e in row]; rng.shuffle(vals); c += inc(vals)
    tot += c; hist[c] = hist.get(c, 0) + 1; ge += c >= 4
print(f"  負の対照（周期ごとに並べ替え、シード 13、{T} 回）：そろう周期の数の分布 {dict(sorted(hist.items()))}、4 以上 {ge} 回")

# ---------------- (7) 検定 CS ----------------
print()
print("(7) 検定 CS：共有する場所 点 < 辺 < 面 の順に結合エネルギーが大きいか（kJ/mol）")
CS = [("炭素どうし", [("C–C（点）", 346), ("C=C（辺）", 602), ("C≡C（面）", 835)]),
      ("窒素どうし", [("N–N（点）", 163), ("N=N（辺）", 418), ("N≡N（面）", 945)]),
      ("二原子分子", [("F₂（点）", 155), ("O₂（辺）", 498), ("N₂（面）", 945)])]
ok_cs = 0
for name, row in CS:
    r = inc([e for _, e in row]); ok_cs += r
    print(f"  {name}：{' < '.join(f'{n} {e}' for n, e in row)}　→ {'順' if r else '崩れる'}")
print(f"  判定：{ok_cs}/3 系列　{'OK' if ok_cs == 3 else 'NG'}（3 系列すべてで OK）")
rng = random.Random(13); allok = 0
for _ in range(T):
    c = 0
    for _, row in CS:
        vals = [e for _, e in row]; rng.shuffle(vals); c += inc(vals)
    allok += c == 3
print(f"  負の対照（ラベルの並べ替え、シード 13、{T} 回）：3 系列すべてそろった回数 {allok}")
