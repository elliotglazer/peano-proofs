"""Finite probes for the Shifts argument. No numerical theorem relies on this file.

Run with python3 checks/finite.py from the Shifts folder. All assertions use
integer or rational arithmetic including the two entries of a Gaussian number.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def require(condition):
    if not condition:
        raise ArithmeticError("finite control failed")


def words(n, q=2):
    return list(product(range(q), repeat=n))


def column_spares():
    checks = 0
    for q in range(2, 5):
        n = 2 * q - 1
        by_charge = [[x for x in words(n) if sum(x) % q == a]
                     for a in range(q)]
        # A common nonzero function forces constancy on one entire charge fiber.
        # Representatives within each fiber differ by swaps or q-step increments.
        for a, fiber in enumerate(by_charge):
            require(bool(fiber))
            for i, j in combinations(range(n), 2):
                require(any(x[i] == 1 and x[j] == 0 for x in fiber))
            require(len({sum(x) for x in fiber}) == 2)
            checks += len(fiber)
    # Test every phase list modulo four directly on two or three C2 pins.
    counts = []
    for n in range(1, 5):
        bad = 0
        for h in words(n, 4):
            common = False
            for v in (0, 1):
                values = {sum(a * b for a, b in zip(x, h)) % 4
                          for x in words(n) if sum(x) % 2 == v}
                common |= len(values) == 1
            factors = len(set(h)) == 1 and h[0] % 2 == 0
            if common and not factors:
                bad += 1
        counts.append(bad)
    require(counts == [2, 4, 0, 0])
    print("HS-X1 charge-fiber words", checks, "non-pullbacks at n=1..4", counts)


def collision():
    # Modulo-four exponents. X=(0,0), X_tilde=(1,0), v=(1,1) over F2.
    # c=(1,1) has vc=0. The complement supports only v-values {0}.
    ratios = set()
    for t0, t1 in words(2):
        w = (t0 + t1) % 2
        for pin in (0, 1):
            original = 2 * pin * w
            changed = t0 - t1 + w + 2 * (pin ^ t0) * w
            require((original - changed) % 4 == 0)
            ratios.add((2 * (1 - pin) * w - original) % 4)
    require(ratios == {0, 2})
    # Restoring a spare v=1 row forces a unique ratio, checked on every
    # +/-1-valued table H, for every tilde list of given support difference.
    valid = 0
    for H in words(4):
        for X in words(3):
            if X[0] == X[1]:
                continue
            for delta in words(3):
                candidates = {}
                for t in words(3):
                    w = sum(t) % 2
                    for z in (0, 1):
                        iz = (z + sum(a*b for a,b in zip(t,X))) % 2
                        value = (H[2*z+w]+sum(a*b for a,b in zip(t,delta))) % 2
                        candidates.setdefault((iz, w), set()).add(value)
                if all(len(v) == 1 for v in candidates.values()):
                    valid += 1
                    require((H[0] ^ H[2]) == (H[1] ^ H[3]))
    require(valid > 0)
    print("HS-X2 omitted-reserve pin exponents", sorted(ratios),
          "valid three-row comparisons", valid)


def masks():
    checked = 0
    for q in (2, 3, 4):
        for a, b in product(range(1, q + 1), repeat=2):
            if q % a or q % b:
                continue
            # A and L have orders a and b in Z/q. Their annihilator generators
            # are a and b. Use all two-row pairs after matching on A.
            for x, y in product(words(2, q), repeat=2):
                if any((xi - yi) % a for xi, yi in zip(x, y)):
                    continue
                colors = {}
                for m in words(2):
                    xm = sum(t*k for t,k in zip(x,m))
                    ym = sum(t*k for t,k in zip(y,m))
                    code = ((xm - ym) % q, xm % (q // b))
                    colors.setdefault(code, []).append(m)
                require(len(colors) <= q*q//(a*b))
                for group in colors.values():
                    for s,t in combinations(group,2):
                        xs = sum(i*(j-k) for i,j,k in zip(x,s,t))
                        ys = sum(i*(j-k) for i,j,k in zip(y,s,t))
                        require((xs-ys)%q == 0 and xs%(q//b) == 0)
                checked += 1
    print("HS-X3 matched two-row pairs", checked)


def times(*factors):
    a,b = 1,0
    for c,d in factors:
        a,b = a*c-b*d, a*d+b*c
    return a,b


def conjugate(z):
    return z[0],-z[1]


def diagonal():
    # D is the first coordinate of F3^2. A shifts D. T shifts the other
    # coordinate. The doubled law identifies D, leaving the other entries free.
    q = 3
    u = [(3*d+x-2, d-2*x+1) for d,x in words(2,q)]
    w = [(d*x-1, d+x) for d,x in words(2,q)]
    def value(f,d,x):
        return f[(d%q)*q+(x%q)]
    lhs = 0
    for t in range(q):
        vals = [times(value(u,d,x+t),conjugate(value(w,d,x)))
                for d,x in words(2,q)]
        lhs += sum(sum(z[j] for z in vals)**2 for j in (0,1))
    rhs = [0,0]
    wrong = [0,0]
    for t,a,d,x,y in words(5,q):
        u0,u1 = value(u,d,x+t),value(u,d+a,y+t)
        w0,w1 = value(w,d,x),value(w,d+a,y)
        exact = times(u0,conjugate(u1),conjugate(w0),w1)
        swapped = times(u0,u1,conjugate(w0),conjugate(w1))
        for j in (0,1):
            rhs[j] += exact[j]
            wrong[j] += swapped[j]
    require(rhs == [lhs,0] and wrong != rhs)
    print("HS-X4 two-translation score", F(lhs,q**5),
          "unconjugated second slot", [str(F(t,q**5)) for t in wrong])


def measurement():
    # Bloch x,y coordinates for phases 1,i,-1,-i, and the six effects
    # (I +/- sigma/2)/6. Observe 6 times the corresponding signed unit vector.
    phases = [(1,0), (0,1), (-1,0), (0,-1)]
    effects = [(a,s) for a in range(3) for s in (-1,1)]
    moments = 0
    for p in phases:
        x = p+(0,)
        weights = [F(2+s*x[a],12) for a,s in effects]
        require(sum(weights)==1 and min(weights)>0)
        for c in phases:
            y = c+(0,)
            estimate = sum(w*(2-12*s*y[a]) for w,(a,s) in zip(weights,effects))
            require(estimate == sum((i-j)**2 for i,j in zip(p,c)))
            moments += 1
    print("HS-X5 unbiased chordal-distance tests", moments)


def independent():
    # At either position the two arrays are independent, but both share the same
    # random sign multiplier. Their product Gram is not the squared modulus.
    samples = [(x,tuple(r*t for t in x)) for x in product((-1,1),repeat=2)
               for r in (-1,1)]
    for i in (0,1):
        require(len({(x[i],y[i]) for x,y in samples})==4)
    product_gram = F(sum(x[0]*y[0]*x[1]*y[1] for x,y in samples),len(samples))
    gram_square = F(sum(x[0]*x[1] for x,_ in samples),len(samples))**2
    require(product_gram == 1 and gram_square == 0)
    # Same one-copy marginal before and after enriching a base by the tested
    # sign. On the relative square a single sign has covariance 0 vs 1.
    scores = [F(sum(q*m for q,m in groups),len(groups))
              for groups in [list(product((-1,1),repeat=2)), [(-1,-1),(1,1)]]]
    require(scores == [0,1])
    print("HS-X6 per-word-only Gram", product_gram, "iid prediction", gram_square,
          "base enrichment", [str(t) for t in scores])


def cloning():
    # Four logical vertices with two adjacent clones each. Distinct pairs have
    # labels in F5. Full d=4,s=r=2 symmetric coefficient and its links.
    q = 5
    def coeff(a,b):
        a,b = sorted((a,b))
        return (a*a*b + b*b + 2*a + 1) % q
    def beta(y, k):
        a,b,c,d = y
        return (k(a,b)*k(c,d)+k(a,c)*k(b,d)+k(a,d)*k(b,c))%q
    cases = 0
    for groups in product(((0,),(1,),(0,1)), repeat=4):
        clones = [tuple(2*j+t for t in slots) for j,slots in enumerate(groups)]
        def aggregate(a,b):
            return sum(coeff(i,j) for i,j in product(clones[a],clones[b]))%q
        expected = sum(beta(y,coeff) for y in product(*clones))%q
        require(beta(range(4),aggregate)==expected)
        cases += 1
    # The full box with replacement estimate for every subset of [3]^2,
    # h=2. Do not assume it when conditioning on distinct choices.
    count = 0
    missing = 0
    for flags in words(9):
        def hit(i,j):
            return flags[3*i+j]
        hits = [t for t in words(4,3) if all(hit(i,j) for i in t[:2] for j in t[2:])]
        require(F(len(hits),81) >= F(sum(flags),9)**4)
        if sum(flags)>0 and not any(a!=b and c!=d for a,b,c,d in hits):
            missing += 1
        count += 1
    require(missing>0)
    print("HS-X7 cloned presentations", cases, "Jensen boxes", count,
          "positive families missing a distinct box", missing)


def thinnings():
    count = 0
    for v in words(6):
        for b in range(7):
            j = sum(v[:b])
            later = sum(v[b:])
            p = F(sum(1 for mask in words(6)
                      if not any(x*y for x,y in zip(v[:b],mask[:b]))
                      and any(x*y for x,y in zip(v[b:],mask[b:]))),64)
            require(p==F(1,2**j)*(1-F(1,2**later)))
            if later:
                require(p>=F(1,2**(j+1)))
            count += 1
    print("HS-X8 prefix/tail thinning checks", count)


def inclusion():
    # A is the first axis of F2^3. C=F2^2. A three-row charge difference
    # generates a proper subgroup of C precisely on the three rank-one sections.
    checked = 0
    for rows in words(3,4):
        cols = [(r%2,r//2) for r in rows]
        ann = [(a,b) for a,b in words(2) if (a,b)!=(0,0)
               and all((a*x+b*y)%2==0 for x,y in cols)]
        spans = {(sum(t*x for t,(x,y) in zip(z,cols))%2,
                  sum(t*y for t,(x,y) in zip(z,cols))%2) for z in words(3)}
        covered = sum((-1)**(j+1)*comb(len(ann),j) for j in range(1,len(ann)+1))
        require(covered==int(len(spans)<4))
        checked += 1
    print("HS-X9 common-section coverage checks", checked)


if __name__ == "__main__":
    column_spares()
    collision()
    masks()
    diagonal()
    measurement()
    independent()
    cloning()
    thinnings()
    inclusion()
