"""Finite controls for R 15772–15997.  No external libraries.

Test in Z[i], alpha=2+i, beta_j=i^j alpha^j.  Complete splitting gives
the maps to Z/(5^j) used below.  The small modulus tests the algebra only.
"""
from itertools import product
from collections import Counter

q = 5
N = 3
M = q**N
omega, = [a for a in range(3, M, q) if (a*a+1) % M == 0]
# beta_1 = -1+2i, beta_2 = -3-4i, beta_3 = 11-2i
beta = [(1,0), (-1,2), (-3,-4), (11,-2)]
for j, (a,b) in enumerate(beta):
    assert a*a+b*b == q**j
    if j < N:
        assert beta[j+1] == (-a-2*b, 2*a-b)
d = [(a+omega*b) % M for a,b in beta]
assert d == [1,10,100,0]
print("i modulo alpha^3",omega,"balanced generator classes",d)
t = range(q)
coeff = [v//q**j % q for j,v in enumerate(d[:-1])]
inv = [pow(c,-1,q) for c in coeff]
digits = [None]*M
for a,b,c in product(t,repeat=3):
    v = (a+d[1]*b+d[2]*c)%M
    assert digits[v] is None
    digits[v] = a,b,c
assert all(x is not None for x in digits)
assert len({d[1]*s%M for s in range(M)}) == 25  # a nonunit transition
print("endpoint bijection",len(digits),"transition image sizes",M,25)
# For all old labels, including each possible current and future signal,
# force two initial shares arbitrary. At the next level fix their first
# digits as well. Check the other endpoint digit against direct reduction.
n = wrong_divisor = wrong_sign = 0
carry_inputs = set()
def recover(x,y):
    """Divide x+iy by the last balanced generator, exactly."""
    u, v = x*11-y*2, x*2+y*11
    assert u % M == v % M == 0
    u,v = u//M,v//M
    assert (11*u+2*v, -2*u+11*v) == (x,y)
    return u,v

prefix1 = {}
prefix2 = {}
for y0,y1,o1,o2 in product(t,repeat=4):
    y = y0 + d[1]*y1
    Y = y0 - y1, 2*y1
    assert y % M == (Y[0]+omega*Y[1]) % M
    w = (y-d[1]*o1-d[2]*o2)%M
    wx, wy = Y[0]+o1+3*o2, Y[1]-2*o1+4*o2
    assert w == (wx+omega*wy)%M
    # Possible totals of all three shares. Include every actual carry.
    for s in range(w,3*(M-1)+1,M):
        carry_inputs.add((wx-s,wy))
    for a0,b0 in product(t,repeat=2):
        c0=(y0-a0-b0)%q
        f1 = y - a0-b0-c0
        assert f1%q == 0
        C1 = (f1//q)*inv[1]%q
        assert prefix1.setdefault((y0,y1,a0,b0),(c0,C1)) == (c0,C1)
        for a1,b1 in product(t,repeat=2):
            c1=(C1-o1-a1-b1)%q
            f2 = f1 - d[1]*(o1+a1+b1+c1)
            assert f2%(q*q) == 0
            C2 = (f2//(q*q))*inv[2]%q
            assert prefix2.setdefault((y0,y1,a0,b0,o1,a1,b1),(c1,C2)) == (c1,C2)
            partial=a0+b0+d[1]*(a1+b1)
            for a2,b2 in product(t,repeat=2):
                other=(w-partial-d[2]*(a2+b2))%M
                c2=(C2-o2-a2-b2)%q
                assert digits[other] == (c0,c1,c2)
                n += 1
            wrong_divisor += q*q*(C2 != (f2//(q*q))%q)
            wrong_sign += q*q*((C2-o2)%q != (C2+o2)%q)
assert n == q**4*M**2
assert len(prefix1) == q**4 and len(prefix2) == q**7
assert wrong_divisor and wrong_sign
print("label and share choices",n)
print("independent prefix keys",len(prefix1),len(prefix2))
print("exact final carries",len({recover(x,y) for x,y in carry_inputs}))
print("wrong second-digit offsets without unit",wrong_divisor)
print("wrong second-digit offsets with plus sign",wrong_sign)
# Equivariance under representative shifts, including half ties.
grid=range(-7,8)
count=0
for i,k in product(grid,grid):
    assert (i+2*k+1)//2 == (i+1)//2+k
    count+=1
assert round(3/2) != round(1/2)+1
print("translation tests",count,"ties-to-even negative control detected")

