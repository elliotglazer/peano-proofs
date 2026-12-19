"""Independent continuation of hs_fusion.py from its surviving table.
Run with python -B -X utf8 hs_kernel.py. See HSKernel and HSMatch.
Needs NumPy, hs_fusion.py, hs_twists.py and hs_image.py with small_images.
"""

import hs_fusion as f
from hs_fusion import z, v, u0, u1, u2, t, s, p, b, closed, basis, check
from itertools import product
from collections import Counter
from fractions import Fraction
import numpy as np

M = dict(f.groups())[(1,0,0,0,10)]
f.arrays(M)
C, iv, ordr = f.C, f.iv, f.ordr
P = list(range(512))
Y = closed(2,4,24,40,448)
F = closed(4,8,128)
Q2 = closed(8,32,128,320)
Q3 = closed(4,24,64,384)
T = f.labelset(1,0)
Z = f.cn(Y)
W = [0,1,2,3]


def mul(u, v):
    return v.translate(u+bytes(256-len(u)))


def group(*xs):
    one = bytes(range(len(xs[0])))
    elts = [one]
    seen = {one}
    for x in elts:
        for g in xs:
            y = mul(g,x)
            if y not in seen:
                seen.add(y)
                elts.append(y)
    return sorted(elts)


def inverse(x):
    return bytes(sorted(bytes(range(len(x))), key=x.__getitem__))


def conj(g, U):
    return frozenset(mul(inverse(g),mul(x,g)) for x in U)


def central(D, x):
    return {h for h in D if mul(h,x) == mul(x,h)}


# Symplectic space Y/Z(Y). Multiplication modulo Z(Y) adds the basis masks.
gs, rp = basis(Y,Z)
pos = np.full(512,-1,np.int32)
pos[M[rp[:,None],Z]] = np.arange(16)[:,None]
check(len(Y)==64 and set(Y)==set(Q2)&set(Q3))
check(all(pos[M[x,y]] == pos[x]^pos[y] for x,y in product(Y,repeat=2)))
edge = np.array([[int(M[x,y]==M[y,x]) for x in rp] for y in rp])


def act(g):
    return bytes(map(int,pos[C[g,rp]]))


V = {act(g) for g in Q2}
S = {act(g) for g in P}
sg = act(s)
check(len(V)==4 and len(S)==8 and act(68)==sg)
check(len(group(act(b)))==4 and len(group(sg))==2 and len(group(act(b),sg))==8)
check(len(group(mul(act(b),sg)))==2)


def symp(a):
    n = len(a)
    if n==16:
        yield bytes(a)
        return
    for y in range(1,16):
        if y not in a and edge[n,:n].tolist()==edge[y,a].tolist():
            yield from symp(a+[w^y for w in a])


def groups120():
    G = list(symp([0]))
    check(len(G)==len(set(G))==720 and S <= set(G))
    N = [x for x in G if conj(x,V)==V]
    B = [x for x in N if len(group(x))==3]
    check(len(N)==48 and len(B)==8)
    small = {tuple(group(*S,x)) for x in B}
    check(len(small)==1)
    D0, = small
    check(len(D0)==24 and len(central(D0,sg))==4)
    Dlist = set()
    orders = set()
    for g in G:
        D = group(act(b),sg,B[0],g)
        orders.add(len(D))
        if len(D)==120:
            Dlist.add(tuple(D))
    check(orders=={24,48,120,720} and len(Dlist)==2)
    for D in Dlist:
        fours = list({conj(g,V) for g in D})
        check(len(fours)==5)
        check(len({tuple(fours.index(conj(g,L)) for L in fours) for g in D})==120)
        odd = [x for x in D if len(group(x)) in (3,5)]
        check(len(odd)==44 and all(all(g[i]!=i for i in range(1,16)) for g in odd))
        A = set(group(*odd))
        check(len(A)==60 and V <= A and len({g[1] for g in A})==15)
        check(A&S==V and len(central(D,sg))==12 and len({g[pos[v]] for g in D})==15)
        check(len({conj(g,{next(iter(V-{bytes(range(16))}))}) for g in A if conj(g,V)==V})==3)
        check(len([x for x in D if x[pos[v]]==pos[v]])==8)
    print('symplectic orders',sorted(orders),'admissible enlargements',len(Dlist))
    return Dlist


