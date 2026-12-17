#!/usr/bin/env python3
"""Reference evaluator for the integer LC criterion. Requires Python 3.10+.

From this directory, give the integer coefficients in increasing degree.
    python erh_lc.py --coeffs -8 -2 -1 1 --n 2 --details
    python erh_lc.py --coeffs -5 0 1 --n 2
    python erh_lc.py --coeffs 0 1 --n 10
    python erh_lc.py --coeffs -1 0 1 --n 2
The first three norms are 8, 1 and 2520. The last input is reducible.
The same operations are available as evaluate(coefficients, n).

The JSON result has valid_input, lc and predicate. On valid inputs lc is
the conjunction of lower_ok and upper_ok. norm is P_K(n), disc_abs is
the absolute polynomial discriminant and window is W'_n. With --details,
local records the residue degrees, the ranks of the successive p-index
enlargements and the exponent of p in the norm. Integers with more than
2000 bits use quoted hexadecimal in JSON. The Python API returns integers.

The universal predicate is true on invalid inputs, with lc=null and a
reason. Exit status is 0 for true, 1 for false, 2 for command-line misuse.
Invalid input is therefore distinguishable from a successful LC comparison.

Use --encode with --coeffs and --n to print a binary word, and --bits WORD
to evaluate one. For --bits - the word is read from stdin. Python functions
encode, decode, evaluate_bits and predicate implement the same convention.
The degree d>=1 is written as d ones and a zero. Each of the d+1 signed
coefficients uses a sign bit (1 for negative), k ones, a zero and the k
binary digits of the magnitude, most significant first, without leading
zeros. Zero has one digit and positive sign. The rest is n>=1 ones.

The polynomial-time assertion uses the dense representation and unary n.
The decimal --n is a convenience. This exact reference implementation uses
rational arithmetic and recomputes bases for clarity. It is intended for
modest examples. The complexity proof in the paper applies to the stated
algorithm and does not rely on timings of this program. No factoring of
the polynomial discriminant, floating-point tests or third-party libraries
are needed.
"""
import argparse
import json
import sys
from fractions import Fraction
from math import gcd, isqrt


def encode(coefficients, n):
    """Encode the syntax. A nonmonic or reducible polynomial may be encoded."""
    f = tuple(coefficients)
    if len(f) < 2 or any(type(c) is not int for c in f):
        raise ValueError("expected at least two integer coefficients")
    if type(n) is not int or n < 1:
        raise ValueError("expected a positive integer cutoff")
    pieces = ["1" * (len(f) - 1), "0"]
    for c in f:
        b = format(abs(c), "b")
        pieces.extend(("1" if c < 0 else "0", "1" * len(b), "0", b))
    return "".join(pieces) + "1" * n


def decode(word):
    """Return (coefficient tuple, n). Raise ValueError for malformed syntax."""
    if not isinstance(word, str) or any(c not in "01" for c in word):
        raise ValueError("expected a binary word")
    d = word.find("0")
    if d < 1:
        raise ValueError("missing positive degree")
    i = d + 1
    coefficients = []
    for _ in range(d + 1):
        sign = word[i:i+1]
        i += 1
        end = word.find("0", i)
        k = end - i
        if k < 1 or end + 1 + k > len(word):
            raise ValueError("truncated coefficient")
        b = word[end+1:end+1+k]
        if b[0] == "0" and (k != 1 or sign == "1"):
            raise ValueError("noncanonical coefficient")
        coefficients.append((-1 if sign == "1" else 1) * int(b, 2))
        i = end + 1 + k
    if i >= len(word) or "0" in word[i:]:
        raise ValueError("missing or invalid unary cutoff")
    return tuple(coefficients), len(word) - i


def _primes(bound):
    for p in range(2, bound + 1):
        if all(p % j for j in range(2, isqrt(p) + 1)):
            yield p


def _unit(d, j):
    return tuple(int(i == j) for i in range(d))


def _dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def _combine(c, rows):
    """Rows are basis vectors or images of basis vectors."""
    return tuple(_dot(c, col) for col in zip(*rows))


