"""Exact polynomials and dyadic isolating intervals for sums of square roots.

The input to describe() is a denominator and a dict of integer coefficients
keyed by distinct positive squarefree integers, as obtained from a checked box.
"""

from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt

from hn_programs import require
from hn_witness import at, sturm


def multiply(x, y):
    out = {}
    for a, u in x.items():
        for b, v in y.items():
            h = gcd(a, b)
            r = a*b//(h*h)
            out[r] = out.get(r, 0)+u*v*h
    return {a: u for a, u in out.items() if u}


def polynomial(den, terms, limit):
    # The subgroup of square classes of the nonzero coefficients determines
    # the degree. The trace of any group element other than 1 is zero.
    group = {1}
    for a in terms:
        group.update({a*b//gcd(a, b)**2 for b in group})
        require(len(group) <= limit, "polynomial degree work limit")
    r = len(group)
    power, traces, coeff = {1: 1}, [0], [1]
    for j in range(1, r+1):
        power = multiply(power, terms)
        traces.append(r*power.get(1, 0))
        v, residue = divmod(-sum(coeff[j-i]*traces[i] for i in range(1, j+1)), j)
        require(not residue, "nonintegral Newton coefficient")
        coeff.append(v)
    result = [v*den**i for i, v in enumerate(reversed(coeff))]
    content = gcd(*result)
    return [t//content for t in result]


@lru_cache(maxsize=4096)
def isolate(den, entries, limit):
    terms = dict(entries)
    poly = polynomial(den, terms, limit)
    if len(poly) == 2:
        a = -poly[0]//poly[1]
        return tuple(poly), (a-1, a+2, 1)
    exact = tuple(map(Fraction, poly))
    bits = 1
    while True:
        scale = 1 << bits
        low = high = 0
        for a, v in entries:
            s = isqrt(a*scale*scale)
            low += v*s + min(v, 0)
            high += v*s + max(v, 0)
        left, right = low//den-1, high//den+1
        u, v = Fraction(left, scale), Fraction(right, scale)
        if at(exact, u) and at(exact, v) and sturm(exact, u, v) == 1:
            return tuple(poly), (left, right, scale)
        bits *= 2


def describe(den, terms, limit=64):
    entries = tuple(sorted((a, b) for a, b in terms.items() if b))
    poly, endpoints = isolate(den, entries, limit)
    return {"polynomial": list(poly), "dyadic": list(endpoints)}


def from_points(d, points, limit=64):
    if d == 2:
        den = points["denominator"]
        return [[describe(den, {entry[0]: entry[j] for entry in v["terms"]}, limit)
                 for j in (1, 2)] for v in points["points"]]
    return [[describe(row[0], {1: row[i+1], 2: row[d+i+1]}, limit)
             for i in range(d)] for row in points]