def quotient():
    rep = np.min(M[:,Z],axis=1)
    Q = set(rep[Q2])
    A = set(rep[Y])
    inv = {x for x in Q if rep[M[x,x]]==0}
    center = {x for x in Q if all(rep[C[g,x]]==x for g in Q)}
    D = (inv-A)|center
    check(len(Q)==64 and len(A)==len(D)==16 and len(center)==4)
    check(A&D==center and A|D==inv)
    check(all(rep[M[x,y]] in D and rep[M[x,y]]==rep[M[y,x]] for x,y in product(D,repeat=2)))
    check(all({g for g in Q if rep[C[g,x]]==x}==D for x in D-center))
    check(all(set(rep[C[Y,x]]) == {g for g in D if act(g)==act(x)} for x in D-center))
    counts = Counter(int(rep[M[M[iv[x],iv[y]],M[x,y]]]) for x in A-{0} for y in D-center)
    check(counts[0]==36 and set(counts)==center and all(counts[i]==48 for i in center-{0}))
    print('quotient mixed',sorted(counts.items()))


def pairs(Dlist):
    inv = [x for x in P if ordr[x]==2]
    left = [x for x in inv if T[x]]
    right = [x for x in inv if not T[x]]
    check(len(left)==40 and len(right)==47)
    check(all(not T[g] for g in Y if ordr[g]==2))
    check(all(len(set(pos[C[g,Y]]))==16 for g in P))
    for g in inv:
        CY = [x for x in Y if M[g,x]==M[x,g]]
        check(len(set(pos[CY]))>=2)
    check(all(C[6,h]==M[z,h] for h in P if h not in Q2))
    for q in S-{bytes(range(16))}:
        if len(group(q))==2:
            check(sum(act(x)==q for x in left)==8)
            check(sum(act(x)==q for x in right)==(0 if q in V else 8))
    for D in Dlist:
        syl = {conj(g,S) for g in D}
        check(len(syl)==15)
        number = {(x,y):sum(x in R and y in R for R in syl) for x,y in product(S,repeat=2)}
        counts = Counter()
        for x,y in product(left,right):
            a = M[x,y]
            if ordr[a]==1:
                continue
            w = a
            while M[w,w]:
                w = M[w,w]
            if w==z:
                counts[int(ordr[a])] += Fraction(15,number[act(x),act(y)])
        check(counts=={4:1120,8:5760})
    print('K, 2-power products',sorted(counts.items()))


def hmark(Dlist):
    import hs_twists as tw
    import hs_image as h
    table = tw.G
    invtab = {x:i for i,x in enumerate(table)}
    check(set(table)==h.P and len(invtab)==512)
    for i,x in enumerate(table):
        for j,y in enumerate(tw.basis):
            check(h.m(x,y)==table[M[i,1<<j]])
        if ordr[i]==2:
            check((x in h.T)==bool(T[i]) and (x in h.Z)!=bool(T[i]))
    check({table[x] for x in Y}==h.Y and {table[x] for x in W}==h.W)
    check({table[x] for x in range(128)}==h.R)
    check({table[x] for x in range(256)}==h.U0)
    Hs = closed(t,s,b,v)
    check({table[x] for x in Hs}==h.S)
    check(h.normal(h.N,{table[x] for x in F})==h.N)
    tt = {h.c(g,h.t) for g in h.N}
    check(len(tt)==24 and {table[M[s,u0]],table[M[t,z]]} <= tt)
    check(h.central(h.K,*h.sm.closure(h.Y)[0])==h.center(h.Y))
    # The kernel in K on Y/Z is exactly Y.
    Z0 = h.center(h.Y)
    check({x for x in h.K if all(h.com(x,l) in Z0 for l in h.sm.closure(h.Y)[0])}==h.Y)
    def induced(g):
        return bytes(int(pos[invtab[h.c(g,table[x])]]) for x in rp)
    check(tuple(group(*[induced(g) for g in h.kg])) in Dlist)
    # Check the field t choice by involution class and the local label totals.
    check(h.invol(h.H) <= h.T|h.Z and len(h.H&h.T)==148 and len(h.H&h.Z)==75)
    counts = Counter()
    for g,j in product(h.H&h.T,h.H&h.Z):
        w = h.m(g,j)
        y = h.one
        for i in range(1,65):
            y=h.m(y,w)
            if y==h.t:
                counts[2*i]+=1
                break
            if y==h.one:
                break
        else:
            raise ArithmeticError('H product order')
    check(counts=={2:75,6:960,10:720})
    print('marked model P and H mixed products',sorted(counts.items()))