def _integral(value):
    if value.denominator != 1:
        raise ArithmeticError("nonintegral coordinate in an order")
    return value.numerator


def _det(rows):
    """Integer determinant by fraction-free elimination on successive minors."""
    a = [list(v) for v in rows]
    d = len(a)
    sign = previous = 1
    for i in range(d-1):
        pivot = next((k for k in range(i, d) if a[k][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            a[pivot], a[i] = a[i], a[pivot]
            sign = -sign
        z = a[i][i]
        for j in range(i+1, d):
            for k in range(i+1, d):
                t = z*a[j][k] - a[j][i]*a[i][k]
                a[j][k], rem = divmod(t, previous)
                if rem:
                    raise ArithmeticError("inexact determinant division")
        previous = z
    return sign*a[-1][-1]


def _reduce(rows, columns, p=None):
    """Row reduce the indicated left block over Q or F_p."""
    if p is None:
        a = [list(map(Fraction, row)) for row in rows]
    else:
        a = [[x % p for x in row] for row in rows]
    pivots = []
    for i in range(columns):
        r = len(pivots)
        k = next((j for j in range(r, len(a)) if a[j][i]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        if p is None:
            a[r] = [x/a[r][i] for x in a[r]]
        else:
            mult = pow(a[r][i], -1, p)
            a[r] = [mult*x % p for x in a[r]]
        for j in range(len(a)):
            t = a[j][i]
            if t and j != r:
                row = [x-t*y for x, y in zip(a[j], a[r])]
                a[j] = row if p is None else [x % p for x in row]
        pivots.append(i)
    return a, pivots


def _inverse(rows, p=None):
    d = len(rows)
    aug = [tuple(row) + _unit(d, i) for i, row in enumerate(rows)]
    a, pivots = _reduce(aug, d, p)
    if len(pivots) != d:
        raise ArithmeticError("singular basis or lifting matrix")
    return [row[d:] for row in a]


def _kernel(rows, d, p):
    """Return a system of lifts with identity free coordinates and a complement."""
    a, pivots = _reduce(rows, d, p)
    basis = []
    for i in range(d):
        if i not in pivots:
            v = list(_unit(d, i))
            for j, k in enumerate(pivots):
                v[k] = -a[j][i] % p
            basis.append(tuple(v))
    return basis, pivots


def _times_x(v, f):
    return (-v[-1]*f[0],) + tuple(x - v[-1]*a for x, a in zip(v, f[1:-1]))


def _disc_abs(f):
    """Absolute determinant of multiplication by f' in the power basis."""
    d = len(f) - 1
    v = tuple(i*f[i] for i in range(1, d+1))
    rows = [v]
    for _ in range(1, d):
        rows.append(_times_x(rows[-1], f))
    return abs(_det(rows))


def _product(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def _divide_p(f, g, p):
    a = list(f)
    q = [0]*max(0, len(a)-len(g)+1)
    inv = pow(g[-1], -1, p)
    for i in range(len(q)-1, -1, -1):
        q[i] = a[i+len(g)-1]*inv % p
        for j, c in enumerate(g):
            a[i+j] = (a[i+j]-q[i]*c) % p
    while a and not a[-1]:
        a.pop()
    return tuple(q), tuple(a)


def _one_factor(f, p):
    """Berlekamp splitting on a square-free reduction. Follow one branch."""
    u = tuple(x % p for x in f)
    for _ in range(len(f)-1):
        d = len(u)-1
        power = _unit(d, 0)
        columns = []
        for j in range(d):
            columns.append([x-int(i == j) for i, x in enumerate(power)])
            if j+1 < d:
                for _ in range(p):
                    power = tuple(x % p for x in _times_x(power, u))
        fixed, _ = _kernel(zip(*columns), d, p)
        if len(fixed) == 1:
            return u
        v = list(next(v for v in fixed if any(v[1:])))
        while not v[-1]:
            v.pop()
        for c in range(p):
            a, b = u, ((v[0]-c) % p,) + tuple(v[1:])
            while b:
                a, b = b, _divide_p(a, b, p)[1]
            if 1 < len(a) < len(u):
                s = pow(a[-1], -1, p)
                u = tuple(x*s % p for x in a)
                break
        else:
            raise ArithmeticError("fixed element failed to split")
    raise ArithmeticError("modular factor search exceeded its degree bound")


def _lift(f, g, p, threshold):
    """Hensel lift of g and its complement, one p-adic digit per step."""
    d, r = len(f)-1, len(g)-1
    h, rem = _divide_p(tuple(x % p for x in f), g, p)
    if rem:
        raise ArithmeticError("incorrect modular divisor")
    # Rows are the images of the unknowns under (u,v) -> uh + vg.
    rows = [(0,)*j + a + (0,)*(d-j-len(a))
            for a, length in ((h, r), (g, d-r)) for j in range(length)]
    inv = _inverse(rows, p)
    modulus = p
    while modulus <= threshold:
        product = _product(g, h)
        err = []
        for i in range(d):
            t, rem = divmod(f[i]-product[i], modulus)
            if rem:
                raise ArithmeticError("inexact Hensel division")
            err.append(t % p)
        correction = [x % p for x in _combine(err, inv)]
        g = tuple(g[i]+modulus*correction[i] for i in range(r)) + (1,)
        h = tuple(h[i]+modulus*correction[i+r] for i in range(d-r)) + (1,)
        modulus *= p
    return modulus, g


def _first_reduced(rows, modulus):
    """Exact LLL, restarting a full size-reduction pass after each swap."""
    d = len(rows)
    limit = 3*(2 + d*(d+1)//2*(d.bit_length()+2*modulus.bit_length()))
    for _ in range(limit):
        orthogonal, squared = [], []
        swap = None
        for i in range(d):
            v = rows[i]
            mu = [0]*i
            for j in range(i-1, -1, -1):
                t = _dot(v, orthogonal[j])/squared[j]
                nearest = (2*t.numerator+t.denominator)//(2*t.denominator)
                mu[j] = t-nearest
                if nearest:
                    v = tuple(x-nearest*y for x, y in zip(v, rows[j]))
            rows[i] = v
            u = tuple(map(Fraction, v))
            for j, c in enumerate(mu):
                if c:
                    u = tuple(x-c*y for x, y in zip(u, orthogonal[j]))
            orthogonal.append(u)
            squared.append(_dot(u, u))
            if i and swap is None:
                if squared[i] < (Fraction(3, 4) - mu[-1]**2)*squared[i-1]:
                    swap = i
        if swap is None:
            return rows[0]
        rows[swap-1], rows[swap] = rows[swap], rows[swap-1]
    raise ArithmeticError("lattice reduction exceeded the determinant bound")


def _irreducible(f, disc):
    if not disc:
        return False
    d = len(f)-1
    if d == 1:
        return True
    if f[0] == 0:
        return False
    p = next(p for p in _primes(16*(1+disc.bit_length())**2) if disc % p)
    g = _one_factor(f, p)
    r = len(g)-1
    if r == d:
        return True
    height = max(2, max(map(abs, f)))
    length = (1 << d)*d*(height+2)**d
    threshold = (d*length*(height+1)**(d-1))**d
    modulus, lift = _lift(f, g, p, threshold)
    rows = [tuple(modulus*x for x in _unit(d, i)) for i in range(r)]
    rows += [(0,)*i + lift + (0,)*(d-r-i-1) for i in range(d-r)]
    v = _first_reduced(rows, modulus)
    return _dot(v, v) > length*length


def _order_table(f, basis):
    """Multiplication structure constants of the current integral order."""
    d = len(basis)
    inv = _inverse(basis)
    rows = [[None]*d for _ in range(d)]
    for i in range(d):
        for j in range(i+1):
            c = _product(basis[i], basis[j])
            for k in range(2*d-2, d-1, -1):
                for l in range(d):
                    c[k-d+l] -= c[k]*f[l]
            v = tuple(map(_integral, _combine(c[:d], inv)))
            rows[i][j] = rows[j][i] = v
    return rows


def _frobenius(table, p):
    """Return F^d and dim ker(F^t-I) for t=1,...,d on B/pB."""
    d = len(table)

    def multiply(x, y):
        return tuple(a % p for a in _combine(x, [_combine(y, row) for row in table]))

    phi = []
    for i in range(d):
        v = base = _unit(d, i)
        for bit in bin(p)[3:]:
            v = multiply(v, v)
            if bit == "1":
                v = multiply(v, base)
        phi.append(v)

    fixed = [0]
    power = phi
    for t in range(1, d+1):
        diff = [[x-int(i == j) for j, x in enumerate(v)]
                for i, v in enumerate(power)]
        fixed.append(len(_kernel(zip(*diff), d, p)[0]))
        if t < d:
            power = [tuple(x % p for x in _combine(v, phi)) for v in power]
    return power, fixed


def _enlarge(basis, table, power, p):
    """Replace B by (J:J) for J=sqrt(pB). Return the rank of the step."""
    d = len(basis)
    nil, comp = _kernel(zip(*power), d, p)
    if not nil:
        return basis, 0
    radical = nil + [tuple(p*x for x in _unit(d, j)) for j in comp]
    inv = _inverse(radical)
    # Action on J/pJ uses coordinates in a basis of J before reduction.
    action = []
    for row in table:
        operator = []
        for y in radical:
            v = _combine(_combine(y, row), inv)
            operator.extend(_integral(c) % p for c in v)
        action.append(operator)
    step, comp = _kernel(zip(*action), d, p)
    new = [tuple(Fraction(c)/p for c in _combine(v, basis)) for v in step]
    new.extend(basis[j] for j in comp)
    return new, len(step)


def _degrees(fixed):
    """Invert the matrix gcd(t,h) by two triangular divisor sums."""
    d = len(fixed)-1
    weighted = [0]*(d+1)
    counts = [0]*(d+1)
    for t in range(1, d+1):
        weighted[t] = fixed[t]-sum(weighted[j] for j in range(1, t) if t % j == 0)
        # phi(t) counts residue classes of additive order t.
        totient = sum(gcd(j, t) == 1 for j in range(1, t+1))
        counts[t], rem = divmod(weighted[t], totient)
        if rem:
            raise ArithmeticError("nonintegral residue degree count")
    for t in range(d, 0, -1):
        counts[t] -= sum(counts[2*t::t])
        if counts[t] < 0:
            raise ArithmeticError("negative residue degree count")
    return [t for t in range(1, d+1) for _ in range(counts[t])]


def _norm(f, disc, n, details):
    d = len(f)-1
    basis = [_unit(d, i) for i in range(d)]
    table = None
    norm = 1
    places = []
    for p in _primes(n):
        ranks = []
        if d == 1:
            degrees = [1]
        else:
            if table is None:
                table = _order_table(f, basis)
            while True:
                power, fixed = _frobenius(table, p)
                # [O_K:B]^2 divides the current order discriminant.
                if disc % (p*p):
                    break
                basis, rank = _enlarge(basis, table, power, p)
                if not rank:
                    break
                disc, rem = divmod(disc, p**(2*rank))
                if rem or disc < 1:
                    raise ArithmeticError("inconsistent order index")
                ranks.append(rank)
                table = _order_table(f, basis)
            degrees = _degrees(fixed)
        floor, q = 0, p
        while q <= n:
            floor += 1
            q *= p
        exponent = sum(h*(floor//h) for h in degrees)
        norm *= p**exponent
        if details:
            places.append(dict(p=p, degrees=degrees, order_index_powers=ranks,
                               norm_exponent=exponent))
    return norm, places


def _le_shift(a, b, shift):
    """Exact a <= b*2^shift on positive integers without constructing the RHS."""
    x, y = a.bit_length(), b.bit_length()+shift
    return x < y if x != y else ((a-1) >> shift) < b


def lc_sides(n, norm, window):
    """Return (lower_ok, upper_ok, comparison_method) for given integers."""
    if any(type(x) is not int for x in (n, norm, window)):
        raise ValueError("expected integer arguments")
    if n < 1 or norm < 1 or window < 0:
        raise ValueError("expected positive n and norm and nonnegative window")
    # The first two binomial terms give 2 <= (1+1/n)^n. The entire sum
    # is <= sum_{j=0}^n 1/j! < 4. After the nth power this brackets the
    # ratio (n+1)^(n^2)/n^(n^2) between 2^n and 2^(2n).
    bits = norm.bit_length()
    if n >= window + bits:
        return False, True, "binomial"
    if bits-1 >= window + 2*n:
        return True, False, "binomial"
    if 2*n <= window + bits-1 and bits <= window + n:
        return True, True, "binomial"
    a, b = (n+1)**(n*n), norm*n**(n*n)
    return _le_shift(a, b, window), _le_shift(b, a, window), "integer"


def _invalid(reason):
    return dict(valid_input=False, lc=None, predicate=True, reason=reason)


def evaluate(coefficients, n, *, details=False):
    """Evaluate the criterion on an iterable of integers and a positive n."""
    f = tuple(coefficients)
    if type(n) is not int or n < 1:
        return _invalid("the cutoff must be a positive integer")
    if len(f) < 2 or any(type(c) is not int for c in f) or f[-1] != 1:
        return _invalid("expected a positive-degree monic integer polynomial")
    disc = _disc_abs(f)
    if not _irreducible(f, disc):
        return _invalid("reducible polynomial")
    d = len(f)-1
    norm, places = _norm(f, disc, n, details)
    # L(t) = 1 + ceil(log_2(t+1)) = 1 + bit_length(t).
    ln = 1+n.bit_length()
    width = (1+disc.bit_length()) + (d+1)*ln
    window = (1 << 28)*(isqrt(n-1)+1)*ln*width
    lo, hi, method = lc_sides(n, norm, window)
    result = dict(valid_input=True, degree=d, n=n, disc_abs=disc, norm=norm,
                  window=window, lower_ok=lo, upper_ok=hi, comparison=method,
                  lc=lo and hi, predicate=lo and hi)
    if details:
        result["local"] = places
    return result


def evaluate_bits(word, *, details=False):
    """Classify a binary word and evaluate LC when it is a valid input."""
    try:
        f, n = decode(word)
    except ValueError as exc:
        return _invalid(str(exc))
    return evaluate(f, n, details=details)


def predicate(word):
    """The total predicate on binary strings used for universal closure."""
    return evaluate_bits(word)["predicate"]


def _json_ready(value):
    if type(value) is int and value.bit_length() > 2000:
        return hex(value)
    if isinstance(value, list):
        return [_json_ready(v) for v in value]
    if isinstance(value, dict):
        return {k: _json_ready(v) for k, v in value.items()}
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--coeffs", nargs="+", type=int, help="a0 a1 ... ad, signed decimal")
    inputs.add_argument("--bits", help="encoded word, or - to read one word from stdin")
    parser.add_argument("--n", type=int, help="positive cutoff, required with --coeffs")
    parser.add_argument("--details", action="store_true", help="include local prime data")
    parser.add_argument("--encode", action="store_true", help="encode coefficients and n only")
    args = parser.parse_args(argv)
    if args.bits is not None:
        if args.n is not None or args.encode:
            parser.error("--bits already supplies the cutoff and the encoding")
        word = sys.stdin.read().removesuffix("\n") if args.bits == "-" else args.bits
        result = evaluate_bits(word, details=args.details)
    else:
        if args.n is None:
            parser.error("--coeffs requires --n")
        if args.encode:
            if args.details:
                parser.error("--encode and --details are mutually exclusive")
            try:
                print(encode(args.coeffs, args.n))
            except ValueError as exc:
                parser.error(str(exc))
            return 0
        result = evaluate(args.coeffs, args.n, details=args.details)
    print(json.dumps(_json_ready(result), indent=2))
    return 0 if result["predicate"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
