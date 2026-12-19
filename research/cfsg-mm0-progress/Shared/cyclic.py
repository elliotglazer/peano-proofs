"""Finite, exact tag-0 implementation of cfsg-v2.0.0 §§2–3.

Standard-library only. All public integer arguments are mathematical naturals.
This is reference code for small examples. Decoding very large untrusted inputs
can take unbounded resources. It is not the verifier for tags 1, 2 or 3.
"""
from math import isqrt, lcm
from itertools import product


def natural(x):
    return type(x) is int and x >= 0


def pair(x, y):
    if not natural(x) or not natural(y):
        raise ValueError("pair expects naturals")
    return (x + y)**2 + x


def unpair(t):
    if not natural(t):
        raise ValueError("expected a natural")
    s = isqrt(t)
    x = t - s*s
    if x > s:
        raise ValueError("unused pair code")
    return x, s - x


def triple(x, y, z):
    return pair(x, pair(y, z))


def split3(t):
    x, yz = unpair(t)
    return x, *unpair(yz)


def beta(b, c, k):
    return b % (1 + (k+1)*c)


def encode(values):
    """Chinese remaindering. The c chosen need not be minimal."""
    v = tuple(values)
    if not all(map(natural, v)):
        raise ValueError("negative or noninteger entry")
    c = lcm(*range(1, len(v)+1))
    c *= max(v, default=0)//c + 1
    b, step = 0, 1
    for j, a in enumerate(v, 1):
        m = 1 + j*c
        b += ((a-b)*pow(step, -1, m) % m)*step
        step *= m
    return b, c


def group(T):
    n = len(T)
    D = range(n)
    return (n > 0 and all(len(row) == n and
                all(natural(a) and a < n for a in row) for row in T)
            and all(T[0][x] == T[x][0] == x and
                    any(T[x][u] == T[u][x] == 0 for u in D) for x in D)
            and all(T[T[x][y]][z] == T[x][T[y][z]]
                    for x, y, z in product(D, repeat=3)))


def abelian(T):
    return all(T[x][y] == T[y][x] for x, y in product(range(len(T)), repeat=2))


def conjugates(T, a):
    D = range(len(T))
    return {d for g, d in product(D, repeat=2) if T[g][d] == T[a][g]}


def make_ranks(T, unused=None):
    """Breadth-first ranks in each normal closure. Raises on a nonsimple input."""
    if len(T) < 2 or not group(T):
        raise ValueError("requires a nontrivial group")
    n = len(T)
    rows = [tuple([0]*n if unused is None else unused)]
    if len(rows[0]) != n:
        raise ValueError("wrong length")
    for a in range(1, n):
        r, queue, steps = [n]*n, [0], conjugates(T, a)
        r[0] = 0
        for x in queue:
            for d in steps:
                h = T[x][d]
                if r[h] == n:
                    r[h] = r[x]+1
                    queue.append(h)
        if len(queue) != n:
            raise ValueError("proper nontrivial normal closure")
        rows.append(tuple(r))
    return tuple(rows)


def pack_input(T, R):
    n = len(T)
    if len(R) != n or any(len(row) != n for row in (*T, *R)):
        raise ValueError("expected two square arrays")
    return n, *encode(v for row in (*T, *R) for v in row)


def table(n, b, c):
    return tuple(tuple(beta(b, c, n*x+y) for y in range(n)) for x in range(n))


def guard(n, b, c):
    """The predicate In. Row 0 of R is deliberately never read."""
    if not all(map(natural, (n,b,c))) or n <= 1 or c == 0:
        return False
    T = table(n, b, c)
    if not group(T):
        return False
    for a in range(1, n):
        row = [beta(b,c,n*n+n*a+h) for h in range(n)]
        if row[0] or max(row) >= n:
            return False
        steps = conjugates(T, a)
        if not all(any(row[x] < row[h] and T[x][d] == h
                       for x in range(n) for d in steps) for h in range(1,n)):
            return False
    return True


def prime(n):
    return n >= 2 and all(n % d for d in range(2, n))


def out0(n, b, c, answer):
    """Hit with f=0. The witness itself is the nested triple (0, p, (n, B, C)).
    The bounded tag has no need for an extra trace. Does not assume In or abelian.
    """
    if not all(map(natural, (n,b,c,answer))) or n < 2:
        return False
    try:
        f, p, w = split3(answer)
        size, B, C = split3(w)
    except ValueError:
        return False
    if f != 0 or p != n or size != n or C == 0 or not prime(p):
        return False
    T = table(n, b, c)
    if not group(T):
        return False
    D = range(n)
    w = tuple(beta(B,C,x) for x in D)
    return sorted(w) == list(D) and all(
        w[T[x][y]] == (w[x]+w[y]) % n for x, y in product(D, repeat=2))


def produce(n, b, c):
    """Use the forced ranks themselves as the isomorphism to Z/n."""
    if not guard(n,b,c) or not abelian(table(n,b,c)):
        raise ValueError("outside the abelian passing domain")
    return triple(0, n, triple(n, *encode(beta(b,c,n*n+n+h) for h in range(n))))


def add_table(n):
    return tuple(tuple((x+y) % n for y in range(n)) for x in range(n))


if __name__ == "__main__":
    T = add_table(3)
    X = pack_input(T, make_ranks(T, unused=(12,34,56)))
    w = produce(*X)
    print("n,b,c =", X, "\nanswer =", w, "\nverified =", out0(*X,w))
