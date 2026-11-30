# 第5章 二つのギャスケットの星型八面体 ── 体積は6倍した整数（行列式）で数える
def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def v6(p,q,r,s):
    d=det(tuple(q[i]-p[i] for i in range(3)),tuple(r[i]-p[i] for i in range(3)),tuple(s[i]-p[i] for i in range(3)))
    return d if d>0 else -d
A=[(0,0,0),(0,2,2),(2,0,2),(2,2,0)]; B=[(0,0,2),(0,2,0),(2,0,0),(2,2,2)]
cube=48
vA=v6(*A); vB=v6(*B)
# 角の小さい正四面体（1段目の部品）
def corner(T,k):
    p=T[k]; return [p]+[tuple((p[i]+q[i])//1 if False else p[i]+(q[i]-p[i])//2 for i in range(3)) for j,q in enumerate(T) if j!=k]
capsA=[corner(A,k) for k in range(4)]; capsB=[corner(B,k) for k in range(4)]
vcap=v6(*capsA[0])
# 芯の正八面体：中心(1,1,1)と面の中心6つ → 8つの小四面体
F=[(1,1,0),(1,1,2),(1,0,1),(1,2,1),(0,1,1),(2,1,1)]
core=0
for sx in (0,2):
  for sy in (0,2):
    for sz in (0,2):
      core+=v6((1,1,1),(1,1,sz),(1,sy,1),(sx,1,1))
gA=vA-core
print("6倍の体積：立方体",cube,"A",vA,"B",vB,"芯の正八面体",core,"角の小四面体",vcap)
print("1段のギャスケットA = A−芯 =",gA,"= 角4つ",4*vcap)
star=vA+vB-core
print("星型八面体 A∪B =",star,"= 芯",core,"+ 角8つ",8*vcap)
print("二つのギャスケットの和 =",2*gA,"= 星 − 芯 =",star-core)
# 角8つがどの小立方体（一辺1）に入るか
def cell(T):
    return tuple(min(p[i] for p in T) for i in range(3))
cA=[cell(T) for T in capsA]; cB=[cell(T) for T in capsB]
print("Aの角の小立方体",cA); print("Bの角の小立方体",cB)
print("重なる小立方体",len(set(cA)&set(cB)),"使う小立方体",len(set(cA)|set(cB)))
# k段：一辺1の小立方体の番地。Aは各桁の重みが偶数、Bは奇数
def cells(k,par):
    out=set()
    def rec(lv,o,h):
        if lv==k: out.add(o); return
        for d in [(0,0,0),(0,1,1),(1,0,1),(1,1,0)] if par==0 else [(0,0,1),(0,1,0),(1,0,0),(1,1,1)]:
            rec(lv+1,tuple(o[i]+d[i]*h for i in range(3)),h//2)
    rec(0,(0,0,0),2**(k-1)); return out
for k in range(1,5):
    a=cells(k,0); b=cells(k,1)
    print("段",k,"小立方体",8**k,"A",len(a),"B",len(b),"共有",len(a&b),"空き",8**k-len(a|b))
