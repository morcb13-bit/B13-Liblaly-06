# 第6章 段を増やすことと次元を増やすこと ── 整数と加算と比較だけ
from itertools import product
EV=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]; OD=[(0,0,1),(0,1,0),(1,0,0),(1,1,1)]
def digits(c,k):  # 小立方体の番地を桁ごとの3ビットに
    return [tuple((c[i]>>(k-1-j))&1 for i in range(3)) for j in range(k)]
def pvec(c,k):    # 桁ごとの 1 の数の偶奇 → k個の0/1
    return tuple(sum(d)%2 for d in digits(c,k))
print("[1] 割った回数 k の小立方体 8^k を、桁ごとの偶奇（k個の0/1）で分ける")
for k in range(1,6):
    cls={}
    for c in product(range(2**k),repeat=3):
        p=pvec(c,k); cls[p]=cls.get(p,0)+1
    sizes=sorted(set(cls.values()))
    print(f"  k={k} 小立方体 {8**k:6d}  組の数 {len(cls):3d} (=2^k {2**k})  各組の大きさ {sizes} (=4^k {4**k})",
          " A=全0の組",cls.get((0,)*k),"B=全1の組",cls.get((1,)*k))
# [2] k=1 の偶奇は、4次元に持ち上げたときの w と同じか
C3=list(product((-1,1),repeat=3)); neg=lambda p:sum(1 for v in p if v<0)
same=True
for p in C3:
    w=1 if neg(p)%2==0 else -1                 # 4次元：A に +1、B に −1
    c=tuple(0 if v<0 else 1 for v in p)        # 同じ頂点を 0/1 の番地で
    par=sum(c)%2
    # −1 の数の偶奇と 1 の数の偶奇は 3 が奇数なので逆になる → A は 1 の数が奇数側 … 向きだけの違いを確かめる
    same &= ((w==1)==(par==1))
print("[2] k=1 の偶奇の座標と 4次元の w が、向きを除いて一致",same)
# [3] 3次元のままでは、段を増やしても点の共有は残る
def gasket_pts(k,par):
    pts=set()
    def rec(lv,o,h):
        if lv==k:
            for v in (EV if par==0 else OD): pts.add(tuple(o[i]+v[i] for i in range(3)))
            return
        for d in (EV if par==0 else OD): rec(lv+1,tuple(o[i]+d[i]*h for i in range(3)),h//2)
    rec(0,(0,0,0),2**(k-1)); return pts
print("[3] 3次元のままの共有点（体積の共有は k≥1 で 0）")
for k in range(1,6):
    a=gasket_pts(k,0); b=gasket_pts(k,1); s=len(a&b)
    print(f"  k={k} A {len(a)} B {len(b)} 共有点 {s}  6(2^k−1)={6*(2**k-1)}")
# [4] 偶奇の座標を k 個足すと、共有点は 0 になるか
print("[4] 点に、それを持つ小四面体の偶奇の座標を k 個足した (3+k) 次元での共有点")
for k in range(1,5):
    def lifted(par):
        out=set()
        def rec(lv,o,h,pv):
            if lv==k:
                for v in (EV if par==0 else OD): out.add(tuple(o[i]+v[i] for i in range(3))+pv)
                return
            for d in (EV if par==0 else OD): rec(lv+1,tuple(o[i]+d[i]*h for i in range(3)),h//2,pv+(sum(d)%2,))
        rec(0,(0,0,0),2**(k-1),()); return out
    a=lifted(0); b=lifted(1)
    print(f"  k={k} 次元 {3+k}  共有点 {len(a&b)}")
