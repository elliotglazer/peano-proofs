"""SW-EXAMPLES. Exact finite checks for the block interchange paper.

Matrices are tuples of rows with integer or Fraction entries. These tests
exercise the displayed constructions on rational data, not general paths.
"""

from fractions import Fraction as F
from itertools import combinations, permutations


class CheckFailed(ValueError):
    pass


def require(ok, name):
    if not ok:
        raise CheckFailed(name)


def must_reject(name, check, *args):
    try:
        check(*args)
    except CheckFailed as exc:
        if exc.args != (name,):
            raise
    else:
        raise CheckFailed(f"Invalid data accepted by {name}")


def matrix(n, entry):
    return tuple(tuple(entry(r, c) for c in range(n)) for r in range(n))


def diag(*values):
    return matrix(len(values), lambda r, c: values[r] if r == c else 0)


def eye(n):
    return diag(*([1]*n))


def trans(a):
    return tuple(zip(*a))


def mul(a, b):
    cols = trans(b)
    return tuple(tuple(sum(x*y for x, y in zip(row, col, strict=True))
                       for col in cols) for row in a)


def negate(a):
    return tuple(tuple(-x for x in row) for row in a)


def blocks(a, b):
    return (tuple(row + (0,)*len(b) for row in a)
            + tuple((0,)*len(a) + row for row in b))


def pair(j, k, constraints=(), gram=None):
    n = len(j)
    gram = eye(n) if gram is None else gram
    for a in (j, k):
        require(mul(trans(a), gram) == negate(mul(gram, a)), "adjoint")
        require(mul(a, a) == negate(eye(n)), "square")
        for b in constraints:
            require(mul(a, b) == mul(b, a), "commutant")
    require(mul(j, k) == negate(mul(k, j)), "anticommutation")


