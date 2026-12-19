"""Small independent checks of the sign arguments. Run with standard Python 3.11+."""

from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from platform import python_version
import re

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "HighRank/projective/45-orders.md"


def require(test, reason):
    if not test:
        raise ValueError(reason)


def reject(test, reason):
    try:
        test()
    except ValueError:
        return
    raise ValueError("negative control accepted " + reason)


def v(n, p):
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p) + 1))


def read_orders():
    orders = {}
    for line in SOURCE.read_text(encoding="utf8").splitlines():
        m = re.fullmatch(r"\|(\d+)\|[^|]*\|\$([^$]+)\$\|[^|]*\|[^|]*\|", line)
        if not m:
            continue
        i = int(m[1])
        parts = {}
        require(i not in orders, "repeated index")
        for token in m[2].replace("{", "").replace("}", "").split(r"\,"):
            pair = list(map(int, token.split("^")))
            p = pair[0]
            a = pair[1] if len(pair) == 2 else 1
            require(prime(p) and p not in parts and a > 0, "prime-power list")
            parts[p] = a
        orders[i] = prod(p**a for p, a in parts.items())
    require(sorted(orders) == list(range(26)), "index set")
    orders[14] *= 6  # the proved relaxation in 47-lines section 1
    for j, n in enumerate((448345497600, 4157776806543360000, 42305421312000,
                           495766656000, 64561751654400, 4089470473293004800,
                           1255205709190661721292800, 273030912000000,
                           90745943887872000, 4154781481226426191177580544000000,
                           808017424794512875886459904961710757005754368000000000)):
        i = (13, 15, 16, 17, 18, 19, 20, 21, 23, 24, 25)[j]
        require(orders[i] == n, "order mismatch " + str(i))
    return orders


def check_orders(orders):
    maxima = [0, 0, 0]
    p5_10 = 5**25 * prod(5**(2 * k) - 1 for k in range(1, 6)) // 2
    require(p5_10 == 133004733151172695312500000000000000000, "Sp10")
    for i, n in orders.items():
        require(n > 0, "positive order")
        residual = n
        for p in range(2, 1200):
            if prime(p):
                a = v(n, p)
                residual //= p**a
                if p > 2:
                    j = 0 if p == 3 else 1 if p == 5 else 2
                    maxima[j] = max(maxima[j], a)
                    require(a <= (20, 9, 6)[j], "valuation")
        require(residual == 1, "unaccounted prime")
        if v(n, 3) >= 16:
            require(gcd(n, 61 * 73 * 1181) == 1, "nine test")
        if (v(n, 3) >= 16 and n % 41 == 0) or v(n, 3) >= 18:
            require(i == 25 and v(n, 3) == 20, "pure five exception")
        if v(n, 3) >= 16 and v(n, 5) >= 3:
            require(i == 25, "O13 simultaneous valuation")
        if v(n, 5) >= 8:
            require(i == 25 and n > p5_10, "maximum exclusion")
        if v(n, 3) >= 10 and n % 121 == 0:
            require(i == 25, "linear A at three")
        require(n % 61 != 0, "unitary A at three")
        if v(n, 3) >= 13:
            require(i in (19, 20, 24, 25), "C10 paired valuation")
    return maxima


def test_orders():
    orders = read_orders()
    maxima = check_orders(orders)
    require(9**5 - 1 == 8 * 11**2 * 61 and 9**5 + 1 == 50 * 1181, "A5(9)")
    require(9**3 + 1 == 10 * 73, "C6(9)")
    for bad in [3**21, 5**10, 7**7, 3**16 * 61, 3**20 * 73, 3**18 * 1181, 5**8]:
        reject(lambda: check_orders({25: bad}), "order " + str(bad))
    print("26 arithmetic rows, row 14 relaxed by factor 6, maxima 3,5,>=7", maxima)
    print("valuation 3 >=16", [i for i, n in orders.items() if v(n, 3) >= 16],
          "valuation 5 >=8", [i for i, n in orders.items() if v(n, 5) >= 8])
    reject(lambda: check_orders({20: 3**16 * 41}), "pure five 41")
    reject(lambda: check_orders({20: 3**18}), "pure five exponent")
    reject(lambda: check_orders({23: 3**10 * 121}), "linear 121")
    reject(lambda: check_orders({23: 3**10 * 61}), "unitary 61")
    reject(lambda: check_orders({23: 3**13}), "C10 paired valuation")
    require(2 * 3**99 < orders[25] and 3**105 < orders[25], "endpoint order")
    require(3**55 < min(orders[24], orders[25]), "C10 order")
    require(3**5 - 1 == 2 * 121 and 3**5 + 1 == 4 * 61, "A at three")
    require(3**4 + 1 == 2 * 41, "C8 at three")
    print("valuation 3 >=13", [i for i, n in orders.items() if v(n, 3) >= 13],
          "valuation 3 >=10 with 121", [i for i, n in orders.items()
                                        if v(n, 3) >= 10 and n % 121 == 0])
    reject(lambda: check_orders({20: 3**16 * 5**3}), "O13 extra five")
    print("13 altered arithmetic rows rejected")


