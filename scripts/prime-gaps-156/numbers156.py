"""Extract the integer parameters of the PG156 comparison and verify their coding.

Only numbers required for this proof are retained. The input data are from
Jihao Liu, liuxiv 2612.0029v6, Appendix A and the associated verification ZIP.
No text, computer programs or native objects are extracted from the ZIP.
"""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
from zipfile import ZipFile

import check156 as c

if not __debug__:
    raise ValueError("Assertions required")

OUT = c.DATA / "numbers.json"
SCALARS = "k matrix_den root_den s0_over_1e7 step_over_1e7 nc nF nU".split()
VECTORS = "shift_over_1e12 sqrt_over_1e15 tops_over_1000 exponents tuples c f u".split()
PARAMS = "a z r step cost_1e4 extra".split()
MIX = ("small", "r2199", "r2760")
FORMS = ("real-m", "real-n", "real-j", "virt-F", "virt-U")
RULES = (24, 28)


def select(path):
    assert c.sha(path.read_bytes()) == c.ARCHIVE
    with ZipFile(path) as z:
        def raw(s):
            return z.read("verify156/" + s)

        def load(s):
            return json.loads(raw("main/full/" + s + ".json"))

        assert c.sha(raw("main/full/witness.json")) == c.WITNESS
        assert c.sha(raw("main/full/prices.json")) == c.PRICES
        w = load("witness")
        p = load("prices")
        shares = load("shares")
        mixture = load("mixture")
        d, alt = load("labels"), load("smaller")
        assert d["scale"] == alt["scale"] == 10**12
        rows = d["rows"][:3] + alt["rows"]
        assert len(rows) == 5
        ell = []
        for name in FORMS:
            lines = raw("radical/mask34/tight/ell-" + name + ".txt").splitlines()
            ell.append([list(map(int, r.split())) for r in lines])
        gl = []
        for n in RULES:
            lines = raw("probes/cert34/gl%d.txt" % n).decode("ascii").splitlines()
            gl.append([[c.rounded_binary64(v) for v in s.split()] for s in lines])
    return ({k: w[k] for k in SCALARS + VECTORS + ["P", "X"]},
            {k: p[k] for k in ("p", "q", "den")}, shares, mixture,
            [{k: r[k] for k in PARAMS + ["short", "marks"]} for r in rows], ell, gl)


def triangle(a, n, sign):
    assert len(a) == n and all(len(x) == n for x in a)
    assert all(x == sign*y for r, s in zip(a, zip(*a)) for x, y in zip(r, s))
    return [z for j, r in enumerate(a) for z in r[:j + (sign == 1)]]


def matrix(values, n, sign):
    assert len(values) == n*(n+sign)//2
    a = [[0]*n for i in range(n)]
    it = iter(values)
    for i in range(n):
        for j in range(i + (sign == 1)):
            a[i][j] = next(it)
            a[j][i] = sign*a[i][j]
    return a


def sparse(v, default=0):
    return [[i, x-default] for i, x in enumerate(v) if x != default]


def dense(pairs, n, default=0):
    a = [default]*n
    for i, x in pairs:
        assert 0 <= i < n and x and a[i] == default
        a[i] += x
    return a


def indices(tag):
    if tag.startswith(">"):
        return [-int(tag[1:])]
    return list(map(int, tag.split(","))) if tag else []


def tag(a):
    if a and a[0] < 0:
        assert len(a) == 1 and a[0] < -4
        return ">" + str(-a[0])
    return ",".join(map(str, a))


def pack(row):
    a = [row[k] for k in PARAMS]
    b = sorted([int(k), x] for k, x in row["short"].items())
    d = sorted([indices(k), x] for k, x in row["marks"].items())
    return [a, b, d]


def unpack(r):
    a, b, d = r
    q = dict(zip(PARAMS, a, strict=True))
    q["short"] = {str(k): x for k, x in b}
    q["marks"] = {tag(k): x for k, x in d}
    return q


def encode(source):
    w, p, shares, mixture, rows, ell, gl = source
    # Combine the two triangular arrays and the profile data with the prices.
    witness = [[w[k] for k in SCALARS], [w[k] for k in VECTORS],
               triangle(w["P"], 98, 1), triangle(w["X"], 48, -1)]
    assert p["den"] == c.T and p["p"][3189:] == [0]*288
    assert p["q"] == [0]*3190 + [v for v, _ in shares]
    costs = [sparse(p["p"][:3189], c.T), [[a, sparse(b)] for a, b in shares]]
    mix = [[v, [] if j < 3 else a] for j, (a, v) in enumerate(mixture)]
    forms = [triangle(h, 13, 1) for h in ell]
    rules = [[[[x.numerator, x.denominator.bit_length()-1] for x in r]
              for r in table] for table in gl]
    return [witness, costs, mix, list(map(pack, rows)), forms, rules]


def decode(nums):
    spec, (inner, outer), mix, pieces, forms, rules = nums
    s, t, p, x = spec
    w = dict(zip(SCALARS + VECTORS, s + t, strict=True))
    w["P"] = matrix(p, 98, 1)
    w["X"] = matrix(x, 48, -1)
    prices = dict(den=c.T, p=dense(inner, 3189, c.T) + [0]*288,
                  q=[0]*3190 + [v for v, _ in outer])
    shares = [[a, dense(b, 82)] for a, b in outer]
    mixture = [[MIX[j] if j < 3 else key, v] for j, (v, key) in enumerate(mix)]
    rows = list(map(unpack, pieces))
    ell = [matrix(a, 13, 1) for a in forms]
    assert len(ell) == len(FORMS)
    gl = [[[Q(a, 1 << b) for a, b in r] for r in table] for table in rules]
    assert [len(t) for t in gl] == list(RULES)
    assert all(c.rounded_binary64(x) == x for t in gl for r in t for x in r)
    return w, prices, shares, mixture, rows, ell, gl


def string(nums):
    def check(t):
        if type(t) is list:
            for u in t:
                check(u)
        else:
            assert type(t) is int
    check(nums)
    # One numerical block per line, LF on every platform.
    return ("[\n" + ",\n".join(json.dumps(v, separators=(",", ":"))
                              for v in nums) + "\n]\n").encode("ascii")


def unpack_file(filename=OUT):
    b = filename.read_bytes()
    nums = json.loads(b)
    src = decode(nums)
    assert string(encode(src)) == b
    return src


def main(path, save):
    src = select(path)
    nums = encode(src)
    assert decode(nums) == src
    b = string(nums)
    if save:
        with save.open("xb") as f:
            f.write(b)
    assert unpack_file(save or OUT) == src
    print("Verified six integer blocks against the original numerical parameters")
    print("Reversible encoding", len(b), "bytes SHA-256", c.sha(b))
    bad = json.loads(b)
    bad[0][2].pop()
    try:
        decode(bad)
    except AssertionError:
        print("Truncated triangle rejected")
    else:
        raise AssertionError("short triangle accepted")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("zip", type=Path)
    cli.add_argument("--save", type=Path, help="write to a new path instead of comparing")
    a = cli.parse_args()
    main(a.zip, a.save)
