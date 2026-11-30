# 第7章 必然性 ── 候補を全部並べて、残るものを数える
from itertools import permutations, product
# (1) 行の埋め方：周期ごとの三角形（1,2,2,3,3,4,4行）に、同じ型の行の順を当てはめる
SIZES=[1,2,2,3,3,4,4]
def madelung():
    sub=[(n,l) for n in range(1,8) for l in range(0,min(n,4))]
    sub.sort(key=lambda x:(x[0]+x[1],x[0])); out=[]
    for n,l in sub: out+= [l]*(2*(2*l+1))
    return out[:118]
M=madelung()
# 4行の三角形で使う行の順 order（1..4 の並べ替え）を決め、小さい三角形にはその中の行だけを同じ相対順で使う
hits=[]
for order in permutations([1,2,3,4]):
    seq=[]
    for t in SIZES:
        for r in order:
            if r<=t: seq+=[r-1]*(2*(2*r-1))
    if seq==M: hits.append(order)
print("(1) 行の順 4! =",24,"通りのうち、118席すべてが合うもの",len(hits),hits)
