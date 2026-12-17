"""Exact sparse-pair controls. Counting norms and sign representatives."""
from collections import defaultdict
from itertools import product
from fractions import Fraction as F
from fifth import lin, prod5, wt, verify


def rep(z):
    return min(z,prod5(-1,z))


def scalar(z):
    return rep(prod5(2,z))


def ratio(z,u):
    return min(wt(lin(z,u,t)) for t in range(1,5))


def forms(k,z,u):
    return tuple((z[i]*z[j]+u[i]*u[j])%5
                 for i in range(k) for j in range(i,k))


def exact(k):
    zz = [z for z in product(range(5),repeat=k) if any(z) and z==rep(z)]
    f = {z:1+sum((j+1)*u for j,u in enumerate(z))%7 for z in zz}
    groups = defaultdict(list)
    for z in zz:
        for u in zz:
            groups[forms(k,z,u)].append((z,u))
    M = sum(a*a for a in f.values())
    eq = bad = fourth = sparse = close = 0
    for key,pairs in groups.items():
        fourth += sum(f[z]*f[u] for z,u in pairs)**2
        sparse += sum(f[z]*f[u] for z,u in pairs if ratio(z,u)==1)**2
        close += sum(f[z]**2*f[u]**2 for z,u in pairs if ratio(z,u)==1)
        for z,u in pairs:
            for v,w in pairs:
                direct = z==v and u==w or z==w and u==v
                dual = scalar(z)==u and scalar(v)==w
                verify(direct or dual, "unexpected fourth-order identity")
                eq += 1
                bad += not direct
    verify(fourth <= 3*M**2 and sparse<=2*close, "pairing cost")
    if k>1:
        verify(bad and sparse>0,"control needs third pairing and near pairs")
    print("rank",k,"representatives",len(zz),"exact",eq,"third only",bad,
          "fourth",fourth,"sparse",sparse)


def partitions():
    k = 12
    base = tuple(i%5 for i in range(k))
    words = {lin(base, tuple(int(i==j) for i in range(k)),t)
             for j in range(k) for t in range(5)}
    words.update({tuple((u+v)%5 for u in base) for v in range(5)})
    words = sorted({rep(x) for z in words for x in (z,scalar(z))})
    f = {z: 1+sum((t+3)*v for t,v in enumerate(z))%17 for z in words}
    verify(all(wt(z)>=k/10 for z in f),"dense columns")
    mu = defaultdict(int)
    for z,x in f.items():
        for c in range(1,5):
            mu[prod5(c,z)]+=x*x
    M = sum(x*x for x in f.values())
    verify(sum(mu.values())==4*M,"symmetrization")
    p = sum(x*x*y*y for z,x in f.items() for v,y in f.items() if ratio(z,v)==1)
    diag = sum(a*a for a in mu.values())
    bysplit = 0
    enc = {z:sum(y<<(3*i) for i,y in enumerate(z)) for z in mu}
    for B in product((0,1),repeat=k):
        keep = sum(7<<(3*j) for j in range(k) if B[j])
        masses = defaultdict(int)
        highs = defaultdict(int)
        for z,x in mu.items():
            fiber = keep & enc[z]
            masses[fiber]+=x
            highs[fiber]=max(highs[fiber],x)
        U2 = sum(x*x for x in masses.values())
        cost = sum((x-highs[w])*x for w,x in masses.items())
        verify(cost<=U2-diag and U2<=(4*M)**2,"Cauchy step")
        bysplit += U2-diag
    count = sum(x*y*(1<<(k-wt(lin(z,u,-1)))) for z,x in mu.items()
                for u,y in mu.items() if z!=u)
    verify(bysplit==count, "uniform split collision formula")
    verify(F(count,1<<k)<=16*(p+F(M*M,2)), "near sum")
    # Even when all mass is one atom, coincident columns have a large
    # square cost, which must be removed from the nonexact comparison.
    atom = [prod5(c,base) for c in range(1,5)]
    raw = sum(F(1,1<<wt(lin(z,u,-1))) for z in atom for u in atom)
    right = 16*F(1,1<<wt(base))
    verify(raw>right and raw-4<=right, "diagonal correction")
    # At threshold one above wt(base), scaled copies are distinct and
    # close in raw distance, yet projective distance is zero.
    verify(raw-4 > 16*F(1,1<<(wt(base)+1)), "scalar separation")
    print("split",k,"vectors",len(f),"near",p,
          "symmetrized split error",F(count,1<<k))


def tail():
    verify(2**36>=11*8*10**8 and 2**36>80*10**8,"initial exponent")
    verify(1+1250*(625**2+625*2**157)<2**180, "outside cost")
    verify(625*2**156<2**180 and 625*2**163<2**180, "line costs")
    for t in range(17,300):
        bound = F(161*t,32)-F(t*t,16)
        verify(bound<102 and (t<100 or bound<=-t),"tail exponent")
    verify(16*2**144+83*2**102+1<=2**149, "sum by d")
    verify(2*64*2**149==2**156, "over d>D")
    print("tail costs verified")


if __name__=='__main__':
    for k in (1,2,3):
        exact(k)
    partitions()
    tail()
