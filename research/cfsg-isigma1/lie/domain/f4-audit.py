"""Independent audit of the represented F4 quotient, using set-valued binary matrices.

Read the original root-oriented tables, form the 52 action matrices, express them
in the certificate basis by direct pivot lookup and check all signed root actions
on every quotient-basis lift. No import from the calculation under review.
"""
from argparse import ArgumentParser
from ast import literal_eval
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
TAU = HERE.parents[1] / "tauceti"
PIN = "8da081f38942c3b2b4930ac863f772106d6ef9d8"
TABLES = "TauCeti/LinearAlgebra/RootSystem/SimplyConnectedRootDatum/F4/"
COEFS = "TauCeti/Algebra/Lie/F4/ShortRoot/Basic.lean"

HASHES = {
    TABLES + "Basic.lean": "10ec739b9cd537914847946fb5dd486d52695b3e2b57731d4f5db47a58fa2313",
    TABLES + "Length.lean": "39d7f6c0c1b3ead44f4fed4e627273d5e32658b0d5e496271a3e69b0827cf971",
    TABLES + "SpecialMap.lean": "28615c880b94ac1387ca790838baa6f175e6c324841f9849d05c9b8b3db69e30",
    TABLES + "ShortRootWeight/Basic.lean": "42abd120dc89767ed1c4a1539b54525e283494cacbcd6b581ccbc431ea0f1fe1",
    COEFS: "a431f2e1f94e5060f233110536c267b898d733980cfafe8904f9d3a1b167e3a6",
}


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def table(filename, name):
    source = (TAU / filename).read_bytes()
    require(sha256(source).hexdigest() == HASHES[filename], "source differs from pin " + filename)
    code = source.decode("utf-8").split("def "+name+" :", 1)[1]
    raw = code[code.index("![") + 1:].replace("![", "[")
    depth = 0
    for i, char in enumerate(raw):
        depth += (char == "[") - (char == "]")
        if depth == 0:
            return literal_eval(raw[:i+1])
    raise ValueError(name)


def plus(*sets):
    out = set()
    for s in sets:
        out ^= s
    return out


def multiply(a, b):
    out = set()
    for (i, j), (k, h) in product(a, b):
        if j == k:
            out ^= {(i, h)}
    return out


def rank(matrices):
    pivots = {}
    for matrix in matrices:
        a = set(matrix)
        for key in sorted(pivots):
            if key in a:
                a ^= pivots[key]
        if a:
            pivots[min(a)] = a
    return len(pivots)


def basis():
    raw = (HERE.parent / "half/half-certificate.json").read_bytes()
    parsed = json.loads(raw)
    require(parsed["revision"] == PIN, "certificate revision")
    data = parsed["F4"]
    print("Input certificate SHA-256", sha256(raw).hexdigest())
    require(data["n"] == 26 and data["p"] == 2 and data["exponents"] == [1, 1, 2, 2],
            "wrong family")
    wts = table(TABLES + "ShortRootWeight/Basic.lean", "f4ShortRootWeight")
    require(data["weights"] == wts and len(wts) == 26, "weight coordinates")
    def parse(xs, bound):
        y = {(a, b) for a, b, t in xs
             if t == 1 and 0 <= a < 26 and 0 <= b < bound}
        require(len(y) == len(xs), "out-of-bounds, duplicate or invalid entry")
        return y
    pairs = [(parse(x, 26), parse(y, 1)) for x, y in data["basis"]]
    pivots = {min(x) for x, _ in pairs}
    require(len(pairs) == len(pivots) == 52, "missing vector")
    require(all(x & pivots == {min(x)} for x, _ in pairs), "pivot identity")
    return pairs, list(map(tuple, wts))


