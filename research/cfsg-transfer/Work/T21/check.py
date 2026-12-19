"""Deterministic independent examples and boundary checks for T21. No writes."""
from hashlib import sha256
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O. Assertions are part of the tests.")


def factors(n):
    result = []
    x = 2
    while x <= isqrt(n):
        if n % x == 0:
            result.append(x)
            while n % x == 0:
                n //= x
        x += 1
    return result + ([n] if n > 1 else [])


def order_two(n, bound):
    x = 1
    for d in range(1, bound + 1):
        x = 2 * x % n
        if x == 1:
            return d
    raise AssertionError(("no order", n, bound))


def margins():
    primes = [p for p in range(5, 258) if factors(p) == [p]]
    values = []
    for p in primes:
        d = order_two(p, p - 1)
        N = (p * p - 1) // 2
        delta = d * (N - p + 1) // 2
        assert 4 * delta == d * (p - 1) ** 2
        assert d * (N - 2 * (p - 1)) > 8
        assert d >= 3 and delta >= 16
        assert p * p <= 2**p
        assert 7 * d * N * 17 > 21 * p * 32
        assert 7 * N >= 84
        values.append(delta)
    assert min(values) == 16 and values.count(16) == 1
    assert 8 * 2 == min(values)  # Strict comparison here would fail at 5.
    assert 3 * (3 - 1) ** 2 < 4 * 16
    for f in range(2, 37):
        a = prod(factors((1 << f) - 1))
        assert order_two(a, f) == f
        assert 14 * f > 8 * (f + 1)
        assert 21 * f > 8 * (2 * f + 1)
        for m in (2 * f, 3 * f):
            j = (7 * m + 7) // 8
            assert 2 * (j - f) > m - f
    assert all(8 * j // 7 == j for j in range(1, 7))
    assert 8 * 7 // 7 > 7
    assert order_two(3, 6) < 6  # A single prime divisor need not suffice.
    print("Margins", len(primes), "primes, minimum", min(values),
          "at 5, radical orders for f=2..36")


def group_test(p, twist):
    # Central product of Heisenberg with a cyclic group of order p or p^2,
    # followed by a transvection. The second model also twists the center.
    m = p * p if twist else p
    c = m // p
    zero = (0, 0, 0, 0)
    generators = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    members = list(product(range(p), range(p), range(m), range(p)))

    def mul(g, h):
        x, y, z, t = g
        a, b, w, u = h
        a = (a + t * b) % p
        return ((x + a) % p, (y + b) % p,
                (z + (1 + twist * p * t) * w + c * (x * b - y * a)) % m,
                (t + u) % p)

    def inv(g):
        x, y, z, t = g
        return ((t * y - x) % p, (-y) % p,
                (-z * (1 - twist * p * t)) % m, (-t) % p)

    def comm(g, h):
        return mul(mul(inv(g), inv(h)), mul(g, h))

    def power_p(g):
        y = zero
        for _ in range(p):
            y = mul(y, g)
        return y

    for g in members:
        assert mul(g, inv(g)) == mul(inv(g), g) == zero
        for h in generators:
            for k in generators:
                assert mul(g, mul(h, k)) == mul(mul(g, h), k)
    omega = {g for g in members if power_p(g) == zero}
    Z = {g for g in omega if all(comm(g, h) == zero for h in generators)}
    A = {g for g in omega if all(comm(g, h) in Z for h in generators)}
    assert len(Z) == p and len(A) == p * p
    assert {comm(g, h) for g in members for h in generators} <= A
    assert {comm(g, h) for g in A for h in generators} == Z
    assert any(comm(g, h) not in Z for g in generators for h in generators)
    E = {g for g in omega if all(comm(g, h) == zero for h in A)}
    assert len(E) == p**3
    assert all(mul(x, y) == mul(y, x) for x in E for y in E)
    for x in omega - E:
        assert sum(mul(x, y) == mul(y, x) for y in omega) < p**3
    C = [g for g in members if all(comm(g, h) == zero for h in A)]
    derived = {comm(x, y) for x in C for y in C}
    assert derived <= Z
    if twist:
        assert derived == Z and len(derived) > 1
    else:
        assert derived == {zero}
    print("Transvection", p, "twist", twist, "order", len(members),
          "omega set", len(omega), "triple", len(E), "C(A) derived", len(derived))


def partitions(xs):
    if not xs:
        yield ()
    else:
        for a, b in combinations(xs[1:], 2):
            rest = tuple(x for x in xs[1:] if x not in (a, b))
            for tail in partitions(rest):
                yield ((xs[0], a, b),) + tail


def components(edges):
    # Each label describes a clique. Join its new vertex to the first one.
    parents, incidence = [], {}

    def find(i):
        while parents[i] != i:
            parents[i] = parents[parents[i]]
            i = parents[i]
        return i

    for labels in edges:
        i = len(parents)
        parents.append(i)
        for label in labels:
            j = incidence.setdefault(label, i)
            parents[find(i)] = find(j)
    return len(parents), len({find(i) for i in range(len(parents))})


def geometry():
    parts = list(partitions(tuple(range(9))))
    vec = [v for v in product(range(3), repeat=3) if any(v)]
    dual = [v for v in vec if v < tuple((-x) % 3 for x in v)]
    planes = [[w for w in vec if sum(x * y for x, y in zip(v, w)) % 3 == 0]
              for v in dual]
    assert len(planes) == 13 and all(len(x) == 8 for x in planes)

    def trace(P, plane):
        return frozenset(tuple((b, i) for b, i in zip(P, w) if i) for w in plane)

    seen = {trace(P, D) for P in parts for D in planes}
    assert len(seen) == 3640 == len(parts) * 13
    # Sharing only a line joins all partitions, unlike the correct threshold.
    assert components(parts) == (280, 1)
    # With one spare letter even the coordinate planes alone connect.
    pairs = (combinations(P, 2) for z in range(10)
             for P in partitions(tuple(i for i in range(10) if i != z)))
    assert components(pairs) == (2800, 1)
    print("Alternating 9:", len(parts), "components,", len(seen),
          "planes. At 10:", 2800, "vertices connected")


def local_inputs():
    words = ROOT / "../../Shared/catalogue_data/words.json"
    raw = words.read_bytes()
    digest = "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198"
    assert sha256(raw).hexdigest() == digest
    data = json.loads(raw)
    rows = data["rows"]
    assert len(rows) == 26
    groups = [[1, 2, 3, 4, 6, 8, 9, 11, 12], [7, 10, 14, 22],
              [19, 20, 24, 25], [13, 15, 16, 17, 18, 21, 23], [0, 5]]
    assert sorted(sum(groups, [])) == list(range(26))
    assert [rows[i]["name"] for i in groups[-1]] == ["M11", "J1"]
    assert all(0 <= x < 2 * row["generators"] for row in rows
               for word in row["words"] for x in word)
    rows[0]["words"][0][0] ^= 1
    assert rows != json.loads(raw)["rows"]
    assert sha256(raw + b" ").hexdigest() != digest
    print("Literal input", digest, "all 26 actor indices accounted for")
    for doc in ROOT.glob("*.md"):
        body = doc.read_text(encoding="utf-8")
        for path in re.findall(r"\]\(([^)\s]+)\)", body):
            if not path.startswith("https:"):
                assert (ROOT / path.split("#")[0]).is_file(), (doc.name, path)
    print("Local Markdown file links passed")


if __name__ == "__main__":
    margins()
    for prime, twist in [(3, 0), (3, 1), (5, 0)]:
        group_test(prime, twist)
    geometry()
    local_inputs()
    print("T21 checks passed, including negative controls")
