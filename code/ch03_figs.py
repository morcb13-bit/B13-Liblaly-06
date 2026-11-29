# 第3章の静止図（描画の座標だけに浮動小数。数は ch03_bonds.py の整数の結果）
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
font_manager.fontManager.addfont(FONT)
plt.rcParams['font.family'] = font_manager.FontProperties(fname=FONT).get_name()
BG = '#f1eee7'; INK = '#2b2b2b'; RED = '#d9473b'; BLUE = '#3a86ff'; GR = '#9c968a'; TEAL = '#2ec4b6'; PUR = '#8338ec'; GOLD = '#e0b341'


def mid3(a, b): return tuple((a[k]+b[k])/2 for k in range(3))
def cells(T, d):
    if d == 0: return [T]
    out = []
    for i in range(4): out += cells([mid3(T[i], T[j]) for j in range(4)], d-1)
    return out
def pts(T, d): return {tuple(round(x, 6) for x in p) for c in cells(T, d) for p in c}
def gasket(ax, T, d, col, alpha=0.28, lw=0.6):
    for c in cells(T, d):
        faces = [[c[i] for i in f] for f in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]]
        ax.add_collection3d(Poly3DCollection(faces, facecolor=col, alpha=alpha, edgecolor=col, lw=lw))
def setup3(ax, lo, hi, elev=18, azim=-55):
    ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2])
    ax.set_box_aspect(tuple(h-l for l, h in zip(lo, hi))); ax.set_axis_off(); ax.view_init(elev=elev, azim=azim); ax.set_facecolor(BG)
def pr(p, m2): return tuple(m2[i]-p[i] for i in range(3))
def plr(p, n, d):
    t = 2*(sum(n[i]*p[i] for i in range(3)) - d)/sum(x*x for x in n); return tuple(p[i]-t*n[i] for i in range(3))

# ---------- 図3-1：共有結合（点・辺・面） ----------
A = [(12,12,12),(12,-12,-12),(-12,12,-12),(-12,-12,12)]
cases = [('単結合：点を共有', [pr(p,(24,24,24)) for p in A], '共有する点 1\n中心どうしの長さ² 1728（9）\n空いた頂点は互い違い'),
         ('二重結合：辺を共有', [pr(p,(24,0,0)) for p in A], '共有する点 5（辺の上）\n長さ² 576（3）\n空いた頂点 4 つが一平面'),
         ('三重結合：面を共有', [plr(p,(1,1,-1),12) for p in A], '共有する点 15（面の上）\n長さ² 192（1）\n空いた頂点 2 つが軸の上')]
fig = plt.figure(figsize=(15, 5.8), facecolor=BG)
for i, (title, Bv, note) in enumerate(cases):
    ax = fig.add_subplot(1, 3, i+1, projection='3d')
    allp = A + Bv
    lo = [min(p[k] for p in allp)-2 for k in range(3)]; hi = [max(p[k] for p in allp)+2 for k in range(3)]
    m = max(h-l for l, h in zip(lo, hi)); c = [(l+h)/2 for l, h in zip(lo, hi)]
    setup3(ax, [x-m/2 for x in c], [x+m/2 for x in c], elev=32, azim=-68)
    gasket(ax, A, 2, BLUE, 0.22); gasket(ax, Bv, 2, TEAL, 0.22)
    sh = pts(A, 2) & pts(Bv, 2)
    for p in sh: ax.scatter(*p, s=55, color=PUR, edgecolor='white', linewidths=0.8, depthshade=False)
    ax.set_title(title, fontsize=12.5)
    ax.text2D(0.5, 0.01, note, transform=ax.transAxes, ha='center', fontsize=9.5)