def parity(n):
    return n.bit_count() % 2


def verify_space(n, dim):
    require(n == 1 << dim, "binary dimension")


def span(generators):
    rows = {0}
    for x in generators:
        rows |= {w ^ x for w in rows}
    return rows


def first_basis(rows, dim):
    selected = []
    for x in sorted(rows):
        if x not in span(selected):
            selected.append(x)
        if len(selected) == dim:
            break
    verify_space(len(span(selected)), dim)
    return selected


def displacement(l, beta):
    inside = [1 << i for i in range(l) if beta & (1 << i)]
    outside = [1 << i for i in range(l) if not (beta & (1 << i))]
    if l == 4 and len(inside) <= 2:
        return span(outside[:2])
    if l == 4 and len(inside) == 3:
        i, j, h = inside
        return span([i | j | outside[0], i | h | outside[0]])
    if l == 4:
        i, j, h, r = inside
        return span([j | h, j | r])
    i = inside[0]
    rows = [x for x in range(1 << l) if not parity(x & beta) and not (x & i)]
    return span(first_basis(rows, l - 2))


def verify_displacement(l, beta, rows):
    verify_space(len(rows), l - 2)
    for x in rows - {0}:
        require(not parity(x & beta), "hyperplane")
        require((x.bit_count() <= l - 2 and beta & ~x) or
                (x.bit_count() >= l - 1 and beta & x), "no usable sign")


def test_displacements():
    counts = []
    for l in [4, 5, 6]:
        for beta in range(1, 1 << l):
            verify_displacement(l, beta, displacement(l, beta))
        counts.append((1 << l) - 1)
    # The even-five case. Complementation gives 15 representatives.
    count = 0
    for beta in range(1, 32):
        if beta.bit_count() > 2:
            continue
        outside = [1 << i for i in range(5) if not (beta & (1 << i))]
        a, b, c = outside[:3]
        rows = span([a | b, a | c])
        verify_space(len(rows), 2)
        for x in rows - {0}:
            sign = (beta & -beta) | ((a | b | c) ^ x)
            require(x.bit_count() == 2 and not parity(x & beta), "even hyperplane")
            require(sign.bit_count() == 2 and parity(sign & beta) and not sign & x,
                    "missing even sign")
        count += 1
    verify_displacement(4, 7, span([3, 5]))  # variable missed signs also work
    reject(lambda: verify_displacement(4, 3, span([3, 4])), "no usable sign")
    reject(lambda: verify_displacement(4, 1, span([2, 1])), "wrong hyperplane")
    print("F6 hyperplanes", counts, "D3 even hyperplanes", count, "2 bad spaces rejected")


def test_rank(l, even, point):
    vectors = [x for x in range(1 << l) if not even or not parity(x)]
    rank = l - int(even)
    k = rank + int(point) - 2
    unit = 1 << l
    whole = [w | (b * unit) for w in vectors for b in range(1 + int(point))]
    count = 0
    for c in whole:
        x = c & (unit - 1)
        if not x:
            continue
        s = x.bit_count()
        minus = x | unit
        plus = (unit - 1) ^ x | unit
        # In a one-sided projection the row c acts trivially.
        neg = {min(w & minus, (w ^ c) & minus) for w in whole}
        pos = {min(w & plus, (w ^ c) & plus) for w in whole}
        # Reverse comparison in F4 uses the pure source, with no row relation.
        revneg = {w & minus for w in vectors}
        revpos = {w & plus for w in vectors}
        if even:
            if s == 2:
                require(max(len(neg), len(revneg)) < 1 << k, "small negative side")
            else:
                require(max(len(pos), len(revpos)) < 1 << k, "small positive side")
        else:
            require(len(neg) <= 1 << s and len(revneg) <= 1 << s, "negative rank")
            require(len(pos) <= 1 << (l - s + 1) and len(revpos) <= 1 << (l - s),
                    "positive rank")
        count += 1
    return count


