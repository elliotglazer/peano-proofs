"""Independent checks on Part VI.16 with no imports from the other checks.

Python 3.10+, standard library. See Review-15-16.md.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import json


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def reject(action, *args):
    try:
        action(*args)
    except ArithmeticError:
        return
    raise ArithmeticError("negative control accepted")


# VI.14, order of the eight coordinates as printed.
ROWS = (
    (1, 1, 1, 1, 0, 1, 1, 0),
    (56, 0, 0, 0, 0, 2, 0, -2),
    (56, 0, 0, 0, 0, 2, 2, 2),
    (76, 4, 1, -1, 0, 1, 1, 0),
    (76, -4, -1, 1, 0, 1, 1, 0),
    (120, 0, 0, 0, 0, 0, 0, 0),
    (133, 5, -1, 0, 0, 1, -2, 0),
    (133, -3, 0, 0, 1, -2, 0, -1),
    (133, -3, 0, -1, -1, -2, 1, 1),
)
# Columns are the five simple characters of the factor on the classes
# 1, 2, 3, 5, with two lines for the constant coefficient and X at 5.
SIMPLE = (
    (1, 3, 3, 4, 5),
    (1, -1, -1, 0, 1),
    (1, 0, 0, 1, -1),
    (1, 0, 1, -1, 0),
    (0, -1, 1, 0, 0),
)


def solve(vals):
    m = [[Fraction(c) for c in (*r, y)] for r, y in zip(SIMPLE, vals, strict=True)]
    for i in range(5):
        j = next(j for j in range(i, 5) if m[j][i])
        m[i], m[j] = m[j], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for j in range(5):
            if i != j:
                m[j] = [v - m[j][i]*w for v, w in zip(m[j], m[i])]
    out = tuple(r[-1] for r in m)
    require(all(x >= 0 and x.denominator == 1 for x in out), "noncharacter")
    return tuple(map(int, out))


def decompose(row):
    d, t, h, w, u, z, a, b = row
    left, right = (d, t, z, a, b), (t, t, h, w, u)
    return sum((solve([Fraction(x + s*y, 2) for x, y in zip(left, right)])
                for s in (1, -1)), ())


def dim(multiplicities):
    return sum(d*n for d, n in zip(SIMPLE[0]*2, multiplicities, strict=True))


def paths():
    rows = ROWS + (ROWS[5], ROWS[5])
    mult = list(map(decompose, rows))
    require(all(dim(m) == r[0] for m, r in zip(mult, rows, strict=True)), "dimensions")
    pos = [i for i in range(1, 11) if rows[i][0] % 11 == 1]
    neg = [i for i in range(1, 11) if rows[i][0] % 11 == 10]
    require(len(pos) == len(neg) == 5, "residue sets")
    trials, passing = 0, Counter()
    for lhs in permutations(neg):
        for rhs in permutations(pos):
            trials += 1
            order = (0, *(v for pair in zip(lhs, rhs) for v in pair))
            factors = [mult[order[0]]]
            for i in order[1:-1]:
                nxt = tuple(v-w for v, w in zip(mult[i], factors[-1]))
                if min(nxt) < 0 or dim(nxt) < 7:
                    break
                factors.append(nxt)
            if len(factors) != 10 or factors[-1] != mult[order[-1]]:
                continue
            # Reconstruct v_6 from the alternating sum of the original rows.
            v = tuple(sum((-1)**i * rows[label][j] for i, label in enumerate(order[:7]))
                      for j in range(8))
            require(decompose(v) == factors[6], "edge reconstruction")
            require(v in {(7, -1, -1, 2, 1, 1, 0, 1), (7, -1, -1, 1, -1, 1, -1, -1)},
                    "seventh edge")
            labels = "".join(str(n if n < 9 else 5) for n in order)
            passing[labels, tuple(map(dim, factors)), v[-2:]] += 1
    require(trials == 14400 and len(passing) == 6 and set(passing.values()) == {6},
            "orders")
    print("labelled orders", trials, "passing", sum(passing.values()))
    for row in sorted(passing):
        print(*row)
    reject(decompose, (7, -1, -1, 2, 1, 1, 0, 2))


I7 = tuple(range(7))
shifts = tuple(10*i for i in I7)
signs = (-1, 1, 1, -1, 1, -1, -1)


def force():
    roots = [x for x in range(11) if (x*x+x-1) % 11 == 0]
    require(roots == [3, 7], "order-five values")
    conv = tuple(sum(signs[i]*signs[(j-i) % 7] for i in I7) for j in I7)
    require(conv == (-5, -1, -1, 3, -1, 3, 3), "trace coefficients")
    solutions = []
    for a, b, e in product(range(11), repeat=3):
        row = (a, b, b, e, b, e, e)
        if sum(row) % 11 != 10 or sum(v*v for v in row) % 11 != 1:
            continue
        first = sum(signs[i]*row[2*i % 7] for i in I7) % 11
        second = sum(conv[j]*row[j]**2 for j in I7) % 11
        if sorted([first, second]) == roots:
            solutions.append(row)
    require(solutions == [(9, 1, 1, 3, 1, 3, 3)], "forced coefficients")
    print("trace convolution", conv, "survivor", solutions[0])
    return solutions[0]


def matrix(f):
    return tuple(sum((f(i, j) % 11) << shifts[i] for i in I7) for j in I7)


ONE = matrix(lambda i, j: i == j)
C = matrix(lambda i, j: i == (j+1) % 7)
T = matrix(lambda i, j: i == 2*j % 7)
D = matrix(lambda i, j: (i == j)*signs[i])


def canonical(u):
    return sum((((u >> s) & 1023) % 11) << s for s in shifts)


def right(y):
    # Multiplication x -> x y on packed columns. A digit is at most 7*10*10.
    columns = [[(i, (v >> s) & 1023) for i, s in enumerate(shifts) if (v >> s) & 1023]
               for v in y]

    def act(x):
        return tuple(canonical(sum(x[i]*c for i, c in col)) for col in columns)
    return act


def mul(x, y):
    return right(y)(x)


def word(seq):
    out = ONE
    for x in seq:
        out = mul(out, x)
    return out


def equations(a, b, relators):
    letters = (a, a, b, mul(b, b))
    require(all(word(letters[v] for v in r) == ONE for r in relators), "relators")


def closure(a, b, cap):
    steps = (right(a), right(b))
    seen, rows = {ONE}, [ONE]
    i = 0
    while i < len(rows):
        x = rows[i]
        i += 1
        for step in steps:
            y = step(x)
            if y not in seen:
                require(len(rows) < cap, "closure overflow")
                seen.add(y)
                rows.append(y)
    require(len(rows) == cap, "closure size")
    return rows


def degree_five(group, one, operation):
    # Compute conjugation directly on the five centralizers of involutions.
    index = {g: i for i, g in enumerate(group)}
    require(len(index) == 60, "order 60")
    table = [[index[operation(x, y)] for y in group] for x in group]
    e = index[one]
    inv = [row.index(e) for row in table]
    invol = [i for i in range(60) if i != e and inv[i] == i]
    require(len(invol) == 15, "involutions")
    fours = sorted(set(tuple(j for j in range(60) if table[i][j] == table[j][i])
                       for i in invol))
    require(len(fours) == 5 and all(len(v) == 4 and set(v) <= {*invol, e} for v in fours),
            "Sylow fours")
    actions, classes = set(), set()
    for i in range(60):
        conjugates = [table[table[j][i]][inv[j]] for j in range(60)]
        classes.add(frozenset(conjugates))
        perm = tuple(fours.index(tuple(sorted(table[table[i][x]][inv[i]] for x in v)))
                     for v in fours)
        require(sum(perm[j] > perm[k] for j in range(5) for k in range(j+1, 5)) % 2 == 0,
                "parity")
        actions.add(perm)
    require(len(actions) == 60 and sorted(map(len, classes)) == [1, 12, 12, 15, 20],
            "faithful even action")
    return actions


def projective5():
    def project(x):
        return min(x, tuple((-i) % 5 for i in x))

    def compose(x, y):
        a, b, c, d = x
        u, v, w, z = y
        return project(tuple(t % 5 for t in (a*u+b*w, a*v+b*z, c*u+d*w, c*v+d*z)))
    group = sorted({project((a, b, c, d)) for a, b, c, d in product(range(5), repeat=4)
                    if (a*d-b*c) % 5 == 1})
    return degree_five(group, (1, 0, 0, 1), compose)


def matrices():
    raw = (Path(__file__).resolve().parents[2] / "Shared/catalogue_data/words.json").read_bytes()
    require(sha256(raw).hexdigest() ==
            "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198",
            "signed words")
    entry = json.loads(raw)["rows"][5]
    require(entry["name"] == "J1" and entry["generators"] == 2, "index")
    words = entry["words"]
    require([len(r) for r in words] == [2, 14, 70, 68, 3], "word lengths")
    require(words[0] == [0, 0] and words[1] == [0, 2]*7 and words[-1] == [2]*3,
            "literal relations")
    coefficients = force()
    Y = matrix(lambda i, j: coefficients[(i+j) % 7])
    require(word([Y, Y]) == word([D, D]) == word([C]*7) == word([T]*3) == ONE,
            "generator orders")
    require(mul(T, C) == word([C, C, T]) and mul(Y, C) == word([C]*6 + [Y]),
            "conjugations")
    h = word([C, D, Y])
    b = word([Y, D] + [C]*6 + [T, h])
    require(word([b]*3) == ONE and mul(h, b) == mul(T, h), "b orientation")
    equations(D, b, words)
    reject(equations, D, T, words)
    reject(equations, D, b, words[:2]+[[0]]+words[3:])
    rows = closure(D, b, 175560)
    locs = tuple(rows.index(g) for g in (C, T, Y))
    require(locs == (88363, 73475, 95613), "matrix positions")
    print("matrix order", len(rows), "C T Y", locs, flush=True)
    powers = [word([C]*i) for i in range(7)]
    P = {ONE} | {word([powers[-i], D, powers[i]]) for i in I7}
    require(len(P) == 8 and all(mul(x, x) == ONE and
                                all(mul(x, y) in P for y in P) for x in P), "Sylow eight")
    center = {x for x in rows if all(((v >> shifts[i]) & 1023) == 0
                                      for j, v in enumerate(x) for i in I7
                                      if signs[i] != signs[j])}
    require(len(center) == 120, "centralizer")
    first, second = rows[75200], rows[78341]
    require(first != ONE and second != ONE and mul(first, first) == ONE
            and word([second]*3) == ONE, "factor orders")
    J = closure(first, second, 60)
    require(D not in J and center == set(J) | {mul(D, x) for x in J}, "direct product")
    require(degree_five(J, ONE, mul) == projective5(), "projective identification")
    reject(closure, first, second, 59)
    print("Sylow", len(P), "C(D)", len(center), "factor", len(J))
    print("factor and PSL2(5) give all 60 even permutations on five fours")
    print("4 negative controls OK")


if __name__ == "__main__":
    paths()
    matrices()
