"""Integer and rational controls for the quaternion transfer in dimension three.

Run with Python 3.11 or later. The checks are finite models and scalar bounds.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt


def require(ok, where):
    if not ok:
        raise ArithmeticError(where)


def scalar():
    # Compare the X-exponents in the proof. One exponent unit absorbs fixed
    # numerical factors. h = log_2 X, and 10^12*h < X^(1/100) at the floor.
    h = 2**664
    require(100*(40+664) < h and 2**42 < h, "fixed floor")
    r, l, w, boxes, cluster = 100000, 26000, 25700, 51000, 52900
    require(6000*16 < r-1 < r < 6000*20, "large shell range")
    require(3000*16 < 2*l-1 < 2*l < 3000*20, "small shell range")
    require(6000 > (2*25+11)*64 and 25 > 12+11, "real approximation")
    require(2000*boxes > 1017*r + 2000*(118+4+2), "cover")
    require(boxes+cluster+3+6 < 4*l and 2*l+1 < cluster, "heavy boxes")
    require(4*5000+3*l+6 < 4*l, "hyperplane omissions")
    require(4*l-5000+1 < r-1, "rank three integrality")
    require(4*l-cluster+3 < 2*w and 3*l-cluster-5000+2 < w, "inverse")
    require(l > w+1+5 and 3*w+1 < r-1, "scale separation")
    require(2*20000+2*w+1 < r-1, "small-prime packing")
    require(3*(4*w-r)+5 < 20000-80, "large-prime packing")
    require(2*1000+3*(w+200)+2 < r-1, "dyadic uniqueness")
    require(4096*2*l < 10**12 and 2*w+10 < 52002, "common denominators")
    require(2*99**1000*2**13 < 100**1000, "rotation block")
    require(3**3 < 2**5, "prime drift")

def mul(x, y):
    a, b, c, d = x
    s, t, u, v = y
    return (a*s-b*t-c*u-d*v, a*t+b*s+c*v-d*u,
            a*u-b*v+c*s+d*t, a*v+b*u-c*t+d*s)


def conj(x):
    a, b, c, d = x
    return a, -b, -c, -d


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def shell(p):
    span = range(-isqrt(p), isqrt(p)+1)
    for s, t, u in product(span, repeat=3):
        d = p-s*s-t*t-u*u
        if d >= 0 and isqrt(d)**2 == d:
            yield s, t, u, isqrt(d)
            if d:
                yield s, t, u, -isqrt(d)


def hopf():
    count = 0
    for p in range(3, 100, 2):
        if any(p % d == 0 for d in range(2, p)):
            continue
        histogram = Counter()
        for v in shell(p):
            a = mul(mul(v, (0, 1, 0, 0)), conj(v))
            require(a[0] == 0 and dot(a, a) == p*p, "Hopf length")
            histogram[a] += 1
            count += 1
        require(max(histogram.values()) <= 12, "multiplicity")
        for a, n in histogram.items():
            require(histogram[tuple(-x for x in a)] == n, "symmetry")
    return count


def vector_lengths():
    axes = [(1, 1, 0), (1, 1, 1), (2, 0, 0), (-2, 4, 6), (5, 2, 1)]
    checks = 0
    asymmetric = False
    for p in (59, 61, 67, 71):
        for axis in axes:
            counts = Counter()
            for w in shell(p):
                v = mul(mul(w, (0,)+axis), conj(w))
                require(v[0] == 0 and dot(v, v) == p*p*dot(axis, axis),
                        "vector length")
                counts[v] += 1
                checks += 1
            require(max(counts.values()) <= 12, "vector multiplicity")
            reflected = Counter({tuple(-x for x in v): n for v, n in counts.items()})
            asymmetric |= counts != reflected
            law = counts + reflected
            for v, n in law.items():
                require(law[tuple(-x for x in v)] == n <= 24, "symmetric law")
    require(asymmetric, "need a sign for general axes")
    return checks


def prime_rotations():
    cases = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        a, b = next((a, b) for a, b in product(range(p), repeat=2)
                    if (a*a+b*b+1) % p == 0)
        choices = {}
        for v in shell(p):
            r, s, t, u = v
            col = ((r+a*t+b*u) % p, (-s+b*t-a*u) % p)
            if col == (0, 0):
                col = ((s+b*t-a*u) % p, (r-a*t-b*u) % p)
            x, y = col
            require(x or y, "rank zero")
            line = p if not x else y*pow(x, -1, p) % p
            choices[line] = v

        require(len(choices) == p+1, "missing lines")
        for vec in product(range(p), repeat=3):
            if not any(vec):
                continue
            z = (0,)+vec
            lost = sum(all(x % p == 0 for x in mul(mul(conj(v), z), v))
                       for v in choices.values())
            if dot(z, z) % p == 0:
                require(lost == 1, "nilpotent")
            else:
                require(lost <= 2, "unit determinant")
            cases += 1
    return cases


def skew():
    cases = 0
    basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    for q in range(2, 14):
        for b in (0, 1, q//2, q-1):
            x, beta = (0, 1, b, 0), (0, b, 0, b+1)

            def action(v):
                return tuple(s-t for s, t in zip(mul(x, v), mul(v, beta)))

            columns = [action(v) for v in basis]
            require(all(columns[i][j] == -columns[j][i]
                        for i, j in product(range(4), repeat=2)), "skew")
            t = q // gcd(q, *(x for c in columns for x in c))
            for rank in (3, 4):
                size = 0
                for v in product(range(q), repeat=rank):
                    image = action(v+(0,)*(4-rank))
                    size += all(x % q == 0 for x in image)
                index, rem = divmod(q**rank, size)
                require(rem == 0 and index % t == 0, "rank-three denominator")
                if rank == 4:
                    require(index >= t*t, "alternating quotient")
                cases += 1
    return cases


def pair_exponent(a, b):
    # v_(sqrt2)(a+b*sqrt2) truncated above at 3. In these tests at least
    # one coordinate of the scaled output has valuation at most two.
    if a % 2:
        return 0
    if b % 2:
        return 1
    return 2 if a % 4 else 3

def dyadic():
    cases = 0
    worst = F(0)
    units = list(product(range(4), repeat=2))
    b = [0, 16, 16, 17]
    for vec in product(units, repeat=3):
        r = sum(a % 2 for a, _ in vec)
        if not r:
            continue
        outcomes = []
        for i in range(3):
            (s, t), (x, y), (z, w) = vec[i:]+vec[:i]
            numerator = ((2*t, s), (x-z, y-w), (x+z, y+w))
            values = [pair_exponent(*v) for v in numerator]
            low = min(values)
            require(low <= 2, "unresolved valuation")
            outcomes.append((1-low, values.count(low)))
        if r == 3:
            require(all(step == 0 for step, _ in outcomes)
                    and (0, 1) in outcomes, "three units")
        else:
            require(outcomes.count((1, 2)) == 2, "one mixed unit")
        ratio = sum(F(3, 4)**step * b[new] for step, new in outcomes)/(3*b[r])
        require(ratio < F(99, 100), "dyadic weight")
        worst = max(worst, ratio)
        cases += 1
    return cases, worst


def frame(t):
    a, b = 2*t, 2
    d = 1+a*a+b*b
    rows = ((d-2*a*a, -2*a*b, -2*a), (-2*a*b, d-2*b*b, -2*b),
            (2*a, 2*b, 1-a*a-b*b))
    return [tuple(F(x, d) for x in row) for row in rows]


def det3(u, v, w):
    return sum(u[i]*(v[(i+1) % 3]*w[(i+2) % 3]
                     - v[(i+2) % 3]*w[(i+1) % 3]) for i in range(3))


def probes():
    count = 0
    frames = [frame(t) for t in range(1, 24)]
    for rows in frames:
        for i, j in product(range(3), repeat=2):
            require(dot(rows[i], rows[j]) == (i == j), "orthogonality")
    for first, second, third in combinations(frames, 3):
        require(det3(first[2], second[2], third[2]) != 0, "projection rank x")
        require(any(det3(first[0], first[1], v) for v in second[:2]),
                "projection rank y")
        count += 1
    return count

def lifted_rotations():
    # Conditional on the rational quaternion v, compare O_v^T H_3 S_t
    # acting on the lifted phase with its transpose on a physical vector.
    x = (2, -3, 5)
    y = (7, -11, 13)
    m = (17, 19, -23)
    cases = 0
    for t in (1, 2, 5, 23):
        first, second, third = frame(t)
        s, r = dot(first, y), dot(second, y)
        projection = ((s-r)/2, (s+r)/2, dot(third, x))
        for v in shell(13):
            rotated = mul(mul(conj(v), (0,)+projection), v)
            require(mul(v, rotated) == tuple(13*a for a in mul((0,)+projection, v)),
                    "skew identity")
            a, b, c = mul(mul(v, (0,)+m), conj(v))[1:]
            rational = tuple(c*z for z in third)
            radical = tuple(((a+b)*z + (b-a)*w)/2
                            for z, w in zip(first, second))
            require(dot(rotated[1:], m) == dot(rational, x) + dot(radical, y),
                    "lift/transpose order")
            require(dot(rational, rational) + 2*dot(radical, radical) == 13**2*dot(m, m)
                    and dot(rational, radical) == 0, "two embeddings")
            cases += 1
    return cases


def controls():
    # Without alternation the quotient may have order t rather than t^2.
    t = 11
    kernel = sum(v[0] == 0 for v in product(range(t), repeat=4))
    require(t**4 // kernel < t**2, "unrestricted linear map")
    # Choosing only the third axis gives no contraction on its own line.
    scaled = [(0, 0), (0, 0), (0, 1)]  # sqrt(2) times the rotated vector
    step = 1 - min(pair_exponent(a, b) for a, b in scaled)
    require(F(3, 4)**step == 1 > F(99, 100), "fixed-axis example")
    # The projected recovery would have rank defect on a repeated frame.
    rows = frame(1)
    require(det3(rows[2], rows[2], frame(2)[2]) == 0, "repeated frame")
    # Y=(3/5,4/5,0), R=13, c=2 and phase x=(1/2,0,0).
    # Midpoints of five intervals integrate each rounding law exactly.
    ys = [F(2*i+1, 10) for i in range(5)]
    rounded = sum((-1)**int(F(78, 5)+y) for y in ys)
    scaled = sum((-1)**(2*int(F(39, 5)+y)) for y in ys)
    require((rounded, scaled) == (1, 5), "order of scaling and rounding")


def labelled():
    # The two forms of a zero multiplier in §9. At k=1 only the matrix
    # convention is used. Each tuple gives the number of colours and the
    # size of a complete unit simplex with uniform edge weights.
    cases = 0
    for k, n in ((1, 2), (2, 3), (2, 4), (3, 4), (4, 5)):
        pairs = list(combinations(range(n), 2))
        weight = F(1, 2*len(pairs))
        q = min(F(sum(word[i] == word[j] for i, j in pairs), len(pairs))
                for word in product(range(k), repeat=n))
        require(q > 0 and 2*len(pairs)*weight == 1, "matrix multiplier")
        if k == 1:
            require(q == 1, "one-label cost")
            continue
        alpha, constant = F(k-1, k), F(1, k)-q
        gram = [[F(k*(i == j)-1, k-1) for i in range(k)] for j in range(k)]
        require(2*len(pairs)*weight*alpha == alpha, "simplex multiplier")
        require(alpha/(k-1)-constant == q, "simplex objective")
        for word in product(range(k), repeat=n):
            score = constant+2*weight*alpha*sum(gram[word[i]][word[j]]
                                               for i, j in pairs)
            cost = 2*weight*sum(word[i] == word[j] for i, j in pairs)
            require(score == cost-q >= 0, "all local labels")
            cases += 1
        if n == 3:
            require((q, constant, weight*alpha) == (F(1, 3), F(1, 6), F(1, 12)),
                    "triangle")
            require(all(any([e for e in pairs if word[e[0]] == word[e[1]]] == [pair]
                            for word in product(range(2), repeat=3)) for pair in pairs),
                    "triangle upper bound")
            require(len(pairs)*weight != 1, "ordered-pair control")
    # Verify log_2 Z_2 < 4,144,745 after removing the known power of two.
    b = 66+4*259025
    require(b*b < 2**(4144745-41-4*b), "five-label order")
    return cases


def main():
    scalar()
    print("Scalar bounds: passed")
    print("Prime Hopf parameters:", hopf())
    print("Integer-axis samples:", vector_lengths())
    print("Odd prime residue vectors:", prime_rotations())
    print("Alternating lattice models:", skew())
    states, ratio = dyadic()
    print("Dyadic states:", states, "worst expected ratio:", ratio)
    print("Projection triples:", probes())
    print("Mixed real/field rotations:", lifted_rotations())
    print("Simplex local assignments:", labelled())
    controls()
    print("Nonalternating, fixed-axis, repeated-frame and rounding controls: passed")


if __name__ == "__main__":
    main()