def test_pure_five():
    # Four of the five planes must be large on the negative side or
    # there must be the indicated second support in the diagonal test.
    all_rows = range(32)
    total = 0
    for x in range(1, 32):
        s = x.bit_count()
        negative = {min(w & x, (w ^ x) & x) for w in all_rows}
        positive = {w & ~x for w in all_rows}
        verify_space(len(negative), s-1)
        verify_space(len(positive), 5-s)
        if s <= 3:
            for beta in range(1, 32):
                ker = [w for w in all_rows if not parity(w & beta) and w & x == 0]
                require(len(ker) >= 2, "P5 kernel vector")
                total += 1
        if s in (2, 4):
            # Allowing one t on the source side of P5.
            require(min(len(negative), len(positive)) * 2 < 8, "P5 control")
    print("P2 row counts 31, P5 kernel incidences", total)


def even_words(mask):
    return {x for x in range(mask + 1) if x & ~mask == 0 and not parity(x)}


def avoid(rows, dim, word):
    # Use the forbidden word as an initial basis vector if present.
    forbidden = [word] if word in rows else []
    basis = []
    for x in sorted(rows):
        if x not in span(forbidden + basis):
            basis.append(x)
        if len(basis) == dim:
            break
    result = span(basis)
    verify_space(len(result), dim)
    require(word not in result, "forbidden row")
    return result


def verify_q5(beta, rows):
    verify_space(len(rows), 4)
    for x in sorted(rows - {0}):
        require(not parity(x & beta) and x.bit_count() in (2, 4), "Q5 hyperplane")
        require((beta & ~x) and (127 & ~beta & ~x), "Q5 missed pair")


def test_seven():
    count = 0
    for beta in range(1, 128):
        if beta.bit_count() > 3:
            continue
        outside = [1 << i for i in range(7) if not (beta & (1 << i))]
        if beta.bit_count() <= 2:
            rows = even_words(sum(outside[:5]))
        else:
            rows = {x for x in even_words(127 ^ outside[0]) if not parity(x & beta)}
        verify_q5(beta, rows)
        count += 1
    reject(lambda: verify_q5(1, even_words(31)), "Q5 wrong hyperplane")
    bad = {u | v for u in even_words(3) for v in even_words(60)}
    reject(lambda: verify_q5(3, bad), "Q5 supported pair")
    both = []
    for n in [7, 8]:
        full = (1 << n) - 1
        hits = 0
        for x in even_words(full) - {0}:
            neg = even_words(x)
            pos = even_words(full ^ x)
            if x.bit_count() == 4:
                require(len(neg) >= 8 and len(pos) >= 4, "middle kernels")
                for c in ([x, x ^ 128] if n == 7 else [x]):
                    require(len(pos | {p ^ c for p in pos}) >= 8, "middle with row")
                if n == 7:
                    require(min(len(neg), len(pos)) >= 4, "pure six reverse")
                else:
                    require(len(pos) >= 8, "eight pure positions")
                hits += 1
            else:
                require(max(len(neg), len(pos)) >= 16, "large side")
        both.append(hits)
    print("Q5 hyperplanes", count, "Q3/Q6 middle rows", both, "2 bad spaces rejected")


def verify_o5(beta, rows):
    verify_space(len(rows), 3)
    pairs = {x for x in even_words(63) if x.bit_count() == 2}
    crosses = {x for x in pairs if parity(beta & x)}

    def crossing_in(mask):
        return any(x & mask == x for x in crosses)

    for x in sorted(rows - {0}):
        require(not parity(x) and not parity(x & beta), "O5 hyperplane")
        pos = 63 ^ x
        if x.bit_count() == 2:
            require(crossing_in(pos), "O5 missed pair")
        elif x.bit_count() == 4:
            side, opposite = (pos, x) if crossing_in(pos) else (x, pos)
            require(crossing_in(side), "O5 no crossing pair")
            require(any(e & opposite == e and e != beta and crossing_in(63 ^ e)
                        for e in pairs - crosses), "O5 no previously tested pair")
        else:
            require(x == 63 and crossing_in(x), "O5 full word")


