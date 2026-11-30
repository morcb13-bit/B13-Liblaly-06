# 第7章 1層のヘリウムから4層目の118番まで ── 三角形の行に A・B を座らせる
# 層k の三角形は k 行。行r には小三角形が 2r−1 個（上向き r・下向き r−1）。小三角形1つに A と鏡の B。
# 周期：層1は1枚、層2〜4は鏡の対で2枚ずつ → 1,2,2,3,3,4,4 行の三角形が7枚
SIZES=[1,2,2,3,3,4,4]
def seats(rule):
    out=[]   # (周期, 行, 小三角形の番号, A/B)
    for p,t in enumerate(SIZES,1):
        rows=[1]+(list(range(t,1,-1)) if rule=="頂→底→上" else list(range(2,t+1)))
        for r in rows:
            for ab in "AB":
                for j in range(2*r-1): out.append((p,r,j,ab))
    return out
cells=sum(2*r-1 for t in SIZES for r in range(1,t+1))
print("小三角形",cells,"席",2*cells)
for t in (1,2,3,4): print(" 層",t,"一枚の小三角形",sum(2*r-1 for r in range(1,t+1)))
# [知識] 照合用：n+l が小さい順、同じなら n が小さい順（マーデルングの規則）
def madelung():
    sub=[(n,l) for n in range(1,8) for l in range(0,min(n,4))]
    sub.sort(key=lambda x:(x[0]+x[1],x[0])); out=[]
    for n,l in sub:
        for _ in range(2*(2*l+1)): out.append(l)
    return out[:118]
M=madelung()
for rule in ("頂→底→上","頂→上→底（負の対照）"):
    S=seats("頂→底→上" if rule=="頂→底→上" else "x")
    L=[r-1 for (_,r,_,_) in S]   # 行r ↔ l=r−1 は観察者側の名札
    bad=[z+1 for z in range(118) if L[z]!=M[z]]
    print(rule,"席",len(S),"食い違い",len(bad),bad[:8])
# 周期の終わり
ends=[];acc=0
for t in SIZES: acc+=2*sum(2*r-1 for r in range(1,t+1)); ends.append(acc)
print("周期の終わりの番号",ends)
