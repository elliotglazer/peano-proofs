"""Read a PG156 release root and the verification ZIP as data, using only the standard library."""
from fractions import Fraction as Q
from hashlib import sha256
from math import ceil, floor
from pathlib import Path
import json
import re
import sys
import zipfile

if not __debug__ or len(sys.argv) != 3:
    raise SystemExit("Use CPython with assertions and two arguments, the checkout and the ZIP")

pub, bundle = map(Path, sys.argv[1:])
pg = pub / "research/prime-gaps-156"
data = pg / "data"
T = 10**18


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def manifest(raw, count):
    items = raw.decode().splitlines()
    assert all(re.fullmatch("[a-f0-9]{64}  [^ ]+", s) for s in items)
    table = {s[66:]: s[:64] for s in items}
    assert len(items) == len(table) == count
    return table


def binary(text):
    # Every nonzero scalar in these files is normal. round on a Fraction breaks ties to even.
    x = Q(text)
    if not x:
        return x
    e = abs(x.numerator).bit_length() - x.denominator.bit_length()
    if abs(x) < Q(2)**e:
        e -= 1
    assert -1022 <= e <= 1023
    mesh = Q(2)**(e-52)
    y = mesh * round(x/mesh)
    assert abs(y) < 2**1024
    return y


pin = pg / "SHA256SUMS"
assert digest(pin) == "3f7578e8a732c68eb8c9635088a89b9a7cdef21dc3c0587967956a96dd25e0ab"
assert all(digest(pub/f) == v for f, v in manifest(pin.read_bytes(), 55).items())
for suffix in ["tex", "pdf"]:
    file = "prime-gaps-156-pa." + suffix
    assert (pub/"releases/pg156-v1.0.0"/file).read_bytes() == (pg/file).read_bytes()
r = json.loads((data/"receipt.json").read_bytes())
n = json.loads((data/"numbers.json").read_bytes())
assert digest(bundle) == r["archive"]
assert digest(data/"paired256.txt") == r["paired_sha256"]
lib, *rows = (data/"paired256.txt").read_text().splitlines()
assert lib == r["generated_sha256"]["main/cert156/dual/libdual34v2.dylib"]
assert len(rows) == 512 and r["frequencies"] == 256

