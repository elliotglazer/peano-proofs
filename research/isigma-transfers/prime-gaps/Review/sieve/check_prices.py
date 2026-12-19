"""Exact enclosures for the shell and prefix interface in PG 14.7.
Usage: python -B check_prices.py path/to/numbers.json
The public numerical file is read as data. No project programs are imported.
"""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys


def require(flag, why):
    if not flag:
        raise ArithmeticError(why)


def down(y):
    return y.numerator // y.denominator


def up(y):
    return -down(-y)


def unpack(entries, length, start):
    values = [start] * length
    for i, z in entries:
        require(0 <= i < length and z > 0 and values[i] == start, 'sparse entry')
        values[i] += z
    return values


def shells():
    width = F(2866, 3477 * 10000)
    require(3189 * width > F(2628609, 10**7), 'inner endpoint clipped')
    require(6379 * width < F(525858, 10**6), 'free endpoint')
    ceilings = [up((6379 + i) * width * 10**6) for i in range(1, 82)]
    require(ceilings[-1] == 532481 < 532888, 'S to C1')
    cs = [6464, 6478, 6492, 6520, 6566]
    levels = [532888, 534040, 535192, 537470, 541220]
    margins = [3477 * p - 286600 * e for p, e in zip(levels, cs)]
    require(min(margins) >= 0, 'C endpoint')
    require((6566 - 3477) * width > F(23698, 100000), 'end support')
    print('C margins in units of 1/(3477*10^6)', margins)
    a = [4*T - 1700000 - min(3474, (8599275 - 16*T)//47) for T in ceilings]
    require(400074 == a[0] and a[-1] == 428231, 'S endpoints')
    require(all(t < s for t, s in zip(a, a[1:])), 'S ordering')
    beta = [F(t - 400000, 10**6) for t in a]
    inc = [F(3300*625, 720) * (t**4 - s**4) for t, s in zip(beta, [0] + beta)]
    ds = []
    for t in beta:
        if t <= F(264, 10000):
            ds.append(t**2 * (1230 - 1100*t))
        else:
            ds.append(t**2 * F(120096, 100) * F(628, 617) *
                      (F(1472, 10000) / (F(1, 5) - 2*t))**2)
    return width, cs, inc, ds


def support(mix):
    require(len(mix) == 338 and all(w > 0 for w, _ in mix), 'mixture coefficients')
    total = sum(w for w, _ in mix)
    require(total == 999999999998, 'mixture denominator')
    cutoffs = []
    for _, group in mix[3:]:
        require(1 <= len(group) <= 4 and min(group) >= 20, 'selected bins')
        high = sum(g + 1 for g in group)
        t = min(999, 2760 - 25*high)
        require(0 < t < 1000 and 50*high + 2*t <= 5520, 'Selberg support')
        cutoffs.append(t)
    print('nonconstant selections, minimum and maximum t', len(cutoffs), min(cutoffs), max(cutoffs))
    # The other 335 terms vanish on the prime label.
    pairs = [(F(124*w, 125*total), F(k, 10000)) for (w, _), k
             in zip(mix[:3], (999, 2199, 2760))] + [(F(1, 125), F(699, 10000))]
    mean = sum(a*b for a, b in pairs)
    second = sum(a*b*b for a, b in pairs)
    end = (mean - second) / mean**2
    require(end <= F(270018, 100000), 'end row')
    print('ceiling of actual end cost times 10^12', up(10**12 * end))


def main(numbers):
    digest = hashlib.sha256(numbers).hexdigest()
    require(digest == 'f09f383320be2371bdd764c950d1905926cebb3059d2f0e32dba736bc247178c', 'input')
    print('numbers.json', digest)
    _, (inner, outer), mix, *_ = json.loads(numbers)
    width, cs, inc, ds = shells()
    support(mix)
    scale = 10**18
    mesh = 1 << 256
    inner_price = unpack(inner, 3189, scale)
    require(len(outer) == 287, 'prefix count')
    q = [a for a, _ in outer]
    require(q == sorted(q) and q[0] > 0, 'outer monotonicity')
    require(max(q + inner_price) <= 500*scale, 'price upper bound')
    inv = [F(scale, t) for t in q] + [F(0)]
    c = [F(t, 10000) for t in (4292, 5860, 7354, 10400, 13395)]
    bump = [c[3] - F(9782, 10000), c[4] - F(12307, 10000)]
    lower = [scale * mesh] * 3189
    upper = lower.copy()
    corr = [0] * 3189
    for b, (_, raw) in enumerate(outer, 3191):
        rho = inv[b - 3191] - inv[b - 3190]
        counts = unpack(raw, 82, 0)
        require(counts[80] > 0 and counts[81] > 0, 'positive shares')
        mass = sum(counts)
        star = F(counts[-1], mass)
        # Exact suffix sums before dividing by the common mass.
        v = [F(0)] * 82
        for k in reversed(range(81)):
            v[k] = v[k+1] + counts[k] / ds[k]
        # Bound the sum c_i from below and above, then use its monotonic price.
        lo = 0
        hi = 0
        for i in range(1, 82):
            cell = mesh * mass * inc[i-1] / v[i-1]
            lo += down(cell)
            hi += up(cell)
            require(lo > 0, 'annular lower bound')
            def price(z):
                return mesh * scale * rho * c[0] * z / (mesh * c[0] + star*z)
            ell = 6379 + i - b
            if 1 <= ell <= 3189:
                lower[ell-1] += down(price(lo))
                upper[ell-1] += up(price(hi))
        # Here use the actual C costs directly, independently of the corrections.
        for j, (l, r) in enumerate(zip([6460]+cs, cs+[6666])):
            unit = scale * rho / star
            value = mesh * unit * (c[j] if j < 5 else F(270018, 100000))
            add = up(unit * bump[j-3]) if j in (3, 4) else 0
            for ell in range(max(1, l+1-b), min(3189, r-b)+1):
                lower[ell-1] += down(value)
                upper[ell-1] += up(value)
                corr[ell-1] += add

    for j in range(3189):
        require(lower[j] <= upper[j] <= mesh*(inner_price[j] + corr[j]), 'corrected price')
    print('prefixes, checked shells, nonzero corrections', len(outer), len(upper), sum(t > 0 for t in corr))
    op = max(F(34 * d, scale) * (3189-j) * width for j, d in enumerate(corr))
    require(up(scale * op) == 12167617920776337, 'correction cost')
    print('ceiling of maximal correction cost times 10^18', up(scale * op))
    # Negative test. Withhold all corrections, retaining the C4 and C5 costs.
    bad = [j+1 for j in range(3189) if mesh * inner_price[j] < lower[j]]
    require(len(bad) > 0, 'missing price corrections went undetected')
    print('negative test, proved underpriced shells without corrections', len(bad))
    print('first and last such shells', bad[0], bad[-1])


if __name__ == '__main__':
    main(Path(sys.argv[1]).read_bytes())
