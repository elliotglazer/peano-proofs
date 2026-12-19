"""Column-vector operations on the specified F4 table in characteristic two."""

from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]


def require(x, message):
    if not x:
        raise ValueError(message)


def load(path, digest):
    b = (ROOT / path).read_bytes()
    require(sha256(b).hexdigest() == digest, path)
    return json.loads(b)["F4"]


pin = "95a23847d17ec0a7e354429c29de481523b7df120baf4f2513c40bc1ff0ec7d0"
model = load("../cfsg-isigma1/lie/half/half-certificate.json", pin)
require(load("B4/data/half-certificate.json", pin) == model, "carrier")
small = load("B6/half-data.json",
             "2d32474f65c8df3663b4d2866001be7f04206c1e12e3e800ac0561ae272c964b")
require(all(model[k] == v for k, v in small.items()), "restricted table")
require((model["p"], model["n"], model["exponents"]) == (2, 26, [1, 1, 2, 2]), "model")
I = tuple(1 << j for j in range(26))
O = (0,)*26


def act(g, x):
    y = 0
    while x:
        n = x.bit_length()-1
        y ^= g[n]
        x ^= 1 << n
    return y


def mul(g, h, *others):
    u = tuple(act(g, v) for v in h)
    for f in others:
        u = tuple(act(u, v) for v in f)
    return u


def power(g, n):
    return I if not n else g if n == 1 else mul(power(mul(g, g), n//2), g if n % 2 else I)


def order(g, n):
    return power(g, n) == I and all(power(g, d) != I for d in range(1, n) if n % d == 0)


def inverse(g):
    # Reconstruct standard columns by binary elimination on paired columns.
    basis = {}
    for v, e in zip(g, I, strict=True):
        while v and v.bit_length() in basis:
            a, b = basis[v.bit_length()]
            v, e = v ^ a, e ^ b
        require(v, "singular matrix")
        basis[v.bit_length()] = (v, e)
    out = []
    for v in I:
        e = 0
        while v:
            a, b = basis[v.bit_length()]
            v, e = v ^ a, e ^ b
        out.append(e)
    inv = tuple(out)
    require(mul(g, inv) == I == mul(inv, g), "inverse")
    return inv


def triples(items, width=26):
    cols = [0]*width
    for i, j, c in items:
        require(0 <= i < 26 and 0 <= j < width, "coefficient range")
        cols[j] ^= (c % 2) << i
    return tuple(cols)


def value(p):
    a, b, c = p
    return tuple(x ^ y ^ z for x, y, z in zip(a, b, c, strict=True))


coeff = {(eps, i): tuple(map(triples, parts)) for eps, i, *parts in model["roots"]}
require(len(coeff) == 8 and all(p[0] == I for p in coeff.values()), "root list")
x = [value(coeff[1, i]) for i in range(4)]
y = [value(coeff[-1, i]) for i in range(4)]
w = [mul(a, b, a) for a, b in zip(x, y, strict=True)]
s = mul(x[0], x[3])
r = mul(x[1], x[2], w[2], x[1], w[2])
S = mul(w[0], w[3])
R = power(mul(w[1], w[2]), 2)
gens = [s, r, S, R]
A, B = mul(s, S), mul(s, r, R, r, s)
prefix = I
folded = []
for a, t in [(s, S), (r, R)]*4:
    folded.append(mul(prefix, a, inverse(prefix)))
    prefix = mul(prefix, t)
z = power(folded[3], 2)


def encode(a, v):
    return sum(x << (26*j) for j, x in enumerate(a)) | (v << 676)


def reduce(x, basis):
    while x and x.bit_length() in basis:
        x ^= basis[x.bit_length()]
    return x


def span(rows):
    basis = {}
    for a in rows:
        v = reduce(a, basis)
        if v:
            basis[v.bit_length()] = v
    return basis


graph = [(triples(g), triples(v, 1)[0]) for g, v in model["basis"]]
space = span(encode(g, v) for g, v in graph)
require(len(graph) == len(space) == len(span(encode(g, 0) for g, _ in graph)) == 52,
        "graph domain")
require(len(span(v for _, v in graph)) == 26, "graph range")


def induces(g, h):
    k = inverse(g)
    return all(reduce(encode(mul(g, a, k), act(h, v)), space) == 0 for a, v in graph)


if __name__ == "__main__":
    for group in (x, y):
        for a, b in zip(group, reversed(group), strict=True):
            require(induces(a, b) and not induces(a, a), "reversed node")
    require(all(induces(g, g) for g in gens), "fixed generators")
    require([order(t, n) for t, n in zip(gens, [2, 4, 2, 2], strict=True)] == [True]*4,
            "orders")
    require(all(order(g, n) for g, n in [(A, 3), (B, 5), (mul(A, B), 13), (mul(A, A, B), 12),
                                          (mul(r, r, S, R), 13), (mul(s, r, r, R, S, R), 13)]),
            "relations")
    require(order(z, 2) and not order(mul(A, A, B), 13), "negative test")
    print("graph ranks 52 -> 26, 8 reversed generators, 4 fixed generators")
    print("orders 2 4 2 2 and 3 5 13 12 13 13, eight wrong reversals and one bad order rejected")
