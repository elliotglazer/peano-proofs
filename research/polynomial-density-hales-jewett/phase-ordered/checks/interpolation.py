"""Finite tests for PO-D, PO-T, and PO-U. Uses exact integers throughout."""
from itertools import product
from math import comb, prod
from collections import Counter
from finite import orbit_counts, supports, support_subset, wt, check


def fibers(n, d, action):
    k = orbit_counts(d, action)
    items = supports(n, d)
    top = [J for J in items if wt(J) == d]
    low = set(items) - set(top)
    raw = {}
    l = 0
    for J in items:
        raw[J] = ((1 << k[wt(J)]) - 1) << l
        l += k[wt(J)]
    check(l <= 16, "small cubes only")
    cap = 1 << sum((k[j]-1)*comb(d-1,j-1) for j in range(2,d))
    trials = classes = missed = 0
    for B in range((1 << n)-1):
        inside = sum(raw[J] for J in items if support_subset(J, B))
        topB = [J for J in top if not support_subset(J, B)]
        fixed = inside | sum(raw[J] for J in low)
        fibers = {}
        moments = {}
        for x in range(1 << l):
            mixed = {J for J in items if x & raw[J] not in (0, raw[J])}
            locked = sum(raw[J] for J in items
                         if any(support_subset(M,J) for M in mixed))
            record = locked, locked & x
            free = [J for J in topB if not
                    any(support_subset(M,J) for M in mixed & low)]
            first = sum(raw[J] & -raw[J] for J in free)
            S = fibers.setdefault((x & fixed, x & first), set())
            check(record not in S, "repeated component in one fiber")
            S.add(record)
            m = moments.setdefault(x & inside, [0,0,0])
            m[0] += 1
            m[1] += len(free)
            m[2] += len(free)**2
            if free:
                J = free[0]
                if raw[J] & x in (0, raw[J]):
                    # Omitting the fixing at J loses injectivity.
                    check(not locked & raw[J], "free top support unexpectedly mixed")
                    check(locked & (x ^ raw[J]) == record[1], "collision")
                    missed += 1
        for (fixed_x, bits), S in fibers.items():
            mixed0 = {J for J in low if fixed_x & raw[J] not in (0,raw[J])}
            Y = sum(not any(support_subset(M,J) for M in mixed0) for J in topB)
            check(len(S) == 1 << (k[d]*len(topB)-Y), "wrong fiber dimension")
            classes += 1
        for z,(m,a,b) in moments.items():
            check(a*cap <= m*len(topB), "star mean")
            check(b*m-a*a <= m*m*len(topB)*comb(d,2)*comb(n-2,d-2),
                  "star variance")
            trials += 1
    check(missed > 0, "no negative control")
    print("fiber", (n,d,action), "interiors", trials, "classes", classes,
          "omitting one fixing", missed)


# Ordered pair rows 00,01,10,11. Columns 1, D, J, F.
M = ((1,0,0,0),(1,1,0,0),(1,-1,1,1),(1,0,0,1))
deg = (0,1,2,1)
free = (0,0,0,1)
rec = (0,1,2,0)


def local():
    for m in (2,4,5,9,12):
        values = set()
        for c in product(range(m), repeat=4):
            vals = tuple(sum(x*y for x,y in zip(c,row)) % m for row in M)
            a,b,z,f = vals
            d = (b-a) % m
            e = (f-a) % m
            check((a, d, (z-a+d-e) % m, e) == c, "inverse")
            check(vals not in values, "unimodularity")
            values.add(vals)
            mon = (a, (b-a) % m, (z-a) % m, (a+f-z-b) % m)
            check(max((w for w,v in zip(deg,c) if v), default=0)
                  == max((w for w,v in zip((0,1,1,2),mon) if v), default=0),
                  "degree filtration")
        print("basis", m, "tables", len(values))
    # On A,B,C the mixed orientation C is not affine, even modulo one.
    for m in (2,3,4):
        check(not any((a,a+b,a+c,a+b+c) == (0,0,1,0)
                      for a,b,c in product(range(m),repeat=3)), "control")
        check(not any([a % m,(a+b) % m,(a+c-1) % m,(a+b+c) % m] == [0]*4
                      for a,b,c in product(range(m),repeat=3)), "mod control")


def bool_degree(dct,m):
    cols = dict(dct)
    bits = len(next(iter(cols)))
    check(len(cols)==1 << bits, "missing input")
    for i in range(bits):
        for w in cols:
            if w[i]:
                v = w[:i]+(0,)+w[i+1:]
                cols[w] = (cols[w]-cols[v]) % m
    return max((sum(w) for w,v in cols.items() if v % m), default=0)


