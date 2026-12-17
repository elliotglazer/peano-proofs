"""Exact scalar checks and an optional equal-weight grid from a verified input.

Run without arguments for the scalar checks. With a JSON input, first verify
the labelled and radial inequalities by hn_transfer, then write the normal
form (B3)-(B5) as a compressed rational specification. The proof of the local
bound on that much larger grid is by (U7) and (B4), not by enumeration here.
"""
import argparse
from fractions import Fraction as F
import json
from math import ceil, factorial, floor
from pathlib import Path


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def circle():
    # Partial sums at x=3. Both series alternate with decreasing terms
    # from index 3 on, including the differentiated series.
    a = [F(-9, 4)**j / factorial(j)**2 for j in range(8)]
    for size in (7, 8):
        check(abs(sum(a[:size])) < F(261, 1000), "J(3)")
        check(abs(sum(2*j*t/3 for j, t in enumerate(a[:size])))
              < F(340, 1000), "J'(3)")
    energy = 3*((F(340, 1000)+F(261, 6000))**2 + F(37, 36)*F(261, 1000)**2)
    check(energy < F(2, 3), "two-energy argument")
    check(F(2, 3)*(1+F(1, 2)) == 1, "derivative")
    check(2 < (2**2-2)**2, "shell modulus")
    check(F(2, 3)**2/8 < F(1, 4)**2, "projection norm")
    return energy


def plane():
    # Exact checks of coefficients. The geometric exclusion and its depth
    # are external paper inputs, not verified by these identities.
    check(1722**4 < 1024**4 * 8, "threshold in (B7)")
    check(F(1722-2, 1024)-1 == F(87, 128), "assignment margin")
    check(F(48, 4096) == F(12, 1024), "annulus count")
    check(2*2*F(12, 1024) == F(3, 64), "total multiplier error")
    check(F(1, 4)-F(4, 5)*F(3, 64) == F(17, 80), "radial margin")
    check(F(3, 4)/F(12, 1024) == 64, "normalised gap factor")
    check(7+2*12+1 == 32, "tower arithmetic")
    # Coefficients in the basis 1,L,q of affine exponents of 2.
    for L, q in [(0, 0), (1, 0), (0, 1)]:
        check(3*(13-L)-11-26+q == 2+q-3*L, "pair weight")


def grid(n, k, gamma):
    check(n >= 2 and k >= 2 and 0 < gamma <= 1, "input range")
    h = min(F(1, 8*n), (gamma/32)**2)
    T, p = ceil(32*n/gamma), ceil(256*n/(gamma*h))
    beta = 4*n/(p*h)
    check(h <= F(1, 8*n) and 4*h <= (gamma/16)**2, "shell width")
    check(F(n, T)+gamma/16+2*beta <= gamma/8, "averaging errors")
    lower, upper = ceil((p*(1-h))**2), floor((p*(1+h))**2)
    check(0 < lower <= p*p <= upper and p < p*T, "unit included")
    return {
        "dimension": n, "colors": k, "normalised_input_gap": str(gamma),
        "period": T, "p": p, "h": str(h), "site_count": (p*T)**n,
        "coordinates": "All ((u_i+1/2)/p) with integer 0 <= u_i < p*period.",
        "pairs": "All unordered pairs with sum_i (u_i-v_i)^2 in the inclusive range.",
        "squared_index_range": [lower, upper],
        "local_test": "Fraction of selected pairs of equal colour minus threshold.",
        "threshold": str(3*gamma/4), "constant": str(gamma/4),
        "unit": str(F(k-1, k)), "objective_gap": str(gamma/2),
        "local_margin_at_least": str(gamma/8),
        "radial_margin_at_least": str(3*gamma/16),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    args = parser.parse_args()
    energy = circle()
    plane()
    if args.input is None:
        print("circle energy bound", energy, "projection norm and (B7)-(B12) scalars pass")
        tests = [(2, 3, F(1, 18)), (3, 6, F(1, 3144)), (4, 6, F(1, 36)),
                 (1000, 7, F(1))]
        for n, k, gamma in tests:
            d = grid(n, k, gamma)
            print("grid", n, k, gamma, "period", d["period"], "p", d["p"])
    else:
        from hn_transfer import verify
        data = json.loads(args.input.read_text(encoding="utf-8"))
        record = verify(data)
        graph = record["graph"]
        out = grid(graph["dimension"], graph["excluded_colors"], F(graph["normalised_gap"]))
        out["input_sha256"] = record["input_sha256"]
        print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