fig.suptitle('図3-1　共有結合：二つのギャスケット（2 段）を点・辺・面で重ねる。紫は二つが共有する点（1・5・15）。中心どうしの長さ²は 9：3：1', fontsize=12.5, y=1.0)
fig.savefig('fig/book6_03_fig1_covalent.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)

# ---------- 図3-3：イオン結合を立方格子に載せる ----------
A6 = [(6,6,6),(6,-6,-6),(-6,6,-6),(-6,-6,6)]
def grid(ax, n, s, off):
    for i in range(n+1):
        for j in range(n+1):
            for (p, q) in [((i*s+off, j*s+off, off), (i*s+off, j*s+off, n*s+off)), ((i*s+off, off, j*s+off), (i*s+off, n*s+off, j*s+off)), ((off, i*s+off, j*s+off), (n*s+off, i*s+off, j*s+off))]:
                ax.plot(*zip(p, q), color='#cfc8b8', lw=0.6)
fig = plt.figure(figsize=(16, 6), facecolor=BG)
# (左) 岩塩型
ax = fig.add_subplot(1, 3, 1, projection='3d'); setup3(ax, (-8,-8,-8), (32,32,32), elev=20, azim=-58)
grid(ax, 4, 12, -6)
for i in range(2):
    for j in range(2):
        for k in range(2):
            c = (24*i, 24*j, 24*k); na = (i+j+k) % 2 == 0
            gasket(ax, [tuple(c[x]+a[x] for x in range(3)) for a in A6], 1, RED if na else TEAL, 0.3)
ax.set_title('岩塩型（NaCl）：一つおきの立方体に置く\n接点 0、隣 6 つは反対の側。間隔はギャスケットの立方体の 2 倍', fontsize=11)
# (中) 体心立方の位置で向きをそろえる
ax = fig.add_subplot(1, 3, 2, projection='3d'); setup3(ax, (-8,-8,-8), (32,32,32), elev=20, azim=-58)
grid(ax, 3, 12, -6)
for n in [(i,j,k) for i in range(3) for j in range(3) for k in range(3) if i%2 == j%2 == k%2]:
    c = (12*n[0], 12*n[1], 12*n[2]); na = n[0] % 2 == 0
    gasket(ax, [tuple(c[x]+a[x] for x in range(3)) for a in A6], 1, RED if na else TEAL, 0.3)
ax.set_title('体心立方の位置で向きをそろえる（CsCl 型）\n接点 0、隣 8 つは反対の側', fontsize=11)
# (右) 同じ位置で向きを逆にすると金属
ax = fig.add_subplot(1, 3, 3, projection='3d'); setup3(ax, (-8,-8,-8), (32,32,32), elev=20, azim=-58)
grid(ax, 3, 12, -6)
tipc = {}
for n in [(i,j,k) for i in range(3) for j in range(3) for k in range(3) if i%2 == j%2 == k%2]:
    c = (12*n[0], 12*n[1], 12*n[2]); sg = 1 if n[0] % 2 == 0 else -1
    T = [tuple(c[x]+sg*a[x] for x in range(3)) for a in A6]
    gasket(ax, T, 1, BLUE if sg == 1 else RED, 0.3)
    for t in T: tipc[t] = tipc.get(t, 0) + 1
for t, m_ in tipc.items():
    if m_ == 2: ax.scatter(*t, s=70, color=GOLD, edgecolor='#7a5c0e', linewidths=1, depthshade=False)
ax.set_title('同じ位置で向きを逆にする（金属）\n頂点で接合して網になる（金は電子の席）', fontsize=11)
fig.suptitle('図3-3　イオン結合を立方格子（細線、ギャスケットが嵌る立方体）に載せる。赤は Na$^+$、緑は Cl$^-$。\n金属とイオン結合は、同じ並びで隣のギャスケットの向きを逆にするか、そろえるかで分かれる', fontsize=12, y=1.03)
fig.savefig('fig/book6_03_fig2_ionic.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)

# ---------- 図3-3：金属結合（ギャスケットの網） ----------
A3 = [(3,3,3),(3,-3,-3),(-3,3,-3),(-3,-3,3)]
fig = plt.figure(figsize=(12, 6.2), facecolor=BG)
for idx, (name, ne, col) in enumerate([('ナトリウム（Na）：席 4 に電子 1', 1, GOLD), ('ダイヤモンド（C）：席 4 に電子 4', 4, '#555')]):
    ax = fig.add_subplot(1, 2, idx+1, projection='3d'); setup3(ax, (-4,-4,-4), (22,22,22), elev=18, azim=-58)
    atoms = [n for n in [(i,j,k) for i in range(4) for j in range(4) for k in range(4)] if n[0]%2 == n[1]%2 == n[2]%2]
    tips = {}
    for n in atoms:
        sg = 1 if n[0] % 2 == 0 else -1
        T = [(6*n[0]+sg*a[0], 6*n[1]+sg*a[1], 6*n[2]+sg*a[2]) for a in A3]
        gasket(ax, T, 1, BLUE if sg == 1 else RED, 0.25)
        for t in T: tips[t] = tips.get(t, 0) + 1
    meet = sorted(t for t, m in tips.items() if m == 2)
    rng = np.random.default_rng(5)
    filled = set(map(tuple, [meet[i] for i in rng.choice(len(meet), max(1, len(meet)*ne//4), replace=False)])) if ne < 4 else set(meet)
    for t in meet:
        ax.scatter(*t, s=110, color=(col if t in filled else 'white'), edgecolor='#333', linewidths=1, depthshade=False)
    ax.set_title(name, fontsize=12)
fig.suptitle('図3-4　金属結合：偶数の番地は A の向き（青）、奇数の番地は反対の向き（赤）にギャスケットを置くと、頂点が 1 点で出会い網になる。\n出会う点が電子の席。Na では席の 3/4 が空いて電子が渡り歩き、同じ網の炭素（ダイヤモンド）では席がすべて埋まる', fontsize=11.5, y=1.02)
fig.savefig('fig/book6_03_fig3_metallic.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)

# 図3-2：検定 FR
hist = {}
for line in open('ch03_fr_hist.txt'):
    s, n = map(int, line.split()); hist[s] = n
fig, ax = plt.subplots(figsize=(8.6, 4.4), facecolor=BG); ax.set_facecolor(BG)
xs = sorted(hist); ax.bar(xs, [hist[x] for x in xs], color='#b9b2a2', width=0.85, label='負の対照（v のくじ引き 10,000 回）')
ax.axvline(22, color=BLUE, lw=2, ls='--'); ax.text(21.6, max(hist.values())*1.08, '基準線 22（すべて共有）', color=BLUE, fontsize=10, ha='right')
ax.axvline(47, color=RED, lw=2.6); ax.text(46.6, max(hist.values())*0.92, 'FR 47', color=RED, fontsize=12, ha='right')
ax.set_xlabel('正答数（52 物質のうち）'); ax.set_ylabel('回数')
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(frameon=False, loc='upper right', bbox_to_anchor=(0.93, 0.8)); ax.set_ylim(0, max(hist.values())*1.18)
ax.set_title('図3-6　検定 FR：枠の席の規則（v ≤ 3 なら出す側）の正答数と、二つの対照', fontsize=11.5)
fig.savefig('fig/book6_03_fig4_fr_test.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)
print('ok')

# ---------- 図3-7：結合の強さ（検定 CS・MS） ----------
fig, axs = plt.subplots(1, 2, figsize=(13, 4.8), facecolor=BG)
ax = axs[0]; ax.set_facecolor(BG)
CS = [('炭素どうし', [346, 602, 835], BLUE), ('窒素どうし', [163, 418, 945], TEAL), ('二原子分子（F$_2$・O$_2$・N$_2$）', [155, 498, 945], RED)]
for name, ys, col in CS:
    ax.plot([0, 1, 2], ys, 'o-', color=col, lw=2.2, ms=8, label=name)
ax.set_xticks([0, 1, 2]); ax.set_xticklabels(['点（単結合）', '辺（二重結合）', '面（三重結合）'])
ax.set_ylabel('結合エネルギー（kJ/mol、記録）'); ax.legend(frameon=False)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.set_title('検定 CS：共有する場所が点→辺→面と増えるほど強い（3 系列とも）', fontsize=11)
ax = axs[1]; ax.set_facecolor(BG)
MS = [('第2周期', [158, 320, 561, 711]), ('第3周期', [107, 145, 327, 446]), ('第4周期', [90.1, 178, 271, 372]), ('第5周期', [82.2, 166, 243, 303]), ('第6周期', [77.6, 183, 182, 196])]
cols = [PUR, BLUE, TEAL, GOLD, RED]
for (name, ys), col in zip(MS, cols):
    ax.plot([1, 2, 3, 4], ys, 'o-', color=col, lw=2.2 if name != '第6周期' else 2.8, ms=7, label=name, ls='-' if name != '第6周期' else '--')
ax.set_xticks([1, 2, 3, 4]); ax.set_xticklabels(['v＝1\n空いた手 3', 'v＝2\n空いた手 2', 'v＝3\n空いた手 1', 'v＝4\n空いた手 0'])
ax.set_ylabel('凝集エネルギー（kJ/mol、記録）'); ax.legend(frameon=False, fontsize=9)
for s_ in ('top', 'right'): ax.spines[s_].set_visible(False)
ax.set_title('検定 MS：埋まった手が増えるほど強い（5 周期中 4 周期、第6周期の Ba・Tl で崩れる）', fontsize=11)
fig.suptitle('図3-7　結合の強さ：共有する場所と、埋まった手の数', fontsize=12.5, y=1.02)
fig.savefig('fig/book6_03_fig5_strength.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)
print('ok2')

# ---------- 図3-8：電子が渡り歩く立方格子（一辺 12）とギャスケットが嵌る立方体（一辺 6） ----------
fig = plt.figure(figsize=(7.5, 7), facecolor=BG)
ax = fig.add_subplot(111, projection='3d'); setup3(ax, (-1, -1, -1), (13, 13, 13), elev=20, azim=-58)
def cube_lines(o, s, col, lw, alpha):
    C = [(o[0]+i, o[1]+j, o[2]+k) for i in (0, s) for j in (0, s) for k in (0, s)]
    for a in C:
        for b in C:
            if a < b and sum(x != y for x, y in zip(a, b)) == 1: ax.plot(*zip(a, b), color=col, lw=lw, alpha=alpha)
for i in (0, 6):
    for j in (0, 6):
        for k in (0, 6): cube_lines((i, j, k), 6, '#b9b2a2', 0.8, 0.8)
cube_lines((0, 0, 0), 12, INK, 2.0, 1.0)
A3 = [(3,3,3),(3,-3,-3),(-3,3,-3),(-3,-3,3)]
for cpos, sg, col in [((3,3,3), 1, BLUE), ((9,9,9), -1, RED)]:
    T = [(cpos[0]+sg*a[0], cpos[1]+sg*a[1], cpos[2]+sg*a[2]) for a in A3]
    gasket(ax, T, 1, col, 0.3)
seats = [(x, y, z) for x in (0, 6, 12) for y in (0, 6, 12) for z in (0, 6, 12) if ((x + y + z) // 6) % 2 == 1]
for p in seats: ax.scatter(*p, s=70, color=GOLD, edgecolor='#7a5c0e', linewidths=1, depthshade=False)
ax.set_title('図3-8　電子が渡り歩く立方格子（一辺 12、太線）は、\nギャスケットが嵌る立方体（一辺 6、細線）の 2 倍。\n8 つの小さな立方体のうち 2 つにギャスケット、席（金）は一つおきの角', fontsize=11)
fig.savefig('fig/book6_03_fig6_scale.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)
print('ok3')
