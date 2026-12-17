"""Rebuild the final PG156 comparison, without the ZIP or third-party modules.

The inputs include the recorded interval enclosures. This code recomputes the
arithmetic which uses them. It does not regenerate the underlying enclosures.
"""
from fractions import Fraction as Q
from math import ceil, floor
import json

import check156 as c
import numbers156 as numbers
import cells156
import nodes156
import masks156
import bands156 as b
import coefficients156 as coeff
import sites156
import residues156
import contraction156
import radial156
import lower156

if not __debug__:
    raise ValueError("Run without -O")

T = 10**18


def saved(k):
    return json.loads((c.DATA / (k + ".json")).read_bytes())


def intervals(prices, corrected):
    # Form each of the four intervals before rounding their difference.
    text = (c.DATA / "shells.tsv").read_text(encoding="ascii")
    rows = [list(map(int, s.split())) for s in text.splitlines()]
    bounds = {}
    for i, (key, w) in enumerate([("norm", [T]*3477), ("cross", [T]*3477),
                                   ("qcost", prices["q"]), ("pinv_cost", prices["p"])]):
        def dot(column):
            return Q(sum(x*row[column] for row, x in zip(rows, w, strict=True)), 10**25)
        bounds[key] = [floor(dot(2*i)), ceil(dot(2*i+1))]
    c.unmarked(text, prices, {"shells_sha256": c.SHELLS, "intervals": bounds}, corrected)
    return bounds["cross"][0] - bounds["qcost"][1] - bounds["pinv_cost"][1], bounds["norm"][1]


def polynomial(w):
    layers = list(coeff.layers(w))
    h = saved("receipt")["generated_sha256"]
    for j, name in enumerate(coeff.NAMES):
        poly = coeff.evaluate(layers, j)
        assert h["probes/cert34/coeff" + name + ".dat"] == c.sha(coeff.packed(*poly))
        if j == 0:
            original = poly
    print("Recovered all five coefficient files from integer parameters")
    return original


def tail_bounds(w, poly):
    moments = saved("bands")
    alias = b.contribution(w, b.grid(w, 0), 0, 0, poly, moments["alias"])
    grid = b.grid(w, 34)
    two = b.contribution(w, grid, 34, 256, poly, moments["tail"])
    zero = b.contribution(w, grid, 34, 256, poly, moments["cauchy"], mode=0)
    assert (alias, two, zero) == (679091, 243767, 2055516)
    return alias+two, alias+zero


def signed(lines):
    assert len(lines) == 513 and lines[0] == saved("radial")["build"]
    # Sum the one-sided budgets first for a frequency and then by symmetry.
    # Use separate upward roundings on the two signed sums and on the budget.
    centers = [Q(0), Q(0)]
    cost = Q(0)
    for j in range(256):
        weight = 1 if j == 0 else 2
        e = Q(0)
        for high in (0, 1):
            row = lines[1+2*j+high].split()
            assert len(row) == 7+5*high and int(row[0]) == 2*j
            if high:
                assert row[-1] == lines[0] and int(row[-2]) == 7-2*(j >= 30)-2*(j >= 72)
            assert int(row[6+3*high]) >= 0
            # Check the round-trip interpretation with an independent conversion.
            values = [Q(float(v)) for v in row[1:6+3*high]]
            assert values == list(map(c.rounded_binary64, row[1:6+3*high]))
            assert min(values[1:]) >= 0
            centers[high] += weight*values[0]
            e += sum(values[1:])
        cost += weight*(Q(11, 10)*e + Q(1, 10**12))
    rounded = [ceil(T*z) for z in centers + [cost]]
    print("Low, high and error in units of 1e-18", *rounded)
    return sum(rounded)


def verify():
    w, prices, shares, mix, rows, ell, gl = numbers.unpack_file()
    print("Six integer blocks recovered, dimensions and canonical encoding passed")
    c.shifts()
    c.rows_of_levels()
    coefficients = c.matrices(w)
    cells156.evaluate(rows, cells156.cost_function(mix))
    corr = c.prices(prices, shares, mix)
    base, norm = intervals(prices, corr)
    print("Prime term and norm in units of 1e-18", base, norm)
    assert (base, norm) == (955507995706169844, 999999664309128360)
    nodes156.verify([tuple(map(int, r.split())) for r in
                     (c.DATA / "gauss.tsv").read_text(encoding="ascii").splitlines()])
    for m in ell:
        assert len(m) == 13
        c.check_positive(m)
    masks156.analytic()
    v = masks156.variation([w["c"][j:j+4] for j in range(0, 52, 4)])
    assert sum(len(masks156.mesh(j, v)) for j in range(28)) == 28*(3*masks156.N+6)
    bounds = masks156.evaluate(saved("masks"))
    losses = c.loss_bounds(bounds, coefficients)
    for n, rule in zip(numbers.RULES, gl, strict=True):
        sites156.quadrature(n, rule)
    sites156.elementary()
    sites156.ellipses()
    sites156.labels()
    residues156.guards(w)
    residues156.polynomials()
    radial156.check(saved("radial"))
    contraction156.account(w)
    contraction156.interpolate()
    contraction156.keys(w, None)
    contraction156.jumps(w)
    contraction156.majorants(saved("contraction"))
    tails = tail_bounds(w, polynomial(w))
    lines = (c.DATA / "paired256.txt").read_text(encoding="ascii").splitlines()
    centers = signed(lines)
    for i, upper in enumerate(tails):
        total = norm + centers + 10**6*upper
        lhs = base - total - sum(losses)
        print("Integrations by parts", 2*(1-i), "D upper", total, "margin at 1e-18", lhs)
        assert lhs == (72944011408252, 71132262408252)[i]
    for idx in (1, 2):
        changed = lines[:]
        fields = changed[idx].split()
        fields[2] = "-1"
        changed[idx] = " ".join(fields)
        try:
            signed(changed)
        except AssertionError:
            continue
        raise AssertionError("Accepted a negative radius")
    print("Both altered radius tests rejected")
    lower156.whole_mesh()
    print("PG156 final arithmetic passed, given the enclosures")


if __name__ == "__main__":
    verify()
