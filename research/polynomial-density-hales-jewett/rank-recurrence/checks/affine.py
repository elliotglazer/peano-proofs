"""RR-T1. Exhaust small conditional waves and nonsymmetric inverse edits.

Python 3.9+, standard library. Integers throughout,
with fourth roots written as Gaussian integer pairs.
"""
from collections import Counter, defaultdict
from itertools import product
from math import gcd

def check(ok):
    if not ok:
        raise ValueError("failed exact identity")


def z4_profile():
    # Amplitudes without their common normalization. The proof is homogeneous.
    E = tuple(product(range(4), repeat=2))
    E2 = tuple(product(range(2), repeat=2))
    def rotate(z,k):
        x,y=z
        return ((x,y),(-y,x),(-x,-y),(y,-x))[k%4]
    def isum(term):
        x=y=0
        for w,k in term:
            a,b=rotate((w,0),k)
            x+=a
            y+=b
        return x,y
    def add(z,w):
        return z[0]+w[0],z[1]+w[1]
    vectors = tuple(product(E, E))
    c = {(u, r): (u[0]*u[1] + 2*u[1]*r[0] - 3*r[1] + r[0]*r[1] + 1) % 7 - 3
         for u, r in vectors}
    def dot(r, s):
        return r[0]*s[0] + r[1]*s[1]
    def sq(z):
        return z[0]*z[0]+z[1]*z[1]
    def mod2(r):
        return tuple(i % 2 for i in r)
    f = {(r,z): sq(isum((c[u,r],dot(z,u)) for u in E)) for r,z in vectors}
    for r in E:
        check(sum(f[r,z] for z in E) == 16*sum(c[u,r]**2 for u in E))
    kappa = 96
    pairs = Counter((mod2(r),mod2(z)) for (r,z),val in f.items() if val >= kappa)
    bad_beta = 0
    proper_sq = 0
    comparisons = 0
    for a,b,d in product(range(4), repeat=3):
        def off(r):
            return a*r[0]+b*r[1], b*r[0]+d*r[1]
        diag = 2*a,2*d
        P = {}
        for u,r in vectors:
            x,y = u
            z,w = r
            P[u,r] = a*(x*z+2*x*x) + b*(x*w+y*z) + d*(y*w+2*y*y)
        for h in E:
            A = {}
            raw = {}
            for r in E:
                z = tuple((x+y+t) % 4 for x,y,t in zip(h,off(r),diag))
                z0 = tuple((x+y) % 4 for x,y in zip(h,off(r)))
                raw[r] = isum((c[u,r], P[u,r]+dot(h,u)) for u in E)
                A[r] = sq(raw[r])
                check(A[r] == f[r,z])
                bad_beta += (A[r] != f[r,z0])
                comparisons += 1
            # Average over all v in (C'^perp)^2 for C'=2C. A lift of h
            # on H^2 has first coordinate 0. Its other representatives
            # occur as v ranges over the first coordinates in Z4^2.
            loose = defaultdict(int)
            for h2 in E:
                if mod2(h) != mod2(h2):
                    continue
                coeff = {r: isum((c[u,r], P[u,r]+dot(h2,u))
                                for u in E) for r in E}
                for w in E:
                    proj = defaultdict(lambda:(0,0))
                    for r in E:
                        proj[mod2(r)] = add(proj[mod2(r)],rotate(coeff[r],dot(w,r)))
                    for t in E2:
                        loose[t] += sq(proj[t])
            for t in E2:
                zbar = mod2(tuple(x+y for x,y in zip(h,off(t))))
                cnt = sum(f[r,z] for r,z in vectors if mod2(r)==t and mod2(z)==zbar)
                check(loose[t] == 16*cnt)
                check(cnt >= kappa*pairs[t,zbar])
                proper_sq += cnt*cnt
    check(proper_sq >= 1024*sum(w*w for w in pairs.values())*kappa*kappa//4)
    check(bad_beta > 0)
    print("Z4 profile", comparisons, "proper numerators^2", proper_sq,
          "entries changed on omitting beta", bad_beta)
    return {p for p,w in f.items() if w >= kappa}


def affine(e, kinds, selected):
    # n=2, m=1, E=R=Z/e. Each generator is (r1,r2,z1,z2).
    E = tuple(product(range(e),repeat=2))
    J = [x for x in E if gcd(*x,e)==1]
    zero = 0,0
    r0 = (0,1)
    def add(x,y):
        return (x[0]+y[0])%e, (x[1]+y[1])%e
    def scale(x,a):
        return (x[0]*a)%e, (x[1]*a)%e
    def dot(x,y):
        return (x[0]*y[0]+x[1]*y[1])%e
    def mul(X,r):
        a,b,d=X
        return (a*r[0]+b*r[1])%e, (b*r[0]+d*r[1])%e
    def edit(X,j,D):
        a,b,d=X
        i,k=j
        return ((a+D*i*i)%e, (b+D*i*k)%e, (d+D*k*k)%e)
    counts = Counter()
    for generators in kinds:
        u = {tuple(sum(a*g[i] for a,g in zip(w,generators))%e for i in range(4))
             for w in product(range(e),repeat=len(generators))}
        data = {}
        for X in product(range(e), repeat=3):
            fibers = defaultdict(set)
            for pair in u:
                r,z = pair[:2],pair[2:]
                fibers[add(z,scale(mul(X,r),-1))].add(r)
            T = fibers[zero]
            reps = {s:min(S) for s,S in fibers.items()}
            check(len(fibers)*len(T)==len(u))
            data[X] = dict(fibers), reps
        for X,(fibers,A) in data.items():
            T = fibers[zero]
            for j in J:
                if j not in A or any(dot(j,t) for t in T):
                    continue
                if dot(j,A[j]):
                    counts['failed_raw'] += 1
                    if any(data[edit(X,j,D)][0][zero] != T for D in range(e)):
                        counts['changed_kernel'] += 1
                    continue
                counts['raw'] += 1
                counts['proper_P'] += (len(A)<len(E))
                counts['nonzero_T'] += (len(T)>1)
                for D in range(e):
                    new = edit(X,j,D)
                    fibers2,A2 = data[new]
                    check(fibers.keys()==fibers2.keys() and T==fibers2[zero])
                    for s,r in A.items():
                        drift = scale(A[j],D*dot(j,r))
                        check(add(r,drift) in fibers2[s])
                        counts['wrong_sign'] += (add(r,scale(drift,-1)) not in fibers2[s])
                        counts['updates'] += 1
                    # l=(r0,0). t = y+diag(X) beta+X r0. t ranges over all E^2.
                    for t,v in product(E,range(e)):
                        delta = v+D*(e//2)
                        t2 = add(t,scale(j,delta + D*dot(j,r0)))
                        if t not in A:
                            check(t2 not in A2)
                            counts['empty'] += 1
                        elif dot(j,add(A[t],r0))==0:
                            check(add(A[t],scale(A[j],delta)) in fibers2[t2])
                            check(all(dot(j,add(w,r0))==0 for w in fibers2[t2]))
                            counts['affine'] += 1
                            counts['lost_beta'] += (add(A[t],scale(A[j],v)) not in fibers2[t2])
    if selected:
        def weight(X,y,j):
            a,b,d = X
            used = [0,0]
            for r in E:
                z = add(add(y,mul(X,r)), (2*a,2*d))
                for k in range(e):
                    if (r,add(z,scale(j,k))) in selected:
                        for h in ((0,1) if k==0 else (1,)):
                            if dot(j,r):
                                used[h]=None
                            elif used[h] is not None:
                                used[h]+=1
            return tuple(0 if w is None else e**w for w in used)
        for X in ((0,0,0),(1,2,1),(3,1,2)):
            for y,j in product(E,J):
                baseline=weight(X,y,j)
                for D,v in product(range(e),repeat=2):
                    obs=weight(edit(X,j,D),add(y,scale(j,v)),j)
                    check(baseline[1]==obs[1])
                    counts['weight']+=1
                    counts['no_shifts']+=(baseline[0]!=obs[0])
        check(counts['no_shifts']>0)
    check(all(counts[z]>0 for z in ('proper_P','nonzero_T','empty','affine',
                                   'wrong_sign','lost_beta','changed_kernel')))
    print("Z"+str(e), "relations",len(kinds), *[key+"="+str(counts[key]) for key in sorted(counts)])


if __name__ == "__main__":
    mask=z4_profile()
    for e in (4,6):
        examples = [
            ((0,0,1,0),(1,0,0,1)),
            ((0,1,1,0),(0,1,0,2)),
            ((0,0,1,0),(0,1,0,2)),
            ((0,1,1,0),(0,e//2,0,0)),
            ((1,0,0,0),(0,1,0,0)),
        ]
        affine(e,examples,mask if e==4 else None)
