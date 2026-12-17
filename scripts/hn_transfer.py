"""Check a labelled radial Fourier certificate and output a symbolic graph.

Python 3.9+, standard library only. See research/hadwiger-nelson-compiler.md.
The output specifies all vertices by one bound on integer polynomials. It
does not expand the fast-growing integer or enumerate the resulting graph.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from math import ceil, isqrt, lcm
from pathlib import Path

from hn_witness import Root, add, at, integer, mul, rational, rem, require, scale


def array(values):
    require(type(values) is list, "expected a JSON array")
    return values


def entries(values):
    for row in array(values):
        yield array(row)


def local_test(config, k, count, assignment_limit):
    """Check the original labelled inequality. Only then symmetrise it."""
    require(count >= 1, "empty configuration")
    require(k**count <= assignment_limit, "local assignment limit")
    const = rational(config["constant"])
    simple = [(integer(i), integer(j), rational(w))
              for i, j, w in entries(config.get("pairs", []))]
    labelled = [(integer(i), integer(a), integer(j), integer(b), rational(w))
                for i, a, j, b, w in entries(config.get("label_pairs", []))]
    denom = lcm(const.denominator, *(w.denominator for _, _, w in simple),
                *(w.denominator for _, _, _, _, w in labelled))
    base = int(denom*((k-1)*const - sum(w for _, _, w in simple)))
    basic, marked, pairs = [], defaultdict(int), defaultdict(F)
    for i, j, w in simple:
        require(0 <= i < count and 0 <= j < count, "site index")
        basic.append((i, j, int(denom*k*w)))
        pairs[i, j] += w
    A = const
    for i, a, j, b, w in labelled:
        require(0 <= i < count and 0 <= j < count, "site index")
        require(0 <= a < k and 0 <= b < k, "label index")
        marked[i, a, j, b] += int(denom*(k-1)*w)
        A += w/(k*k)
        pairs[i, j] += (k*(a == b)-1)*w/(k*k)
    endpoints = sorted({(i, j) for i, a, j, b in marked})
    for colors in product(range(k), repeat=count):
        score = base + sum(w for i, j, w in basic if colors[i] == colors[j])
        score += sum(marked.get((i, colors[i], j, colors[j]), 0) for i, j in endpoints)
        if score < 0:
            raise ValueError(f"labelled inequality fails on {colors}")
    return A, pairs


def enclosure(root, poly, bits):
    """Enclose a known positive value to absolute error at most 2^(-2 bits)."""
    a, b = root.narrow
    sign = at(root.polynomial, a) > 0
    while True:
        lo, hi = F(), F()
        for c in reversed(poly):
            corners = (a*lo, a*hi, b*lo, b*hi)
            lo, hi = c+min(corners), c+max(corners)
        if lo > 0 and (hi-lo)*(1 << (2*bits)) <= 1:
            return lo, hi
        require(a < b, "nonpositive squared radius")
        mid = (a+b)/2
        x = at(root.polynomial, mid)
        if x == 0:
            a = b = mid
        elif (x > 0) == sign:
            a = mid
        else:
            b = mid


def distance_data(root, coeff, bits):
    """Each tuple is (signed weight, approximate d^2, lower d, upper d, error d)."""
    data = []
    b = 1 << bits
    for poly, w in coeff.items():
        if not w:
            continue
        lo, hi = enclosure(root, poly, bits)
        lower = F(isqrt(int(lo*b*b)), b)
        upper = F(isqrt(int(hi*b*b))+1, b)
        if lo == hi:
            data.append((w, lo, lower, upper, F()))
        else:
            data.append((w, lower*lower, lower, upper, upper-lower))
    return data


def ceil_sqrt(x):
    y = isqrt(int(x))
    return y if y*y == x else y+1


def cutoff(n, z, terms):
    """A sufficient tail cutoff, in angular units."""
    if not terms:
        return 1
    require(z > 0, "a positive constant at infinity is needed for this tail test")
    A = sum(abs(w)/lo for w, _, lo, _, _ in terms)
    if n == 2:
        C = sum(abs(w) for w, _, _, _, _ in terms)
        return ceil(max(6/min(row[2] for row in terms), F(16, 25)*C*A/(z*z)))
    return ceil(A*(1 if n == 3 else 2*n)/z)


def table_parameters(n, root, coeff, z, gap, check):
    """Use a supplied mesh or a conservative choice that works on valid inputs."""
    auto = check is None
    sigma = min(gap, F(1))/16
    increase = 4*sigma if auto else rational(check.get("increase", 0))
    require(0 <= increase < gap, "constant increase uses up the objective")
    bits = 20 if auto else integer(check.get("bits", 32))
    require(bits >= 1, "precision")
    while True:
        terms = distance_data(root, coeff, bits)
        if any(lo == 0 for _, _, lo, _, _ in terms):
            require(auto, "raise bits for separated distances")
            bits *= 2
            continue
        threshold = cutoff(n, z+increase, terms)
        T = threshold if auto else integer(check["radius"])
        require(T >= threshold and T >= 1, f"need radius at least {threshold}")
        noise = T*sum((abs(w)*err for w, _, _, _, err in terms), F())
        if not auto or noise <= sigma:
            break
        bits *= 2
    second = sum((abs(w)*hi*hi/n for w, _, _, hi, _ in terms), F())
    B = max([F(1)] + [row[3] for row in terms])
    C = 1 + sum(abs(w) for w, _, _, _, _ in terms)
    if auto:
        mesh = max(1, ceil_sqrt(T*T*second/(8*sigma)))
        degree = 2*ceil(2*(B*T+1) + ceil(C/sigma).bit_length())
    else:
        mesh = integer(check["subdivisions"])
        degree = integer(check["terms"])
    require(mesh >= 1 and degree >= 2 and not degree % 2, "mesh or even term count")
    require(all(T*T*r <= 2*(degree+1)*(n+2*degree) for _, r, _, _, _ in terms),
            "Taylor tails need more terms")
    margin = second*T*T/(8*mesh*mesh) + noise
    params = {"bits": bits, "radius": T, "subdivisions": mesh,
              "terms": degree, "increase": str(increase)}
    return terms, params, margin


def lower_polynomial(n, terms, z, params):
    """Clear all denominators once. Evaluate the polynomial at integer j^2."""
    T, mesh, degree = (params[s] for s in ("radius", "subdivisions", "terms"))
    poly = [F() for _ in range(degree+1)]
    poly[0] = z
    for w, q, _, _, _ in terms:
        factor = -q*T*T/(mesh*mesh)
        term = w
        for i in range(degree + int(w < 0)):
            poly[i] += term
            term *= factor/(2*(i+1)*(n+2*i))
    den = lcm(*(t.denominator for t in poly))
    integers = [int(t*den) for t in reversed(poly)]

    def horner(j):
        x = j*j
        value = 0
        for a in integers:
            value = value*x+a
        return value
    value, j = min((horner(j), j) for j in range(mesh+1))
    return F(value, den), j


def graph(n, k, rho, full_boxes=False):
    require(0 < rho <= 1, "normalised gap")
    r = ceil(1/rho)
    if full_boxes:
        formula = "B=F(2,F(1,X))"
        recursion = "F(0,x)=2^x. F(j+1,x) is F(j,.) iterated x times starting at x."
        count = "F(2,F(2,X))"
    else:
        formula = "B=E(11,X)"
        recursion = "E(0,x)=x. E(j+1,x)=2^E(j,x)."
        count = "E(12,X+1)"
    return {
        "dimension": n, "excluded_colors": k, "normalised_gap": str(rho),
        "delta": str(F(1, r)),
        "bound": {"formula": formula, "X": 65536+16*n+r},
        "recursion": recursion,
        "coordinates": "All real roots of nonzero integer polynomials of degree at most B "
                       "with all coefficients of absolute value at most B, where B is bound.",
        "vertices": "Cartesian power of the coordinate set in the given dimension.",
        "edges": "All unordered pairs of distinct vertices with squared distance exactly 1.",
        "vertex_bound": "(B*(2*B+1)^(B+1))^dimension <= " + count,
        "isolation": "Dyadic endpoints of denominator 2^J, J=10+4*B^2*ceil(log2(4*(B+1)))."
    }


def verify(data, max_assignments=2000000, max_work=5000000, full_boxes=False):
    n, k = integer(data["dimension"]), integer(data["colors"])
    require(n >= 2 and k >= 2, "dimension and palette")
    field = data.get("field", {"polynomial": [0, 1], "interval": [-1, 1]})
    array(field["polynomial"])
    array(field["interval"])
    root = Root(field)
    z, a = rational(data["constant"]), rational(data["unit"])
    require(a > 0, "unit coefficient")
    gap = a/(k-1)-z
    coeff = defaultdict(F)
    coeff[root.element(1)] += a
    assignments = 0
    for config in array(data["tests"]):
        sites = [tuple(root.element(c) for c in row) for row in entries(config["points"])]
        require(all(len(x) == n for x in sites), "site dimension")
        A, pairs = local_test(config, k, len(sites), max_assignments-assignments)
        assignments += k**len(sites)
        gap -= A
        for (i, j), w in pairs.items():
            q = ()
            for x, y in zip(sites[i], sites[j]):
                d = add(x, scale(-1, y))
                q = add(q, mul(d, d))
            q = rem(q, root.polynomial)
            if root.zero(q):
                z -= w
            else:
                coeff[q] -= w
    require(gap > 0, "nonpositive objective")
    if "radial" in data:
        require(type(data["radial"]) is dict, "expected a radial object")
    terms, params, margin = table_parameters(n, root, coeff, z, gap, data.get("radial"))
    increase = rational(params["increase"])
    work = (params["subdivisions"]+len(terms)+1)*(params["terms"]+1)
    require(work <= max_work, f"Taylor work limit. Proposed parameters {params}")
    least, index = lower_polynomial(n, terms, z+increase, params)
    require(least >= margin, f"uncertified between nodes near index {index}")
    gap -= increase
    rho = (k-1)*gap/(k*a)
    record = {
        "input_sha256": sha256(json.dumps(data, sort_keys=True, separators=(",", ":"),
                                         allow_nan=False).encode("utf-8")).hexdigest(),
        "local_assignments": assignments, "gap": str(gap),
        "radial": params, "minimum_lower_node": index,
        "compact_interval_lower_times_1e9_floor": (least-margin)*10**9//1,
        "tail_nonnegative": True, "graph": graph(n, k, rho, full_boxes)
    }
    return record


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    where = p.add_mutually_exclusive_group()
    where.add_argument("--output", type=Path, help="write symbolic graph and check data")
    where.add_argument("--replay", type=Path, help="recompute and compare a saved output")
    p.add_argument("--max-assignments", type=int, default=2000000)
    p.add_argument("--max-work", type=int, default=5000000)
    p.add_argument("--full-boxes", action="store_true",
                   help="use the larger bound from the full planar boxes (G2)")
    args = p.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    record = verify(data, args.max_assignments, args.max_work, args.full_boxes)
    if args.replay:
        saved = json.loads(args.replay.read_text(encoding="utf-8"))
        require(json.dumps(saved, sort_keys=True) == json.dumps(record, sort_keys=True),
                "replay differs from the verified specification")
        print("replayed", args.replay)
    else:
        out = json.dumps(record, indent=2) + "\n"
        if args.output:
            require(args.output.resolve() != args.input.resolve(), "would overwrite input")
            args.output.write_text(out, encoding="utf-8")
            print("wrote symbolic graph", args.output)
        else:
            print(out, end="")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, TypeError, ValueError, OSError) as error:
        raise SystemExit(f"check stopped: {error}") from None
