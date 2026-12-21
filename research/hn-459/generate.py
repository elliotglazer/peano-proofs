"""Exact initial segments of the Cartesian square in Corollary 15 of
The order of six-chromatic unit-distance graphs in the plane (edition 1.47).

The proof of the bound is in the article. Rows do not certify non-colourability
of the prefix. The default e comes from the five-colour integral estimate.
Only standard Python and the other proof routines in the project scripts directory are used.
"""
import argparse
from collections import defaultdict
from fractions import Fraction
import json
from math import gcd

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'scripts'))
from hn_coordinates import describe
from hn_extract import lg, tower, within
from hn_programs import require
from hn_read import accumulate, check_scalar, clean, difference


def parameters(e):
    require(type(e) is int and e >= 0, "nonnegative integer e required")
    m = max(2**21, 3*e+1184)
    h = (m-1).bit_length()
    j = 127*2**35 + 2**33*(h-21)
    return {"e": e, "m": m, "J": j, "H": tower(2, 1400*m+1),
            "strict_order_bound": tower(2, j+1400*m+4)}


def squarefree_factors(a):
    """Prime support, or None when a has a repeated prime factor."""
    out = set()
    p = 2
    while p*p <= a:
        if a % p == 0:
            a //= p
            if a % p == 0:
                return None
            out.add(p)
        p += 1
    if a > 1:
        out.add(a)
    return out


def valid_rank(terms, j):
    pivots = {}
    for a, _ in terms:
        v = squarefree_factors(a)
        if v is None:
            return False
        while v:
            p = max(v)
            if p not in pivots:
                pivots[p] = v
                if len(pivots) > j:
                    return False
                break
            v ^= pivots[p]
    return True


def supports(total, height):
    """Increasing a with sum(a+|c|) prescribed. Zero terms are absent."""
    stack = [(total, ())]
    while stack:
        left, terms = stack.pop()
        if not left:
            yield terms
            continue
        first = terms[-1][0]+1 if terms else 1
        for a in range(first, left):
            if not within(a, height):
                break
            if squarefree_factors(a) is None:
                continue
            for c in range(1, left-a+1):
                if not within(c, height):
                    break
                if 0 < left-a-c < a+2:
                    continue
                stack.append((left-a-c, terms+((a, c),)))
                stack.append((left-a-c, terms+((a, -c),)))


def scalars(height, j):
    """All coordinates once. The stopping test avoids expanding H or 2^J."""
    require(height["twos"] == 2 and height["top"] >= 0 and j >= 0, "scalar bounds")
    cost = 1
    while within(max(1, lg(cost)-j-2), {"twos": 1, "top": height["top"]}):
        # cost <= 2^(j+2) * H and H = 2^(2^top).
        for q in range(1, cost+1):
            if not within(q, height):
                break
            for terms in supports(cost-q, height):
                if gcd(q, *(c for _, c in terms)) == 1 and valid_rank(terms, j):
                    yield q, terms
        cost += 1


def square_key(x, y):
    z = difference(x, y)
    square = {}
    accumulate(square, z, z)
    return tuple(sorted(clean(square).items()))


def complement(key):
    return tuple(sorted(difference({1: 1}, dict(key)).items()))


def stream(e, degree=64):
    require(type(degree) is int and degree > 0, "positive degree work limit required")
    cfg = parameters(e)
    coords, points = [], {}
    direct, inverse = [], []
    for q, terms in scalars(cfg["H"], cfg["J"]):
        x = {a: Fraction(c, q) for a, c in terms}
        algebraic = describe(q, dict(terms), degree)
        check_scalar(x, algebraic)
        index = len(coords)
        yield {"scalar": index, "denominator": q, "terms": terms, **algebraic}
        coords.append(x)
        direct.append(defaultdict(list))
        inverse.append(defaultdict(list))
        for i, y in enumerate(coords):
            key = square_key(x, y)
            comp = complement(key)
            direct[index][key].append(i)
            inverse[index][comp].append(i)
            if i < index:
                direct[i][key].append(index)
                inverse[i][comp].append(index)
        # Announce new pairs at the larger index, with the diagonal first.
        for i in range(index, -1, -1):
            for a, b in ([(index, index)] if i == index else [(index, i), (i, index)]):
                # Index scalar differences by squared distance on the first
                # axis and its complement on the second. Only earlier pairs
                # are present in points, including at a partial last stage.
                neighbours = sorted(
                    points[u, v] for key, us in direct[a].items()
                    if key in inverse[b] for u in us for v in inverse[b][key]
                    if (u, v) in points
                )
                yield {"vertex": len(points), "coordinates": [a, b],
                       "earlier_neighbours": neighbours}
                points[a, b] = len(points)


def prefix(e, count, degree=64):
    require(type(count) is int and count >= 0, "nonnegative count required")
    if not count:
        return
    for row in stream(e, degree):
        yield row
        if row.get("vertex") == count-1:
            return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gap-bits", type=int, default=259025,
                        help="assume the periodic agreement probability is at least 2^(-e)")
    parser.add_argument("--count", type=int, default=25, help="number of vertices")
    parser.add_argument("--degree", type=int, default=64,
                        help="stop if any coordinate polynomial needs higher degree")
    args = parser.parse_args()
    params = parameters(args.gap_bits)
    require(args.count >= 0 and args.degree > 0, "invalid count or degree limit")
    print(json.dumps({**params, "prefix_requested": args.count}, sort_keys=True))
    for row in prefix(args.gap_bits, args.count, args.degree):
        print(json.dumps(row, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, OSError, RecursionError, TypeError, ValueError) as exc:
        raise SystemExit(f"check stopped: {exc}") from None