def aut(images):
    f.change_basis(M,M,images)
    w = [0]
    for x in images:
        w += [int(M[i,x]) for i in w]
    check(all(T[x]==T[w[x]] for x in P))
    return np.array(w)


def matching(Dlist):
    w = aut([1,2,5,8,16,32,66,M[128,4],M[256,2]])
    check(set(w[Y])==set(Y))
    D,E = map(set,Dlist)
    check(conj(bytes(map(int,pos[w[rp]])),D)==E)
    al = aut([1,2,4,8,16,32,64,129,256])
    check(all(al[C[v,q]]==q for q in Y) and al[C[v,s]]==s and al[C[v,b]]==M[b,z])
    be = aut([1,2,4,8,16,M[t,z],64,128,M[b,u0]])
    check(len(F)==64 and f.phif(F)==[0,1,2,3,28,29,30,31] and len(f.cn(F))==64)
    check(f.normal(F)==set(P))
    check({g for g in range(256) if all(C[g,x]==x for x in [4,8,16])}==set(F))
    check({g for g in P if all(C[g,x]==x for x in f.phif(F))}==set(F))
    check(all(be[x]==x for x in F))
    check(len(closed(*F,b,s))==512 and M[M[s,b],M[s,b]]==0)
    check(M[M[b,b],M[b,b]]==z)
    check(len(closed(*F,b))==256)
    m = 28
    U = f.phif(F)
    # On Omega_1(F) use the basis z,v,m. Compute all commuting 3x3 matrices.
    check([m^j for j in W]==U[4:])
    cm = []
    for cols in product(U,repeat=3):
        w = dict(zip(U, [0,cols[0],cols[1],M[cols[0],cols[1]],
            cols[2],M[cols[2],cols[0]],M[cols[2],cols[1]],M[M[cols[2],cols[0]],cols[1]]]))
        if all(C[g,w[x]]==w[C[g,x]] for g in (s,b) for x in U):
            cm.append(cols)
    check(set(cm)=={(0,0,0),(z,v,m),(0,0,z),(z,v,m+1)})
    check(all(M[x,x] in W for x in range(32)) and M[p,p]==m)
    Ns=set()
    for a,d in product(F,repeat=2):
        B = M[b,a]
        R = M[s,d]
        BS = M[B,R]
        if M[R,R] or M[BS,BS] or M[M[B,B],M[B,B]]!=z:
            continue
        Ns.add((a,d))
    def con(k,a,g):
        return int(M[M[C[g,k],a],iv[k]])
    classes = {min((con(k,a,b),con(k,d,s)) for k in F) for a,d in Ns}
    check(len(Ns)==128 and classes=={(0,0),(0,4),(4,0),(4,4)})
    for a,d in classes:
        B = M[b,a]
        R = M[s,d]
        tp = M[M[B,B],iv[u0]]
        check(tp in {t,t+1} and T[tp] and bool(T[R])==bool(d))
    check(np.array_equal(al[be],be[al]))
    print('S5 interchange, cocycles',len(Ns),sorted(classes))


if __name__=='__main__':
    options = groups120()
    quotient()
    pairs(options)
    matching(options)
    hmark(options)
    print('kernel and amalgam replay OK')