with zipfile.ZipFile(bundle) as z:
    def read(name):
        return z.read("verify156/" + name)

    raw = read("SHA256SUMS")
    assert sha256(raw).hexdigest() == r["SHA256SUMS"]
    table = manifest(raw, 612)
    names = [v.filename for v in z.infolist() if not v.is_dir()]
    assert len(names) == 613 and set(names) == {"verify156/"+name for name in [*table, "SHA256SUMS"]}
    assert all(sha256(read(name)).hexdigest() == v for name, v in table.items())
    src = "edge/cert34/ball34.cpp"
    changed = re.sub(rb"(?<=\d)L\b", b"LL", re.sub(rb"\blong\b", b"long long", read(src)))
    assert r["source_changes"] == {src: {"original": table[src], "live": sha256(changed).hexdigest()}}
    inputs = {}
    for name, v in r["inputs"].items():
        path = "main/full/" + name + ".json"
        assert table[path] == v
        inputs[name] = json.loads(read(path))
    print("Release 55, ZIP 613, internal pins 612, input digests 6, recorded width change matched")

    # Identify the parameters used in the fixed numerical comparison.
    (dims, vectors, P, S), (inner, shares), mix, labels, forms, rules = n
    w = inputs["witness"]
    keys = "k matrix_den root_den s0_over_1e7 step_over_1e7 nc nF nU".split()
    assert dims == [w[k] for k in keys]
    keys = "shift_over_1e12 sqrt_over_1e15 tops_over_1000 exponents tuples c f u".split()
    assert vectors == [w[k] for k in keys]

    def triangle(a, packed, size, skew=False):
        assert len(a) == size and all(len(row) == size for row in a)
        sign = -1 if skew else 1
        assert all(x == sign*a[j][i] for i, row in enumerate(a) for j, x in enumerate(row))
        assert packed == [x for i, row in enumerate(a) for x in row[:i+1-skew]]

    triangle(w["P"], P, 98)
    triangle(w["X"], S, 48, True)
    p = [T]*3189 + [0]*288
    for i, excess in inner:
        p[i] += excess
    q = [0]*3190 + [a for a, weights in shares]
    assert q == sorted(q) and len(q) == len(p) == 3477 and min(p) >= 0
    assert inputs["prices"] == dict(den=T, p=p, q=q)
    assert inputs["shares"] == [[v, [dict(s).get(i, 0) for i in range(82)]] for v, s in shares]
    tags = ["small", "r2199", "r2760"]
    assert inputs["mixture"] == [[tags[i] if i < 3 else key, v] for i, (v, key) in enumerate(mix)]

    def mark(tt):
        return ">" + str(-tt[0]) if tt and tt[0] < 0 else ",".join(map(str, tt))

    assert inputs["labels"]["scale"] == inputs["smaller"]["scale"] == 10**12
    parts = inputs["labels"]["rows"][:3] + inputs["smaller"]["rows"]
    for (params, short, marks), v in zip(labels, parts, strict=True):
        assert params == [v[k] for k in "a z r step cost_1e4 extra".split()]
        assert {str(x): y for x, y in short} == v["short"]
        assert {mark(x): y for x, y in marks} == v["marks"]
    for key, packed in zip(["real-m", "real-n", "real-j", "virt-F", "virt-U"], forms, strict=True):
        lines = read("radical/mask34/tight/ell-" + key + ".txt").splitlines()
        triangle([list(map(int, line.split())) for line in lines], packed, 13)
    for order, rule in zip([24, 28], rules, strict=True):
        lines = read(f"probes/cert34/gl{order}.txt").decode().splitlines()
        gl = [[binary(v) for v in line.split()] for line in lines]
        assert len(gl) == order and gl == [[Q(a, 2**b) for a, b in row] for row in rule]
    print("Witness, prices and shares, mixture, corrected rows, forms and Gauss rules matched")
    for j, key in enumerate(["low", "high"]):
        changes = []
        for i in range(256):
            old = read(f"recorded/result{key}/h{i}.txt").decode().split()
            fresh = rows[2*i+j].split()
            assert old[0] == fresh[0] and binary(old[1]) == binary(fresh[1])
            changes += [abs(binary(old[k])-binary(fresh[k])) for k in range(2, 6+3*j)]
        diff = r["compared_scalars"][key + "_errors"]
        assert sum(x != 0 for x in changes) == diff["number_changed"]
        assert max(changes) == Q(diff["largest_change"])
        print(key, "centers identical, changed errors and maximum", diff["number_changed"], max(changes))


# Use every signed center and every radius, with the outer multiplicity applied once.
def aggregate(lines):
    out = [0]*13
    for j in range(256):
        a, b = [line.split() for line in lines[2*j:2*j+2]]
        assert len(a) == 7 and len(b) == 12 and int(a[0]) == int(b[0]) == 2*j
        assert int(b[10]) == 7-2*(j >= 30)-2*(j >= 72) and b[11] == lib
        row = [binary(x) for x in ([a[1], b[1]] + a[2:6] + b[2:9])]
        assert min(row[2:]) >= 0
        for i, x in enumerate(row):
            out[i] += (1 + (j > 0))*x
    return out


low, high, *errors = aggregate(rows)
for x in [low, high, sum(errors)]:
    print("Exact dyadic", x.numerator, f"times 2^({1-x.denominator.bit_length()})")
