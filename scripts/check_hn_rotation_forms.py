"""Exact finite checks for the random linear forms in the rotation paper.

All examples use integers or fractions.  These diagnostics do not determine
the truth of the uniform estimate.  The proof is in the article.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


failures = set()


def reject(fn, name):
    try:
        fn()
    except ArithmeticError:
        failures.add(name)
        return
    raise ArithmeticError("accepted a negative control " + name)


def v3(x):
    check(x, "unexpected zero")
    n, d = abs(x.numerator), x.denominator
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    while d % 3 == 0:
        d //= 3
        v -= 1
    return v


def powers(d, t, z, h):
    check(t*t + d*z*z == 1, "bad norm")
    out = {0: (Q(1), Q(0))}
    for k in range(1, 2*h+1):
        a, b = out[k-1]
        x, y = a*t-d*b*z, a*z+b*t
        out[k], out[-k] = (x, y), (x, -y)
    return out


def labels(h):
    return [("K", a) for a in range(-h, h+1)] + [("R", j) for j in range(2*h-1)]


def decoder(h, m):
    # The labels are fixed. Only the assignment to forms depends on the prefix.
    indices = [a for a in range(-h, h+1)
               if (m and a not in (0, m)) or (not m and abs(a) != 1)]
    check(len(indices) == 2*h-1, "indices")
    mapping = {y: y if y[0] == "K" else ("R", indices[y[1]]) for y in labels(h)}
    check(len(set(mapping.values())) == 4*h, "labels")
    return mapping


def prediction(m, symbol):
    kind, a = symbol
    if a == m and kind == "K":
        return 2*m*m-abs(m) if m else -3
    return -abs(m-a)


def score(x, m, symbol):
    kind, a = symbol
    if x != a:
        return -abs(x-a)
    if kind == "K":
        return None
    return 2*a*a-abs(a)-int(not m) if a else 0


def verify_evaluation(value, expected, e):
    if expected is None:
        check(value == 0, "wrong vanishing condition")
        return
    check(v3(value) == e*expected, "wrong valuation")
    unit = value * Q(3)**(-e*expected)
    check(unit.numerator * pow(unit.denominator, -1, 3) % 3 in (1, 2),
          "wrong unit residue")


def local_forms():
    count = 0
    samples = [(2, -1, 2, 3), (2, 7, 4, 9), (5, 2, 1, 3), (11, 5, 1, 6)]
    h = 5
    values = range(-h, h+1)
    for d, n, k, den in samples:
        rows = powers(d, Q(n, den), Q(k, den), h)
        e = -v3(Q(n, den))
        codes = {m: decoder(h, m) for m in values}
        for m, x, raw in product(values, values, labels(h)):
            kind, a = codes[m][raw]
            t, z = rows[x-a]
            if kind == "K":
                val = z
            elif a == 0:
                val = t
            else:
                b = 2*a*a-abs(a)-int(not m)
                check(b > 0, "perturbation")
                val = z + 3**(e*b)*t
            verify_evaluation(val, score(x, m, (kind, a)), e)
            count += 1
    reject(lambda: powers(5, Q(1, 3), Q(1, 3), h), "norm")
    reject(lambda: verify_evaluation(Q(0), 0, 1), "spurious zero")
    reject(lambda: verify_evaluation(Q(1, 3), None, 1), "missed zero")
    reject(lambda: verify_evaluation(Q(1, 9), -1, 1), "wrong exponent")
    return count


def verify_errors(errors, h, x, m):
    check(len(errors) == 4*h-1, "excluded symbol count")
    check(sum(errors) == 0, "bias")
    energy = sum(d*d for d in errors)
    check(energy <= 18*h**4*int(x != m), "second moment")
    if m != x:
        t = abs(m-x)
        extra = 2*((2*h-t)*t*t + t*(t-1)*(t-2)//3)
        check(3*extra <= 16*h**3, "interior sum")
        check(energy <= 2*(2*h*h+h)**2 + extra, "off-diagonal")
        if h == 2:
            check(energy <= 222, "h=2")
        if h >= 3:
            check(3*energy <= 38*h**4, "large h")
    return energy


def uniform_subsets(h, costs):
    # The maximum at a fixed cardinality r uses the r-1 largest off-mode costs.
    if h == 1:
        check(sorted(costs) in ([6, 6], [6, 18]), "h=1")
    for r in range(2, 2*h+2):
        total = sum(sorted(costs, reverse=True)[:r-1])
        if r == 2:
            check(total <= 18*h**4, "two-point entropy")
        else:
            # ln(2) < 7/10 and -ln(1-1/r) >= (1+1/(2r))/r
            check(7*total*2*r <= 90*h**4*(r-1)*(2*r+1), "subset entropy")


def errors_test():
    total = count = 0
    for h in range(1, 26):
        values = range(-h, h+1)
        for m in values:
            code = decoder(h, m)
            costs = []
            for x in values:
                errors = [score(x, m, y)-prediction(m, y)
                          for raw, y in code.items() if raw != ("K", x)]
                energy = verify_errors(errors, h, x, m)
                if x != m:
                    costs.append(energy)
                total += len(errors)
                count += 1
            uniform_subsets(h, costs)
    reject(lambda: verify_errors([0, 0, 1], 1, 0, 1), "bias")
    reject(lambda: verify_errors([0, 1, -1], 1, 0, 0), "mistakes")
    reject(lambda: uniform_subsets(1, [18, 18]), "entropy")
    return count, total


def conditional_test(h, words, weights, coeffs):
    # A row's likelihood given a prefix is constant over surviving rows.
    options = labels(h)
    codes = {m: decoder(h, m) for m in range(-h, h+1)}
    n = len(coeffs)
    tables = defaultdict(Counter)
    for word, weight in zip(words, weights, strict=True):
        check(len(word) == n, "word length")
        for j in range(n):
            allowed = [[y for y in options if y != ("K", x)] for x in word[:j]]
            for prefix in product(*allowed):
                tables[prefix][word[j]] += weight
    modes = {p: min(c, key=lambda x: (-c[x], x)) for p, c in tables.items()}
    errors2 = [0]*n
    mistakes = [0]*n
    variance = 0
    total = 0
    score_mass = Counter()
    answers = defaultdict(Counter)
    for word, weight in zip(words, weights, strict=True):
        allowed = [[y for y in options if y != ("K", x)] for x in word]
        # Conditional on this word, the successive errors are orthogonal.
        means = [0]*n
        cross = [[0]*n for _ in word]
        for symbols in product(*allowed):
            f, errors = [], []
            for j, (x, y) in enumerate(zip(word, symbols, strict=True)):
                m = modes[symbols[:j]]
                y = codes[m][y]
                f.append(score(x, m, y))
                errors.append(f[-1] - prediction(m, y))
                mistakes[j] += weight*int(x != m)
                errors2[j] += weight*errors[-1]**2
                means[j] += errors[j]
                for i in range(j):
                    cross[i][j] += errors[i]*errors[j]
            observed = sum(a*b for a, b in zip(coeffs, f, strict=True))
            diff = sum(a*b for a, b in zip(coeffs, errors, strict=True))
            variance += weight*diff**2
            score_mass[diff] += weight
            answers[symbols][observed] += weight
            total += weight
        check(not any(means) and not any(map(any, cross)), "orthogonality")
    check(total == sum(weights)*(4*h-1)**n, "conditioning")
    check(variance == sum(c*c*m for c, m in zip(coeffs, errors2, strict=True)),
          "orthogonal variance")
    check(all((4*h-1)*v <= 18*h**4*m
              for v, m in zip(errors2, mistakes, strict=True)), "variance cost")
    check(max(score_mass.values()) <= sum(max(t.values()) for t in answers.values()),
          "conditional maxima")
    return len(answers), total


def conditional_examples():
    sets = [
        (1, [(-1, 1, -1, 0), (0, 1, 1, 0), (1, -1, 0, 0), (0, 0, -1, -1)],
         [2, 1, 8, 7], [1, -2, 3, 7]),
        (1, list(product(range(-1, 2), repeat=3)),
         [1+i%4 for i in range(27)], [1000, 1, -1]),
        (2, [(0, 0, 2), (1, -1, -2), (-2, 0, -1), (2, 2, 2)],
         [1, 17, 10, 1], [0, 1, 1]),
        (2, [(2, -2, 0)], [19], [1, 3, 5]),
    ]
    return [conditional_test(*args) for args in sets]


def frequencies(a, r, s):
    k = 3**a
    q = 3*k
    table = {((r+3*i) % q, (s+3*j) % q) for i, j in product(range(k), repeat=2)}
    check(len(table) == k*k and (0, 0) not in table, "nontrivial frequencies")
    # Character orthogonality: a full triple of residues contributes zero.
    for x, y in product(range(q), repeat=2):
        dist = Counter((i*x + j*y) % q for i, j in table)
        if x % k or y % k:
            check(all(count == dist[(z+k) % q] for z, count in dist.items()),
                  "indicator off subgroup")
        else:
            check(dist == {(r*x + s*y) % q: k*k}, "indicator on subgroup")
    return q*q


def annuli(ell, a):
    k = ell**a
    q = ell*k
    radius = q//2
    bound = Counter()
    for x, y in product(range(-radius, radius+1), repeat=2):
        if x % ell or y % ell:
            bound[x % ell, y % ell] += Q(1, max(abs(x), abs(y)))
    check(len(bound) == ell*ell-1, "residue classes")
    for (x, y), weight in bound.items():
        check(bound[-y % ell, x] == weight, "quarter turn")
        if ell == 3:
            check(weight <= sum(bound.values())/4, "four distinct classes")
    result = sum(bound.values())
    check(result == 4*(q-1)-Q(4, ell)*(k-1), "annulus count")
    if ell == 3:
        check(result < Q(32*q, 9), "sharper annulus sum")
    check(2*q*q < 3*(ell*ell-1)*k*k, "field rounding error")
    return len(bound)


def constants():
    check(sum(Q(7, 10)**i/factorial(i) for i in range(4)) > 2, "log two")
    check(222*7 < 9*16*11 and Q(38, 3)*7 < 90, "information cost")
    check(4*300**2 < 3*2**17, "rounding bound")
    check(sum(Q(2, 5)**i/factorial(i) for i in range(4)) > Q(70, 47),
          "exponential lower")
    check(sum(Q(4, 5)**i/factorial(i) for i in range(3))+
          Q(4, 5)**3/6*Q(5, 4) < Q(9, 4), "exponential upper")
    check(Q(9, 64)+Q(1, 375) < Q(7, 16)*(1-Q(47, 70)), "half gain")
    check(360**2 < 2**17, "field rounding bound")
    check(Q(8, 7)*(Q(11, 64)+Q(1, 360)) < Q(1, 5) <
          Q(8, 7)*(Q(11, 64)+Q(1, 300)), "field gain")
    check(2*49**2 > 64**2 and Q(5, 216) < Q(1, 2), "dimension loss")
    check(Q(2**2, 12*9) == Q(1, 27) and Q(2, 2*9) == Q(1, 9), "constants")
    check(Q(5**2, 12*9) == Q(25, 108) and Q(5, 2*9) == Q(5, 18),
          "field constants")


def main():
    print("local forms:", local_forms())
    print("prediction pairs and individual errors:", errors_test())
    print("adaptive strings and weighted counts:", conditional_examples())
    print("indicator checks:", sum(frequencies(a, r, s) for a in range(3)
                                   for r, s in product(range(3), repeat=2)
                                   if r or s))
    reject(lambda: frequencies(2, 3, 0), "trivial frequency")
    print("annulus classes:", sum(annuli(ell, a) for ell in (3, 7, 11)
                                   for a in range(3)))
    constants()
    check(len(failures) == 8, "negative control count")
    print("negative controls rejected:", len(failures))


if __name__ == "__main__":
    main()
