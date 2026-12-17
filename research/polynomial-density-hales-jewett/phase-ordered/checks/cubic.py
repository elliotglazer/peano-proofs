"""Exact projection, collision, cubic and recovery examples. Python 3.9+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def wt(x):
    return bin(x).count('1')


def linspan(rows):
    space = {0}
    for v in rows:
        if v not in space:
            space.update([a ^ v for a in space])
    return frozenset(space)


def spaces(k, d):
    # Grow a list of all subspaces one row at a time.
    out = {frozenset([0])}
    for _ in range(d):
        out = {W.union(a^v for a in W) for W in out
               for v in range(1, 1 << k) if v not in W}
    count = F(1)
    for j in range(d):
        count *= F((1 << k)-(1 << j), (1 << d)-(1 << j))
    need(count == len(out), 'Gaussian count')
    return sorted(out, key=lambda W: tuple(sorted(W)))


def orth(k, W):
    return frozenset(x for x in range(1 << k) if all(wt(x&a)%2 == 0 for a in W))


def truth(k, W):
    return ((1 << (1 << k))-1) ^ sum(1 << x for x in orth(k, W))


def mobius(k, table):
    # Truth vector -> ordinary ANF coefficient vector, also the inverse map.
    for j in range(k):
        for v in range(1 << k):
            if v & (1 << j):
                table ^= ((table >> (v ^ (1 << j))) & 1) << v
    return table


def coefficients(k, d, W):
    q = truth(k, W)
    a = mobius(k, q)
    need(mobius(k, a) == q, 'subset inversion')
    for I in range(1 << k):
        full = 0 < wt(I) <= d and len({row&I for row in W}) == 1 << wt(I)
        need(bool((a >> I) & 1) == full, 'coefficient identifies rank')
    return a


def components(D):
    seen = set()
    pieces = set()
    for x in D:
        if x in seen:
            continue
        work = [x]
        part = {x}
        while work:
            v = work.pop()
            for y in D:
                if y not in part and (v ^ y) in D:
                    part.add(y)
                    work.append(y)
        seen.update(part)
        pieces.add(frozenset(part))
    return pieces


def pair_geometry(k, d):
    sub = spaces(k, d)
    ext = spaces(k, d-1)
    K = {U: orth(k, U) for U in sub}
    A = {U: coefficients(k, d, U) for U in sub}
    sums = {}
    counters = Counter()
    one_flip = 0
    for U,V in combinations(sub, 2):
        C = U & V
        r = d - (len(C).bit_length()-1)
        D = K[U] ^ K[V]
        need(len(D) == (1 << (k-d+1)) - (1 << (k-d-r+1)), 'wrong weight')
        conn = components(D)
        a = A[U] ^ A[V]
        need(a not in A.values(), 'exceptional masks must be sum-free')
        if r >= 2:
            need(len(conn) == 2 and {linspan(e) for e in conn} == {K[U], K[V]},
                 'two spans')
            need(a not in sums, 'ordinary collision')
        else:
            need(len(conn) == len(D) and linspan(D) == orth(k, C), 'shared hyperplane')
            if a in sums:
                need(sums[a] == C, 'different shared hyperplanes')
        sums[a] = C
        counters[r] += 1
        if wt(a) == 1:
            I = a.bit_length()-1
            # Removing just that one monomial does not test rank on the complement.
            need(wt(I) == d and len({z & ~I for z in U}) < 1 << d,
                 'one flip plus full complement')
            one_flip += 1
    for C in ext:
        q = truth(k, C)
        actual = {truth(k, U) for U in sub if C <= U} | {q}
        predicted = {q ^ sum(1 << x for x in orth(k, C) if wt(x&v)%2)
                     for v in range(1 << k)}
        need(actual == predicted and 0 not in actual and len(actual) == 1 << (k-d+1),
             'affine family')
    if k >= d+1:
        need(one_flip > 0, 'complement control should fail')
    collisions = sum(counters.values())-len(sums)
    print('pairs', k, d, 'spaces', len(sub), 'r-counts', sorted(counters.items()),
          'collisions', collisions, 'one-flip', one_flip)


def fwht(a):
    # Unnormalized transform. The second application gives the input times length.
    out = list(a)
    b = 1
    while b < len(a):
        for j in range(0, len(a), 2*b):
            for i in range(j, j+b):
                u,v = out[i],out[i+b]
                out[i],out[i+b] = u+v,u-v
        b *= 2
    return out


def projection(k, d):
    ss = [v for v in range(1, 1 << k) if wt(v) <= d]
    N = 1 << len(ss)
    sub = spaces(k, d)
    Cs = spaces(k, d-1)

    def mask(U):
        a = coefficients(k, len(U).bit_length()-1, U)
        return sum(((a>>v)&1) << i for i,v in enumerate(ss))

    q = {U:mask(U) for U in sub}
    qc = {C:mask(C) for C in Cs}
    exts = {}
    for C in Cs:
        rows = [0]
        family = {q[U]^qc[C] for U in sub if C <= U} | {0}
        for a in sorted(family):
            if a not in rows:
                rows.extend([v^a for v in rows])
        need(set(rows) == family, 'linear translate')
        exts[C] = [v^qc[C] for v in rows]
    C = Cs[0]
    Q = len(exts[C])
    hyper = [int(((wt(x & qc[C])%2 == 0) == all(wt(x & (v^qc[C]))%2 == 0
                   for v in exts[C]))) for x in range(N)]
    examples = [
        [0]*N,
        [1]*N,
        [int(x == 0) for x in range(N)],
        [int(wt(x) > len(ss)//2) for x in range(N)],
        [int((x*x*11+x*97+4)%67 < 17) for x in range(N)],
        [wt(x & q[sub[0]])%2 for x in range(N)],
        hyper,
    ]
    ratios = 0
    for f in examples:
        a = fwht(f)
        need(fwht(a) == [x*N for x in f], 'inversion')
        proj = [0]*N
        for v in q.values():
            proj[v] = a[v]
        h = fwht(proj)     # h is N times Pf
        H = sum(c*c for c in proj)
        need(N*H == sum(y*y for y in h), 'Parseval')
        need(sum(y**3 for y in h) == 0 and 4*H <= N*N, 'third, second')
        cost = H*H
        for U,V in combinations(sub, 2):
            if len(U & V) < 1 << (d-1):
                cost += 4*a[q[U]]**2*a[q[V]]**2
        distinct = 0
        aux = 0
        for C0, masks in exts.items():
            coeffs = [a[v] for v in masks]
            coeffs[0] = 0
            hC = fwht(coeffs)
            need(max(map(abs,hC)) <= N, 'local projection supremum')
            Hc = sum(j*j for j in coeffs)
            cost += F(sum(y**4 for y in hC), Q) - Hc**2
            need((2*max(map(abs,hC))) <= N+2*abs(a[masks[0]]),
                 'refined local bound')
            need(F(sum(y**4 for y in hC),Q)-Hc**2 <=
                 F(Hc*N*N,4)+F(9*a[masks[0]]**2*N*N,16), 'refined cost')
            distinct += Hc
            aux += a[masks[0]]**2
        need(distinct == ((1 << d)-1)*H, 'multiplicity')
        need(sum(y**4 for y in h) == N*cost, 'fourth exact split')
        need(cost <= 3*H**2 + ((1 << d)-1)*H*N**2, 'fourth inequality')
        C0 = F(2**d+2,4)
        need(cost <= C0*H*N*N+F(9*aux*N*N,16), 'sum of refined costs')
        sq = fwht([v*v for v in h])
        need(all(sq[v] == 0 for v in qc.values()), 'lower ranks present in h squared')
        if f is hyper:
            need(F(H,N*N) == F(Q-1,Q**2) and F(max(map(abs,h)),N) == F(Q-1,Q),
                 'extremal hyperplane')
            ratios = cost/H**2
            need(ratios == Q-2+F(1,Q-1), 'concentration ratio')
            if Q >= 8:
                need(ratios > 3, 'naive Sidon control')
        # Joint centered corollary, taking b exactly and also a perturbed b.
        b0 = F(sum(f), N)
        if 0 < b0 < 1:
            aff = min(b0,1-b0)
            u0 = aff*(1-aff)
            H0 = F(H,N*N)
            R = u0-H0
            A0 = F(aux,N*N)
            X = F(sum((2*x-1)*y*y for x,y in zip(f,h)),2*N**3)+(F(1,2)-b0)*H0
            if b0 > F(1,2):
                X = -X
            need(R >= A0 and X >= H0**2/aff-aff*H0,'Jensen or auxiliary Bessel')
            need(X**2 <= (R-A0)*(F(cost,N**4)-H0**2), 'Cauchy residual')
            if R <= H0:
                need(X**2 <= R*(C0-H0)*H0,'sharpened estimate')
        for b in (b0,b0+F(1, 10**8)):
            if not 0 < b < 1 or b == F(1, 2):
                continue
            u,m = b*(1-b),2*b-1
            e = abs(b-b0)
            cap = m**2*u/(100*(1 << d))
            if e > cap:
                continue
            A = F(4*H,N**2)
            need(A/4 <= u*(1-m**2/(16*(1 << d))), 'cubic loss')
            # Signed identity in integer form with m=p/q.
            p, den = m.numerator,m.denominator
            rhs = sum(((N*(2*x-1)-2*y)*den - N*p)*2*y*(N*(2*x-1)+2*y)
                      for x,y in zip(f,h))
            need(rhs == -8*p*H*N**2, 'signed projection identity')
    print('projection', k, d, 'words', N, 'examples', len(examples),
          'shared ratio', ratios, 'shared sup', F(Q-1,Q))


def nonuniform():
    # An orthogonal projection of g=f-1/3 with cubic zero but no uniform fourth bound.
    for t in (2,4,16,128,1024):
        p = F(1,1+t**3)
        a = F(t-1,t)
        z = [(a,1-p),(-t*a,p)]
        g = [(F(2,3),F(1,3)),(F(-1,3),F(2,3))]

        def pair(f):
            return sum(u*v*f(x,x*y) for x,u in g for y,v in z)

        H = pair(lambda x,y:y*y)
        need(pair(lambda x,y:(x-y)*y) == pair(lambda x,y:y**3) == 0, 'projection, cubic')
        need(pair(lambda x,y:x**3) == F(2,27), 'indicator cubic')
        if t >= 16:
            need(pair(lambda x,y:(x-y)**2) < F(1,t) and pair(lambda x,y:y**4) > F(t,27),
                 'failed comparison')
    print('no fourth control', 't', t, 'residual', F(2,9)-H,
          'fourth', pair(lambda x,y:y**4))


def recover(d, kap):
    # Check the actual numerical parameters. Use conditional iid three-component noise.
    w = 1 << d
    k = 2*d
    while (1 << k)*kap**2 < 4096*w**3*k**d:
        k += 1
    p = k**d
    e = kap**2/(4096*w**4*p**3)
    r0 = 1024*k*w**2/e
    r = (r0.numerator+r0.denominator-1)//r0.denominator
    zeta = 2*w**3*p*p*e + F(2*w**2,1<<k)
    need(zeta + p*(w*w*e+6*zeta) <= 15*w**3*p**3*e + F(14*p*w*w,1<<k)
         <= kap**2/(64*w), 'recovery constants')
    need(2**(k-1)*kap**2 < 4096*w**3*(k-1)**d and r >= r0 > r-1, 'calibration')
    count = sum(comb(k,j) for j in range(1,d+1))
    lam = F(2,w)-1
    lam_k = F(2*((1<<(k-d))-1),(1<<k)-1)-1
    noise = e/(10*p)
    m = 1-3*noise
    # Independent noise Z=1,-1,i,-i of probabilities 1-2u,u,u/2,u/2.
    need(0 < m < 1 and lam_k < lam < 0, 'noise')
    for a in range(1,k+1):
        terms = sum(comb(a,j) for j in range(1,d+1))
        # 1-m^terms <= terms*(1-m); no exponent expansion.
        need(lam_k + terms*(1-m) <= lam+e, 'real products')
        need(terms*noise < e, 'imaginary square')
    need(count*(1-m) <= kap**2/(64*w), 'positive product')
    need(4*noise < 3*zeta and 7*noise <= w*w*e+6*zeta, 'resampling')
    # With the same unconditional random mask but trivial conditioning and NO
    # independent resampling, every d-subset has positive real mean.
    prob = F(1)
    for i in range(d):
        prob *= F(((1 << d)-(1 << i)) << (k-d), (1<<k)-(1 << i))
    need(prob < F(1,2) and 1-kap**2/(64*w) > 0, 'conditional dependence counterexample')
    print('recover', 'd', d, 'kappa', kap, 'least k', k, 'terms', count,
          'threshold loss', kap**2/(64*w), 'dependent product', 0)


if __name__ == '__main__':
    for k,d in [(3,2),(4,2),(5,2),(5,3),(5,4)]:
        pair_geometry(k,d)
    for k,d in [(3,2),(4,2),(4,3),(5,2)]:
        projection(k,d)
    nonuniform()
    for d in (2,3,4,6):
        for kap in (F(1,8),F(1,31)):
            recover(d,kap)