def projection(pairs):
    """Project onto the span of c_i e_i + s_i e_(i+m)."""
    m = len(pairs)
    require(all(x*x + y*y == 1 for x, y in pairs), "unit directions")

    def entry(r, c):
        if r % m != c % m:
            return 0
        v = pairs[r % m]
        return v[r // m]*v[c // m]

    a = matrix(2*m, entry)
    require(trans(a) == a == mul(a, a), "projection")
    return a


def skew_dimension(*constraints):
    """Row reduce the images of the elementary skew matrices under commutators."""
    n = len(constraints[0])
    pivots = {}
    for a, b in combinations(range(n), 2):
        v = []
        for p in constraints:
            for r in range(n):
                for c in range(n):
                    v.append(F((r == a)*p[b][c] - (r == b)*p[a][c]
                               - (c == b)*p[r][a] + (c == a)*p[r][b]))
        for i in sorted(pivots):
            if v[i]:
                v = [x - v[i]*y for x, y in zip(v, pivots[i])]
        i = next((k for k, x in enumerate(v) if x), None)
        if i is not None:
            pivots[i] = [x/v[i] for x in v]
    return n*(n-1)//2 - len(pivots)


def left(q):
    a, b, c, d = q
    return ((a, -b, -c, -d), (b, a, -d, c),
            (c, d, a, -b), (d, -c, b, a))


def plane(x, y):
    return ((x, -y), (y, x))


J = left((0, 1, 0, 0))
K = left((0, 0, 1, 0))
R = plane(0, 1)
U = blocks(R, negate(R))
T = blocks(R, R)
P = diag(1, 1, 0, 0)


def constraints():
    pair(J, K)
    # Realification of the pair (3) commuting with complex multiplication T.
    v = ((0, 0, -1, 0), (0, 0, 0, -1), (1, 0, 0, 0), (0, 1, 0, 0))
    pair(U, v, (T,))
    require(skew_dimension(T, P) == 2, "separate complex lines")
    d = diag(1, 2, 3, 4)
    inv = diag(1, F(1, 2), F(1, 3), F(1, 4))
    j, k = [mul(inv, mul(a, d)) for a in (J, K)]
    pair(j, k, (), mul(d, d))
    must_reject("adjoint", pair, j, k)
    must_reject("anticommutation", pair, J, J)
    must_reject("commutant", pair, U, v, (T, P))
    must_reject("square", pair, matrix(4, lambda r, c: 2*J[r][c]), K)

    x, y = (F(3, 5), F(4, 5)), (F(5, 13), F(12, 13))
    distinct, equal = projection([x, y]), projection([x, x])
    require(skew_dimension(P) == 2, "real flag")
    require(skew_dimension(P, distinct) == 0, "two simple angles")
    require(skew_dimension(P, equal) == 1, "repeated angle")
    require(mul(T, equal) == mul(equal, T) and mul(T, T) == negate(eye(4)),
            "invertible commuting skew matrix")
    p = blocks(eye(4), diag(0, 0, 0, 0))
    q = projection([(F(a*a-1, a*a+1), F(2*a, a*a+1)) for a in range(2, 6)])
    require(skew_dimension(p) == skew_dimension(q) == 12, "separate flags")
    require(skew_dimension(p, q) == 0, "simultaneous flags")
    rep = projection([x]*4)
    require(skew_dimension(p, rep) == 6, "four equal angles")
    a, b = blocks(J, J), blocks(K, K)
    pair(a, b, (p, rep))
    must_reject("commutant", pair, a, b, (p, q))
    must_reject("unit directions", projection, [(F(3, 5), F(3, 5))])


def disk(x, y):
    r = x*x + y*y
    return left((2*x/(1+r), 2*y/(1+r), (1-r)/(1+r), 0))


def based(q, s, correct=True):
    x, y = q
    r = 1 - s
    a = disk(r*x, r*y)
    if correct:
        a = mul(a, trans(disk(r, F(0))))
    require(mul(trans(a), a) == eye(4), "unit quaternion")
    if s == 1 or q == (1, 0):
        require(a == eye(4), "based boundary")
    if s == 0:
        require(a == left((x, y, 0, 0)), "initial loop")
    return a


def fourfold(q, s):
    # Conjugation on (i,j,k). The plane is (j,k), so i is the chosen axis.
    a = based(q, s)
    conj = diag(1, -1, -1, -1)
    rot = mul(mul(a, conj), mul(a, conj))
    b = eye(6)
    for axis, u, v in [(2, 0, 1), (0, 2, 3), (0, 4, 5)]:
        ix = {axis: 1, u: 2, v: 3}
        h = matrix(6, lambda r, c: rot[ix[r]][ix[c]]
                   if r in ix and c in ix else int(r == c))
        b = mul(b, h)
    require(mul(b, trans(b)) == eye(6), "overlapping axes")
    if s == 1 or q == (1, 0):
        require(b == eye(6), "fourfold boundary")
    if s == 0:
        x, y = q
        z = plane(x*x-y*y, 2*x*y)
        require(b == blocks(blocks(z, z), z), "three simultaneous planes")


def rotations():
    for t in (F(j, 4) for j in range(5)):
        x, y = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        z = (x*x-y*y, 2*x*y)
        for s in (F(j, 3) for j in range(4)):
            for sign in (1, -1):
                based((sign*z[0], sign*z[1]), s)
            for q in [(x, y), (-y, x), (-x, -y), (y, -x)]:
                fourfold(q, s)
    must_reject("based boundary", based, (F(1), F(0)), F(1, 3), False)


def determinant_winding(second_sign):
    """Determinant of diag(z,z) or diag(z,conjugate(z)) along the path."""
    roots = ((1, 0), (0, 1), (-1, 0), (0, -1))
    turns = 0
    previous = 0
    # For z=p^2 the determinant phase is zero or 8*arctan(t).
    # Its speed is at most 8. A step of 1/32 moves by at most 1/4.
    for j in range(33):
        t = F(j, 32)
        x, y = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        a, b = x*x-y*y, 2*x*y
        u, v = a*a-second_sign*b*b, (1+second_sign)*a*b
        current = max(range(4), key=lambda k: u*roots[k][0] + v*roots[k][1])
        step = (current - previous) % 4
        require(step != 2, "quarter-turn mesh")
        turns += -1 if step == 3 else step
        previous = current
    require(turns == 0, "determinant winding")


def signs():
    determinant_winding(-1)
    must_reject("determinant winding", determinant_winding, 1)
    for m in range(2, 21, 2):
        # Multiply the Clifford generators in order twice, including e_i^2=-1.
        word, sign = set(), 1
        for i in list(range(m))*2:
            sign *= (-1)**sum(j >= i for j in word)
            word.symmetric_difference_update([i])
        require(not word and sign == (-1)**(m//2), "spin lift")
    swap = str.maketrans("12", "21")
    words = ["".join(p) for p in permutations("c1u2")]
    require(len(words) == 24 and all(w != w.translate(swap) for w in words),
            "free labels")
    first = ["c1u2", "cu12", "c2u1"]
    second = [w.translate(swap) for w in first]
    require(first[-1] == second[0] and second[-1] == first[0], "label joins")


if __name__ == "__main__":
    constraints()
    rotations()
    signs()
    print("SW-EXAMPLES passed: commutants, Gram matrices, 40 double and 80 fourfold samples")
    print("Checked determinant winding, 10 spin signs and 24 label orders.")
    print("Rejected 8 invalid controls.")
