"""Common interpolation windows and squared Fourier restriction. Python 3.9+."""
from itertools import combinations, product
from math import comb


def require(test):
    if not test:
        raise ArithmeticError("failed polynomial control")


def interp(v, low, high, x):
    # All v are Gaussian integer units and all counts used are tiny.
    # Newton coefficients on the interval from low to high.
    return sum(comb(x-low, i) * (v**low) * (v-1)**i for i in range(high-low+1))


def window():
    words = tuple(product((0, 1), repeat=8))
    palette = (-1, 1j)
    templates = (set((0, 1, 2, 3)), set((1, 2, 3, 4)), set((2, 3, 4, 5)))
    # Test counts 1..3 in two bins of four, and one error bit.
    pos, neg, across = 0, 0, 0
    for word in words:
        vals = []
        for left in templates:
            x = sum(word[i] for i in left)
            y = sum(word) - x
            good = (1 <= x <= 3 and 1 <= y <= 3)
            vals.append(good)
            if good:
                m = interp(palette[0], 1, 3, x) * interp(palette[1], 1, 3, y)
                for j in range(len(word)):
                    z = m * (1-2*word[j])
                    require(z == palette[0]**x * palette[1]**y * (-1)**word[j])
                    pos += 1
            neg += not good
        across += (any(vals) and not all(vals))
    require(pos > 0 and across > 0)
    print("window and one-error checks", pos, "outside single windows", neg)
    print("words where the common window matters", across)
    # A rational approximation to an indexed palette need not form powers
    # of a common root. Index zero already gives loss if its bit is ignored.
    require(palette[0]**1 * palette[1]**1 != palette[0]**2 * palette[1]**1)
    print("control equal sums of indices can have different palette products")


def parity(x):
    return (-1)**bin(x).count("1")


def walsh():
    # Three sites with loops followed by unordered pairs.
    # Use direct transforms at both the global and restricted level.
    sites = (0, 1, 2)
    labels = [(i,) for i in sites] + list(combinations(sites, 2))
    N = 1 << len(labels)
    hit = held = 0
    for seed in range(9):
        f = [1 if ((x*x+seed*x+2*seed+5) % 29) % 3 == 0 else -1 for x in range(N)]
        fhat = [sum(u * parity(x & a) for x, u in enumerate(f)) for a in range(N)]
        require(sum(u*u for u in fhat) == N*N)
        for inside in combinations(sites, 2):
            B = sum(1 << i for i, s in enumerate(labels) if set(s) <= set(inside))
            labelsB = [x for x in range(N) if x & B == x]
            outside = [x for x in range(N) if x & B == 0]
            for a in labelsB:
                left = sum(u*u for i, u in enumerate(fhat) if i & B == a)
                summands = [sum(f[x|z]*parity(x & a) for x in labelsB) for z in outside]
                require(left == len(outside) * sum(c*c for c in summands))
                held += (left != sum(summands)**2)
                hit += 1
    require(held > 0)
    print("Fourier restriction checks", hit)
    print("control squaring after exterior averaging fails", held)


window()
walsh()
