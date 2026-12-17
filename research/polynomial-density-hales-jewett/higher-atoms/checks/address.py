"""Integer tests for HA §76 address normalization, with overlapping masks."""
from collections import Counter
from fractions import Fraction
from itertools import product


def require(cond, message):
    if not cond:
        raise RuntimeError(message)


def vecsum(modulus, *vectors):
    return tuple(sum(row) % modulus for row in zip(*vectors))


def neg(v):
    return tuple(-x for x in v)


def image(H, mod, v):
    return tuple(sum(x*a for x, a in zip(row, v)) % mod for row in H)


def charge(H, mod, v):
    return image(tuple(zip(*H)), mod, v)


def case(H, modQ):
    m = 2
    n = len(H)
    # S=Z4, T={0,2}, B=Z2. Reduction S->B has no homomorphic section.
    TV = list(product((0,2), repeat=n))
    Sm = list(product(range(4), repeat=m))
    Bm = list(product((0,1), repeat=m))
    HT = [image(H, 4, v) for v in Sm if all(a % 2 == 0 for a in v)]
    def rep(t):
        return min(vecsum(4,t,a) for a in HT)
    reps = {rep(t) for t in TV}
    times = [(t,v,vecsum(4,t,image(H,4,v))) for t in sorted(reps) for v in Sm]
    all_times = {s for t,v,s in times}
    direct = {vecsum(4,t,image(H,4,v)) for t in TV for v in Sm}
    N, q = 2**n, 2**m
    N0 = Fraction(N, modQ**m)
    require(len(reps) == 2**(n-m), "quotient time count")
    require(len(times) == N*q == len(all_times) and direct == all_times, "address uniqueness")
    allowed = [l for l in product(range(modQ), repeat=n) if not any(charge(H,modQ,l))]
    require(len(allowed) == modQ**(n-m), "zero-charge count")
    slot = {u: [] for u in Bm}
    for t,v,s in times:
        u = tuple(b%2 for b in v)
        slot[u].append((t,v,s))
    # Use all zero-charge labels for the direct frequency incidence
    # check, then assign arbitrary deterministic heavy masses to
    # compare the lifted versus projected quartet counts below.
    def masses(s):
        code = sum((i+1)*x for i,x in enumerate(s))
        return [allowed[k] for k in range(len(allowed)) if (7*k+code)%11 < 3]
    original = projected = unliftable = 0
    for u in Bm:
        lift = image(H,4,u)
        require(len(slot[u]) == N, "time fiber size")
        require({s for t,v,s in slot[u]} == {vecsum(4,t,lift) for t in TV}, "time fiber")
        # Test independence of lift by its induced representative.
        other = image(H,4,tuple((2+x)%4 for x in u))
        for t,v,s in slot[u]:
            require(rep(vecsum(4,s,neg(lift))) == rep(vecsum(4,s,neg(other))) == t,
                    "noncanonical lift")
        masses_slot = [(t,v,s,l) for t,v,s in slot[u] for l in masses(s)]
        lhs = Fraction(len(masses_slot),1)/N0
        rhs = Fraction(modQ**m,N)*sum(len(masses(vecsum(4,t,lift))) for t in TV)
        require(lhs == rhs, "capacity normalization")
        # z1-z2-z3+z4=0 iff z1+z4=z2+z3.  Every direct time
        # pair has an associated quotient pair; possible extra
        # coincidences use the same slot and quotient only.
        exact, reduced = Counter(), Counter()
        for (t0,v0,s0,l0),(t1,v1,s1,l1) in product(masses_slot, repeat=2):
            ls = vecsum(modQ,l0,l1)
            ss = vecsum(4,s0,s1)
            ds = rep(vecsum(4,t0,t1))
            require(ds == rep(vecsum(4,ss,neg(lift),neg(lift))), "quotient pair")
            exact[ss,ls] += 1
            reduced[ds,ls] += 1
        a = sum(x*x for x in exact.values())
        b = sum(x*x for x in reduced.values())
        require(a <= b, "projection loses exact relation")
        original += a
        projected += b
        unliftable += b-a
    require(Fraction(N**3, modQ**(3*m)) == N0**3, "cubic count scale")
    require(original > 0 and unliftable > 0, "reverse implication insensitive")
    print("n",n,"Q",modQ,"N0",N0,"times",N*q,
          "quartets direct",original,"quotient",projected,"extra",unliftable)


def collisions():
    # For each tested cylinder the total number of heavy atoms
    # on all colliding addresses is bounded by twice the total
    # competing mass divided by the heavy threshold.
    tests = fail_bad = 0
    for v in product(range(5),repeat=5):
        for tau in range(1,5):
            heavy = sum(x >= tau for x in v)
            if heavy > 1:
                remaining = sum(v)-max(v)
                require(tau*heavy <= 2*remaining, "competing mass")
                fail_bad += tau*heavy > remaining
                tests += 1
    require(fail_bad, "factor-two negative control")
    print("competing mass tests",tests,"missing factor-two failures",fail_bad)


if __name__ == "__main__":
    H = [(1,0),(0,1),(1,1),(1,1)]
    for mQ in [2,3,4]:
        case(H, mQ)
    broken = [(1,1)]*len(H)
    restored = {image(broken,2,v) for v in product(range(2),repeat=2)}
    require(len(restored) < 4, "rank-deficient negative control")
    print("missing unit rows, quotient image order",len(restored),"of 4")
    collisions()
