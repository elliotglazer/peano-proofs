"""Find and check finite intertwiners on the TauCeti half-Frobenius carriers.

The certificate records a linear space of pairs (A, v). In each case the first
projection is injective and the second is surjective. Verify every coefficient of
every signed simple root transformation of every basis vector, not just its values
in one finite field. Python 3.9+ with only standard-library dependencies.
"""
from ast import literal_eval
from pathlib import Path
import argparse
import json
import re
import subprocess
from hashlib import sha256

HERE = Path(__file__).resolve().parent
TAU = HERE.parents[1] / "tauceti"
PIN = "8da081f38942c3b2b4930ac863f772106d6ef9d8"
FAMILIES = {
    "C2": (4, 2, [2, 1], 5),
    "G2": (7, 3, [3, 1], 14),
    "F4": (26, 2, [1, 1, 2, 2], 52),
}
WEDGE = {
    "C2": [(0, 1), (0, 3), (2, 3), (1, 2)],
    "G2": [(0, 1), (0, 2), (1, 4), (1, 5), (2, 5), (4, 6), (5, 6)],
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def table(source, name):
    raw = re.search(r"\bdef " + name + r"\s*:[^=]+:=\s*(!\[.*?\]\])", source, re.S)
    check(raw is not None, name)
    return literal_eval(raw.group(1).replace("!", ""))


def summands(*terms, p=None):
    out = {}
    for c, a in terms:
        for key, value in a.items():
            out[key] = out.get(key, 0) + c * value
    if p:
        out = {k: v % p for k, v in out.items()}
    return {k: v for k, v in out.items() if v}


def mul(a, b):
    out = {}
    for (i, j), v in a.items():
        for (k, l), w in b.items():
            if j == k:
                out[i, l] = out.get((i, l), 0) + v*w
    return {k: v for k, v in out.items() if v}


def trans(a):
    return {(j, i): v for (i, j), v in a.items()}


def laurent_prod(a, b):
    out = {}
    for e, x in a.items():
        for f, y in b.items():
            out[e+f] = summands((1, out.get(e+f, {})), (1, mul(x, y)))
    return {d: a for d, a in out.items() if a}


def load_source(tag, src):
    n, p, exponents, _ = FAMILIES[tag]
    rank = len(exponents)
    roots = {}
    if tag == "C2":
        for i, x in enumerate([{(0, 1): 1, (3, 2): -1}, {(1, 3): 1}]):
            roots[1, i], roots[-1, i] = [x, {}], [trans(x), {}]
        weights = [[1, 0], [-1, 1], [-1, 0], [1, -1]]
    else:
        raw = (src / f"Algebra/Lie/{tag}/ShortRoot/Basic.lean").read_text(encoding="utf8")
        directory = src / "LinearAlgebra/RootSystem/SimplyConnectedRootDatum" / tag
        path = directory / ("ShortRootWeight.lean" if tag == "G2" else "ShortRootWeight/Basic.lean")
        weights = table(path.read_text(encoding="utf8"), "weight" if tag == "G2" else "f4ShortRootWeight")
        for sign, name in [(1, "raising"), (-1, "lowering")]:
            for i in range(rank):
                if tag == "G2":
                    v = table(raw, name + "Coefficient")[i]
                    x = {(a, a+sign): c for a, c in enumerate(v) if c}
                    d = {(2, 4) if sign == 1 else (4, 2): 1} if i == 0 else {}
                    roots[sign, i] = [x, d]
                else:
                    def step(s):
                        target, coeff = table(raw, s+"Target")[i], table(raw, s+"Coeff")[i]
                        check(len(target) == len(coeff) == n, "bad step table")
                        return {(target[j], j): c for j, c in enumerate(coeff) if c}
                    roots[sign, i] = [step(name), step(name + "DividedSquare")]

    check(len(weights) == n and all(len(v) == rank for v in weights), "bad weight table")
    identity = {(j, j): 1 for j in range(n)}
    for key, (x, d) in roots.items():
        check(all(i in range(n) and j in range(n) for i, j in set(x) | set(d)), "bad index")
        check(mul(x, x) == summands((2, d)) and not mul(x, d) and not mul(d, x)
              and not mul(d, d), ("divided powers", tag, key))
        roots[key] = [identity, x, d]
    for i in range(rank):
        check(exponents[i]*exponents[rank-1-i] == p, "wrong square exponent")
        plus, minus = roots[1, i], roots[-1, i]
        def w(sign, deg):
            a = {j*deg: summands((sign**j, u)) for j, u in enumerate(plus)}
            b = {-j*deg: summands(((-sign)**j, u)) for j, u in enumerate(minus)}
            # At a constant parameter add all terms of degree zero.
            if deg == 0:
                a = {0: summands(*[(sign**j, u) for j, u in enumerate(plus)])}
                b = {0: summands(*[((-sign)**j, u) for j, u in enumerate(minus)])}
            return laurent_prod(laurent_prod(a, b), a)
        h = laurent_prod(w(1, 1), w(-1, 0))
        expected = {}
        for j, v in enumerate(weights):
            expected.setdefault(v[i], {})[j, j] = 1
        check(h == expected, ("torus Laurent identity", tag, i))
    return roots, weights


def skew(i, j):
    return {(i, j): 1, (j, i): -1}


def seed(tag, roots, weights):
    n, p, exps, _ = FAMILIES[tag]
    if tag in WEDGE:
        for j, pair in enumerate(WEDGE[tag]):
            x = skew(*pair)
            if tag == "G2" and j == 3:
                x = summands((1, x), (1, skew(2, 4)))
            yield (summands((1, x), p=p), {(j, 0): 1})
    else:
        x = roots[1, 0][1]
        deltas = {tuple(a-b for a, b in zip(weights[i], weights[j])) for (i, j) in x}
        vals = [j for j, w in enumerate(weights)
                if {tuple(a*b for a, b in zip(exps, reversed(w)))} == deltas]
        check(vals == [10], "wrong F4 seed")
        yield (x, {(10, 0): 1})


def act(tag, roots, pair, sign, i, degree):
    n, p, exps, _ = FAMILIES[tag]
    a, v = pair
    u, up = roots[sign, i], roots[sign, len(exps)-1-i]
    right = [summands(((-1)**j, x)) for j, x in enumerate(u)] if tag == "F4" else [
        trans(x) for x in u]
    y = summands(*[(1, mul(mul(u[r], a), right[degree-r]))
                    for r in range(3) if degree-r in range(3)], p=p)
    z = summands(*[(1, mul(up[r], v)) for r in range(3) if r*exps[i] == degree], p=p)
    return y, z

def reduce_pair(basis, pair, p):
    a, v = pair
    for key in sorted(basis):
        if key in a:
            x, y = basis[key]
            c = a[key]
            a = summands((1, a), (-c, x), p=p)
            v = summands((1, v), (-c, y), p=p)
    return a, v


def insert(basis, pair, p, unique=True):
    a, v = reduce_pair(basis, pair, p)
    if not a:
        check(not unique or not v, ("first projection has kernel", v))
        return
    key = min(a)
    c = pow(a[key], -1, p)
    basis[key] = (summands((c, a), p=p), summands((c, v), p=p))


def images(tag, roots, pair):
    exps = FAMILIES[tag][2]
    for sign, i in sorted(roots):
        for degree in range(1, max(4, 2*exps[i])+1):
            yield act(tag, roots, pair, sign, i, degree)


def derive(tag, roots, weights):
    n, p, exps, expected = FAMILIES[tag]
    basis = {}
    for pair in seed(tag, roots, weights):
        insert(basis, pair, p)
    i = 0
    while i < len(basis):
        check(i < expected, "dimension exceeds target")
        pair = list(basis.values())[i]
        i += 1
        for image in images(tag, roots, pair):
            insert(basis, image, p)
    return [basis[k] for k in sorted(basis)]


def test(tag, roots, pairs):
    n, p, exps, expected = FAMILIES[tag]
    basis, inverse = {}, {}
    for a, v in pairs:
        check(all(0 <= i < n and 0 <= j < n and x in range(1, p)
                  for (i, j), x in a.items()), "invalid matrix")
        check(all(0 <= i < n and j == 0 and x in range(1, p)
                  for (i, j), x in v.items()), "invalid vector")
        insert(basis, (a, v), p)
        insert(inverse, (v, a), p, unique=False)
    check(len(basis) == len(pairs) == expected, ("unexpected dimension", tag, len(basis)))
    check(len(inverse) == n, "second projection fails surjectivity")
    checked = 0
    for a, v in pairs:
        if tag in WEDGE:
            check(not summands((1, a), (1, trans(a)), p=p) and all(i != j for i, j in a),
                  "nonalternating wedge")
            r = {(j, 0): a[key] for j, key in enumerate(WEDGE[tag]) if key in a}
            if tag == "G2":
                r = summands((1, r), (-a.get((0, 6), 0), {(3, 0): 1}), p=p)
            check(r == v, ("wrong wedge output", tag))
        for image in images(tag, roots, (a, v)):
            check(reduce_pair(basis, image, p) == ({}, {}), ("invariance failed", tag))
            checked += 1
    if tag in WEDGE:
        for j, pair in enumerate(WEDGE[tag]):
            a = skew(*pair)
            if tag == "G2" and j == 3:
                a = summands((1, a), (1, skew(2, 4)))
            check(reduce_pair(basis, (summands((1, a), p=p), {(j, 0): 1}), p) == ({}, {}),
                  "wrong wedge lift")
    else:
        check(reduce_pair(basis, (roots[1, 0][1], {(10, 0): 1}), p) == ({}, {}),
              "missing initial pair")
    return checked

def dump_matrix(a):
    return [[i, j, v] for (i, j), v in sorted(a.items())]


def dump_pairs(pairs):
    return [[dump_matrix(a), dump_matrix(v)] for a, v in pairs]


def load_pairs(raw):
    pairs = [({(i, j): k for i, j, k in a}, {(i, j): k for i, j, k in v}) for a, v in raw]
    check(dump_pairs(pairs) == raw, "invalid sparse encoding")
    return pairs


def canonical(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")


def main():
    parse = argparse.ArgumentParser()
    parse.add_argument("--source", type=Path, default=TAU)
    parse.add_argument("--emit", action="store_true", help="print canonical certificate JSON")
    args = parse.parse_args()
    src = args.source.resolve()
    check(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=src, text=True).strip() == PIN,
          "wrong TauCeti source revision")
    data = {"revision": PIN}
    for tag, (n, p, exps, expected) in FAMILIES.items():
        roots, weights = load_source(tag, src / "TauCeti")
        pairs = derive(tag, roots, weights)
        nchecks = test(tag, roots, pairs)
        data[tag] = {"p": p, "n": n, "exponents": exps, "weights": weights,
                     "roots": [[sign, i, *[dump_matrix(a) for a in roots[sign, i]]]
                               for sign, i in sorted(roots)], "basis": dump_pairs(pairs)}
        if not args.emit:
            print(tag, "p", p, "n", n, "exponents", exps)
            print("  Laurent torus identities over Z", len(exps), "divided powers", len(roots))
            print("  carrier-subspace dimension", expected, "quotient rank", n)
            print("  nonconstant coefficient checks", nchecks)
            print("  signed word parameter bound", 2*n*n)
    if args.emit:
        print(canonical(data).decode("ascii"), end="")
        return
    raw = (HERE / "half-certificate.json").read_bytes()
    check(canonical(data) == raw, "supplied certificate differs")
    print("Certificate SHA-256", sha256(raw).hexdigest())
    verify = json.loads(raw)
    for tag in FAMILIES:
        roots, _ = load_source(tag, src / "TauCeti")
        pairs = load_pairs(verify[tag]["basis"])
        test(tag, roots, pairs)
        a, v = pairs[0]
        bad = summands((1, v), (1, {(0, 0): 1}), p=FAMILIES[tag][1])
        for mutated in [pairs[:-1], [(a, bad), *pairs[1:]]]:
            try:
                test(tag, roots, mutated)
            except ValueError:
                continue
            raise ValueError("accepted mutated certificate")
    print("Rejected one missing row and one corrupted output vector for each type.")


if __name__ == "__main__":
    main()
