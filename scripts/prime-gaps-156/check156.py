"""Arithmetic checks for the 156 comparison, using Python's standard library.

Read only data from the original ZIP. The inputs include enclosures. No code
from the ZIP is imported, extracted, or run. This does not validate the
analytic error bounds or the programs which obtained the enclosures.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import ceil, floor, factorial
from pathlib import Path
import zipfile

if not __debug__:
    raise RuntimeError("Assertions are required. Run without -O.")
HERE = Path(__file__).resolve().parent
DATA = HERE.parent.parent/"research"/"prime-gaps-156"/"data" if HERE.parent.name == "scripts" else HERE
ARCHIVE = "356e3b1e6a5bc5b8177694fff1e8a786735658d92a7b67b98186470122a3fbcc"
SHELLS = "986ec143b8887d6aa98cb586344542846e76c72a74a198dc057de84455ea730b"
WITNESS = "f043e15da6cb9f314ec4ab90e8c0162b3742f638a7aeb73b16ea3df362f651b3"
PRICES = "5c52055a84e144646131d9181d157153042dd9eb5c7e18c3b3714484a36a833b"
T = 10**18
Y = Q(1433, 5000)
H = Y / 3477
X = 3189 * H
SHIFTS = (0, 2, 6, 8, 12, 18, 20, 26, 30, 32, 36, 42, 48, 50, 56, 62, 68,
          72, 78, 86, 90, 96, 98, 102, 110, 116, 120, 128, 132, 138, 140,
          146, 152, 156)
# Liu, version 6, Definition 2.5. All entries in millionths.
S = (
    400074, 400406, 400734, 401062, 401394, 401722, 402054, 402382, 402714,
    403042, 403370, 403702, 404030, 404362, 404690, 405022, 405350, 405691,
    406052, 406408, 406768, 407124, 407484, 407840, 408196, 408556, 408912,
    409272, 409628, 409989, 410344, 410700, 411061, 411417, 411777, 412133,
    412493, 412849, 413205, 413565, 413921, 414281, 414637, 414997, 415353,
    415709, 416069, 416425, 416786, 417142, 417502, 417858, 418214, 418574,
    418930, 419290, 419646, 420006, 420362, 420718, 421078, 421434, 421794,
    422150, 422511, 422867, 423222, 423583, 423939, 424299, 424655, 425015,
    425371, 425727, 426087, 426443, 426803, 427159, 427519, 427875, 428231,
)
C = (532888, 534040, 535192, 537470, 541220)


def sha(b):
    return sha256(b).hexdigest()


def shifts():
    assert len(set(SHIFTS)) == 34 and min(SHIFTS) == 0 and max(SHIFTS) == 156
    omitted = iter((1,1,4,3,5,1,7,9,11,5,7))
    for p in range(2, 35):
        if all(p % j for j in range(2, p)):
            assert next(omitted) in set(range(p)).difference(x % p for x in SHIFTS)
    assert Q('.2628609') < X < Q('.26292') < 3190 * H
    assert 6379 * H < Q('.525858') < 6380 * H
    assert 2 * (Y + Q('.213') + Q('.00001')) == Q('.99922')


def rows_of_levels():
    """Find the extrema over all 87 parameter boxes by monotonicity."""
    assert len(S) == 81 and all(a < b for a, b in zip(S, S[1:]))
    assert [floor(Q(x, 10**6) / H) for x in C] == [6464, 6478, 6492, 6520, 6566]
    levels = [525858] + [ceil((6380 + j) * H * 10**6) for j in range(81)] + list(C)
    mus = ([Q(199997, 2)] + [Q(3 * a - 10**6, 2) for a in S]
           + [140000, 135000, 135000, 100000, 70000])
    margins = []
    for j, (level, mu) in enumerate(zip(levels, mus, strict=True)):
        d = 2 * level - 10**6 + 10
        t = level + 2
        assert d <= 146058 and (d - 2) - (2 * t - 10**6) == 4
        a = 10**6 - d - Q(3, 2) * t - mu
        if 74 <= j <= 84:
            s = min(d, max(0, Q(2 * mu - d, 3)))
            assert level > 500000
            margins.append((a + Q(s, 8), Q(2000000 - 3*d - 2*t - 2*mu, 4)))
        else:
            margins.append((a, 10**6 - 3*d - t - 2*mu))
    limits = [(0, 1, Q(118971, 2), 118965), (1, 74, Q(1107, 2), 1101),
              (74, 82, Q(4157, 2), Q(455425, 4)), (82, 85, Q(1583, 12), Q(224215, 2)),
              (85, 87, 18842, 37678)]
    for a, b, x, y in limits:
        assert tuple(map(min, zip(*margins[a:b]))) == (x, y)
    bounds = [8599276 - 16*t - 47*min(3474, (8599275 - 16*t)//47)
              for t in levels[1:82]]
    assert min(bounds) == 1 and bounds[17] == bounds[78] == 1
    print("34 admissible shifts and 87 three-factor parameter boxes passed")


def check_positive(a):
    """Symmetric Bareiss elimination from the bottom right."""
    n = len(a)
    assert all(len(r) == n for r in a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(i))
    m = [r[:] for r in a]
    prev = 1
    for k in range(n-1, -1, -1):
        v = m[k][k]
        assert v > 0, ("nonpositive trailing principal minor", k)
        for i in range(k):
            for j in range(i+1):
                z, r = divmod(v*m[i][j] - m[k][i]*m[k][j], prev)
                assert r == 0
                m[i][j] = z
        prev = v
    return sha(str(prev).encode("ascii"))


def profiles(w):
    """Independent common-denominator expansion and 512-panel integral test."""
    assert [w[k] for k in ("s0_over_1e7", "step_over_1e7", "nc", "nF", "nU",
                            "root_den")] == [599995, 21581, 13, 105, 94, 10**15]
    assert 599995 + 105*21581 == 2866000
    assert 599995 + 94*21581 == 2628609
    assert len(w["shift_over_1e12"]) == 7 and len(w["sqrt_over_1e15"]) == 6
    assert len(w["f"]) == 106*13 and len(w["u"]) == 95*13
    def mul(a, b):
        out = [Q(0)]*(len(a)+len(b)-1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                out[i+j] += u*v
        return out
    def add(*args):
        out = [Q(0)]*max(map(len, args))
        for a in args:
            for i, u in enumerate(a):
                out[i] += u
        return out
    def scale(a, c):
        return [z*c for z in a]
    def diff(a):
        return [i*z for i, z in enumerate(a) if i]
    def value(a, x):
        y = 0
        for c in a[::-1]:
            y = y*x+c
        return y
    q = Q(1, 100)
    plus, minus = [q, 1], [-q, 1]
    powers = [mul(mul(u, v), w0) for u, v, w0 in (
        (plus, plus, plus), (plus, plus, minus),
        (plus, minus, minus), (minus, minus, minus))]
    pp, pm, mp, mm = powers
    polys = [pp, pm, scale(add(scale(mp, 3), scale(pp, -1)), Q(1, 2)),
             scale(add(scale(mm, 5), scale(pm, -3)), Q(1, 2))]
    fast, slow = [1, 164/Y], [1, Q(".1")/Y]
    common = mul(mul(fast, slow), pp)
    top = add(scale(slow, Q(".982")), scale(fast, Q(".018")))
    assert min(common) > 0
    cg, bg = Q("23.680632001327476"), Q("12.950966720631120")
    assert cg**2 < 561 and cg**2 * Q("1.4")**2 < 1100
    pts = [Y * Q(j, 512)**2 for j in range(513)]
    bounds = []
    for i in range(13):
        cs = [Q(z, 10**15) for z in w["c"][4*i:4*i+4]]
        assert sum(map(abs, cs)) <= Q("1.4")
        poly = mul(top, add(*(scale(a, t) for a, t in zip(polys, cs))))
        test = add(mul(poly, diff(common)), scale(mul(diff(poly), common), -1))
        assert min(poly) > 0 and min(test) > 0
        assert 2*(cg*poly[0]/common[0])**2 <= Q("1436.351565727")
        total = 0
        for x, y in zip(pts, pts[1:]):
            z = bg*x
            total += ceil(10**12*561*(y-x)*(value(poly, x)/value(common, x))**2
                          / (1+z+z*z/2))
        bounds.append(total)
    assert max(bounds) == 1062003452704
    def exp_bounds(x):
        assert 0 < x <= 66
        n = 191
        a = sum(x**j/factorial(j) for j in range(n+1))
        return a, a + x**(n+1)/factorial(n+1)/(1-x/(n+2))
    period = Q("1.024")
    a = 1100*Q("1.08")**33/(exp_bounds(64*period)[0]-1)
    b = (2*exp_bounds(64*Y)[1]/period*Q(2047, 32)
         * (1437*period/(Q("6.28")*2047))**33)
    assert a+b < Q("1.01e-21")
    print("13 profiles, 6656 upper sums and the unmarked Fourier error passed")


def matrices(w):
    profiles(w)
    p, x, scale = w["P"], w["X"], w["matrix_den"]
    e, probes = w["exponents"], w["tuples"]
    tops = w["tops_over_1000"]
    assert scale == 10**14 and w["k"] == 34
    assert len(e) == len(probes) == len(x) == 48 and len(p) == 98
    assert probes[0] == [] and e[0] == 0 and min(e) >= 0
    assert tops == [15, 29, 45, 63, 87, 113, 148]
    assert all(len(t) <= 5 and all(0 <= j < 7 for j in t) for t in probes)
    assert max(sum(tops[j] for j in t) for t in probes) == 213
    assert all(len(r) == 48 for r in x) and all(len(r) == 98 for r in p)
    assert all(x[i][j] == -x[j][i] for i in range(48) for j in range(48))
    assert all(p[i][96:] == [0, 0] for i in range(96) if i % 48)
    assert [len(w[a]) for a in ("c", "f", "u")] == [52, 1378, 1235]
    assert w["sqrt_over_1e15"][0] == 10**15 and min(w["sqrt_over_1e15"]) > 0
    # K on unscaled integer coordinates. All four distinguished exponents are zero.
    u = [int(i == 0) - int(i == 96) for i in range(98)]
    v = [int(i == 48) - int(i == 97) for i in range(98)]
    def skew_block(i, j):
        if j < i:
            i, j = j, i
        return x[i][j-48] if i < 48 <= j < 96 else 0
    second = [[p[i][j] - scale*(u[i]*u[j] - v[i]*v[j]) - skew_block(i, j)
               for j in range(98)] for i in range(98)]
    for name, a in (("P", p), ("P-K", second)):
        print(name, "98 positive trailing minors, integer determinant SHA256", check_positive(a))
    def block(i, j):
        return p[i+96][j+96] + p[i*48][j+96] + p[i+96][j*48]
    z = block(0, 1)
    weights = (block(0, 0)+z, -z, block(1, 1)+z)
    assert weights == (4741397767397687, 6392829712585109, 4867273075863209)
    return tuple(Q(x, scale) for x in weights)


def prices(tab, shares, mixture):
    p, q = tab["p"], tab["q"]
    assert len(p) == len(q) == 3477 and tab["den"] == T
    assert 0 <= min(p+q) and max(p+q) <= 500*T
    assert q == sorted(q) == [0]*3190 + [a for a, _ in shares]
    assert q[3190] and p[3189:] == [0]*288
    assert len(mixture) == 338 and all(w >= 0 for _, w in mixture)
    mass = sum(w for _, w in mixture)
    # The last term of the probability distribution has mass 1/125.
    prime = [(Q(124*w, 125*mass), Q(y, 10000))
             for (_, w), y in zip(mixture[:3], (999, 2199, 2760))]
    prime.append((Q(1, 125), Q(699, 10000)))
    total = sum(t*y for t, y in prime)
    end = sum(t*y*(1-y) for t, y in prime) / total**2
    assert end <= Q("2.70018")
    c = [Q(a, 10000) for a in (4292, 5860, 7354, 10400, 13395)]
    old = c[:3] + [Q('.9782'), Q('1.2307')]
    beta = [Q(a-400000, 10**6) for a in S]
    omega = [Q(3300*625, 720) * (v**4-u**4) for u, v in zip([0]+beta, beta)]
    def outer(t):
        if t <= Q('.0264'):
            return t*t*(1230-1100*t)
        return t*t*Q('1200.96')*Q(628, 617)*(Q('.1472')/(Q('.2')-2*t))**2
    ds = list(map(outer, beta))
    limits = [6464, 6478, 6492, 6520, 6566]
    corrected = [0]*3189
    need = [T]*3189
    # Work at a finer mesh than the price generator. A lower bound for
    # each v_k gives an upper bound for c_i, hence for c_i/(1+c_i*w_*/d).
    precision = 10**80
    for b, (a, weights) in enumerate(shares, 3191):
        assert len(weights) == 82 and min(weights) >= 0 and min(weights[-2:]) > 0
        rho = Q(T, a) - (Q(T, q[b]) if b < len(q) else 0)
        assert rho >= 0
        if not rho:
            continue
        w = [Q(t, sum(weights)) for t in weights]
        v = [floor(precision * u / t) for u, t in zip(w, ds)]
        assert v[-1] > 0
        annulus = [Q(ceil(precision**2 * u / sum(v[i:])), precision)
                   for i, u in enumerate(omega)]
        cost = [Q(0)]
        accum = Q(0)
        for z in annulus:
            accum += z
            cost.append(1 / (1/accum + w[-1]/c[0]))
        cost.extend(d/w[-1] for d in old + [Q("2.70018")])
        charges = [ceil(T*rho*d) for d in cost]
        extra = [ceil(T*rho*(c[i]-old[i])/w[-1]) for i in (3, 4)]
        for ell in range(max(1, 6380-b), 3190):
            j = ell + b
            r = j - 6379 if j <= 6460 else 82 + sum(j > v for v in limits)
            need[ell-1] += charges[r]
            if r in (85, 86):
                corrected[ell-1] += extra[r-85]
    assert all(price >= bound for price, bound in zip(p, need))
    assert all(sum(Q(t)**j/factorial(j) for j in range(21)) > b
               for t, b in (("3.527", 34), (".694", 2)))
    assert 34 * Y * Q("3.527") / 33 <= Q("1.05")
    assert max(34*(Y-i*H)*v/T for i, v in enumerate(q)) <= Q("1.216")
    assert max(Q(".694")*(34*X - 32*max(i*H, Q(".2133")))
               + 34*(X-i*H)*(Q(v, T)-1) for i, v in enumerate(p[:3189])) <= Q("1.466")
    op = max(34*(X-j*H)*v/T for j, v in enumerate(corrected))
    assert ceil(T*op) == 12167617920776337
    print("287 price prefixes, 3189 inner inequalities and the two row corrections passed")
    return corrected


def unmarked(text, tab, det, corrected):
    data = [list(map(int, s.split())) for s in text.splitlines()]
    assert len(data) == 3477 and all(len(u) == 8 for u in data)
    raw = "".join(" ".join(map(str, u)) + " \n" for u in data).encode("ascii")
    assert sha(raw) == SHELLS == det["shells_sha256"]
    assert all(all(a <= b for a, b in zip(u[::2], u[1::2])) for u in data)
    assert min(u[7] for u in data) >= 0
    up = Q(sum(u[7]*v for u, v in zip(data, corrected)), 10**25*T)
    assert ceil(T*up) == 133000692806734
    for j, name in enumerate(("norm", "cross", "qcost", "pinv_cost")):
        w = ([T]*3477, [T]*3477, tab['q'], tab['p'])[j]
        endpoints = [Q(sum(row[2*j+side]*v for row, v in zip(data, w)), 10**25)
                     for side in range(2)]
        assert [floor(endpoints[0]), ceil(endpoints[1])] == det["intervals"][name]
    print("3477 shells, 4 pairs of integrated bounds and the full correction sum passed")


def rounded_binary64(s):
    """Nearest normal binary64, ties to even, returned as an exact ratio."""
    x = Q(s)
    if not x:
        return x
    a, b = abs(x.numerator), x.denominator
    e = a.bit_length() - b.bit_length()
    if (a << max(-e, 0)) < (b << max(e, 0)):
        e -= 1
    assert -1022 <= e < 1023
    m, n = a << max(52-e, 0), b << max(e-52, 0)
    q, r = divmod(m, n)
    if 2*r > n or (2*r == n and q % 2):
        q += 1
    assert 2**52 <= q <= 2**53
    return (1 if x > 0 else -1)*q*Q(2)**(e-52)


def two_roots(a, b, cap):
    """Decide sqrt(a)+sqrt(b) <= cap without evaluating either radical."""
    assert a >= 0 and b >= 0
    v = cap**2 - a - b
    return cap >= 0 and v >= 0 and v**2 >= 4*a*b


def loss_bounds(masks, coeffs):
    assert masks == [273207, 97232, 228444, 110175, 8331]
    m, n, j, s, t = (Q(v, 10**11) for v in masks)
    a, b = 34*Y*m*s, 34*X*n*t
    lin = Q("1.216")*m + Q("1.466")*n + Q("1.05")*j
    prime = 19679649802718
    assert two_roots(a, b, (Q(prime, T)-lin)/2)
    assert not two_roots(a, b, (Q(prime-1, T)-lin)/2)
    ordinary = ceil(T*sum(x*y for x, y in zip((m, n, j), coeffs)))
    assert ordinary == 302887000899400
    raw, deleted = Q(133000692806734, T), Q(12167617920776337, T)*n
    extra = 135521313791279
    def test(cap):
        z = Q(cap, T) - raw - deleted
        return z >= 0 and z**2 >= 4*raw*deleted
    assert test(extra) and not test(extra-1)
    print("Upper losses in units of 1e-18", prime, ordinary, extra)
    return prime, ordinary, extra


def displacements(rows, nu, lib):
    cols = [[Q(0) for _ in range(k)] for k in (5, 8)]
    for h in range(nu):
        for i, label in enumerate(("low", "high")):
            s = rows(label, h)
            assert len(s) == (12 if i else 7) and int(s[0]) == 2*h
            if i:
                assert s[-1] == lib and int(s[-2]) == (7 if h < 30 else 5 if h < 72 else 3)
            assert int(s[len(cols[i])+1]) >= 0
            for j in range(len(cols[i])):
                q = rounded_binary64(s[j+1])
                assert not j or q >= 0
                cols[i][j] += (1 if h == 0 else 2) * q
    err = Q("1.00001")*sum(sum(c[1:]) for c in cols) + Q("1e-10")
    return cols, err


def conclude(read, nu, det, losses, fresh=None):
    ref = json.loads(read("recorded/combined%d.json" % nu))
    b = det["intervals"]
    assert det['den'] == ref['den'] == T
    norm = b["norm"][1]
    base = b["cross"][0] - b["qcost"][1] - b["pinv_cost"][1]
    assert base == 955507995706169844 == det["prime_lower_by_components"]
    assert norm == 999999664309128360
    tail = [x.split() for x in read("recorded/short.log").decode().splitlines()
            if x.startswith(str(nu)+" ")]
    assert len(tail) == 1 and int(tail[0][2]) == {192: 4166011, 256: 730581}[nu]
    remainder = int(tail[0][2]) * 10**6
    if fresh is None:
        lib = read("recorded/dual-build.sha256").decode().strip()
        def rows(label, h):
            return read("recorded/result%s/h%d.txt" % (label, h)).decode().split()
    else:
        lines = fresh.read_text(encoding="ascii").splitlines()
        lib = lines[0]
        assert len(lines) >= 1 + 2*nu and len(lib) == 64 and int(lib, 16) > 0
        def rows(label, h):
            return lines[1+2*h+(label == 'high')].split()
    (l, r), err = displacements(rows, nu, lib)
    d0 = norm + ceil(T*(l[0]+r[0]+err)) + remainder
    prime, ordinary, alt = losses
    gap = base - prime - alt - d0 - ordinary
    if nu == 192:
        assert [ceil(10**19*u) for u in (l[0], r[0], err)] == [
            -450389518329482132, -7592317831449, 143941485867719]
        separate = sum(ceil(10*T*u) for u in (l[0], r[0], err))
        paper = norm + (separate+9)//10 + remainder
        assert d0 == paper == 954978513403983774
        assert base - prime - alt - paper - ordinary == 71394337692673
        print("Separate rounding as in the paper", paper, "excess", 71394337692673)
    assert d0 == ref["D0_upper"] and err > 0
    assert ceil(T*err) == ref["error_with_slack_upper"]
    for name, v in (("low", l), ("high", r)):
        assert ceil(T*v[0]) == ref[name+"_center_upper"]
        assert [ceil(T*u) for u in v[1:]] == ref[name+"_error_upper"]
    print("fresh" if fresh else "recorded", nu, "D0 upper", d0, "excess lower", gap)
    assert gap >= {192: 71394337692673, 256: 74599018353536}[nu]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("zip", type=Path, help="original prime-gaps-156-verification.zip")
    ap.add_argument("--shells", type=Path, default=DATA/"shells.tsv",
                    help="eight integer endpoints per line, also accepts ext48.balls")
    ap.add_argument("--fresh", type=Path, help="additional paired signed rows")
    a = ap.parse_args()
    assert sha(a.zip.read_bytes()) == ARCHIVE
    assert rounded_binary64("0.1") == Q(3602879701896397, 2**55)
    assert rounded_binary64(str(2**53+1)) == 2**53
    assert rounded_binary64(str(-2**53-3)) == -2**53-4
    shifts()
    rows_of_levels()
    with zipfile.ZipFile(a.zip) as z:
        def read(path):
            return z.read("verify156/"+path)
        def main_data(path):
            return read("main/full/"+path+".json")
        assert sha(main_data("witness")) == sha(read("recorded/witness.json")) == WITNESS
        assert sha(main_data("prices")) == PRICES
        det = json.loads(read("recorded/certified.json"))
        assert det["prices_sha256"] == PRICES and det["witness_sha256"] == WITNESS
        coeffs = matrices(json.loads(main_data("witness")))
        tab = json.loads(main_data("prices"))
        d = prices(tab, json.loads(main_data("shares")), json.loads(main_data("mixture")))
        unmarked(a.shells.read_text(encoding="ascii"), tab, det, d)
        report = read("recorded/mask-report.log").decode().split()
        assert report[:3] == ["MASK", "upper", "*1e11"]
        losses = loss_bounds(list(map(int, report[3:])), coeffs)
        for nu in (192, 256):
            conclude(read, nu, det, losses)
            if a.fresh and len(a.fresh.read_text(encoding="ascii").splitlines()) >= 2*nu+1:
                conclude(read, nu, det, losses, a.fresh)
        if a.fresh:
            assert len(a.fresh.read_text(encoding="ascii").splitlines()) in (385, 513)
    print("Arithmetic checks passed, conditional on the input enclosures.")


if __name__ == "__main__":
    main()