def test_six():
    functionals = {min((b, 63 ^ b), key=lambda k: (k.bit_count(), k))
                   for b in range(1, 63)}
    require(len(functionals) == 31, "O5 all hyperplanes")
    for beta in sorted(functionals):
        outside = [1 << i for i in range(6) if not beta & (1 << i)]
        ker = {x for x in even_words(63) if not parity(x & beta)}
        if beta.bit_count() == 1:
            rows = even_words(sum(outside[:4]))
        elif beta.bit_count() == 2:
            gamma = (beta & -beta) | outside[0]
            rows = {x for x in ker if not parity(x & gamma)}
        else:
            rows = span(first_basis(ker, 3))
        verify_o5(beta, rows)
    reject(lambda: verify_o5(3, span([3, 12, 20])), "O5 support")
    reject(lambda: verify_o5(3, even_words(60)), "O5 support complement")
    pointed = {x | a for x in even_words(63) for a in [0, 64]}
    spaces = {frozenset(rows) for g in combinations(pointed - {0}, 3)
              if len(rows := span(g)) == 8}
    count = 0
    for c in pointed - {0, 64}:
        x = c & 63
        pos = even_words(63 ^ x)
        if x.bit_count() == 2:
            good = pos | {r ^ c for r in pos}
        else:
            good = {r | s for r in pos for s in even_words(x)}
        for a in spaces:
            if c not in a:
                require(len(a & good) > 1, "H4 corrected layer word")
                count += 1
    print("O5 hyperplanes", len(functionals), "2 bad spaces rejected",
          "H4 pointed incidences", count)


def test_lines():
    count = 0
    for beta in range(1, 128):  # complementary classes on eight positions
        pair = (beta & -beta) | ((255 ^ beta) & -(255 ^ beta))
        allowed = {x for x in even_words(255 ^ pair) if not parity(x & beta)}
        for x in avoid(allowed, 3, 255 ^ pair) - {0}:
            require(not (x & pair) and x.bit_count() in (2, 4), "eight lines")
            if x.bit_count() == 4:
                require(any(y.bit_count() == 2 and not parity(y & beta)
                            for y in even_words(x)), "negative pair")
        count += 1
    for x in even_words(255) - {0}:
        lhs = len(even_words(x)) * len(even_words(255 ^ x))
        require(lhs >= 64, "layer subspace")
    print("I4 hyperplanes", count, "I2/I3 nonzero rows", len(even_words(255)) - 1)


def test_twelve():
    count = 0
    for beta in range(1, 32):
        outside = [1 << i for i in range(5) if not beta & (1 << i)]
        if beta.bit_count() <= 2:
            rows = span(outside[:3])
        else:
            rows = span(first_basis({x for x in even_words(31)
                                     if not parity(x & beta)}, 3))
        verify_space(len(rows), 3)
        for x in rows - {0}:
            require(not parity(beta & x), "V3 hyperplane")
            if x.bit_count() <= 2:
                require(beta & ~x, "V3 positive")
            elif x.bit_count() == 3:
                require(not beta & x, "V3 negative exclusion")
            else:
                require(x.bit_count() == 4 and beta & x, "V3 negative")
        count += 1
    print("V3 hyperplanes", count)


def test_ten():
    signs = [1, 2, 4, 8, 15]  # five signs modulo their full product
    require(1 ^ 2 ^ 4 ^ 8 ^ 15 == 0, "scalar relation")
    require(all(len(span(g)) == 16 for g in combinations(signs, 4)), "pure four")
    counts = []
    for n in [5, 6]:
        pure = set(range(32 if n == 5 else 16))
        systems = {frozenset(rows) for g in combinations(range(1, 1 << n), 3)
                   if len(rows := span(g)) == 8}
        for a in systems:
            require(len(a & pure) >= 2, "X3 pure intersection")
            for i in ([1, 2, 4, 8, 16] if n == 5 else signs):
                if i not in a:
                    complement = {x for x in pure if not x & i} if n == 5 else pure
                    require(len(a & complement) >= 2, "X3 single complement")
        counts.append(len(systems))
    hyperplanes = 0
    for beta in range(1, 64):
        supp = [e for e in signs if parity(beta & e)]
        if not supp:
            continue
        require(len(supp) in (2, 4), "X5 weight")
        j = next(e for e in signs if e not in supp)
        rows = span([j] + [a ^ (supp[0] if beta & a else 0) for a in (16, 32)])
        verify_space(len(rows), 3)
        require(all(not parity(x & beta) for x in rows), "X5 hyperplane")
        require({x for x in rows if x < 16} == {0, j}, "X5 sole pure direction")
        hyperplanes += 1
    minima = 0
    for beta in range(1, 32):
        if beta.bit_count() < 3:
            continue
        for i, j in combinations([1 << i for i in range(5) if beta & (1 << i)], 2):
            other = beta ^ i ^ j
            require(other and all((other | bit).bit_count() < beta.bit_count()
                                  for bit in (0, i, j)), "X6 weight minimum")
            minima += 1
    print("X3 three-spaces", counts, "X5 hyperplanes", hyperplanes, "X6 minima", minima)


