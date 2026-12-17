"""Finite controls for pr:lower, pr:blocks. Python 3.9+, no third-party modules."""
from fractions import Fraction as F
from itertools import product


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def multiply(poly, a, b):
    out = [F(0)] * (1 + len(poly))
    for i, c in enumerate(poly):
        out[i] += c * a
        out[i + 1] += c * b
    return out


def spectral():
    tested = wrong = bounds = 0
    for d in range(1, 6):
        for cap in range(d, d + 6):
            p = [F(1)]
            for i in range(1, cap + 1):
                if i != d:
                    den = F(1, d) - F(1, i)
                    p = multiply(p, -F(1, i) / den, 1 / den)
            U = (2 * cap**2) ** cap
            require(sum(map(abs, p)) <= U, "coefficient sum")
            for j in range(1, 6):
                poly = [0] * j + [z * d**j for z in p]
                for i in range(cap + 4):
                    t = F(1, i) if i else F(0)
                    value = F(0)
                    for c in reversed(poly):
                        value = value * t + c
                    error = abs(value - int(i == d))
                    tested += 1
                    if i <= cap:
                        require(error == 0, "detector on first levels")
                    else:
                        require(error <= U * F(d, cap + 1)**j, "outside levels")
                    # Control. Omitting x^j can retain a spurious zero mode.
                    wrong += int(i == 0 and p[0] != 0)
    for d in (1, 2, 6, 61, 257, 1024):
        for h in (3, 4, 9, 25, 128, 1025):
            D0 = 2 * d**(h + 1) + 2
            require(2 * d**h < (D0 + 1)**2, "interpolation")
            require((2*h + 1)**h <= 2 * (2*h)**h, "ratio remainder")
            for M in (1, 17, 2**127):
                # Q1 and the infinite sum cost at most U M d (1+4h).
                upper = (D0 * (1 + 2*D0.bit_length())
                         + (M*d*(1+4*h)).bit_length())
                D = 20 * (1 + (M*d).bit_length())
                require(upper <= 2**(D*(h+1)), "double exponent")
                bounds += 1
    require(wrong > 0, "zero-mode control inactive")
    print("AG-JT1 reciprocal evaluations", tested,
          "interpolation budgets", bounds, "zero-mode controls", wrong)


def pools():
    count = inactive = directed = 0
    for m, D, r in product(range(1, 4), range(1, 4), (1, 2)):
        # Three sites per pool with the middle one inactive.
        cells = [(i, j) for i in range(m) for j in range(m)
                 if r == 2 or i <= j]
        physical = [(i, j) for i in range(3*m) for j in range(3*m)
                    if r == 2 or i <= j]
        for bits in product((0, 1), repeat=len(cells)):
            logical = dict(zip(cells, bits))
            if r == 1:
                logical.update({(j, i): v for (i, j), v in zip(cells, bits)})
            for letters in product(range(D), repeat=m):
                given = {}
                y = {}
                for i in range(m):
                    # At pool i the same unary letter is read at all active sites.
                    unary = (letters[i],
                             [tuple((logical[i, j//3], logical[j//3, i])[:r])
                              if j % 3 != 1 else (0,) * r for j in range(3*i)])
                    for t in (3*i, 3*i + 2):
                        y[t] = unary[0]
                        for j, row in enumerate(unary[1]):
                            if r == 2:
                                given[t, j], given[j, t] = row
                            else:
                                given[j, t] = row[0]
                        for u in (3*i, 3*i + 2):
                            if r == 2 or t <= u:
                                given[t, u] = logical[i, i]
                for j in range(3*m):
                    require(y.get(j, 0) == (letters[j//3] if j % 3 != 1 else 0),
                            "site letter")
                for j, t in physical:
                    expected = 0 if j % 3 == 1 or t % 3 == 1 else logical[j//3, t//3]
                    require(given.get((j, t), 0) == expected, "directed filling")
                # Controls. Use c_10 at earlier inactive site 1,
                # or transpose the two opposite bits of a rectangle.
                if m > 1:
                    inactive += int(logical[1, 0] != given[1, 3])
                    directed += int(r == 2 and logical[1, 0] != given[0, 3])
                count += 1
    require(inactive and directed, "exterior and orientation controls")
    print("AG-JT2 block templates", count,
          "inactive-site controls", inactive, "direction controls", directed)


if __name__ == "__main__":
    spectral()
    pools()
