"""HG-C03. Exact binary Fourier, projection and finite recovery controls."""
from fractions import Fraction as F
from itertools import combinations, product
import sys


def check(c, label):
    if not c:
        raise AssertionError(label)


def parity(u):
    return bin(u).count("1") % 2


def phase(u):
    return 1 - 2 * parity(u)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def finite_masks(n):
    size = 1 << n
    ix = range(size)
    y = [(x*x+2*x+3) % 11 - 5 for x in ix]
    z = [((x ^ 7)**3+2*x) % 13 - 6 for x in ix]
    h = [F(sum(a*phase(x&k) for x, a in enumerate(y)), size) for k in ix]
    check(sum(a*a for a in h) == F(dot(y, y), size), "Parseval")
    mass, local = {}, {}
    for s in ix:
        left = [x for x in ix if not x & ~s]
        right = [x for x in ix if not x & s]
        mass[s] = sum(sum(h[u ^ v]**2 for v in right)**2 for u in left)
        local[s] = sum(F(sum(y[x ^ t]*phase(x&u) for x in left), len(left))**4
                       for t in right for u in left) / len(right)
        check(mass[s] <= local[s], "47.1 conditional collision")
    check(any(mass[s] < local[s] for s in ix), "Jensen gap")
    for s in ix:
        for t in ix:
            if s & ~t == 0:
                index = 2**bin(s ^ t).count("1")
                check(local[t] <= local[s] <= index**3 * local[t], "46 subgroup bounds")
    zz = F(dot(z, z), size)
    corr = [F(sum(y[x ^ a]*z[x] for x in ix), size) for a in ix]
    tests = 0
    for fixed in ((), (1,), (2, 1)):
        choices = n-len(fixed)
        masks = []
        for colors in product(range(3), repeat=choices):
            row = fixed + colors
            masks.append(tuple(sum((c == b) << j for j, c in enumerate(row)) for b in (1, 2)))
        for m, r in masks:
            for c in (0, 1):
                # <A y,A z> directly versus expansion of A* A, with the
                # requested multiplicity even if a mask is empty.
                active = [u for u in ix if parity(u&m) == parity(u&r) == c]
                ay = [2*sum(h[u]*phase(u&x) for u in active) for x in ix]
                az = [F(z[x]+phase(c)*(z[x^m]+z[x^r])+z[x^m^r], 2) for x in ix]
                check(F(dot(ay, az), size) == corr[0]+phase(c)*(corr[m]+corr[r])+corr[m^r],
                      "47.1 charged cut")
                tests += 1
        collision = sum(mass[s << len(fixed)] * F(2**bin(s).count("1"), 3**choices)
                        for s in range(2**choices))
        for u, v in ((0, 1), (1, 0), (1, 1)):
            a = sum(corr[(m*u) ^ (r*v)]**2 for m, r in masks)/len(masks)
            check(a**2 <= zz**2 * collision, "47.1 mask Cauchy")
    # Conditional estimate cannot treat the second vector as mask-adaptive.
    at_zero = F(dot(y, y), size)
    check(at_zero**4 > at_zero**2 * collision, "adaptive z=T y obstructs estimate")
    print("mask dimension=%d charged=%d prescriptions=3 collision=%s" %
          (n, tests, collision))