def test_twenty_five():
    # Triangular centralizers in W4 and W5. The columns of an upper
    # unitriangular matrix are the transformed basis vectors.
    e = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]

    def wedge(x, y):
        return tuple((x[i]*y[j] - x[j]*y[i]) % 3 for i, j in combinations(range(4), 2))

    def square(x):
        return tuple((a*b) % 3 for a in x for b in x)

    x, y = wedge(e[0], e[1]), wedge(e[0], e[2])
    count = [0, 0]
    for a, b, c, d, f, g in product(range(3), repeat=6):
        cols = [e[0], (a, 1, 0, 0), (b, c, 1, 0), (d, f, g, 1)]
        w4 = wedge(cols[0], cols[1]) == x and wedge(cols[0], cols[2]) == y
        w5 = square(cols[0]) == square(e[0]) and square(cols[1]) == square(e[1])
        require(w4 == (c == 0) and w5 == (a == 0), "W4 or W5 equation")
        count[0] += w4
        count[1] += w5
    require(count == [3**5, 3**5], "W4 W5 dimensions")
    # Matrix units, row sign, row interchange and the right elementary
    # transvections must span every mixed matrix starting at any nonzero one.
    def closure(t, swap=True):
        space = {(0, 0, 0, 0)}
        todo = [t]
        while todo:
            w = todo.pop()
            if w in space:
                continue
            space |= {tuple((x + k*y) % 3 for x, y in zip(s, w))
                      for k in (1, 2) for s in space}
            a, b, c, d = w
            todo.extend([((-a) % 3, (-b) % 3, c, d),
                         ((a+b) % 3, b, (c+d) % 3, d),
                         (a, (a+b) % 3, c, (c+d) % 3)])
            if swap:
                todo.append((c, d, a, b))
        return len(space)

    def mixed(t, swap=True):
        require(closure(t, swap) == 81, "W5 missing mixed matrices")

    for t in product(range(3), repeat=4):
        if any(t):
            mixed(t)
    reject(lambda: mixed((1, 0, 0, 0), False), "W5 missing interchange")
    print("W4/W5 unitriangular centralizers", count, "80 mixed seeds, 1 bad action rejected")


def test_quaternion(p, b, c):
    def multiply(x, y):
        return tuple(sum(x[2*i+k] * y[2*k+j] for k in range(2)) % p
                     for i in range(2) for j in range(2))
    x = (0, 1, p - 1, 0)
    y = (b, c, c, (-b) % p)
    require((-b*b - c*c) % p == 1, "determinant")
    require(multiply(x, x) == multiply(y, y) == (p - 1, 0, 0, p - 1), "squares")
    require(multiply(x, y) == tuple(-a % p for a in multiply(y, x)), "commutator")


def main():
    print("Python", python_version())
    for name in (SOURCE, HERE / "check.py"):
        data = name.read_bytes().replace(b"\r\n", b"\n")
        print(name.name, "SHA256 (LF)", sha256(data).hexdigest())
    test_orders()
    test_displacements()
    shapes = [(4, False, True), (5, False, True), (6, False, True),
              (5, True, True), (6, True, False)]
    print("projected rows F3/F4/D2/D4", [test_rank(*shape) for shape in shapes])
    test_pure_five()
    test_seven()
    test_six()
    test_lines()
    test_twelve()
    test_ten()
    test_twenty_five()
    for p in (3, 5, 7, 11, 13, 17):
        pair = next((b, c) for b in range(p) for c in range(p) if (b*b + c*c + 1) % p == 0)
        test_quaternion(p, *pair)
    reject(lambda: test_quaternion(3, 1, 0), "bad determinant")
    print("6 quaternion examples including 3, 1 bad determinant rejected")
    print("PASS")


if __name__ == "__main__":
    main()
