"""Finite checks for Sections 6, 10 and 11 of the Curtis manuscript.

Python 3.11+, standard library only. Run this file without arguments.
The first calculation uses the balanced tensor product and a separate
quotient by Steenrod hits. The second checks the Thom relation in both
orders of multiplication. These are bounded tests of the algebra. They
make no assertion about realization of a stable homotopy class.
"""

from collections import Counter
from functools import cache
from itertools import chain, product


MAX_DICKSON_M = 26
THOM_DEGREES = (2, 4, 8, 16, 32, 64)
MAX_DEGREE = 2 * max(MAX_DICKSON_M, *THOM_DEGREES)
# A Milnor monomial is a tuple of exponents of xi_1, xi_2, ...
MILNOR_WEIGHTS = tuple((1 << j) - 1 for j in range(1, (MAX_DEGREE + 1).bit_length()))


def check_equal(label, actual, expected):
    """Check even when the interpreter removes assertions."""
    if actual != expected:
        raise ValueError(f"{label}: got {actual!r}, expected {expected!r}")


@cache
def monomials(weights, degree):
    """All exponent vectors of the given weighted degree, in a fixed order."""
    if degree < 0:
        return ()
    if not weights:
        return ((),) if degree == 0 else ()
    weight = weights[0]
    return tuple(
        (exponent,) + tail
        for exponent in range(degree // weight + 1)
        for tail in monomials(weights[1:], degree - weight * exponent)
    )


def degree_of(weights, vector):
    return sum(w * a for w, a in zip(weights, vector, strict=True))


def toggle(terms, term):
    """Add one occurrence of a monomial over F_2."""
    if term in terms:
        terms.remove(term)
    else:
        terms.add(term)


# Section 6. Columns for the Dickson ideal M_k(n) = Sigma^n d_0^n D_k.


@cache
def dickson_weights(k):
    return tuple((1 << k) - (1 << j) for j in range(k))


@cache
def ideal_basis(k, n, degree):
    # The shift and d_0^n together contribute n * 2^k.
    return tuple(
        (v[0] + n,) + v[1:]
        for v in monomials(dickson_weights(k), degree - (n << k))
    )


def add_exponents(left, right):
    return tuple(a + b for a, b in zip(left, right, strict=True))


@cache
def square_generator(k, j):
    """Total square of d_j, with the zero exponent vector representing d_k = 1."""
    unit = [tuple(int(i == s) for i in range(k)) for s in range(k + 1)]
    terms = {add_exponents(unit[j], unit[j])}
    for i in range(j + 1):
        for s in range(j + 1, k + 1):
            toggle(terms, add_exponents(unit[i], unit[s]))
    return tuple(sorted(terms))


@cache
def total_square(vector):
    """Use Cartan to multiply one generator into a smaller monomial."""
    if not any(vector):
        return (vector,)
    j = next(i for i, a in enumerate(vector) if a)
    rest = list(vector)
    rest[j] -= 1
    terms = set()
    for left in total_square(tuple(rest)):
        for right in square_generator(len(vector), j):
            toggle(terms, add_exponents(left, right))
    return tuple(sorted(terms))


@cache
def square(i, vector):
    weights = dickson_weights(len(vector))
    target = degree_of(weights, vector) + i
    return tuple(w for w in total_square(vector) if degree_of(weights, w) == target)


@cache
def submasks(a):
    """Indices b for which binom(a, b) is odd."""
    return tuple(b for b in range(a + 1) if (a & b) == b)


@cache
def right_products(degree):
    """Expand alpha Sq^i for positive alpha and i, at fixed total degree.

    In the coproduct (6) retain only terms with a pure power of xi_1
    on the right. Choosing b_j copies of xi_j to contribute on the right
    replaces each of these copies by xi_{j-1}^2 on the left, with xi_0 = 1.
    """
    terms = {}
    for target in monomials(MILNOR_WEIGHTS, degree):
        for counts in product(*(submasks(a) for a in target)):
            i = sum(counts)
            if i == 0 or i == degree:
                continue
            alpha = tuple(
                a - b + 2 * c
                for a, b, c in zip(target, counts, counts[1:] + (0,), strict=True)
            )
            check_equal("left Milnor degree", degree_of(MILNOR_WEIGHTS, alpha), degree - i)
            toggle(terms.setdefault((i, alpha), set()), target)

    # Include zero products too. Their balancing relations may be nonzero.
    return tuple(
        (i, tuple(
            (alpha, tuple(sorted(terms.get((i, alpha), ()))))
            for alpha in monomials(MILNOR_WEIGHTS, degree - i)
        ))
        for i in range(1, degree)
    )


class Quotient:
    """Binary row reduction. The columns index a basis before quotienting."""

    def __init__(self, columns):
        self.columns = {key: j for j, key in enumerate(columns)}
        self.pivots = {}
        self.rows = 0

    def reduce(self, row):
        while row and row.bit_length() in self.pivots:
            row ^= self.pivots[row.bit_length()]
        return row

    def impose(self, terms):
        self.rows += 1
        row = 0
        for key in terms:
            row ^= 1 << self.columns[key]
        row = self.reduce(row)
        if row:
            self.pivots[row.bit_length()] = row

    def survives(self, key):
        return bool(self.reduce(1 << self.columns[key]))


def tensor_quotient(k, n, degree):
    """Present (I tensor_A M_k(n)) in the specified degree."""
    result = Quotient(
        (alpha, v)
        for d in range(degree)
        for v in ideal_basis(k, n, d)
        for alpha in monomials(MILNOR_WEIGHTS, degree - d)
    )
    for d in range(degree - 1):
        for v in ideal_basis(k, n, d):
            for i, products in right_products(degree - d):
                image = square(i, v)
                for alpha, expansion in products:
                    # (alpha Sq^i) tensor v = alpha tensor (Sq^i v).
                    result.impose(chain(
                        ((beta, v) for beta in expansion),
                        ((alpha, w) for w in image),
                    ))
    return result


def quotient_by_hits(k, n, degree):
    """A monomial surviving this quotient admits an annihilated functional."""
    result = Quotient(ideal_basis(k, n, degree))
    for i in range(1, degree + 1):
        for v in ideal_basis(k, n, degree - i):
            result.impose(square(i, v))
    return result


EXPECTED_DICKSON = {
    "groups": 264,
    "monomials": 333,
    "odd": 137,
    "tensor_columns": 147387,
    "tensor_relations": 1204096,
    "tensor_rank": 146588,
    "tensor_dimension": 799,
    "hit_columns": 374,
    "hit_relations": 3134,
    "hit_rank": 331,
    "tensor_survivors": 18,
    "functional_survivors": 37,
}


def check_dickson():
    counts = Counter()
    joint = []
    for m in range(2, MAX_DICKSON_M + 1):
        sq_m = (m,) + (0,) * (len(MILNOR_WEIGHTS) - 1)
        for k in range(1, m.bit_length()):
            for n in range(1, (m >> k) + 1):
                basis = ideal_basis(k, n, m)
                if not basis:
                    continue
                tensors = tensor_quotient(k, n, 2 * m)
                # The functional uses the same polynomial one shift lower.
                hits = quotient_by_hits(k, n - 1, m - 1)
                counts.update(
                    groups=1, monomials=len(basis), odd=(m % 2) * len(basis),
                    tensor_columns=len(tensors.columns), tensor_relations=tensors.rows,
                    tensor_rank=len(tensors.pivots),
                    tensor_dimension=len(tensors.columns) - len(tensors.pivots),
                    hit_columns=len(hits.columns), hit_relations=hits.rows,
                    hit_rank=len(hits.pivots),
                )
                for v in basis:
                    tensor = tensors.survives((sq_m, v))
                    functional = hits.survives(v)
                    counts.update(tensor_survivors=int(tensor), functional_survivors=int(functional))
                    if tensor and m % 2:
                        raise ValueError(f"odd tensor survived at {(m, k, n, v)}")
                    if tensor and functional:
                        joint.append((m, k, n, v))

    check_equal("Dickson counts", dict(counts), EXPECTED_DICKSON)
    check_equal("joint survivors", joint, [(m, 1, 1, (m - 1,)) for m in (2, 4, 8, 16)])
    print(f"Dickson tests, 2 <= m <= {MAX_DICKSON_M}")
    for key in EXPECTED_DICKSON:
        print(f"  {key} {counts[key]}")
    print("  joint survivors (m, k, n, exponents)", joint)


# Sections 10 and 11. Encode F_2[z] by integers with bit i giving [z^i].


def multiply(left, right):
    result = 0
    while left:
        term = left & -left
        result ^= right << (term.bit_length() - 1)
        left ^= term
    return result


@cache
def power(base, exponent):
    result = 1
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        exponent >>= 1
        base = multiply(base, base)
    return result


def line_index(n):
    """Unique s = 2^l - 1 with s <= n <= 2s."""
    return (1 << ((n + 1).bit_length() - 1)) - 1


def thom_coordinates():
    """Invert the triangular comodule coordinates of Section 11.2.

    Evaluate (Sq V(z)) U on the inverse basis elements, where
    V(z) = sum v_s z^s and v_s U = chi Sq^s U. In degree n = 2^l - 1
    the leading generator is xi_l tensor 1. Otherwise it is 1 tensor b_n.
    On the universal line, b_n evaluates to z^line_index(n) by Cartan.
    """
    values = [1]

    @cache
    def coefficient(n, t):
        """Evaluate [x^(n+1)] (sum_j xi_j x^(2^j))^(t+1).

        Odd exponents split off one factor. Even exponents use Frobenius.
        For t > 0 only previously determined generator values enter.
        """
        if t == n:
            return 1
        if t == 0:
            return values[n] if line_index(n) == n else 0
        if (t + 1) % 2 == 0:
            if n % 2 == 0:
                return 0
            return power(coefficient(n // 2, t // 2), 2)
        result = 0
        step = 1
        while step <= n + 1 - t:
            result ^= multiply(values[step - 1], coefficient(n - step, t - 1))
            step *= 2
        return result

    for n in range(1, MAX_DEGREE + 1):
        value = 1 << line_index(n)
        for t in range(1, n):
            if line_index(t) != t:  # projection to P retains precisely these b_t
                value ^= multiply(coefficient(n, t), values[t])
        values.append(value)

    # On xi_l the forward order evaluates the right coproduct factor.
    # Reversing the operations evaluates the left one, including Frobenius.
    forward = {}
    reverse = {}
    partial_sum = 1
    for level, n in enumerate(MILNOR_WEIGHTS, 1):
        partial_sum ^= values[n]
        forward[n] = partial_sum
        reverse[n] = 0
        for j in range(level + 1):
            index = (1 << (level - j)) - 1
            reverse[n] ^= power(values[index], 1 << j)
        # Compare triangular inversion with the formula from symmetry.
        check_equal(("F", n), values[n], power(3, (n - 1) // 2) << ((n + 1) // 2))
        check_equal(("G", n), forward[n], power(3, n))
    return values, forward, reverse


def evaluate(table, vector):
    """Extend the values on the Milnor generators multiplicatively."""
    result = 1
    for exponent, n in zip(vector, MILNOR_WEIGHTS, strict=True):
        if exponent:
            result = multiply(result, power(table[n], exponent))
    return result


# Columns: number tested, nonzero forward, nonzero reversed, support of b_i'.
EXPECTED_THOM = {
    2: (2, 0, 0, 2),
    4: (4, 0, 1, 5),
    8: (12, 0, 3, 17),
    16: (47, 0, 15, 87),
    32: (291, 0, 91, 676),
    64: (2798, 0, 986, 8520),
}


def check_thom():
    values, forward, reverse = thom_coordinates()
    rows = {}
    for m in THOM_DEGREES:
        basis = monomials(MILNOR_WEIGHTS, 2 * m)
        nonzero = reversed_nonzero = support = 0
        for vector in basis:
            # Omit the i = 0 operation by subtracting F in characteristic two.
            term = evaluate(values, vector)
            nonzero += ((term ^ evaluate(forward, vector)) >> m) & 1
            reversed_nonzero += ((term ^ evaluate(reverse, vector)) >> m) & 1
        for i in range(1, m + 1):
            degree = 2 * m - i
            for vector in monomials(MILNOR_WEIGHTS, degree):
                polynomial = evaluate(values, vector)
                u = (degree + sum(vector)) // 2
                check_equal(("Thom coefficient", m, i, vector), polynomial,
                            power(3, degree - u) << u)
                support += (polynomial >> m) & 1
        rows[m] = (len(basis), nonzero, reversed_nonzero, support)
    check_equal("Thom counts", rows, EXPECTED_THOM)

    # Negative control at m = 4. Swapping the two factors must fail on xi_1 xi_3.
    witness = (1, 0, 1) + (0,) * (len(MILNOR_WEIGHTS) - 3)
    term = evaluate(values, witness)
    correct = ((term ^ evaluate(forward, witness)) >> 4) & 1
    reversed_order = ((term ^ evaluate(reverse, witness)) >> 4) & 1
    check_equal("order control at xi_1 xi_3", (correct, reversed_order), (0, 1))

    print("Thom tests")
    print("   m  tested  forward  reversed  support")
    for m, (tested, actual, swapped, support) in rows.items():
        print(f"{m:4} {tested:7} {actual:8} {swapped:9} {support:8}")
    print(f"  m=4 xi_1 xi_3: forward {correct}, reversed {reversed_order}")


if __name__ == "__main__":
    check_dickson()
    check_thom()
