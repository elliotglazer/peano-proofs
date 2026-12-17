"""Exact diagnostics for Sampling rotations for prescribed distances and colour distributions.

Standard-library Python 3.11+. The estimates at the stated parameter floor
and the five-colour specialization use integers and fractions only.
These are regression and invalid-input tests. No graph is materialized.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt, prod


def require(test, why):
    if not test:
        raise ArithmeticError(why)


def budgets(b):
    require(b >= 66 and not b % 2, "floor")
    B = 1 << b
    M, scale = 1 << (2*b), 1 << (3*b)
    lam, s = b*scale, 32*b*M
    J, t, H, N = lam << 30, B // 4096, 16*b, M << 15
    # Logarithms of denominators and grid counts.
    require(b**8 <= B and (1 << (32*b)) > B**2 * (lam << 17),
            "power-sum error")
    require((2*s+1).bit_length()*B <= lam and 4*scale > 8*s,
            "scalar moment grid")
    log_m = (4*M*(2+2*b) + (2*b+2)*B
             + 2*B*(3*B*b+B+3*B*(b+1)) + 2*(b+B) + 3*B*(b+1))
    require(log_m <= (M*b << 10), "sum of local exponents")
    require(N*(1+512*b) <= (M*b << 25), "split pool")
    local = M*b << 26
    require(N*(1+512*b)+4*M*b+11*M*b+56*b <= local,
            "one field denominator")
    require(local+B*(11*M+1+8038*B)*b <= 64*lam, "common grid")
    require(local+B*(56+8*M)*b <= 64*lam, "common chords")
    require((2**16+128+35)*lam <= lam << 17, "length")
    require(3*local+5*(M*b << 10)+66*b+40 < lam << 16,
            "freezing the slow phase")

    # Prime choices and tail estimates.
    require(2*((M+b-1)//b)*H*256 < N-H, "collisions")
    require(2*(b+32*2048)**2 < (2048**2)*M and
            1+1+2**18+2 < 2**21, "separated choices")
    require(t >= 4*b and 3*t+2*b+1 <= 4*t and
            (2*b-10)*t > b*(t+1), "angular moment")
    require(4*t <= B//256 and 1+780*lam+2*b+10 < (lam << 16)-B//256,
            "rough inverse")
    grid_ratio = 2+5*b+local+B*(6+2*b)
    require(grid_ratio <= M*b << 27, "ratio to progression power")
    require(2**27+146*4096+256 <= 2**28, "regular images")
    require((M*b << 11)+2+3+6+2*b+grid_ratio+4*t <= M*b << 28,
            "frequent images")
    require(16*(local+2*b+5)+4*(5+4*(local+2*b+3)) <= M*b << 33,
            "determinant and fibres")
    require(2**33+4*2**28 < 2**34 and 2**35+1 < 2**39,
            "class union")
    require(4*(grid_ratio + (lam << (17+b))) < b << (4*b+21),
            "all grids")
    require((J >> b)*512 == M*b << 39 and 4*b < M, "sample budget")
    require((J.bit_length() < 4*b) and
            (J*b+B*(7*b+4+H*(16+2*b))) < 1 << (5*b), "rotation count")
    require(b+((b*b) << (48+7*b))+B*(local+4010*B*b) < 1 << (10*b),
            "translations")
    require(J+B+16*b+16 < 2*J, "weight denominator and height")


def fixed_constants():
    log_upper = sum(F((-1)**(j+1), (2**j)*j) for j in range(1, 8))
    require(log_upper < F(41, 100), "log(3/2)")
    h = F(1, 2**14)
    ln2_lower = F(2, 3)+F(2, 81)
    require(132*ln2_lower > 90 and
            ln2_lower + F(2, 5*3**5)*F(9, 8) < F(7, 10), "log(2)")
    require(3*(F(1, 2)-2*h-F(41, 100)-F(5, 90))-F(7, 450)-h*h > F(1, 16),
            "weighted disk area")
    require(192**2 <= 2**16, "directions per line")
    require(F(1, 256)+F(2, 2**12) < F(1, 128), "unit circle error")
    require(F(1, 2**16)+F(40, 2**20) < F(1, 4096), "sphere error")
    require(F(4, 2**20) < F(1, 4096), "rational rounding")
    require(F(1, 8) < (F(2, 5)-F(1, 32))**2, "test extension")
    require(F(7, 8)-F(7, 10) > F(1, 8), "exponential tail")
    b = 66 + 4*259025
    require(b == 1036166 and b < 2**20 and 31+3*b+20 == 3108549,
            "five-colour exponent")


def next_prime(n, residue):
    for q in range(n+1, 6*n+100):
        if q % 4 == residue and all(q % j for j in range(2, isqrt(q)+1)):
            return q
    raise ArithmeticError("diagnostic prime range")


def smooth(B):
    D0 = factorial(B*B)
    D = D0*D0
    R = isqrt(B**3)
    lines = {}
    count = 0
    for x, y in product(range(-R, R+1), repeat=2):
        m = x*x+y*y
        if not (0 < m <= B**3):
            continue
        z = m
        while gcd(z, D0) != 1:
            z //= gcd(z, D0)
        if z != 1:
            continue
        count += 1
        require(D % m == 0, "smooth denominator")

        # Store one signed primitive line representative.
        g = gcd(x, y) * (-1 if x < 0 or (x == 0 and y < 0) else 1)
        lines[x//g, y//g] = x, y, m
    require(16*count >= B**3 and 2**16*len(lines) >= B**3, "tiny disk")
    for residue in (1, 3):
        q = next_prime(B**3, residue)
        points = []
        for x, y, m in lines.values():
            u = pow(m, -1, q)
            a, b = (x*x-y*y)*u % q, 2*x*y*u % q
            require((a*a+b*b) % q == 1, "norm")
            points.append((a, b))
        require(len(set(points)) == len(lines), "distinct reductions")
        tests = [(0, 1), (1, 0), (2, 3)]
        if residue == 1:
            tests.append((1, next(t for t in range(q) if (1+t*t) % q == 0)))
        for a, b in tests:
            fibres = Counter((a*x+b*y) % q for x, y in points)
            require(max(fibres.values()) <= 2, "line-conic intersection")
    return count, len(lines)


def det(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in matrix[1:]])
               for j, x in enumerate(matrix[0]))


def arc(M, j, m):
    w = isqrt(m)
    if w*w == m:
        x = j+w*M
        return [M*M+x*x, M*M-x*x, 2*M*x]
    # Clear the conjugate denominator in Q(sqrt(m)).
    d, t, v = (1+m)*M*M+j*j, 2*j*M, (1-m)*M*M-j*j
    return [d*d-m*t*t, v*d+m*t*t, 2*M*(j*d-M*m*t),
            -t*(d+v), 2*M*(M*d-j*t)]


def arcs(*, duplicate=False, wrong_sign=False):
    checks = 0
    for M in (32, 128, 256):
        for m in (1, 2, 4, 5, 7, 10, 16):
            r = len(arc(M, 0, m))
            E = 4*M**3 if r == 3 else 64*(1+m)*M**10
            for js in combinations(range(7), r):
                if duplicate:
                    js = js[:-1] + (js[0],)
                mat = [arc(M, j, m) for j in js]
                vand = prod(y-x for x, y in combinations(js, 2))
                require(vand and det(mat), "arc rank")
                if wrong_sign:
                    E = -E
                require(det(mat) == E*vand, "arc determinant")
                checks += 1
    return checks


def collisions(ignore_other=False):
    checks = 0
    for slots in product(permutations(range(5), 2), repeat=3):
        counts = Counter(q for row in slots for q in row)
        bad = {i for i in range(3) if all(counts[q] > 1 for q in slots[i])}
        for k in range(1, len(bad)+1):
            for js in combinations(bad, k):
                seen = {q for i in range(3) if i not in js for q in slots[i]}
                if ignore_other:
                    seen.clear()
                repeated = 0
                for i in js:
                    for q in slots[i]:
                        repeated += q in seen
                        seen.add(q)
                require(4*repeated >= k*2, "collision charge")
                checks += 1
    return checks


def I(B, L, l, r, x):
    a = 64*B**2
    t, Q = (a-2)*L+x, a*L
    T = [1, t]
    for _ in range(2, l+r+1):
        T.append(2*t*T[-1]-Q*Q*T[-2])
    return 2*(T[-1]-T[abs(l-r)]*Q**(l+r-abs(l-r)))


def moments(short=False):
    B, L, s = 4, 5, 3
    xs = list(product(range(L), repeat=s))
    powers = [tuple(sum(x**d for x in row) for d in range(1, B+1))
              for row in xs]
    differences = [tuple(x-y for x, y in zip(X, Y))
                   for X in powers for Y in powers]
    counts = Counter(differences)
    require(counts[(0,)*B] == max(counts.values()), "power sum domination")
    retained = 0
    for l, r in product((1, 2), repeat=2):
        D = l+r
        C = [I(B, L, l, r, x) for x in range(D+1)]
        for _ in range(D):
            C = [y-x for x, y in zip(C, C[1:])]
        require(C[0] == (2**D)*factorial(D), "leading coefficient")
        Q = 64*B*B*L
        G = 8*s*(Q**D)+1
        values = [sum(I(B, L, l, r, x) for x in row) for row in xs]
        if short:
            G = max(values)-min(values)
        answers = {}
        for (x, y), diff in zip(product(values, repeat=2), differences):
            if (x-y) % G:
                continue
            require(x == y, "grid alias")
            key = diff[:D-1]+diff[D:]
            require(answers.setdefault(key, diff[D-1]) == diff[D-1],
                    "missing power")
            retained += 1
        # If the modulus is chosen without the size guard, aliasing is real.
        gap = max(values)-min(values)
        require(gap > 0 and max(values) % gap == min(values) % gap,
                "short-grid negative control")
    return retained


def vertical(p, point):
    out = Counter()
    axes = [[(j, 1-abs(p*x-j)) for j in range(-p, p+1)
             if abs(p*x-j) < 1] for x in point]
    for option in product(*axes):
        x, y, z = [t[0] for t in option]
        if x == y == 0 or abs(z) >= p:
            z = 0
        out[z] += prod(t[1] for t in option)
    return out


def rounding():
    p, D = 4, 101
    tests = 0
    for y in product((F(j, 5) for j in range(-5, 6)), repeat=3):
        law, reflected = vertical(p, y), vertical(p, [-x for x in y])
        check_law(law, p)
        require(all(mass == reflected[-z] for z, mass in law.items()),
                "reflection")
        sym = {z: F(law[z]+reflected[z], 2) for z in range(1-p, p)}
        rounded = {z: F((mass*D)//1, D) for z, mass in sym.items()}
        rounded[0] += 1-sum(rounded.values())
        check_law(rounded, p)
        require(sum(rounded.values()) == 1 and
                all(rounded[z] == rounded[-z] for z in sym), "rounded symmetry")
        require(sum(abs(sym[z]-rounded[z]) for z in sym) <= F(2*len(sym), D),
                "rounding error")
        tests += 1
    return tests


def check_law(law, p):
    require(all(type(x) in (int, F) and x >= 0 for x in law.values()),
            "law coefficients")
    require(sum(law.values()) == 1, "law total")
    require(all(abs(z) < p for z in law), "unit support")


def directional(d, u, M0, k, *, block_scale=1 << 14, t_scale=16,
                wrap_scale=128, b0=1):
    # Section 9. M=1 after dilation. Work uniformly with the coarser
    # Lipschitz error estimate sqrt(d)<=d in the block lemma.
    p, T = (1 << 40)*d*M0*u*u, wrap_scale*d*u
    t = t_scale*u
    q = (1 << 14)*p*d*d*t*t
    A = block_scale*d*d*(T+1)*t*t
    B = (1 << 10)*k*t*t*(1+(2*q+1)**d)
    require(t >= 16, "block lemma range")
    require(F(d, T) <= F(1, 128*u), "wrap allowance")
    m = F(1, 1024*t*t)
    net = 1 + (2*q+1)**d
    require(F(k*net, B) <= m, "net and marginal averages")
    border = F(2*d*d*T, A)
    err = 2*m + F(4*p*d, q) + 2*(F(d, A)+border) + 4*(border+F(2*d*d*p, q))
    block = F(1, 8*t*t)
    require(err < block, "block error")
    zeta = F(1, (1 << 60)*u**4)
    require(2*zeta+block < F(1, 1024*u), "marginal error")
    require(F(3, 128*u)+5*zeta+block < F(1, 32*u), "pair error")
    D, Aout = b0*q, M0*A*B
    require(D*F(M0, b0*q) == M0 and F(Aout*b0, M0) == b0*A*B,
            "grid refinement")


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def add(zs):
    pairs = list(zs)
    return sum(z[0] for z in pairs), sum(z[1] for z in pairs)


def conjugate(z):
    return z[0], -z[1]


def square(z):
    return z[0]**2 + z[1]**2


def character(w, h, sign=1):
    power = sign*sum(x*y for x, y in zip(w, h)) % 4
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[power]


def torus(modulus=4, shift_sign=1):
    """Exact vector scores, Fourier phases and the two step laws on C4^2."""
    W = ((0, 0), (1, 0), (1, 1))
    zero = (0, 0)
    steps = tuple(product((-1, 0, 1), repeat=2))
    require(len({(a % modulus, b % modulus) for a, b in steps}) == len(steps),
            "torus alias")
    require(modulus == 4, "character order")
    freq = tuple(product(range(4), repeat=2))
    # Symmetric step laws. Include zero only in the rounded law.
    pi = {w: F(1, 4) if square(w) == 1 else 0 for w in steps}
    rho = {w: (3*pi[w] + (w == zero))*F(1, 4) for w in steps}
    diff = {w: pi[w]-rho[w] for w in steps}
    max_sq = max(square(add(mul((diff[w], 0), character(w, h))
                            for w in steps)) for h in freq)
    require(max_sq == F(1, 4), "step discrepancy")
    vecs = ((5, 0), (3, 4)), ((4, -3), (5, 0))
    norm = 25*len(W)
    tests = 0
    for colors in product(range(2), repeat=len(W)):
        U, V = [{x: side[c] for x, c in zip(W, colors)} for side in vecs]

        def transform(table):
            return {h: [add(mul((table[x][j], 0), character(x, h, -1))
                            for x in W) for j in range(2)] for h in freq}

        A, B = transform(U), transform(V)
        for H in (A, B):
            require(sum(square(z) for h in freq for z in H[h])
                    == len(freq)*norm, "Parseval")
        cross = {h: add(mul(conjugate(a), b) for a, b in zip(A[h], B[h]))
                 for h in freq}
        direct = {}
        for w in steps:
            direct[w] = sum(a*b for x in W for a, b in zip(
                U[x], V.get((x[0]+w[0], x[1]+w[1]), zero)))
            inverse = add(mul(cross[h], character(w, h, shift_sign))
                          for h in freq)
            require(inverse == (len(freq)*direct[w], 0), "ordered score")
            tests += 1
        gap = sum(diff[w]*direct[w] for w in steps)
        require(gap**2 <= norm**2*max_sq, "vector comparison")
    return tests


def negative_controls():
    count = 0

    def reject(run, reason):
        nonlocal count
        try:
            run()
        except ArithmeticError as exc:
            if str(exc) != reason:
                raise
            count += 1
            return
        raise RuntimeError("invalid fixture accepted: " + reason)

    reject(lambda: budgets(64), "floor")
    reject(lambda: budgets(67), "floor")
    reject(lambda: moments(short=True), "grid alias")
    reject(lambda: arcs(duplicate=True), "arc rank")
    reject(lambda: arcs(wrong_sign=True), "arc determinant")
    reject(lambda: collisions(ignore_other=True), "collision charge")
    reject(lambda: check_law({0: F(1, 2)}, 4), "law total")
    reject(lambda: check_law({0: 2, 1: -1}, 4), "law coefficients")
    reject(lambda: check_law({4: 1}, 4), "unit support")
    reject(lambda: torus(2), "torus alias")
    reject(lambda: torus(shift_sign=-1), "ordered score")
    reject(lambda: directional(2, 1, 1, 1, block_scale=32), "block error")
    reject(lambda: directional(2, 1, 1, 1, wrap_scale=127), "wrap allowance")
    reject(lambda: directional(2, 3, 1, 1, t_scale=6), "marginal error")
    return count


def main():
    fixed_constants()
    for b in (66, 70, 98, 1036166):
        budgets(b)
    print("Integer budgets at b = 66, 70, 98, 1036166. Top exponent 3108549.")
    print("Smooth vectors and directions:", [smooth(B) for B in (4, 8, 16)])
    print("Arc determinants and collision charges:", arcs(), collisions())
    print("Scalar equalities, with short-grid controls:", moments())
    print("Vertical rounding laws:", rounding())
    cases = list(product((2, 3, 4, 9), (1, 2, 7, 64), (1, 5, 11), (1, 5)))
    for args in cases:
        directional(*args, b0=37)
    print("Directional budgets and ordered Fourier scores:", len(cases), torus())
    print(f"PASS negative-controls={negative_controls()}")


if __name__ == "__main__":
    main()
