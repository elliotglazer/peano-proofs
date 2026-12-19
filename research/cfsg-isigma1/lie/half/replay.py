"""Check the supplied invariant subspaces by finite-field interpolation.

Independent of half.py. All matrices use row/column index pairs, including columns.
The degree bound for the invariance equalities is six. Eight or nine substitutions
per root suffice, including in the two bad characteristics.
"""
from itertools import product
import json
from pathlib import Path
from hashlib import sha256

HERE = Path(__file__).resolve().parent


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


class Field:
    def __init__(self, p):
        # Monic T^3+T+1 over F2 and T^2+1 over F3.
        low = {2: [1, 1, 0], 3: [1, 0]}[p]
        d = len(low)
        self.size = p**d
        elems = range(self.size)
        def digits(x):
            return [(x // p**i) % p for i in range(d)]
        def encode(v):
            return sum((v[i] % p)*p**i for i in range(d))
        self.add, self.mul = {}, {}
        for a, b in product(elems, repeat=2):
            x, y = digits(a), digits(b)
            self.add[a, b] = encode([u+v for u, v in zip(x, y)])
            z = [0]*(2*d-1)
            for i, j in product(range(d), repeat=2):
                z[i+j] += x[i]*y[j]
            for j in range(2*d-2, d-1, -1):
                for i, u in enumerate(low):
                    z[j-d+i] -= z[j]*u
            self.mul[a, b] = encode(z)
        plus, times = self.add, self.mul
        for a in elems:
            need(plus[a, 0] == a and times[a, 1] == a, "field identities")
            need(any(not plus[a, b] for b in elems), "missing opposite")
            need(not a or any(times[a, b] == 1 for b in elems), "missing inverse")
        for a, b, c in product(elems, repeat=3):
            need(plus[a, b] == plus[b, a] and times[a, b] == times[b, a], "commutativity")
            need(plus[plus[a, b], c] == plus[a, plus[b, c]], "addition")
            need(times[times[a, b], c] == times[a, times[b, c]], "multiplication")
            need(times[a, plus[b, c]] == plus[times[a, b], times[a, c]], "distributivity")
        self.neg = {a: next(b for b in elems if not plus[a, b]) for a in elems}
        self.p = p

    def power(self, a, m):
        out = 1
        for _ in range(m):
            out = self.mul[out, a]
        return out

    def sum_matrices(self, pairs):
        out = {}
        for a, x in pairs:
            if a == 0:
                continue
            for key, b in x.items():
                out[key] = self.add[out.get(key, 0), self.mul[a, b]]
        return {k: a for k, a in out.items() if a}

    def compose(self, x, y):
        by_row = {}
        for (j, k), b in y.items():
            by_row.setdefault(j, []).append((k, b))
        out = {}
        for (i, j), a in x.items():
            for k, b in by_row.get(j, []):
                out[i, k] = self.add[out.get((i, k), 0), self.mul[a, b]]
        return {k: a for k, a in out.items() if a}


def read(entries, n, m, p):
    mat = {(i, j): a % p for i, j, a in entries if a % p}
    need(all(0 <= i < n and 0 <= j < m for i, j in mat), "bad vector length")
    need(len(mat) == sum(1 for i, j, a in entries if a % p), "duplicate matrix entry")
    return mat


def transpose(x):
    return {(j, i): a for (i, j), a in x.items()}

def verify(tag, data):
    n, p, exps, dim = {"C2": (4, 2, [2, 1], 5), "G2": (7, 3, [3, 1], 14),
                       "F4": (26, 2, [1, 1, 2, 2], 52)}[tag]
    f = Field(p)
    rank = len(exps)
    need((data["n"], data["p"], data["exponents"]) == (n, p, exps), "parameter mismatch")
    roots = {(s, i): [read(x, n, n, p) for x in [u, a, b]]
             for s, i, u, a, b in data["roots"]}
    need(set(roots) == set(product([-1, 1], range(rank))), "wrong signed roots")
    pairs = [(read(a, n, n, p), read(v, n, 1, p)) for a, v in data["basis"]]
    need(len(pairs) == dim, "unexpected dimension")
    pivots = [min(a) for a, _ in pairs]
    for (a, _), key in zip(pairs, pivots):
        need([a.get(k, 0) for k in pivots] == [int(key == k) for k in pivots], "wrong pivots")
    need(len(set(pivots)) == dim, "duplicate pivots")
    lift = [next(a for a, v in pairs if v == {(j, 0): 1}) for j in range(n)]
    unit = {(i, i): 1 for i in range(n)}
    allq = range(f.size)
    def x(s, i, t):
        return f.sum_matrices([(f.power(t, d), c) for d, c in enumerate(roots[s, i])])
    def action(a, g, inverse):
        return f.compose(g, f.compose(a, inverse if tag == "F4" else transpose(g)))
    def linear(a, k):
        return f.sum_matrices((a.get(key, 0), b[k]) for key, b in zip(pivots, pairs))

    def table():
        rows = ["index" + chr(9) + "projection" + chr(9) + "lift"]
        def indices(support):
            return ",".join(str(n*i + j) for i,j in sorted(support))
        for j, a in enumerate(lift):
            projection = [key for key, (_, v) in zip(pivots, pairs) if (j, 0) in v]
            rows.append(chr(9).join((str(j), indices(projection), indices(a))))
        return chr(10).join(rows) + chr(10)

    if tag == "F4":
        need((HERE / 'f4-formula.tsv').read_text(encoding="ascii") == table(),
             "point formula table disagrees with basis")

    def tau(g, inverse):
        out = {}
        for j, a in enumerate(lift):
            z = action(a, g, inverse)
            need(z == linear(z, 0), "word left subspace")
            for (i, _), y in linear(z, 1).items():
                out[i, j] = y
        return out
    nchecks = 0
    lines = []
    for s, i in sorted(roots):
        j = rank-1-i
        need(exps[i]*exps[j] == p, "square exponent")
        for t in allq:
            g = x(s, i, t)
            h = x(s, i, f.neg[t])
            need(f.compose(g, h) == unit, "inverse failed")
            gp = x(s, j, f.power(t, exps[i]))
            for a, v in pairs:
                z = action(a, g, h)
                need(z == linear(z, 0), "subspace not preserved")
                need(linear(z, 1) == f.compose(gp, v), "equivariance failed")
                nchecks += 1
            if t >= p:
                lines.append((g, h, gp))
    # Explicit point formula on products with entries outside the prime field.
    g, h, y = unit, unit, unit
    width = f.size - p
    word = [u for j in range(width) for u in lines[j::width]]
    for a, b, z in word:
        g, h, y = f.compose(g, a), f.compose(b, h), f.compose(y, z)
    need(f.compose(g, h) == unit, "broken word")
    need(any(c >= p for c in g.values()), "prime field only")
    need(tau(g, h) == y, "wrong word image")
    yy = tau(y, tau(h, g))
    need(yy == {k: f.power(c, p) for k, c in g.items()}, "square failed")
    print(tag, "order", f.size, "invariance checks", nchecks,
          "word length", len(lines), "half and square passed")
    return pairs, pivots, lift


if __name__ == "__main__":
    raw = (HERE / "half-certificate.json").read_bytes()
    print("Certificate SHA-256", sha256(raw).hexdigest())
    parsed = json.loads(raw)
    for tag in ["C2", "G2", "F4"]:
        verify(tag, parsed[tag])
