"""Verify the paired columns and fixed simple node used in the order bounds."""
from exceptional import check, geck, minuscule

print("family node source destination coefficient")
for tag,i,a,b in (("G2",1,2,3), ("F4",0,4,5), ("E6",0,0,21), ("E7",0,0,44),
                  ("E8",0,14,22), ("2E6",1,0,10), ("3D4",2,10,0)):
    w,ops,P,d=(geck if tag in ("G2","F4","E8") else minuscule)(tag)
    def col(X,j):
        return {x:c for (x,y),c in X.items() if y==j}
    u,v=ops[i,1],ops[i,-1]
    s=u[b,a]
    check(s in (-1,1) and col(u,a)=={b:s} and col(v,b)=={a:s},'arrows')
    check(not col(u,b) and not col(v,a),'no further arrows')
    check((w[a][i],w[b][i])==(-1,1),'weights')
    for A in (u,v):
        check({(P[x],P[y]):d[x]*c*d[y] for (x,y),c in A.items()}==A,'fixed root')
    check(all(w[P[x]][i]==wx[i] for x,wx in enumerate(w)),'fixed torus')
    for sgn in (1,-1):
        check(all(w[x][i]-w[y][i]==2*sgn for x,y in ops[i,sgn]),'torus exponent')
    print(tag,i,a,b,s)
