# 第2章の静止図（描画の座標だけに浮動小数を使う。組と判定は ch02_angles.py の整数の結果）
import numpy as np, matplotlib, math
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
font_manager.fontManager.addfont(FONT)
plt.rcParams['font.family'] = font_manager.FontProperties(fname=FONT).get_name()
BG = '#f1eee7'; INK = '#2b2b2b'; RED = '#d9473b'; BLUE = '#3a86ff'; GR = '#9c968a'; TEAL = '#2ec4b6'

# ---------- 図2-1：梯子 ----------
fig, axs = plt.subplots(1, 4, figsize=(13, 4.2), facecolor=BG)
def panel(ax, P, title, sub, center=(0, 0), cube=None):
    ax.set_facecolor(BG); ax.set_aspect('equal'); ax.axis('off')
    if cube:
        for a, b in cube: ax.plot(*zip(a, b), color=GR, lw=0.8)
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            ax.plot(*zip(P[i], P[j]), color=GR, lw=0.8, ls='--')
    for p in P:
        ax.plot(*zip(center, p), color=INK, lw=2.2)
        ax.plot(*p, 'o', color=TEAL, ms=13, mec='#1b7f76')
    ax.plot(*center, 'o', color=RED, ms=9)
    ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.45, 1.55)
    ax.set_title(title, fontsize=12, color=INK)
    ax.text(0, -1.42, sub, ha='center', fontsize=10.5, color=INK)
panel(axs[0], [(-1, 0), (1, 0)], '点 2 個（1 次元）', '組 (−1, 1)　180°\nBeH$_2$')
panel(axs[1], [(math.cos(a), math.sin(a)) for a in (math.pi/2, math.pi/2 + 2*math.pi/3, math.pi/2 + 4*math.pi/3)], '点 3 個（2 次元）', '組 (−1, 2)　120°\nBH$_3$')
# 立方体の斜め投影
def pr(v):
    x, y, z = v; return (0.62*(x - 0.55*y), 0.62*(z - 0.35*y + 0.15*x))
C = [(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
cube = [(pr(a), pr(b)) for a in C for b in C if sum(x != y for x, y in zip(a, b)) == 1 and a < b]
T = [(1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1)]
panel(axs[2], [pr(v) for v in T], '点 4 個（3 次元）', '組 (−1, 3)　109.47°\nCH$_4$（第1章の立方体）', cube=cube)
panel(axs[3], [(math.cos(math.pi/2 + 2*math.pi*k/5), math.sin(math.pi/2 + 2*math.pi*k/5)) for k in range(5)], '点 5 個（4 次元）', '組 (−1, 4)　104.48°\nH$_2$O')
axs[3].text(0, 1.33, '4 次元の並びを平面に写した図', ha='center', fontsize=9, color='#6b665c')
fig.suptitle('図2-1　点を互いに等しく離して並べる梯子：点を 1 つ足すごとに次元が 1 つ上がり、腕の組は (−1, n)', fontsize=12.5, y=1.02)
fig.savefig('fig/book6_02_fig1_ladder.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)

# ---------- 図2-2：位相と影の角 ----------
def ang(c): return math.degrees(math.acos((2*c - 5)/(2*c + 10)))
fig, ax = plt.subplots(figsize=(8.4, 5.2), facecolor=BG); ax.set_facecolor(BG)
cs = np.linspace(0, 1, 400); ax.plot(cs, [ang(c) for c in cs], color=BLUE, lw=2.6)
for name, c, a, lab, col in [('H$_2$O', 1, 104.4776, 'c＝1', RED), ('CH$_4$', 0.625, 109.4712, 'c＝5/8', RED), ('平ら', 0, 120.0, 'c＝0', INK)]:
    ax.plot(c, a, 'o', ms=10, color=col, zorder=3)
    ax.annotate(f'{name}  {a}°\n{lab}', (c, a), xytext=(10, 4), textcoords='offset points', fontsize=10.5)
for name, c, a in [('NH$_3$', 0.82066, 106.769), ('H$_3$O$^+$', 0.45932, 111.95)]:
    ax.plot(c, a, 'o', ms=9, mfc='white', mec=RED, mew=2, zorder=3)
    ax.annotate(f'{name}  {a}°\n（記録に合わせて置いた位置）', (c, a), xytext=(10, -22), textcoords='offset points', fontsize=9.5, color='#6b665c')
ax.invert_xaxis(); ax.set_xlabel('c（4 次元目を落とす向きの位相、cos²θ）'); ax.set_ylabel('3 次元に見える H どうしの角（度）')
ax.set_ylim(103, 122); ax.grid(color='#ddd8cc')
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.set_title('図2-2　同じ 5 点の並びを、落とす向きだけ変えて 3 次元で見た角：組 (2c−5, 2c＋10)', fontsize=11.5)
fig.savefig('fig/book6_02_fig2_phase_curve.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)

# ---------- 図2-3：陽イオンは開く ----------
fig, ax = plt.subplots(figsize=(8.4, 4.6), facecolor=BG); ax.set_facecolor(BG)
rows = [('H$_2$O → H$_2$F$^+$（L殻）', 104.4776, 112.30, '予言'), ('H$_2$S → H$_2$Cl$^+$（M殻）', 92.11, 94.24, '予言'), ('NH$_3$ → H$_3$O$^+$', 106.769, 111.95, '予言の前に見ていた組')]
for i, (lab, a0, a1, note) in enumerate(rows):
    y = len(rows) - 1 - i
    ax.annotate('', xy=(a1, y), xytext=(a0, y), arrowprops=dict(arrowstyle='->', color=RED, lw=2.2))
    ax.plot(a0, y, 'o', color=INK, ms=9); ax.plot(a1, y, 'o', color=RED, ms=9)
    ax.text(a0, y - 0.32, f'{a0}°', ha='center', fontsize=9.5); ax.text(a1, y + 0.22, f'{a1}°', ha='center', fontsize=9.5, color=RED)
    ax.text(70.5, y, f'{lab}\n（{note}）', va='center', fontsize=10)
ax.set_xlim(70, 116); ax.set_ylim(-0.6, len(rows) - 0.3); ax.set_yticks([])
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.set_xlabel('H どうしの角（度、記録）')
ax.set_title('図2-3　席の並びが同じで、核の電荷だけが一つ多い組：中性（黒）から陽イオン（赤）へ角が開く', fontsize=11)
fig.savefig('fig/book6_02_fig3_cation_opens.png', dpi=140, facecolor=BG, bbox_inches='tight'); plt.close(fig)
print('ok')
