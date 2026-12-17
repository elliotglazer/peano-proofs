"""A polar on a subgroup which does not extend as a bilinear form to the ambient group."""
from itertools import product

if not __debug__:
    raise SystemExit("enable assertions")

G=tuple(product(range(4),range(2)))
V=tuple(product(G,G))
S=tuple((a,b) for a,b in V if not a[0]%2)
zero=(0,0)
K={x for x in G if not x[0]%2}
def projection(x):
    return tuple(a%2 for a,b in x)
def ell(x,y):
    # 4 times the ambient pairing
    return sum(a*c+2*b*d for (a,b),(c,d) in zip(x,y))%4
def polar(x,y):
    # 4 times the polar of q(a,b;c,d)=a*d/4 for even a
    return (x[0][0]*y[1][1]+x[1][1]*y[0][0])%4

R={(x,y) for x in S for y in V if all(ell(y,z)==polar(x,z) for z in S)}
L={x for x,y in R if projection(x)==projection(y)==(0,0)}
assert {x[1] for x in S}==set(G)
assert {x[1] for x in S if not any(projection(x))}==K
assert {x[1] for x in L}<K
def compress_early():
    return {(projection(x)[0],projection(y)[0]) for x,y in R if x[1]==zero}
def compress_late():
    return {(projection(x)[0],projection(y)[0]) for x,y in R if not projection(x)[1]}
assert compress_early()=={(0,0)}
assert compress_late()=={(0,0),(0,1)}
print("horizontal subgroup",len(S),"annihilator",len(R)//len(S),"K",len(K),"L",len(L))
print("kernel projections",sorted(K),sorted({x[1] for x in L}))
print("compress before projection",sorted(compress_early()))
print("compress after projection",sorted(compress_late()))
