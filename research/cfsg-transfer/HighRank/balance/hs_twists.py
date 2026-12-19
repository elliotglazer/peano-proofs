"""Permutation marking of P for the K,N comparison. Run from balance.
    
P normal forms are binary integers with bits for z,v,u0,u1,u2,t,s,p,b,
in that factor order and least significant bit first.
Importing this file also imports the HS model utilities in hs_image.
G is the list of 512 elements in model coordinates. twists(i,j) returns a
dictionary with model permutation keys and model permutation images.
"""

from hs_image import (one,m,prod,c,com,inv,cen,sm,derived,central,t,v,z,
                      R,U0,L,S,D,P,T,check)

def marks():
    u=derived(central(L,v))
    s=min((u&D)-{one,z})
    b=next(x for x in sorted(S) if sm.order(x)==8 and c(s,x)==inv(x) and c(v,x)==m(x,z) and m(x,x) in D)
    u0=prod(t,b,b)
    for u1 in sorted(R):
        if m(u1,u1)!=v or c(s,u1)!=u1 or not all(com(k,u1) in (one,v) for k in sm.closure(R)[0]):
            continue
        u2=c(inv(b),u1)
        for p in sorted(U0-R):
            if not cen(p,[u0,u1,u2]):continue
            if m(p,p)!=prod(u0,u1,u2):continue
            if c(inv(p),t)!=prod(t,u1,u2) or c(inv(p),s)!=prod(s,u0,u2):continue
            if c(inv(b),p)!=prod(p,u1,v):continue
            return z,v,u0,u1,u2,t,s,p,b
    raise ArithmeticError('no marking')

def unpack(ms):
    g=[one]
    for x in ms:g += [m(y,x) for y in g]
    check(len(g)==512 and set(g)==P)
    return g

basis = marks()
G = unpack(basis)


def twists(i, j):
    check(i in (0,1) and j in (0,1))
    zz, vv, u0, u1, u2, tt, ss, pp, bb = basis
    if i: pp = m(pp,zz)
    if j: bb, tt = m(bb,u0), m(tt,zz)
    image = unpack((zz,vv,u0,u1,u2,tt,ss,pp,bb))
    ans = dict(zip(G,image))
    for x in G:
        check((x in T)==(ans[x] in T) and ans[ans[ans[ans[x]]]]==x)
        for y in basis:
            check(ans[m(x,y)] == m(ans[x],ans[y]))
    return ans


if __name__ == '__main__':
    for i in range(2):
        for j in range(2):
            alpha=twists(i,j)
            print(i,j,'fixed',sum(x==a for x,a in alpha.items()))
