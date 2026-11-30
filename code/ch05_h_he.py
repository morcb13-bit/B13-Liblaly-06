# 第5章 水素とヘリウム ── 整数と加算と比較だけ
from itertools import combinations
def d2(p,q):
    s=0
    for a,b in zip(p,q):
        t=a-b; s+=t*t   # 自乗は整数の掛け算（加算の繰り返し）として扱う
    return s
def is_reg(T):
    ds=[d2(p,q) for p,q in combinations(T,2)]
    return all(x==ds[0] for x in ds) and ds[0]>0, ds[0]
# 検定1：一辺2の立方体の頂点8つから4つ選ぶ70通り
C=[(x,y,z) for x in (0,2) for y in (0,2) for z in (0,2)]
subs=list(combinations(C,4)); regs=[T for T in subs if is_reg(T)[0]]
print("検定1 4頂点の組",len(subs),"正四面体",len(regs))
A,B=regs
print("  A",A); print("  B",B)
print("  共有頂点",len(set(A)&set(B)),"合わせた頂点",len(set(A)|set(B)))
# 負の対照：正四面体でない組の補集合が正四面体になる数
nc=sum(1 for T in subs if not is_reg(T)[0] and is_reg(tuple(p for p in C if p not in T))[0])
print("  負の対照 非正四面体の補が正四面体",nc)
# 検定2：Aの辺とBの辺が交わる点（中点が一致）＝面の中心
mid=lambda p,q:tuple(a+b for a,b in zip(p,q))   # 2倍した中点
ma={mid(p,q) for p,q in combinations(A,2)}; mb={mid(p,q) for p,q in combinations(B,2)}
X=ma&mb; print("検定2 交点",len(X),sorted(X))
# 交点6つが作る正八面体：隣どうしの距離²
xs=sorted(X); print("  交点間の距離²",sorted({d2(p,q) for p,q in combinations(xs,2)}))
# 検定3：27点の格子 {0,1,2}^3 に置ける正四面体を一辺²ごとに数える
P=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
cnt={}
for T in combinations(P,4):
    ok,s=is_reg(T)
    if ok: cnt[s]=cnt.get(s,0)+1
print("検定3 27点の正四面体 一辺²:個数",dict(sorted(cnt.items())))
# 検定4：空いた手 ── Aを置いた後、残る頂点で作れる正四面体の数
for name,filled in (("H(Aのみ)",[A]),("He(A+B)",[A,B])):
    used=set().union(*map(set,filled)); free=[p for p in C if p not in used]
    hands=sum(1 for T in combinations(free,4) if is_reg(T)[0]) if len(free)>=4 else 0
    print("検定4",name,"空き頂点",len(free),"入る正四面体",hands)
