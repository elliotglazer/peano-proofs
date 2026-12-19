"""Bounded arithmetic in SevenPair, SevenRank, SevenAscent and SevenMixed.

Run with standard Python 3.  The tests below deliberately retain the
coefficient from conjugating a pair interchange through a twisted
translation.  An independent comparison tests all vectors, not just
the displayed generators of the five-space.
"""
from itertools import product

def check(ok):
    if not ok:
        raise ArithmeticError("unexpected seven-letter calculation")

def span(*basis):
    out = {0}
    for u in basis:
        out |= {v ^ u for v in out}
    return out

def apply(mat, x):
    y = 0
    for k,row in enumerate(mat):
        if x & (1<<k):
            y ^= row
    return y

def compose(a,b):
    return tuple(apply(a,x) for x in b)

def group(n,*gens):
    g = [tuple(1<<j for j in range(n))]
    for a in g:
        for b in gens:
            c = compose(b,a)
            if c not in g:
                g.append(c)
    return g

# The two label actions of SevenPair (2), including both alternatives.
for i,j in product(range(2),repeat=2):
    # Basis is t,e0,e1,r. e0=E12 and e1=E21.
    a = (3,2,12 ^ (3*i),8 ^ (2*i))
    b = (5,10 ^ (5*j),4,8 ^ (4*j))
    g = group(4,a,b)
    check(len(g)==(4 if i==j==0 else 6 if i==j else 12))
    if i==j==1:
        check(compose(a,compose(b,a))==(8,4,2,1))
    print("array",i,j,len(g),sorted({g0[0] for g0 in g}))

def qform(d0,d1,m0,m1):
    q = []
    for n in range(32):
        T,e,u,a,b = [(n>>j)&1 for j in range(5)]
        x = T*a ^ e*u ^ d0*e*b ^ m0*a*b
        y = T*b ^ e*u ^ d1*u*a ^ m1*a*b
        q.append(x+2*y)
    return q

def admissible(index, ds, q, incorrect=False):
    i = index
    j = 1-i
    d = ds[i]
    ei,ej,ri,rj = 2<<i,2<<j,8<<i,8<<j
    out = []
    for a,b,c,s in product(range(2),repeat=4):
        mat = [1,2,4,8,16]
        mat[0] ^= ei
        mat[3+i] ^= a*ei
        mat[3+j] ^= b*ei
        mat[1+j] ^= (1 if incorrect else 1-d)*ri ^ rj ^ c*ei ^ s
        mat = tuple(mat)
        if compose(mat,mat) != (1,2,4,8,16):
            continue
        for x in range(32):
            old = q[x]
            required = old ^ ((d*((old>>j)&1))<<i)
            if q[apply(mat,x)] != required:
                break
        else:
            out.append((''.join(map(str,(a,b,c,s))),mat))
    return out

def polar(q,x,y):
    return q[x^y]^q[x]^q[y]

def candidates(q):
    out = set()
    for x in range(1,32):
        fixed = [y for y in range(32) if not polar(q,x,y)]
        if not q[x] and len(fixed)==8 and sum(bool(q[v]) for v in fixed)==2:
            out.add(x)
    return out

rows = {}
wrong = []
for key in product(range(2),repeat=4):
    q = qform(*key)
    if all(admissible(i,key[:2],q,True) for i in range(2)):
        wrong.append(key)
    a,b = [admissible(i,key[:2],q) for i in range(2)]
    if not a or not b:
        continue
    check(len(a)==len(b)==1)
    (sa,A),(sb,B) = a[0],b[0]
    g = group(5,A,B)
    orbit = {m[0] for m in g}
    extra = candidates(q)-orbit
    check(len(g)==len(orbit) and orbit <= candidates(q))
    rows[key] = (q,A,B,g,orbit,extra)
    print("row", ''.join(map(str,key)),sa,sb,len(g), sorted(orbit),sorted(extra))