def free_degree(r, loops, m):
    sizes = (4,)*r+(2,)*loops
    full = list(product(*(range(a) for a in sizes)))
    basis = M, ((1,0),(1,1))
    rows = {x: [(a, b) for a in full
                for b in (prod(basis[int(i>=r)][u][v]
                               for i,(u,v) in enumerate(zip(x,a))),) if b]
            for x in full}
    trials = 0
    for seed in range(16):
        h = seed % (r+loops+1)
        p = (seed*5) % (2*r+loops+1)
        coeff = {}
        for j,a in enumerate(full):
            i = sum(free[u] for u in a[:r])+sum(a[r:])
            z = sum(deg[u] for u in a[:r])+sum(a[r:])
            if i<=h and z<=p:
                coeff[a] = (i,z, ((j+3)*(seed+5) ^ (j*j+17)) % m)
        restrictions = {}
        whole = {}
        for x in full:
            y = sum(coeff[a][2]*b for a,b in rows[x] if a in coeff) % m
            key = tuple(rec[u] for u in x[:r])
            bits = tuple(int(u==3) for u in x[:r] if not rec[u])+x[r:]
            restrictions.setdefault(key,{})[bits] = y
            coords = tuple(v for u in x[:r] for v in (u//2,u%2))+x[r:]
            whole[coords]=y
        obs = max(bool_degree(z,m) for z in restrictions.values())
        actual = max((i for i,z,v in coeff.values() if v),default=0)
        check(actual==obs, "hidden degree via component differences")
        actual = max((z for i,z,v in coeff.values() if v),default=0)
        check(actual==bool_degree(whole,m), "ambient degree")
        trials += 1
    print("degree", r, loops, m, "trials",trials)


def tri(r):
    # All sign and mask bits encoded in one integer.  Work modulo two
    # for the final sign.  Also verify integer interpolation separately.
    trits = sorted(product(range(3),repeat=r),key=sum)
    def tup(q):
        return [(key,prod(M[rec[u]][v] for u,v in zip(q,key)))
                for key in product(*(range(u+1) for u in q))]
    target = {a: ((i*i*351 + 83) ^ (i<<7)) % (1 << (2*r+3))
              for i,a in enumerate(trits)}
    weights = Counter()
    coeff = {}
    tables = {}
    for a in trits:
        vals = [(key,b) for key,b in tup(a) if b]
        check(vals[-1]==(a,1), "non-unit diagonal")
        check(all(sum(z)<sum(a) for z,b in vals[:-1]),"nontriangular")
        coeff[a] = target[a]-sum(coeff[z]*b for z,b in vals[:-1])
        tables[a] = vals
        weights[sum(a)] += 1 << a.count(0)
    allwords = 4**r
    check(sum(weights.values())==allwords, "probability mass")
    check(4*sum(w*k for w,k in weights.items())==3*r*allwords,"trit mean")
    check(sum((4*w-3*r)**2*k for w,k in weights.items())==11*r*allwords,
          "trit variance")
    tests = 0
    for p in range(2*r+1):
        for a in trits:
            z = sum(b*coeff[k] for k,b in tables[a] if sum(k)<=p)
            if sum(a)<=p:
                check(z==target[a], "integer interpolation")
                tests += 1
        if 4*p > 3*r:
            check((4*p-3*r)**2*sum(k for w,k in weights.items() if w>p)
                  <=11*r*allwords,"tail test")
    # Coefficient-wise Walsh interpolation, including 2 free loops.
    # Integer interpolation of packed coefficients does not implement XOR.
    bitcoeff = {}
    for a in trits:
        c = target[a]
        for k,b in tables[a][:-1]:
            if b % 2:
                c ^= bitcoeff[k]
        bitcoeff[a]=c
    verified = 0
    for p in range(2*r+1):
        mask = {}
        for a in trits:
            c = 0
            for k,b in tables[a]:
                if sum(k)<=p and b%2:
                    c ^= bitcoeff[k]
            mask[a]=c
        for x in product(range(4), repeat=r):
            a = tuple(rec[u] for u in x)
            if sum(a)>p:
                continue
            packed = sum(u << (2*j) for j,u in enumerate(x))
            for y in range(4):
                inp = 1 + ((packed+(y << (2*r))) << 1)
                check(wt((mask[a]^target[a]) & inp)%2==0, "Walsh half")
                verified+=1
    print("triangular",r,"integer prefix tests",tests,"Walsh tests",verified)


def counts():
    trials = 0
    for r in range(1,9):
        dimensions = Counter()
        # r available loops is the worst formal count. First choose
        # positions of F and of loop factors, then D,J on other pairs.
        for f in range(r+1):
            for a in range(r+1):
                for k in range(r-f+1):
                    for j in range(k+1):
                        key = f+a, k, f+a+k+j
                        dimensions[key] += comb(r,f)*comb(r,a)*comb(r-f,k)*comb(k,j)
        check(sum(dimensions.values())==8**r, "full basis dimension")
        for h in range(r+1):
            for b in range(r+1):
                for m in range(2*r+1):
                    actual = sum(v for (i,k,p),v in dimensions.items()
                                 if i<=h and k<=b and p<=m)
                    bound = sum(comb(2*r,i) for i in range(h+1))*sum(
                        comb(r,k)*sum(comb(k,j) for j in range(m-k+1))
                        for k in range(b+1))
                    check(actual<=bound, "filtered term count")
                    trials += 1
    print("filtered counts",trials)


if __name__ == '__main__':
    for args in [(3,2,'ord'),(4,2,'ord'),(3,3,'sym'),(3,3,'cyc')]:
        fibers(*args)
    local()
    for m in (2,4,5,9):
        free_degree(3,2,m)
    for r in range(1,7):
        tri(r)
    counts()
