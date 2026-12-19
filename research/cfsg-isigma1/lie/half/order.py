"""Fixed additive root pairs detecting the field order in the central quotient."""
from half import HERE, FAMILIES, check, mul, summands
import json
from hashlib import sha256

EXPECT = {
    "C2": ([(0, 1), (2, 0)], (1, 0)),
    "G2": ([(-1, 1), (3, -1)], (3, 1)),
    "F4": ([(2, 0), (0, 2)], (3, 3)),
}


def verify(tag, data):
    n, p, exps, dim = FAMILIES[tag]
    last = len(exps) - 1
    w = data["weights"]
    roots = {(s, i): [{(a, b): c for a, b, c in m} for m in letters]
             for s, i, *letters in data["roots"]}
    weights, test = EXPECT[tag]
    unit = {(a, a): 1 for a in range(n)}

    def at(x, t):
        return summands(*[(t**d, m) for d, m in enumerate(x)], p=p)

    def product(a, b):
        return summands((1, mul(a, b)), p=p)

    def weyl(i, t):
        a = at(roots[1, i], t)
        b = at(roots[-1, i], -t)
        return product(product(a, b), a)

    def letter(s, i):
        if tag == "F4":
            return [summands((1, m), p=p) for m in roots[s, i]]
        a, b = weyl(last-i, 1), weyl(last-i, -1)
        check(product(a, b) == unit and product(b, a) == unit, "Weyl inverse")
        return [product(product(a, m), b) for m in roots[s, i]]

    pairs = {}
    for s in [1, -1]:
        x, y = pairs[s] = (letter(s, 0), letter(s, last))
        for a in x:
            for b in y:
                check(product(a, b) == product(b, a), "root pair commutation")
        for curve, weight in zip((x, y), weights):
            check(curve[0] == unit and curve[1], "invalid curve")
            for d, m in enumerate(curve):
                for i, j in m:
                    actual = tuple(w[i][k]-w[j][k] for k in [0, last])
                    check(actual == tuple(s*d*u for u in weight), "torus weight")

    v = product(at(pairs[-1][0], 1), at(pairs[-1][1], 1))
    coefficients = {}
    for i, a in enumerate(pairs[1][0]):
        for j, b in enumerate(pairs[1][1]):
            z = product(a, b)
            c = summands((1, mul(z, v)), (-1, mul(v, z)), p=p)
            if test in c:
                coefficients[i, j] = c[test]
    check(coefficients == {(1, 0): 1}, "commutation witness")
    print(tag, "positive weights", weights, "negative weights reversed in sign")
    print("  Signed pairs commute coefficientwise, test entry", test, "=", coefficients)


if __name__ == "__main__":
    raw = (HERE / "half-certificate.json").read_bytes()
    print("Certificate SHA-256", sha256(raw).hexdigest())
    parsed = json.loads(raw)
    for tag in EXPECT:
        verify(tag, parsed[tag])