check(set(rows)=={(0,0,0,0),(0,0,1,1),(0,1,1,0),(1,0,0,1),(1,1,1,1)})
# Negative control. Omitting the extra delta_i term loses both twists.
check(set(wrong)=={(0,0,0,0),(0,0,1,1)})
for k in rows:
    d0,d1,m0,m1 = k
    q,A,B,g,orbit,extra = rows[k]
    sizes = [n for n in (len(g),2*len(g)) if n<=len(orbit | (extra-{2,4}))]
    check(sizes == ([6,12] if k==(0,0,1,1) else [len(g)]))
    if k==(0,0,1,1):
        choices = {x for x in extra if not polar(q,x,apply(A,x))
                   and not polar(q,x,apply(B,x))}
        check(choices=={8,16})
        check(compose(A,compose(B,A))==(25,4,2,16,8))
    for i,di in enumerate(k[:2]):
        if di:
            ei,rj,ri = 2<<i,8<<(1-i),8<<i
            f = (A,B)[i]
            fixed = {x for x in range(32) if apply(f,x)==x}
            check(fixed==span(ei,rj,1^ri))
            check({x^apply(f,x) for x in range(32)}==span(ei,rj))
            rad = {x for x in fixed if not any(polar(q,x,y) for y in fixed)}
            check(rad=={0,1^ri^((d0*d1)*ei)} and {q[x] for x in rad}=={0,1<<i})

q,A,B,g,orbit,extra = rows[0,1,1,0]
H = compose(compose(A,B),compose(A,B))
check(A==(3,2,29,8,18) and B==(5,10,4,8,20) and H==(16,2,4,8,1))
F = span(2,8,17)
D = span(2,8,17,4)
check(F == {x for x in range(32) if apply(A,x)==x})
check(D == {x for x in range(32) if apply(H,x)==x})
check({x for x in F if apply(B,x)==x} == span(8,17))
check(not D&orbit and orbit<=({1^x for x in F}|{5^x for x in F}))
for mask, expected in [(1,17),(2,10),(3,2)]:
    rad = {x for x in range(32)
           if all(bin(mask & polar(q,x,y)).count('1')%2==0 for y in range(32))}
    check(rad=={0,expected})

# SevenMixed (5) -- (8). K/U has basis t,b,fa,a, all involution lifts.
# U coordinates z=1, z'=2, e=4.
values = (2,5,1,6,1,1)
def lift_squares(coeffs):
    return [sumxor(v for v,(j,k) in zip(coeffs,
                ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)))
                if (x>>j)&1 and (x>>k)&1) for x in range(16)]
def sumxor(seq):
    val = 0
    for x in seq:
        val ^= x
    return val
sq = lift_squares(values)
check({x for x in range(1,16) if not sq[x]}=={1,2,4,8,15})
for p,q0,l,m in [(2,4,15,2),(4,2,15,5),(15,2,4,6)]:
    check(sq[1^p]==sq[q0^l]==m)
check(sumxor([2,5,6])==1 and len(span(2,5,6))==8)
print("K/U singular", sorted(x for x in range(1,16) if not sq[x]))

# SevenMixed (15). Coordinates T,J,P,Q and e,a,w in the range.
pairq = lift_squares((0,1,4,6,0,0))
red = (1,3,4,12)
for x in red:
    perpendicular = {y for y in range(16) if not polar(pairq,x,y)}
    check(perpendicular == (span(1,2) if x<4 else span(4,8)))
check(all(any(polar(pairq,x,y)&4 for y in red) for x in range(1,16)))
g1,j1 = (3,2,12,8),(4,8,1,2)
for y in group(4,g1,j1)[1:]:
    check({apply(y,x) for x in red}==set(red))
    check(all(apply(y,x)!=x for x in red))
    check({x for x in range(16) if apply(y,x)==x}
          =={x^apply(y,x) for x in range(16)})
check(all(polar(pairq,apply(j1,x),apply(j1,y))==
          apply((1,2,6),polar(pairq,x,y)) for x in range(16) for y in range(16)))
print("pair geometry and transfer tests pass")
