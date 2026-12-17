"""Finite checks of the integer formulas for the clock in Section 25.

Run with Python 3.10+ and no arguments. Tests use labelled square-zero
slots, five cells, k = 2, 3 and matrices modulo 4, 9 and 23. We check
the two factorizations, inversion, support, the idempotent identity,
symmetry before splitting and both one-sided cancellation rules. The
output counts successful examples and failures of two deliberate errors.
These checks concern the formulas alone. They do not construct a price,
a virtual spectral algebra, or a high-position tensor.
"""
from functools import lru_cache
from math import comb


TIMES = (0, 1, 4, 9, 16)
N = len(TIMES)
IDENTITY = tuple(int(i == j) for i in range(N) for j in range(N))
ZERO = (0,) * (N * N)
DISPLACEMENT = tuple(x - y for x in TIMES for y in TIMES)


def require(ok, what):
    if not ok:
        raise AssertionError(what)


def subsets(mask):
    """Nonempty labelled submasks, including mask itself."""
    a = mask
    while a:
        yield a
        a = (a - 1) & mask


def example(mod, k, seed):
    # The generator is specified explicitly to make the controls repeatable.
    def rand():
        nonlocal seed
        seed = (1664525 * seed + 1013904223) % (1 << 32)
        return seed

    def add(x, y, scalar=1):
        if y == ZERO or scalar % mod == 0:
            return x
        return tuple((a + scalar * b) % mod for a, b in zip(x, y))

    @lru_cache(maxsize=2048)
    def mul(x, y):
        if x == ZERO or y == ZERO:
            return ZERO
        if x == IDENTITY:
            return y
        if y == IDENTITY:
            return x
        out = [0] * (N * N)
        for a, s in enumerate(x):
            if s:
                i, j = divmod(a, N)
                for h in range(N):
                    out[i*N + h] += s * y[j*N + h]
        return tuple(t % mod for t in out)

    def select(x, predicate):
        return tuple(t if predicate(d) else 0 for d, t in zip(DISPLACEMENT, x))

    def coefficient(x, y, mask):
        # Each ordered disjoint partition of the set of slots occurs once.
        z = mul(x[0], y[mask])
        for part in subsets(mask):
            z = add(z, mul(x[part], y[mask ^ part]))
        return z

    def factors(letters, threshold):
        # Independent degree recursion in the full labelled algebra.
        # E = F S and W F = 1. A tie goes to F.
        e, einv, fast, slow, w = ([IDENTITY] for _ in range(5))
        for mask in range(1, 1 << len(letters)):
            lowbit = mask & -mask
            letter = letters[lowbit.bit_length() - 1]
            e.append(mul(letter, e[mask ^ lowbit]))
            einv.append(mul(einv[mask ^ lowbit], add(ZERO, letter, -1)))
            remainder = e[mask]
            for part in subsets(mask):
                if part != mask:
                    remainder = add(remainder, mul(fast[part], slow[mask ^ part]), -1)
            bound = threshold * mask.bit_count()
            fast.append(select(remainder, lambda d: d >= bound))
            slow.append(select(remainder, lambda d: d < bound))
            z = ZERO
            for part in subsets(mask):
                z = add(z, mul(w[mask ^ part], fast[part]), -1)
            w.append(z)
            require(coefficient(fast, slow, mask) == e[mask], "E = F S")
            require(coefficient(fast, w, mask) == ZERO, "inverse factor")
            require(select(coefficient(einv, fast, mask),
                           lambda d: d >= bound) == ZERO, "fast recurrence")
        return fast, slow, w

    def window(letters):
        # Return the coefficient on all slots for [1,4).
        _, _, w = factors(letters, 1)
        fast, _, _ = factors(letters, 4)
        for mask in range(1, 1 << len(letters)):
            y = coefficient(w, fast, mask)
            h = mask.bit_count()
            require(select(y, lambda d: h <= d < 4*h) == y, "window support")
        return y

    # Construct a nontrivial idempotent conjugate to a diagonal projection.
    u = v = IDENTITY
    for _ in range(20):
        i = rand() % N
        j = (i + 1 + rand() % (N-1)) % N
        e = [0] * (N * N)
        e[i*N + j] = 1 + rand() % (mod-1)
        u = mul(add(IDENTITY, e), u)
        v = mul(v, add(IDENTITY, e, -1))
    require(mul(u, v) == IDENTITY, "inverse change of basis")
    proj = tuple(t if 2*(j % N) < N else 0 for j, t in enumerate(IDENTITY))
    x = mul(mul(u, proj), v)
    require(mul(x, x) == x and x not in (ZERO, IDENTITY), "projection")

    r = 2*k - 1
    _, slow, w = factors([x] * r, 1)
    total = wrong = ZERO
    for h in range(k, r+1):
        a = sum(comb(r, j) * comb(r-j, h-j) * (-1)**(h-j) for j in range(k, h+1))
        mask = (1 << h) - 1
        right = add(add(ZERO, IDENTITY, -1), x, 1 + (-1)**h)
        term = mul(w[mask], right)
        total = add(total, add(slow[mask], term), a)
        wrong = add(wrong, add(slow[mask], term, -1), a)
    require(total == x, "idempotent identity")

    # Distinct commuting letters, including repeated colors in degree five.
    a = tuple(rand() % mod for _ in range(N*N))
    b = add(mul(a, a), IDENTITY)
    letters = [a, add(b, a), b, a, b][:r]
    value = window(letters)
    rev = letters[::-1]
    require(window(rev) == value, "slot symmetry")
    require(value != ZERO, "nonzero window in the fixed test corpus")
    # Commute the selected slot to the correct end BEFORE restricting blocks.
    low = rev[1:] + [select(rev[0], lambda d: d >= 1)]
    high = [select(rev[0], lambda d: d < 4)] + rev[1:]
    require(window(low) == value, "lower-side cancellation")
    require(window(high) == value, "upper-side cancellation")
    wrong_end = window(low[::-1])
    mul.cache_clear()
    return int(x != wrong), int(value != wrong_end)


def main():
    count = sign_errors = end_errors = 0
    for mod in (4, 9, 23):
        for k in (2, 3):
            for seed in range(50):
                try:
                    bad_sign, bad_end = example(mod, k, seed)
                except AssertionError as exc:
                    raise AssertionError(f"{mod=}, {k=}, {seed=}: {exc}") from exc
                count += 1
                sign_errors += bad_sign
                end_errors += bad_end
    require((count, sign_errors, end_errors) == (300, 285, 300), "control counts")
    print(f"{count} labelled-slot examples passed")
    print(f"Reversing the W sign failed in {sign_errors} examples")
    print(f"Moving the restricted letter to the other end failed in {end_errors} examples")


if __name__ == "__main__":
    main()