def lie_table():
    rt = list(map(tuple, table(TABLES + "Basic.lean", "f4Root")))
    h = list(map(tuple, table(TABLES + "Basic.lean", "f4Coroot")))
    length = table(TABLES + "Length.lean", "f4Length")
    partner = table(TABLES + "SpecialMap.lean", "f4SpecialIsogenyIndex")
    require(len(rt) == len(h) == len(length) == len(partner) == len(set(rt)) == 48, "counts")
    require(sorted(partner) == list(range(48)), "partner range")
    require(all(len(a) == 4 and 1 <= max(map(abs, a)) <= 2 for a in rt), "root magnitude")
    inv = {x: i for i, x in enumerate(rt)}
    coeff = {}
    for i, a in enumerate(rt):
        k = inv[tuple(-x for x in a)]
        require(h[k] == tuple(-v for v in h[i]), "opposite coroot")
        require(sum(x*y for x, y in zip(a, h[i])) == 2, "normalization")
        require(partner[partner[i]] == i and length[i]*length[partner[i]] == 2, "partner")
        require(tuple(v*length[i] for v in rt[partner[i]]) == (a[3],a[2],2*a[1],2*a[0]),
                "partner coordinates")

        for j, b in enumerate(rt):
            if tuple(x+y for x, y in zip(a, b)) not in inv:
                continue
            c = inv[tuple(x+y for x, y in zip(a, b))]
            # All coordinates have absolute value at most two. At least one
            # coordinate of a has absolute value >= 1, so |shift| <= 4.
            shifts = [s for s in range(-4, 5) if tuple(x+s*y for x, y in zip(b, a)) in inv]
            p, q = -min(shifts), max(shifts)
            require(shifts == list(range(-p, q+1)), "hole in string")
            require(any(h[i][x]*h[j][y] != h[i][y]*h[j][x]
                        for x, y in product(range(4), repeat=2)), "dependent coroots")
            mu = sum(x*y for x, y in zip(b, h[i]))
            require(mu == p-q and (p+1)*length[j] == q*length[c], "length normalization")
            require(all(length[c]*u == length[i]*v + length[j]*w
                        for u,v,w in zip(h[c], h[i], h[j])), "coroot sum")
            nd = -sum(mu+2*k for k in range(-p, 1))
            numerator = nd*length[c]
            n = isqrt(numerator//length[j])
            require(n*n*length[j] == numerator and n == p+1, "Jacobi scalar")
            coeff[i,j] = (c, n)
    def bracket(i, j):
        if i < 48 and j < 48:
            if (i,j) in coeff:
                root, n = coeff[i,j]
                return {root} if n % 2 else set()
            if all(x == -y for x,y in zip(rt[i], rt[j])):
                return {48+l for l, a in enumerate(h[i]) if a % 2}
            return set()
        i, j = sorted((i,j))
        return {i} if i < 48 and rt[i][j-48] % 2 else set()
    odd = sum(c % 2 for _, c in coeff.values())
    require(len(coeff) == 816 and odd == 672, "root sums")
    print("Root sums 816, odd coefficients 672, no string gaps or dependent coroot pairs.")
    return inv, partner, bracket


def letters():
    out = {}
    for sign in ("raising", "lowering"):
        flat = []
        for kind in ("", "DividedSquare"):
            rows = table(COEFS, sign + kind + "Target")
            values = table(COEFS, sign + kind + "Coeff")
            require(len(rows) == len(values) == 4 and
                    all(len(row)==26 for row in rows+values), "step shape")
            flat.append([{(rows[i][j], j) for j in range(26) if values[i][j] % 2}
                         for i in range(4)])
        for i in range(4):
            out[sign, i] = [{(j, j) for j in range(26)}, flat[0][i], flat[1][i]]
    return out


def graph_ok(pairs, actions, outputs):
    for x, y in zip(actions, outputs):
        use = [(a, b) for a, b in pairs if min(a) in x]
        if plus(*(a for a, _ in use)) != x or plus(*(b for _, b in use)) != y:
            return False
    return True

def run():
    pairs, weights = basis()
    inv, partner, bracket = lie_table()
    require([i for i, a in enumerate(weights) if not any(a)] == [12, 13], "zeros")
    inside = [inv[a] if any(a) else {12:50,13:51}[i] for i,a in enumerate(weights)]
    outside = [partner[inv[a]] if any(a) else {12:49,13:48}[i] for i,a in enumerate(weights)]
    require(sorted(inside + outside) == list(range(52)), "coordinate partition")
    acts = [{(inside.index(v), j) for j, y in enumerate(inside) for v in bracket(x, y)}
            for x in range(52)]
    image = [{(outside.index(x), 0)} if x in outside else set() for x in range(52)]
    require(rank(acts) == 52, "not faithful")
    for i,j in product(range(52), repeat=2):
        require(plus(multiply(acts[i], acts[j]), multiply(acts[j], acts[i])) ==
                plus(*(acts[k] for k in bracket(i,j))), "bracket pair")
    require(graph_ok(pairs, acts, image), "direct pivot projection failed")
    print("Rank 52 and all 2704 bracket pairs passed. All 52 source rows match by pivot lookup.")
    for i in (0,12):
        bad = list(image)
        j, k = outside[i:i+2]
        bad[j], bad[k] = bad[k],bad[j]
        require(not graph_ok(pairs, acts, bad), "missed output permutation")
    bad = [{(j,i) for i,j in a} for a in acts]
    require(not graph_ok(pairs, bad, image), "missed matrix transposition")
    print("Both coordinate swaps and matrix transposition rejected.")
    curves = letters()
    count = 0
    for (sign,i),curve in curves.items():
        swapped = curves[sign,3-i]
        d = 2 if i >= 2 else 1
        for x, y in zip(acts, image):
            for degree in range(5):
                # A(t)^(-1) = A(-t) = A(t) in characteristic two.
                z = plus(*(multiply(multiply(a,x), b)
                           for j,a in enumerate(curve) for k,b in enumerate(curve) if j+k == degree))
                target = plus(*(multiply(a, y) for j,a in enumerate(swapped) if j*d == degree))
                require(graph_ok(pairs, [z], [target]), ("coefficient", sign, i, degree))
                count += 1
    print(count, "conjugation coefficients on the original source basis passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=TAU,
                        help="TauCeti checkout or source tree containing the TauCeti/ directory")
    TAU = parser.parse_args().source.resolve()
    run()
