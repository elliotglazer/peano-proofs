"""Exact small tests for pgd:joint, pgd:toggle, pgd:sign and pgd:deficit."""
from fractions import Fraction as Fr
from itertools import product
from collections import Counter


def bits(x):
    return bin(x).count("1")


def subs(mask):
    x = mask
    while x:
        yield x
        x = (x - 1) & mask


def exponents():
    # A degree-five array on [10], with three two-site extra pools.
    d, retained, modulus = 5, 15, 36
    w = [0] + [(x * x + 7 * x + 3 * bits(x) + 1) % modulus
               if bits(x) <= d else 0 for x in range(1, 1024)]
    choices = [[k << (4 + 2 * j) for k in range(4)] for j in range(3)]
    stages = paired = bad_conjugate = 0
    for aa in product(*choices):
        prev = w
        extra = sum(aa)
        for j, aj in enumerate(aa, 1):
            extra -= aj
            allow = retained | extra
            nex = [0] * 1024
            for x in [0] + list(subs(allow)):
                nex[x] = sum(prev[x | r] for r in subs(aj)) % modulus
                direct = sum(w[x | sum(rs)] for rs in
                             product(*(subs(a) for a in aa[:j]))) % modulus
                assert nex[x] == direct
                if bits(x) > d - j:
                    assert not nex[x]
                stages += 1
            for x in range(16):
                lhs = (nex[0] + sum(nex[t] for t in subs(x))) % modulus
                union = sum(prev[t] for t in subs(aj | x))
                fx = sum(prev[t] for t in subs(x))
                assert lhs == (union - fx) % modulus
                paired += 1
                bad_conjugate += lhs != (union + fx) % modulus
            prev = nex
    assert bad_conjugate > 0
    print("derivative stage cells", stages, "pairings", paired,
          "rejected unbarred identities", bad_conjugate)


def toggles():
    # Witness r-1 retained sites and one free site, three others in the pool.
    checked = failures_with_higher = 0
    for r in range(2, 6):
        wi, bit = (1 << (r-1)) - 1, 1 << (r-1)
        for coef in range(1, 12):  # exponents of the squares modulo 12
            for a in range(8):
                choice = (a << r)
                other = (3 + a * a + 5 * bits(wi)) % 12
                actual = [(other + coef * bool((choice + t) & bit)) % 12
                          for t in (0, bit)]
                assert actual[0] != actual[1]
                assert max(v != 0 for v in actual)
                checked += 1
                # A forbidden larger term with the opposite exponent can cancel.
                if choice:
                    example = [(coef * bool(t) - coef * bool(t and choice)) % 12
                               for t in (0, bit)]
                    failures_with_higher += example == [0, 0]
    assert failures_with_higher > 0
    print("toggle pairs", checked, "cancellation if not maximal", failures_with_higher)


def signs(n):
    # Each truth table with q(0)=0 appears once. The submask transform is its ANF.
    order = 1 << n
    points = list(range(order))
    results = Counter()
    mins = {}
    for z in range(1 << (order - 1)):
        q = [0] + [(z >> i) & 1 for i in range(order-1)]
        anf = q[:]
        for j in range(n):
            b = 1 << j
            for i in points:
                if i & b:
                    anf[i] ^= anf[i ^ b]
        deg = max([bits(i) for i in points if anf[i]] + [0])
        pos = q.count(0)
        period = 0
        diffs = []
        for y in points:
            flips = sum(q[x ^ y] ^ q[x] for x in points)
            diffs.append(flips)
            period += flips == 0
        for m in range(max(2, deg), n+1):
            # Work at denominator order**2. D = 4 (b-t)(1-b).
            lower = order >> m
            deficit = 4 * (pos - lower) * (order - pos)
            total = 0
            for y in points:
                eps = 2 * diffs[y] - 4 * lower * q[y]
                assert eps >= 0
                if not q[y] and diffs[y]:
                    assert eps >= 4 * lower
                total += eps
            assert total == deficit
            assert deficit >= 4 * lower * (pos-period)
            if pos == order:
                results[m, "all"] += 1
            elif pos == lower:
                assert pos == period and deg == m
                results[m, "boundary"] += 1
            else:
                assert deficit >= 2 * lower * lower
                results[m, "gap"] += 1
                mins[m] = min(mins.get(m, order * order), deficit)
    print("sign truth tables", 1 << (order-1), "cases", sorted(results.items()))
    print("smallest positive sign deficits",
          [(m, str(Fr(v, order * order))) for m, v in sorted(mins.items())])


def scalar_identity():
    # Complex pairs of rational numbers, no floating point.
    def avg(zs):
        return (Fr(sum(x for x, y in zs), len(zs)),
                Fr(sum(y for x, y in zs), len(zs)))

    def mul(z, w):
        return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]

    def shift_abs2(z, x):
        return (z[0]-x)**2 + z[1]**2

    roots = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    tested = 0
    for phases in product(range(4), repeat=3):
        f = (0,) + phases
        mean = avg([roots[i] for i in f])
        for d in (2, 3, 4):
            t = Fr(1, 2**d)
            a = 1-2*t
            rhs = 0
            for i in range(4):
                z = roots[f[i]]
                child = avg([roots[(f[(x+i)%4]-f[x]-f[i])%4] for x in range(4)])
                dc = a*a-shift_abs2(child, 2*t)
                rhs += dc + shift_abs2(mul(z, (child[0]-2*t, child[1])), a)
            assert rhs / 4 == 2*a*((1-t)**2-shift_abs2(mean, t))
            tested += 1
    print("expanded conditional deficit identities on cyclic four", tested)


if __name__ == "__main__":
    exponents()
    toggles()
    signs(4)
    scalar_identity()

