"""HJ-LW5. Check W2 and W17 on all edits of a non-singleton chart.

All complex values are Gaussian integer pairs. The equations tested are
homogeneous, so we work before normalizing coefficient vectors.
"""
from itertools import product


def require(ok):
    if not ok:
        raise ValueError("orbit check failed")


def rotate(z, p):
    x, y = z
    return ((x, y), (-y, x), (-x, -y), (y, -x))[p % 4]


def mul(z, w):
    x, y = z
    q, r = w
    return x*q-y*r, x*r+y*q


def conj(z):
    return z[0], -z[1]


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def measure(z):
    x, y = z
    return x*x+y*y


def total(terms):
    s = (0, 0)
    for z in terms:
        s = add(s, z)
    return s


def word(X, i, j):
    return X[i+j]  # (0,0) -> 0, (0,1) -> 1, (1,1) -> 2


logical = tuple(product(range(2), repeat=3))
eletters = tuple(product(range(2), repeat=4))


def support(a):
    return a[0] ^ a[1], a[2] ^ a[3]


def polar(q, i, j):
    return (q(i ^ j)-q(i)-q(j)) % 4


def labelling(q, a, x):
    return sum(polar(q, v, t) for v, t in zip(a, x)) % 4


def phase(q, a, X, block, loops=True):
    n = len(a)
    z = sum(word(X, block[i], block[i])*q(a[i]) for i in range(n)) if loops else 0
    z += sum(word(X, block[i], block[j])*polar(q, a[i], a[j])
             for i in range(n) for j in range(i+1, n))
    return z % 4


def setup_rows():
    # Four E labels in each summand, with disjoint supports and ||v||^2 = 4.
    q = lambda e: e
    v = {e: rotate((1, 0), j) for j, e in enumerate(eletters[1:5])}
    w = {e: rotate((1, 0), -j) for j, e in enumerate(eletters[5:9])}

    def wave(coeff, y, X):
        return total(rotate(z, phase(q, e, X, (0, 0, 1, 1))+labelling(q, e, y))
                     for e, z in coeff.items())
    R = {}
    for X in logical:
        R[X] = [(wave(v, y, X), wave(w, y, X)) for y in eletters]
        require(sum(measure(V) for V, W in R[X]) == 4*len(eletters))
        require(total(mul(W, conj(V)) for V, W in R[X]) == (0, 0))
    return R


def check(name, d, q, R):
    letters = tuple(product(range(d), repeat=4))
    marks = tuple(product(range(d), repeat=2))
    real = all(2*q(x) % 4 == 0 for x in range(d))
    for a, b, c in product(range(d), repeat=3):
        require((polar(q, a, b ^ c)-polar(q, a, b)-polar(q, a, c)) % 4 == 0)
    require(all(any(polar(q, a, b) for b in range(d)) for a in range(1, d)))
    changed_loop = 0
    bad_shape = 0
    checks = 0
    ps = {}
    for X in logical:
        for a in letters:
            z = phase(q, a, X, (0, 0, 1, 1))
            require(z == phase(q, support(a), X, (0, 1)))
            changed_loop += (z != phase(q, a, X, (0, 0, 1, 1), loops=False))
            ps[X, a] = z
    zero = (0, 0, 0)
    U = dict()
    for x in letters:
        base = {a: rotate(((7*j+3) % 19 - 8, (j*j+5*j+1) % 13 - 6), labelling(q, a, x))
                for j, a in enumerate(letters)}
        B = {b: total(v for a, v in base.items() if support(a) == b) for b in marks}
        for X in logical:
            G = dict.fromkeys(marks, (0, 0))
            for a in letters:
                b = support(a)
                G[b] = add(G[b], rotate(base[a], ps[X, a]))
            U[X, x] = total(G.values())
            for b in marks:
                angle = phase(q, b, X, (0, 1))
                require(G[b] == rotate(B[b], angle))
                require(measure(G[b]) == measure(B[b]))
                if real:
                    require(angle % 2 == 0 and mul(G[b], G[b]) == mul(B[b], B[b]))
                bad_shape += (G[b][0]**2+2*G[b][1]**2 != B[b][0]**2+2*B[b][1]**2)
                checks += 1
            require(G[(0, 0)] == B[(0, 0)])
            # Independent second tensor in g, with E support disjoint from v.
            # The first component survives precisely after integration over y.
            T = rotate((2, 1), labelling(q, letters[2], x)+ps[X, letters[2]])
            lhs = total(mul(add(mul(U[X, x], V), mul(T, W)), conj(V)) for V, W in R[X])
            require(lhs == mul(U[X, x], (4*len(eletters), 0)))
    # Use full n as s, verifying both readings of the covariance.
    for X in logical:
        require(sum(measure(U[X, x]) for x in letters) ==
                sum(measure(U[zero, x]) for x in letters))
        if real:
            require(total(mul(U[X, x], U[X, x]) for x in letters) ==
                    total(mul(U[zero, x], U[zero, x]) for x in letters))
    require(changed_loop > 0 and (bad_shape == 0 if real else bad_shape > 0))
    print("HJ-LW5", name, "all marked edits", checks, "W2 fibers", len(U),
          "omitted loop changes", changed_loop, "anisotropic changes", bad_shape)


def main():
    R = setup_rows()
    check("cyclic rotations", 2, lambda x: x, R)
    check("hyperbolic signs", 4, lambda x: 2*((x & 1)*(x >> 1)+(x & 1)) % 4, R)


if __name__ == "__main__":
    main()
