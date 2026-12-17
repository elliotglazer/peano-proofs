"""Finite checks for the three topology papers, Python 3.11+.
These test the algebra and the size bounds in the manuscript. They do
not construct spectra or check their homotopy groups.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def multiply(left, right, modulus):
    out = [0]*(len(left)+len(right)-1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                out[i+j] = (out[i+j]+a*b) % modulus
    return out


def compose(first, second, modulus):
    out = [first[-1]]
    for a in reversed(first[:-1]):
        out = multiply(out, second, modulus)
        out[0] = (out[0]+a) % modulus
    return out


def divide_power(c, g, modulus):
    # Monic long division, no division by p. Verify an actual polynomial
    # identity before using the quotient for any kernel tests.
    b = len(g)-1
    check(g[b] == 1 and b >= 1, (b, g[b]))
    rem = [0]*c+[1]
    h = [0]*max(1, c-b+1)
    for i in reversed(range(c-b+1)):
        h[i] = rem[i+b]
        for j, a in enumerate(g):
            rem[i+j] = (rem[i+j]-h[i]*a) % modulus
    check(not any(rem[b:]), (c, g, rem))
    check(all((a+v) % modulus == (i == c)
              for i, (a, v) in enumerate(zip(multiply(h, g, modulus), rem))),
          (c, g, h, rem))
    return h, rem[:b]+[0]*max(0, b-len(rem))


def check_lenses():
    # The first sweep uses the multiplicative formal group. The second
    # tests just the coefficient hypotheses in higher weights on iterates
    # of p*x+x^(p^k), without a formal-group realization assumption.
    count = restrictions = smaller = 0
    for k, p, r in ([(1, p, r) for p in (2, 3, 5, 7, 11) for r in (1, 2)] +
                    [(1, p, 3) for p in (2, 3, 5)] +
                    [(k, p, r) for k in (2, 3) for p in (2, 3) for r in (1, 2)
                     if p**(k*r) <= 150]):
        a, b = p**((r-1)*k), p**(r*k)
        for t in range(1, 9):
            m = p**t
            c = b+(t-1)*(b-a)
            if k == 1:
                g = [0]+[comb(b, j) % m for j in range(1, b+1)]
            else:
                base = [0, p]+[0]*(p**k-2)+[1]
                g = [0, 1]
                for _ in range(r):
                    g = compose(base, g, m)
            check(len(g) == b+1 and g[0] == 0, g)
            check(all(j % p == 0 for j in g[:b]), g)
            if t >= 2:
                check(all(j % (p*p) == 0 for j in g[:a]), (k, p, r, t, a))
                check(g[a] % (p*p) == p, (k, p, r, t, g[a]))
            h, rem = divide_power(c, g, m)
            _, previous = divide_power(c-1, g, m)
            check(not any(rem) and h[0] != 0, (k, p, r, t, c))
            check(previous == [0]*(b-1)+[(-p)**(t-1) % m], (k, p, r, t, previous))
            smaller += c < 1+(b-1)*t
            for n in (1, b, c+2):
                # A kernel witness at n+c-1 that still restricts to
                # something nonzero at n. It fails at the very next stage.
                f = [0]*(n-1)+h
                image = multiply(g, f, m)
                check(image == [0]*(n+c-1)+[1] and any(f[:n]), (k, p, r, t, n))
                restrictions += 1
            count += 1
    # A constant term that is a unit destroys the cutoff.
    check(any(divide_power(4, [1, 2, 1], 8)[1]), "unit-constant control")
    check(smaller > 0 and restrictions == 3*count, count)
    print("Lens cutoffs and sharp predecessors", count, "strict improvements", smaller,
          "kernel witnesses", restrictions, "unit-constant control rejected")


def add(table, term, scale):
    table[term] += scale
    if table[term] == 0:
        del table[term]


def extend(op, vector):
    out = Counter()
    for term, value in vector.items():
        for key, coefficient in op(term).items():
            add(out, key, coefficient*value)
    return out


def differential(term):
    # r^A h_I where dh_i=r_i and the h_i are in exterior order.
    a, indices = term
    out = Counter()
    for j, i in enumerate(indices):
        new = list(a)
        new[i] += 1
        add(out, (tuple(new), indices[:j] + indices[j+1:]), (-1)**j)
    return out


def integrate(term):
    # The path on the coefficient sends z_i to d(u^(i+1) h_i) and
    # the chosen disk goes to u^(i+1) h_i. Write du on the left.
    a, indices = term
    power = sum((i+1)*(m+(i in indices)) for i, m in enumerate(a))
    out = Counter()
    for i, m in enumerate(a):
        if m and i not in indices:
            new = list(a)
            new[i] -= 1
            sign = (-1)**sum(j < i for j in indices)
            add(out, (tuple(new), tuple(sorted(indices+(i,)))),
                sign*Fraction((i+1)*m, power))
    return out


def check_cones():
    n = 4
    zero = (0,)*n
    tested = relative = wrong_cone = wrong_shift = 0
    for length in range(n+1):
        for indices in combinations(range(n), length):
            if indices:
                # d(sx) = (r_l x, -s dx) in the cone, while the exterior
                # model identifies sx with (-1)^degree(x) x h_l.
                k, last = length-1, indices[-1]
                dx = differential((zero, indices[:-1]))
                coeff = tuple(int(i == last) for i in range(n))
                rhs = Counter({(coeff, indices[:-1]): 1})
                for (a, subs), mult in dx.items():
                    add(rhs, (a, subs+(last,)), (-1)**k*mult)
                lhs = differential((zero, indices))
                check({key: (-1)**k*x for key, x in lhs.items()} == rhs, indices)
                wrong_shift += int(lhs != rhs)
            for a in product(range(3), repeat=n):
                x = (a, indices)
                b = differential(x)
                check(not extend(differential, b), ('d squared', x))
                kh, kb = integrate(x), extend(integrate, b)
                dkh = extend(differential, kh)
                dkh.update(kb)
                actual = {key: val for key, val in dkh.items() if val}
                expected = {} if x == (zero, ()) else {x: 1}
                check(actual == expected, ('interval', x))
                tested += 1
                if indices:
                    # For the identity stage map, d(Kx,Kb) = (x,-b).
                    check(extend(differential, kb) == b, ('relative', x))
                    relative += 1
                    wrong_cone += int(bool(kb))
    check((tested, relative, wrong_shift) == (1296, 1215, 7), 'counts')
    check(wrong_cone == relative, wrong_cone)
    print("Path identities", tested, "relative classes", relative,
          "incorrect cone signs rejected", wrong_cone, "incorrect shifts rejected", wrong_shift)


def bar_rank(n, length):
    # Normalized mod-two boundary on nondegenerate tuples, with trivial
    # coefficients. The empty word spans degree zero.
    permutations_n = list(permutations(range(n)))
    nonidentity = permutations_n[1:]
    index = {g: i for i, g in enumerate(nonidentity)}
    table = {(g, h): tuple(g[i] for i in h) for g, h in product(nonidentity, repeat=2)}

    def bit(word):
        idx = 0
        for g in word:
            if g not in index:
                return 0
            idx = idx*len(nonidentity)+index[g]
        return 1 << idx

    pivots = {}
    for word in product(nonidentity, repeat=length):
        vector = bit(word[1:]) ^ bit(word[:-1])
        for j in range(1, length):
            v = table[word[j-1], word[j]]
            vector ^= bit(word[:j-1]+(v,)+word[j+1:])
        while vector:
            p = vector.bit_length()-1
            if p not in pivots:
                pivots[p] = vector
                break
            vector ^= pivots[p]
    return len(pivots), len(nonidentity)**length


def check_weights(bound=32):
    # Enumerate the positive generators dual to monomials with positive
    # exponent at d_0 and count all their polynomial products by bidegree.
    dims = Counter({(0, 0): 1})
    k = 1
    generators = 0
    deficits = [1]+[0]*(bound//3)
    while (w := 2**k) <= bound+1:
        degrees = [w-2**i for i in range(k)]
        for exponents in product(*(range(bound//d+1) for d in degrees)):
            e = sum(d*j for d, j in zip(degrees, exponents))
            if not exponents[0] or e > bound:
                continue
            generators += 1
            i = e-w//2
            if i > 0:
                for a in range(i, len(deficits)):
                    deficits[a] += deficits[a-i]
            else:
                check((e, w) == (1, 2), ('zero defect', e, w))
            for degree in range(e, bound+1):
                for weight in range(w, 2*bound+1, 2):
                    extra = dims[degree-e, weight-w]
                    if extra:
                        dims[degree, weight] += extra
        k += 1

    def at_stage(d, particles):
        return sum(val for (e, w), val in dims.items() if e == d and w <= particles)

    for d in range(1, bound+1):
        whole = at_stage(d, 2*bound)
        check(at_stage(d, 2*d) == whole, (d, whole))
        check(at_stage(d, 2*d-1) == whole-1, ('preceding stage', d, whole))
    stable = previous = 0
    for j in range(1, len(deficits)):
        value = sum(deficits[:j+1])
        for h in (2*j+1, 2*j+2):
            for d in range(3*j, bound+1):
                check(at_stage(d, 2*d)-at_stage(d, 2*d-h) == value, ('range', d, h, value))
                stable += 1
            d = 3*j-1
            check(at_stage(d, 2*d)-at_stage(d, 2*d-h) == value-1, ('sharp', d, h, value))
            previous += 1
    print("Stable codimensions", stable, "strict boundary cases", previous)
    samples = []
    for n in range(1, 5):
        ranks = [None]+[bar_rank(n, j) for j in range(1, 4)]
        for d in (1, 2):
            homology = ranks[d][1]-ranks[d][0]-ranks[d+1][0]
            check(homology == at_stage(d, n), ('bar', d, n, homology))
            samples.append((n, d, homology))
    print("Particle generators", generators, "sharp degrees", bound)
    print("Normalized bars (particles, degree, dimension)", samples)


if __name__ == "__main__":
    check_cones()
    check_lenses()
    check_weights()