allowance = Q(11, 10)*sum(errors) + Q(511, 10**12)
signed = [ceil(T*x) for x in [low, high, allowance]]
assert signed == [-45038951833186840, -759231783144, 16087628109819]
print("Signed ceilings", *signed)
broken = rows.copy()
broken[1] = broken[1].replace(broken[1].split()[2], "-0.3")
for wrong in [broken, rows[2:4]+rows[:2]+rows[4:]]:
    try:
        aggregate(wrong)
    except AssertionError:
        continue
    raise ValueError("Mutation escaped")
print("Negative high radius and transposed pairs rejected")

shell = [list(map(int, r.split())) for r in (data/"shells.tsv").read_text().splitlines()]
assert len(shell) == 3477 and all(len(a) == 8 and all(x <= y for x, y in zip(a[::2], a[1::2])) for a in shell)


def integral(column, weights):
    return Q(sum(v[column]*u for v, u in zip(shell, weights, strict=True)), 10**25)


ones = [T]*3477
norm = ceil(integral(1, ones))
base = floor(integral(2, ones))-ceil(integral(5, q))-ceil(integral(7, p))
assert [norm, base] == [999999664309128360, 955507995706169844]
print("Norm upper and base lower", norm, base)
Y = Q(".2866")
h = Y/3477
X = 3189*h
d = [0]*3477
for b, (v, sparse) in enumerate(shares, 3191):
    rho = Q(T, v) - (Q(T, q[b]) if b < 3477 else 0)
    weights = dict(sparse)
    assert len(weights) == len(sparse) and min(weights.values()) >= 0 and min(weights[80], weights[81]) > 0
    for left, right, delta in [(6492, 6520, Q(".0618")), (6520, 6566, Q(".1088"))]:
        add = ceil(T*rho*delta*sum(weights.values())/weights[81])
        for j in range(max(1, left+1-b), min(3189, right-b)+1):
            d[j-1] += add
raw = ceil(integral(7, d))
op = ceil(max(34*(X-i*h)*v for i, v in enumerate(d)))
assert [raw, op] == [133000692806734, 12167617920776337]
print("Correction inputs", raw, op)
m, u, f, a, b = [Q(x, 10**11) for x in r["masks_units_1e-11"]]
M = w["P"]
assert w["exponents"][0] == 0 and w["matrix_den"] == 10**14
assert all(M[i][j] == 0 for i in range(96) if i not in [0, 48] for j in [96, 97])
R = [[M[96+i][96+j]+M[48*i][96+j]+M[48*j][96+i] for j in range(2)] for i in range(2)]
ordinary = ceil(T*(m*sum(R[0])-u*R[0][1]+f*sum(R[1]))/10**14)
assert ordinary == 302887000899400


def covers(t, x, y):
    return t >= x+y and (t-x-y)**2 >= 4*x*y


prime = 19679649802718
correction = 135521313791279
v = Q("1.216")*m + Q("1.466")*u + Q("1.05")*f
for decrease in [0, 1]:
    t = (Q(prime-decrease, T)-v)/2
    assert t >= 0 and covers(t*t, 34*Y*m*a, 34*X*u*b) == (decrease == 0)
    assert covers(Q(correction-decrease, T), Q(raw, T), u*op/T) == (decrease == 0)
print("Loss ceilings", prime, ordinary, correction)
print("Both one-unit reductions in the radical tests rejected")

# The tail estimate and all enclosure claims here are inputs from PG.
D = norm + sum(signed) + 922858*10**6
margin = base - D - prime - ordinary - correction
assert [D, margin] == [954976963730268195, 72944011408252]
print("Cost upper, margin lower and lower after mesh loss", D, margin, margin-10**13)
separate = sum(ceil(T*x) for x in errors)
strong = ceil(Q(101, 100)*separate + 511*10**3)
check = norm + sum(signed[:2]) + strong + (679091+1+221377+22391)*10**6
assert check <= D and margin-10**13 > T//20000
print("Separate radius ceilings summed, Appendix L cost for errors, coarser tail comparison", separate, strong, check)