def tr(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    cols = tr(b)
    return [[dot(x, y) for y in cols] for x in a]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def identity(n):
    return [[int(i == j) for i in range(n)] for j in range(n)]


def plus(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def solve(a, y):
    b = [list(map(F, r+s)) for r, s in zip(a, y)]
    for i in range(len(a)):
        pivot = next(j for j in range(i, len(b)) if b[j][i])
        b[pivot], b[i] = b[i], b[pivot]
        b[i] = [x/b[i][i] for x in b[i]]
        for j in range(len(a)):
            if i != j:
                b[j] = [x-b[j][i]*y for x, y in zip(b[j], b[i])]
    return [r[len(a):] for r in b]


def kernel():
    # Euclidean orthonormal coordinates in the finite probability spaces.
    # Operators L,R embed the two singular supports. The two mask cuts
    # average the four translates of each coordinate at cost 2.
    def embedding(order, charged):
        return [[F(phase(x) if charged else 1, 2)*int(j == i)
                 for j in range(3)] for i in order for x in range(4)]
    a = embedding([0, 1, 2], False)
    c = embedding([0, 1, 2], True)
    b = embedding([1, 2, 0], False)
    j = [[1, 2, -1], [2, 1, 1], [1, -1, 3]]
    r = mm(j, tr(j))
    y = [[F(1,3)], [F(-2,3)], [F(2,3)]]
    j0, jc = mm(mm(a, j), tr(b)), mm(mm(c, j), tr(b))
    r0, d = mm(j0, tr(j0)), mm(jc, tr(j0))
    check(r0 == mm(mm(a, r), tr(a)) and d == mm(mm(c, r), tr(a)), "49.1")
    check(d != mm(j0, tr(jc)), "49.1 reversed charge")
    preimage = solve(j, y)
    theta = 1 / mm(tr(preimage), preimage)[0][0]
    previous = 1
    for e in (F(1, 4), F(1, 16), F(1, 64), F(1, 256)):
        estimator = mm(d, solve(plus(r0, scale(e, identity(12))), mm(a, y)))
        shrink = mm(c, mm(r, solve(plus(r, scale(e, identity(3))), y)))
        check(estimator == shrink, "49.3 explicit charge transport")
        diff = plus(estimator, scale(-1, mm(c, y)))
        err = mm(tr(diff), diff)[0][0]
        check(0 < err < previous and err <= e/theta, "49.3 regularization")
        previous = err
    print("charged estimator theta=%s final squared error=%s" % (theta, previous))


def code_projector(eigen, size):
    mat = [[0]*size for _ in range(size)]
    for (a, b), eig in eigen.items():
        for x in range(size):
            mat[x][x ^ a] += eig*phase(x & b)
    return mat


def masks_on_codes():
    n = 8
    ident = identity(n)
    singular = [(a, b) for a, b in product(range(n), repeat=2) if a+b and not parity(a & b)]
    spaces = {tuple(sorted(((0, 0), (a, b), (c, d), (a ^ c, b ^ d))))
              for (a, b), (c, d) in combinations(singular, 2)
              if not parity((a & d) ^ (b & c))}
    masks = {(0, a) for a in range(1, n)}
    masks.update(tuple(sorted((0, a, b, a^b))) for a, b in combinations(range(1, n), 2))
    ok = bad = 0
    for s in sorted(spaces):
        u, v = s[1], s[2]
        for a, b in product((1, -1), repeat=2):
            # Multiplication W_u W_v = (-1)^(u_a dot v_b) W_(u+v).
            eigen = {s[0]: 1, u: a, v: b, s[3]: a*b*phase(u[0]&v[1])}
            proj = code_projector(eigen, n)
            check(mm(proj, proj) == scale(4, proj) and sum(proj[i][i] for i in range(n)) == n,
                  "real dimension-two code")
            for mask in sorted(masks):
                transverse = not any(all(not parity(x & t[1]) for t in s) for x in mask if x)
                avg = code_projector({(x, 0): 1 for x in mask}, n)
                iso = mm(mm(proj, avg), proj) == scale(4, proj)
                check(iso == transverse, "53.1 sharp transversality")
                if not transverse:
                    bad += 1
                    continue
                ok += 1
                new = {(x ^ a, b): eig for (a, b), eig in eigen.items()
                       if all(not parity(x & b) for x in mask) for x in mask}
                check(len(new) == 4, "53.2 new stabilizer size")
                target = code_projector(new, n)
                check(mm(mm(avg, proj), avg) == scale(len(mask), target), "53.2 image equality")
    forbidden = code_projector({(1, 1): 1}, n)
    check(mm(forbidden, forbidden) == scale(-1, ident), "nonsingular Weyl has no real sign")
    print("binary S=%d masks=%d transverse=%d rejected=%d" % (len(spaces), len(masks), ok, bad))


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("usage: python3 -I -B checks/transport.py")
    finite_masks(5)
    kernel()
    masks_on_codes()
    print("HG-C03 PASS including adaptive inputs, charge reversal and nontransverse controls")
