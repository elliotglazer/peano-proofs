"""Exact, nonessential finite diagnostics for the marked spectral estimate.

Only Python's standard library. All integer arrays represent coefficients
of roots of unity. The nonsplit examples have H a product of groups of
order a^2, C the subgroup of multiples of a and E identified via residues.
The first site belongs to J and the second to V=P=Q.
"""
from fractions import Fraction
from itertools import product
from math import lcm


def check(test, case):
    if not test:
        raise ValueError(case)


class Roots:
    def __init__(self, order):
        self.order = order
        # x^8 = -1 or x^12 = x^6 - 1
        self.degree = {16: 8, 36: 12}[order]
        self.powers = []
        self.indices = range(self.degree)
        for i in range(2 * order):
            if i < self.degree:
                coeffs = [int(i == j) for j in self.indices]
            else:
                coeffs = [-x for x in self.powers[i - self.degree]]
                if order == 36:
                    coeffs = [x + y for x, y in zip(coeffs, self.powers[i - 6])]
            self.powers.append(coeffs)
        check(self.powers[:order] == self.powers[order:], "period")
        self.powers = self.powers[:order]
        self.reduced = [[(j, x) for j, x in enumerate(c) if x]
                        for c in self.powers]
        self.zero = tuple(0 for _ in self.indices)

    def evaluate(self, terms):
        out = [0] * self.degree
        for c, i in terms:
            for j, x in self.reduced[i % self.order]:
                out[j] += c * x
        return tuple(out)

    def square_norm(self, vec):
        # vec times its complex conjugate
        terms = [(i, a) for i, a in enumerate(vec) if a]
        return self.evaluate((a*b, i-j) for i, a in terms for j, b in terms)

    def scalar(self, z):
        check(not any(z[1:]), ("nonscalar", z))
        return z[0]

    def add(self, vecs):
        result = [0] * self.degree
        for v in vecs:
            for j in self.indices:
                result[j] += v[j]
        return tuple(result)


