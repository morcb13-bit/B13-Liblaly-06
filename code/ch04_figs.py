# 第4章の静止図（描画の座標だけに浮動小数。数は ch04_states.py の整数の結果）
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
def gasket(ax, T, d, col, alpha=0.28):
    for c in cells(T, d):
        faces = [[c[i] for i in f] for f in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]]
        ax.add_collection3d(Poly3DCollection(faces, facecolor=col, alpha=alpha, edgecolor=col, lw=0.6))
def box(ax, o, s, col, lw, alpha):
    C = [(o[0]+i, o[1]+j, o[2]+k) for i in (0, s) for j in (0, s) for k in (0, s)]
    for a in C:
        for b in C:
            if a < b and sum(x != y for x, y in zip(a, b)) == 1: ax.plot(*zip(a, b), color=col, lw=lw, alpha=alpha)

O = [(0,0,0),(4,4,0),(4,0,4),(0,4,4)]
Opts = {tuple(round(x) for x in p) for c in cells(O, 2) for p in c}
EX = [('固体：面（分け合う頂点 3）', [(4,2,2),(2,4,2),(2,2,4),(4,4,4)], '自分の立方体の空いた小立方体に収まる（a）'),
      ('液体：辺（分け合う頂点 2）', [(3,3,2),(1,5,2),(1,3,4),(3,5,4)], '小立方体の境目にまたがり、立方体の外へ出る（c）'),
      ('気体：点（分け合う頂点 1）', [(3,3,2),(5,5,2),(5,3,4),(3,5,4)], '小立方体の境目にまたがり、立方体の外へ出る（c）')]
fig = plt.figure(figsize=(15.5, 5.8), facecolor=BG)
for i, (title, H, note) in enumerate(EX):
    ax = fig.add_subplot(1, 3, i+1, projection='3d')
    ax.set_xlim(-0.2, 5.4); ax.set_ylim(-0.2, 5.4); ax.set_zlim(-0.2, 5.4); ax.set_box_aspect((1,1,1)); ax.set_axis_off(); ax.view_init(elev=22, azim=-55); ax.set_facecolor(BG)
    for a in (0, 2):
        for b in (0, 2):
            for c in (0, 2): box(ax, (a, b, c), 2, '#d6d0c3', 0.6, 0.9)
    box(ax, (0,0,0), 4, INK, 1.6, 0.9)
    gasket(ax, O, 2, RED, 0.16)
    gasket(ax, H, 1, BLUE, 0.35)
    for v in H:
        if v in Opts: ax.scatter(*v, s=120, color=PUR, edgecolor='white', linewidths=1, depthshade=False)
    ax.set_title(title, fontsize=12.5)
    ax.text2D(0.5, 0.02, note, transform=ax.transAxes, ha='center', fontsize=9.8)
fig.suptitle('図4-1　酸素（赤、2 段）に付いた水素（青、1 段）が、面・辺・点とほどける。紫は分け合う頂点（3→2→1）。\n太線は酸素の立方体、細線は一辺 2 の小さな立方体', fontsize=12, y=1.02)
fig.savefig('fig/book6_04_fig1_three_states.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)

# 図4-2：検定3
fig, ax = plt.subplots(figsize=(8.6, 4.2), facecolor=BG); ax.set_facecolor(BG)
rows = [('面（固体）', 4, 0, 0), ('辺（液体）', 0, 12, 30), ('点（気体）', 0, 28, 66)]
for y, (lab, a, b, c) in enumerate(rows):
    n = a + b + c; left = 0
    for val, col, name in [(a, TEAL, '自分の空いた小立方体（a）'), (b, GOLD, '隣の小立方体（b）'), (c, RED, '境目にまたがる（c）')]:
        if val:
            ax.barh(y, val / n, left=left, color=col, edgecolor='white', label=name if y == (0 if col == TEAL else 1) else None)
            ax.text(left + val / n / 2, y, f'{val}', ha='center', va='center', color='white', fontsize=11)
            left += val / n
ax.set_yticks(range(3)); ax.set_yticklabels([r[0] for r in rows]); ax.invert_yaxis(); ax.set_xticks([])
for s_ in ('top', 'right', 'bottom'): ax.spines[s_].set_visible(False)
ax.legend(frameon=False, ncol=3, loc='upper center', bbox_to_anchor=(0.5, -0.05), fontsize=9.5)
ax.set_title('図4-2　検定3：水素のギャスケットを一辺 2 の小さな立方体の番地で読む（置き場 4・42・94）', fontsize=11)
fig.savefig('fig/book6_04_fig2_split.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)
print('ok')

# 図4-4：はみ出した水素がスッポリ嵌る一辺 1 の立方格子
import json
ex = json.load(open('/tmp/ch04_vol_ex.json'))
fig = plt.figure(figsize=(16.5, 6.2), facecolor=BG)
def cubefill(ax, lo, col, alpha):
    x, y, z = lo
    V = [(x+i, y+j, z+k) for i in (0,1) for j in (0,1) for k in (0,1)]
    F = [[V[0],V[1],V[3],V[2]],[V[4],V[5],V[7],V[6]],[V[0],V[1],V[5],V[4]],[V[2],V[3],V[7],V[6]],[V[0],V[2],V[6],V[4]],[V[1],V[3],V[7],V[5]]]
    ax.add_collection3d(Poly3DCollection(F, facecolor=col, alpha=alpha, edgecolor='#7a5c0e', lw=0.6))
for i, (key, title) in enumerate([('solid', '固体（面）：占める立方体 64'), ('liquid', '液体（辺）：占める立方体 {n}'), ('gas', '気体（点）：占める立方体 {n}')]):
    H1, H2, outs = ex[key]
    ax = fig.add_subplot(1, 3, i+1, projection='3d')
    ax.set_xlim(-2.5, 6.5); ax.set_ylim(-2.5, 6.5); ax.set_zlim(-2.5, 6.5); ax.set_box_aspect((1,1,1)); ax.set_axis_off(); ax.view_init(elev=24, azim=-55); ax.set_facecolor(BG)
    box(ax, (0,0,0), 4, INK, 1.8, 1.0)
    for a in range(4):
        for b in range(4):
            for c in range(4): pass
    gasket(ax, O, 2, RED, 0.14)
    for u in outs: cubefill(ax, u, GOLD, 0.45)
    gasket(ax, [tuple(v) for v in H1], 1, BLUE, 0.45); gasket(ax, [tuple(v) for v in H2], 1, BLUE, 0.45)
    ax.set_title(title.format(n=64 + len(outs)), fontsize=12.5)
    ax.text2D(0.5, 0.03, f'酸素の立方体 64 ＋ はみ出した一辺 1 の立方体 {len(outs)}（金）', transform=ax.transAxes, ha='center', fontsize=10)
fig.suptitle('図4-4　はみ出した水素は、一辺 1 の小さな立方体（金）にスッポリ嵌まる。同じ水分子でも、占める立方体は 64（固体）から増えていく\n（数え上げ：液体 68〜72、平均約 69.7。気体 64〜72、平均約 71.0）', fontsize=11.5, y=1.02)
fig.savefig('fig/book6_04_fig3_volume.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)
print('ok4')