def diagnostics(orders):
    q = lcm(*orders)
    roots = Roots(q*q)
    E = list(product(*(range(a) for a in orders)))
    H = list(product(*(range(a*a) for a in orders)))
    zero = E[0]
    n = len(E)
    h = len(H)
    def add(x, y):
        return tuple((a + b) % m for a, b, m in zip(x, y, orders))
    def embed(u):
        return tuple(a*m for a, m in zip(u, orders))
    def lift(r, u):
        return tuple(a+b for a, b in zip(r, embed(u)))
    def dot(x, y):
        return sum(a*b*(q*q//(m*m)) for a,b,m in zip(x,y,orders)) % (q*q)
    pairing = {(x,y): dot(x,y) for x in H for y in H}
    residue = {x: tuple(a % m for a,m in zip(x,orders)) for x in H}
    coset = {x: tuple(a // m for a,m in zip(x,orders)) for x in H}
    check(all(lift(residue[x], coset[x]) == x for x in H), "representatives")
    subgroups = {frozenset([zero])}
    while True:
        more = set()
        for S in subgroups:
            for e in E:
                T = set(S)
                x = e
                while x != zero:
                    T.update(add(x,y) for y in S)
                    x = add(x,e)
                more.add(frozenset(T))
        if len(more) == len(subgroups):
            break
        subgroups |= more
    check(frozenset(E) in subgroups, "all E")
    groups = sorted((S for S in subgroups if len(S) > 1),
                    key=lambda S: (len(S), sorted(S)))
    proj = {}
    for F in groups:
        D = [u for u in E if all(pairing[x, embed(u)] == 0 for x in F)]
        check(len(D)*len(F)==n, "annihilator size")
        preimage = {x for x in H if all(pairing[x,embed(u)] == 0 for u in D)}
        check(preimage == {x for x in H if residue[x] in F}, "annihilator preimage")
        proj[F] = {x:min(add(x,u) for u in F) for x in E}
    # A small integer Fourier table in all (r0,r1) fibers. Its coefficients
    # depend on the residues as well as both lifts. Combine coincidences.
    spectrum = {}
    for i,a in enumerate(E):
        for j,b in enumerate(E):
            for k in range(4):
                x = lift(a,E[(i+j*j+3*k+i*k) % n])
                y = lift(b,E[(i*i+2*j+k*k+j*k) % n])
                spectrum[x,y] = spectrum.get((x,y),0)+((i*i+2*j+5*k+k*i) % 7-3)
    atoms = [(x,y,c,residue[x],residue[y]) for (x,y),c in spectrum.items() if c]
    functions = {}
    for a,b in product(E, repeat=2):
        terms = [(x,y,c) for x,y,c,u,v in atoms if (u,v)==(a,b)]
        for s,t in product(E,repeat=2):
            f = roots.evaluate((c,pairing[s,embed(coset[x])]+pairing[t,embed(coset[y])])
                               for x,y,c in terms)
            functions[a,b,s,t] = roots.scalar(roots.square_norm(f))
    exact = wrong = bounds = jensen = 0
    cases = []
    for edge in (0,1):
        def sy(x,y):
            return add(x,y) if edge else x
        # Direct evaluation of the Fourier polynomial with b = label on V.
        table = {}
        for x,y in product(H,repeat=2):
            pools = {b:[] for b in E}
            for x0,y0,c,a,b in atoms:
                pools[b].append((c,pairing[x0,x]+pairing[y0,y]+edge*pairing[x0,y0]))
            table[x,y] = {b: roots.evaluate(l) for b,l in pools.items()}
        # Eliminate the J argument in f, retaining the translated V argument.
        def avg_J(a,b,t):
            return sum(Fraction(functions[a,b,s,t],n) for s in E)
        A = {(a,b,t):avg_J(a,b,t) for a,b,t in product(E,repeat=3)}
        for F in groups:
            mp = proj[F]
            full = len(F)==n
            bucket = {x:x if full else mp[x] for x in E}
            labels = sorted(set(bucket.values()))
            slices = {l:[b for b in E if bucket[b]==l] for l in labels}
            reps = sorted(set(mp.values()))
            den = n*len(F)
            # B = A_{D^perp,Q}|P_l^{D,Q}g|^2 from the original Fourier sum.
            # At F=E use A_{H,Q} and the full C label.
            direct = {}
            for x,l in product(H,labels):
                vals = {t:[] for t in reps}
                for y in H:
                    val = roots.add(table[x,y][b] for b in slices[l])
                    vals[mp[residue[y]]].append(roots.square_norm(val))
                for t in reps:
                    check(len(vals[t])==den,"preimage multiplicity")
                    direct[x,l,t] = roots.add(vals[t])
            jd = roots.add(roots.square_norm(v) for v in direct.values())
            fullscale = len(reps)*h*den*den
            grouped = Fraction()
            variance = []
            for l,t in product(labels,reps):
                z = roots.add(direct[x,l,t] for x in H)
                expected = Fraction(roots.scalar(z),h*den)
                got = sum(A[a,b,sy(add(t,u),a)] for a,b,u in product(E,slices[l],F))/len(F)
                check(got==expected,("exact grouped lift",orders,F,l,t,got,expected))
                exact += 1
                grouped += got*got/len(reps)
                for x in H:
                    v = direct[x,l,t]
                    # Compare by the exact variance identity, since the
                    # unaveraged square may have an irrational real part.
                    variance.append(roots.square_norm(tuple(h*u-w for u,w in zip(v,z))))
                # Wrong rule 1 ignores the per-label contact translation after
                # dropping the constraint on labels r_J, even when X_VJ=1.
                bad = sum(A[a,b,add(t,u)] for a,b,u in product(E,slices[l],F))/len(F)
                wrong += (bad != expected)
            diff = tuple(h*h*(a-(grouped*fullscale if i==0 else 0))
                         for i,a in enumerate(jd))
            check(diff==roots.add(variance),("Jensen",diff,roots.add(variance)))
            jensen += 1
            for fixed in E:
                for K in ([frozenset([zero])] if full else [frozenset([zero]),F]):
                    mpK = {b:min(add(b,k) for k in K) for b in E}
                    lhs = Fraction()
                    for key,t in product(set(mpK.values()),reps):
                        F_a = sum(A[fixed,b,sy(add(t,u),fixed)]
                                    for b,u in product(E,F)
                                    if mpK[b]==key)/len(F)
                        lhs += F_a*F_a/len(reps)
                    check(lhs<=grouped,("spectral bound",orders,F,K,lhs))
                    bounds += 1
            cases.append((edge,len(F),str(grouped)))
    check(wrong>0,("negative control failed",orders))
    print("factors",orders,"nonsplit |H|",h,"|C|",n,"subgroups F>0",len(groups))
    print("positive identities",exact,"Jensen",jensen,"spectral tests",bounds,
          "rejected ignored X shifts",wrong)
    print("X_VJ=1, projected moments by order of F",cases[len(groups):])


if __name__ == "__main__":
    for orders in [(4,),(6,),(4,2)]:
        diagnostics(orders)

